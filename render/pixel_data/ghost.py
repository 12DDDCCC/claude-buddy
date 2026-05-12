"""Ghost pixel data — cute spooky ghost with wavy bottom edge."""
from render.pixel_data._base import make_palette


# ── Ghost-specific palette: pale / white-ish body ──
PALETTE = make_palette(
    body_rgb=(210, 215, 230),
    extras={
        'G': (180, 185, 200),   # ghost shade
        'S': (230, 235, 245),   # ghost shine
    },
)

EYE_OFFSET = (12, 12)
HAT_OFFSET = (10, 0)


# ── Row builders (assertions guarantee correct lengths) ──

def _lr(left: int, content: str, right: int) -> str:
    """left dots + content + right dots, padded/truncated to 32 chars."""
    row = "." * left + content + "." * right
    if len(row) < 32:
        row = row + "." * (32 - len(row))
    elif len(row) > 32:
        row = row[:32]
    return row

def _b25(content: str) -> str:
    """4 left + content (padded/truncated to 25) + 3 right = 32."""
    if len(content) < 25:
        content = content + "." * (25 - len(content))
    elif len(content) > 25:
        content = content[:25]
    return "...." + content + "..."

def _center(content: str) -> str:
    """Center content in 32-char row padded with dots."""
    pad = 32 - len(content)
    l = pad // 2
    r = pad - l
    return "." * l + content + "." * r


# ── Shared rows ──

R0 = "." * 32

# Dome (rows 1-10): round top with highlight strip (S = shine)
R1  = _center("SSSSS")
R2  = _center("SSSSSSSS")
R3  = _center("SLLSSSSLLS")
R4  = _center("SLLBBSSSLLBS")
R5  = _center("SLBBBBSSSLBBBL")
R6  = _center("SLBBBBBSSSLBBBBL")
R7  = _center("SLBBBBBBSSSLBBBBBL")
R8  = _center("SLBBBBBBBSSSLBBBBBBL")
R9  = _center("SLBBBBBBBBSSSLBBBBBBBL")
R10 = _lr(4, "SLBBBBBBBBBSSSLBBBBBBBB", 4)
R11 = _lr(4, "BBBBBBBBBBBBBSSSBBBBBBBBB", 3)

# Full body row
FB = _b25("BBBBBBBBBBBBBBBBBBBBBBBBB")

# Eyes — normal (5W-sclera each, K pupil center)
E_N0 = _b25("BBBBBWWWWWBBBBBWWWWWBBBBB")
E_N1 = _b25("BBBBBWEWEKBBBBBKEWEWBBBBB")
E_N2 = E_N1
E_N3 = _b25("BBBBBWWWWBBBBBBBWWWWBBBBB")

# Eyes — droopy (brow K over eyes)
E_D0 = _b25("KKKWWWWKKBBBBKKWWWWKKBBBB")
E_D3 = _b25("BBBBKKWWWWBBBWWWWKKBBBBBB")

# Eyes — sleeping (closed K lines)
E_SL = _b25("BBBBBKKKKKBBBBBKKKKKBBBBB")

# Blush (C = rosy cheeks, 2 wide each)
BL = _b25("BBBBBBCCBBBBBBBCCBBBBBBBB")

# Mouth — small dot
M_DOT = _b25("BBBBBBBBBBBBKBBBBBBBBBBBB")

# Mouth — smile curve
M_SMIL = _b25("BBBBBBBBBKKKKKBBBBBBBBBBB")

# Mouth — hungry small open (4x2) + drool
M_HS0 = _b25("BBBBBBBBBBKKKKBBBBBBBBBBB")
M_HS1 = _b25("BBBBBBBBBBKBBBKBBBBBBBBBBB")
M_HS2 = _b25("BBBBBBBBBBKBBBBBBBBBBBBBBB")

# Mouth — hungry wide open (6x2) + drool
M_HW0 = _b25("BBBBBBBBBKKKKKKBBBBBBBBBBB")
M_HW1 = _b25("BBBBBBBBKBBBBBBKBBBBBBBBBBB")
M_HW2 = _b25("BBBBBBBBKBBBBBBBBBBBBBBBBBBB")

# Mouth — talking small O (4x3)
M_TS0 = _b25("BBBBBBBBBBKKKKBBBBBBBBBBB")
M_TS1 = _b25("BBBBBBBBBKBBBBKBBBBBBBBBBB")
M_TS2 = _b25("BBBBBBBBBBKKKKBBBBBBBBBBB")

# Mouth — talking wide O (6x3)
M_TW0 = _b25("BBBBBBBBBKKKKKKBBBBBBBBBBB")
M_TW1 = _b25("BBBBBBBBKBBBBBBKBBBBBBBBBBB")
M_TW2 = _b25("BBBBBBBBBKKKKKKBBBBBBBBBBB")

# Wave bottom — 3 animation phases
# Each: 3 bumps (BBB top / BB bottom) with 2-char gaps
W_A0 = _b25("BBBBBB..BBB..BBB..BBBBBBB")
W_A1 = _b25("BBBBBBB..BB..BB..BBBBBBBB")
W_B0 = _b25("BBBBBBBBB..BBB..BBB..BBBB")
W_B1 = _b25("BBBBBBBBB..BB..BB..BBBBBB")
W_C0 = _b25("BBBBBBBBBBBBB..BBB..BBB..")
W_C1 = _b25("BBBBBBBBBBBBBB..BB..BB..B")

# Celebrating arms
ARM_R = [
    _lr(7, "BBB.............BBB", 8),
    _lr(7, "LBB.............BBL", 8),
    _lr(8, "LB.............BL", 9),
]
ARM_L = [
    _lr(5, "BBB.............BBB", 10),
    _lr(5, "BBL.............LBB", 10),
    _lr(5, "BL...............LB", 10),
]


# ── Frame data ──

FRAMES = {
    "idle": [
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_N0,E_N1,E_N2,E_N3,FB,BL,FB,FB,M_DOT,
         FB,FB,FB,FB,W_A0,W_A1,R0,R0],
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_N0,E_N1,E_N2,E_N3,FB,BL,FB,FB,M_DOT,
         FB,FB,FB,FB,W_B0,W_B1,R0,R0],
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_N0,E_N1,E_N2,E_N3,FB,BL,FB,FB,M_DOT,
         FB,FB,FB,FB,W_C0,W_C1,R0,R0],
    ],
    "thinking": [
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_D0,E_N1,E_N2,E_D3,FB,BL,FB,FB,M_DOT,
         FB,FB,FB,FB,W_A0,W_A1,R0,R0],
    ],
    "celebrating": [
        [R0,R0,ARM_R[0],ARM_R[1],ARM_R[2],
         R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_N0,E_N1,E_N2,E_N3,FB,BL,FB,FB,M_SMIL,
         FB,FB,FB,FB,W_A0,W_A1,R0,R0],
        [R0,R0,ARM_L[0],ARM_L[1],ARM_L[2],
         R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_N0,E_N1,E_N2,E_N3,FB,BL,FB,FB,M_SMIL,
         FB,FB,FB,FB,W_A0,W_A1,R0,R0],
    ],
    "hungry": [
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_D0,E_N1,E_N2,E_D3,FB,BL,FB,FB,
         M_HS0,M_HS1,M_HS2,FB,FB,W_A0,W_A1,R0,R0],
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_D0,E_N1,E_N2,E_D3,FB,BL,FB,FB,
         M_HW0,M_HW1,M_HW1,M_HW2,FB,W_A0,W_A1,R0,R0],
    ],
    "sleeping": [
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_SL,FB,FB,FB,FB,BL,FB,FB,FB,FB,FB,FB,FB,
         W_A0,W_A1,R0,R0],
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_SL,FB,FB,FB,FB,BL,FB,FB,FB,FB,FB,FB,FB,
         W_A0,W_A1,R0,R0],
    ],
    "talking": [
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_N0,E_N1,E_N2,E_N3,FB,BL,FB,FB,
         M_TS0,M_TS1,M_TS2,FB,FB,W_A0,W_A1,R0,R0],
        [R0,R1,R2,R3,R4,R5,R6,R7,R8,R9,R10,R11,
         FB,FB,FB,E_N0,E_N1,E_N2,E_N3,FB,BL,FB,FB,
         M_TW0,M_TW1,M_TW2,FB,FB,W_A0,W_A1,R0,R0],
    ],
}

del _lr, _b25, _center
