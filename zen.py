from pathlib import Path
from platform import system
from configparser import ConfigParser
from platformdirs import user_documents_path
from generator.main import generate_filter
from pricing.chart import make_report_and_chart

FILTER_NAME: str = "Zen.filter"
OUTPUT_DIR = Path("output")


def main() -> None:
    make_report_and_chart(ask_bool_input("Visualize as webpage?"))
    generate_filter(FILTER_NAME, OUTPUT_DIR)

    if ask_bool_input("Auto-update filter?"):
        if auto_update_filter():
            print("Filter updated.")
        else:
            print("Game files not found.")
    input("Press Enter to exit...")


def auto_update_filter() -> bool:
    filter_game_file_path = Path(get_filter_path(), FILTER_NAME)
    if not filter_game_file_path.exists():
        return False

    filter_generated_file_path = Path(OUTPUT_DIR, FILTER_NAME)

    with open(filter_game_file_path, "wb") as game_filter:
        with open(filter_generated_file_path, "r") as generated_filter:
            generated_file_content: str = generated_filter.read()
            game_filter.write(generated_file_content.encode("utf-8"))

    return True


def get_filter_path() -> Path:
    overwrite_path: Path | None = get_ini_overwrite_path()
    if overwrite_path:
        return overwrite_path

    OSES: tuple[str, str] = ("Linux", "Windows")
    system_os: str = system()

    if system_os not in OSES:
        raise OSError(f"OS not supported: {system_os}")

    FILTER_PATH = Path("My Games", "Path of Exile 2")
    if system_os == "Windows":
        WIN_PATH = Path(user_documents_path(), FILTER_PATH)
        return WIN_PATH

    POE2_APP_ID: int = 2694490
    PROTON_LAYER_PATH = Path(
        Path.home(),
        ".steam",
        "steam",
        "steamapps",
        "compatdata",
        str(POE2_APP_ID),
        "pfx",
        "drive_c",
        "users",
        "steamuser",
        "Documents",
        FILTER_PATH,
    )

    return PROTON_LAYER_PATH


def get_ini_overwrite_path() -> Path | None:
    CONFIG_INI_PATH = Path("config.ini")
    CONFIG_PATH_SECTION: str = "path_overwrite"
    PATH_OVERWRITE_KEY: str = "path_of_exile_2_filter_path"

    config_parser = ConfigParser()
    config_parser.read(CONFIG_INI_PATH)
    path_overwrite_value = config_parser.get(CONFIG_PATH_SECTION, PATH_OVERWRITE_KEY)

    if not path_overwrite_value:
        return

    path_overwrite = Path(path_overwrite_value)
    if not path_overwrite.exists():
        return

    return path_overwrite


def ask_bool_input(message: str) -> bool:
    user_input: str = "UNINIT"
    correct_values: list[str] = ["y", "n", ""]

    while user_input not in correct_values:
        user_input = input(f"{message} [Y]/N: ").lower()

    return user_input in ["y", ""]


if __name__ == "__main__":
    main()
