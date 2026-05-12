"""Cat species pixel data — 32x32 cute pixel art cat"""
from render.pixel_data._base import make_palette

# ── Species-specific extra palette keys ──
# I = inner ear pink, T = tail tip, P = paw pad
_EXTRAS = {
    'I': (255, 180, 200),   # inner ear pink
    'T': (100, 130, 180),   # tail tip (gets rarity tint via D)
    'P': (255, 160, 170),   # paw pad pink
}

PALETTE = make_palette((80, 140, 220), extras=_EXTRAS)

EYE_OFFSET = (12, 13)
HAT_OFFSET = (10, 0)

# Each row below is exactly 32 characters.
# Column ruler: ....*....0....*....1....*....2....*....3
#               0         1         2         3

FRAMES = {
    "idle": [
        # Frame 0: neutral stance
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2  ear tips
            "......BBD.....BBD...............",  #  3  ear shadow
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7  head top
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10  forehead highlight
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBWEEWWBBBWEEWWBBBB.............",  # 12  eye row
            "BBWEEWWBBBWEEWWBBBB.............",  # 13  EYE_OFFSET
            "BBBWWBBBBBBWWBBBBB..............",  # 14  below eyes
            "BBBKBBBBBBBKBBBBBB..............",  # 15  brow line
            ".BBCCBBBBBBCCBBBD...............",  # 16  blush
            "..BBKNNNNNKBBBBD................",  # 17  nose
            "...BBKWWKBBBBBD.................",  # 18  mouth
            "....BBBBBBBBBD..................",  # 19  chin
            ".....BBBBBBBD...................",  # 20  neck
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22  body top
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24  body highlight
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26  tail start
            "....BBBBD.BBBBD.................",  # 27  tail
            "....BBBD...BBBD.................",  # 28  tail tip
            "....PPPP..PPPPP.................",  # 29  paws
            "....PPPP..PPPPP.................",  # 30  paws
            "................................",  # 31
        ],
        # Frame 1: slight shift (body shifted 1px right)
        [
            "................................",  #  0
            "................................",  #  1
            "........BB......BB..............",  #  2  ear tips
            ".......BBD.....BBD..............",  #  3
            "......BBBD....BBBD..............",  #  4
            ".....BBBBD...BBBBD..............",  #  5
            "....BBBBBB..BBBBBB..............",  #  6
            "...BBBBBBBBBBBBBBBB.............",  #  7
            "..BBBBBBBBBBBBBBBBBB............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            ".BBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            ".BBWEEWWBBBWEEWWBBBB............",  # 12
            ".BBWEEWWBBBWEEWWBBBB............",  # 13
            "..BBBWWBBBBBBWWBBBBB............",  # 14
            "..BBKBBBBBBBKBBBBBB.............",  # 15
            "..BBCCBBBBBBCCBBBD..............",  # 16
            "...BBKNNNNNKBBBBD...............",  # 17
            "....BBKWWKBBBBBD................",  # 18
            ".....BBBBBBBBBD.................",  # 19
            "......BBBBBBBD..................",  # 20
            ".......BBBBBBD..................",  # 21
            "......BBBBBBBBB.................",  # 22
            ".....BBBBBBBBBBB................",  # 23
            ".....BBBLBBBBBBBB...............",  # 24
            ".....BBBBBBBBBBB................",  # 25
            ".....BBBBDBBBBBBD...............",  # 26
            ".....BBBBD.BBBBD................",  # 27
            ".....BBBD...BBBD................",  # 28
            ".....PPPP..PPPPP................",  # 29
            ".....PPPP..PPPPP................",  # 30
            "................................",  # 31
        ],
        # Frame 2: blink — eye area uses K instead of E/W
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBBKKBBBBBBBKKBBBB..............",  # 12  blink: K lines
            "BBBKKBBBBBBBKKBBBB..............",  # 13  blink
            "BBBBBBBBBBBBBBBBX...............",  # 14
            "BBBKBBBBBBBKBBBBBB..............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBKWWKBBBBBD.................",  # 18
            "....BBBBBBBBBD..................",  # 19
            ".....BBBBBBBD...................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD.BBBBD.................",  # 27
            "....BBBD...BBBD.................",  # 28
            "....PPPP..PPPPP.................",  # 29
            "....PPPP..PPPPP.................",  # 30
            "................................",  # 31
        ],
    ],

    "thinking": [
        # Same as idle frame 0
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBWEEWWBBBWEEWWBBBB.............",  # 12
            "BBWEEWWBBBWEEWWBBBB.............",  # 13
            "BBBWWBBBBBBWWBBBBB..............",  # 14
            "BBBKBBBBBBBKBBBBBB..............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBKWWKBBBBBD.................",  # 18
            "....BBBBBBBBBD..................",  # 19
            ".....BBBBBBBD...................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD.BBBBD.................",  # 27
            "....BBBD...BBBD.................",  # 28
            "....PPPP..PPPPP.................",  # 29
            "....PPPP..PPPPP.................",  # 30
            "................................",  # 31
        ],
        # Same as idle frame 1
        [
            "................................",  #  0
            "................................",  #  1
            "........BB......BB..............",  #  2
            ".......BBD.....BBD..............",  #  3
            "......BBBD....BBBD..............",  #  4
            ".....BBBBD...BBBBD..............",  #  5
            "....BBBBBB..BBBBBB..............",  #  6
            "...BBBBBBBBBBBBBBBB.............",  #  7
            "..BBBBBBBBBBBBBBBBBB............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            ".BBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            ".BBWEEWWBBBWEEWWBBBB............",  # 12
            ".BBWEEWWBBBWEEWWBBBB............",  # 13
            "..BBBWWBBBBBBWWBBBBB............",  # 14
            "..BBKBBBBBBBKBBBBBB.............",  # 15
            "..BBCCBBBBBBCCBBBD..............",  # 16
            "...BBKNNNNNKBBBBD...............",  # 17
            "....BBKWWKBBBBBD................",  # 18
            ".....BBBBBBBBBD.................",  # 19
            "......BBBBBBBD..................",  # 20
            ".......BBBBBBD..................",  # 21
            "......BBBBBBBBB.................",  # 22
            ".....BBBBBBBBBBB................",  # 23
            ".....BBBLBBBBBBBB...............",  # 24
            ".....BBBBBBBBBBB................",  # 25
            ".....BBBBDBBBBBBD...............",  # 26
            ".....BBBBD.BBBBD................",  # 27
            ".....BBBD...BBBD................",  # 28
            ".....PPPP..PPPPP................",  # 29
            ".....PPPP..PPPPP................",  # 30
            "................................",  # 31
        ],
        # Same as idle frame 2 (blink)
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBBKKBBBBBBBKKBBBB..............",  # 12
            "BBBKKBBBBBBBKKBBBB..............",  # 13
            "BBBBBBBBBBBBBBBBX...............",  # 14
            "BBBKBBBBBBBKBBBBBB..............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBKWWKBBBBBD.................",  # 18
            "....BBBBBBBBBD..................",  # 19
            ".....BBBBBBBD...................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD.BBBBD.................",  # 27
            "....BBBD...BBBD.................",  # 28
            "....PPPP..PPPPP.................",  # 29
            "....PPPP..PPPPP.................",  # 30
            "................................",  # 31
        ],
    ],

    "celebrating": [
        # Frame 0: right paw raised
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBWEEWWBBBWEEWWBBBB.............",  # 12  happy eyes
            "BBWEEWWBBBWEEWWBBBB.............",  # 13
            "BBBWWBBBBBBWWBBBBB..............",  # 14
            "BBBKBBBBBBBKBBBBBB..............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBKWWKBBBBBD.................",  # 18  happy mouth
            "....BBBBBBBBBD..................",  # 19
            ".....BBBBBBBD...................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD.BBBBD.................",  # 27
            "....BBBD...BBDBB................",  # 28  raised paw start
            "....PPPP..BPPPPB................",  # 29  raised paw
            "....PPPP...PPPP.................",  # 30
            "................................",  # 31
        ],
        # Frame 1: paw wave
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBWEEWWBBBWEEWWBBBB.............",  # 12
            "BBWEEWWBBBWEEWWBBBB.............",  # 13
            "BBBWWBBBBBBWWBBBBB..............",  # 14
            "BBBKBBBBBBBKBBBBBB..............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBKWWKBBBBBD.................",  # 18
            "....BBBBBBBBBD..................",  # 19
            ".....BBBBBBBD...................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD..BBBDBB...............",  # 27
            "....BBBD....BDBBB...............",  # 28
            "....PPPP.....PPPP...............",  # 29
            "....PPPP.....PPPP...............",  # 30
            "................................",  # 31
        ],
    ],

    "hungry": [
        # Frame 0: sad droopy eyes
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBKBBBBBBBBKBBBBBB..............",  # 12  droopy brow
            "BBWEEWWBBBWEEWWBBBB.............",  # 13  eyes
            "BBBWWBBBBBBWWBBBBB..............",  # 14
            "BBBBBBBBBBBBBBBBX...............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBBBKWKKBBBBBD...............",  # 18  drool from mouth
            "....BBBBBBBBBD..................",  # 19
            ".....BBBBBBBD...................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD.BBBBD.................",  # 27
            "....BBBD...BBBD.................",  # 28
            "....PPPP..PPPPP.................",  # 29
            "....PPPP..PPPPP.................",  # 30
            "................................",  # 31
        ],
        # Frame 1: longer drool
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBKBBBBBBBBKBBBBBB..............",  # 12  droopy brow
            "BBWEEWWBBBWEEWWBBBB.............",  # 13
            "BBBWWBBBBBBWWBBBBB..............",  # 14
            "BBBBBBBBBBBBBBBBX...............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBBBKWKKBBBBBD...............",  # 18
            ".......K...BBBBBD...............",  # 19  drool extends down
            ".....BBBBBBBD...................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD.BBBBD.................",  # 27
            "....BBBD...BBBD.................",  # 28
            "....PPPP..PPPPP.................",  # 29
            "....PPPP..PPPPP.................",  # 30
            "................................",  # 31
        ],
    ],

    "sleeping": [
        # Frame 0: eyes closed, peaceful
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBBKKBBBBBBBKKBBBB..............",  # 12  closed eyes
            "BBBKKBBBBBBBKKBBBB..............",  # 13
            "BBBBBBBBBBBBBBBBX...............",  # 14
            "BBBBBBBBBBBBBBBBX...............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBBBKKKKBBBBBD...............",  # 18  sleeping mouth
            "....BBBBBBBBBD..................",  # 19
            ".....BBBBBBBD...................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD.BBBBD.................",  # 27
            "....BBBD...BBBD.................",  # 28
            "....PPPP..PPPPP.................",  # 29
            "....PPPP..PPPPP.................",  # 30
            "................................",  # 31
        ],
        # Frame 1: sleeping pose shifted
        [
            "................................",  #  0
            "................................",  #  1
            "........BB......BB..............",  #  2
            ".......BBD.....BBD..............",  #  3
            "......BBBD....BBBD..............",  #  4
            ".....BBBBD...BBBBD..............",  #  5
            "....BBBBBB..BBBBBB..............",  #  6
            "...BBBBBBBBBBBBBBBB.............",  #  7
            "..BBBBBBBBBBBBBBBBBB............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            ".BBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            ".BBBKKBBBBBBBKKBBBB.............",  # 12  closed eyes
            ".BBBKKBBBBBBBKKBBBB.............",  # 13
            "..BBBBBBBBBBBBBBBBBB............",  # 14
            "..BBBBBBBBBBBBBBBBBB............",  # 15
            "..BBCCBBBBBBCCBBBD..............",  # 16
            "...BBKNNNNNKBBBBD...............",  # 17
            "....BBBBKKKKBBBBBD..............",  # 18
            ".....BBBBBBBBBD.................",  # 19
            "......BBBBBBBD..................",  # 20
            ".......BBBBBBD..................",  # 21
            "......BBBBBBBBB.................",  # 22
            ".....BBBBBBBBBBB................",  # 23
            ".....BBBLBBBBBBBB...............",  # 24
            ".....BBBBBBBBBBB................",  # 25
            ".....BBBBDBBBBBBD...............",  # 26
            ".....BBBBD.BBBBD................",  # 27
            ".....BBBD...BBBD................",  # 28
            ".....PPPP..PPPPP................",  # 29
            ".....PPPP..PPPPP................",  # 30
            "................................",  # 31
        ],
    ],

    "talking": [
        # Frame 0: mouth open wide
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBWEEWWBBBWEEWWBBBB.............",  # 12
            "BBWEEWWBBBWEEWWBBBB.............",  # 13
            "BBBWWBBBBBBWWBBBBB..............",  # 14
            "BBBKBBBBBBBKBBBBBB..............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBKKKKKKBBBBBD...............",  # 18  open mouth
            "....BBKWWKKBBBBBD...............",  # 19
            ".....BBBBBBBBBD.................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD.BBBBD.................",  # 27
            "....BBBD...BBBD.................",  # 28
            "....PPPP..PPPPP.................",  # 29
            "....PPPP..PPPPP.................",  # 30
            "................................",  # 31
        ],
        # Frame 1: mouth slightly closed
        [
            "................................",  #  0
            "................................",  #  1
            ".......BB......BB...............",  #  2
            "......BBD.....BBD...............",  #  3
            ".....BBBD....BBBD...............",  #  4
            "....BBBBD...BBBBD...............",  #  5
            "...BBBBBB..BBBBBB...............",  #  6
            "..BBBBBBBBBBBBBBBB..............",  #  7
            ".BBBBBBBBBBBBBBBBBB.............",  #  8
            ".BBBBBBBBBBBBBBBBBBB............",  #  9
            "BBBLLBBBBBBBBBLBBBB.............",  # 10
            "BBBLLBBBBBBBBBLBBBB.............",  # 11
            "BBWEEWWBBBWEEWWBBBB.............",  # 12
            "BBWEEWWBBBWEEWWBBBB.............",  # 13
            "BBBWWBBBBBBWWBBBBB..............",  # 14
            "BBBKBBBBBBBKBBBBBB..............",  # 15
            ".BBCCBBBBBBCCBBBD...............",  # 16
            "..BBKNNNNNKBBBBD................",  # 17
            "...BBKKKKKBBBBBD................",  # 18  smaller mouth
            "....BBKWWKBBBBBD................",  # 19
            ".....BBBBBBBBBD.................",  # 20
            "......BBBBBBD...................",  # 21
            ".....BBBBBBBBB..................",  # 22
            "....BBBBBBBBBBB.................",  # 23
            "....BBBLBBBBBBBB................",  # 24
            "....BBBBBBBBBBB.................",  # 25
            "....BBBBDBBBBBBD................",  # 26
            "....BBBBD.BBBBD.................",  # 27
            "....BBBD...BBBD.................",  # 28
            "....PPPP..PPPPP.................",  # 29
            "....PPPP..PPPPP.................",  # 30
            "................................",  # 31
        ],
    ],
}
