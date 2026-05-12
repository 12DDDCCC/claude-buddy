"""BuddyFactory deterministic generation tests"""
from buddy.factory import BuddyFactory
from buddy.species import SPECIES, EYES, HATS, STAT_MIN, STAT_MAX, Rarity, RARITY_WEIGHTS


def test_hatch_deterministic():
    """Same user_id produces identical Buddy (all fields match)"""
    factory = BuddyFactory()
    b1 = factory.hatch("user_test_123")
    b2 = factory.hatch("user_test_123")
    assert b1.species == b2.species
    assert b1.rarity == b2.rarity
    assert b1.appearance.eye == b2.appearance.eye
    assert b1.appearance.hat == b2.appearance.hat
    assert b1.appearance.shiny == b2.appearance.shiny
    assert b1.stats.debugging == b2.stats.debugging
    assert b1.stats.patience == b2.stats.patience
    assert b1.stats.chaos == b2.stats.chaos
    assert b1.stats.wisdom == b2.stats.wisdom
    assert b1.stats.snark == b2.stats.snark


def test_hatch_different_users():
    """Different user_ids produce different Buddies"""
    factory = BuddyFactory()
    b1 = factory.hatch("user_A")
    b2 = factory.hatch("user_B")
    # At least one field should differ
    different = (
        b1.species != b2.species
        or b1.rarity != b2.rarity
        or b1.appearance.eye != b2.appearance.eye
        or b1.stats.debugging != b2.stats.debugging
    )
    assert different


def test_hatch_valid_rarity():
    """Rarity is one of the valid tier names"""
    factory = BuddyFactory()
    b = factory.hatch("any_user")
    assert isinstance(b.rarity, Rarity)


def test_hatch_valid_species():
    """Species is in SPECIES list"""
    factory = BuddyFactory()
    b = factory.hatch("any_user")
    assert b.species in SPECIES


def test_hatch_valid_eyes():
    """Eye style is in EYES list"""
    factory = BuddyFactory()
    b = factory.hatch("any_user")
    assert b.appearance.eye in EYES


def test_hatch_valid_hat():
    """Hat is in HATS list"""
    factory = BuddyFactory()
    b = factory.hatch("any_user")
    assert b.appearance.hat in HATS


def test_hatch_stats_range():
    """All stats are between STAT_MIN and STAT_MAX"""
    factory = BuddyFactory()
    b = factory.hatch("any_user")
    for attr in ["debugging", "patience", "chaos", "wisdom", "snark"]:
        v = getattr(b.stats, attr)
        assert STAT_MIN <= v <= STAT_MAX, f"{attr}={v} not in [{STAT_MIN},{STAT_MAX}]"


def test_hatch_initial_state():
    """Level=1, xp=0, energy=100.0, name=''"""
    factory = BuddyFactory()
    b = factory.hatch("any_user")
    assert b.level == 1
    assert b.xp == 0
    assert b.energy == 100.0
    assert b.name == ""
    assert b.personality == ""
    assert b.catchphrase == ""


def test_hatch_random_unique():
    """Two calls to hatch_random() produce different pets"""
    factory = BuddyFactory()
    b1 = factory.hatch_random()
    b2 = factory.hatch_random()
    different = (
        b1.species != b2.species
        or b1.rarity != b2.rarity
        or b1.stats.debugging != b2.stats.debugging
    )
    assert different
