"""性格引擎：根据属性判定性格"""
from buddy.types import Buddy
from personality.templates import TEMPLATES


def determine_personality(buddy: Buddy) -> str:
    """根据属性判定性格，返回模板名称"""
    for tmpl in TEMPLATES:
        if tmpl.condition(buddy.stats):
            return tmpl.name
    return "chill"  # 默认佛系


def get_template(name: str):
    """按名称获取性格模板"""
    for tmpl in TEMPLATES:
        if tmpl.name == name:
            return tmpl
    return TEMPLATES[-1]  # fallback
