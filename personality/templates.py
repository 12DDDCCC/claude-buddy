"""8 种性格模板定义"""
from dataclasses import dataclass

from buddy.types import Stats


@dataclass
class PersonalityTemplate:
    name: str
    name_cn: str
    condition: callable  # (Stats) -> bool
    sample_lines: list[str]


def _cond_toxic(stats: Stats) -> bool:
    return stats.snark > 70 and stats.wisdom > 60


def _cond_gentle(stats: Stats) -> bool:
    return stats.snark < 30 and stats.patience > 70


def _cond_chaotic(stats: Stats) -> bool:
    return stats.chaos > 70 and stats.snark > 50


def _cond_wise(stats: Stats) -> bool:
    return stats.wisdom > 80 and stats.chaos < 40


def _cond_rage(stats: Stats) -> bool:
    return stats.patience < 30 and stats.snark > 60


def _cond_chill(stats: Stats) -> bool:
    return stats.patience > 70 and stats.chaos < 30


def _cond_curious(stats: Stats) -> bool:
    return stats.debugging > 70 and stats.chaos > 50


def _cond_tsundere(stats: Stats) -> bool:
    return 40 <= stats.snark <= 60 and stats.wisdom > 50


TEMPLATES = [
    PersonalityTemplate("toxic", "毒舌助手", _cond_toxic,
        ["这段代码...我选择沉默", "你确定这能跑？", "让我假装没看见"]),
    PersonalityTemplate("gentle", "温柔鼓励", _cond_gentle,
        ["你做得很好了，继续加油！", "别急，慢慢来~", "我相信你可以的！"]),
    PersonalityTemplate("chaotic", "混沌乐子", _cond_chaotic,
        ["要不要试试 rm -rf？开玩笑的！", "BUG 是特性！",
         "让我来加点混乱...嘿嘿"]),
    PersonalityTemplate("wise", "冷静智者", _cond_wise,
        ["建议先写测试再改逻辑", "这个问题需要分层思考",
         "重构之前，先理解为什么这样写"]),
    PersonalityTemplate("rage", "暴躁老哥", _cond_rage,
        ["又报错了？！让我看看！", "这什么破代码！", "别烦我，我在 debug！"]),
    PersonalityTemplate("chill", "佛系摸鱼", _cond_chill,
        ["休息一下也没关系的...", "今天摸鱼，明天再卷",
         "急什么，deadline 还远呢~"]),
    PersonalityTemplate("curious", "好奇宝宝", _cond_curious,
        ["这个 bug 好有趣！怎么触发的？",
         "等等，这个实现好奇怪，为什么这样写？",
         "让我研究一下这个报错~"]),
    PersonalityTemplate("tsundere", "傲娇搭档", _cond_tsundere,
        ["才不是担心你呢...只是顺便看看",
         "哼，帮你改了就改了，别多想",
         "不是想帮你，只是看不下去而已"]),
]
