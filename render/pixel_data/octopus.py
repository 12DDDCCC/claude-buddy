"""Octopus species pixel data — 32x32 cute round-headed octopus with wavy tentacles"""
from render.pixel_data._base import make_palette

# ── Row normalisation ──

def _fix_row(row: str) -> str:
    """Pad with '.' or truncate to exactly 32 chars."""
    if len(row) < 32:
        return row + '.' * (32 - len(row))
    if len(row) > 32:
        return row[:32]
    return row

def _fix_frame(frame: list) -> list:
    """Normalise every row in a frame to 32 chars."""
    return [_fix_row(r) for r in frame]

# ── Species-specific extra palette keys ──
# S = suction cup (lighter body accent)
_EXTRAS = {
    'S': (180, 220, 255),   # suction cup light
}

PALETTE = make_palette((80, 140, 220), extras=_EXTRAS)

EYE_OFFSET = (12, 10)
HAT_OFFSET = (10, 0)

# ── 帧数据 ──
# 每帧 = 32 行 x 32 列字符网格
# B=身体主色 D=身体暗色 L=身体亮色 E=眼 W=白 K=线/嘴 C=腮红
# S=吸盘 N=鼻子 .=透明

# ────────────────────── idle 帧 (3帧: 触手波动) ──────────────────────

_IDLE_NEUTRAL = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3  head top
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5  highlight
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBWEEWWWBWEEWBBB.........",  # 12 eye row
    ".....BBBWEEWWWBWEEWBBB.........",  # 13 eye row
    ".....BBBBWWBBBBWWBBBB..........",  # 14 below eyes
    ".....BBBBBKBBBBKBBBBB..........",  # 15 brow line
    "......BBCCBBBBBCCBB............",  # 16 blush
    "......BBBKNNNNKBBB.............",  # 17 nose
    ".......BBBKWWKBBB..............",  # 18 mouth
    ".......BBBBBBBBBB..............",  # 19 chin
    "........BBBBBBBB...............",  # 20 neck
    ".......BBBBBBBBBB..............",  # 21 body top
    "......BBBBBBBBBBBB.............",  # 22 body
    "......BBBLBBBBBBBB.............",  # 23 body highlight
    "......BBBBBBBBBBBBB............",  # 24 body bottom
    ".....BBBB..BBB..BBBB...........",  # 25 tentacles start (6)
    "....BBBD...BBD...DBBB..........",  # 26
    "...BBBD....BBB....DBBB.........",  # 27
    "...DBB....BBBD....BBD..........",  # 28 tentacles curl
    "....BD...BBBBBD....BD..........",  # 29 suction cups
    "........BBDSSDBB...............",  # 30 tentacle tips
    "................................",  # 31
]

_IDLE_WAVE1 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBWEEWWWBWEEWBBB.........",  # 12
    ".....BBBWEEWWWBWEEWBBB.........",  # 13
    ".....BBBBWWBBBBWWBBBB..........",  # 14
    ".....BBBBBKBBBBKBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBKWWKBBB..............",  # 18
    ".......BBBBBBBBBB..............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB..BBB..BBBB...........",  # 25
    "....BBBD...BBD....DBBB.........",  # 26  right tentacle shifts
    "...BBBD....BBB.....DBBB........",  # 27
    "...DBB....BBBD......BBD........",  # 28
    "....BD...BBBBBD......BD........",  # 29
    ".........BBDSSDBB..............",  # 30
    "................................",  # 31
]

_IDLE_WAVE2 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBWEEWWWBWEEWBBB.........",  # 12
    ".....BBBWEEWWWBWEEWBBB.........",  # 13
    ".....BBBBWWBBBBWWBBBB..........",  # 14
    ".....BBBBBKBBBBKBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBKWWKBBB..............",  # 18
    ".......BBBBBBBBBB..............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    "....BBBB..BBB..BBBB............",  # 25  left tentacle shifts
    "...BBBD...BBD...DBBB...........",  # 26
    "..BBBD....BBB....DBBB..........",  # 27
    "..DBB....BBBD.....BBD..........",  # 28
    "...BD...BBBBBD.....BD..........",  # 29
    "........BBDSSDBB...............",  # 30
    "................................",  # 31
]

# ────────────────────── thinking 帧 ──────────────────────

_THINKING_1 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBKBBBBBKBBBBBB..........",  # 12 thinking brow (K over eyes)
    ".....BBBWEEWWWBWEEWBBB.........",  # 13 eyes looking up
    ".....BBBBWWBBBBWWBBBB..........",  # 14
    ".....BBBBBBBBBBBBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBKWWKBBB..............",  # 18
    ".......BBBBBBBBBB..............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB..BBB..BBBB...........",  # 25
    "....BBBD...BBD...DBBB..........",  # 26
    "...BBBD....BBB....DBBB.........",  # 27
    "...DBB....BBBD....BBD..........",  # 28
    "....BD...BBBBBD....BD..........",  # 29
    "........BBDSSDBB...............",  # 30
    "................................",  # 31
]

_THINKING_2 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBKBBBBBKBBBBBB..........",  # 12 thinking brow
    ".....BBBWEEWWWBWEEWBBB.........",  # 13
    ".....BBBBWWBBBBWWBBBB..........",  # 14
    ".....BBBBBBBBBBBBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBKWWKBBB..............",  # 18
    ".......BBBBBBBBBB..............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB..BBB..BBBB...........",  # 25
    "....BBBD...BBD....DBBB.........",  # 26 tentacle shift
    "...BBBD....BBB.....DBBB........",  # 27
    "...DBB....BBBD......BBD........",  # 28
    "....BD...BBBBBD......BD........",  # 29
    ".........BBDSSDBB..............",  # 30
    "................................",  # 31
]

# ────────────────────── celebrating 帧 (2帧) ──────────────────────

_CELEBRATING_UP1 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBWEEWWWBWEEWBBB.........",  # 12 happy eyes
    ".....BBBWEEWWWBWEEWBBB.........",  # 13
    ".....BBBBWWBBBBWWBBBB..........",  # 14
    ".....BBBBBKBBBBKBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBKKKKKBBB.............",  # 18 open happy mouth
    ".......BBBBKWKBBBB.............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB..BBB..BBBB...........",  # 25
    "....BBBD...BBD...DBBB..........",  # 26 tentacles spread
    "...BBBD....BBB....DBBB.........",  # 27
    "..DBB......BBBD.....BBD........",  # 28
    "..BD......BBBBBD.....BD........",  # 29
    "..........BBDSSDBB.............",  # 30
    "................................",  # 31
]

_CELEBRATING_UP2 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    ".........BBBBBBBB..............",  # 3  slightly raised
    "........BBBBBBBBBB.............",  # 4
    ".......BBLLBBBBBBB.............",  # 5
    "......BBLLBBBBBBBBB............",  # 6
    "......BBLBBBBBBBBBBB...........",  # 7
    ".....BBBBBBBBBBBBBBB...........",  # 8
    ".....BBBBBDDBBBBBBBB...........",  # 9
    "....BBBBBDDBBBBBBBBBB..........",  # 10
    "....BBBBDDDBBBBBBBBBB..........",  # 11
    "....BBBWEEWWWBWEEWBBB..........",  # 12
    "....BBBWEEWWWBWEEWBBB..........",  # 13
    "....BBBBWWBBBBWWBBBB...........",  # 14
    "....BBBBBKBBBBKBBBBB...........",  # 15
    ".....BBCCBBBBBCCBB.............",  # 16
    ".....BBBKNNNNKBBB..............",  # 17
    "......BBBKKKKKBBB..............",  # 18 open mouth
    "......BBBBKWKBBBB..............",  # 19
    ".......BBBBBBBB................",  # 20
    "......BBBBBBBBBB...............",  # 21
    ".....BBBBBBBBBBBB..............",  # 22
    ".....BBBLBBBBBBBB..............",  # 23
    ".....BBBBBBBBBBBBB.............",  # 24
    "....BBBB..BBB..BBBB............",  # 25
    "...BBBD...BBD...DBBB...........",  # 26
    "..BBBD....BBB....DBBB..........",  # 27
    "..DBB....BBBD.....BBD..........",  # 28
    "...BD...BBBBBD.....BD..........",  # 29
    "........BBDSSDBB...............",  # 30
    "................................",  # 31
]

# ────────────────────── hungry 帧 (2帧) ──────────────────────

_HUNGRY_1 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBKBBBBBKBBBBBB..........",  # 12 droopy brow
    ".....BBBWEEWWWBWEEWBBB.........",  # 13 sad eyes
    ".....BBBBWWBBBBWWBBBB..........",  # 14
    ".....BBBBBBBBBBBBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBBKWKKBBB.............",  # 18 drool line
    ".......BBBBBBBBBB..............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB..BBB..BBBB...........",  # 25
    "....BBBD...BBD...DBBB..........",  # 26
    "...BBBD....BBB....DBBB.........",  # 27
    "...DBB....BBBD....BBD..........",  # 28
    "....BD...BBBBBD....BD..........",  # 29
    "........BBDSSDBB...............",  # 30
    "................................",  # 31
]

_HUNGRY_2 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBKBBBBBKBBBBBB..........",  # 12 droopy brow
    ".....BBBWEEWWWBWEEWBBB.........",  # 13
    ".....BBBBWWBBBBWWBBBB..........",  # 14
    ".....BBBBBBBBBBBBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBBKWKKBBB.............",  # 18
    "..........K...BBBBB.............",  # 19 longer drool extends
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB..BBB..BBBB...........",  # 25
    "....BBBD...BBD...DBBB..........",  # 26
    "...BBBD....BBB....DBBB.........",  # 27
    "...DBB....BBBD....BBD..........",  # 28
    "....BD...BBBBBD....BD..........",  # 29
    "........BBDSSDBB...............",  # 30
    "................................",  # 31
]

# ────────────────────── sleeping 帧 (2帧) ──────────────────────

_SLEEPING_1 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBKKBBBBKKBBBBB..........",  # 12 closed eyes (K lines)
    ".....BBBKKBBBBKKBBBBB..........",  # 13
    ".....BBBBBBBBBBBBBBBB..........",  # 14
    ".....BBBBBBBBBBBBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBBKKKKBBBB............",  # 18 small sleeping mouth
    ".......BBBBBBBBBB..............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB..BBB..BBBB...........",  # 25 tentacles relaxed
    "....BBBD...BBD...DBBB..........",  # 26
    "...BBBD....BBB....DBBB.........",  # 27
    "...DBB....BBBD....BBD..........",  # 28
    "....BD...BBBBBD....BD..........",  # 29
    "........BBDSSDBB...............",  # 30
    "................................",  # 31
]

_SLEEPING_2 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBKKBBBBKKBBBBB..........",  # 12 closed eyes
    ".....BBBKKBBBBKKBBBBB..........",  # 13
    ".....BBBBBBBBBBBBBBBB..........",  # 14
    ".....BBBBBBBBBBBBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBBKKKKBBBB............",  # 18
    ".......BBBBBBBBBB..............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB...BBB...BBBB.........",  # 25 tentacles droopy
    "....BBBD....BBD....DBBB........",  # 26
    "...BBBD.....BBB.....DBBB.......",  # 27
    "...DBB.....BBBD......BBD.......",  # 28
    "....BD....BBBBBD......BD.......",  # 29
    ".........BBDSSDBB..............",  # 30
    "................................",  # 31
]

# ────────────────────── talking 帧 (2帧) ──────────────────────

_TALKING_1 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBWEEWWWBWEEWBBB.........",  # 12
    ".....BBBWEEWWWBWEEWBBB.........",  # 13
    ".....BBBBWWBBBBWWBBBB..........",  # 14
    ".....BBBBBKBBBBKBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBKKKKKBBB.............",  # 18 wide open mouth (talking)
    ".......BBBKWWKBBBB.............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB..BBB..BBBB...........",  # 25
    "....BBBD...BBD...DBBB..........",  # 26
    "...BBBD....BBB....DBBB.........",  # 27
    "...DBB....BBBD....BBD..........",  # 28
    "....BD...BBBBBD....BD..........",  # 29
    "........BBDSSDBB...............",  # 30
    "................................",  # 31
]

_TALKING_2 = [
    "................................",  # 0
    "................................",  # 1
    "................................",  # 2
    "..........BBBBBBBB.............",  # 3
    ".........BBBBBBBBBB............",  # 4
    "........BBLLBBBBBBB............",  # 5
    ".......BBLLBBBBBBBBB...........",  # 6
    ".......BBLBBBBBBBBBBB..........",  # 7
    "......BBBBBBBBBBBBBBB..........",  # 8
    "......BBBBBDDBBBBBBBB..........",  # 9
    ".....BBBBBDDBBBBBBBBBB.........",  # 10
    ".....BBBBDDDBBBBBBBBBB.........",  # 11
    ".....BBBWEEWWWBWEEWBBB.........",  # 12
    ".....BBBWEEWWWBWEEWBBB.........",  # 13
    ".....BBBBWWBBBBWWBBBB..........",  # 14
    ".....BBBBBKBBBBKBBBBB..........",  # 15
    "......BBCCBBBBBCCBB............",  # 16
    "......BBBKNNNNKBBB.............",  # 17
    ".......BBBKKKBBBB...............",  # 18 smaller mouth (talking alt)
    ".......BBBKWWKBBBB...............",  # 19
    "........BBBBBBBB...............",  # 20
    ".......BBBBBBBBBB..............",  # 21
    "......BBBBBBBBBBBB.............",  # 22
    "......BBBLBBBBBBBB.............",  # 23
    "......BBBBBBBBBBBBB............",  # 24
    ".....BBBB..BBB..BBBB...........",  # 25
    "....BBBD...BBD...DBBB..........",  # 26
    "...BBBD....BBB....DBBB.........",  # 27
    "...DBB....BBBD....BBD..........",  # 28
    "....BD...BBBBBD....BD..........",  # 29
    "........BBDSSDBB...............",  # 30
    "................................",  # 31
]

# ────────────────────── FRAMES 字典 ──────────────────────

FRAMES = {
    "idle": [_fix_frame(_IDLE_NEUTRAL), _fix_frame(_IDLE_WAVE1), _fix_frame(_IDLE_WAVE2)],
    "thinking": [_fix_frame(_THINKING_1), _fix_frame(_THINKING_2)],
    "celebrating": [_fix_frame(_CELEBRATING_UP1), _fix_frame(_CELEBRATING_UP2)],
    "hungry": [_fix_frame(_HUNGRY_1), _fix_frame(_HUNGRY_2)],
    "sleeping": [_fix_frame(_SLEEPING_1), _fix_frame(_SLEEPING_2)],
    "talking": [_fix_frame(_TALKING_1), _fix_frame(_TALKING_2)],
}
