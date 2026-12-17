import os
import generator.filter_maker as filter_maker
from pathlib import Path
from dataclasses import dataclass
from configparser import ConfigParser

CONFIG_INI = Path("generator", "config.ini")


@dataclass
class PathsReport:
    items_report: Path
    output: Path


def main() -> None:
    component_paths: PathsReport = get_paths()
    report_path: Path = component_paths.items_report
    output_path: Path = component_paths.output

    create_dirs(output_path)

    print("Generating filter...")
    filter_maker.make_filter(report_path, output_path)


def create_dirs(*paths: Path) -> None:
    for path in paths:
        if not path.exists():
            os.makedirs(path)


def get_paths() -> PathsReport:
    CONFIG_PATH_SECTION: str = "file_paths"
    config_parser = ConfigParser()

    config_parser.read(CONFIG_INI)
    report_path = Path(config_parser.get(CONFIG_PATH_SECTION, "report_file"))
    output_path = Path(config_parser.get(CONFIG_PATH_SECTION, "output_dir"))

    return PathsReport(report_path, output_path)


if __name__ == "__main__":
    main()
