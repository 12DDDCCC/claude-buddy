"""Chonk 物种像素数据 — 超级圆润胖嘟嘟的果冻/史莱姆，比普通 blob 更大更圆
突出的大脸颊，微小的眼睛，非常柔软的 squishy 感
chonk cat meme 的像素版本"""
from render.pixel_data._base import make_palette


def _r(s):
    """Return row, padding with '.' or truncating to exactly 32 chars."""
    if len(s) < 32:
        return s + '.' * (32 - len(s))
    return s[:32]


# ── 调色板 ──
PALETTE = make_palette(
    body_rgb=(80, 140, 220),  # 默认 COMMON 蓝色，会被稀有度覆盖
)

# ── 偏移量 ──
EYE_OFFSET = (12, 14)  # 6x4 眼睛叠加位置
HAT_OFFSET = (10, 2)   # 10x8 帽子叠加位置

# ── 帧数据 ──
# 每帧 = 32 行 x 32 列字符网格
# B=身体主色 D=身体暗色 L=身体亮色 E=眼 W=白 K=线/嘴 C=腮红 N=鼻 .=透明
# 设计: 比普通 blob 更大更圆，占据更多画布，突出的大脸颊，微小的眼睛

# ────────────────────── idle 帧 ──────────────────────

_IDLE_NEUTRAL = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("..........BBBBBBBBBB..........."),  # 2  top dome
    _r("........BBBBBBBBBBBBBB........."),  # 3
    _r(".......BBBLLBBBBBBBBBBB........"),  # 4  highlight
    _r("......BBBLLLBBBBBBBBBBBB......."),  # 5
    _r(".....BBBBLLBBBBBBBBBBBBBB......"),  # 6
    _r(".....BBBBLLBBBBBBBBBBBBBBB....."),  # 7
    _r("....BBBBBDDDBBBBBBBBBBBBBB....."),  # 8
    _r("....BBBBBDDDBBBBBBBBBBBBBBB...."),  # 9
    _r("....BBBBBBDDBBBBBBBBBBBBBBB...."),  # 10
    _r("...BBBBBBBDDBBBBBBBBBBBBBBBB..."),  # 11
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBB..."),  # 12
    _r("...BBBBBBBDDBBBBBBBBBBBBBBBB..."),  # 13
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBB..."),  # 14
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBB..."),  # 15
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 16  big cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 17  big cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBD..."),  # 18
    _r("...BBBBBBBBDDBBBBBBBBBBBBBD..."),  # 19
    _r("...BBBBBBBBDDDBBBBBBBBBBBBD..."),  # 20
    _r("...BBBBBBBBDDBBBBBBBBBBBBBB..."),  # 21
    _r("....BBBBBBBDDDBBBBBBBBBBBBB..."),  # 22
    _r("....BBBBBBBDDBBBBBBBBBBBBB...."),  # 23
    _r("....BBBBBBBDDDBBBBBBBBBBBB...."),  # 24
    _r(".....BBBBBBDDBBBBBBBBBBBBB...."),  # 25
    _r("......BBBBBDDDBBBBBBBBBBB....."),  # 26
    _r(".......BBBBBDDBBBBBBBBBB......"),  # 27
    _r("........BBBBDDDBBBBBBBBB......"),  # 28
    _r(".........BBBBBBBBBBBBBB......."),  # 29
    _r("..........BBBBBBBBBBBB........"),  # 30
    _r("................................"),  # 31
]

_IDLE_SQUISH = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("................................"),  # 2
    _r("..........BBBBBBBBBB..........."),  # 3  squish: starts lower = fatter
    _r("........BBBLLBBBBBBBBBB........"),  # 4
    _r(".......BBBLLLBBBBBBBBBBBB......"),  # 5
    _r("......BBBBLLBBBBBBBBBBBBBB....."),  # 6
    _r(".....BBBBBDDDBBBBBBBBBBBBBB...."),  # 7
    _r(".....BBBBBDDDBBBBBBBBBBBBBBB..."),  # 8  wider
    _r("....BBBBBBDDBBBBBBBBBBBBBBBB..."),  # 9
    _r("....BBBBBBBDDBBBBBBBBBBBBBBBB.."),  # 10
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBBB.."),  # 11
    _r("...BBBBBBBDDBBBBBBBBBBBBBBBBB.."),  # 12
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBBB.."),  # 13
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 14  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 15  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBD.."),  # 16
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBD.."),  # 17
    _r("...BBBBBBBBDDDBBBBBBBBBBBBBB.."),  # 18
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBB.."),  # 19
    _r("....BBBBBBBDDDBBBBBBBBBBBBBB.."),  # 20
    _r("....BBBBBBBDDBBBBBBBBBBBBBBB.."),  # 21
    _r("....BBBBBBBDDDBBBBBBBBBBBBBB.."),  # 22
    _r(".....BBBBBBDDBBBBBBBBBBBBBB..."),  # 23
    _r(".....BBBBBBDDDBBBBBBBBBBBBB..."),  # 24
    _r("......BBBBBDDBBBBBBBBBBBBB...."),  # 25
    _r(".......BBBBDDDBBBBBBBBBBBB...."),  # 26
    _r("........BBBBBDDBBBBBBBBBBB...."),  # 27
    _r(".........BBBBDDDBBBBBBBBBB...."),  # 28
    _r("..........BBBBBBBBBBBBBBBB...."),  # 29
    _r("...........BBBBBBBBBBBBBB....."),  # 30
    _r("................................"),  # 31
]

_IDLE_BLINK = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("..........BBBBBBBBBB..........."),  # 2
    _r("........BBBBBBBBBBBBBB........."),  # 3
    _r(".......BBBLLBBBBBBBBBBB........"),  # 4
    _r("......BBBLLLBBBBBBBBBBBB......."),  # 5
    _r(".....BBBBLLBBBBBBBBBBBBBB......"),  # 6
    _r(".....BBBBLLBBBBBBBBBBBBBBB....."),  # 7
    _r("....BBBBBDDDBBBBBBBBBBBBBB....."),  # 8
    _r("....BBBBBDDDBBBBBBBBBBBBBBB...."),  # 9
    _r("....BBBBBBDDBBBBBBBBBBBBBBB...."),  # 10
    _r("...BBBBBBBDDBBBBBBBBBBBBBBBB..."),  # 11
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBB..."),  # 12
    _r("...BBBBBBBDDBBBBBBBBBBBBBBBB..."),  # 13
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBB..."),  # 14
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBB..."),  # 15
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 16  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 17  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBD..."),  # 18
    _r("...BBBBBBBBDDBBBBBBBBBBBBBD..."),  # 19
    _r("...BBBBBBBBDDDBBBBBBBBBBBBD..."),  # 20
    _r("...BBBBBBBBDDBBBBBBBBBBBBBB..."),  # 21
    _r("....BBBBBBBDDDBBBBBBBBBBBBB..."),  # 22
    _r("....BBBBBBBDDBBBBBBBBBBBBB...."),  # 23
    _r("....BBBBBBBDDDBBBBBBBBBBBB...."),  # 24
    _r(".....BBBBBBDDBBBBBBBBBBBBB...."),  # 25
    _r("......BBBBBDDDBBBBBBBBBBB....."),  # 26
    _r(".......BBBBBDDBBBBBBBBBB......"),  # 27
    _r("........BBBBDDDBBBBBBBBB......"),  # 28
    _r(".........BBBBBBBBBBBBBB......."),  # 29
    _r("..........BBBBBBBBBBBB........"),  # 30
    _r("................................"),  # 31
]

# ────────────────────── thinking 帧 ──────────────────────

_THINKING_NEUTRAL = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("..........BBBBBBBBBB..........."),  # 2
    _r("........BBBBBBBBBBBBBB........."),  # 3
    _r(".......BBBLLBBBBBBBBBBB........"),  # 4
    _r("......BBBLLLBBBBBBBBBBBB......."),  # 5
    _r(".....BBBBLLBBBBBBBBBBBBBB......"),  # 6
    _r(".....BBBBLLBBBBBBBBBBBBBBB....."),  # 7
    _r("....BBBBBDDDBBBBBBBBBBBBBB....."),  # 8
    _r("....BBBBBDDDBBBBBBBBBBBBBBB...."),  # 9
    _r("....BBBBBBDDBBBBBBBBBBBBBBB...."),  # 10
    _r("...BBBBBBBDDBBBBBBBBBBBBBBBB..."),  # 11
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBB..."),  # 12
    _r("...BBBBBBBDDBBBBBBBBBBBBBBBB..."),  # 13
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBB..."),  # 14
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBB..."),  # 15
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 16  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 17  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBD..."),  # 18
    _r("...BBBBBBBBDDBBBBBBBBBBBBBD..."),  # 19
    _r("...BBBBBBBBDDDBBBBBBBBBBBBD..."),  # 20
    _r("...BBBBBBBBDDBBBBBBBBBBBBBB..."),  # 21
    _r("....BBBBBBBDDDBBBBBBBBBBBBB..."),  # 22
    _r("....BBBBBBBDDBBBBBBBBBBBBB...."),  # 23
    _r("....BBBBBBBDDDBBBBBBBBBBBB...."),  # 24
    _r(".....BBBBBBDDBBBBBBBBBBBBB...."),  # 25
    _r("......BBBBPDDDBBBBBBBBBBB....."),  # 26
    _r(".......BBBBBDDBBBBBBBBBB......"),  # 27
    _r("........BBBBDDDBBBBBBBBB......"),  # 28
    _r(".........BBBBBBBBBBBBBB......."),  # 29
    _r("..........BBBBBBBBBBBB........"),  # 30
    _r("................................"),  # 31
]

# ────────────────────── celebrating 帧 ──────────────────────

_CELEBRATING_BOUNCE1 = [
    _r("................................"),  # 0
    _r("............BBBBBB............."),  # 1  bounce up
    _r("..........BBBBBBBBBB..........."),  # 2
    _r(".........BBBLLBBBBBBB.........."),  # 3
    _r("........BBBLLLBBBBBBBBB........"),  # 4
    _r(".......BBBBLLBBBBBBBBBBBB......"),  # 5
    _r("......BBBBBDDDBBBBBBBBBBBB....."),  # 6
    _r("......BBBBPDDDBBBBBBBBBBBBB...."),  # 7
    _r(".....BBBBPPBDDBBBBBBBBBBBBBB..."),  # 8
    _r(".....BBBBPPBDDBBBBBBBBBBBBBBB.."),  # 9
    _r("....BBBBBPPBDDBBBBBBBBBBBBBBB.."),  # 10
    _r("....BBBBBPPBDDDBBBBBBBBBBBBBB.."),  # 11
    _r("...BBBBBBPPBDDBBBBBBBBBBBBBBB.."),  # 12
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 13  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 14  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBD.."),  # 15
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBD.."),  # 16
    _r("...BBBBBBBBDDDBBBBBBBBBBBBBB.."),  # 17
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBB.."),  # 18
    _r("....BBBBBBBDDDBBBBBBBBBBBBBV.."),  # 19
    _r("....BBBBBBBDDBBBBBBBBBBBBBBB.."),  # 20
    _r("....BBBBBBBDDDBBBBBBBBBBBBBV.."),  # 21
    _r(".....BBBBBBDDBBBBBBBBBBBBBB..."),  # 22
    _r(".....BBBBBBDDDBBBBBBBBBBBBB..."),  # 23
    _r("......BBBBBDDBBBBBBBBBBBBB...."),  # 24
    _r(".......BBBBDDDBBBBBBBBBBBB...."),  # 25
    _r("........BBBBBDDBBBBBBBBBBB...."),  # 26
    _r(".........BBBBDDDBBBBBBBBBB...."),  # 27
    _r("..........BBBBBBBBBBBBBBBB...."),  # 28
    _r("...........BBBBBBBBBBBBBB....."),  # 29
    _r("............BBBBBBBBBBBB......"),  # 30
    _r("................................"),  # 31
]

_CELEBRATING_BOUNCE2 = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("................................"),  # 2
    _r("................................"),  # 3  settle down (fatter)
    _r("..........BBBBBBBBBB..........."),  # 4
    _r("........BBBLLBBBBBBBBBB........"),  # 5
    _r(".......BBBLLLBBBBBBBBBBBB......"),  # 6
    _r("......BBBBLLBBBBBBBBBBBBBB....."),  # 7
    _r(".....BBBBBDDDBBBBBBBBBBBBBB...."),  # 8
    _r(".....BBBBPDDDBBBBBBBBBBBBBBB..."),  # 9
    _r("....BBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 10
    _r("....BBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 11
    _r("...BBBBBPPBDDDBBBBBBBBBBBBBBB.."),  # 12
    _r("...BBBBBPPBDDBBBBBBBBBBBBBBBBB."),  # 13
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 14  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 15  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBD.."),  # 16
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBD.."),  # 17
    _r("...BBBBBBBBDDDBBBBBBBBBBBBBB.."),  # 18
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBB.."),  # 19
    _r("....BBBBBBBDDDBBBBBBBBBBBBBV.."),  # 20
    _r("....BBBBBBBDDBBBBBBBBBBBBBBB.."),  # 21
    _r("....BBBBBBBDDDBBBBBBBBBBBBBV.."),  # 22
    _r(".....BBBBBBDDBBBBBBBBBBBBBB..."),  # 23
    _r(".....BBBBBBDDDBBBBBBBBBBBBB..."),  # 24
    _r("......BBBBBDDBBBBBBBBBBBBB...."),  # 25
    _r(".......BBBBDDDBBBBBBBBBBBB...."),  # 26
    _r("........BBBBBDDBBBBBBBBBBB...."),  # 27
    _r(".........BBBBDDDBBBBBBBBBB...."),  # 28
    _r("..........BBBBBBBBBBBBBBBB...."),  # 29
    _r("...........BBBBBBBBBBBBBB....."),  # 30
    _r("................................"),  # 31
]

# ────────────────────── hungry 帧 ──────────────────────

_HUNGRY_DROOP1 = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("................................"),  # 2
    _r(".........BBBBBBBBBBBB.........."),  # 3  slightly saggy top
    _r("........BBBLLBBBBBBBBBBB......."),  # 4
    _r(".......BBBLLLBBBBBBBBBBBB......"),  # 5
    _r("......BBBBLLBBBBBBBBBBBBBB....."),  # 6
    _r(".....BBBBBDDDBBBBBBBBBBBBBB...."),  # 7
    _r(".....BBBBPDDDBBBBBBBBBBBBBBB..."),  # 8
    _r("....BBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 9
    _r("....BBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 10
    _r("...BBBBBPPBDDDBBBBBBBBBBBBBBB.."),  # 11
    _r("...BBBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 12
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 13  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 14  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBD.."),  # 15
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBD.."),  # 16
    _r("...BBBBBBBBDDDBBBBBBBBBBBBBB.."),  # 17
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBB.."),  # 18
    _r("....BBBBBBBDDDBBBBBBBBBBBBBV.."),  # 19  drool
    _r("....BBBBBBBDDBBBBBBBBBBBBBBB.."),  # 20
    _r("....BBBBBBBDDDBBBBBBBBBBBBBV.."),  # 21  drool
    _r(".....BBBBBBDDBBBBBBBBBBBBBV..."),  # 22  drool
    _r(".....BBBBBBDDDBBBBBBBBBBBB...."),  # 23
    _r("......BBBBBDDBBBBBBBBBBBBB...."),  # 24
    _r(".......BBBBDDDBBBBBBBBBBBB...."),  # 25
    _r("........BBBBBDDBBBBBBBBBBB...."),  # 26
    _r(".........BBBBDDDBBBBBBBBBB...."),  # 27
    _r("..........BBBBBBBBBBBBBBBB...."),  # 28
    _r("...........BBBBBBBBBBBBBB....."),  # 29
    _r("............BBBBBBBBBBBB......"),  # 30
    _r("................................"),  # 31
]

_HUNGRY_DROOP2 = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("................................"),  # 2
    _r(".........BBBBBBBBBBBB.........."),  # 3
    _r("........BBBLLBBBBBBBBBBB......."),  # 4
    _r(".......BBBLLLBBBBBBBBBBBB......"),  # 5
    _r("......BBBBLLBBBBBBBBBBBBBB....."),  # 6
    _r(".....BBBBPDDDBBBBBBBBBBBBBB...."),  # 7
    _r(".....BBBBPPDDBBBBBBBBBBBBBBB..."),  # 8
    _r("....BBBBBPPBDDBBBBBBBBBBBBBBB.."),  # 9
    _r("....BBBBBPPBDDBBBBBBBBBBBBBBB.."),  # 10
    _r("...BBBBBBPPBDDDBBBBBBBBBBBBBB.."),  # 11
    _r("...BBBBBBPPBDDBBBBBBBBBBBBBBB.."),  # 12
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 13  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCCB.."),  # 14  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBBD.."),  # 15
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBD.."),  # 16
    _r("...BBBBBBBBDDDBBBBBBBBBBBBBB.."),  # 17
    _r("...BBBBBBBBDDBBBBBBBBBBBBBBB.."),  # 18
    _r("....BBBBBBBDDDBBBBBBBBBBBBBV.."),  # 19  drool
    _r("....BBBBBBBDDBBBBBBBBBBBBBVV.."),  # 20  more drool
    _r("....BBBBBBBDDDBBBBBBBBBBBBBV.."),  # 21
    _r(".....BBBBBBDDBBBBBBBBBBBBBV..."),  # 22
    _r(".....BBBBBBDDDBBBBBBBBBBBB...."),  # 23
    _r("......BBBBBDDBBBBBBBBBBBBB...."),  # 24
    _r(".......BBBBDDDBBBBBBBBBBBB...."),  # 25
    _r("........BBBBBDDBBBBBBBBBBB...."),  # 26
    _r(".........BBBBDDDBBBBBBBBBB...."),  # 27
    _r("..........BBBBBBBBBBBBBBBB...."),  # 28
    _r("...........BBBBBBBBBBBBBB....."),  # 29
    _r("............BBBBBBBBBBBB......"),  # 30
    _r("................................"),  # 31
]

# ────────────────────── sleeping 帧 ──────────────────────

_SLEEPING_CLOSED1 = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("..........BBBBBBBBBB..........."),  # 2
    _r("........BBBBBBBBBBBBBB........."),  # 3
    _r(".......BBBLLBBBBBBBBBBB........"),  # 4
    _r("......BBBLLLBBBBBBBBBBBB......."),  # 5
    _r(".....BBBBLLBBBBBBBBBBBBBB......"),  # 6
    _r(".....BBBBLLBBBBBBBBBBBBBBB....."),  # 7
    _r("....BBBBBDDDBBBBBBBBBBBBBB....."),  # 8
    _r("....BBBBPDDDBBBBBBBBBBBBBBB...."),  # 9  squished into surface
    _r("....BBBBPBDDBBBBBBBBBBBBBBB...."),  # 10
    _r("...BBBBPPBDDBBBBBBBBBBBBBBBB..."),  # 11
    _r("...BBBBPPBDDDBBBBBBBBBBBBBBB..."),  # 12
    _r("...BBBBPPBDDBBBBBBBBBBBBBBBB..."),  # 13
    _r("...BBBBPPBDDDBBBBBBBBBBBBBBB..."),  # 14
    _r("...BBBBPPBBDDBBBBBBBBBBBBBBB..."),  # 15
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 16  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 17  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBD..."),  # 18
    _r("...BBBBBBBBDDBBBBBBBBBBBBBD..."),  # 19
    _r("...BBBBBBBBDDDBBBBBBBBBBBBD..."),  # 20
    _r("...BBBBBBBBDDBBBBBBBBBBBBBB..."),  # 21
    _r("....BBBBBBBDDDBBBBBBBBBBBBB..."),  # 22
    _r("....BBBBBBBDDBBBBBBBBBBBBB...."),  # 23
    _r("....BBBBBBBDDDBBBBBBBBBBBB...."),  # 24
    _r(".....BBBBBBDDBBBBBBBBBBBBB...."),  # 25
    _r("......BBBBPDDDBBBBBBBBBBB....."),  # 26
    _r(".......BBBBBDDBBBBBBBBBB......"),  # 27
    _r("........BBBBDDDBBBBBBBBB......"),  # 28
    _r(".........BBBBBBBBBBBBBB......."),  # 29
    _r("..........BBBBBBBBBBBB........"),  # 30
    _r("................................"),  # 31
]

_SLEEPING_CLOSED2 = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("..........BBBBBBBBBB..........."),  # 2
    _r("........BBBBBBBBBBBBBB........."),  # 3
    _r(".......BBBLLBBBBBBBBBBB........"),  # 4
    _r("......BBBLLLBBBBBBBBBBBB......."),  # 5
    _r(".....BBBBLLBBBBBBBBBBBBBB......"),  # 6
    _r(".....BBBBLLBBBBBBBBBBBBBBB....."),  # 7
    _r("....BBBBPDDDBBBBBBBBBBBBBB....."),  # 8  even more squished
    _r("....BBBBPPDDBBBBBBBBBBBBBBB...."),  # 9
    _r("....BBBBPPBDDBBBBBBBBBBBBBBB..."),  # 10
    _r("...BBBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 11
    _r("...BBBBBPPBDDDBBBBBBBBBBBBBBB.."),  # 12
    _r("...BBBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 13
    _r("...BBBBBPPBDDDBBBBBBBBBBBBBBB.."),  # 14
    _r("...BBBBBPPBBDDBBBBBBBBBBBBBBB.."),  # 15
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 16  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 17  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBD..."),  # 18
    _r("...BBBBBBBBDDBBBBBBBBBBBBBD..."),  # 19
    _r("...BBBBBBBBDDDBBBBBBBBBBBBD..."),  # 20
    _r("...BBBBBBBBDDBBBBBBBBBBBBBB..."),  # 21
    _r("....BBBBBBBDDDBBBBBBBBBBBBB..."),  # 22
    _r("....BBBBBBBDDBBBBBBBBBBBBB...."),  # 23
    _r("....BBBBBBBDDDBBBBBBBBBBBB...."),  # 24
    _r(".....BBBBBBDDBBBBBBBBBBBBB...."),  # 25
    _r("......BBBBPDDDBBBBBBBBBBB....."),  # 26
    _r(".......BBBBBDDBBBBBBBBBB......"),  # 27
    _r("........BBBBDDDBBBBBBBBB......"),  # 28
    _r(".........BBBBBBBBBBBBBB......."),  # 29
    _r("..........BBBBBBBBBBBB........"),  # 30
    _r("................................"),  # 31
]

# ────────────────────── talking 帧 ──────────────────────

_TALKING_OPEN1 = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("..........BBBBBBBBBB..........."),  # 2
    _r("........BBBBBBBBBBBBBB........."),  # 3
    _r(".......BBBLLBBBBBBBBBBB........"),  # 4
    _r("......BBBLLLBBBBBBBBBBBB......."),  # 5
    _r(".....BBBBLLBBBBBBBBBBBBBB......"),  # 6
    _r(".....BBBBLLBBBBBBBBBBBBBBB....."),  # 7
    _r("....BBBBPDDDBBBBBBBBBBBBBB....."),  # 8
    _r("....BBBBPPDDBBBBBBBBBBBBBBB...."),  # 9  open mouth area
    _r("....BBBBPPBDDBBBBBBBBBBBBBBB..."),  # 10
    _r("...BBBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 11
    _r("...BBBBBPPBDDDBBBBBBBBBBBBBBB.."),  # 12
    _r("...BBBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 13
    _r("...BBBBBPPBDDDBBBBBBBBBBBBBBB.."),  # 14
    _r("...BBBBBPPBBDDBBBBBBBBBBBBBBB.."),  # 15
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 16  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 17  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBD..."),  # 18
    _r("...BBBBBBBBDDBBBBBBBBBBBBBD..."),  # 19
    _r("...BBBBBBBBDDDBBBBBBBBBBBBD..."),  # 20
    _r("...BBBBBBBBDDBBBBBBBBBBBBBB..."),  # 21
    _r("....BBBBBBBDDDBBBBBBBBBBBBB..."),  # 22
    _r("....BBBBBBBDDBBBBBBBBBBBBB...."),  # 23
    _r("....BBBBBBBDDDBBBBBBBBBBBB...."),  # 24
    _r(".....BBBBBBDDBBBBBBBBBBBBB...."),  # 25
    _r("......BBBBPDDDBBBBBBBBBBB....."),  # 26
    _r(".......BBBBBDDBBBBBBBBBB......"),  # 27
    _r("........BBBBDDDBBBBBBBBB......"),  # 28
    _r(".........BBBBBBBBBBBBBB......."),  # 29
    _r("..........BBBBBBBBBBBB........"),  # 30
    _r("................................"),  # 31
]

_TALKING_OPEN2 = [
    _r("................................"),  # 0
    _r("................................"),  # 1
    _r("..........BBBBBBBBBB..........."),  # 2
    _r("........BBBBBBBBBBBBBB........."),  # 3
    _r(".......BBBLLBBBBBBBBBBB........"),  # 4
    _r("......BBBLLLBBBBBBBBBBBB......."),  # 5
    _r(".....BBBBLLBBBBBBBBBBBBBB......"),  # 6
    _r(".....BBBBLLBBBBBBBBBBBBBBB....."),  # 7
    _r("....BBBBPDDDBBBBBBBBBBBBBB....."),  # 8
    _r("....BBBBPPDDBBBBBBBBBBBBBBB...."),  # 9  wider mouth
    _r("....BBBBPPBDDBBBBBBBBBBBBBBB..."),  # 10
    _r("...BBBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 11
    _r("...BBBBBPPBDDDBBBBBBBBBBBBBBB.."),  # 12
    _r("...BBBBBPPBDDBBBBBBBBBBBBBBBB.."),  # 13
    _r("...BBBBBPPBDDDBBBBBBBBBBBBBBB.."),  # 14
    _r("...BBBBBPPBBDDBBBBBBBBBBBBBBB.."),  # 15
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 16  cheeks!
    _r("..CCCCBBBBDDBBBBBBBBBDDCCCC..."),  # 17  cheeks!
    _r("...BBBBBBBDDDBBBBBBBBBBBBBD..."),  # 18
    _r("...BBBBBBBBDDBBBBBBBBBBBBBD..."),  # 19
    _r("...BBBBBBBBDDDBBBBBBBBBBBBD..."),  # 20
    _r("...BBBBBBBBDDBBBBBBBBBBBBBB..."),  # 21
    _r("....BBBBBBBDDDBBBBBBBBBBBBB..."),  # 22
    _r("....BBBBBBBDDBBBBBBBBBBBBB...."),  # 23
    _r("....BBBBBBBDDDBBBBBBBBBBBB...."),  # 24
    _r(".....BBBBBBDDBBBBBBBBBBBBB...."),  # 25
    _r("......BBBBPDDDBBBBBBBBBBB....."),  # 26
    _r(".......BBBBBDDBBBBBBBBBB......"),  # 27
    _r("........BBBBDDDBBBBBBBBB......"),  # 28
    _r(".........BBBBBBBBBBBBBB......."),  # 29
    _r("..........BBBBBBBBBBBB........"),  # 30
    _r("................................"),  # 31
]

# ────────────────────── FRAMES 字典 ──────────────────────

FRAMES = {
    "idle": [_IDLE_NEUTRAL, _IDLE_SQUISH, _IDLE_BLINK],
    "thinking": [_THINKING_NEUTRAL],
    "celebrating": [_CELEBRATING_BOUNCE1, _CELEBRATING_BOUNCE2],
    "hungry": [_HUNGRY_DROOP1, _HUNGRY_DROOP2],
    "sleeping": [_SLEEPING_CLOSED1, _SLEEPING_CLOSED2],
    "talking": [_TALKING_OPEN1, _TALKING_OPEN2],
}

del _r
