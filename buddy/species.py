"""物种、稀有度、外观常量定义"""
from enum import Enum


class Rarity(Enum):
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"


RARITY_WEIGHTS = {
    Rarity.COMMON: 60,
    Rarity.UNCOMMON: 25,
    Rarity.RARE: 10,
    Rarity.EPIC: 4,
    Rarity.LEGENDARY: 1,
}

RARITY_COLORS = {
    Rarity.COMMON: (200, 200, 200),
    Rarity.UNCOMMON: (30, 200, 30),
    Rarity.RARE: (30, 100, 255),
    Rarity.EPIC: (160, 30, 240),
    Rarity.LEGENDARY: (255, 200, 0),
}

SPECIES = [
    "duck", "goose", "cat", "dragon", "octopus", "owl",
    "penguin", "turtle", "snail", "axolotl", "capybara", "rabbit",
    "ghost", "blob", "chonk",
    "cactus", "robot", "mushroom",
]

EYES = ["normal", "big", "narrow", "star", "heart", "heterochromia"]

EYE_CHARS = {
    "normal": ("\u25cb", "\u25cb"),
    "big": ("\u25c9", "\u25c9"),
    "narrow": ("-", "-"),
    "star": ("\u2606", "\u2606"),
    "heart": ("\u2665", "\u2665"),
    "heterochromia": ("\u25c9", "\u2606"),
}

HATS = ["none", "crown", "wizard", "chef", "bow", "helmet", "party", "halo"]

HAT_CHARS = {
    "none": "",
    "crown": "\u265b",
    "wizard": "\u25b3",
    "chef": "\u2302",
    "bow": "\u25c8",
    "helmet": "\u25a1",
    "party": "\u25b2",
    "halo": "\u25cb",
}

STAT_NAMES = ["debugging", "patience", "chaos", "wisdom", "snark"]
STAT_MIN = 20
STAT_MAX = 100

SHINY_CHANCE = 0.01

RARITY_COLORS = {
    Rarity.COMMON: (200, 200, 200),
    Rarity.UNCOMMON: (100, 255, 100),
    Rarity.RARE: (100, 150, 255),
    Rarity.EPIC: (180, 100, 255),
    Rarity.LEGENDARY: (255, 215, 0),
}
