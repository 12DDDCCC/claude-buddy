"""像素数据基础：共享调色板、眼睛/帽子叠加、工具函数"""
from buddy.species import Rarity

# ── 稀有度 → 身体主色 ──
RARITY_BODY_COLORS = {
    Rarity.COMMON:    (80, 140, 220),
    Rarity.UNCOMMON:  (80, 200, 120),
    Rarity.RARE:      (100, 150, 255),
    Rarity.EPIC:      (170, 100, 255),
    Rarity.LEGENDARY: (255, 200, 60),
}

# 闪光身体色
SHINY_BODY_COLOR = (255, 215, 0)


def make_palette(body_rgb, extras=None):
    """根据身体主色生成完整调色板。

    固定索引:
      '.' = 透明
      'B' = 身体主色
      'D' = 身体暗色 (各通道-30)
      'L' = 身体亮色 (各通道+30)
      'E' = 眼睛 (30,30,50)
      'W' = 眼白 (255,255,255)
      'K' = 线条/嘴 (60,60,80)
      'C' = 腮红 (255,160,180)
      'N' = 鼻子 (255,140,140)

    extras: dict of char->rgb for species-specific colors
    """
    br, bg, bb = body_rgb
    dark = (max(br - 30, 0), max(bg - 30, 0), max(bb - 30, 0))
    light = (min(br + 30, 255), min(bg + 30, 255), min(bb + 30, 255))
    pal = {
        '.': None,
        'B': body_rgb,
        'D': dark,
        'L': light,
        'E': (30, 30, 50),
        'W': (255, 255, 255),
        'K': (60, 60, 80),
        'C': (255, 160, 180),
        'N': (255, 140, 140),
    }
    if extras:
        pal.update(extras)
    return pal


def resolve_palette(palette, rarity, shiny=False):
    """根据稀有度/闪光替换 B/D/L 三个身体色索引。"""
    if shiny:
        body = SHINY_BODY_COLOR
    else:
        body = RARITY_BODY_COLORS.get(rarity, RARITY_BODY_COLORS[Rarity.COMMON])
    br, bg, bb = body
    dark = (max(br - 30, 0), max(bg - 30, 0), max(bb - 30, 0))
    light = (min(br + 30, 255), min(bg + 30, 255), min(bb + 30, 255))
    resolved = dict(palette)
    resolved['B'] = body
    resolved['D'] = dark
    resolved['L'] = light
    return resolved


# ── 眼睛叠加 (6x4 像素网格) ──
# 每种眼睛样式: 列表 of 行字符串
# '.' = 不覆盖, 其他字符 = 覆盖到对应调色板色
EYE_OVERLAYS = {
    "normal": [
        "..EW..",
        "..EW..",
        "..EW..",
        "......",
    ],
    "big": [
        ".EWWE.",
        ".EWWE.",
        ".EWWE.",
        "......",
    ],
    "narrow": [
        "..KK..",
        "..EW..",
        "..KK..",
        "......",
    ],
    "star": [
        "..EW..",
        ".EEWE.",
        "..EW..",
        "......",
    ],
    "heart": [
        ".C..C.",
        ".CWWC.",
        "..CC..",
        "......",
    ],
    "heterochromia": [
        ".EWWE.",
        ".EWWK.",
        ".EWWE.",
        "......",
    ],
}

# ── 帽子叠加 (10x8 像素网格) ──
HAT_OVERLAYS = {
    "none": None,
    "crown": [
        "....Y....",
        "...YYY...",
        "..YYYYY..",
        ".YYYYYYY.",
        ".YYYYYYY.",
        "..........",
        "..........",
        "..........",
    ],
    "wizard": [
        "....P....",
        "...PPP...",
        "..PPPPP..",
        ".PPPPPPP.",
        ".LLLLLLL.",
        "..........",
        "..........",
        "..........",
    ],
    "chef": [
        "..........",
        ".WWWWWWW.",
        ".WWWWWWW.",
        ".WWWWWWW.",
        "..LLLLL..",
        "..........",
        "..........",
        "..........",
    ],
    "bow": [
        "..........",
        "..R...R...",
        "...RRR....",
        "..R...R...",
        "..........",
        "..........",
        "..........",
        "..........",
    ],
    "helmet": [
        "..........",
        "..LLLLL..",
        ".LLLLLLL.",
        ".LLLLLLL.",
        "..LLLLL..",
        "..........",
        "..........",
        "..........",
    ],
    "party": [
        "....P....",
        "...PPP...",
        "..PPPPP..",
        ".RRRRRRR.",
        ".RRRRRRR.",
        "..........",
        "..........",
        "..........",
    ],
    "halo": [
        "..........",
        "..YYYYY..",
        ".Y.....Y.",
        "..YYYYY..",
        "..........",
        "..........",
        "..........",
        "..........",
    ],
}

# 帽子额外调色板色
HAT_PALETTE = {
    'Y': (255, 215, 0),   # 金色(皇冠/光环)
    'P': (160, 80, 220),  # 紫色(巫师帽)
    'R': (255, 80, 80),   # 红色(蝴蝶结/派对)
}

# ── 状态叠加层 ──
# 每种状态叠加: 32x32 网格, '.' = 不覆盖
STATE_OVERLAYS = {
    "thinking": {
        # 头顶思考点 (3帧动画)
        0: [
            "..............W.................",
            "................................",
            "................................",
        ] + ["." * 32] * 29,
        1: [
            "..............W.................",
            ".............W................",
            "................................",
        ] + ["." * 32] * 29,
        2: [
            "..............W.................",
            ".............W................",
            "............W.................",
        ] + ["." * 32] * 29,
    },
    "sleeping": {
        # Zzz
        0: [
            "..............W.................",
            ".............W................",
            "............W.................",
        ] + ["." * 32] * 29,
        1: [
            ".............WW................",
            "............W.W................",
            ".............WW................",
        ] + ["." * 32] * 29,
    },
    "hungry": {
        # 垂眼 + 口水
        0: ["." * 32] * 12 + [
            "......KK....KK................",
            "......EE....EE................",
            "................................",
            "................................",
            "..........N....................",
            "...........W...................",
        ] + ["." * 32] * 14,
        1: ["." * 32] * 12 + [
            "......KK....KK................",
            "......EE....EE................",
            "................................",
            "................................",
            "..........N....................",
            "............W..................",
        ] + ["." * 32] * 14,
    },
    "celebrating": {
        # 星星
        0: [
            "...........Y...................",
            "..........YYY..................",
            "...........Y...................",
        ] + ["." * 32] * 29,
        1: [
            "..........Y....................",
            ".........YYY...................",
            "..........Y....................",
        ] + ["." * 32] * 29,
    },
}


def render_pixels(surface, grid, palette, x_offset=0, y_offset=0):
    """将像素网格渲染到 surface 上。

    容错处理：行不足32字符时补'.'，超过32字符时截断；
    行数不足32时补空行，超过32时截断。

    Args:
        surface: pygame.Surface (已设 colorkey)
        grid: list of strings (每行像素)
        palette: dict of char->rgb or None
        x_offset, y_offset: 渲染偏移
    """
    sw = surface.get_width()
    sh = surface.get_height()
    for y in range(min(len(grid), sh)):
        row = grid[y]
        # 补齐或截断到32字符
        if len(row) < 32:
            row = row + '.' * (32 - len(row))
        elif len(row) > 32:
            row = row[:32]
        for x, ch in enumerate(row):
            color = palette.get(ch)
            if color is not None:
                px = x_offset + x
                py = y_offset + y
                if 0 <= px < sw and 0 <= py < sh:
                    surface.set_at((px, py), color)


def overlay_pixels(surface, overlay_grid, palette, x_offset=0, y_offset=0):
    """叠加像素到 surface（跳过 '.' 字符）。

    容错处理：行不足32字符时补'.'，超过32字符时截断。
    """
    sw = surface.get_width()
    sh = surface.get_height()
    for y in range(min(len(overlay_grid), sh)):
        row = overlay_grid[y]
        if len(row) < 32:
            row = row + '.' * (32 - len(row))
        elif len(row) > 32:
            row = row[:32]
        for x, ch in enumerate(row):
            if ch == '.':
                continue
            color = palette.get(ch)
            if color is not None:
                px = x_offset + x
                py = y_offset + y
                if 0 <= px < sw and 0 <= py < sh:
                    surface.set_at((px, py), color)
