"""Duck pixel data -- 32x32 sprite frames + palette"""
from render.pixel_data._base import make_palette

# ── Species-specific palette ──
PALETTE = make_palette(
    body_rgb=(80, 140, 220),
    extras={
        'O': (255, 180, 50),   # orange beak
        'F': (255, 140, 40),   # beak dark / feet
    },
)

EYE_OFFSET = (13, 10)   # 6x4 eye overlay stamp position
HAT_OFFSET = (10, 0)    # hat overlay stamp position


def _r(s):
    """Return row, padding/truncating to exactly 32 chars."""
    if len(s) < 32:
        return s + '.' * (32 - len(s))
    return s[:32]


# ═══════════════════════════════════════════════════════════════
#  Pixel layout guide (each row = 32 chars, '.' = transparent)
#
#  Row  0-2 : empty
#  Row  3-5 : head top with L highlight
#  Row  6-13: head/face with B body, eye sockets at col 14-15,18-19
#  Row 14-17: orange beak O/F
#  Row 18   : neck
#  Row 19-27: round body B/D/L with small wing hint on right
#  Row 28-29: orange feet O/F
#  Row 30-31: empty
# ═══════════════════════════════════════════════════════════════

# Helper: pad a content string to 32 by adding dots left and right (centered)
def _c(content, width=32):
    """Center *content* in a 32-char row, filling with dots."""
    pad = width - len(content)
    left = pad // 2
    right = pad - left
    row = '.' * left + content + '.' * right
    if len(row) < 32:
        row += '.' * (32 - len(row))
    else:
        row = row[:32]
    return row


# Helper: content shifted 1px to the right from center
def _cr(content, width=32):
    """Center *content* then shift 1px right."""
    row = _c(content, width)
    # shift right by 1: prepend dot, drop last char
    row = '.' + row[:-1]
    if len(row) < 32:
        row += '.' * (32 - len(row))
    else:
        row = row[:32]
    return row


# ─── IDLE frame 0 (neutral) ───────────────────────────────────

_idle_0 = [
    _r("................................"),  #  0
    _r("................................"),  #  1
    _r("................................"),  #  2
    _c("LLLL"),                              #  3  head top
    _c("LLLLLL"),                             #  4
    _c("LLLLLLLL"),                           #  5
    _c("LLBBLLLBBLL"),                        #  6
    _c("LLBBBLLLBBBL"),                       #  7
    _c("LBBBLLLLBBBBL"),                      #  8
    _c("LBBBL..LBBBBL"),                      #  9  eye sockets
    _c("LBBBL..LBBBBL"),                      # 10  <-- EYE_OFFSET row
    _c("LBBBBLLBBBBBL"),                      # 11
    _c("LBBBBBBBBBL"),                        # 12
    _c("LBBBBBBBL"),                          # 13
    _c("OOOOOOOOOOO"),                        # 14  beak top
    _c("OFOOOOOOOOFO"),                       # 15  beak mid
    _c("OFOOOOOOOOFO"),                       # 16  beak bot
    _c("OOOOOOOOOOO"),                        # 17
    _c("LBBBBBBBL"),                          # 18  neck
    _c("LLBBBBBBBLL"),                        # 19
    _c("LLDBBBBBBBDLL"),                      # 20
    _c("LLDBBBBBBBBBDDLL"),                   # 21
    _c("LDBBBBBBBBBBBBDDL"),                  # 22
    _c("LDBBBBBBBBBBBBBDDL"),                 # 23
    _c("LBBBBBBBBBBBBBBBBL"),                 # 24
    _c("LBBBBBBBBBBBBBBBBL"),                 # 25
    _c("LLDBBBBBBBBBBBDDLL"),                 # 26
    _c("LLBBBBBBBBBBBLL"),                    # 27
    _c("OOOO..OOOO"),                         # 28  feet
    _c("OFOO..OOFO"),                         # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── IDLE frame 1 (waddle: shift 1px right) ───────────────────

_idle_1 = [
    _r("................................"),  #  0
    _r("................................"),  #  1
    _r("................................"),  #  2
    _cr("LLLL"),                             #  3  waddle: shifted right 1px
    _cr("LLLLLL"),                            #  4
    _cr("LLLLLLLL"),                          #  5
    _cr("LLBBLLLBBLL"),                       #  6
    _cr("LLBBBLLLBBBL"),                      #  7
    _cr("LBBBLLLLBBBBL"),                     #  8
    _cr("LBBBL..LBBBBL"),                     #  9
    _cr("LBBBL..LBBBBL"),                     # 10
    _cr("LBBBBLLBBBBBL"),                     # 11
    _cr("LBBBBBBBBBL"),                       # 12
    _cr("LBBBBBBBL"),                         # 13
    _cr("OOOOOOOOOOO"),                       # 14
    _cr("OFOOOOOOOOFO"),                      # 15
    _cr("OFOOOOOOOOFO"),                      # 16
    _cr("OOOOOOOOOOO"),                       # 17
    _cr("LBBBBBBBL"),                         # 18
    _cr("LLBBBBBBBLL"),                       # 19
    _cr("LLDBBBBBBBDLL"),                     # 20
    _cr("LLDBBBBBBBBBDDLL"),                  # 21
    _cr("LDBBBBBBBBBBBBDDL"),                 # 22
    _cr("LDBBBBBBBBBBBBBDDL"),                # 23
    _cr("LBBBBBBBBBBBBBBBBL"),                # 24
    _cr("LBBBBBBBBBBBBBBBBL"),                # 25
    _cr("LLDBBBBBBBBBBBDDLL"),                # 26
    _cr("LLBBBBBBBBBBBLL"),                   # 27
    _cr("OOOO..OOOO"),                        # 28
    _cr("OFOO..OOFO"),                        # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── IDLE frame 2 (blink: same as frame 0) ────────────────────

_idle_2 = list(_idle_0)

# ─── CELEBRATING frame 0 (wing raised left) ───────────────────

_celebrating_0 = [
    _r("................................"),  #  0
    _r("................................"),  #  1
    _r("................................"),  #  2
    _c("LLLL"),                              #  3
    _c("LLLLLL"),                             #  4
    _c("LLLLLLLL"),                           #  5
    _c("LLBBLLLBBLL"),                        #  6
    _c("LLBBBLLLBBBL"),                       #  7
    _c("LBBBLLLLBBBBL"),                      #  8
    _c("LBBBL..LBBBBL"),                      #  9
    _c("LBBBL..LBBBBL"),                      # 10
    _c("LBBBBLLBBBBBL"),                      # 11
    _c("LBBBBBBBBBL"),                        # 12
    _c("LBBBBBBBL"),                          # 13
    _c("OOOOOOOOOOO"),                        # 14
    _c("OFOOOOOOOOFO"),                       # 15
    _c("OFOOOOOOOOFO"),                       # 16
    _c("OOOOOOOOOOO"),                        # 17
    _c("LBBBBBBBL"),                          # 18
    _c("B..LLBBBBBBBLL"),                     # 19  wing raised
    _c("BB.LLDBBBBBBBDLL"),                   # 20
    _c("BBL.LLDBBBBBBBBBDDLL"),               # 21
    _c("BBL.LDBBBBBBBBBBBBDDL"),              # 22
    _c("BB.LLDBBBBBBBBBBBDDLL"),              # 23
    _c("LDBBBBBBBBBBBBBDDL"),                 # 24
    _c("LBBBBBBBBBBBBBBBBL"),                 # 25
    _c("LLDBBBBBBBBBBBDDLL"),                 # 26
    _c("LLBBBBBBBBBBBLL"),                    # 27
    _c("OOOO..OOOO"),                         # 28
    _c("OFOO..OOFO"),                         # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── CELEBRATING frame 1 (wing higher) ────────────────────────

_celebrating_1 = [
    _r("................................"),  #  0
    _r("................................"),  #  1
    _r("................................"),  #  2
    _c("LLLL"),                              #  3
    _c("LLLLLL"),                             #  4
    _c("LLLLLLLL"),                           #  5
    _c("LLBBLLLBBLL"),                        #  6
    _c("LLBBBLLLBBBL"),                       #  7
    _c("LBBBLLLLBBBBL"),                      #  8
    _c("LBBBL..LBBBBL"),                      #  9
    _c("LBBBL..LBBBBL"),                      # 10
    _c("LBBBBLLBBBBBL"),                      # 11
    _c("LBBBBBBBBBL"),                        # 12
    _c("LBBBBBBBL"),                          # 13
    _c("OOOOOOOOOOO"),                        # 14
    _c("OFOOOOOOOOFO"),                       # 15
    _c("OFOOOOOOOOFO"),                       # 16
    _c("OOOOOOOOOOO"),                        # 17
    _c("LBBBBBBBL"),                          # 18
    _c("BB.LLBBBBBBBLL"),                     # 19  wing higher
    _c("BBL.LLDBBBBBBBDLL"),                  # 20
    _c("BBLL.LLDBBBBBBBBBDDLL"),              # 21
    _c("BBL..LDBBBBBBBBBBBBDDL"),             # 22
    _c("BB..LLDBBBBBBBBBBBDDLL"),             # 23
    _c("LDBBBBBBBBBBBBBDDL"),                 # 24
    _c("LBBBBBBBBBBBBBBBBL"),                 # 25
    _c("LLDBBBBBBBBBBBDDLL"),                 # 26
    _c("LLBBBBBBBBBBBLL"),                    # 27
    _c("OOOO..OOOO"),                         # 28
    _c("OFOO..OOFO"),                         # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── HUNGRY frame 0 (same as idle) ────────────────────────────

_hungry_0 = list(_idle_0)

# ─── HUNGRY frame 1 (beak slightly open) ──────────────────────

_hungry_1 = [
    _r("................................"),  #  0
    _r("................................"),  #  1
    _r("................................"),  #  2
    _c("LLLL"),                              #  3
    _c("LLLLLL"),                             #  4
    _c("LLLLLLLL"),                           #  5
    _c("LLBBLLLBBLL"),                        #  6
    _c("LLBBBLLLBBBL"),                       #  7
    _c("LBBBLLLLBBBBL"),                      #  8
    _c("LBBBL..LBBBBL"),                      #  9
    _c("LBBBL..LBBBBL"),                      # 10
    _c("LBBBBLLBBBBBL"),                      # 11
    _c("LBBBBBBBBBL"),                        # 12
    _c("LBBBBBBBL"),                          # 13
    _c("OOOOOOOOOOO"),                        # 14  beak open
    _c("OFOOOOOOOOFO"),                       # 15
    _c("OOFOOOOOOFOO"),                       # 16  gap in beak
    _c("OOOOOOOOOOO"),                        # 17
    _c("LBBBBBBBL"),                          # 18
    _c("LLBBBBBBBLL"),                        # 19
    _c("LLDBBBBBBBDLL"),                      # 20
    _c("LLDBBBBBBBBBDDLL"),                   # 21
    _c("LDBBBBBBBBBBBBDDL"),                  # 22
    _c("LDBBBBBBBBBBBBBDDL"),                 # 23
    _c("LBBBBBBBBBBBBBBBBL"),                 # 24
    _c("LBBBBBBBBBBBBBBBBL"),                 # 25
    _c("LLDBBBBBBBBBBBDDLL"),                 # 26
    _c("LLBBBBBBBBBBBLL"),                    # 27
    _c("OOFO..OFOO"),                         # 28  feet shuffle
    _c("OFOO..OOFO"),                         # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]

# ─── SLEEPING frame 0 (same as idle; overlay adds Zzz) ────────

_sleeping_0 = list(_idle_0)

# ─── SLEEPING frame 1 ─────────────────────────────────────────

_sleeping_1 = list(_idle_0)

# ─── TALKING frame 0 (same as idle; beak closed) ──────────────

_talking_0 = list(_idle_0)

# ─── TALKING frame 1 (beak open) ──────────────────────────────

_talking_1 = [
    _r("................................"),  #  0
    _r("................................"),  #  1
    _r("................................"),  #  2
    _c("LLLL"),                              #  3
    _c("LLLLLL"),                             #  4
    _c("LLLLLLLL"),                           #  5
    _c("LLBBLLLBBLL"),                        #  6
    _c("LLBBBLLLBBBL"),                       #  7
    _c("LBBBLLLLBBBBL"),                      #  8
    _c("LBBBL..LBBBBL"),                      #  9
    _c("LBBBL..LBBBBL"),                      # 10
    _c("LBBBBLLBBBBBL"),                      # 11
    _c("LBBBBBBBBBL"),                        # 12
    _c("LBBBBBBBL"),                          # 13
    _c("OOOOOOOOOOO"),                        # 14  beak open
    _c("OFOOOOOOOOFO"),                       # 15
    _c("OOFOOOOOOFOO"),                       # 16  gap
    _c("OOOOOOOOOOO"),                        # 17
    _c("LBBBBBBBL"),                          # 18
    _c("LLBBBBBBBLL"),                        # 19
    _c("LLDBBBBBBBDLL"),                      # 20
    _c("LLDBBBBBBBBBDDLL"),                   # 21
    _c("LDBBBBBBBBBBBBDDL"),                  # 22
    _c("LDBBBBBBBBBBBBBDDL"),                 # 23
    _c("LBBBBBBBBBBBBBBBBL"),                 # 24
    _c("LBBBBBBBBBBBBBBBBL"),                 # 25
    _c("LLDBBBBBBBBBBBDDLL"),                 # 26
    _c("LLBBBBBBBBBBBLL"),                    # 27
    _c("OOOO..OOOO"),                         # 28
    _c("OFOO..OOFO"),                         # 29
    _r("................................"),  # 30
    _r("................................"),  # 31
]


# ──────────────────────────────────────────────
#  FRAMES dict
# ──────────────────────────────────────────────
FRAMES = {
    "idle": [_idle_0, _idle_1, _idle_2],
    "thinking": [_idle_0, _idle_1, _idle_2],
    "celebrating": [_celebrating_0, _celebrating_1],
    "hungry": [_hungry_0, _hungry_1],
    "sleeping": [_sleeping_0, _sleeping_1],
    "talking": [_talking_0, _talking_1],
}
