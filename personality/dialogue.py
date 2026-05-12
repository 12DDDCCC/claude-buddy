"""对话库 + 触发条件"""
import random

from buddy.types import Buddy

DIALOGUE_POOLS = {
    "coding_long": [
        "已经写了很久了，休息一下吧~",
        "你的眼睛还好吗？",
        "要不要喝口水？",
    ],
    "task_complete": [
        "太棒了！任务完成！",
        "干得漂亮！",
        "又一个任务搞定了~",
    ],
    "error": [
        "出错了...要我帮忙看看吗？",
        "别灰心，bug 总是有的",
        "深呼吸，我们一起来排查",
    ],
    "idle_long": [
        "...好无聊啊",
        "你在吗？",
        "我在这等你呢~",
    ],
    "level_up": [
        "升级了！感觉变强了！",
        "耶！又升级了~",
        "成长的感觉真好！",
    ],
    "hungry": [
        "好饿...能喂我一下吗？",
        "能量不足了...",
        "快没力气了...",
    ],
    "clicked": [
        "嘿！别戳我！",
        "干嘛~",
        "你好呀！",
    ],
}


def get_dialogue(buddy: Buddy, trigger: str) -> str:
    """根据触发条件和性格获取对话"""
    pool = DIALOGUE_POOLS.get(trigger, ["..."])
    if buddy.personality and trigger in ("clicked", "error", "hungry"):
        from personality.templates import TEMPLATES
        for tmpl in TEMPLATES:
            if tmpl.name == buddy.personality:
                if trigger == "error" and tmpl.sample_lines:
                    return random.choice(tmpl.sample_lines)
                if trigger == "hungry" and tmpl.sample_lines:
                    return random.choice(tmpl.sample_lines)
    return random.choice(pool)
