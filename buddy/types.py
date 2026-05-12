"""Buddy 数据类型定义"""
from dataclasses import dataclass, field

from buddy.species import Rarity


@dataclass
class Stats:
    debugging: int = 50
    patience: int = 50
    chaos: int = 50
    wisdom: int = 50
    snark: int = 50


@dataclass
class Appearance:
    eye: str = "normal"
    hat: str = "none"
    shiny: bool = False


@dataclass
class Buddy:
    species: str = "cat"
    rarity: Rarity = Rarity.COMMON
    appearance: Appearance = field(default_factory=Appearance)
    stats: Stats = field(default_factory=Stats)
    name: str = ""
    personality: str = ""
    catchphrase: str = ""
    level: int = 1
    xp: int = 0
    energy: float = 100.0
    hatched_at: float = 0.0
