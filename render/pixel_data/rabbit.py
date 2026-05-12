"""Rabbit species pixel data — 32x32 cute pixel art rabbit"""
from render.pixel_data._base import make_palette

# ── Species-specific extra palette keys ──
# P = inner ear pink
PALETTE = make_palette(
    body_rgb=(80, 140, 220),
    extras={
        'P': (255, 180, 180),   # inner ear pink
    },
)

EYE_OFFSET = (12, 14)
HAT_OFFSET = (10, 2)


def _r(s):
    """Ensure row is exactly 32 chars — pad with '.' or truncate."""
    if len(s) < 32:
        return s + '.' * (32 - len(s))
    if len(s) > 32:
        return s[:32]
    return s


def _c(content, width=32):
    """Center content in a 32-char row, filling with dots."""
    pad = width - len(content)
    left = pad // 2
    right = pad - left
    row = '.' * left + content + '.' * right
    if len(row) < 32:
        row = row + '.' * (32 - len(row))
    elif len(row) > 32:
        row = row[:32]
    return row


# ═══════════════════════════════════════════════════════════════
#  Pixel layout guide (each row = 32 chars, '.' = transparent)
#
#  Row  0   : empty (hat space)
#  Row  1-7 : tall oval ears (B=body, P=pink inner)
#  Row  8-10: head top, ear bases merge
#  Row 11   : forehead with L highlight
#  Row 12-13: eye sockets (EYE_OFFSET lands on row 13-14)
#  Row 14   : below eyes
#  Row 15   : brow line K
#  Row 16   : blush C (fluffy cheeks)
#  Row 17   : nose N
#  Row 18   : mouth K
#  Row 19-21: chin, neck
#  Row 22-27: small round body B/D/L
#  Row 28-29: paws
#  Row 30-31: empty
# ═══════════════════════════════════════════════════════════════

# ─── IDLE frame 0 (neutral) ───────────────────────────────────

_idle_0 = [
    _r("................................"),  #  0
    _c("B..........B"),                      #  1  ear tips
    _c("BP..........BP"),                    #  2  inner ear start
    _c("BP..........BP"),                    #  3
    _c("BBP........BBP"),                    #  4
    _c("BBBP......BBBP"),                    #  5
    _c("BBBBP....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7  ear bases merge
    _c("BBBBBBBBBBBBBBBBB"),                 #  8  head top
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  9
    _c("BBLLBBBBBBBBBBLLBBB"),               # 10  forehead highlights
    _c("BWEEWWBBBBBWEEWWBBB"),              # 11  eye row
    _c("BWEEWWBBBBBWEEWWBBB"),              # 12  eye row (EYE_OFFSET)
    _c("BWWBBBBBBBBBBWWBBBB"),              # 13  below eyes
    _c("KBBBBBBBBBBBBKBBB"),                # 14  brow line
    _c("CCBBBBBBBBBBBCCBB"),                # 15  blush (fluffy cheeks)
    _c("BBBBKNNNNKBBBBB"),                  # 16  nose
    _c("BBBBKWWKBBBBB"),                    # 17  mouth
    _c("BBBBBBBBBBBB"),                      # 18  chin
    _c("BBBBBBBBBB"),                        # 19  neck
    _c("BBBBBBBBB"),                         # 20
    _c("BBBBBBBBBBBBB"),                     # 21  body top
    _c("BBBBBBBBBBBBBBB"),                   # 22
    _c("BBLLLLLBBBBBB"),                    # 23  body highlight
    _c("BBBBBBBBBBBBBBB"),                   # 24
    _c("BBBBDDDBBBBBBB"),                   # 25  belly shadow
    _c("BBBBBBBBBBBBBBB"),                   # 26
    _c("BBBBBBBBBBBBB"),                     # 27
    _c("PPPP....PPPP"),                     # 28  paws
    _c("PPPP....PPPP"),                     # 29  paws
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── IDLE frame 1 (slight shift right) ────────────────────────

_idle_1 = [
    _r("................................"),  #  0
    _c("B...........B"),                     #  1  ear tips (shifted)
    _c("BP...........BP"),                   #  2
    _c("BP...........BP"),                    #  3
    _c("BBP.........BBP"),                    #  4
    _c("BBBP.......BBBP"),                   #  5
    _c("BBBBP.....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBBB"),                #  8
    _c("BBBBBBBBBBBBBBBBBBBBB"),             #  9
    _c("BBLLBBBBBBBBBBLLBBBB"),              # 10
    _c("BWEEWWBBBBBWEEWWBBBB"),             # 11
    _c("BWEEWWBBBBBWEEWWBBBB"),             # 12
    _c("BWWBBBBBBBBBBWWBBBBB"),             # 13
    _c("KBBBBBBBBBBBBKBBBB"),               # 14
    _c("CCBBBBBBBBBBBCCBBB"),               # 15
    _c("BBBBKNNNNKBBBBBB"),                 # 16
    _c("BBBBKWWKBBBBBB"),                   # 17
    _c("BBBBBBBBBBBBB"),                     # 18
    _c("BBBBBBBBBBB"),                        # 19
    _c("BBBBBBBBBB"),                         # 20
    _c("BBBBBBBBBBBBBB"),                    # 21
    _c("BBBBBBBBBBBBBBB"),                   # 22
    _c("BBLLLLLBBBBBBB"),                   # 23
    _c("BBBBBBBBBBBBBBB"),                   # 24
    _c("BBBBDDDBBBBBBBB"),                  # 25
    _c("BBBBBBBBBBBBBBB"),                   # 26
    _c("BBBBBBBBBBBBBB"),                    # 27
    _c("PPPP....PPPP"),                     # 28
    _c("PPPP....PPPP"),                     # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── IDLE frame 2 (blink — eyes become K lines) ──────────────

_idle_2 = [
    _r("................................"),  #  0
    _c("B..........B"),                      #  1  ear tips
    _c("BP..........BP"),                    #  2
    _c("BP..........BP"),                    #  3
    _c("BBP........BBP"),                    #  4
    _c("BBBP......BBBP"),                    #  5
    _c("BBBBP....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBB"),                 #  8
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  9
    _c("BBLLBBBBBBBBBBLLBBB"),               # 10
    _c("BKKBBBBBBBBBKKBBBB"),               # 11  blink: K lines
    _c("BKKBBBBBBBBBKKBBBB"),               # 12  blink
    _c("BBBBBBBBBBBBBBBBBBBBB"),            # 13
    _c("KBBBBBBBBBBBBKBBB"),                # 14
    _c("CCBBBBBBBBBBBCCBB"),                # 15
    _c("BBBBKNNNNKBBBBB"),                  # 16
    _c("BBBBKWWKBBBBB"),                    # 17
    _c("BBBBBBBBBBBB"),                      # 18
    _c("BBBBBBBBBB"),                        # 19
    _c("BBBBBBBBB"),                         # 20
    _c("BBBBBBBBBBBBB"),                     # 21
    _c("BBBBBBBBBBBBBBB"),                   # 22
    _c("BBLLLLLBBBBBB"),                    # 23
    _c("BBBBBBBBBBBBBBB"),                   # 24
    _c("BBBBDDDBBBBBBB"),                   # 25
    _c("BBBBBBBBBBBBBBB"),                   # 26
    _c("BBBBBBBBBBBBB"),                     # 27
    _c("PPPP....PPPP"),                     # 28
    _c("PPPP....PPPP"),                     # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── THINKING frame (reuse idle, overlay handles thinking dots) ─

_thinking_0 = [
    _r("................................"),  #  0
    _c("B..........B"),                      #  1
    _c("BP..........BP"),                    #  2
    _c("BP..........BP"),                    #  3
    _c("BBP........BBP"),                    #  4
    _c("BBBP......BBBP"),                    #  5
    _c("BBBBP....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBB"),                 #  8
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  9
    _c("BBLLBBBBBBBBBBLLBBB"),               # 10
    _c("BWEEWWBBBBBWEEWWBBB"),              # 11
    _c("BWEEWWBBBBBWEEWWBBB"),              # 12
    _c("BWWBBBBBBBBBBWWBBBB"),              # 13
    _c("KBBBBBBBBBBBBKBBB"),                # 14
    _c("CCBBBBBBBBBBBCCBB"),                # 15
    _c("BBBBKNNNNKBBBBB"),                  # 16
    _c("BBBBKWWKBBBBB"),                    # 17
    _c("BBBBBBBBBBBB"),                      # 18
    _c("BBBBBBBBBB"),                        # 19
    _c("BBBBBBBBB"),                         # 20
    _c("BBBBBBBBBBBBB"),                     # 21
    _c("BBBBBBBBBBBBBBB"),                   # 22
    _c("BBLLLLLBBBBBB"),                    # 23
    _c("BBBBBBBBBBBBBBB"),                   # 24
    _c("BBBBDDDBBBBBBB"),                   # 25
    _c("BBBBBBBBBBBBBBB"),                   # 26
    _c("BBBBBBBBBBBBB"),                     # 27
    _c("PPPP....PPPP"),                     # 28
    _c("PPPP....PPPP"),                     # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

_thinking_1 = [
    _r("................................"),  #  0
    _c("B...........B"),                     #  1  (shifted)
    _c("BP...........BP"),                   #  2
    _c("BP...........BP"),                    #  3
    _c("BBP.........BBP"),                    #  4
    _c("BBBP.......BBBP"),                   #  5
    _c("BBBBP.....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBBB"),                #  8
    _c("BBBBBBBBBBBBBBBBBBBBB"),             #  9
    _c("BBLLBBBBBBBBBBLLBBBB"),              # 10
    _c("BWEEWWBBBBBWEEWWBBBB"),             # 11
    _c("BWEEWWBBBBBWEEWWBBBB"),             # 12
    _c("BWWBBBBBBBBBBWWBBBBB"),             # 13
    _c("KBBBBBBBBBBBBKBBBB"),               # 14
    _c("CCBBBBBBBBBBBCCBBB"),               # 15
    _c("BBBBKNNNNKBBBBBB"),                 # 16
    _c("BBBBKWWKBBBBBB"),                   # 17
    _c("BBBBBBBBBBBBB"),                     # 18
    _c("BBBBBBBBBBB"),                        # 19
    _c("BBBBBBBBBB"),                         # 20
    _c("BBBBBBBBBBBBBB"),                    # 21
    _c("BBBBBBBBBBBBBBB"),                   # 22
    _c("BBLLLLLBBBBBBB"),                   # 23
    _c("BBBBBBBBBBBBBBB"),                   # 24
    _c("BBBBDDDBBBBBBBB"),                  # 25
    _c("BBBBBBBBBBBBBBB"),                   # 26
    _c("BBBBBBBBBBBBBB"),                    # 27
    _c("PPPP....PPPP"),                     # 28
    _c("PPPP....PPPP"),                     # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

_thinking_2 = [
    _r("................................"),  #  0
    _c("B..........B"),                      #  1
    _c("BP..........BP"),                    #  2
    _c("BP..........BP"),                    #  3
    _c("BBP........BBP"),                    #  4
    _c("BBBP......BBBP"),                    #  5
    _c("BBBBP....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBB"),                 #  8
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  9
    _c("BBLLBBBBBBBBBBLLBBB"),               # 10
    _c("BKKBBBBBBBBBKKBBBB"),               # 11  blink
    _c("BKKBBBBBBBBBKKBBBB"),               # 12
    _c("BBBBBBBBBBBBBBBBBBBBB"),            # 13
    _c("KBBBBBBBBBBBBKBBB"),                # 14
    _c("CCBBBBBBBBBBBCCBB"),                # 15
    _c("BBBBKNNNNKBBBBB"),                  # 16
    _c("BBBBKWWKBBBBB"),                    # 17
    _c("BBBBBBBBBBBB"),                      # 18
    _c("BBBBBBBBBB"),                        # 19
    _c("BBBBBBBBB"),                         # 20
    _c("BBBBBBBBBBBBB"),                     # 21
    _c("BBBBBBBBBBBBBBB"),                   # 22
    _c("BBLLLLLBBBBBB"),                    # 23
    _c("BBBBBBBBBBBBBBB"),                   # 24
    _c("BBBBDDDBBBBBBB"),                   # 25
    _c("BBBBBBBBBBBBBBB"),                   # 26
    _c("BBBBBBBBBBBBB"),                     # 27
    _c("PPPP....PPPP"),                     # 28
    _c("PPPP....PPPP"),                     # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── CELEBRATING frames (2) ───────────────────────────────────

_celebrating_0 = [
    _r("................................"),  #  0
    _c("B..........B"),                      #  1
    _c("BP..........BP"),                    #  2
    _c("BP..........BP"),                    #  3
    _c("BBP........BBP"),                    #  4
    _c("BBBP......BBBP"),                    #  5
    _c("BBBBP....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBB"),                 #  8
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  9
    _c("BBLLBBBBBBBBBBLLBBB"),               # 10
    _c("BWEEWWBBBBBWEEWWBBB"),              # 11  happy eyes
    _c("BWEEWWBBBBBWEEWWBBB"),              # 12
    _c("BWWBBBBBBBBBBWWBBBB"),              # 13
    _c("KBBBBBBBBBBBBKBBB"),                # 14
    _c("CCBBBBBBBBBBBCCBB"),                # 15
    _c("BBBBKNNNNKBBBBB"),                  # 16
    _c("BBBBKWWKBBBBB"),                    # 17
    _c("BBKKKKKKKBBBBB"),                   # 18  open smile
    _c("BBBBBBBBBBBBB"),                     # 19
    _c("BBBBBBBBBB"),                        # 20
    _c("BBBBBBBBB"),                         # 21
    _c("BBBBBBBBBBBBB"),                     # 22
    _c("BBBBBBBBBBBBBBB"),                   # 23
    _c("BBLLLLLBBBBBB"),                    # 24
    _c("BBBBBBBBBBBBBBB"),                   # 25
    _c("BBBBDDDBBBBBBB"),                   # 26
    _c("BBBBBBBBBBBBBBB"),                   # 27
    _c("PPPP....PPPP"),                     # 28
    _c("PPPP....PPPP"),                     # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

_celebrating_1 = [
    _r("................................"),  #  0
    _c("B...........B"),                     #  1  ears tilt (bounce)
    _c("BP...........BP"),                   #  2
    _c("BP...........BP"),                    #  3
    _c("BBP.........BBP"),                    #  4
    _c("BBBP.......BBBP"),                   #  5
    _c("BBBBP.....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBBB"),                #  8
    _c("BBBBBBBBBBBBBBBBBBBBB"),             #  9
    _c("BBLLBBBBBBBBBBLLBBBB"),              # 10
    _c("BWEEWWBBBBBWEEWWBBBB"),             # 11
    _c("BWEEWWBBBBBWEEWWBBBB"),             # 12
    _c("BWWBBBBBBBBBBWWBBBBB"),             # 13
    _c("KBBBBBBBBBBBBKBBBB"),               # 14
    _c("CCBBBBBBBBBBBCCBBB"),               # 15
    _c("BBBBKNNNNKBBBBBB"),                 # 16
    _c("BBBBKWWKBBBBBB"),                   # 17
    _c("BBKKKKKKKBBBBBB"),                  # 18
    _c("BBBBBBBBBBBBBB"),                    # 19
    _c("BBBBBBBBBBB"),                        # 20
    _c("BBBBBBBBBB"),                         # 21
    _c("BBBBBBBBBBBBBB"),                    # 22
    _c("BBBBBBBBBBBBBBB"),                   # 23
    _c("BBLLLLLBBBBBBB"),                   # 24
    _c("BBBBBBBBBBBBBBB"),                   # 25
    _c("BBBBDDDBBBBBBBB"),                  # 26
    _c("BBBBBBBBBBBBBBB"),                   # 27
    _c("PPPP....PPPP"),                     # 28
    _c("PPPP....PPPP"),                     # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── HUNGRY frames (2) — droopy ears, longing eyes ────────────

_hungry_0 = [
    _r("................................"),  #  0
    _c("B..........B"),                      #  1  ears lower
    _c("BP..........BP"),                    #  2
    _c("BP..........BP"),                    #  3
    _c("BBP........BBP"),                    #  4
    _c("BBBP......BBBP"),                    #  5
    _c("BBBBP....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBB"),                 #  8
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  9
    _c("BBLLBBBBBBBBBBLLBBB"),               # 10
    _c("KBBBBBBBBBBBBKBBBBB"),              # 11  droopy brow
    _c("BWEEWWBBBBBWEEWWBBB"),              # 12
    _c("BWEEWWBBBBBWEEWWBBB"),              # 13
    _c("BWWBBBBBBBBBBWWBBBB"),              # 14
    _c("BBBBBBBBBBBBBBBBBBB"),              # 15
    _c("CCBBBBBBBBBBBCCBB"),                # 16
    _c("BBBBKNNNNKBBBBB"),                  # 17  nose
    _c("BBBBKWWKBBBBB"),                    # 18  mouth with drool start
    _c("BBBBKWKKBBBBBB"),                   # 19  drool line
    _c("BBBBBBBBBBBBBB"),                    # 20
    _c("BBBBBBBBBBBB"),                      # 21
    _c("BBBBBBBBBBBBBBB"),                   # 22
    _c("BBBBBBBBBBBBBBBBB"),                 # 23
    _c("BBLLLLLBBBBBBBB"),                  # 24
    _c("BBBBBBBBBBBBBBBBB"),                 # 25
    _c("BBBBDDDBBBBBBBBB"),                 # 26
    _c("BBBBBBBBBBBBBBBBB"),                 # 27
    _c("BBBBBBBBBBBBBB"),                    # 28
    _c("PPPP....PPPP"),                     # 29
    _c("PPPP....PPPP"),                      # 30
    _r("................................"),  # 31
]

_hungry_1 = [
    _r("................................"),  #  0
    _c("B..........B"),                      #  1
    _c("BP..........BP"),                    #  2
    _c("BP..........BP"),                    #  3
    _c("BBP........BBP"),                    #  4
    _c("BBBP......BBBP"),                    #  5
    _c("BBBBP....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBB"),                 #  8
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  9
    _c("BBLLBBBBBBBBBBLLBBB"),               # 10
    _c("KBBBBBBBBBBBBKBBBBB"),              # 11  droopy brow
    _c("BWEEWWBBBBBWEEWWBBB"),              # 12
    _c("BWEEWWBBBBBWEEWWBBB"),              # 13
    _c("BWWBBBBBBBBBBWWBBBB"),              # 14
    _c("BBBBBBBBBBBBBBBBBBB"),              # 15
    _c("CCBBBBBBBBBBBCCBB"),                # 16
    _c("BBBBKNNNNKBBBBB"),                  # 17
    _c("BBBBKWWKBBBBB"),                    # 18
    _c("BBBBKWKKBBBBBB"),                   # 19  drool
    _c("......K...BBBBBB"),                 # 20  drool extends down
    _c("BBBBBBBBBBBBBB"),                    # 21
    _c("BBBBBBBBBBBBBBB"),                   # 22
    _c("BBBBBBBBBBBBBBBBB"),                 # 23
    _c("BBLLLLLBBBBBBBB"),                  # 24
    _c("BBBBBBBBBBBBBBBBB"),                 # 25
    _c("BBBBDDDBBBBBBBBB"),                 # 26
    _c("BBBBBBBBBBBBBBBBB"),                 # 27
    _c("BBBBBBBBBBBBBB"),                    # 28
    _c("PPPP....PPPP"),                     # 29
    _c("PPPP....PPPP"),                      # 30
    _r("................................"),  # 31
]

# ─── SLEEPING frames (2) — closed eyes, ears relaxed ──────────

_sleeping_0 = [
    _r("................................"),  #  0
    _c("B........B"),                        #  1  ears lean together
    _c("BP........BP"),                      #  2
    _c("BP........BP"),                      #  3
    _c("BBP......BBP"),                      #  4
    _c("BBBP....BBBP"),                      #  5
    _c("BBBBPPPPBBBB"),                      #  6  ears merge close
    _c("BBBBBBBBBBBBBBBBB"),                 #  7
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  8
    _c("BBLLBBBBBBBBBBLLBBB"),               #  9
    _c("BKKBBBBBBBBBKKBBBB"),               # 10  closed eyes (K lines)
    _c("BKKBBBBBBBBBKKBBBB"),               # 11
    _c("BBBBBBBBBBBBBBBBBBBBB"),            # 12
    _c("BBBBBBBBBBBBBBBBBBBBB"),            # 13
    _c("CCBBBBBBBBBBBCCBB"),                # 14  blush
    _c("BBBBKNNNNKBBBBB"),                  # 15
    _c("BBBBBKKKKKBBBBBB"),                 # 16  tiny sleeping mouth
    _c("BBBBBBBBBBBB"),                      # 17
    _c("BBBBBBBBBBB"),                        # 18
    _c("BBBBBBBBB"),                         # 19
    _c("BBBBBBBBBBBBB"),                     # 20
    _c("BBBBBBBBBBBBBBB"),                   # 21
    _c("BBLLLLLBBBBBB"),                    # 22
    _c("BBBBBBBBBBBBBBB"),                   # 23
    _c("BBBBDDDBBBBBBB"),                   # 24
    _c("BBBBBBBBBBBBBBB"),                   # 25
    _c("BBBBBBBBBBBBB"),                     # 26
    _c("PPPP....PPPP"),                     # 27
    _c("PPPP....PPPP"),                     # 28
    _r("................................"),  # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

_sleeping_1 = [
    _r("................................"),  #  0
    _c("B.........B"),                       #  1  (shifted)
    _c("BP.........BP"),                     #  2
    _c("BP.........BP"),                      #  3
    _c("BBP.......BBP"),                      #  4
    _c("BBBP.....BBBP"),                     #  5
    _c("BBBBPPPPBBBBB"),                      #  6
    _c("BBBBBBBBBBBBBBBBBB"),                #  7
    _c("BBBBBBBBBBBBBBBBBBBBB"),             #  8
    _c("BBLLBBBBBBBBBBLLBBBB"),              #  9
    _c("BKKBBBBBBBBBKKBBBBB"),              # 10  closed eyes
    _c("BKKBBBBBBBBBKKBBBBB"),              # 11
    _c("BBBBBBBBBBBBBBBBBBBBB"),            # 12
    _c("BBBBBBBBBBBBBBBBBBBBB"),            # 13
    _c("CCBBBBBBBBBBBCCBBB"),               # 14
    _c("BBBBKNNNNKBBBBBB"),                 # 15
    _c("BBBBBKKKKKBBBBBBB"),                # 16
    _c("BBBBBBBBBBBBB"),                     # 17
    _c("BBBBBBBBBBB"),                        # 18
    _c("BBBBBBBBBB"),                         # 19
    _c("BBBBBBBBBBBBBB"),                    # 20
    _c("BBBBBBBBBBBBBBB"),                   # 21
    _c("BBLLLLLBBBBBBB"),                   # 22
    _c("BBBBBBBBBBBBBBB"),                   # 23
    _c("BBBBDDDBBBBBBBB"),                  # 24
    _c("BBBBBBBBBBBBBBB"),                   # 25
    _c("BBBBBBBBBBBBBB"),                    # 26
    _c("PPPP....PPPP"),                     # 27
    _c("PPPP....PPPP"),                     # 28
    _r("................................"),  # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── TALKING frames (2) — open mouth ───────────────────────────

_talking_0 = [
    _r("................................"),  #  0
    _c("B..........B"),                      #  1
    _c("BP..........BP"),                    #  2
    _c("BP..........BP"),                    #  3
    _c("BBP........BBP"),                    #  4
    _c("BBBP......BBBP"),                    #  5
    _c("BBBBP....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBB"),                 #  8
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  9
    _c("BBLLBBBBBBBBBBLLBBB"),               # 10
    _c("BWEEWWBBBBBWEEWWBBB"),              # 11
    _c("BWEEWWBBBBBWEEWWBBB"),              # 12
    _c("BWWBBBBBBBBBBWWBBBB"),              # 13
    _c("KBBBBBBBBBBBBKBBB"),                # 14
    _c("CCBBBBBBBBBBBCCBB"),                # 15
    _c("BBBBKNNNNKBBBBB"),                  # 16
    _c("BBBKKKKKKKKBBBBB"),                 # 17  open mouth (wide)
    _c("BBKKWWKKKBBBBB"),                   # 18  mouth O shape
    _c("BBBBBBBBBBBBB"),                     # 19
    _c("BBBBBBBBBB"),                        # 20
    _c("BBBBBBBBB"),                         # 21
    _c("BBBBBBBBBBBBB"),                     # 22
    _c("BBBBBBBBBBBBBBB"),                   # 23
    _c("BBLLLLLBBBBBB"),                    # 24
    _c("BBBBBBBBBBBBBBB"),                   # 25
    _c("BBBBDDDBBBBBBB"),                   # 26
    _c("BBBBBBBBBBBBBBB"),                   # 27
    _c("PPPP....PPPP"),                     # 28
    _c("PPPP....PPPP"),                     # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

_talking_1 = [
    _r("................................"),  #  0
    _c("B..........B"),                      #  1
    _c("BP..........BP"),                    #  2
    _c("BP..........BP"),                    #  3
    _c("BBP........BBP"),                    #  4
    _c("BBBP......BBBP"),                    #  5
    _c("BBBBP....BBBBP"),                    #  6
    _c("BBBBBPPPPBBBBBP"),                   #  7
    _c("BBBBBBBBBBBBBBBBB"),                 #  8
    _c("BBBBBBBBBBBBBBBBBBBB"),              #  9
    _c("BBLLBBBBBBBBBBLLBBB"),               # 10
    _c("BWEEWWBBBBBWEEWWBBB"),              # 11
    _c("BWEEWWBBBBBWEEWWBBB"),              # 12
    _c("BWWBBBBBBBBBBWWBBBB"),              # 13
    _c("KBBBBBBBBBBBBKBBB"),                # 14
    _c("CCBBBBBBBBBBBCCBB"),                # 15
    _c("BBBBKNNNNKBBBBB"),                  # 16
    _c("BBBBKKKKKBBBBBB"),                  # 17  smaller mouth
    _c("BBKKWKKKBBBBBB"),                   # 18
    _c("BBBBBBBBBBBBB"),                     # 19
    _c("BBBBBBBBBB"),                        # 20
    _c("BBBBBBBBB"),                         # 21
    _c("BBBBBBBBBBBBB"),                     # 22
    _c("BBBBBBBBBBBBBBB"),                   # 23
    _c("BBLLLLLBBBBBB"),                    # 24
    _c("BBBBBBBBBBBBBBB"),                   # 25
    _c("BBBBDDDBBBBBBB"),                   # 26
    _c("BBBBBBBBBBBBBBB"),                   # 27
    _c("PPPP....PPPP"),                     # 28
    _c("PPPP....PPPP"),                     # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ── Frame registry ────────────────────────────────────────────

FRAMES = {
    "idle": [_idle_0, _idle_1, _idle_2],
    "thinking": [_thinking_0, _thinking_1, _thinking_2],
    "celebrating": [_celebrating_0, _celebrating_1],
    "hungry": [_hungry_0, _hungry_1],
    "sleeping": [_sleeping_0, _sleeping_1],
    "talking": [_talking_0, _talking_1],
}