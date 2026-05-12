"""确定性伪随机数生成器：FNV-1a Hash + Mulberry32 PRNG"""


def fnv1a_hash(data: str) -> int:
    """FNV-1a 32-bit hash"""
    FNV_OFFSET = 2166136261
    FNV_PRIME = 16777619
    h = FNV_OFFSET
    for byte in data.encode("utf-8"):
        h ^= byte
        h = (h * FNV_PRIME) & 0xFFFFFFFF
    return h


def mulberry32(seed: int):
    """Mulberry32 PRNG generator, yields float in [0, 1)"""
    state = seed & 0xFFFFFFFF
    while True:
        state = (state + 0x6D2B79F5) & 0xFFFFFFFF
        t = state
        t = ((t ^ (t >> 15)) * t) & 0xFFFFFFFF
        t = ((t ^ (t >> 7)) * t) & 0xFFFFFFFF
        t = (t ^ (t >> 12)) & 0xFFFFFFFF
        t = (t ^ (t >> 13)) & 0xFFFFFFFF
        t = (t ^ (t >> 16)) & 0xFFFFFFFF
        yield t / 0xFFFFFFFF


def create_rng(user_id: str, salt: str = "friend-2026-401"):
    """从 userID + salt 创建确定性 PRNG"""
    combined = f"{user_id}{salt}"
    seed = fnv1a_hash(combined)
    return mulberry32(seed)
