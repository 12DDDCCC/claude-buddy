"""Robot species pixel data — cute boxy robot companion

Generated with precise 32-char row validation.
Layout: antenna (rows 2-6), head (rows 7-18), neck (19),
        body with screen (rows 20-26), arms (27-28), legs (29-30)
"""
from render.pixel_data._base import make_palette

# Extra palette keys:
#   S = (100, 200, 255)  screen cyan
#   A = (150, 150, 160)  metal gray
#   H = (120, 120, 130)  metal dark
#   R = (255, 60, 60)    LED red
PALETTE = make_palette(
    (80, 140, 220),
    extras={
        'S': (100, 200, 255),  # screen cyan
        'A': (150, 150, 160),  # metal gray
        'H': (120, 120, 130),  # metal dark
        'R': (255, 60, 60),    # LED red
    },
)

EYE_OFFSET = (12, 10)
HAT_OFFSET = (10, 0)


def _c(content: str, width: int = 32) -> str:
    """Center content in a width-char string, pad with dots. Pads/truncates to width."""
    total_pad = width - len(content)
    left = total_pad // 2
    right = total_pad - left
    result = '.' * left + content + '.' * right
    if len(result) < width:
        result = result + '.' * (width - len(result))
    elif len(result) > width:
        result = result[:width]
    return result


# Row templates shared across frames
_R0  = _c('')           # blank
_R2R = _c('R')          # antenna red
_R2W = _c('W')          # antenna white
_R2S = _c('S')          # antenna cyan
_R2H = _c('H')          # antenna dim
_R3  = _c('KKK')        # pole
_R5  = _c('AAAAA')      # antenna base
_R6  = _c('AHHHA')      # antenna base inner
_R7  = _c('AAAAAAA')    # head top
_R8  = _c('ABBBBBA')    # head upper
_R9  = _c('ABBBBBBBA')  # head main
_R11E = _c('AEBBBBEA')  # eyes open
_R11K = _c('AKBBBKBA')  # eyes narrow / closed
_R11W = _c('AWBBBWBA')  # star eyes
_R12M = _c('ABKBBKBBA') # mouth smile
_R12F = _c('ABKBBKBBA') # mouth flat (same as smile)
_R12O = _c('ABWKKWBA')  # mouth open
_R12B = _c('ABBBBBBBA') # blank mouth row
_R12W = _c('ABWKKKWBA') # big smile
_R13F = _c('ABKKKKBA')  # flat mouth (thin)
_R13W1 = _c('ABKKKKBA') # wavy mouth 1
_R14W2 = _c('ABKBBKBA') # wavy mouth 2
_R14O = _c('ABKKKKBA')  # mouth open lower
_R15C = _c('ACBBBBBBA') # cheek L
_R16C = _c('ABBBBBCBA') # cheek R
_R17 = _c('ABBBBBA')    # head taper
_R18 = _c('AAAAAAA')    # head bottom
_R19 = _c('AAAAA')      # neck
_R20 = _c('AAAAAAA')    # body top
_R21 = _c('AASSSAA')    # screen top
_R22S = _c('AASSSSSAA') # screen
_R22H = _c('AAHHHHHAA') # screen dim
_R22L = _c('AASHSHSAA') # screen low power
_R27  = _c('AA.AAAAA.AA')   # arms normal
_R27U = _c('AAA.AAAAA.AAA') # arms up
_R28  = _c('AA.......AA')   # arms gap
_R28U = _c('AA.........AA') # arms up gap
_R29  = _c('AAA.....AAA')   # legs
_R30  = _c('AAA.....AAA')   # legs

# ── Idle frames (3): antenna blinks ──────────────────────────────

_idle_0 = [
    _R0,  # 0
    _R0,  # 1
    _R2R, # 2  antenna LED red
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11E,# 11 eyes open
    _R12M,# 12 mouth
    _R9,  # 13
    _R9,  # 14
    _R15C,# 15 cheek
    _R16C,# 16 cheek
    _R17, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

_idle_1 = [
    _R0,  # 0
    _R0,  # 1
    _R2W, # 2  white blink
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11E,# 11
    _R12M,# 12
    _R9,  # 13
    _R9,  # 14
    _R15C,# 15
    _R16C,# 16
    _R17, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

_idle_2 = [
    _R0,  # 0
    _R0,  # 1
    _R2S, # 2  cyan blink
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11E,# 11
    _R12M,# 12
    _R9,  # 13
    _R9,  # 14
    _R15C,# 15
    _R16C,# 16
    _R17, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

# ── Thinking frame (1) ────────────────────────────────────────────

_thinking_0 = [
    _R0,  # 0
    _R0,  # 1
    _R2R, # 2
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11K,# 11 narrow eyes
    _R12M,# 12
    _R13F,# 13 flat mouth
    _R9,  # 14
    _R9,  # 15
    _R9,  # 16 no cheeks
    _R17, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

# ── Celebrating frames (2) ────────────────────────────────────────

_celebrating_0 = [
    _R0,  # 0
    _R0,  # 1
    _R2R, # 2
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11E,# 11 happy eyes
    _R9,  # 12
    _R12W,# 13 big smile
    _R15C,# 14
    _R16C,# 15
    _R17, # 16
    _R18, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27U,# 27 arms up
    _R28U,# 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

_celebrating_1 = [
    _R0,  # 0
    _R0,  # 1
    _R2R, # 2
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11W,# 11 star eyes
    _R12W,# 12 big smile
    _R9,  # 13
    _R15C,# 14
    _R16C,# 15
    _R17, # 16
    _R18, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27 arms down
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

# ── Hungry frames (2) ─────────────────────────────────────────────

_hungry_0 = [
    _R0,  # 0
    _R0,  # 1
    _R2R, # 2
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11K,# 11 droopy eyes
    _R9,  # 12
    _R13W1,# 13 wavy mouth
    _R14W2,# 14
    _R9,  # 15
    _R9,  # 16
    _R17, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

_hungry_1 = [
    _R0,  # 0
    _R0,  # 1
    _R2H, # 2 antenna dim
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11K,# 11 droopy eyes
    _R9,  # 12
    _R13W1,# 13 wavy mouth
    _R14W2,# 14
    _R9,  # 15
    _R9,  # 16
    _R17, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

# ── Sleeping frames (2) ───────────────────────────────────────────

_sleeping_0 = [
    _R0,  # 0
    _R0,  # 1
    _R2H, # 2 antenna dim
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11K,# 11 closed eyes
    _R9,  # 12
    _R9,  # 13
    _R12M,# 14 sleeping mouth
    _R9,  # 15
    _R9,  # 16
    _R17, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22H,# 22 screen dim
    _R22H,# 23
    _R22H,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

_sleeping_1 = [
    _R0,  # 0
    _R0,  # 1
    _R2H, # 2 antenna dim
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11K,# 11 closed eyes
    _R9,  # 12
    _R9,  # 13
    _R9,  # 14 mouth relaxed
    _R9,  # 15
    _R9,  # 16
    _R17, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22L,# 22 screen low power
    _R22L,# 23
    _R22L,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

# ── Talking frames (2) ────────────────────────────────────────────

_talking_0 = [
    _R0,  # 0
    _R0,  # 1
    _R2R, # 2
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11E,# 11 open eyes
    _R12O,# 12 mouth open
    _R14O,# 13 mouth open lower
    _R15C,# 14
    _R16C,# 15
    _R17, # 16
    _R18, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

_talking_1 = [
    _R0,  # 0
    _R0,  # 1
    _R2R, # 2
    _R3,  # 3
    _R3,  # 4
    _R5,  # 5
    _R6,  # 6
    _R7,  # 7
    _R8,  # 8
    _R9,  # 9
    _R9,  # 10
    _R11E,# 11 open eyes
    _R12M,# 12 mouth closed
    _R9,  # 13
    _R15C,# 14
    _R16C,# 15
    _R17, # 16
    _R18, # 17
    _R18, # 18
    _R19, # 19
    _R20, # 20
    _R21, # 21
    _R22S,# 22
    _R22S,# 23
    _R22S,# 24
    _R21, # 25
    _R18, # 26
    _R27, # 27
    _R28, # 28
    _R29, # 29
    _R30, # 30
    _R0,  # 31
]

# ── Frame registry ────────────────────────────────────────────────

FRAMES = {
    "idle": [_idle_0, _idle_1, _idle_2],
    "thinking": [_thinking_0],
    "celebrating": [_celebrating_0, _celebrating_1],
    "hungry": [_hungry_0, _hungry_1],
    "sleeping": [_sleeping_0, _sleeping_1],
    "talking": [_talking_0, _talking_1],
}
