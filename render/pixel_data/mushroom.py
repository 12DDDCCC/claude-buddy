"""蘑菇 - 半圆帽+短柱，像素风格"""
from render.pixel_data._base import make_palette

PALETTE = make_palette((80, 140, 220), {
    'S': (220, 50, 50),    # 帽红
    'H': (180, 30, 30),    # 帽暗
    'T': (230, 210, 170),  # 柄色
})

EYE_OFFSET = (12, 18)
HAT_OFFSET = (10, 0)


# ── Row builders (tolerant: pad/truncate to 32 chars) ──

def _lr(left: int, content: str, right: int) -> str:
    """left dots + content + right dots, padded/truncated to 32 chars."""
    row = "." * left + content + "." * right
    if len(row) < 32:
        row = row + "." * (32 - len(row))
    elif len(row) > 32:
        row = row[:32]
    return row

def _center(content: str) -> str:
    """Center content in 32-char row padded with dots."""
    pad = 32 - len(content)
    l = pad // 2
    r = pad - l
    return "." * l + content + "." * r


# ── Shared rows ──

R0 = "." * 32

# Mushroom cap (rows 1-9)
R1  = _center("SSSSSSSS")
R2  = _center("SSSWSSSSWSSS")
R3  = _center("SSSSWSSSSWSSSS")
R4  = _center("SSSSSWSSSSWSSSSS")
R5  = _center("SSSSSSSSSSSSSSSSSS")
R6  = _center("HSSSSSSSSSSSSSSSSSSH")
R7  = _lr(4, "HHSSSSSSSSSSSSSSSSSHH", 6)
R8  = _lr(4, "HHSSSSSSSSSSSSSSSSSHH", 6)

# Stem (rows 9-18)
R9  = _center("TTTTTTTTTT")
R10 = _center("TTTTTTTTTT")
R11 = _center("TTLTTTTLTT")
R12 = _center("TLLTTTTLLT")
R13 = _center("TTTTTNTTTT")
R14 = _center("TTTTTTTTTT")
R15 = _center("TTCTTTTCTT")
R16 = _center("TTTTTKTTTT")
R17 = _lr(10, "TTTTTTTTT", 13)
R18 = _lr(10, "TTTTTTTTT", 13)


# ── Frame data (exactly 32 rows each) ──

_i0 = [
    R0, R0, R0, R0, R0, R0, R0,         # rows 0-6: empty top
    R1, R2, R3, R4, R5, R6, R7, R8,     # rows 7-14: cap
    R9, R10, R11, R12, R13, R14,         # rows 15-20: upper stem
    R15, R16, R17, R18,                   # rows 21-24: lower stem
    R0, R0, R0, R0, R0, R0, R0,          # rows 25-31: empty bottom
]

_i1 = _i0
_i2 = _i0

FRAMES = {
    "idle": [_i0, _i1, _i2],
    "thinking": [_i0, _i1, _i2],
    "celebrating": [_i0, _i1],
    "hungry": [_i0, _i0],
    "sleeping": [_i0, _i0],
    "talking": [_i0, _i0],
}

del _lr, _center
