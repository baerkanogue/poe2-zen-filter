from pricing.chart import main as make_report_and_chart
from generator.main import main as generate_filter


def main() -> None:
    make_report_and_chart(use_web_input())
    generate_filter()


def use_web_input() -> bool:
    user_input: str = "UNINIT"
    correct_values: list[str] = ["y", "n", ""]

    while user_input not in correct_values:
        user_input = input("Visualize as webpage? [Y]/N: ").lower()

    return user_input in ["y", ""]


if __name__ == "__main__":
    main()
