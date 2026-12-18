import os
import json
import generator.tiers as tiers
from typing import Any
from pathlib import Path
from pprint import pformat
from dataclasses import dataclass


@dataclass
class TierCollectionReport:
    report: list[list[str]]
    excluded_items_count: int


def get_currency_tiers_collection(report_path: Path) -> list[list[str]]:
    with open(report_path, "r") as file:
        report: list[dict[str, Any]] = json.load(file)

    tiers_collection_report: TierCollectionReport = create_tiered_collection(
        report, calculate_tiers_thresholds(report, len(tiers.CURRENCY_TIERS))
    )

    tiers_collection: list[list[str]] = tiers_collection_report.report

    if not is_collection_complete(
        report,
        tiers_collection,
        tiers_collection_report.excluded_items_count,
    ):
        raise Exception("Collection is missing elements...")

    tiers_collection.reverse()

    return tiers_collection


def calculate_tiers_thresholds(
    report: list[dict[str, Any]],
    numbers_of_tiers: int,
) -> list[float]:
    KEY_SCORE_LOG: str = "score_log"
    highest_value: float = report[0][KEY_SCORE_LOG]
    lowest_value: float = report[len(report) - 1][KEY_SCORE_LOG]

    tier_step: float = (highest_value - lowest_value) / numbers_of_tiers

    thresholds: list[float] = []
    for index in range(numbers_of_tiers):
        if index == 0:
            continue
        thresholds.insert(index, tier_step * index)
    thresholds.insert(len(thresholds), highest_value)

    return thresholds


def create_tiered_collection(
    report: list[dict[str, Any]],
    tiers_thresholds: list[float],
) -> TierCollectionReport:
    tiered_collection: list[list[str]] = [[] for _ in tiers_thresholds]
    ignored_items_count: int = 0

    for item in report:
        if item["category"] == "Uncut Gems":
            ignored_items_count += 1
            continue
        value_log: float = item["score_log"]
        for index, tier in enumerate(tiers_thresholds):
            if value_log <= tier:
                tiered_collection[index].append(item["pretty_name"])
                break

    CACHE_PATH = Path("generator", ".cache")
    if not CACHE_PATH.exists():
        os.makedirs(CACHE_PATH)
    with open(Path(CACHE_PATH, ".tiers.txt"), "wb") as file:
        file.write(pformat(tiered_collection, indent=4).encode("utf-8"))

    return TierCollectionReport(tiered_collection, ignored_items_count)


def is_collection_complete(
    report: list[dict[str, Any]], collection: list[list[str]], ignored_items_count: int
) -> bool:

    report_items = len(report)
    tiered_items = sum(len(tier) for tier in collection)

    return report_items == tiered_items + ignored_items_count
