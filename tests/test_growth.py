"""养成系统测试"""
from growth.formulas import level_xp, hunger_decay_per_second, growth_stage
from growth.system import GrowthSystem
from buddy.types import Buddy, Stats
from buddy.species import Rarity
from core.event_bus import EventBus


def test_level_xp_increasing():
    assert level_xp(1) < level_xp(2) < level_xp(10)


def test_level_xp_values():
    assert level_xp(1) == 50
    assert level_xp(10) == int(50 * 10**1.5)


def test_hunger_decay():
    decay = hunger_decay_per_second()
    assert decay > 0
    # 3天应衰减完100
    assert abs(decay * 3 * 24 * 3600 - 100.0) < 0.01


def test_growth_stage():
    assert growth_stage(1) == "baby"
    assert growth_stage(5) == "baby"
    assert growth_stage(6) == "growing"
    assert growth_stage(15) == "growing"
    assert growth_stage(16) == "mature"
    assert growth_stage(30) == "mature"
    assert growth_stage(31) == "legend"


def test_add_xp_level_up():
    bus = EventBus()
    gs = GrowthSystem(bus)
    events = []
    bus.on("level_up", lambda d: events.append(d))

    buddy = Buddy(level=1, xp=0, rarity=Rarity.COMMON)
    gs.add_xp(buddy, level_xp(1) + 10)
    assert buddy.level == 2
    assert buddy.xp == 10
    assert len(events) == 1


def test_energy_decay():
    bus = EventBus()
    gs = GrowthSystem(bus)
    buddy = Buddy(energy=100.0)
    gs.update_energy(buddy, 60.0)  # 60秒
    assert buddy.energy < 100.0
    assert buddy.energy > 0


def test_feed():
    bus = EventBus()
    gs = GrowthSystem(bus)
    buddy = Buddy(energy=50.0)
    gs.feed(buddy, 30.0)
    assert buddy.energy == 80.0
    gs.feed(buddy, 50.0)
    assert buddy.energy == 100.0  # cap
