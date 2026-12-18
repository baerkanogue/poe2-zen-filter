import os
import re
import time
import json
import requests as req
from typing import Any
from pathlib import Path
from dataclasses import dataclass, asdict

CACHE_PATH = Path("pricing", ".cache")
ETAGS_PATH = Path(CACHE_PATH, "etags.json")
CACHE_TYPES_PATH = Path(CACHE_PATH, "types")
TIME_CACHE_PATH = Path(CACHE_PATH, "time.cache")
LEAGUES_INFO_PATH = Path(CACHE_PATH, "leagues.json")
OUTPUT_DIR_PATH = Path("pricing", "output")
REPORT_FILE_OUTPUT_PATH = Path(OUTPUT_DIR_PATH, "items_report.json")
ICONS_PATH = Path("media", "icons")

MINUTES_COOLDOWN: int = 5
USER_AGENT: str = "baerkanogue@gmail.com"
NORMALIZE_BIAS: int = 1_000_000

EXCLUDED_ITEMS_ID: list[str] = [
    "regal-shard",
    "transmutation-shard",
]

is_cooldown_done: bool = False
cooldown_error: str = "API cooldown while ressources not downloaded."


@dataclass
class Item:
    id_name: str
    pretty_name: str
    icon: str
    category: str
    exalted_price: float
    score_linear: float = 0.0
    score_log: float = 0


@dataclass
class Report:
    items: list[Item]
    league_name: str


@dataclass
class LeagueInfo:
    id_name: str
    pretty_name: str


def get_report(prepare_for_webpage: bool) -> Report | None:
    global is_cooldown_done
    create_cache_dirs()

    is_cooldown_done = not is_in_cooldown()

    types: list[str] = [
        "Currency",
        "Fragments",
        "UncutGems",
        "Abyss",
        "LineageSupportGems",
        "Essences",
        "SoulCores",
        "Idols",
        "Runes",
        "Ritual",
        "Expedition",
        "Delirium",
        "Breach",
        "Verisium",
        "Forgemarks",
    ]

    league_info: LeagueInfo | None = get_league_info()
    if not league_info:
        return
    items: list[Item] = get_items(league_info.id_name, types)
    items = sort_normalize_and_scale_values(items)

    if prepare_for_webpage:
        get_icons(items)
    calculate_log_scores(items)
    write_report(items)

    return Report(items, league_info.pretty_name)


def get_items(league_id: str, types_id: list[str]) -> list[Item]:
    item_values: list[Item] = []
    divine_exchange_rate: dict[str, float] = {}

    for type_id in types_id:
        type_json: Any = get_type_json(league_id, type_id)

        if type_id == "Currency":
            divine_exchange_rate = {
                "exalted": type_json["core"]["rates"]["exalted"],
                "chaos": type_json["core"]["rates"]["chaos"],
            }

        with open(types_cache_path(f"{type_id}.json"), "w") as file:
            file.write(pretty_json(type_json))

        for index, data in enumerate(type_json["lines"]):
            if data["id"] in EXCLUDED_ITEMS_ID:
                continue

            new_item: Item = Item(
                id_name=data["id"],
                pretty_name=type_json["items"][index]["name"],
                icon=type_json["items"][index].get("image"),
                category=re.sub(
                    r"(?<!^)(?=[A-Z])", " ", type_json["items"][index]["category"]
                ),
                exalted_price=convert_div_value(
                    data["primaryValue"], "exalted", divine_exchange_rate
                ),
            )
            item_values.append(new_item)

    return [item for item in item_values if item.exalted_price > 0]


def sort_normalize_and_scale_values(items: list[Item]) -> list[Item]:
    print("Processing item values...")
    res_values: list[Item] = sorted(
        items,
        key=lambda item: item.exalted_price,
        reverse=True,
    )

    normalize_scale: float = 0.0
    for index, item in enumerate(res_values):
        value: float = item.exalted_price
        if index == 0:
            normalize_scale = value

        normalized_value: float = value * NORMALIZE_BIAS / normalize_scale
        res_values[index].score_linear = normalized_value
    return res_values


def write_report(report: list[Item]) -> None:
    with open(REPORT_FILE_OUTPUT_PATH, "w") as file:
        json.dump([asdict(value) for value in report], file, indent=4)


def convert_div_value(
    value: float, new_type: str, exchange_rate: dict[str, float]
) -> float:
    return value * exchange_rate[new_type]


def types_cache_path(cache_name: str) -> Path:
    return Path("pricing", ".cache", "types", f"{cache_name.lower()}")


def get_type_json(league_id: str, type_id: str) -> Any:
    etags: dict[str, str] = load_etags()
    type_etag: str = etags.get(type_id, "")

    headers: dict[str, str] = {}
    headers["User-Agent"] = USER_AGENT
    if type_etag:
        headers["If-None-Match"] = type_etag

    type_address: str = (
        f"https://poe.ninja/poe2/api/economy/exchange/current/overview?league={league_id}&type={type_id}"
    )

    cache_path: Path = Path(CACHE_TYPES_PATH, f"{type_id.lower()}.json")
    if not is_cooldown_done:
        if not cache_path.exists():
            raise Exception(cooldown_error)

        print(f"[COOLDOWN] Fetching {type_id.lower()} info...")
        with open(cache_path, "r") as file:
            return json.load(file)

    try:
        response: req.Response = req.get(type_address, headers=headers, timeout=15)

        status_code: int = response.status_code
        print(f"[{status_code}] Fetching {type_id.lower()} info...")
        response.raise_for_status()

        if status_code == 304:
            with open(Path(CACHE_TYPES_PATH, f"{type_id.lower()}.json"), "r") as file:
                return json.load(file)

        elif status_code == 200:
            etags[type_id] = response.headers.get("ETag", "")
            with open(ETAGS_PATH, "w") as file:
                file.write(pretty_json(etags))
            return response.json()

    except req.HTTPError as error:
        raise error


def get_league_info() -> LeagueInfo | None:
    etags: dict[str, str] = load_etags()
    league_etag: str = etags.get("Leagues", "")
    leagues_info_address: str = "https://poe.ninja/poe2/api/economy/leagues"
    leagues_cache_path = LEAGUES_INFO_PATH

    headers: dict[str, str] = {}
    headers["User-Agent"] = USER_AGENT
    if league_etag:
        headers["If-None-Match"] = league_etag

    if not is_cooldown_done:
        if not leagues_cache_path.exists():
            raise Exception(cooldown_error)
        print(f"[COOLDOWN] Fetching current league info...")
        return read_cached_league_info(leagues_cache_path)

    try:
        response: req.Response = req.get(
            leagues_info_address, headers=headers, timeout=15
        )

        status_code: int = response.status_code
        print(f"[{status_code}] Fetching current league info...")
        response.raise_for_status()

        if status_code == 304:
            return read_cached_league_info(leagues_cache_path)

        elif status_code == 200:
            etags["Leagues"] = response.headers.get("ETag", "")
            with open(ETAGS_PATH, "w") as file:
                file.write(pretty_json(etags))

            with open(leagues_cache_path, "w") as file:
                file.write(pretty_json(response.json()))

            return LeagueInfo(
                response.json()[0].get("id"), response.json()[0].get("name")
            )

    except req.HTTPError as error:
        raise (error)


def create_cache_dirs() -> None:
    paths: list[Path] = [
        CACHE_TYPES_PATH,
        OUTPUT_DIR_PATH,
        ICONS_PATH,
        Path("icons"),
    ]
    for path in paths:
        if not path.exists():
            os.makedirs(path)


def load_etags() -> dict[str, str]:
    etags_path = ETAGS_PATH
    if not etags_path.exists():
        return {}

    with open(etags_path, "r") as file:
        return json.load(file)


def pretty_json(json_data: Any) -> str:
    return json.dumps(json_data, indent=2)


def read_cached_league_info(leagues_cache_path: Path) -> LeagueInfo:
    with open(leagues_cache_path, "r") as file:
        cached_data: Any = json.load(file)
    return LeagueInfo(cached_data[0].get("id"), cached_data[0].get("name"))


def is_in_cooldown() -> bool:
    timestamp = time.time()
    seconds_cooldown: int = MINUTES_COOLDOWN * 60

    print(f"[{time.asctime()}] Starting execution...")
    if not TIME_CACHE_PATH.exists():
        with open(TIME_CACHE_PATH, "w") as file:
            file.write(str(timestamp))
            return False

    with open(TIME_CACHE_PATH, "r") as file:
        last_timestamp: float = float(file.read())
        if (timestamp - last_timestamp < seconds_cooldown) and (
            timestamp - last_timestamp != 0
        ):
            next_valid_request: float = last_timestamp + seconds_cooldown

            global cooldown_error
            error_message: str = f"Retry at this time: {time.ctime(next_valid_request)}"
            cooldown_error += f"\n{error_message}"

            print(f"ERROR: {error_message}")
            return True

        with open(TIME_CACHE_PATH, "w") as file:
            file.write(str(timestamp))
            return False


def get_icons(items: list[Item]) -> None:
    icons_extension: str = ".png"

    print("Downloading item icons...")
    for item in items:
        item_icon: str | Path = item.icon
        if not item_icon:
            continue

        icon_address: str = str(item_icon)
        if not icon_address.startswith("http"):
            icon_address = f"https://web.poecdn.com{item_icon}"

        icon_path = Path(ICONS_PATH, f"{item.id_name}{icons_extension}").absolute()
        item.icon = str(icon_path)

        if icon_path.exists():
            continue

        try:
            response: req.Response = req.get(icon_address, timeout=15)
            response.raise_for_status()
            print(
                f"\r\033[KDownloading {item.pretty_name}'s icon...",
                end="",
                flush=True,
            )

            icon_path.write_bytes(response.content)

        except req.HTTPError as error:
            print(f"\n[ERROR] {error}")


def linear_to_log(lowest_score: float, highest_score: float, score: float) -> float:
    from math import log10

    if lowest_score <= 0 or highest_score <= 0 or score <= 0:
        raise ArithmeticError("Logarithmic scaling requires strictly positive scores.")

    if lowest_score == highest_score:
        return 0.0

    log_score: float = (
        (log10(score) - log10(lowest_score))
        / (log10(highest_score) - log10(lowest_score))
        * NORMALIZE_BIAS
    )

    return log_score


def calculate_log_scores(items: list[Item]) -> None:
    items_length: int = len(items)
    highest_value: float = items[0].score_linear
    lowest_value: float = items[items_length - 1].score_linear

    for item in items:
        item.score_log = linear_to_log(lowest_value, highest_value, item.score_linear)
