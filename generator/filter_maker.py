from pathlib import Path
import generator.tiers as tiers
from generator.header import header_text
import generator.theme_classes as theme
from generator.construct import RuleConstructor as RC
from generator.currency_tierer import get_currency_tiers_collection

GOLD_PILE_BIG_THRESHOLD: int = 4000
GOLD_PILE_MEDIUM_THRESHOLD: int = 2000
GOLD_PILE_SMALL_THRESHOLD: int = 350


def make_filter(report_path: Path, output_path: Path, filter_name: str) -> None:
    HEADER_TEXT: str = header_text

    filter_res: str = HEADER_TEXT
    new_rule: str = ""
    currency_tiered: list[list[str]] = get_currency_tiers_collection(report_path)

    # region Rules

    # currencies
    for index, tier in enumerate(tiers.CURRENCY_TIERS):
        new_rule = RC.construct_rule(
            RC.set_font_size(tier.label.size),
            RC.set_text_color(tier.label.text_color),
            RC.set_background_color(tier.label.background_color),
            RC.set_border_color(tier.label.border_color),
            RC.set_minimap_icon(tier.minimap_icon),
            RC.set_notification(tier.notification),
            RC.set_ground_effect(tier.ground_effect),
            RC.set_base_type(
                RC.collection_as_rule_format(currency_tiered[index], use_quotation=True)
            ),
            set_show=tier.visible,
            comment=tier.name,
        )
        filter_res += new_rule

    # uniques
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.UNIQUE.label.size),
        RC.set_text_color(tiers.UNIQUE.label.text_color),
        RC.set_background_color(tiers.UNIQUE.label.background_color),
        RC.set_border_color(tiers.UNIQUE.label.border_color),
        RC.set_minimap_icon(tiers.UNIQUE.minimap_icon),
        RC.set_notification(tiers.UNIQUE.notification),
        RC.set_ground_effect(tiers.UNIQUE.ground_effect),
        RC.set_rarity([theme.Rarities.UNIQUE]),
        set_show=tiers.UNIQUE.visible,
        comment=tiers.UNIQUE.name,
    )
    filter_res += new_rule

    # waystones & tablets
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.WAYSTONE.label.size),
        RC.set_text_color(tiers.WAYSTONE.label.text_color),
        RC.set_background_color(tiers.WAYSTONE.label.background_color),
        RC.set_border_color(tiers.WAYSTONE.label.border_color),
        RC.set_minimap_icon(tiers.WAYSTONE.minimap_icon),
        RC.set_notification(tiers.WAYSTONE.notification),
        RC.set_ground_effect(tiers.WAYSTONE.ground_effect),
        RC.set_class_name(
            RC.collection_as_rule_format(
                [theme.ItemClass.WAYSTONES, theme.ItemClass.TABLET], use_quotation=True
            )
        ),
        set_show=tiers.WAYSTONE.visible,
        comment="Waystones & tablets",
    )
    filter_res += new_rule

    # gems area lvl 79+ shown
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GEAR.label.size),
        RC.set_text_color(tiers.GEAR.label.text_color),
        RC.set_background_color(tiers.GEAR.label.background_color),
        RC.set_border_color(tiers.GEAR.label.border_color),
        RC.set_minimap_icon(tiers.GEAR.minimap_icon),
        RC.set_notification(tiers.GEAR.notification),
        RC.set_ground_effect(tiers.GEAR.ground_effect),
        RC.set_class_name(
            RC.collection_as_rule_format(
                ["Uncut Skill Gems", "Uncut Spirit Gems"], use_quotation=True
            )
        ),
        RC.set_area_level(">=", 79),
        RC.set_gem_level(">=", 19),
        set_show=True,
        comment="Gems area lvl 79+ shown",
    )
    filter_res += new_rule

    # gems area lvl 79+ hidden
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GEAR.label.size),
        RC.set_text_color(tiers.GEAR.label.text_color),
        RC.set_background_color(tiers.GEAR.label.background_color),
        RC.set_border_color(tiers.GEAR.label.border_color),
        RC.set_minimap_icon(tiers.GEAR.minimap_icon),
        RC.set_notification(tiers.GEAR.notification),
        RC.set_ground_effect(tiers.GEAR.ground_effect),
        RC.set_class_name(
            RC.collection_as_rule_format(
                ["Uncut Skill Gems", "Uncut Spirit Gems"], use_quotation=True
            )
        ),
        RC.set_area_level(">=", 79),
        RC.set_gem_level("<", 19),
        set_show=False,
        comment="Gems area lvl 79+ hidden",
    )
    filter_res += new_rule

    # gems area lvl <79
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GEAR.label.size),
        RC.set_text_color(tiers.GEAR.label.text_color),
        RC.set_background_color(tiers.GEAR.label.background_color),
        RC.set_border_color(tiers.GEAR.label.border_color),
        RC.set_minimap_icon(tiers.GEAR.minimap_icon),
        RC.set_notification(tiers.GEAR.notification),
        RC.set_ground_effect(tiers.GEAR.ground_effect),
        RC.set_class_name(
            RC.collection_as_rule_format(
                ["Uncut Skill Gems", "Uncut Spirit Gems"], use_quotation=True
            )
        ),
        RC.set_area_level("<", 79),
        set_show=True,
        comment="Gems area lvl <79",
    )
    filter_res += new_rule

    # support gems area lvl 79+ hidden
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GEAR.label.size),
        RC.set_text_color(tiers.GEAR.label.text_color),
        RC.set_background_color(tiers.GEAR.label.background_color),
        RC.set_border_color(tiers.GEAR.label.border_color),
        RC.set_minimap_icon(tiers.GEAR.minimap_icon),
        RC.set_notification(tiers.GEAR.notification),
        RC.set_ground_effect(tiers.GEAR.ground_effect),
        RC.set_class_name(
            RC.collection_as_rule_format(["Uncut Support Gems"], use_quotation=True)
        ),
        RC.set_area_level(">=", 79),
        set_show=False,
        comment="Support gems area lvl 79+ hidden",
    )
    filter_res += new_rule

    # support gems area lvl < 79+ shown
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GEAR.label.size),
        RC.set_text_color(tiers.GEAR.label.text_color),
        RC.set_background_color(tiers.GEAR.label.background_color),
        RC.set_border_color(tiers.GEAR.label.border_color),
        RC.set_minimap_icon(tiers.GEAR.minimap_icon),
        RC.set_notification(tiers.GEAR.notification),
        RC.set_ground_effect(tiers.GEAR.ground_effect),
        RC.set_class_name(
            RC.collection_as_rule_format(["Uncut Support Gems"], use_quotation=True)
        ),
        RC.set_area_level("<", 79),
        set_show=True,
        comment="Support gems area lvl < 79+ shown",
    )
    filter_res += new_rule

    # quest
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.QUEST.label.size),
        RC.set_text_color(tiers.QUEST.label.text_color),
        RC.set_background_color(tiers.QUEST.label.background_color),
        RC.set_border_color(tiers.QUEST.label.border_color),
        RC.set_minimap_icon(tiers.QUEST.minimap_icon),
        RC.set_notification(tiers.QUEST.notification),
        RC.set_ground_effect(tiers.QUEST.ground_effect),
        RC.set_class_name(
            RC.collection_as_rule_format(
                [theme.ItemClass.QUEST_ITEMS, theme.ItemClass.INSTANCE_LOCAL_ITEMS],
                use_quotation=True,
            )
        ),
        set_show=tiers.QUEST.visible,
        comment=tiers.QUEST.name,
    )
    filter_res += new_rule

    # over-sockets 2 sockets
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GEAR.label.size),
        RC.set_text_color(tiers.GEAR.label.text_color),
        RC.set_background_color(tiers.GEAR.label.background_color),
        RC.set_border_color(tiers.GEAR.label.border_color),
        RC.set_minimap_icon(tiers.GEAR.minimap_icon),
        RC.set_notification(tiers.GEAR.notification),
        RC.set_ground_effect(tiers.GEAR.ground_effect),
        RC.set_sockets(">=", 2),
        RC.set_class_name(
            RC.collection_as_rule_format(
                theme.ITEMS_1_SOCKETS_MAX,
                use_quotation=True,
            )
        ),
        set_show=tiers.GEAR.visible,
        comment="Over-sockets 2 sockets",
    )
    filter_res += new_rule

    # over-sockets 3 sockets
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GEAR.label.size),
        RC.set_text_color(tiers.GEAR.label.text_color),
        RC.set_background_color(tiers.GEAR.label.background_color),
        RC.set_border_color(tiers.GEAR.label.border_color),
        RC.set_minimap_icon(tiers.GEAR.minimap_icon),
        RC.set_notification(tiers.GEAR.notification),
        RC.set_ground_effect(tiers.GEAR.ground_effect),
        RC.set_sockets(">=", 3),
        RC.set_class_name(
            RC.collection_as_rule_format(
                theme.ITEMS_2_SOCKETS_MAX,
                use_quotation=True,
            )
        ),
        set_show=tiers.GEAR.visible,
        comment="Over-sockets 3 sockets",
    )
    filter_res += new_rule

    # over-quality
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GEAR.label.size),
        RC.set_text_color(tiers.GEAR.label.text_color),
        RC.set_background_color(tiers.GEAR.label.background_color),
        RC.set_border_color(tiers.GEAR.label.border_color),
        RC.set_minimap_icon(tiers.GEAR.minimap_icon),
        RC.set_notification(tiers.GEAR.notification),
        RC.set_ground_effect(tiers.GEAR.ground_effect),
        RC.set_quality(">", 20),
        set_show=tiers.GEAR.visible,
        comment="Over-quality",
    )
    filter_res += new_rule

    # gold big pile
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GOLD_BIG.label.size),
        RC.set_text_color(tiers.GOLD_BIG.label.text_color),
        RC.set_background_color(tiers.GOLD_BIG.label.background_color),
        RC.set_border_color(tiers.GOLD_BIG.label.border_color),
        RC.set_minimap_icon(tiers.GOLD_BIG.minimap_icon),
        RC.set_notification(tiers.GOLD_BIG.notification),
        RC.set_ground_effect(tiers.GOLD_BIG.ground_effect),
        RC.set_stack_size(">=", GOLD_PILE_BIG_THRESHOLD),
        RC.set_base_type(
            RC.collection_as_rule_format(
                ["Gold"],
                use_quotation=True,
            )
        ),
        set_show=tiers.GOLD_BIG.visible,
        comment=tiers.GOLD_BIG.name,
    )
    filter_res += new_rule

    # gold medium pile
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GOLD_MEDIUM.label.size),
        RC.set_text_color(tiers.GOLD_MEDIUM.label.text_color),
        RC.set_background_color(tiers.GOLD_MEDIUM.label.background_color),
        RC.set_border_color(tiers.GOLD_MEDIUM.label.border_color),
        RC.set_minimap_icon(tiers.GOLD_MEDIUM.minimap_icon),
        RC.set_notification(tiers.GOLD_MEDIUM.notification),
        RC.set_ground_effect(tiers.GOLD_MEDIUM.ground_effect),
        RC.set_stack_size(">=", GOLD_PILE_MEDIUM_THRESHOLD),
        RC.set_base_type(
            RC.collection_as_rule_format(
                ["Gold"],
                use_quotation=True,
            )
        ),
        set_show=tiers.GOLD_MEDIUM.visible,
        comment=tiers.GOLD_MEDIUM.name,
    )
    filter_res += new_rule

    # gold small pile
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GOLD_SMALL.label.size),
        RC.set_text_color(tiers.GOLD_SMALL.label.text_color),
        RC.set_background_color(tiers.GOLD_SMALL.label.background_color),
        RC.set_border_color(tiers.GOLD_SMALL.label.border_color),
        RC.set_minimap_icon(tiers.GOLD_SMALL.minimap_icon),
        RC.set_notification(tiers.GOLD_SMALL.notification),
        RC.set_ground_effect(tiers.GOLD_SMALL.ground_effect),
        RC.set_stack_size(">=", GOLD_PILE_SMALL_THRESHOLD),
        RC.set_base_type(
            RC.collection_as_rule_format(
                ["Gold"],
                use_quotation=True,
            )
        ),
        set_show=tiers.GOLD_SMALL.visible,
        comment=tiers.GOLD_SMALL.name,
    )
    filter_res += new_rule

    # gold hide smaller pile
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.GOLD_SMALL.label.size),
        RC.set_text_color(tiers.GOLD_SMALL.label.text_color),
        RC.set_background_color(tiers.GOLD_SMALL.label.background_color),
        RC.set_border_color(tiers.GOLD_SMALL.label.border_color),
        RC.set_minimap_icon(tiers.GOLD_SMALL.minimap_icon),
        RC.set_notification(tiers.GOLD_SMALL.notification),
        RC.set_ground_effect(tiers.GOLD_SMALL.ground_effect),
        RC.set_stack_size("<", GOLD_PILE_SMALL_THRESHOLD),
        RC.set_base_type(
            RC.collection_as_rule_format(
                ["Gold"],
                use_quotation=True,
            )
        ),
        set_show=False,
        comment=tiers.GOLD_SMALL.name,
    )
    filter_res += new_rule

    # hide specific problematic items by class
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.E_TIER.label.size),
        RC.set_text_color(tiers.E_TIER.label.text_color),
        RC.set_background_color(tiers.E_TIER.label.background_color),
        RC.set_class_name(
            RC.collection_as_rule_format(
                ["Inscribed Ultimatum", "Trial Coins"], use_quotation=True
            )
        ),
        set_show=False,
        comment="Hide specific problematic items by class",
    )
    filter_res += new_rule

    # hide specific problematic items by type
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.E_TIER.label.size),
        RC.set_text_color(tiers.E_TIER.label.text_color),
        RC.set_background_color(tiers.E_TIER.label.background_color),
        RC.set_base_type(
            RC.collection_as_rule_format(
                ["Transmutation Shard", "Regal Shard"], use_quotation=True
            )
        ),
        set_show=False,
        comment="Hide specific problematic items by type",
    )
    filter_res += new_rule

    # hide rest
    new_rule = RC.construct_rule(
        RC.set_font_size(25),
        RC.set_text_color(theme.ColorsRGBA.GREY),
        RC.set_background_color(theme.ColorsRGBA.TRANSPARENT_SIXTH),
        RC.set_class_name(
            RC.collection_as_rule_format(
                (item_type.value for item_type in theme.ItemClass), use_quotation=True
            )
        ),
        set_show=False,
        comment="Hide unfiltered items",
    )
    filter_res += new_rule

    # error
    new_rule = RC.construct_rule(
        RC.set_font_size(tiers.ERROR.label.size),
        RC.set_text_color(tiers.ERROR.label.text_color),
        RC.set_background_color(tiers.ERROR.label.background_color),
        RC.set_border_color(tiers.ERROR.label.border_color),
        RC.set_minimap_icon(tiers.ERROR.minimap_icon),
        RC.set_notification(tiers.ERROR.notification),
        RC.set_ground_effect(tiers.ERROR.ground_effect),
        set_show=tiers.ERROR.visible,
        comment=tiers.ERROR.name,
    )
    filter_res += new_rule

    # endregion

    with open(Path(output_path, filter_name), "wb") as file:
        file.write(filter_res.encode("utf-8"))
        print(f"Filter generated at {output_path.absolute()}")
