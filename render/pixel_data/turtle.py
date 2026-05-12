"""Turtle species pixel data — 32x32 cute pixel art turtle with dome shell"""
from render.pixel_data._base import make_palette

# ── Species-specific extra palette keys ──
# G = shell green, H = shell dark
_EXTRAS = {
    'G': (80, 160, 80),   # shell green
    'H': (60, 130, 60),   # shell dark
}

PALETTE = make_palette((80, 140, 220), extras=_EXTRAS)

EYE_OFFSET = (20, 12)
HAT_OFFSET = (18, 4)

def _p(s):
    """Pad or truncate string to exactly 32 chars with dots."""
    if len(s) > 32:
        s = s[:32]
    return s + '.' * (32 - len(s))

FRAMES = {
    # ── IDLE: 3 frames (neutral → slight shift → blink) ──
    "idle": [
        # Frame 0: neutral stance
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5  shell top
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10 shell pattern
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12 shell edge meets head/legs
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13 head left + shell
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDWEEWWWGGGGBDDB............"),  # 15 eyes on head
            _p("..BBDWEEWWWGGGGBDDB............"),  # 16 eyes row 2
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17 nose
            _p("..BBBKWWKGGGGGGGBDDB..........."),  # 18 mouth
            _p("...BBBKGGGGGGGGGKBB............"),  # 19 chin
            _p("...BBCCGGGGGGGGGCCBB..........."),  # 20 blush + shell
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22 shell bottom
            _p("....BDGGGGGGGGGGGDDB..........."),  # 23
            _p(".....DGGGGGGGGGGGD............."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p("....DDGGGDGGGGDGGDD............"),  # 26 legs peek out
            _p("....BBBBD.GGGG.BBBBB..........."),  # 27 front legs + back
            _p("....BBBD..GGGG..BDBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29 feet
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
        # Frame 1: slight body shift (turtle moves a bit)
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("...........GGG................."),  # 5  shell top shifted
            _p("..........GGHGG................"),  # 6
            _p(".........GGHGHGG..............."),  # 7
            _p("........GGHGGHGGG.............."),  # 8
            _p(".......GGHGGGHGGGG............."),  # 9
            _p("......GGHGGGGGHGGG............."),  # 10
            _p(".....GGHGGGGGGGHGG............."),  # 11
            _p("....DGGHGGGGGGGHGGD............"),  # 12
            _p("...BDGGGGGGGGGGGGGDB..........."),  # 13
            _p("...BBDGGGGGGGGGGGBDDB.........."),  # 14
            _p("...BBDWEEWWWGGGGBDDB..........."),  # 15
            _p("...BBDWEEWWWGGGGBDDB..........."),  # 16
            _p("...BBBKNNNNKGGGGBDDB..........."),  # 17
            _p("...BBBKWWKGGGGGGGBDDB.........."),  # 18
            _p("....BBBKGGGGGGGGGKBB..........."),  # 19
            _p("....BBCCGGGGGGGGGCCBB.........."),  # 20
            _p(".....BBDGGGGGGGGGGBDB.........."),  # 21
            _p(".....BBGGGGGGGGGGGGDB.........."),  # 22
            _p(".....BDGGGGGGGGGGGDDB.........."),  # 23
            _p("......DGGGGGGGGGGGD............"),  # 24
            _p("......DGGGGGGGGGGGD............"),  # 25
            _p(".....DDGGGDGGGGDGGDD..........."),  # 26
            _p(".....BBBBD.GGGG.BBBBB.........."),  # 27
            _p(".....BBBD..GGGG..BDBB.........."),  # 28
            _p(".....BBBD..GGGG..BDBB.........."),  # 29
            _p("......BD...GGGG...DB..........."),  # 30
            _p("................................"),  # 31
        ],
        # Frame 2: blink frame — eyes replaced with K lines
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDKKBBBBKGGGGBDDB..........."),  # 15 blink: K lines
            _p("..BBDKKBBBBKGGGGBDDB..........."),  # 16 blink: K lines
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17
            _p("..BBBKWWKGGGGGGGBDDB..........."),  # 18
            _p("...BBBKGGGGGGGGGKBB............"),  # 19
            _p("...BBCCGGGGGGGGGCCBB..........."),  # 20
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22
            _p("....BDGGGGGGGGGGGDDB..........."),  # 23
            _p(".....DGGGGGGGGGGGD............."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p("....DDGGGDGGGGDGGDD............"),  # 26
            _p("....BBBBD.GGGG.BBBBB..........."),  # 27
            _p("....BBBD..GGGG..BDBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
    ],

    # ── THINKING: reuse idle frame 0 (overlay handles thinking dots) ──
    "thinking": [
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDWEEWWWGGGGBDDB............"),  # 15
            _p("..BBDWEEWWWGGGGBDDB............"),  # 16
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17
            _p("..BBBKWWKGGGGGGGBDDB..........."),  # 18
            _p("...BBBKGGGGGGGGGKBB............"),  # 19
            _p("...BBCCGGGGGGGGGCCBB..........."),  # 20
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22
            _p("....BDGGGGGGGGGGGDDB..........."),  # 23
            _p(".....DGGGGGGGGGGGD............."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p("....DDGGGDGGGGDGGDD............"),  # 26
            _p("....BBBBD.GGGG.BBBBB..........."),  # 27
            _p("....BBBD..GGGG..BDBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
    ],

    # ── CELEBRATING: 2 frames with happy pose ──
    "celebrating": [
        # Frame 0: front legs up, happy
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDWEEWWWGGGGBDDB............"),  # 15 happy eyes
            _p("..BBDWEEWWWGGGGBDDB............"),  # 16
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17
            _p("..BBBKKKKKGGGGGGGBDDB.........."),  # 18 big smile
            _p("..BBBKWWKGGGGGGGGBDDB........."),  # 19
            _p("...BBCCGGGGGGGGGCCBB..........."),  # 20 blush more visible
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22
            _p("..BBBBDGGGGGGGGGGDBBBB........."),  # 23 front legs up
            _p("..BBBBDGGGGGGGGGGDBBBB........."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p(".....DGGGGGGGGGGGD............."),  # 26
            _p("....DDGGGDGGGGDGGDD............"),  # 27
            _p("....BBBBD.GGGG.BBBBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
        # Frame 1: legs back down, still happy
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDWEEWWWGGGGBDDB............"),  # 15
            _p("..BBDWEEWWWGGGGBDDB............"),  # 16
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17
            _p("..BBBKKKKKGGGGGGGBDDB.........."),  # 18 big smile
            _p("..BBBKWWKGGGGGGGGBDDB........."),  # 19
            _p("...BBCCGGGGGGGGGCCBB..........."),  # 20
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22
            _p("....BDGGGGGGGGGGGDDB..........."),  # 23
            _p(".....DGGGGGGGGGGGD............."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p("....DDGGGDGGGGDGGDD............"),  # 26
            _p("....BBBBD.GGGG.BBBBB..........."),  # 27
            _p("....BBBD..GGGG..BDBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
    ],

    # ── HUNGRY: 2 frames with droopy look ──
    "hungry": [
        # Frame 0: sad eyes, mouth watering
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDKBBBBBGGGGBDDB............"),  # 15 droopy brow
            _p("..BBDWEEWWWGGGGBDDB............"),  # 16 eyes
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17
            _p("..BBBKWWKGGGGGGGBDDB..........."),  # 18 mouth
            _p("...BBBKWKGGGGGGGKBB............"),  # 19 drool
            _p("...BBCCGGGGGGGGGCCBB..........."),  # 20
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22
            _p("....BDGGGGGGGGGGGDDB..........."),  # 23
            _p(".....DGGGGGGGGGGGD............."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p("....DDGGGDGGGGDGGDD............"),  # 26
            _p("....BBBBD.GGGG.BBBBB..........."),  # 27
            _p("....BBBD..GGGG..BDBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
        # Frame 1: longer drool
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDKBBBBBGGGGBDDB............"),  # 15 droopy brow
            _p("..BBDWEEWWWGGGGBDDB............"),  # 16
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17
            _p("..BBBKWWKGGGGGGGBDDB..........."),  # 18
            _p("...BBBKWKGGGGGGGKBB............"),  # 19 drool start
            _p("......K.BBGGGGGGCCBB..........."),  # 20 drool extends
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22
            _p("....BDGGGGGGGGGGGDDB..........."),  # 23
            _p(".....DGGGGGGGGGGGD............."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p("....DDGGGDGGGGDGGDD............"),  # 26
            _p("....BBBBD.GGGG.BBBBB..........."),  # 27
            _p("....BBBD..GGGG..BDBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
    ],

    # ── SLEEPING: 2 frames with closed eyes ──
    "sleeping": [
        # Frame 0: eyes closed, peaceful
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDKKBBBBKGGGGBDDB..........."),  # 15 closed eyes (K lines)
            _p("..BBDKKBBBBKGGGGBDDB..........."),  # 16
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17
            _p("..BBBKWWKGGGGGGGBDDB..........."),  # 18 small mouth
            _p("...BBBKGGGGGGGGGKBB............"),  # 19
            _p("...BBCCGGGGGGGGGCCBB..........."),  # 20
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22
            _p("....BDGGGGGGGGGGGDDB..........."),  # 23
            _p(".....DGGGGGGGGGGGD............."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p("....DDGGGDGGGGDGGDD............"),  # 26
            _p("....BBBBD.GGGG.BBBBB..........."),  # 27
            _p("....BBBD..GGGG..BDBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
        # Frame 1: slightly shifted, still sleeping
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("...........GGG................."),  # 5  shifted
            _p("..........GGHGG................"),  # 6
            _p(".........GGHGHGG..............."),  # 7
            _p("........GGHGGHGGG.............."),  # 8
            _p(".......GGHGGGHGGGG............."),  # 9
            _p("......GGHGGGGGHGGG............."),  # 10
            _p(".....GGHGGGGGGGHGG............."),  # 11
            _p("....DGGHGGGGGGGHGGD............"),  # 12
            _p("...BDGGGGGGGGGGGGGDB..........."),  # 13
            _p("...BBDGGGGGGGGGGGBDDB.........."),  # 14
            _p("...BBDKKBBBBKGGGGBDDB.........."),  # 15 closed eyes
            _p("...BBDKKBBBBKGGGGBDDB.........."),  # 16
            _p("...BBBKNNNNKGGGGBDDB..........."),  # 17
            _p("...BBBKWWKGGGGGGGBDDB.........."),  # 18
            _p("....BBBKGGGGGGGGGKBB..........."),  # 19
            _p("....BBCCGGGGGGGGGCCBB.........."),  # 20
            _p(".....BBDGGGGGGGGGGBDB.........."),  # 21
            _p(".....BBGGGGGGGGGGGGDB.........."),  # 22
            _p(".....BDGGGGGGGGGGGDDB.........."),  # 23
            _p("......DGGGGGGGGGGGD............"),  # 24
            _p("......DGGGGGGGGGGGD............"),  # 25
            _p(".....DDGGGDGGGGDGGDD..........."),  # 26
            _p(".....BBBBD.GGGG.BBBBB.........."),  # 27
            _p(".....BBBD..GGGG..BDBB.........."),  # 28
            _p(".....BBBD..GGGG..BDBB.........."),  # 29
            _p("......BD...GGGG...DB..........."),  # 30
            _p("................................"),  # 31
        ],
    ],

    # ── TALKING: 2 frames with open mouth ──
    "talking": [
        # Frame 0: mouth wide open
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDWEEWWWGGGGBDDB............"),  # 15
            _p("..BBDWEEWWWGGGGBDDB............"),  # 16
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17
            _p("..BBBKKKKKGGGGGGGBDDB.........."),  # 18 open mouth wide
            _p("..BBBKWKKGGGGGGGGBDDB........."),  # 19
            _p("...BBCCGGGGGGGGGCCBB..........."),  # 20
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22
            _p("....BDGGGGGGGGGGGDDB..........."),  # 23
            _p(".....DGGGGGGGGGGGD............."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p("....DDGGGDGGGGDGGDD............"),  # 26
            _p("....BBBBD.GGGG.BBBBB..........."),  # 27
            _p("....BBBD..GGGG..BDBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
        # Frame 1: mouth smaller (alternate talking)
        [
            _p("................................"),  # 0
            _p("................................"),  # 1
            _p("................................"),  # 2
            _p("................................"),  # 3
            _p("................................"),  # 4
            _p("..........GGG.................."),  # 5
            _p(".........GGHGG................."),  # 6
            _p("........GGHGHGG................"),  # 7
            _p(".......GGHGGHGGG..............."),  # 8
            _p("......GGHGGGHGGGG.............."),  # 9
            _p(".....GGHGGGGGHGGG.............."),  # 10
            _p("....GGHGGGGGGGHGG.............."),  # 11
            _p("...DGGHGGGGGGGHGGD............."),  # 12
            _p("..BDGGGGGGGGGGGGGDB............"),  # 13
            _p("..BBDGGGGGGGGGGGBDDB..........."),  # 14
            _p("..BBDWEEWWWGGGGBDDB............"),  # 15
            _p("..BBDWEEWWWGGGGBDDB............"),  # 16
            _p("..BBBKNNNNKGGGGBDDB............"),  # 17
            _p("..BBBKKKKGGGGGGGGBDDB.........."),  # 18 smaller open mouth
            _p("...BBBKWWKGGGGGGGKBB..........."),  # 19
            _p("...BBCCGGGGGGGGGCCBB..........."),  # 20
            _p("....BBDGGGGGGGGGGBDB..........."),  # 21
            _p("....BBGGGGGGGGGGGGDB..........."),  # 22
            _p("....BDGGGGGGGGGGGDDB..........."),  # 23
            _p(".....DGGGGGGGGGGGD............."),  # 24
            _p(".....DGGGGGGGGGGGD............."),  # 25
            _p("....DDGGGDGGGGDGGDD............"),  # 26
            _p("....BBBBD.GGGG.BBBBB..........."),  # 27
            _p("....BBBD..GGGG..BDBB..........."),  # 28
            _p("....BBBD..GGGG..BDBB..........."),  # 29
            _p(".....BD...GGGG...DB............"),  # 30
            _p("................................"),  # 31
        ],
    ],
}
