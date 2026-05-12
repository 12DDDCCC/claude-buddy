"""集成测试：验证多系统协作"""
import os
import tempfile
from pathlib import Path

from core.event_bus import EventBus
from buddy.factory import BuddyFactory
from buddy.types import Buddy
from buddy.species import Rarity, SPECIES
from growth.system import GrowthSystem
from growth.formulas import level_xp, growth_stage
from personality.engine import determine_personality
from personality.dialogue import get_dialogue
from persistence.database import init_db, save_buddy, load_buddy
from persistence.save_manager import SaveManager
from render.animation import AnimationController, PetState


class TestFullLifecycle:
    """Test complete pet lifecycle: hatch -> grow -> personality -> save -> load"""

    def test_hatch_and_personality(self):
        """孵化后应自动判定性格"""
        factory = BuddyFactory()
        buddy = factory.hatch("lifecycle_user")
        personality = determine_personality(buddy)
        assert personality != ""
        assert personality in [
            "toxic", "gentle", "chaotic", "wise",
            "rage", "chill", "curious", "tsundere",
        ]

    def test_growth_and_level_up(self):
        """养成系统应正确升级"""
        bus = EventBus()
        gs = GrowthSystem(bus)
        factory = BuddyFactory()
        buddy = factory.hatch("growth_user")

        events = []
        bus.on("level_up", lambda d: events.append(d))

        # Add enough XP to level up
        gs.add_xp(buddy, level_xp(1) + 50)
        assert buddy.level >= 2
        assert len(events) >= 1

    def test_save_and_load_cycle(self):
        """保存后加载应恢复所有数据"""
        db_path = Path(tempfile.mktemp(suffix=".db"))
        try:
            init_db(db_path)
            factory = BuddyFactory()
            buddy = factory.hatch("save_user")
            buddy.name = "TestPet"
            buddy.level = 5
            save_buddy("save_user", buddy, db_path)

            loaded = load_buddy("save_user", db_path)
            assert loaded is not None
            assert loaded.name == "TestPet"
            assert loaded.level == 5
            assert loaded.species == buddy.species
            assert loaded.stats.debugging == buddy.stats.debugging
        finally:
            if db_path.exists():
                db_path.unlink()

    def test_dialogue_for_all_triggers(self):
        """所有触发条件都应返回有效对话"""
        factory = BuddyFactory()
        buddy = factory.hatch("dialogue_user")
        buddy.personality = determine_personality(buddy)

        triggers = [
            "clicked", "error", "hungry",
            "task_complete", "idle_long", "level_up", "coding_long",
        ]
        for trigger in triggers:
            msg = get_dialogue(buddy, trigger)
            assert isinstance(msg, str)
            assert len(msg) > 0, f"Empty dialogue for trigger: {trigger}"

    def test_animation_state_changes(self):
        """动画状态应正确切换"""
        ctrl = AnimationController()
        assert ctrl.state == PetState.IDLE

        ctrl.set_state(PetState.THINKING)
        assert ctrl.state == PetState.THINKING

        ctrl.set_state(PetState.CELEBRATING)
        assert ctrl.state == PetState.CELEBRATING

        # Switching back should reset frame
        ctrl.set_state(PetState.IDLE)
        assert ctrl.state == PetState.IDLE
        assert ctrl.frame == 0

    def test_energy_decay_and_feed(self):
        """能量衰减和喂食应正常工作"""
        bus = EventBus()
        gs = GrowthSystem(bus)
        factory = BuddyFactory()
        buddy = factory.hatch("energy_user")
        initial_energy = buddy.energy

        # Decay: simulate 1 hour of dt (3600 seconds)
        gs.update_energy(buddy, 3600)
        assert buddy.energy < initial_energy

        # Feed
        energy_before_feed = buddy.energy
        gs.feed(buddy, 20.0)
        assert buddy.energy == min(100.0, energy_before_feed + 20.0)

    def test_deterministic_hatch(self):
        """相同 user_id 应生成完全相同的宠物"""
        factory = BuddyFactory()
        b1 = factory.hatch("deterministic_user")
        b2 = factory.hatch("deterministic_user")

        assert b1.species == b2.species
        assert b1.rarity == b2.rarity
        assert b1.appearance.eye == b2.appearance.eye
        assert b1.appearance.hat == b2.appearance.hat
        assert b1.appearance.shiny == b2.appearance.shiny
        assert b1.stats.debugging == b2.stats.debugging
        assert b1.stats.patience == b2.stats.patience

    def test_growth_stages(self):
        """成长阶段应正确判定"""
        assert growth_stage(1) == "baby"
        assert growth_stage(5) == "baby"
        assert growth_stage(6) == "growing"
        assert growth_stage(15) == "growing"
        assert growth_stage(16) == "mature"
        assert growth_stage(30) == "mature"
        assert growth_stage(31) == "legend"

    def test_all_species_can_hatch(self):
        """所有物种都应能正常孵化（至少不会报错）"""
        factory = BuddyFactory()
        species_seen = set()
        for i in range(50):
            buddy = factory.hatch(f"species_test_{i}")
            assert buddy.species in SPECIES
            species_seen.add(buddy.species)
        # With 50 random users, we should see at least 5 different species
        assert len(species_seen) >= 5
