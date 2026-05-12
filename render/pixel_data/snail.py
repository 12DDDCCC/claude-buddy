"""Snail pixel data — spiral shell, extending body, antenna stalks with eye dots.

Extra palette:
  'A' = (180, 140, 100)  shell brown
  'H' = (150, 110, 70)   shell dark
"""
from render.pixel_data._base import make_palette

# ── Palette ──
PALETTE = make_palette(
    body_rgb=(80, 140, 220),
    extras={
        'A': (180, 140, 100),
        'H': (150, 110, 70),
    },
)

EYE_OFFSET = (20, 8)
HAT_OFFSET = (10, 0)

def _r(s):
    """Pad/truncate string to exactly 32 chars with dots."""
    if len(s) >= 32:
        return s[:32]
    return s + "." * (32 - len(s))


def _frame(rows):
    """Normalize frame to exactly 32 rows of 32 chars each."""
    DOT_ROW = "." * 32
    if len(rows) >= 32:
        return rows[:32]
    return rows + [DOT_ROW] * (32 - len(rows))

# ── Frame definitions ──
FRAMES = {}

# ──────────────────────────────────────────────
# idle — 3 frames: gentle body sway
# ──────────────────────────────────────────────
FRAMES["idle"] = [
    # idle 0 — neutral
    _frame([
        _r("."),                                #  1
        _r("."),                                #  2
        _r("...........B"),                     #  3  antenna L top
        _r("..........BBB"),                    #  4  antenna L
        _r(".........BEBB"),                    #  5  antenna L eye
        _r("..........BBB"),                    #  6  antenna L
        _r("."),                                #  7
        _r("."),                                #  8
        _r("....HHAAAAA"),                      #  9  shell top
        _r("...HAAAAAAAH"),                     # 10  shell
        _r("..HAAHHAAAH"),                      # 11  shell spiral
        _r(".HAAH..HAAAH"),                     # 12  shell spiral
        _r(".HAH....HAH"),                      # 13  shell
        _r(".HH......HH"),                      # 14  shell bottom
        _r("."),                                # 15
        _r(".....BBBBBBB"),                     # 16  body head
        _r("....BBBBBBBBBB"),                   # 17
        _r("...BBBBBBBBBBBB"),                  # 18
        _r("..BBBBBBBBBBBBBB"),                 # 19
        _r("..BBBBBBBBBBBBBBB"),                # 20
        _r("..BBBBBBBBBBBBBBBBB"),              # 21
        _r("..DBBBBBBBBBBBBBBBBB"),             # 22
        _r("...DBBBBBBBBBBBBBBBBBB"),           # 23
        _r("...DBBBBBBBBBBBBBBBBBBBB"),         # 24
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 25
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 26
        _r("......DDDDDDDDDDDDDDDDDDDDDD"),     # 27  body trail
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
    # idle 1 — sway right
    _frame([
        _r("."),                                #  1
        _r("."),                                #  2
        _r("............B"),                    #  3  antenna shifted right
        _r("...........BBB"),                   #  4
        _r("..........BEBB"),                   #  5
        _r("...........BBB"),                   #  6
        _r("."),                                #  7
        _r("."),                                #  8
        _r(".....HHAAAAA"),                     #  9  shell shifted right
        _r("....HAAAAAAAH"),                    # 10
        _r("...HAAHHAAAH"),                     # 11
        _r("..HAAH..HAAAH"),                    # 12
        _r("..HAH....HAH"),                     # 13
        _r("..HH......HH"),                     # 14
        _r("."),                                # 15
        _r("......BBBBBBB"),                    # 16  body shifted right
        _r(".....BBBBBBBBBB"),                  # 17
        _r("....BBBBBBBBBBBB"),                 # 18
        _r("...BBBBBBBBBBBBBB"),                # 19
        _r("...BBBBBBBBBBBBBBB"),               # 20
        _r("...BBBBBBBBBBBBBBBBB"),             # 21
        _r("...DBBBBBBBBBBBBBBBBB"),            # 22
        _r("....DBBBBBBBBBBBBBBBBBB"),          # 23
        _r("....DBBBBBBBBBBBBBBBBBBBB"),        # 24
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 25
        _r("......DBBBBBBBBBBBBBBBBBBBBBB"),    # 26
        _r(".......DDDDDDDDDDDDDDDDDDDDDD"),    # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
    # idle 2 — sway left
    _frame([
        _r("."),                                #  1
        _r("."),                                #  2
        _r("..........B"),                      #  3  antenna shifted left
        _r(".........BBB"),                     #  4
        _r("........BEBB"),                     #  5
        _r(".........BBB"),                     #  6
        _r("."),                                #  7
        _r("."),                                #  8
        _r("...HHAAAAA"),                       #  9  shell shifted left
        _r("..HAAAAAAAH"),                      # 10
        _r(".HAAHHAAAH"),                       # 11
        _r("HAAH..HAAAH"),                      # 12
        _r("HAH....HAH"),                       # 13
        _r("HH......HH"),                       # 14
        _r("."),                                # 15
        _r("....BBBBBBB"),                      # 16  body shifted left
        _r("...BBBBBBBBBB"),                    # 17
        _r("..BBBBBBBBBBBB"),                   # 18
        _r(".BBBBBBBBBBBBBB"),                  # 19
        _r(".BBBBBBBBBBBBBBB"),                 # 20
        _r(".BBBBBBBBBBBBBBBBB"),               # 21
        _r(".DBBBBBBBBBBBBBBBBB"),              # 22
        _r("..DBBBBBBBBBBBBBBBBBB"),            # 23
        _r("..DBBBBBBBBBBBBBBBBBBBB"),          # 24
        _r("...DBBBBBBBBBBBBBBBBBBBBBB"),       # 25
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 26
        _r(".....DDDDDDDDDDDDDDDDDDDDDD"),      # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
]

# ──────────────────────────────────────────────
# thinking — 1 frame: one antenna tilted
# ──────────────────────────────────────────────
FRAMES["thinking"] = [
    _frame([
        _r("."),                                #  1
        _r("..........B"),                      #  2  tilted antenna
        _r(".........BB"),                      #  3
        _r("........BEBB"),                     #  4  eye on tilt
        _r(".........BBB"),                     #  5
        _r("..........B"),                      #  6
        _r("."),                                #  7
        _r("."),                                #  8
        _r("....HHAAAAA"),                      #  9  shell
        _r("...HAAAAAAAH"),                     # 10
        _r("..HAAHHAAAH"),                      # 11
        _r(".HAAH..HAAAH"),                     # 12
        _r(".HAH....HAH"),                      # 13
        _r(".HH......HH"),                      # 14
        _r("."),                                # 15
        _r(".....BBBBBBB"),                     # 16  body
        _r("....BBBBBBBBBB"),                   # 17
        _r("...BBBBBBBBBBBB"),                  # 18
        _r("..BBBBBBBBBBBBBB"),                 # 19
        _r("..BBBBBBBBBBBBBBB"),                # 20
        _r("..BBBBBBBBBBBBBBBBB"),              # 21
        _r("..DBBBBBBBBBBBBBBBBB"),             # 22
        _r("...DBBBBBBBBBBBBBBBBBB"),           # 23
        _r("...DBBBBBBBBBBBBBBBBBBBB"),         # 24
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 25
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 26
        _r("......DDDDDDDDDDDDDDDDDDDDDD"),     # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
]

# ──────────────────────────────────────────────
# celebrating — 2 frames: happy bounce
# ──────────────────────────────────────────────
FRAMES["celebrating"] = [
    # celebrating 0 — raised position
    _frame([
        _r("."),                                #  1
        _r("..........B"),                      #  2  antenna up
        _r(".........BBB"),                     #  3
        _r("........BEBB"),                     #  4
        _r(".........BBB"),                     #  5
        _r("..........B"),                      #  6
        _r("."),                                #  7
        _r("."),                                #  8
        _r("....HHAAAAA"),                      #  9  shell
        _r("...HAAAAAAAH"),                     # 10
        _r("..HAAHHAAAH"),                      # 11
        _r(".HAAH..HAAAH"),                     # 12
        _r(".HAH....HAH"),                      # 13
        _r(".HH......HH"),                      # 14
        _r("."),                                # 15
        _r("."),                                # 16
        _r(".....BBBBBBB"),                     # 17  body raised up
        _r("....BBBBBBBBBB"),                   # 18
        _r("...BBBBBBBBBBBB"),                  # 19
        _r("..BBBBBBBBBBBBBB"),                 # 20
        _r("..BBBBBBBBBBBBBBB"),                # 21
        _r("..BBBBBBBBBBBBBBBBB"),              # 22
        _r("..DBBBBBBBBBBBBBBBBB"),             # 23
        _r("...DBBBBBBBBBBBBBBBBBB"),           # 24
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 25
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 26
        _r("......DDDDDDDDDDDDDDDDDDDDDD"),     # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
    # celebrating 1 — squished down
    _frame([
        _r("."),                                #  1
        _r("."),                                #  2
        _r("."),                                #  3
        _r("."),                                #  4
        _r("."),                                #  5
        _r("."),                                #  6
        _r("..........B"),                      #  7  antenna lower
        _r(".........BBB"),                     #  8
        _r("........BEBB"),                     #  9
        _r(".........BBB"),                     # 10
        _r("..........B"),                      # 11
        _r("....HHAAAAA"),                      # 12  shell
        _r("...HAAAAAAAH"),                     # 13
        _r("..HAAHHAAAH"),                      # 14
        _r(".HAAH..HAAAH"),                     # 15
        _r(".HAH....HAH"),                      # 16
        _r(".HH......HH"),                      # 17
        _r(".....BBBBBBB"),                     # 18  body squished
        _r("....BBBBBBBBBBBBBBBBBBB"),          # 19  wider body
        _r("...BBBBBBBBBBBBBBBBBBBBBBB"),       # 20
        _r("..BBBBBBBBBBBBBBBBBBBBBBBBBB"),     # 21
        _r("...DBBBBBBBBBBBBBBBBBBBBBBBB"),     # 22
        _r("....DDDDDDDDDDDDDDDDDDDDDDDD"),     # 23
        _r("."),                                # 24
        _r("."),                                # 25
        _r("."),                                # 26
        _r("."),                                # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
]

# ──────────────────────────────────────────────
# hungry — 2 frames: droopy antenna, drool
# ──────────────────────────────────────────────
FRAMES["hungry"] = [
    # hungry 0 — left antenna droopy
    _frame([
        _r("."),                                #  1
        _r("."),                                #  2
        _r(".........B"),                       #  3  droopy antenna L
        _r("........BBE"),                      #  4  eye at tip, tilted
        _r("........BBB"),                      #  5
        _r(".........B"),                       #  6
        _r("."),                                #  7
        _r("."),                                #  8
        _r("....HHAAAAA"),                      #  9  shell
        _r("...HAAAAAAAH"),                     # 10
        _r("..HAAHHAAAH"),                      # 11
        _r(".HAAH..HAAAH"),                     # 12
        _r(".HAH....HAH"),                      # 13
        _r(".HH......HH"),                      # 14
        _r("."),                                # 15
        _r(".....BBBBBBB"),                     # 16  body
        _r("....BBBBBBBBBB"),                   # 17
        _r("...BBBBBBBBBBBB"),                  # 18
        _r("..BBBBBBBBBBBBBB"),                 # 19
        _r("..BBBBBBBBBBBBBBB"),                # 20
        _r("..BBBBBBBBBBBBBBBBB"),              # 21
        _r("..DBBBBBBBBBBBBBBBBB"),             # 22
        _r("...DBBBBBBBBBBBBBBBBBN"),           # 23  drool (N=nose)
        _r("...DBBBBBBBBBBBBBBBBBBBB"),         # 24
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 25
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 26
        _r("......DDDDDDDDDDDDDDDDDDDDDD"),     # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
    # hungry 1 — right antenna droopy, more drool
    _frame([
        _r("."),                                #  1
        _r("."),                                #  2
        _r("..........EB"),                     #  3  droopy antenna R
        _r(".........BBB"),                     #  4
        _r("..........BB"),                     #  5
        _r("...........B"),                     #  6
        _r("."),                                #  7
        _r("."),                                #  8
        _r("....HHAAAAA"),                      #  9  shell
        _r("...HAAAAAAAH"),                     # 10
        _r("..HAAHHAAAH"),                      # 11
        _r(".HAAH..HAAAH"),                     # 12
        _r(".HAH....HAH"),                      # 13
        _r(".HH......HH"),                      # 14
        _r("."),                                # 15
        _r(".....BBBBBBB"),                     # 16  body
        _r("....BBBBBBBBBB"),                   # 17
        _r("...BBBBBBBBBBBB"),                  # 18
        _r("..BBBBBBBBBBBBBB"),                 # 19
        _r("..BBBBBBBBBBBBBBB"),                # 20
        _r("..BBBBBBBBBBBBBBBBB"),              # 21
        _r("..DBBBBBBBBBBBBBBBBB"),             # 22
        _r("...DBBBBBBBBBBBBBBBBBNN"),          # 23  more drool
        _r("...DBBBBBBBBBBBBBBBBBBBB"),         # 24
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 25
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 26
        _r("......DDDDDDDDDDDDDDDDDDDDDD"),     # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
]

# ──────────────────────────────────────────────
# sleeping — 2 frames: Zzz bubbles, eyes closed
# ──────────────────────────────────────────────
FRAMES["sleeping"] = [
    # sleeping 0 — small Z
    _frame([
        _r("."),                                #  1
        _r("............W"),                    #  2  Z bubble
        _r("...........W.W"),                   #  3
        _r("............W"),                    #  4
        _r("..........K"),                      #  5  antenna (closed eye K)
        _r(".........KKK"),                     #  6
        _r("..........K"),                      #  7
        _r("."),                                #  8
        _r("....HHAAAAA"),                      #  9  shell
        _r("...HAAAAAAAH"),                     # 10
        _r("..HAAHHAAAH"),                      # 11
        _r(".HAAH..HAAAH"),                     # 12
        _r(".HAH....HAH"),                      # 13
        _r(".HH......HH"),                      # 14
        _r("."),                                # 15
        _r(".....BBBBBBB"),                     # 16  body
        _r("....BBBBBBBBBB"),                   # 17
        _r("...BBBBBBBBBBBB"),                  # 18
        _r("..BBBBBBBBBBBBBB"),                 # 19
        _r("..BBBBBBBBBBBBBBB"),                # 20
        _r("..BBBBBBBBBBBBBBBBB"),              # 21
        _r("..DBBBBBBBBBBBBBBBBB"),             # 22
        _r("...DBBBBBBBBBBBBBBBBBB"),           # 23
        _r("...DBBBBBBBBBBBBBBBBBBBB"),         # 24
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 25
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 26
        _r("......DDDDDDDDDDDDDDDDDDDDDD"),     # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
    # sleeping 1 — bigger Zz
    _frame([
        _r("."),                                #  1
        _r("...........WW"),                    #  2  Zz bubbles
        _r("..........W..W"),                   #  3
        _r("...........WW"),                    #  4
        _r("..........K"),                      #  5  antenna (closed)
        _r(".........KKK"),                     #  6
        _r("..........K"),                      #  7
        _r("."),                                #  8
        _r("....HHAAAAA"),                      #  9  shell
        _r("...HAAAAAAAH"),                     # 10
        _r("..HAAHHAAAH"),                      # 11
        _r(".HAAH..HAAAH"),                     # 12
        _r(".HAH....HAH"),                      # 13
        _r(".HH......HH"),                      # 14
        _r("."),                                # 15
        _r(".....BBBBBBB"),                     # 16  body
        _r("....BBBBBBBBBB"),                   # 17
        _r("...BBBBBBBBBBBB"),                  # 18
        _r("..BBBBBBBBBBBBBB"),                 # 19
        _r("..BBBBBBBBBBBBBBB"),                # 20
        _r("..BBBBBBBBBBBBBBBBB"),              # 21
        _r("..DBBBBBBBBBBBBBBBBB"),             # 22
        _r("...DBBBBBBBBBBBBBBBBBB"),           # 23
        _r("...DBBBBBBBBBBBBBBBBBBBB"),         # 24
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 25
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 26
        _r("......DDDDDDDDDDDDDDDDDDDDDD"),     # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
]

# ──────────────────────────────────────────────
# talking — 2 frames: mouth open/close
# ──────────────────────────────────────────────
FRAMES["talking"] = [
    # talking 0 — mouth open (N = nose/mouth)
    _frame([
        _r("."),                                #  1
        _r("."),                                #  2
        _r("...........B"),                     #  3  antenna
        _r("..........BBB"),                    #  4
        _r(".........BEBB"),                    #  5  eye
        _r("..........BBB"),                    #  6
        _r("."),                                #  7
        _r("."),                                #  8
        _r("....HHAAAAA"),                      #  9  shell
        _r("...HAAAAAAAH"),                     # 10
        _r("..HAAHHAAAH"),                      # 11
        _r(".HAAH..HAAAH"),                     # 12
        _r(".HAH....HAH"),                      # 13
        _r(".HH......HH"),                      # 14
        _r("."),                                # 15
        _r(".....BBBBBBB"),                     # 16  body
        _r("....BBBBBBBBBB"),                   # 17
        _r("...BBBBBBBBBBBB"),                  # 18
        _r("..BBBBBBBBBBBBBB"),                 # 19
        _r("..BBBBBBBBBBBBBBN"),                # 20  mouth open
        _r("..BBBBBBBBBBBBBBBBB"),              # 21
        _r("..DBBBBBBBBBBBBBBBBB"),             # 22
        _r("...DBBBBBBBBBBBBBBBBBB"),           # 23
        _r("...DBBBBBBBBBBBBBBBBBBBB"),         # 24
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 25
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 26
        _r("......DDDDDDDDDDDDDDDDDDDDDD"),     # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
    # talking 1 — mouth closed
    _frame([
        _r("."),                                #  1
        _r("."),                                #  2
        _r("...........B"),                     #  3  antenna
        _r("..........BBB"),                    #  4
        _r(".........BEBB"),                    #  5  eye
        _r("..........BBB"),                    #  6
        _r("."),                                #  7
        _r("."),                                #  8
        _r("....HHAAAAA"),                      #  9  shell
        _r("...HAAAAAAAH"),                     # 10
        _r("..HAAHHAAAH"),                      # 11
        _r(".HAAH..HAAAH"),                     # 12
        _r(".HAH....HAH"),                      # 13
        _r(".HH......HH"),                      # 14
        _r("."),                                # 15
        _r(".....BBBBBBB"),                     # 16  body (no mouth)
        _r("....BBBBBBBBBB"),                   # 17
        _r("...BBBBBBBBBBBB"),                  # 18
        _r("..BBBBBBBBBBBBBB"),                 # 19
        _r("..BBBBBBBBBBBBBBB"),                # 20
        _r("..BBBBBBBBBBBBBBBBB"),              # 21
        _r("..DBBBBBBBBBBBBBBBBB"),             # 22
        _r("...DBBBBBBBBBBBBBBBBBB"),           # 23
        _r("...DBBBBBBBBBBBBBBBBBBBB"),         # 24
        _r("....DBBBBBBBBBBBBBBBBBBBBBB"),      # 25
        _r(".....DBBBBBBBBBBBBBBBBBBBBBB"),     # 26
        _r("......DDDDDDDDDDDDDDDDDDDDDD"),     # 27
        _r("."),                                # 28
        _r("."),                                # 29
        _r("."),                                # 30
        _r("."),                                # 31
        _r("."),                                # 32
    ]),
]
