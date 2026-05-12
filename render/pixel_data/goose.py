"""Goose pixel data — long neck, white/colored body, orange beak, webbed feet"""
from render.pixel_data._base import make_palette

GOOSE_EXTRAS = {
    'O': (255, 160, 40),   # orange beak / feet
    'F': (220, 130, 30),   # beak dark
}

PALETTE = make_palette((80, 140, 220), GOOSE_EXTRAS)

EYE_OFFSET = (13, 8)
HAT_OFFSET = (10, 0)


def _r(s):
    """Pad string with dots to exactly 32 chars. Raise if too long."""
    if len(s) > 32:
        raise ValueError(f"Row too long ({len(s)}): {s!r}")
    return s + '.' * (32 - len(s))


# ════════════════════════════════════════════════════════════════
# idle (3 frames)
# ════════════════════════════════════════════════════════════════
_idle_0 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3  head top
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWBWWWW"),        # 6
    _r("...........WWBBWWW"),        # 7
    _r("...........WBEBWWW"),        # 8  eye row (EYE_OFFSET col=13)
    _r("...........WWBBWWW"),        # 9
    _r("...........WWCCWWW"),        # 10 blush
    _r("..........WWWWWWWW"),         # 11
    _r(".........OWOOOFWWW"),         # 12 beak
    _r("........OOOOOOO.WW"),         # 13 beak
    _r(".........OOOF"),             # 14
    _r("..........WW"),              # 15 neck
    _r("..........WW"),              # 16
    _r("..........WW"),              # 17
    _r(".........BWWB"),             # 18
    _r("........BBBWWBBB"),          # 19
    _r(".......BBBBWWBBBB"),         # 20
    _r("......BBBBBWWBBBBB"),        # 21 body
    _r(".....BBBBBBWWBBBBBB"),       # 22
    _r(".....BBBBBBWWBBBBBB"),       # 23
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28 feet
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

_idle_1 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWBWWWW"),        # 6
    _r("...........WWBBWWW"),        # 7
    _r("...........WBEBWWW"),        # 8
    _r("...........WWBBWWW"),        # 9
    _r("...........WWCCWWW"),        # 10
    _r("..........WWWWWWWW"),         # 11
    _r(".........OWOOOFWWW"),         # 12
    _r("........OOOOOOO.WW"),         # 13
    _r(".........OOOF"),             # 14
    _r("..........WW"),              # 15
    _r("..........WW"),              # 16
    _r("..........WW"),              # 17
    _r(".........BWWB"),             # 18
    _r("........BBBWWBBB"),          # 19
    _r(".......BBBBWWBBBB"),         # 20
    _r("......BBBBLWWBBBBB"),        # 21 lighter belly
    _r(".....BBBBBBWWBBBBBB"),       # 22
    _r(".....BBBBBDWDBBBBBB"),       # 23 tail detail
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

_idle_2 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r(".............WWWW"),         # 3 head bob right
    _r("............WWWWWW"),        # 4
    _r("...........WWWWWWWW"),       # 5
    _r("..........WWBWWWWWW"),       # 6
    _r("..........WWBBWWWWW"),       # 7
    _r("..........WBEBWWWWW"),       # 8
    _r("..........WWBBWWWWW"),       # 9
    _r("..........WWCCWWWWW"),       # 10
    _r(".........WWWWWWWWWW"),        # 11
    _r("........OWOOOFWWWWW"),        # 12
    _r(".......OOOOOOO.WWWW"),        # 13
    _r("........OOOF"),              # 14
    _r("..........WW"),              # 15
    _r("..........WW"),              # 16
    _r("..........WW"),              # 17
    _r(".........BWWB"),             # 18
    _r("........BBBWWBBB"),          # 19
    _r(".......BBBBWWBBBB"),         # 20
    _r("......BBBBLWWBBBBB"),        # 21
    _r(".....BBBBBBWWBBBBBB"),       # 22
    _r(".....BBBBBDWDBBBBBB"),       # 23 tail
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

# ════════════════════════════════════════════════════════════════
# thinking (1 frame)
# ════════════════════════════════════════════════════════════════
_thinking = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWKWWWW"),        # 6 narrow eye
    _r("...........WWKKWWW"),        # 7
    _r("...........WKKKWWW"),        # 8 squinting
    _r("...........WWKKWWW"),        # 9
    _r("...........WWCCWWW"),        # 10
    _r("..........WWWWWWWW"),         # 11
    _r(".........OWOOOFWWW"),         # 12
    _r("........OOOOOOO.WW"),         # 13
    _r(".........OOOF"),             # 14
    _r("..........WW"),              # 15
    _r("..........WW"),              # 16
    _r("..........WW"),              # 17
    _r(".........BWWB"),             # 18
    _r("........BBBWWBBB"),          # 19
    _r(".......BBBBWWBBBB"),         # 20
    _r("......BBBBLWWBBBBB"),        # 21
    _r(".....BBBBBBWWBBBBBB"),       # 22
    _r(".....BBBBBBWWBBBBBB"),       # 23
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

# ════════════════════════════════════════════════════════════════
# celebrating (2 frames)
# ════════════════════════════════════════════════════════════════
_celebrating_0 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWBWWWW"),        # 6
    _r("...........WWBBWWW"),        # 7
    _r("...........WBEBWWW"),        # 8 happy eye
    _r("...........WWBBWWW"),        # 9
    _r("...........WWCCWWW"),        # 10
    _r("..........WWWWWWWW"),         # 11
    _r(".........OWOOOFWWW"),         # 12
    _r("........OOOOOOO.WW"),         # 13
    _r(".........OOOF"),             # 14
    _r("..........WW"),              # 15
    _r(".........BWWB..BBB"),        # 16 wing up
    _r("........BBWWWBBBBBB"),        # 17 wing spread
    _r(".......BBBBWWBBBBBBB"),       # 18
    _r("......BBBBBWWBBBBBBBB"),      # 19
    _r(".....BBBBBBWWBBBBBBBBB"),     # 20
    _r("....BBBBBBBWWBBBBBBBBBB"),    # 21 wings out
    _r(".....BBBBBBWWBBBBBBB"),       # 22
    _r(".....BBBBBBWWBBBBBBB"),       # 23
    _r(".....BBBBBBWWBBBBBB"),        # 24
    _r("......BBBBWWBBBB"),           # 25
    _r(".......BBBWWBBB"),            # 26
    _r("........BBWWBB"),             # 27
    _r(".......OO.OO.OO"),            # 28
    _r("......OOO.OOO.OOO"),          # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

_celebrating_1 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWBWWWW"),        # 6
    _r("...........WWBBWWW"),        # 7
    _r("...........WBEBWWW"),        # 8 happy eye
    _r("...........WWBBWWW"),        # 9
    _r("...........WWCCWWW"),        # 10
    _r("..........WWWWWWWW"),         # 11
    _r(".........OWOOOFWWW"),         # 12
    _r("........OOOOOOO.WW"),         # 13
    _r(".........OOOF"),             # 14
    _r("..........WW"),              # 15
    _r("........BBWWBBBBB"),          # 16 wing down
    _r(".......BBBBWWBBBBBB"),        # 17
    _r("......BBBBLWWBBBBBBB"),       # 18
    _r(".....BBBBBLWWBBBBBBBB"),      # 19
    _r("....BBBBBBLWWBBBBBBBBB"),     # 20
    _r("....BBBBBBLWWBBBBBBBBBB"),    # 21 wings wide
    _r(".....BBBBBLWWBBBBBBBB"),      # 22
    _r(".....BBBBBLWWBBBBBBB"),       # 23
    _r(".....BBBBBLWWBBBBBB"),        # 24
    _r("......BBBBLWWBBBB"),          # 25
    _r(".......BBBLWWBBB"),           # 26
    _r("........BBLWWBB"),            # 27
    _r(".......OO.OO.OO"),            # 28
    _r("......OOO.OOO.OOO"),          # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

# ════════════════════════════════════════════════════════════════
# hungry (2 frames)
# ════════════════════════════════════════════════════════════════
_hungry_0 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWKWWWW"),        # 6 droopy eye
    _r("...........WWKKWWW"),        # 7
    _r("...........WKKKWWW"),        # 8 narrow/sad
    _r("...........WWKKWWW"),        # 9
    _r("...........WW..WWW"),        # 10 no blush
    _r("..........WWWWWWWW"),         # 11
    _r(".........OWOOOFWWW"),         # 12 beak open
    _r("........OOOFOOOOWW"),         # 13 beak wide
    _r(".........OOOF...N"),          # 14 drool
    _r("..........WW....W"),          # 15
    _r("..........WW"),              # 16
    _r("..........WW"),              # 17
    _r(".........BWWB"),             # 18
    _r("........BBBWWBBB"),          # 19
    _r(".......BBBBWWBBBB"),         # 20
    _r("......BBBBLWWBBBBB"),        # 21 rumble
    _r(".....BBBBBBWWBBBBBB"),       # 22
    _r(".....BBBBBBWWBBBBBB"),       # 23
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

_hungry_1 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWKWWWW"),        # 6 droopy eye
    _r("...........WWKKWWW"),        # 7
    _r("...........WKKKWWW"),        # 8 narrow/sad
    _r("...........WWKKWWW"),        # 9
    _r("...........WW..WWW"),        # 10 no blush
    _r("..........WWWWWWWW"),         # 11
    _r(".........OWOOOFWWW"),         # 12 beak wider
    _r("........OOFOOOOOWW"),         # 13 beak
    _r(".........OOOF....N"),         # 14 more drool
    _r("..........WW.....W"),         # 15
    _r("..........WW"),              # 16
    _r("..........WW"),              # 17
    _r(".........BWWB"),             # 18
    _r("........BBBWWBBB"),          # 19
    _r(".......BBBBWWBBBB"),         # 20
    _r("......BBBBLWWBBBBB"),        # 21 rumble
    _r(".....BBBBBBWWBBBBBB"),       # 22
    _r(".....BBBBBBWWBBBBBB"),       # 23
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

# ════════════════════════════════════════════════════════════════
# sleeping (2 frames)
# ════════════════════════════════════════════════════════════════
_sleeping_0 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWKKWWW"),        # 6 closed eyes
    _r("...........WWKKKWW"),        # 7
    _r("...........WWKKWWW"),        # 8 closed eyes
    _r("...........WWBBWWW"),        # 9
    _r("...........WWCCWWW"),        # 10 blush
    _r("..........WWWWWWWW"),         # 11
    _r(".........OWOOOFWWW"),         # 12 beak tucked
    _r("........OOFOOOOOOW"),         # 13 beak closed
    _r(".........OOOF"),             # 14
    _r("..........WW"),              # 15 neck
    _r("..........WW"),              # 16
    _r(".........BWWB"),             # 17
    _r("........BBBWWBBB"),          # 18
    _r(".......BBBBWWBBBB"),         # 19
    _r("......BBBBLWWBBBBB"),        # 20 body lower
    _r(".....BBBBBBWWBBBBBB"),       # 21
    _r(".....BBBBBDWDBBBBBB"),       # 22 tail
    _r(".....BBBBBBWWBBBBBB"),       # 23
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

_sleeping_1 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r(".............WWWW"),         # 3 head tilted
    _r("............WWWWWW"),        # 4
    _r("...........WWWWWWWW"),       # 5
    _r("..........WWKKWWWWW"),       # 6 closed eyes
    _r("..........WWKKKWWWW"),       # 7
    _r("..........WWKKWWWWW"),       # 8 closed eyes
    _r("..........WWBBWWWWW"),       # 9
    _r("..........WWCCWWWWW"),       # 10 blush
    _r(".........WWWWWWWWWW"),        # 11
    _r("........OWOOOFWWWWW"),        # 12 beak tucked
    _r(".......OOFOOOOOOWW"),         # 13 beak closed
    _r("........OOOF"),              # 14
    _r("..........WW"),              # 15
    _r("..........WW"),              # 16
    _r(".........BWWB"),             # 17
    _r("........BBBWWBBB"),          # 18
    _r(".......BBBBWWBBBB"),         # 19
    _r("......BBBBLWWBBBBB"),        # 20
    _r(".....BBBBBBWWBBBBBB"),       # 21
    _r(".....BBBBBDWDBBBBBB"),       # 22 tail
    _r(".....BBBBBBWWBBBBBB"),       # 23
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

# ════════════════════════════════════════════════════════════════
# talking (2 frames)
# ════════════════════════════════════════════════════════════════
_talking_0 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWBWWWW"),        # 6
    _r("...........WWBBWWW"),        # 7
    _r("...........WBEBWWW"),        # 8 eye
    _r("...........WWBBWWW"),        # 9
    _r("...........WWCCWWW"),        # 10
    _r("..........WWWWWWWW"),         # 11
    _r("........OWOOOFWWWWW"),        # 12 beak open
    _r(".......OOFOOOOOOFW"),         # 13 beak wide open
    _r("........OOFOOOF"),            # 14 lower beak
    _r("..........WW"),              # 15
    _r("..........WW"),              # 16
    _r("..........WW"),              # 17
    _r(".........BWWB"),             # 18
    _r("........BBBWWBBB"),          # 19
    _r(".......BBBBWWBBBB"),         # 20
    _r("......BBBBLWWBBBBB"),        # 21
    _r(".....BBBBBBWWBBBBBB"),       # 22
    _r(".....BBBBBBWWBBBBBB"),       # 23
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]

_talking_1 = [
    _r(""),                         # 0
    _r(""),                         # 1
    _r(""),                         # 2
    _r("..............WW"),          # 3
    _r(".............WWWW"),         # 4
    _r("............WWWWWW"),        # 5
    _r("...........WWBWWWW"),        # 6
    _r("...........WWBBWWW"),        # 7
    _r("...........WBEBWWW"),        # 8 eye
    _r("...........WWBBWWW"),        # 9
    _r("...........WWCCWWW"),        # 10
    _r("..........WWWWWWWW"),         # 11
    _r(".........OWOOOFWWW"),         # 12 beak closed
    _r("........OOFOOOOOFWW"),        # 13 beak half
    _r(".........OOOF"),             # 14
    _r("..........WW"),              # 15
    _r("..........WW"),              # 16
    _r("..........WW"),              # 17
    _r(".........BWWB"),             # 18
    _r("........BBBWWBBB"),          # 19
    _r(".......BBBBWWBBBB"),         # 20
    _r("......BBBBLWWBBBBB"),        # 21
    _r(".....BBBBBBWWBBBBBB"),       # 22
    _r(".....BBBBBBWWBBBBBB"),       # 23
    _r(".....BBBBBBWWBBBBBB"),       # 24
    _r("......BBBBWWBBBB"),          # 25
    _r(".......BBBWWBBB"),           # 26
    _r("........BBWWBB"),            # 27
    _r(".......OO.OO.OO"),           # 28
    _r("......OOO.OOO.OOO"),         # 29
    _r(""),                         # 30
    _r(""),                         # 31
]


FRAMES = {
    "idle": [_idle_0, _idle_1, _idle_2],
    "thinking": [_thinking],
    "celebrating": [_celebrating_0, _celebrating_1],
    "hungry": [_hungry_0, _hungry_1],
    "sleeping": [_sleeping_0, _sleeping_1],
    "talking": [_talking_0, _talking_1],
}