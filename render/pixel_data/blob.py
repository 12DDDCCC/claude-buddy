"""Blob 物种像素数据 — 最简单的可爱果冻/史莱姆

Blob是最基础的物种——一个可爱的圆形果冻/史莱姆。
身体用B(主色)/D(暗色)/L(亮色)表示，眼睛和嘴巴由叠加层处理。
每帧必须恰好32行，每行恰好32个字符。

像素布局约定:
- blob占据中间约18-20行，宽度约14-26像素
- 顶部有1-2个L(高光)像素
- 下半部分有D(阴影)条纹
- D通常出现在行中间偏右位置，模拟3D光照
"""
from render.pixel_data._base import make_palette

# ── 调色板 ──
PALETTE = make_palette(
    body_rgb=(80, 140, 220),  # 默认 COMMON 蓝色，会被稀有度覆盖
)

# ── 偏移量 ──
EYE_OFFSET = (13, 13)  # 6x4 眼睛叠加位置
HAT_OFFSET = (11, 2)   # 10x8 帽子叠加位置


def _center(body):
    """将body字符串居中放置在32字符行中，返回完整行字符串。"""
    total = 32
    body_len = len(body)
    left = (total - body_len) // 2
    right = total - left - body_len
    row = '.' * left + body + '.' * right
    if len(row) < 32:
        row = row + '.' * (32 - len(row))
    elif len(row) > 32:
        row = row[:32]
    return row


# ──────────────────────────────────────────────────────────
# idle 帧
# ──────────────────────────────────────────────────────────

# 行号  body宽度  body字符串(从左到右)
# 中立姿态：标准圆blob
_IDLE_NEUTRAL = [
    _center(""),                           #  0  0   空
    _center(""),                           #  1  0
    _center(""),                           #  2  0
    _center("BBBBBB"),                     #  3  6   顶部圆弧
    _center("BBBBBBBBBB"),                 #  4  10
    _center("BBLBBBBBBBB"),                #  5  11  高光L
    _center("BBLLBBBBBBBBBB"),             #  6  13
    _center("BBLLBBBBBBBBBBBB"),           #  7  15
    _center("BBBDDBBBBBBBBBBBBBB"),        #  8  18  阴影D开始
    _center("BBBDDBBBBBBBBBBBBBBBB"),      #  9  20
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    # 10  22
    _center("BBBDDBBBBBBBBBBBBBBBBBBB"),   # 11  23
    _center("BBBDDDBBBBBBBBBBBBBBBBBB"),   # 12  23
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 13  24
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 14  24
    _center("BBBDDDBBBBBBBBBBBBBBBBBB"),   # 15  23
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 16  24
    _center("BBBDDDBBBBBBBBBBBBBBBBBB"),   # 17  23
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 18  24
    _center("BBBDDDBBBBBBBBBBBBBBBBBB"),   # 19  23
    _center("BBDDDBBBBBBBBBBBBBBBBBB"),    # 20  22
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    # 21  22
    _center("BBDDDBBBBBBBBBBBBBBBBB"),     # 22  21
    _center("BBDDDBBBBBBBBBBBBBBBB"),      # 23  20
    _center("BBBDDBBBBBBBBBBBBBBBB"),      # 24  20
    _center("BBDDDBBBBBBBBBBBBBB"),        # 25  18
    _center("BBBDDBBBBBBBBBBBBB"),         # 26  17
    _center("BBDDDBBBBBBBBBBB"),           # 27  15
    _center("BBBBBBBBBBB"),                # 28  11
    _center("BBBBBBBBB"),                  # 29  9
    _center("BBBBB"),                      # 30  5   底部圆弧
    _center(""),                           # 31  0
]

# 轻微压扁：blob被轻轻压了一下，更宽更矮
_IDLE_SQUISH = [
    _center(""),                           #  0
    _center(""),                           #  1
    _center(""),                           #  2
    _center(""),                           #  3
    _center("BBBBBBBBBB"),                 #  4  10  比neutral低1行开始
    _center("BBLBBBBBBBBB"),               #  5  12
    _center("BBLLBBBBBBBBBBBBB"),          #  6  16
    _center("BBLLBBBBBBBBBBBBBBBB"),       #  7  19
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    #  8  22
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  #  9  24
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 10  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 11  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 12  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#13  26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 14  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#15  26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 16  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#17  26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 18  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 19  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 20  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 21  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 22  24
    _center("BBDDDBBBBBBBBBBBBBBBBBBBB"),  # 23  24
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 24  24
    _center("BBDDDBBBBBBBBBBBBBBBBBB"),    # 25  22
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    # 26  22
    _center("BBDDDBBBBBBBBBBBBBBBB"),      # 27  20
    _center("BBBBBBBBBBBB"),               # 28  12
    _center("BBBBBBBBBBBBB"),              # 29  11
    _center("BBBBBBBB"),                   # 30  8
    _center(""),                           # 31
]

# 眨眼：和neutral相同的身体
_IDLE_BLINK = list(_IDLE_NEUTRAL)

# ──────────────────────────────────────────────────────────
# celebrating 帧
# ──────────────────────────────────────────────────────────

# 弹跳帧1：blob向上弹起，身体拉长变窄
_CELEBRATING_BOUNCE1 = [
    _center(""),                           #  0
    _center("BB"),                         #  1  2   顶尖
    _center("BBBBB"),                      #  2  5
    _center("BBBBBBB"),                    #  3  7
    _center("BBLBBBBBB"),                  #  4  9   高光
    _center("BBLLBBBBBBBB"),               #  5  12
    _center("BBLLBBBBBBBBBBBBB"),          #  6  16
    _center("BBBDDBBBBBBBBBBBBBBBBB"),     #  7  20
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  #  8  24
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  #  9  24
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 10  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 11  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 12  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 13  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#14  26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 15  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#16  26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 17  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 18  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 19  26
    _center("BBDDDBBBBBBBBBBBBBBBBBBBB"),  # 20  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 21  24
    _center("BBDDDBBBBBBBBBBBBBBBBBB"),    # 22  22
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    # 23  22
    _center("BBDDDBBBBBBBBBBBBBBBB"),      # 24  20
    _center("BBBDDBBBBBBBBBBBBBBBB"),      # 25  20
    _center("BBDDDBBBBBBBBBBBBBB"),        # 26  18
    _center("BBBDDBBBBBBBBBBBB"),          # 27  16
    _center("BBBBBBBBBBB"),                # 28  11
    _center("BBBBBBBBB"),                  # 29  9
    _center("BBBBB"),                      # 30  5
    _center(""),                           # 31
]

# 弹跳帧2：blob落下，身体压扁变宽
_CELEBRATING_BOUNCE2 = [
    _center(""),                           #  0
    _center(""),                           #  1
    _center(""),                           #  2
    _center(""),                           #  3
    _center(""),                           #  4
    _center("BBBBBBBB"),                   #  5  8
    _center("BBLBBBBBBBBB"),               #  6  12
    _center("BBLLBBBBBBBBBBBBB"),          #  7  16
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    #  8  22
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),#  9  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#10  26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBBBB"),#11 28
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBBBB"),#12 28
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBBBB"),#13 28
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBBBB"),#14 28
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBBBB"),#15 28
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBBBB"),#16 28
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBBBB"),#17 28
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBBBB"),#18 28
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBBBB"),#19 28
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 20  26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 21  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 22  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 23  24
    _center("BBDDDBBBBBBBBBBBBBBBBBBBB"),  # 24  24
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    # 25  22
    _center("BBDDDBBBBBBBBBBBBBBBBBB"),    # 26  22
    _center("BBBDDBBBBBBBBBBBBBBBB"),      # 27  20
    _center("BBBBBBBBBBBB"),               # 28  12
    _center("BBBBBBBBBBBBB"),              # 29  11
    _center("BBBBBBBB"),                   # 30  8
    _center(""),                           # 31
]

# ──────────────────────────────────────────────────────────
# hungry 帧
# ──────────────────────────────────────────────────────────

# 垂下帧1：blob略微软塌，比idle更扁更宽
_HUNGRY_DROOP1 = [
    _center(""),                           #  0
    _center(""),                           #  1
    _center(""),                           #  2
    _center(""),                           #  3
    _center("BBBBBBBBB"),                  #  4  9
    _center("BBLBBBBBBBBB"),               #  5  12
    _center("BBLLBBBBBBBBBBBBB"),          #  6  16
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    #  7  22
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  #  8  24
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), #  9  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 10  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#11 26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 12  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#13 26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 14  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#15 26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 16  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#17 26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 18  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 19  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 20  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 21  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 22  24
    _center("BBDDDBBBBBBBBBBBBBBBBBBBB"),  # 23  24
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 24  24
    _center("BBDDDBBBBBBBBBBBBBBBBBB"),    # 25  22
    _center("BBBDDBBBBBBBBBBBBBBBBB"),     # 26  21
    _center("BBDDDBBBBBBBBBBBBBB"),        # 27  18
    _center("BBBBBBBBBBB"),                # 28  11
    _center("BBBBBBBBBB"),                 # 29  10
    _center("BBBBBB"),                     # 30  6
    _center(""),                           # 31
]

# 垂下帧2：blob更塌，底部更宽
_HUNGRY_DROOP2 = [
    _center(""),                           #  0
    _center(""),                           #  1
    _center(""),                           #  2
    _center(""),                           #  3
    _center("BBBBBBBBB"),                  #  4  9
    _center("BBLBBBBBBBBB"),               #  5  12
    _center("BBLLBBBBBBBBBBBBB"),          #  6  16
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    #  7  22
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  #  8  24
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), #  9  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 10  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#11 26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 12  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#13 26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 14  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBBB"),#15 26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 16  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBB"),   # 17  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBBBB"),# 18  26
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBB"), # 19  25
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 20  24
    _center("BBBDDDBBBBBBBBBBBBBBBBBBBBB"),# 21  26
    _center("BBBDDBBBBBBBBBBBBBBBBBBBB"),  # 22  24
    _center("BBDDDBBBBBBBBBBBBBBBBBBBB"),  # 23  24
    _center("BBBDDBBBBBBBBBBBBBBBBBB"),    # 24  22
    _center("BBDDDBBBBBBBBBBBBBBBBBB"),    # 25  22
    _center("BBBDDBBBBBBBBBBBBBBBBB"),     # 26  21
    _center("BBDDDBBBBBBBBBBBBBBB"),       # 27  19
    _center("BBBBBBBBBBBBB"),              # 28  11
    _center("BBBBBBBBBBBB"),               # 29  12
    _center("BBBBBBBB"),                   # 30  8
    _center(""),                           # 31
]

# ──────────────────────────────────────────────────────────
# sleeping 帧
# ──────────────────────────────────────────────────────────

_SLEEPING_CLOSED1 = list(_IDLE_NEUTRAL)
_SLEEPING_CLOSED2 = list(_IDLE_NEUTRAL)

# ──────────────────────────────────────────────────────────
# talking 帧
# ──────────────────────────────────────────────────────────

_TALKING_OPEN1 = list(_IDLE_NEUTRAL)
_TALKING_OPEN2 = list(_IDLE_SQUISH)

# ──────────────────────────────────────────────────────────
# FRAMES 字典
# ──────────────────────────────────────────────────────────

FRAMES = {
    "idle": [_IDLE_NEUTRAL, _IDLE_SQUISH, _IDLE_BLINK],
    "thinking": [_IDLE_NEUTRAL, _IDLE_SQUISH, _IDLE_BLINK],
    "celebrating": [_CELEBRATING_BOUNCE1, _CELEBRATING_BOUNCE2],
    "hungry": [_HUNGRY_DROOP1, _HUNGRY_DROOP2],
    "sleeping": [_SLEEPING_CLOSED1, _SLEEPING_CLOSED2],
    "talking": [_TALKING_OPEN1, _TALKING_OPEN2],
}
