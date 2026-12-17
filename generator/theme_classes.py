from dataclasses import dataclass
from enum import IntEnum, StrEnum, Enum

SFX_STEFAN_VERY_VALUABLE: str = "Stefan Gold_6veryvaluable.mp3"
SFX_STEFAN_MAYBE_VALUABLE: str = "Stefan Gold_1maybevaluable.mp3"


@dataclass(frozen=True)
class RGBA:
    red: int
    green: int
    blue: int
    alpha: int

    def as_rule_format(self) -> str:
        return f"{self.red} {self.green} {self.blue} {self.alpha}"


@dataclass(frozen=True)
class Label:
    size: int
    text_color: ColorsRGBA | None
    border_color: ColorsRGBA | None
    background_color: ColorsRGBA | None


@dataclass(frozen=True)
class MinimapIcon:
    active: bool
    size: IconSizes | None
    color: ColorsPreset | None
    shape: Shapes | None

    def as_rule_format(self) -> str:
        return f"{self.size} {self.color} {self.shape}"


@dataclass(frozen=True)
class Notification:
    active: bool
    sound_id: int | None
    custom_sound: str | None
    volume: int | None

    def as_rule_format(self) -> str:
        sound_to_use: str = ""

        if self.sound_id:
            sound_to_use = str(self.sound_id)
        if self.custom_sound:
            sound_to_use = f'"{self.custom_sound}"'

        if not sound_to_use:
            raise Exception("Sound not found in Notification")

        return f"{sound_to_use} {str(self.volume)}"


@dataclass(frozen=True)
class GroundEffect:
    active: bool
    color: ColorsPreset | None
    temporary: bool | None

    def as_rule_format(self) -> str:
        if self.temporary:
            temp_marker: str = " Temp"
        else:
            temp_marker: str = ""

        return f"{self.color}{temp_marker}"


@dataclass(frozen=True)
class Tier:
    name: str
    visible: bool
    label: Label
    minimap_icon: MinimapIcon
    notification: Notification
    ground_effect: GroundEffect


class ColorsRGBA(Enum):
    RED = RGBA(255, 73, 53, 255)
    GREEN = RGBA(120, 223, 118, 255)
    BLUE = RGBA(104, 146, 253, 255)

    PINK = RGBA(251, 166, 254, 255)
    YELLOW = RGBA(255, 209, 74, 255)
    BROWN = RGBA(220, 175, 132, 255)
    ORANGE = RGBA(255, 130, 55, 255)
    AZURE = RGBA(151, 255, 233, 255)
    PURPLE = RGBA(201, 142, 255, 255)

    BLACK = RGBA(0, 0, 0, 255)
    WHITE = RGBA(255, 255, 255, 255)
    GREY = RGBA(128, 128, 128, 255)

    CONTRAST_GREEN = RGBA(74, 230, 58, 255)

    TRANSPARENT_HEIGHTH = RGBA(0, 0, 0, 204)
    TRANSPARENT_SIXTH = RGBA(0, 0, 0, 153)
    TRANSPARENT = RGBA(0, 0, 0, 0)


class ColorsPreset(StrEnum):
    BLUE = "Blue"
    GREEN = "Green"
    BROWN = "Brown"
    RED = "Red"
    WHITE = "White"
    YELLOW = "Yellow"
    CYAN = "Cyan"
    GREY = "Grey"
    ORANGE = "Orange"
    PINK = "Pink"
    PURPLE = "Purple"


class Shapes(StrEnum):
    CIRCLE = "Circle"
    DIAMOND = "Diamond"
    HEXAGON = "Hexagon"
    SQUARE = "Square"
    STAR = "Star"
    TRIANGLE = "Triangle"
    CROSS = "Cross"
    MOON = "Moon"
    RAINDROP = "Raindrop"
    KITE = "Kite"
    PENTAGON = "Pentagon"
    UPSIDEDOWNHOUSE = "UpsideDownHouse"


class IconSizes(IntEnum):
    LARGE = 0
    MEDIUM = 1
    SMALL = 2


class Rarities(StrEnum):
    NORMAL = "Normal"
    MAGIC = "Magic"
    RARE = "Rare"
    UNIQUE = "Unique"


class ItemClass(StrEnum):
    AMULETS = "Amulets"
    AUGMENT = "Augment"
    BELTS = "Belts"
    BODY_ARMOURS = "Body Armours"
    BOOTS = "Boots"
    BOWS = "Bows"
    BUCKLERS = "Bucklers"
    CHARMS = "Charms"
    COIN = "Coin"
    CREST_SHIELDS = "Crest Shields"
    CROSSBOWS = "Crossbows"
    DAGGERS = "Daggers"
    EXPEDITION_LOGBOOK = "Expedition Logbook"
    FISHING_RODS = "Fishing Rods"
    FOCI = "Foci"
    GLOVES = "Gloves"
    HELMETS = "Helmets"
    INCUBATORS = "Incubators"
    INSTANCE_LOCAL_ITEMS = "Instance Local Items"
    JEWELS = "Jewels"
    LIFE_FLASKS = "Life Flasks"
    MANA_FLASKS = "Mana Flasks"
    MAP_FRAGMENTS = "Map Fragments"
    OMEN = "Omen"
    ONE_HAND_MACES = "One Hand Maces"
    ONE_HAND_SWORDS = "One Hand Swords"
    PINNACLE_KEYS = "Pinnacle Keys"
    QUARTERSTAVES = "Quarterstaves"
    QUEST_ITEMS = "Quest Items"
    QUIVERS = "Quivers"
    RELICS = "Relics"
    RINGS = "Rings"
    SCEPTRES = "Sceptres"
    SKILL_GEMS = "Skill Gems"
    SPEARS = "Spears"
    STACKABLE_CURRENCY = "Stackable Currency"
    STAVES = "Staves"
    SUPPORT_GEMS = "Support Gems"
    TABLET = "Tablet"
    TALISMANS = "Talismans"
    TARGES = "Targes"
    TOWER_SHIELDS = "Tower Shields"
    TRAPS = "Traps"
    TWO_HAND_MACES = "Two Hand Maces"
    TWO_HAND_SWORDS = "Two Hand Swords"
    VAULT_KEYS = "Vault Keys"
    WANDS = "Wands"
    WAYSTONES = "Waystones"
    WOMBGIFTS = "Wombgifts"


ITEMS_1_SOCKETS_MAX: list[str] = [
    ItemClass.BOOTS,
    ItemClass.BUCKLERS,
    ItemClass.CREST_SHIELDS,
    ItemClass.DAGGERS,
    ItemClass.FOCI,
    ItemClass.GLOVES,
    ItemClass.HELMETS,
    ItemClass.ONE_HAND_MACES,
    ItemClass.ONE_HAND_SWORDS,
    ItemClass.SCEPTRES,
    ItemClass.SPEARS,
    ItemClass.TARGES,
    ItemClass.TOWER_SHIELDS,
]

ITEMS_2_SOCKETS_MAX: list[str] = [
    ItemClass.BODY_ARMOURS,
    ItemClass.BOWS,
    ItemClass.CROSSBOWS,
    ItemClass.QUARTERSTAVES,
    ItemClass.STAVES,
    ItemClass.TALISMANS,
    ItemClass.TRAPS,
    ItemClass.TWO_HAND_MACES,
    ItemClass.TWO_HAND_SWORDS,
]
