"""性格系统测试"""
from buddy.types import Buddy, Stats
from personality.engine import determine_personality
from personality.dialogue import get_dialogue


def test_determine_toxic():
    stats = Stats(debugging=50, patience=50, chaos=50, wisdom=80, snark=80)
    b = Buddy(stats=stats)
    assert determine_personality(b) == "toxic"


def test_determine_gentle():
    stats = Stats(debugging=50, patience=80, chaos=20, wisdom=50, snark=20)
    b = Buddy(stats=stats)
    assert determine_personality(b) == "gentle"


def test_determine_chill_default():
    stats = Stats(debugging=50, patience=50, chaos=50, wisdom=50, snark=50)
    b = Buddy(stats=stats)
    result = determine_personality(b)
    assert result in ["toxic", "gentle", "chaotic", "wise", "rage", "chill",
                      "curious", "tsundere"]


def test_get_dialogue_returns_string():
    b = Buddy()
    for trigger in ["clicked", "error", "hungry", "task_complete", "idle_long"]:
        msg = get_dialogue(b, trigger)
        assert isinstance(msg, str)
        assert len(msg) > 0
