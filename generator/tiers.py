import generator.theme_classes as theme

# region Tiers
GOD_TIER = theme.Tier(
    name="GOD",
    visible=True,
    label=theme.Label(
        size=45,
        text_color=theme.ColorsRGBA.WHITE,
        border_color=theme.ColorsRGBA.WHITE,
        background_color=theme.ColorsRGBA.BLACK,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.LARGE,
        color=theme.ColorsPreset.WHITE,
        shape=theme.Shapes.MOON,
    ),
    notification=theme.Notification(
        active=True,
        sound_id=None,
        custom_sound=theme.SFX_STEFAN_VERY_VALUABLE,
        volume=100,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.WHITE,
        temporary=False,
    ),
)

S_TIER = theme.Tier(
    name="S",
    visible=True,
    label=theme.Label(
        size=45,
        text_color=theme.ColorsRGBA.PINK,
        border_color=theme.ColorsRGBA.PINK,
        background_color=theme.ColorsRGBA.BLACK,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.LARGE,
        color=theme.ColorsPreset.PINK,
        shape=theme.Shapes.STAR,
    ),
    notification=theme.Notification(
        active=True,
        sound_id=None,
        custom_sound=theme.SFX_STEFAN_MAYBE_VALUABLE,
        volume=100,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.PINK,
        temporary=False,
    ),
)

A_TIER = theme.Tier(
    name="A",
    visible=True,
    label=theme.Label(
        size=45,
        text_color=theme.ColorsRGBA.YELLOW,
        border_color=theme.ColorsRGBA.YELLOW,
        background_color=theme.ColorsRGBA.TRANSPARENT_HEIGHTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.LARGE,
        color=theme.ColorsPreset.YELLOW,
        shape=theme.Shapes.CROSS,
    ),
    notification=theme.Notification(
        active=True,
        sound_id=1,
        custom_sound=None,
        volume=300,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.YELLOW,
        temporary=False,
    ),
)

B_TIER = theme.Tier(
    name="B",
    visible=True,
    label=theme.Label(
        size=40,
        text_color=theme.ColorsRGBA.RED,
        border_color=theme.ColorsRGBA.RED,
        background_color=theme.ColorsRGBA.TRANSPARENT_HEIGHTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.MEDIUM,
        color=theme.ColorsPreset.RED,
        shape=theme.Shapes.HEXAGON,
    ),
    notification=theme.Notification(
        active=True,
        sound_id=6,
        custom_sound=None,
        volume=300,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.RED,
        temporary=False,
    ),
)

C_TIER = theme.Tier(
    name="C",
    visible=True,
    label=theme.Label(
        size=35,
        text_color=theme.ColorsRGBA.GREEN,
        border_color=theme.ColorsRGBA.GREEN,
        background_color=theme.ColorsRGBA.TRANSPARENT_HEIGHTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.MEDIUM,
        color=theme.ColorsPreset.GREEN,
        shape=theme.Shapes.SQUARE,
    ),
    notification=theme.Notification(
        active=True,
        sound_id=3,
        custom_sound=None,
        volume=300,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.GREEN,
        temporary=False,
    ),
)

D_TIER = theme.Tier(
    name="D",
    visible=True,
    label=theme.Label(
        size=35,
        text_color=theme.ColorsRGBA.BLUE,
        border_color=theme.ColorsRGBA.BLUE,
        background_color=theme.ColorsRGBA.TRANSPARENT_HEIGHTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.SMALL,
        color=theme.ColorsPreset.BLUE,
        shape=theme.Shapes.TRIANGLE,
    ),
    notification=theme.Notification(
        active=True,
        sound_id=2,
        custom_sound=None,
        volume=300,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.BLUE,
        temporary=False,
    ),
)

E_TIER = theme.Tier(
    name="E",
    visible=False,
    label=theme.Label(
        size=35,
        text_color=theme.ColorsRGBA.BROWN,
        border_color=theme.ColorsRGBA.BROWN,
        background_color=theme.ColorsRGBA.TRANSPARENT_SIXTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=False,
        size=None,
        color=None,
        shape=None,
    ),
    notification=theme.Notification(
        active=False,
        sound_id=None,
        custom_sound=None,
        volume=None,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.BROWN,
        temporary=True,
    ),
)


UNIQUE = theme.Tier(
    name="Unique",
    visible=True,
    label=theme.Label(
        size=35,
        text_color=theme.ColorsRGBA.ORANGE,
        border_color=theme.ColorsRGBA.ORANGE,
        background_color=theme.ColorsRGBA.TRANSPARENT_SIXTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.SMALL,
        color=theme.ColorsPreset.ORANGE,
        shape=theme.Shapes.UPSIDEDOWNHOUSE,
    ),
    notification=theme.Notification(
        active=True,
        sound_id=2,
        custom_sound=None,
        volume=300,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.ORANGE,
        temporary=False,
    ),
)


GEAR = theme.Tier(
    name="Gear",
    visible=True,
    label=theme.Label(
        size=30,
        text_color=theme.ColorsRGBA.AZURE,
        border_color=theme.ColorsRGBA.AZURE,
        background_color=theme.ColorsRGBA.TRANSPARENT_SIXTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=False,
        size=None,
        color=None,
        shape=None,
    ),
    notification=theme.Notification(
        active=False,
        sound_id=None,
        custom_sound=None,
        volume=None,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.CYAN,
        temporary=True,
    ),
)


WAYSTONE = theme.Tier(
    name="Waystone",
    visible=True,
    label=theme.Label(
        size=30,
        text_color=theme.ColorsRGBA.PURPLE,
        border_color=theme.ColorsRGBA.PURPLE,
        background_color=theme.ColorsRGBA.TRANSPARENT_SIXTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.SMALL,
        color=theme.ColorsPreset.PURPLE,
        shape=theme.Shapes.SQUARE,
    ),
    notification=theme.Notification(
        active=True,
        sound_id=4,
        custom_sound=None,
        volume=300,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.PURPLE,
        temporary=True,
    ),
)

GOLD_BIG = theme.Tier(
    name="Gold Big Pile",
    visible=True,
    label=theme.Label(
        size=40,
        text_color=theme.ColorsRGBA.YELLOW,
        border_color=theme.ColorsRGBA.WHITE,
        background_color=theme.ColorsRGBA.TRANSPARENT_HEIGHTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.SMALL,
        color=theme.ColorsPreset.YELLOW,
        shape=theme.Shapes.CIRCLE,
    ),
    notification=theme.Notification(
        active=False,
        sound_id=None,
        custom_sound=None,
        volume=None,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.YELLOW,
        temporary=False,
    ),
)

GOLD_MEDIUM = theme.Tier(
    name="Gold Medium Pile",
    visible=True,
    label=theme.Label(
        size=35,
        text_color=theme.ColorsRGBA.WHITE,
        border_color=theme.ColorsRGBA.WHITE,
        background_color=theme.ColorsRGBA.TRANSPARENT_SIXTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.SMALL,
        color=theme.ColorsPreset.WHITE,
        shape=theme.Shapes.CIRCLE,
    ),
    notification=theme.Notification(
        active=False,
        sound_id=None,
        custom_sound=None,
        volume=None,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.WHITE,
        temporary=True,
    ),
)

GOLD_SMALL = theme.Tier(
    name="Gold Small Pile",
    visible=True,
    label=theme.Label(
        size=25,
        text_color=theme.ColorsRGBA.BROWN,
        border_color=None,
        background_color=theme.ColorsRGBA.TRANSPARENT_SIXTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=False,
        size=None,
        color=None,
        shape=None,
    ),
    notification=theme.Notification(
        active=False,
        sound_id=None,
        custom_sound=None,
        volume=None,
    ),
    ground_effect=theme.GroundEffect(
        active=False,
        color=None,
        temporary=False,
    ),
)


QUEST = theme.Tier(
    name="Quest",
    visible=True,
    label=theme.Label(
        size=35,
        text_color=theme.ColorsRGBA.CONTRAST_GREEN,
        border_color=None,
        background_color=theme.ColorsRGBA.TRANSPARENT_HEIGHTH,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.MEDIUM,
        color=theme.ColorsPreset.GREEN,
        shape=theme.Shapes.PENTAGON,
    ),
    notification=theme.Notification(
        active=True,
        sound_id=4,
        custom_sound=None,
        volume=300,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.GREEN,
        temporary=False,
    ),
)

ERROR = theme.Tier(
    name="Error",
    visible=True,
    label=theme.Label(
        size=45,
        text_color=theme.ColorsRGBA.BLACK,
        border_color=theme.ColorsRGBA.AZURE,
        background_color=theme.ColorsRGBA.CONTRAST_GREEN,
    ),
    minimap_icon=theme.MinimapIcon(
        active=True,
        size=theme.IconSizes.LARGE,
        color=theme.ColorsPreset.PURPLE,
        shape=theme.Shapes.DIAMOND,
    ),
    notification=theme.Notification(
        active=False,
        sound_id=None,
        custom_sound=None,
        volume=None,
    ),
    ground_effect=theme.GroundEffect(
        active=True,
        color=theme.ColorsPreset.PURPLE,
        temporary=False,
    ),
)
# endregion


CURRENCY_TIERS: list[theme.Tier] = [
    GOD_TIER,
    S_TIER,
    A_TIER,
    B_TIER,
    C_TIER,
    D_TIER,
    E_TIER,
]


ALL_TIERS: list[theme.Tier] = [
    GOD_TIER,
    S_TIER,
    A_TIER,
    B_TIER,
    C_TIER,
    D_TIER,
    E_TIER,
    UNIQUE,
    GEAR,
    WAYSTONE,
    GOLD_BIG,
    GOLD_MEDIUM,
    GOLD_SMALL,
    QUEST,
    ERROR,
]
