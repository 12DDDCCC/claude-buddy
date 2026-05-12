"""企鹅物种像素数据：32x32 像素画，可爱圆润企鹅

设计：可爱企鹅，椭圆身体，白色肚皮中心，小翅膀(D暗色)，橙色喙(O)和脚蹼(O)
"""
from render.pixel_data._base import make_palette

# 额外调色板色: 'O' = 喙/脚蹼橙色
PALETTE = make_palette(
    body_rgb=(80, 140, 220),       # B: 企鹅身体蓝 (COMMON)
    extras={
        'O': (255, 140, 40),       # 喙和脚蹼的橙色
    },
)

EYE_OFFSET = (12, 12)
HAT_OFFSET = (10, 0)

# ── 辅助函数 ──
def _pad(content: str, center: int = 16) -> str:
    """将content居中放置在32字符行中，center为content中心在行中的位置(0-indexed)"""
    c_len = len(content)
    start = center - c_len // 2
    if start < 0:
        start = 0
    row = "." * start + content + "." * (32 - start - c_len)
    return row

def _row(left: int, content: str) -> str:
    """left个点 + content + 填充到32"""
    right = 32 - left - len(content)
    return "." * left + content + "." * right


FRAMES = {
    # ── idle: 3帧，微微晃动 ──
    "idle": [
        # idle 0 — 标准站立
        [
            _row(0, _row(11, "BBBBBBB") + "............."[7:]),  # 3 - 不对
        ],
    ],
}

# 上面的方法也不对，让我直接用最简单的方式：每行写明32字符

del FRAMES  # 删掉上面的错误内容

# 用纯手工方式，每行32字符，用辅助r检查
def r(s):
    """Tolerant row helper: pad with '.' or truncate to exactly 32 chars."""
    if len(s) < 32:
        s = s + '.' * (32 - len(s))
    elif len(s) > 32:
        s = s[:32]
    return s

E = "." * 32

FRAMES = {
    "idle": [
        [  # idle 0 — 标准站立
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            r("...........BBBBBBB............"),     # 3
            r("..........BBBBBBBBB..........."),     # 4
            r(".........BBBBBBBBBBB.........."),     # 5
            r(".........BBBWWWWWBBBB........"),      # 6
            r("........BBBWWWWWWWBBB........"),      # 7
            r("........BBWWWWWWWWWBB........"),      # 8
            r("........BBBWWWWWWWBBBB......."),      # 9
            r(".......BBBBBWWWWBBBBB........"),      # 10
            r(".......BBBBBBBBBBBBBBB......."),      # 11
            r("......BBBBBBBBBBBBBBBBB......"),      # 12
            r("......BBBBBBBBBBBBBBBBB......"),      # 13
            r("......BBDBBBBBBBBBBBDBB......"),      # 14
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 15
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 16
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 17
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 18
            r("......BBBBBBBBBBBBBBBBB......"),      # 19
            r("......BBBBBBBBBBBBBBBBB......"),      # 20
            r(".......BBBBBBBBBBBBBBB......."),      # 21
            r("........BBBBBBBBBBBBP........"),      # 22
            r(".........BBBBBBBBBBB........."),      # 23
            r("..........OOO...OOO.........."),      # 24
            r(".........OOOO...OOOO........."),      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
        [  # idle 1 — 左倾
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            r("..........BBBBBBBB............"),     # 3
            r(".........BBBBBBBBBB..........."),     # 4
            r("........BBBBBBBBBBBB.........."),     # 5
            r("........BBBWWWWWBBBB........."),      # 6
            r(".......BBBWWWWWWWBBBB........"),      # 7
            r(".......BBWWWWWWWWWBBB........"),      # 8
            r(".......BBBWWWWWWWBBBBB......."),      # 9
            r("......BBBBBWWWWBBBBBB........"),      # 10
            r("......BBBBBBBBBBBBBBBB......."),      # 11
            r(".....BBBBBBBBBBBBBBBBBB......"),      # 12
            r(".....BBBBBBBBBBBBBBBBBB......"),      # 13
            r(".....BBDBBBBBBBBBBBBDBB......"),      # 14
            r("....BBDBBBBBBBBBBBBBBDBB....."),      # 15
            r("....BBDBBBBBBBBBBBBBBDBB....."),      # 16
            r("....BBBBBBBBBBBBBBBBBBBB....."),      # 17
            r("....BBBBBBBBBBBBBBBBBBBB....."),      # 18
            r(".....BBBBBBBBBBBBBBBBBB......"),      # 19
            r(".....BBBBBBBBBBBBBBBBBB......"),      # 20
            r("......BBBBBBBBBBBBBBBB......."),      # 21
            r(".......BBBBBBBBBBBBBB........"),      # 22
            r("........BBBBBBBBBBBB........."),      # 23
            r(".........OOO..OOO............"),      # 24
            r("........OOOO..OOOO..........."),      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
        [  # idle 2 — 右倾
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            r("............BBBBBBB..........."),     # 3
            r("...........BBBBBBBBB.........."),     # 4
            r("..........BBBBBBBBBBB........."),     # 5
            r("..........BBBWWWWWBBBB......."),      # 6
            r("..........BBBWWWWWWBBB......."),      # 7
            r("..........BBWWWWWWWWBB......."),      # 8
            r("..........BBWWWWWWBBBBB....."),      # 9
            r(".........BBBBWWWWBBBBB......."),      # 10
            r(".........BBBBBBBBBBBBBB......"),      # 11
            r("........BBBBBBBBBBBBBBBB....."),      # 12
            r("........BBBBBBBBBBBBBBBB....."),      # 13
            r("........BBDBBBBBBBBBBBDB....."),      # 14
            r(".......BBDBBBBBBBBBBBBDBB...."),      # 15
            r(".......BBDBBBBBBBBBBBBDBB...."),      # 16
            r(".......BBBBBBBBBBBBBBBBBB...."),      # 17
            r(".......BBBBBBBBBBBBBBBBBB...."),      # 18
            r("........BBBBBBBBBBBBBBBB....."),      # 19
            r("........BBBBBBBBBBBBBBBB....."),      # 20
            r(".........BBBBBBBBBBBBBB......"),      # 21
            r("..........BBBBBBBBBBBB......."),      # 22
            r("...........BBBBBBBBBB........"),      # 23
            r("............OOO..OOO........."),      # 24
            r("...........OOOO..OOOO........"),      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
    ],

    "thinking": [
        [  # thinking — 头微歪，脚分开
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            r("..........BBBBBBBBB..........."),     # 3
            r(".........BBBBBBBBBBB.........."),     # 4
            r("........BBBBBBBBBBBBB........."),     # 5
            r("........BBBWWWWWBBBBB........"),      # 6
            r(".......BBBWWWWWWWBBBBB......."),      # 7
            r(".......BBWWWWWWWWWBBBB......."),      # 8
            r(".......BBBWWWWWWWBBBBB......."),      # 9
            r("......BBBBBWWWWBBBBBBB......."),      # 10
            r("......BBBBBBBBBBBBBBBBB......"),      # 11
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 12
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 13
            r(".....BBDBBBBBBBBBBBBDBBB....."),      # 14
            r("....BBDBBBBBBBBBBBBBBDBBB...."),      # 15
            r("....BBDBBBBBBBBBBBBBBDBBB...."),      # 16
            r("....BBBBBBBBBBBBBBBBBBBBB...."),      # 17
            r("....BBBBBBBBBBBBBBBBBBBBB...."),      # 18
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 19
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 20
            r("......BBBBBBBBBBBBBBBBB......"),      # 21
            r(".......BBBBBBBBBBBBBBB......."),      # 22
            r("........BBBBBBBBBBBBP........"),      # 23
            r("........OOO.....OOO.........."),      # 24
            r(".......OOOO....OOOO........."),      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
    ],

    "celebrating": [
        [  # celebrating 0 — 翅膀举起
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            r("DB.......BBBBBBBBB........BD.."),     # 3
            r("DB......BBBBBBBBBBB.......BD.."),     # 4
            r(".........BBBBBBBBBBB........."),     # 5
            r(".........BBBWWWWWBBBB........"),      # 6
            r("........BBBWWWWWWWBBB........"),      # 7
            r("........BBWWWWWWWWWBB........"),      # 8
            r("........BBBWWWWWWWBBBB......."),      # 9
            r(".......BBBBBWWWWBBBBB........"),      # 10
            r(".......BBBBBBBBBBBBBBB......."),      # 11
            r("......BBBBBBBBBBBBBBBBB......"),      # 12
            r("......BBBBBBBBBBBBBBBBB......"),      # 13
            r("......BBDBBBBBBBBBBBDBB......"),      # 14
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 15
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 16
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 17
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 18
            r("......BBBBBBBBBBBBBBBBB......"),      # 19
            r("......BBBBBBBBBBBBBBBBB......"),      # 20
            r(".......BBBBBBBBBBBBBBB......."),      # 21
            r("........BBBBBBBBBBBBP........"),      # 22
            r(".........BBBBBBBBBBB........."),      # 23
            r("..........OOO...OOO.........."),      # 24
            r(".........OOOO...OOOO........."),      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
        [  # celebrating 1 — 跳起来离地
            E,                                      # 0
            E,                                      # 1
            r("DB.......BBBBBBBBB........BD.."),     # 2
            r("DB......BBBBBBBBBBB.......BD.."),     # 3
            r(".........BBBBBBBBBBB........."),     # 4
            r(".........BBBWWWWWBBBB........"),      # 5
            r("........BBBWWWWWWWBBB........"),      # 6
            r("........BBWWWWWWWWWBB........"),      # 7
            r("........BBBWWWWWWWBBBB......."),      # 8
            r(".......BBBBBWWWWBBBBB........"),      # 9
            r(".......BBBBBBBBBBBBBBB......."),      # 10
            r("......BBBBBBBBBBBBBBBBB......"),      # 11
            r("......BBBBBBBBBBBBBBBBB......"),      # 12
            r("......BBDBBBBBBBBBBBDBB......"),      # 13
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 14
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 15
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 16
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 17
            r("......BBBBBBBBBBBBBBBBB......"),      # 18
            r("......BBBBBBBBBBBBBBBBB......"),      # 19
            r(".......BBBBBBBBBBBBBBB......."),      # 20
            r("........BBBBBBBBBBBBP........"),      # 21
            r(".........BBBBBBBBBBB........."),      # 22
            E,                                      # 23
            r("..........OOO...OOO.........."),      # 24
            r(".........OOOO...OOOO........."),      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
    ],

    "hungry": [
        [  # hungry 0 — 缩着肚子
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            r("...........BBBBBBB............"),     # 3
            r("..........BBBBBBBBB..........."),     # 4
            r(".........BBBBBBBBBBB.........."),     # 5
            r(".........BBBWWWWWBBBB........"),      # 6
            r("........BBBWWWWWWWBBB........"),      # 7
            r("........BBWWWWWWWWWBB........"),      # 8
            r("........BBBWWWWWWWBBBB......."),      # 9
            r(".......BBBBBWWWWBBBBB........"),      # 10
            r(".......BBBBBBBBBBBBBBB......."),      # 11
            r("......BBBBBBBBBBBBBBBBB......"),      # 12
            r("......BBBBBBBBBBBBBBBBB......"),      # 13
            r("......BBDBBBBBBBBBBBDBB......"),      # 14
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 15
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 16
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 17
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 18
            r("......BBBBBBBBBBBBBBBBB......"),      # 19
            r("......BBBBBBBBBBBBBBBBB......"),      # 20
            r(".......BBBBBBBBBBBBBBB......."),      # 21
            r("........BBBBBBBBBBBBP........"),      # 22
            r(".........BBBBBBBBBBB........."),      # 23
            r("..........OOO...OOO.........."),      # 24
            r(".........OOOO...OOOO........."),      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
        [  # hungry 1 — 身体微缩 + 脚并拢
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            r("...........BBBBBBB............"),     # 3
            r("..........BBBBBBBBB..........."),     # 4
            r(".........BBBBBBBBBBB.........."),     # 5
            r(".........BBBWWWWWBBBB........"),      # 6
            r("........BBBWWWWWWWBBB........"),      # 7
            r("........BBWWWWWWWWWBB........"),      # 8
            r("........BBBWWWWWWWBBBB......."),      # 9
            r(".......BBBBBWWWWBBBBB........"),      # 10
            r(".......BBBBBBBBBBBBBBB......."),      # 11
            r("......BBBBBBBBBBBBBBBBB......"),      # 12
            r("......BBBBBBBBBBBBBBBBB......"),      # 13
            r("......BBDBBBBBBBBBBBDBB......"),      # 14
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 15
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 16
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 17
            r("......BBBBBBBBBBBBBBBBB......"),      # 18
            r("......BBBBBBBBBBBBBBBBB......"),      # 19
            r(".......BBBBBBBBBBBBBBB......."),      # 20
            r("........BBBBBBBBBBBBP........"),      # 21
            r(".........BBBBBBBBBBB........."),      # 22
            r("..........OOO..OOO..........."),      # 23
            r(".........OOOOOOOOO..........."),      # 24
            E,                                      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
    ],

    "sleeping": [
        [  # sleeping 0 — 蜷缩闭眼
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            E,                                      # 3
            E,                                      # 4
            E,                                      # 5
            r("...........BBBBBBB............"),     # 6
            r("..........BBBBBBBBB..........."),     # 7
            r(".........BBBWWWWWBBBB........"),      # 8
            r("........BBBWWWWWWWBBB........"),      # 9
            r("........BBWWWWWWWWWBB........"),      # 10
            r("........BBBWWWWWWWBBB........"),      # 11
            r(".......BBBBBWWWWBBBBB........"),      # 12
            r("......BBBBBBBBBBBBBBBBB......"),      # 13
            r("......BBBBBBBBBBBBBBBBB......"),      # 14
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 15
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 16
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 17
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 18
            r("......BBBBBBBBBBBBBBBBB......"),      # 19
            r(".......BBBBBBBBBBBBBBB......."),      # 20
            r("........BBBBBBBBBBBBP........"),      # 21
            r(".........BBBBBBBBBBB........."),      # 22
            r("..........OOO...OOO.........."),      # 23
            r(".........OOOO...OOOO........."),      # 24
            E,                                      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
        [  # sleeping 1 — 更蜷一点
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            E,                                      # 3
            E,                                      # 4
            E,                                      # 5
            E,                                      # 6
            r("..........BBBBBBBBB..........."),     # 7
            r(".........BBBWWWWWBBBB........"),      # 8
            r("........BBBWWWWWWWBBB........"),      # 9
            r("........BBWWWWWWWWWBB........"),      # 10
            r("........BBBWWWWWWWBBB........"),      # 11
            r(".......BBBBBWWWWBBBBB........"),      # 12
            r("......BBBBBBBBBBBBBBBBB......"),      # 13
            r("......BBBBBBBBBBBBBBBBB......"),      # 14
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 15
            r(".....BBDBBBBBBBBBBBBBBDB....."),      # 16
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 17
            r("......BBBBBBBBBBBBBBBBB......"),      # 18
            r(".......BBBBBBBBBBBBBBB......."),      # 19
            r("........BBBBBBBBBBBBP........"),      # 20
            r(".........BBBBBBBBBBB........."),      # 21
            r("..........OOO...OOO.........."),      # 22
            r(".........OOOO...OOOO........."),      # 23
            E,                                      # 24
            E,                                      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
    ],

    "talking": [
        [  # talking 0 — 嘴闭合(橙色喙在身体中部)
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            r("...........BBBBBBB............"),     # 3
            r("..........BBBBBBBBB..........."),     # 4
            r(".........BBBBBBBBBBB.........."),     # 5
            r(".........BBBWWWWWBBBB........"),      # 6
            r("........BBBWWWWWWWBBB........"),      # 7
            r("........BBWWWWWWWWWBB........"),      # 8
            r("........BBBWWWWWWWBBBB......."),      # 9
            r(".......BBBBBWWWWBBBBB........"),      # 10
            r(".......BBBBBBBBBBBBBBB......."),      # 11
            r("......BBBBBBBBBBBBBBBBB......"),      # 12
            r("......BBBBBBBBBBBBBBBBB......"),      # 13
            r("......BBDBBBBBBBBBBBDBB......"),      # 14
            r(".....BBDBBBOOOOOOBBBBDB....."),      # 15
            r(".....BBBBBOOOOOOOOBBBBB....."),      # 16
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 17
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 18
            r("......BBBBBBBBBBBBBBBBB......"),      # 19
            r("......BBBBBBBBBBBBBBBBB......"),      # 20
            r(".......BBBBBBBBBBBBBBB......."),      # 21
            r("........BBBBBBBBBBBBP........"),      # 22
            r(".........BBBBBBBBBBB........."),      # 23
            r("..........OOO...OOO.........."),      # 24
            r(".........OOOO...OOOO........."),      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
        [  # talking 1 — 嘴张大
            E,                                      # 0
            E,                                      # 1
            E,                                      # 2
            r("...........BBBBBBB............"),     # 3
            r("..........BBBBBBBBB..........."),     # 4
            r(".........BBBBBBBBBBB.........."),     # 5
            r(".........BBBWWWWWBBBB........"),      # 6
            r("........BBBWWWWWWWBBB........"),      # 7
            r("........BBWWWWWWWWWBB........"),      # 8
            r("........BBBWWWWWWWBBBB......."),      # 9
            r(".......BBBBBWWWWBBBBB........"),      # 10
            r(".......BBBBBBBBBBBBBBB......."),      # 11
            r("......BBBBBBBBBBBBBBBBB......"),      # 12
            r("......BBBBBBBBBBBBBBBBB......"),      # 13
            r("......BBDBBBBBBBBBBBDBB......"),      # 14
            r(".....BBDBBBOOOOOOOBBBDB....."),      # 15
            r(".....BBBBBOOOOOOOOOBBBBB...."),      # 16
            r(".....BBBBBBBBBBBBBBBBBBB....."),      # 17
            r("......BBBBBBBBBBBBBBBBB......"),      # 18
            r("......BBBBBBBBBBBBBBBBB......"),      # 19
            r(".......BBBBBBBBBBBBBBB......."),      # 20
            r("........BBBBBBBBBBBBP........"),      # 21
            r(".........BBBBBBBBBBB........."),      # 22
            r("..........OOO...OOO.........."),      # 23
            r(".........OOOO...OOOO........."),      # 24
            E,                                      # 25
            E,                                      # 26
            E,                                      # 27
            E,                                      # 28
            E,                                      # 29
            E,                                      # 30
            E,                                      # 31
        ],
    ],
}
