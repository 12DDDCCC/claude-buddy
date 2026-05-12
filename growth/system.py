"""养成系统：经验、等级、饥饿、属性成长"""
import random

from buddy.types import Buddy, Stats
from buddy.species import STAT_NAMES
from growth.formulas import level_xp, hunger_decay_per_second
from core.event_bus import EventBus


class GrowthSystem:
    def __init__(self, bus: EventBus):
        self._bus = bus

    def add_xp(self, buddy: Buddy, amount: int):
        """增加经验，检查升级"""
        buddy.xp += amount
        while buddy.xp >= level_xp(buddy.level):
            buddy.xp -= level_xp(buddy.level)
            self._level_up(buddy)

    def _level_up(self, buddy: Buddy):
        """升级：等级+1，随机提升属性"""
        buddy.level += 1
        stat = self._pick_stat_to_grow(buddy.stats)
        gain = random.randint(1, 3)
        current = getattr(buddy.stats, stat)
        setattr(buddy.stats, stat, min(100, current + gain))
        self._bus.emit("level_up", {"level": buddy.level, "stat": stat, "gain": gain})

    def _pick_stat_to_grow(self, stats: Stats) -> str:
        """根据性格倾向选择提升的属性"""
        weights = []
        for name in STAT_NAMES:
            v = getattr(stats, name)
            weights.append(v + 10)  # 高属性更易提升
        total = sum(weights)
        r = random.random() * total
        cumulative = 0
        for i, w in enumerate(weights):
            cumulative += w
            if r < cumulative:
                return STAT_NAMES[i]
        return STAT_NAMES[-1]

    def update_energy(self, buddy: Buddy, dt: float):
        """每帧更新能量衰减"""
        decay = hunger_decay_per_second() * dt
        buddy.energy = max(0.0, buddy.energy - decay)
        if buddy.energy <= 0:
            self._bus.emit("pet_died", None)

    def feed(self, buddy: Buddy, amount: float = 20.0):
        """喂食增加能量"""
        buddy.energy = min(100.0, buddy.energy + amount)
        self._bus.emit("pet_fed", {"energy": buddy.energy})

    def is_dead(self, buddy: Buddy) -> bool:
        return buddy.energy <= 0
