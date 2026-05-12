"""Cactus 物种像素数据 — 可爱仙人掌，带花盆和花朵

仙人掌物种——一个可爱的仙人掌坐在陶土花盆里。
身体用B(主色)/D(暗色)/L(亮色)表示，花朵用S，花盆用A(棕)/H(暗棕)。
眼睛和嘴巴由叠加层处理。
每帧必须恰好32行，每行恰好32个字符。
"""
from render.pixel_data._base import make_palette

# ── 调色板 ──
PALETTE = make_palette(
    body_rgb=(80, 140, 220),
    extras={
        'S': (200, 60, 60),   # flower red
        'A': (120, 80, 40),   # pot brown
        'H': (90, 60, 30),    # pot dark
    },
)

# ── 偏移量 ──
EYE_OFFSET = (12, 14)
HAT_OFFSET = (10, 4)


def _row(*parts):
    """构建一行像素。参数交替: int=点数, str=像素。总和必须=32。"""
    row = ""
    for p in parts:
        if isinstance(p, int):
            row += "." * p
        else:
            row += p
    if len(row) != 32:
        raise ValueError(f"Row length {len(row)} != 32: parts={parts}")
    return row


# ── 帧数据 ──
# B=身体主色 D=身体暗色 L=身体亮色 S=花红 A=盆棕 H=盆暗 .=透明
#
# 仙人掌设计（32x32）:
#   花朵: 行1-3, 中心约col 15
#   身体: 行4-25, 中心约col 14, 宽8-12px
#   左臂: 行8-12, 从col 4开始
#   右臂: 行14-19, 到col 27
#   花盆: 行26-30, 中心约col 14, 宽10-12px
#   D用于小刺点, B用于轮廓, L用于亮色填充
#
# 每行使用 _row() 构建，参数为交替的 int(点数) 和 str(像素)
# _row() 会在构建时验证总长度=32，任何错误会立即报错

# ────────────────────── idle 帧 ──────────────────────

_IDLE_NORMAL = [
    # 花朵 + 身体上半 (行0-7)
    _row(32),                                  # 0
    _row(15, "S", 16),                         # 1   15+1+16=32
    _row(14, "SSS", 15),                       # 2   14+3+15=32
    _row(15, "S", 16),                         # 3   15+1+16=32
    _row(12, "BLLLLB", 14),                    # 4   12+6+14=32
    _row(11, "BLLLLLLB", 13),                  # 5   11+8+13=32
    _row(10, "BLLLLLLLLB", 12),                # 6   10+10+12=32
    _row(10, "BLLBBBLLB", 13),                 # 7   10+9+13=32  刺点
    # 左臂 + 身体中段 (行8-13)
    _row(4, "B", 4, "BLLBDLLLB", 14),          # 8   4+1+4+9+14=32
    _row(4, "BB", 3, "BLLBDLLLLB", 13),        # 9   4+2+3+10+13=32
    _row(4, "BBBBLLBDLLLLB", 15),               # 10  4+13+15=32
    _row(5, "BBBBLBDLLLLB", 15),                # 11  5+11+16=32
    _row(5, "BBBBBDLLLLB", 16),                 # 12  5+10+17=32
    _row(6, "BBBDLLLLB", 17),                   # 13  6+8+18=32
    # 身体中段 + 右臂 (行14-19)
    _row(6, "BBBDBLLB", 4, "B", 13),            # 14  6+8+4+1+13=32
    _row(7, "BBBBLLB", 4, "BB", 12),            # 15  7+7+4+2+12=32
    _row(7, "BBBBLLB", 4, "BBB", 11),           # 16  7+7+4+3+11=32
    _row(7, "BBBDLLB", 4, "BB", 12),            # 17  7+7+4+2+12=32
    _row(7, "BBLLBB", 5, "B", 13),              # 18  7+6+5+1+13=32
    _row(7, "BBLLBBB", 4, "B", 13),             # 19  7+7+4+1+13=32
    # 身体下半 (行20-25)
    _row(7, "BBLLLLLLB", 16),                   # 20  7+9+16=32
    _row(8, "BLLLLLLB", 16),                    # 21  8+8+16=32
    _row(8, "BLLLLB", 18),                      # 22  8+6+18=32
    _row(9, "BLLLB", 18),                       # 23  9+5+18=32
    _row(10, "BLLB", 18),                       # 24  10+4+18=32
    _row(11, "BB", 19),                         # 25  11+2+19=32
    # 花盆 (行26-30)
    _row(9, "AAAAAAA", 16),                     # 26  9+7+16=32
    _row(8, "AAHAHAAA", 16),                    # 27  8+8+16=32
    _row(7, "AAHAHAAHAAA", 14),                 # 28  7+11+14=32
    _row(7, "AAHAHAAHAAA", 14),                 # 29  7+11+14=32
    _row(8, "AAAAAAAAAA", 14),                  # 30  8+10+14=32
    _row(32),                                  # 31
]

# 轻微摇晃：整体向左偏1px
_IDLE_SWAY = [
    _row(32),                                  # 0
    _row(14, "S", 17),                         # 1   14+1+17=32
    _row(13, "SSS", 16),                       # 2   13+3+16=32
    _row(14, "S", 17),                         # 3   14+1+17=32
    _row(11, "BLLLLB", 15),                    # 4   11+6+15=32
    _row(10, "BLLLLLLB", 14),                  # 5   10+8+14=32
    _row(9, "BLLLLLLLLB", 13),                 # 6   9+10+13=32
    _row(9, "BLLBBBLLB", 14),                  # 7   9+9+14=32
    _row(3, "B", 4, "BLLBDLLLB", 15),          # 8   3+1+4+9+15=32
    _row(3, "BB", 3, "BLLBDLLLLB", 14),        # 9   3+2+3+10+14=32
    _row(3, "BBBBLLBDLLLLB", 16),               # 10  3+13+16=32
    _row(4, "BBBBLBDLLLLB", 16),                # 11  4+11+17=32
    _row(4, "BBBBBDLLLLB", 17),                 # 12  4+10+18=32
    _row(5, "BBBDLLLLB", 18),                   # 13  5+8+19=32
    _row(5, "BBBDBLLB", 4, "B", 14),            # 14  5+8+4+1+14=32
    _row(6, "BBBBLLB", 4, "BB", 13),            # 15  6+7+4+2+13=32
    _row(6, "BBBBLLB", 4, "BBB", 12),           # 16  6+7+4+3+12=32
    _row(6, "BBBDLLB", 4, "BB", 13),            # 17  6+7+4+2+13=32
    _row(6, "BBLLBB", 5, "B", 14),              # 18  6+6+5+1+14=32
    _row(6, "BBLLBBB", 4, "B", 14),             # 19  6+7+4+1+14=32
    _row(6, "BBLLLLLLB", 17),                   # 20  6+9+17=32
    _row(7, "BLLLLLLB", 17),                    # 21  7+8+17=32
    _row(7, "BLLLLB", 19),                      # 22  7+6+19=32
    _row(8, "BLLLB", 19),                       # 23  8+5+19=32
    _row(9, "BLLB", 19),                        # 24  9+4+19=32
    _row(10, "BB", 20),                         # 25  10+2+20=32
    _row(8, "AAAAAAA", 17),                     # 26  8+7+17=32
    _row(7, "AAHAHAAA", 17),                    # 27  7+8+17=32
    _row(6, "AAHAHAAHAAA", 15),                 # 28  6+11+15=32
    _row(6, "AAHAHAAHAAA", 15),                 # 29  6+11+15=32
    _row(7, "AAAAAAAAAA", 15),                  # 30  7+10+15=32
    _row(32),                                  # 31
]

_IDLE_BLINK = list(_IDLE_NORMAL)

# ────────────────────── thinking 帧 ──────────────────────

_THINKING = [
    _row(32),                                  # 0
    _row(15, "S", 16),                         # 1
    _row(14, "SSS", 15),                       # 2
    _row(15, "S", 16),                         # 3
    _row(12, "BLLLLB", 14),                    # 4
    _row(11, "BLLLLLLB", 13),                  # 5
    _row(10, "BLLLLLLLLB", 12),                # 6
    _row(10, "BLLBBBLLB", 13),                 # 7
    _row(4, "B", 3, "BLLBDLLLB", 15),          # 8   4+1+3+9+15=32 左臂(tilted)
    _row(4, "BB", 2, "BLLBDLLLLB", 14),        # 9   4+2+2+10+14=32
    _row(4, "BBBLLBDLLLLB", 16),               # 10  4+12+16=32
    _row(5, "BBLBDLLLLB", 17),                 # 11  5+10+17=32
    _row(5, "BBBDLLLLB", 18),                  # 12  5+9+18=32
    _row(5, "BBDLLLLB", 19),                   # 13  5+8+19=32
    _row(5, "BBDBLLB", 4, "BB", 14),           # 14  5+7+4+2+14=32 右臂
    _row(6, "BBBBLLB", 4, "BBB", 12),          # 15  6+7+4+3+12=32
    _row(6, "BBBBLLB", 4, "BLLBB", 10),        # 16  6+7+4+5+10=32 抬臂
    _row(6, "BBBDLLB", 4, "BLLBB", 10),        # 17  6+7+4+5+10=32
    _row(6, "BBLLBB", 5, "BLLB", 11),          # 18  6+6+5+4+11=32
    _row(7, "BBLLBBB", 4, "BB", 12),           # 19  7+7+4+2+12=32
    _row(7, "BBLLLLLLB", 7, "B", 8),           # 20  7+9+7+1+8=32
    _row(8, "BLLLLLLB", 16),                   # 21  8+8+16=32
    _row(8, "BLLLLB", 18),                     # 22  8+6+18=32
    _row(9, "BLLLB", 18),                      # 23  9+5+18=32
    _row(10, "BLLB", 18),                      # 24  10+4+18=32
    _row(11, "BB", 19),                        # 25  11+2+19=32
    _row(9, "AAAAAAA", 16),                    # 26  9+7+16=32
    _row(8, "AAHAHAAA", 16),                   # 27  8+8+16=32
    _row(7, "AAHAHAAHAAA", 14),                # 28  7+11+14=32
    _row(7, "AAHAHAAHAAA", 14),                # 29  7+11+14=32
    _row(8, "AAAAAAAAAA", 14),                 # 30  8+10+14=32
    _row(32),                                  # 31
]

# ────────────────────── celebrating 帧 ──────────────────────

_CELEBRATING_UP = [
    _row(32),                                  # 0
    _row(14, "S", 17),                         # 1
    _row(13, "SSS", 16),                       # 2
    _row(14, "S", 17),                         # 3
    _row(11, "BLLLLB", 15),                    # 4
    _row(10, "BLLLLLLB", 14),                  # 5
    _row(9, "BLLLLLLLLB", 13),                 # 6
    _row(9, "BLLBBBLLB", 14),                  # 7
    _row(3, "B", 4, "BLLBDLLLB", 15),          # 8   3+1+4+9+15=32
    _row(3, "BB", 3, "BLLBDLLLLB", 14),        # 9   3+2+3+10+14=32
    _row(1, "B", 2, "BBBLLBDLLLLB", 16),       # 10  1+1+2+12+16=32 高举
    _row(1, "BB", 1, "BBLBDLLLLB", 18),        # 11  1+2+1+10+18=32
    _row(2, "BBBBBDLLLLB", 19),                # 12  2+11+19=32
    _row(2, "BBBDLLLLB", 21),                  # 13  2+9+21=32
    _row(2, "BBDBLLB", 4, "BBB", 16),          # 14  2+7+4+3+16=32 右臂
    _row(3, "BBBBLLB", 4, "BLLBB", 13),        # 15  3+7+4+5+13=32
    _row(3, "BBBBLLB", 4, "BLLLB", 13),        # 16  3+7+4+5+13=32
    _row(3, "BBBDLLB", 4, "BLLBB", 13),        # 17  3+7+4+5+13=32
    _row(3, "BBLLBB", 5, "BLLB", 14),          # 18  3+6+5+4+14=32
    _row(3, "BBLLBBB", 4, "BBB", 15),          # 19  3+7+4+3+15=32
    _row(3, "BBLLLLLLB", 8, "B", 11),          # 20  3+9+8+1+11=32
    _row(4, "BLLLLLLB", 20),                   # 21  4+8+20=32
    _row(4, "BLLLLB", 22),                     # 22  4+6+22=32
    _row(5, "BLLLB", 22),                      # 23  5+5+22=32
    _row(6, "BLLB", 22),                       # 24  6+4+22=32
    _row(7, "BB", 23),                         # 25  7+2+23=32
    _row(5, "AAAAAAA", 20),                    # 26  5+7+20=32
    _row(4, "AAHAHAAA", 20),                   # 27  4+8+20=32
    _row(3, "AAHAHAAHAAA", 18),                # 28  3+11+18=32
    _row(3, "AAHAHAAHAAA", 18),                # 29  3+11+18=32
    _row(4, "AAAAAAAAAA", 18),                 # 30  4+10+18=32
    _row(32),                                  # 31
]

_CELEBRATING_DOWN = [
    _row(32),                                  # 0
    _row(32),                                  # 1
    _row(32),                                  # 2
    _row(15, "S", 16),                         # 3
    _row(14, "SSS", 15),                       # 4
    _row(15, "S", 16),                         # 5
    _row(12, "BLLLLB", 14),                    # 6
    _row(11, "BLLLLLLB", 13),                  # 7
    _row(10, "BLLLLLLLLB", 12),                # 8
    _row(10, "BLLBBBLLB", 13),                 # 9
    _row(4, "B", 4, "BLLBDLLLB", 14),          # 10  4+1+4+9+14=32
    _row(4, "BB", 3, "BLLBDLLLLB", 13),        # 11  4+2+3+10+13=32
    _row(4, "BBBBLLBDLLLLB", 15),              # 12  4+12+16=32
    _row(5, "BBBBLBDLLLLB", 15),               # 13  5+12+15=32
    _row(5, "BBBBBDLLLLB", 16),                # 14  5+11+16=32
    _row(6, "BBBDLLLLB", 17),                  # 15  6+9+17=32
    _row(6, "BBBDBLLB", 4, "B", 13),           # 16  6+8+4+1+13=32
    _row(7, "BBBBLLB", 4, "BB", 12),           # 17  7+7+4+2+12=32
    _row(7, "BBBBLLB", 4, "BBB", 11),          # 18  7+7+4+3+11=32
    _row(7, "BBBDLLB", 4, "BB", 12),           # 19  7+7+4+2+12=32
    _row(7, "BBLLBB", 5, "B", 13),             # 20  7+6+5+1+13=32
    _row(7, "BBLLBBB", 4, "B", 13),            # 21  7+7+4+1+13=32
    _row(7, "BBLLLLLLB", 16),                  # 22  7+9+16=32
    _row(8, "BLLLLLLB", 16),                   # 23  8+8+16=32
    _row(8, "BLLLLB", 18),                     # 24  8+6+18=32
    _row(9, "BLLLB", 18),                      # 25  9+5+18=32
    _row(10, "BLLB", 18),                      # 26  10+4+18=32
    _row(11, "BB", 19),                        # 27  11+2+19=32
    _row(9, "AAAAAAA", 16),                    # 28  9+7+16=32
    _row(8, "AAHAHAAA", 16),                   # 29  8+8+16=32
    _row(7, "AAHAHAAHAAA", 14),                # 30  7+11+14=32
    _row(32),                                  # 31
]

# ────────────────────── hungry 帧 ──────────────────────

_HUNGRY_DROOP1 = [
    _row(32),                                  # 0
    _row(15, "S", 16),                         # 1
    _row(14, "SSS", 15),                       # 2
    _row(13, "SS", 17),                        # 3   13+2+17=32 花下垂
    _row(12, "BLLLLB", 14),                    # 4
    _row(11, "BLLLLLLB", 13),                  # 5
    _row(10, "BLLLLLLLLB", 12),                # 6
    _row(10, "BLLBBBLLB", 13),                 # 7
    _row(4, "B", 4, "BLLBDLLLB", 14),          # 8   4+1+4+9+14=32
    _row(4, "BB", 3, "BLLBDLLLLB", 13),        # 9   4+2+3+10+13=32
    _row(4, "BBBBLLBDLLLLB", 15),              # 10  4+13+15=32
    _row(5, "BBBBLBDLLLLB", 15),               # 11  5+11+16=32
    _row(5, "BBBBBDLLLLB", 16),                # 12  5+10+17=32
    _row(6, "BBBDLLLLB", 17),                  # 13  6+8+18=32
    _row(6, "BBBDBLLB", 4, "BB", 12),          # 14  6+8+4+2+12=32 右臂
    _row(7, "BBBBLLB", 5, "BBB", 10),          # 15  7+7+5+3+10=32
    _row(7, "BBBBLLB", 6, "BBB", 9),           # 16  7+7+6+3+9=32 臂下垂
    _row(7, "BBBDLLB", 5, "BB", 11),           # 17  7+7+5+2+11=32
    _row(7, "BBLLBB", 6, "B", 12),             # 18  7+6+6+1+12=32
    _row(7, "BBLLBBB", 18),                    # 19  7+7+18=32
    _row(7, "BBLLLLLLB", 16),                  # 20  7+9+16=32
    _row(8, "BLLLLLLB", 16),                   # 21  8+8+16=32
    _row(8, "BLLLLB", 18),                     # 22  8+6+18=32
    _row(9, "BLLLB", 18),                      # 23  9+5+18=32
    _row(10, "BLLB", 18),                      # 24  10+4+18=32
    _row(11, "BB", 19),                        # 25  11+2+19=32
    _row(9, "AAAAAAA", 16),                    # 26  9+7+16=32
    _row(8, "AAHAHAAA", 16),                   # 27  8+8+16=32
    _row(7, "AAHAHAAHAAA", 14),                # 28  7+11+14=32
    _row(7, "AAHAHAAHAAA", 14),                # 29  7+11+14=32
    _row(8, "AAAAAAAAAA", 14),                 # 30  8+10+14=32
    _row(32),                                  # 31
]

_HUNGRY_DROOP2 = [
    _row(32),                                  # 0
    _row(14, "S", 17),                         # 1
    _row(13, "SSS", 16),                       # 2
    _row(12, "SS", 18),                        # 3   12+2+18=32 花更下垂
    _row(11, "BLLLLB", 15),                    # 4
    _row(10, "BLLLLLLB", 14),                  # 5
    _row(9, "BLLLLLLLLB", 13),                 # 6
    _row(9, "BLLBBBLLB", 14),                  # 7
    _row(3, "B", 4, "BLLBDLLLB", 15),          # 8   3+1+4+9+15=32
    _row(3, "BB", 3, "BLLBDLLLLB", 14),        # 9   3+2+3+10+14=32
    _row(3, "BBBBLLBDLLLLB", 16),              # 10  3+13+16=32
    _row(4, "BBBBLBDLLLLB", 16),               # 11  4+11+17=32
    _row(4, "BBBBBDLLLLB", 17),                # 12  4+10+18=32
    _row(5, "BBBDLLLLB", 18),                  # 13  5+8+19=32
    _row(5, "BBBDBLLB", 4, "BB", 13),          # 14  5+8+4+2+13=32 右臂
    _row(6, "BBBBLLB", 5, "BBB", 11),          # 15  6+7+5+3+11=32
    _row(6, "BBBBLLB", 6, "BBB", 10),          # 16  6+7+6+3+10=32
    _row(6, "BBBDLLB", 5, "BB", 12),           # 17  6+7+5+2+12=32
    _row(6, "BBLLBB", 6, "B", 13),             # 18  6+6+6+1+13=32
    _row(6, "BBLLBBB", 19),                    # 19  6+7+19=32
    _row(6, "BBLLLLLLB", 17),                  # 20  6+9+17=32
    _row(7, "BLLLLLLB", 17),                   # 21  7+8+17=32
    _row(7, "BLLLLB", 19),                     # 22  7+6+19=32
    _row(8, "BLLLB", 19),                      # 23  8+5+19=32
    _row(9, "BLLB", 19),                       # 24  9+4+19=32
    _row(10, "BB", 20),                        # 25  10+2+20=32
    _row(8, "AAAAAAA", 17),                    # 26  8+7+17=32
    _row(7, "AAHAHAAA", 17),                   # 27  7+8+17=32
    _row(6, "AAHAHAAHAAA", 15),                # 28  6+11+15=32
    _row(6, "AAHAHAAHAAA", 15),                # 29  6+11+15=32
    _row(7, "AAAAAAAAAA", 15),                 # 30  7+10+15=32
    _row(32),                                  # 31
]

# ────────────────────── sleeping 帧 ──────────────────────
# 睡觉帧复用idle身体，眼睛叠加层会画闭合线

_SLEEPING_PEACE1 = list(_IDLE_NORMAL)
_SLEEPING_PEACE2 = list(_IDLE_SWAY)

# ────────────────────── talking 帧 ──────────────────────
# 说话帧复用idle身体，嘴巴由叠加层处理

_TALKING_OPEN1 = list(_IDLE_NORMAL)
_TALKING_OPEN2 = list(_IDLE_SWAY)

# ────────────────────── FRAMES 字典 ──────────────────────

FRAMES = {
    "idle": [_IDLE_NORMAL, _IDLE_SWAY, _IDLE_BLINK],
    "thinking": [_THINKING],
    "celebrating": [_CELEBRATING_UP, _CELEBRATING_DOWN],
    "hungry": [_HUNGRY_DROOP1, _HUNGRY_DROOP2],
    "sleeping": [_SLEEPING_PEACE1, _SLEEPING_PEACE2],
    "talking": [_TALKING_OPEN1, _TALKING_OPEN2],
}
