"""PRNG 确定性测试"""
from buddy.prng import fnv1a_hash, mulberry32, create_rng


def test_fnv1a_deterministic():
    assert fnv1a_hash("hello") == fnv1a_hash("hello")
    assert fnv1a_hash("hello") != fnv1a_hash("world")


def test_mulberry32_deterministic():
    rng1 = mulberry32(42)
    rng2 = mulberry32(42)
    for _ in range(100):
        assert next(rng1) == next(rng2)


def test_mulberry32_range():
    rng = mulberry32(42)
    for _ in range(1000):
        v = next(rng)
        assert 0.0 <= v < 1.0


def test_create_rng_deterministic():
    rng1 = create_rng("user123")
    rng2 = create_rng("user123")
    for _ in range(50):
        assert next(rng1) == next(rng2)


def test_create_rng_different_users():
    rng1 = create_rng("user_A")
    rng2 = create_rng("user_B")
    vals1 = [next(rng1) for _ in range(10)]
    vals2 = [next(rng2) for _ in range(10)]
    assert vals1 != vals2


def test_create_rng_custom_salt():
    rng1 = create_rng("user123", salt="custom-salt")
    rng2 = create_rng("user123")  # default salt
    vals1 = [next(rng1) for _ in range(10)]
    vals2 = [next(rng2) for _ in range(10)]
    assert vals1 != vals2  # different salt → different sequence
