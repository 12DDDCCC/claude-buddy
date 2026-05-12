"""养成公式"""
import math


def level_xp(level: int) -> int:
    """升到下一级所需经验"""
    return int(50 * (level ** 1.5))


def hunger_decay_per_second(max_energy: float = 100.0, days_to_zero: float = 3.0) -> float:
    """每秒能量衰减量，约3天从满血到零"""
    return max_energy / (days_to_zero * 24 * 3600)


def xp_from_coding_minutes(minutes: float) -> int:
    """编码时长 → XP"""
    return int(minutes / 10 * 5)


def xp_from_tokens(tokens: int) -> int:
    """Token 消耗 → XP"""
    return int(tokens / 1000 * 3)


def xp_from_task_complete() -> int:
    """任务完成 → XP"""
    return 10


def xp_from_interaction() -> int:
    """宠物互动 → XP"""
    return 1


def xp_from_online_hours(hours: float) -> int:
    """连续在线 → XP"""
    return int(hours * 8)


def growth_stage(level: int) -> str:
    """等级 → 成长阶段"""
    if level <= 5:
        return "baby"
    elif level <= 15:
        return "growing"
    elif level <= 30:
        return "mature"
    else:
        return "legend"
