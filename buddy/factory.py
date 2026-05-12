"""BuddyFactory：确定性生成宠物"""
import time
import uuid

from buddy.prng import create_rng
from buddy.species import (
    SPECIES, RARITY_WEIGHTS, EYES, HATS,
    STAT_NAMES, STAT_MIN, STAT_MAX, SHINY_CHANCE, Rarity,
)
from buddy.types import Buddy, Stats, Appearance


class BuddyFactory:
    """确定性宠物生成工厂（无状态，所有方法为静态）"""

    @staticmethod
    def _pick_weighted(rng, items: dict) -> str:
        """按权重随机选择"""
        total = sum(items.values())
        r = next(rng) * total
        cumulative = 0
        for key, weight in items.items():
            cumulative += weight
            if r < cumulative:
                return key
        return list(items.keys())[-1]

    @staticmethod
    def _pick_from_list(rng, items: list) -> str:
        """从列表中随机选择"""
        idx = int(next(rng) * len(items))
        return items[min(idx, len(items) - 1)]

    @staticmethod
    def hatch(user_id: str) -> Buddy:
        """根据 user_id 确定性生成宠物"""
        rng = create_rng(user_id)

        rarity_str = BuddyFactory._pick_weighted(rng, RARITY_WEIGHTS)
        rarity = Rarity(rarity_str)
        species = BuddyFactory._pick_from_list(rng, SPECIES)
        eye = BuddyFactory._pick_from_list(rng, EYES)
        hat = BuddyFactory._pick_from_list(rng, HATS)
        shiny = next(rng) < SHINY_CHANCE

        stats = Stats(**{
            name: int(next(rng) * (STAT_MAX - STAT_MIN + 1)) + STAT_MIN
            for name in STAT_NAMES
        })

        return Buddy(
            species=species,
            rarity=rarity,
            appearance=Appearance(eye=eye, hat=hat, shiny=shiny),
            stats=stats,
            name="",
            personality="",
            catchphrase="",
            level=1,
            xp=0,
            energy=100.0,
            hatched_at=time.time(),
        )

    @staticmethod
    def hatch_random() -> Buddy:
        """生成完全随机的宠物（用于收集系统）"""
        return BuddyFactory.hatch(str(uuid.uuid4()))
