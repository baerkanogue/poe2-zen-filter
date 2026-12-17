"""
Show
Class == "Stackable Currency" "Incubators"
SetTextColor 255 255 255 255
SetBackgroundColor 0 0 0 255
SetBorderColor 255 255 255 255
SetFontSize 45
BaseType == "Mirror of Kalandra" "Hinekora's Lock"
MinimapIcon 0 White Moon
PlayEffect White
PlayAlertSound 1 300
CustomAlertSound "Stefan Gold_6veryvaluable.mp3" 300
"""

import generator.theme_classes as theme
from collections.abc import Iterable


class RuleConstructor:
    @staticmethod
    def construct_rule(
        *set_rules: str, set_show: bool = True, comment: str | None = None
    ) -> str:
        rule: str = ""

        if comment:
            rule += f"# {comment}\n"

        rule += RuleConstructor.set_show() if set_show else RuleConstructor.set_hide()

        for set_rule in set_rules:
            if not set_rule:
                continue
            rule = f"{rule}\n\t{set_rule}"

        rule += "\n\n"
        return rule

    # region Constructors
    @staticmethod
    def set_show() -> str:
        return "Show"

    @staticmethod
    def set_hide() -> str:
        return "Hide"

    @staticmethod
    def set_class_name(class_name: str) -> str:
        return f"Class == {class_name}"

    @staticmethod
    def set_base_type(items_name: str) -> str:
        return f"BaseType == {items_name}"

    @staticmethod
    def set_text_color(text_color: theme.ColorsRGBA | None) -> str:
        if not text_color:
            return ""
        return f"SetTextColor {text_color.value.as_rule_format()}"

    @staticmethod
    def set_background_color(background_color: theme.ColorsRGBA | None) -> str:
        if not background_color:
            return ""
        return f"SetBackgroundColor {background_color.value.as_rule_format()}"

    @staticmethod
    def set_border_color(border_color: theme.ColorsRGBA | None) -> str:
        if not border_color:
            return ""
        return f"SetBorderColor {border_color.value.as_rule_format()}"

    @staticmethod
    def set_font_size(label_font_size: int) -> str:
        return f"SetFontSize {str(label_font_size)}"

    @staticmethod
    def set_minimap_icon(minimap_icon: theme.MinimapIcon) -> str:
        if not minimap_icon.active:
            return ""
        return f"MinimapIcon {minimap_icon.as_rule_format()}"

    @staticmethod
    def set_ground_effect(ground_effect: theme.GroundEffect) -> str:
        if not ground_effect.active:
            return ""

        return f"PlayEffect {ground_effect.as_rule_format()}"

    @staticmethod
    def set_play_effect(beam_color: str, temporary: bool) -> str:
        if temporary:
            temp_filler: str = " Temp"
        else:
            temp_filler: str = ""
        return f"PlayEffect {beam_color}{temp_filler}"

    @staticmethod
    def set_notification(notification: theme.Notification) -> str:
        if not notification.active:
            return ""

        if notification.sound_id:
            return f"PlayAlertSound {notification.as_rule_format()}"

        return f"CustomAlertSound {notification.as_rule_format()}"

    @staticmethod
    def set_alert(sound_id: str, volume: int) -> str:
        return f"PlayAlertSound {sound_id} {str(volume)}"

    @staticmethod
    def set_custom_alert(custom_sound: str, volume: int) -> str:
        return f'CustomAlertSound "{custom_sound}" {str(volume)}'

    @staticmethod
    def set_rarity(rarities: Iterable[str]) -> str:
        formatted_rarities: str = RuleConstructor.collection_as_rule_format(
            rarities,
            use_quotation=False,
        )
        return f"Rarity {formatted_rarities}"

    @staticmethod
    def set_area_level(operator: str | None, area_level: int) -> str:
        formatted_operator: str = RuleConstructor.format_operator(operator)
        return f"AreaLevel {formatted_operator}{str(area_level)}"

    @staticmethod
    def set_waystone_tier(operator: str | None, waystone_tier: int) -> str:
        formatted_operator: str = RuleConstructor.format_operator(operator)
        return f"WaystoneTier {formatted_operator}{str(waystone_tier)}"

    @staticmethod
    def set_unidentified_item_tier(
        operator: str | None, unidentified_item_tier: int
    ) -> str:
        formatted_operator: str = RuleConstructor.format_operator(operator)
        return f"UnidentifiedItemTier {formatted_operator}{str(unidentified_item_tier)}"

    @staticmethod
    def set_corrupted(corrupted: bool) -> str:
        return f"Corrupted {str(corrupted)}"

    @staticmethod
    def set_twice_corrupted(twice_corrupted: bool) -> str:
        return f"TwiceCorrupted {str(twice_corrupted)}"

    @staticmethod
    def set_quality(operator: str | None, quality: int) -> str:
        formatted_operator: str = RuleConstructor.format_operator(operator)
        return f"Quality {formatted_operator}{str(quality)}"

    @staticmethod
    def set_stack_size(operator: str | None, stack_size: int) -> str:
        formatted_operator: str = RuleConstructor.format_operator(operator)
        return f"StackSize {formatted_operator}{str(stack_size)}"

    @staticmethod
    def set_gem_level(operator: str | None, gem_level: int) -> str:
        formatted_operator: str = RuleConstructor.format_operator(operator)
        return f"GemLevel {formatted_operator}{str(gem_level)}"

    @staticmethod
    def set_sockets(operator: str | None, sockets: int) -> str:
        formatted_operator: str = RuleConstructor.format_operator(operator)
        return f"Sockets {formatted_operator}{str(sockets)}"

    @staticmethod
    def set_item_level(operator: str | None, item_level: int) -> str:
        formatted_operator: str = RuleConstructor.format_operator(operator)
        return f"ItemLevel {formatted_operator}{str(item_level)}"

    # endregion

    @staticmethod
    def collection_as_rule_format(
        collection: Iterable[str], use_quotation: bool
    ) -> str:
        rule: str = ""

        for member in collection:
            if not rule:
                separator: str = ""
            else:
                separator: str = " "

            if use_quotation:
                quotation: str = '"'
            else:
                quotation: str = ""
            rule = f"{rule}{separator}{quotation}{member}{quotation}"

        return rule

    @staticmethod
    def format_operator(operator: str | None) -> str:
        return f"{operator} " if operator else ""
