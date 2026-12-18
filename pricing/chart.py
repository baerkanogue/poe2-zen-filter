import html
import webbrowser
from . import data
from . import page
from pathlib import Path
from urllib.parse import quote
from random import randrange

PAGE_TEMPLATE: str = page.PAGE_CODE
TRANSITION_LENGTH: float = 0.05


Color = tuple[int, int, int]

GRADIENT_COLORS: list[Color] = [
    (151, 151, 151),
    (104, 146, 253),
    (120, 223, 118),
    (255, 83, 65),
    (255, 209, 74),
    (251, 166, 254),
    (255, 255, 255),
]


def make_report_and_chart(open_webpage: bool) -> None:
    report: data.Report | None = data.get_report(open_webpage)

    if not report:
        return
    if not open_webpage:
        return

    items: list[data.Item] = report.items
    league_name: str = report.league_name

    CHART_PATH: Path = Path("pricing", "output", "chart.html")
    CHART_PATH.write_text(build_page(items, league_name), encoding="utf-8")
    webbrowser.open(CHART_PATH.resolve().as_uri())


def mix_colors(first: Color, second: Color, blend: float) -> str:
    red, green, blue = (
        round(start + (end - start) * blend) for start, end in zip(first, second)
    )
    return f"rgb({red}, {green}, {blue})"


def get_bar_color(fraction: float) -> str:
    tiers_count: int = len(GRADIENT_COLORS)
    position: float = fraction * tiers_count
    tier_index: int = min(int(position), tiers_count - 1)
    progress: float = position - tier_index

    color: Color = GRADIENT_COLORS[tier_index]
    half_transition: float = TRANSITION_LENGTH / 2
    if half_transition == 0:
        return mix_colors(color, color, 0)

    if tier_index < tiers_count - 1 and progress > 1 - half_transition:
        blend: float = 0.5 * (progress - (1 - half_transition)) / half_transition
        return mix_colors(color, GRADIENT_COLORS[tier_index + 1], blend)

    if tier_index > 0 and progress < half_transition:
        blend = 0.5 * (half_transition - progress) / half_transition
        return mix_colors(color, GRADIENT_COLORS[tier_index - 1], blend)

    return mix_colors(color, color, 0)


def build_page(items: list[data.Item], league_name: str) -> str:
    items_highest_index: int = len(items) - 1
    favicon_rng_index: int = randrange(0, items_highest_index)
    favicon: str = quote(str(Path(items[favicon_rng_index].icon)))

    rows: list[str] = [build_row(item) for item in items]

    rows_by_category: dict[str, list[str]] = {}
    for item, row in zip(items, rows):
        rows_by_category.setdefault(item.category, []).append(row)

    category_sections: list[str] = [
        f'<div class="category">\n'
        f'<h3 class="category-title">{html.escape(category)}</h3>\n'
        + "\n".join(category_rows)
        + "\n</div>"
        for category, category_rows in rows_by_category.items()
    ]

    title: str = f"{html.escape(league_name)} Pricing Chart"
    return (
        PAGE_TEMPLATE.replace("__TITLE__", title)
        .replace("__FAVICON__", favicon)
        .replace("__ROWS__", "\n".join(rows))
        .replace("__CATEGORY_SECTIONS__", "\n".join(category_sections))
    )


def build_row(item: data.Item) -> str:
    normalized_score_log: float = item.score_log / data.NORMALIZE_BIAS
    bar_percent: float = 2 + 98 * normalized_score_log
    bar_color: str = get_bar_color(normalized_score_log)

    icon_html: str = '<div class="icon"></div>'
    if item.icon:
        icon_url: str = quote(Path(item.icon).as_posix())
        icon_html = f'<img class="icon" src="{icon_url}" loading="lazy">'

    return (
        f'<div class="row">'
        f"{icon_html}"
        f'<span class="name">{html.escape(item.pretty_name)}</span>'
        f'<div class="track"><div class="bar" style="width: {bar_percent:.1f}%; background: {bar_color}"></div></div>'
        f'<span class="score">{item.score_linear:,.2f}</span>'
        f'<span class="price">{item.exalted_price:,.2f}</span>'
        f"</div>"
    )
