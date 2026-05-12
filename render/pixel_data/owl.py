"""Owl species pixel data — round owl with big eyes, ear tufts, small beak, wings."""
from render.pixel_data._base import make_palette

PALETTE = make_palette(
    (80, 140, 220),
    extras={
        'T': (200, 170, 120),  # beak tan
        'V': (160, 130, 90),   # beak dark
    },
)

EYE_OFFSET = (11, 12)
HAT_OFFSET = (10, 0)


def _row(parts):
    """Join parts into a row string."""
    s = ''.join(parts)
    # Pad/truncate to 32 chars for rendering tolerance
    if len(s) < 32:
        s = s + '.' * (32 - len(s))
    elif len(s) > 32:
        s = s[:32]
    return s


# ── Ear tuft rows (rows 2-5) ──
_TUFT = [
    _row(['.'*9, 'B', '.'*5, 'B', '.'*16]),       # 9+1+5+1+16=32
    _row(['.'*8, 'BB', '.'*5, 'BB', '.'*15]),      # 8+2+5+2+15=32
    _row(['.'*7, 'BBB', '.'*5, 'BBB', '.'*14]),    # 7+3+5+3+14=32
    _row(['.'*6, 'BBBB', '.'*5, 'BBBB', '.'*13]),  # 6+4+5+4+13=32
]

# ── Head rows (rows 6-10) ──
_HEAD = [
    _row(['.'*5, 'B'*14, '.'*13]),                  # 5+14+13=32
    _row(['.'*4, 'B'*16, '.'*12]),                  # 4+16+12=32
    _row(['.'*4, 'B'*17, '.'*11]),                  # 4+17+11=32
    _row(['.'*4, 'BBBLLLLLLLLLBBBBB', '.'*11]),     # 4+17+11=32
    _row(['.'*3, 'BBLL', 'B'*7, 'LL', 'BBBB', '.'*12]),  # 3+4+7+2+4+12=32
]

# ── Eye/beak row variants (rows 11-15) ──

# Idle: neutral big eyes
_IDLE = [
    _row(['.'*4, 'BLBB', 'WEWE', 'BBBB', 'LBBBB', '.'*11]),   # 4+4+4+4+5+11=32
    _row(['.'*4, 'BBBB', 'EWEB', 'BBBB', 'EBBBBB', '.'*10]),  # 4+4+4+4+6+10=32
    _row(['.'*4, 'BBBK', 'BBTT', 'BBK', 'BBBBBB', '.'*11]),   # 4+4+4+3+6+11=32
    _row(['.'*5, 'BB', 'VTVTV', 'BBBBB', '.'*15]),            # 5+2+5+5+15=32
    _row(['.'*5, 'BBCBBBBBCBB', '.'*16]),                      # 5+11+16=32
]

# Blink: eyes closed
_BLINK = [
    _row(['.'*4, 'BLBB', 'KKKK', 'BBBB', 'LBBBB', '.'*11]),   # 4+4+4+4+5+11=32
    _row(['.'*4, 'BBBB', 'KKKK', 'BBBB', 'KBBBBB', '.'*10]),  # 4+4+4+4+6+10=32
    _row(['.'*4, 'BBBK', 'BBTT', 'BBK', 'BBBBBB', '.'*11]),   # same as idle
    _row(['.'*5, 'BB', 'VTVTV', 'BBBBB', '.'*15]),            # same
    _row(['.'*5, 'BBCBBBBBCBB', '.'*16]),                      # same
]

# Half: upper lids closed, lower open
_HALF = [
    _row(['.'*4, 'BLBB', 'KKKK', 'BBBB', 'LBBBB', '.'*11]),   # 4+4+4+4+5+11=32
    _row(['.'*4, 'BBBB', 'WEWE', 'BBBB', 'KBBBBB', '.'*10]),  # 4+4+4+4+6+10=32
    _row(['.'*4, 'BBBK', 'BBTT', 'BBK', 'BBBBBB', '.'*11]),   # same
    _row(['.'*5, 'BB', 'VTVTV', 'BBBBB', '.'*15]),            # same
    _row(['.'*5, 'BBCBBBBBCBB', '.'*16]),                      # same
]

# Thinking: eyes looking up-right
_THINK = [
    _row(['.'*4, 'BLBB', 'EWE', 'BBBB', 'BLBBBB', '.'*11]),   # 4+4+3+4+6+11=32
    _row(['.'*4, 'BBBB', 'WEEB', 'BBBB', 'EBBBBB', '.'*10]),  # 4+4+4+4+6+10=32
    _row(['.'*4, 'BBBK', 'BBTT', 'BBK', 'BBBBBB', '.'*11]),   # same
    _row(['.'*5, 'BB', 'VTVTV', 'BBBBB', '.'*15]),            # same
    _row(['.'*5, 'BBCBBBBBCBB', '.'*16]),                      # same
]

# Hungry: droopy sad eyes
_HUNGRY = [
    _row(['.'*4, 'BLBB', 'KKE', 'BBBB', 'KKLBBB', '.'*12]),   # 4+4+3+4+5+12=32
    _row(['.'*4, 'BBBB', 'WEB', 'BBBB', 'EWKKBB', '.'*11]),   # 4+4+3+4+6+11=32
    _row(['.'*4, 'BBBK', 'BBTT', 'BBK', 'BBBBBB', '.'*11]),   # same
    _row(['.'*5, 'BB', 'VTVTV', 'BBBBB', '.'*15]),            # same
    _row(['.'*5, 'BBCBBBBBCBB', '.'*16]),                      # same
]

# Sleeping: eyes closed, no blush
_SLEEP = [
    _row(['.'*4, 'BLBB', 'KKKK', 'BBBB', 'LBBBB', '.'*11]),   # same blink eyes
    _row(['.'*4, 'BBBB', 'KKKK', 'BBBB', 'KBBBBB', '.'*10]),  # same
    _row(['.'*4, 'BBBK', 'BBTT', 'BBK', 'BBBBBB', '.'*11]),   # same
    _row(['.'*5, 'BB', 'VTVTV', 'BBBBB', '.'*15]),            # same
    _row(['.'*5, 'B'*14, '.'*13]),                             # 5+14+13=32 (no blush)
]

# Talking 0: beak open small
_TALK0 = [
    _row(['.'*4, 'BLBB', 'WEWE', 'BBBB', 'LBBBB', '.'*11]),   # same idle eyes
    _row(['.'*4, 'BBBB', 'EWEB', 'BBBB', 'EBBBBB', '.'*10]),  # same
    _row(['.'*4, 'BBBK', 'BBVV', 'BBK', 'BBBBBB', '.'*11]),   # 4+4+4+3+6+11=32 open beak
    _row(['.'*5, 'BB', 'VKKKV', 'BBBBB', '.'*15]),            # 5+2+5+5+15=32
    _row(['.'*5, 'BBCBBBBBCBB', '.'*16]),                      # same
]

# Talking 1: beak open wide
_TALK1 = [
    _row(['.'*4, 'BLBB', 'WEWE', 'BBBB', 'LBBBB', '.'*11]),   # same
    _row(['.'*4, 'BBBB', 'EWEB', 'BBBB', 'EBBBBB', '.'*10]),  # same
    _row(['.'*4, 'BBBK', 'VVVVVVVK', 'BBBBB', '.'*11]),       # 4+4+8+5+11=32 wide beak
    _row(['.'*5, 'BB', 'KKKKKKK', 'BBBBB', '.'*13]),           # 5+2+7+5+13=32 wide mouth
    _row(['.'*5, 'BBCBBBBBCBB', '.'*16]),                      # same
]

# ── Body rows (narrow, rows 16-31) ──
_BODY_NARROW = [
    _row(['.'*5, 'B'*14, '.'*13]),              # 5+14+13=32
    _row(['.'*6, 'B'*12, '.'*14]),              # 6+12+14=32
    _row(['.'*5, 'D', 'B'*13, 'D', '.'*12]),    # 5+1+13+1+12=32
    _row(['.'*4, 'D', 'B'*16, 'D', '.'*10]),   # 4+1+16+1+10=32
    _row(['.'*4, 'D', 'B'*16, 'D', '.'*10]),   # same
    _row(['.'*4, 'DBB', 'L'*12, 'BBD', '.'*10]), # 4+3+12+3+10=32
    _row(['.'*4, 'DBB', 'L'*12, 'BBD', '.'*10]), # same
    _row(['.'*4, 'DBB', 'L'*12, 'BBD', '.'*10]), # same
    _row(['.'*5, 'D', 'B'*12, 'D', '.'*13]),    # 5+1+12+1+13=32
    _row(['.'*5, 'B'*14, '.'*13]),              # 5+14+13=32
    _row(['.'*6, 'B'*12, '.'*14]),              # 6+12+14=32
    _row(['.'*7, 'B'*10, '.'*15]),              # 7+10+15=32
    _row(['.'*8, 'B'*8, '.'*16]),               # 8+8+16=32
    _row(['.'*9, 'B'*6, '.'*17]),               # 9+6+17=32
    _row(['.'*10, 'B'*4, '.'*18]),              # 10+4+18=32
    '.' * 32,
]

# ── Celebrating body — wings spread (rows 16-31) ──
_CELEB0_BODY = [
    _row(['.'*5, 'B'*14, '.'*13]),              # 5+14+13=32
    _row(['.'*4, 'D', 'B'*16, 'D', '.'*10]),   # 4+1+16+1+10=32
    _row(['.'*3, 'DD', 'B'*18, 'DD', '.'*7]),  # 3+2+18+2+7=32
    _row(['.'*3, 'DD', 'B'*18, 'DD', '.'*7]),  # same
    _row(['.'*3, 'DD', 'BB', 'L'*12, 'BBDD', '.'*9]), # 3+2+2+12+4+9=32
    _row(['.'*3, 'DD', 'BB', 'L'*12, 'BBDD', '.'*9]), # same
    _row(['.'*3, 'DD', 'BB', 'L'*12, 'BBDD', '.'*9]), # same
    _row(['.'*4, 'D', 'B'*14, 'D', '.'*12]),   # 4+1+14+1+12=32
    _row(['.'*4, 'B'*18, '.'*10]),             # 4+18+10=32
    _row(['.'*5, 'B'*16, '.'*11]),             # 5+16+11=32
    _row(['.'*6, 'B'*14, '.'*12]),             # 6+14+12=32
    _row(['.'*7, 'B'*12, '.'*13]),             # 7+12+13=32
    _row(['.'*8, 'B'*10, '.'*14]),             # 8+10+14=32
    _row(['.'*9, 'B'*8, '.'*15]),              # 9+8+15=32
    _row(['.'*10, 'B'*6, '.'*16]),             # 10+6+16=32
    '.' * 32,
]

# ── Celebrating body 2 — wider wings (rows 16-31) ──
_CELEB1_BODY = [
    _row(['.'*5, 'B'*14, '.'*13]),              # 5+14+13=32
    _row(['.'*4, 'D', 'B'*16, 'D', '.'*10]),   # 4+1+16+1+10=32
    _row(['.'*3, 'DD', 'B'*18, 'DD', '.'*7]),  # 3+2+18+2+7=32
    _row(['.'*2, 'DDD', 'B'*18, 'DDD', '.'*6]), # 2+3+18+3+6=32
    _row(['.'*2, 'DDD', 'BB', 'L'*12, 'BBDDD', '.'*8]), # 2+3+2+12+5+8=32
    _row(['.'*3, 'DD', 'BB', 'L'*12, 'BBDD', '.'*9]), # 3+2+2+12+4+9=32
    _row(['.'*3, 'DD', 'BB', 'L'*12, 'BBDD', '.'*9]), # same
    _row(['.'*4, 'D', 'B'*14, 'D', '.'*12]),   # 4+1+14+1+12=32
    _row(['.'*4, 'B'*18, '.'*10]),             # 4+18+10=32
    _row(['.'*5, 'B'*16, '.'*11]),             # 5+16+11=32
    _row(['.'*6, 'B'*14, '.'*12]),             # 6+14+12=32
    _row(['.'*7, 'B'*12, '.'*13]),             # 7+12+13=32
    _row(['.'*8, 'B'*10, '.'*14]),             # 8+10+14=32
    _row(['.'*9, 'B'*8, '.'*15]),              # 9+8+15=32
    _row(['.'*10, 'B'*6, '.'*16]),             # 10+6+16=32
    '.' * 32,
]

# ── Sleeping body 2 — puffed (rows 16-31) ──
_SLEEP1_BODY = [
    _row(['.'*5, 'B'*14, '.'*13]),              # 5+14+13=32
    _row(['.'*6, 'B'*12, '.'*14]),              # 6+12+14=32
    _row(['.'*5, 'D', 'B'*13, 'D', '.'*12]),   # 5+1+13+1+12=32
    _row(['.'*4, 'D', 'B'*16, 'D', '.'*10]),   # 4+1+16+1+10=32
    _row(['.'*3, 'DD', 'B'*18, 'DD', '.'*7]),  # 3+2+18+2+7=32
    _row(['.'*3, 'DD', 'BB', 'L'*12, 'BBDD', '.'*9]), # 3+2+2+12+4+9=32
    _row(['.'*3, 'DD', 'BB', 'L'*12, 'BBDD', '.'*9]), # same
    _row(['.'*4, 'DBB', 'L'*12, 'BBD', '.'*10]), # 4+3+12+3+10=32
    _row(['.'*5, 'D', 'B'*12, 'D', '.'*13]),   # 5+1+12+1+13=32
    _row(['.'*5, 'B'*14, '.'*13]),              # 5+14+13=32
    _row(['.'*6, 'B'*12, '.'*14]),              # 6+12+14=32
    _row(['.'*7, 'B'*10, '.'*15]),              # 7+10+15=32
    _row(['.'*8, 'B'*8, '.'*16]),               # 8+8+16=32
    _row(['.'*9, 'B'*6, '.'*17]),               # 9+6+17=32
    _row(['.'*10, 'B'*4, '.'*18]),              # 10+4+18=32
    '.' * 32,
]


def _build_frame(eye_rows, body_rows):
    """Build a 32-row frame from blanks + tufts + head + eyes + body."""
    frame = ['.'*32, '.'*32]          # rows 0-1
    frame.extend(_TUFT)               # rows 2-5
    frame.extend(_HEAD)               # rows 6-10
    frame.extend(eye_rows)            # rows 11-15
    frame.extend(body_rows)           # rows 16-31
    # Ensure exactly 32 rows
    while len(frame) < 32:
        frame.append('.' * 32)
    frame = frame[:32]
    return frame


FRAMES = {
    "idle": [
        _build_frame(_IDLE, _BODY_NARROW),
        _build_frame(_BLINK, _BODY_NARROW),
        _build_frame(_HALF, _BODY_NARROW),
    ],
    "thinking": [
        _build_frame(_THINK, _BODY_NARROW),
    ],
    "celebrating": [
        _build_frame(_IDLE, _CELEB0_BODY),
        _build_frame(_IDLE, _CELEB1_BODY),
    ],
    "hungry": [
        _build_frame(_HUNGRY, _BODY_NARROW),
        _build_frame(_HUNGRY, _BODY_NARROW),
    ],
    "sleeping": [
        _build_frame(_SLEEP, _BODY_NARROW),
        _build_frame(_SLEEP, _SLEEP1_BODY),
    ],
    "talking": [
        _build_frame(_TALK0, _BODY_NARROW),
        _build_frame(_TALK1, _BODY_NARROW),
    ],
}