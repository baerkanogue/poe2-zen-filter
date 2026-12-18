import os
import generator.filter_maker as filter_maker
from pathlib import Path
from dataclasses import dataclass

REPORT_FILE = Path("pricing", "output", "items_report.json")


@dataclass
class PathsReport:
    items_report: Path
    output: Path


def generate_filter(filter_name: str, output_dir: Path) -> None:
    create_dirs(output_dir)

    print("Generating filter...")
    filter_maker.make_filter(REPORT_FILE, output_dir, filter_name)


def create_dirs(*paths: Path) -> None:
    for path in paths:
        if not path.exists():
            os.makedirs(path)
