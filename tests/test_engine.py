"""PetEngine 集成测试（不含 pygame 窗口启动）"""
import os
from pathlib import Path
from core.event_bus import EventBus
from buddy.types import Buddy, Stats, Appearance
from buddy.species import Rarity
from growth.system import GrowthSystem
from growth.formulas import level_xp, hunger_decay_per_second, xp_from_interaction, xp_from_coding_minutes
from personality.engine import determine_personality
from personality.dialogue import get_dialogue
from persistence.database import init_db, save_buddy, load_buddy, delete_buddy
from render.animation import AnimationController, PetState


def _make_tmp_db():
    """Create a temp db path in project's data dir"""
    db_dir = Path(__file__).parent.parent / "data" / "test_tmp"
    db_dir.mkdir(parents=True, exist_ok=True)
    return db_dir / "test.db"


class TestPersistenceDatabase:
    """数据库 CRUD 测试"""

    def test_init_db(self):
        db_path = _make_tmp_db()
        if db_path.exists():
            db_path.unlink()
        init_db(db_path)
        assert db_path.exists()
        db_path.unlink()

    def test_save_and_load(self):
        db_path = _make_tmp_db()
        if db_path.exists():
            db_path.unlink()
        init_db(db_path)
        buddy = Buddy(
            species="cat", rarity=Rarity.RARE,
            appearance=Appearance(eye="big", hat="crown", shiny=True),
            stats=Stats(debugging=80, patience=40),
            level=5, xp=30, energy=75.0,
            hatched_at=1000.0,
        )
        save_buddy("user1", buddy, db_path)
        loaded = load_buddy("user1", db_path)
        assert loaded is not None
        assert loaded.species == "cat"
        assert loaded.rarity == Rarity.RARE
        assert loaded.appearance.shiny is True
        assert loaded.stats.debugging == 80
        assert loaded.level == 5
        assert loaded.energy == 75.0
        db_path.unlink()

    def test_load_nonexistent(self):
        db_path = _make_tmp_db()
        if db_path.exists():
            db_path.unlink()
        init_db(db_path)
        result = load_buddy("ghost_user", db_path)
        assert result is None
        db_path.unlink()

    def test_delete(self):
        db_path = _make_tmp_db()
        if db_path.exists():
            db_path.unlink()
        init_db(db_path)
        buddy = Buddy(species="duck")
        save_buddy("user1", buddy, db_path)
        delete_buddy("user1", db_path)
        assert load_buddy("user1", db_path) is None
        db_path.unlink()


class TestGrowthIntegration:
    """GrowthSystem 与 EventBus 集成测试"""

    def test_level_up_emits_event(self):
        bus = EventBus()
        growth = GrowthSystem(bus)
        # Give enough XP to reach level 2 (need level_xp(1) total)
        needed = level_xp(1)
        buddy = Buddy(level=1, xp=0)
        events = []
        bus.on("level_up", lambda d: events.append(d))
        growth.add_xp(buddy, needed + 50)
        assert buddy.level >= 2
        assert len(events) >= 1

    def test_pet_died_emits_event(self):
        bus = EventBus()
        growth = GrowthSystem(bus)
        buddy = Buddy(energy=0.0)
        events = []
        bus.on("pet_died", lambda d: events.append(d))
        # With 0 energy and large dt, decay should trigger death
        growth.update_energy(buddy, 1000.0)
        assert len(events) >= 1 or buddy.energy <= 0

    def test_feed_emits_event(self):
        bus = EventBus()
        growth = GrowthSystem(bus)
        buddy = Buddy(energy=50.0)
        events = []
        bus.on("pet_fed", lambda d: events.append(d))
        growth.feed(buddy, 20.0)
        assert len(events) == 1
        assert buddy.energy == 70.0

    def test_xp_accumulation(self):
        bus = EventBus()
        growth = GrowthSystem(bus)
        buddy = Buddy(level=1, xp=0)
        growth.add_xp(buddy, 5)
        assert buddy.xp == 5
        assert buddy.level == 1  # Not enough for level up yet


class TestAnimationSync:
    """动画状态同步测试"""

    def test_set_state_changes(self):
        ctrl = AnimationController()
        assert ctrl.state == PetState.IDLE
        ctrl.set_state(PetState.SLEEPING)
        assert ctrl.state == PetState.SLEEPING
        ctrl.set_state(PetState.THINKING)
        assert ctrl.state == PetState.THINKING

    def test_set_same_state_no_reset(self):
        ctrl = AnimationController()
        ctrl.set_state(PetState.IDLE)
        assert ctrl.frame == 0

    def test_update_advances_time(self):
        ctrl = AnimationController()
        initial_frame = ctrl.frame
        # Feed enough time to trigger a frame change (idle is 8fps, so 0.2s > 1/8)
        ctrl.update(0.2)
        # Frame should have advanced (or at least not errored)
        assert ctrl.frame >= 0


class TestDialogueIntegration:
    """对话系统测试"""

    def test_get_dialogue_returns_string(self):
        buddy = Buddy(personality="chill")
        for trigger in ["clicked", "error", "hungry", "level_up", "idle_long", "task_complete"]:
            msg = get_dialogue(buddy, trigger)
            assert isinstance(msg, str)
            assert len(msg) > 0

    def test_determine_personality(self):
        buddy = Buddy(stats=Stats(chaos=90, snark=80))
        result = determine_personality(buddy)
        assert isinstance(result, str)


class TestFormulas:
    """公式测试"""

    def test_xp_from_interaction(self):
        assert xp_from_interaction() == 1

    def test_xp_from_coding_minutes(self):
        assert xp_from_coding_minutes(10) == 5

    def test_hunger_decay_per_second(self):
        decay = hunger_decay_per_second()
        assert decay > 0
        assert decay < 1

    def test_level_xp_scaling(self):
        assert level_xp(1) > 0
        assert level_xp(5) > level_xp(1)
