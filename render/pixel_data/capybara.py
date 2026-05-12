"""Capybara species pixel data — 32x32 cute pixel art capybara"""
from render.pixel_data._base import make_palette


def _r(s):
    """Pad/truncate string to exactly 32 chars with dots."""
    if len(s) < 32:
        return s + '.' * (32 - len(s))
    return s[:32]

# ── Species-specific extra palette keys ──
# A = fur brown, H = fur dark
_EXTRAS = {
    'A': (160, 130, 90),   # fur brown
    'H': (130, 100, 60),   # fur dark
}

PALETTE = make_palette((80, 140, 220), extras=_EXTRAS)

EYE_OFFSET = (12, 14)
HAT_OFFSET = (10, 0)

FRAMES = {
    # ── IDLE: 3 frames (chill → breathe → blink) ──
    "idle": [
        # Frame 0: neutral chill stance
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2  small round ears
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5  ear inner dark
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7  head top
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10 forehead highlight
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAWEEAAAAAAWEEAAAAAA........",  # 12 eye row
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13 eye row (EYE_OFFSET)
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14 below eyes
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16 blush
            "..AAANNHNNNNAAAH.............",  # 17 big nose
            "...AAANWWWNAAAH..............",  # 18 mouth
            "....AAAAAAAAAAAAH............",  # 19 chin
            ".....AAAAAAAAAAA.............",  # 20 neck
            "......AAAAAAAAAAA............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22 body top (big oval)
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24 body highlight
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28 feet
            "...AHHA......AHHA............",  # 29 feet
            "................................",  # 30
            "................................",  # 31
        ],
        # Frame 1: slight breathe (body slightly wider)
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAWEEAAAAAAWEEAAAAAA........",  # 12
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAANWWWNAAAH..............",  # 18
            "....AAAAAAAAAAAAH............",  # 19
            ".....AAAAAAAAAAAA............",  # 20 neck (1px wider = breathe)
            "......AAAAAAAAAAAA...........",  # 21
            ".....AAAAAAAAAAAAAAA.........",  # 22 body top (wider)
            "....AAAAAAAAAAAAAAAAA........",  # 23
            "....AAALAAAAAAAAAAAAA........",  # 24
            "....AAAAAAAAAAAAAAAAA........",  # 25
            "...AAAAAAAAAAAAAAAAAAA.......",  # 26
            "...AAAAAAAAAAAAAAAAAAA.......",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
        # Frame 2: blink frame — eyes become K lines
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAAKKAAAAAAKKAAAAAAA........",  # 12 blink: K lines
            "AAAAKKAAAAAAKKAAAAAAA........",  # 13 blink
            "AAAAAAAAAAAAAAAAAAAAAA.......",  # 14
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAANWWWNAAAH..............",  # 18
            "....AAAAAAAAAAAAH............",  # 19
            ".....AAAAAAAAAAA.............",  # 20
            "......AAAAAAAAAAA............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
    ],

    # ── THINKING: reuse idle frames (overlay handles thinking dots) ──
    "thinking": [
        # Reuses idle frame 0
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAWEEAAAAAAWEEAAAAAA........",  # 12
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAANWWWNAAAH..............",  # 18
            "....AAAAAAAAAAAAH............",  # 19
            ".....AAAAAAAAAAA.............",  # 20
            "......AAAAAAAAAAA............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
        # Reuses idle frame 1
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAWEEAAAAAAWEEAAAAAA........",  # 12
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAANWWWNAAAH..............",  # 18
            "....AAAAAAAAAAAAH............",  # 19
            ".....AAAAAAAAAAAA............",  # 20
            "......AAAAAAAAAAAA...........",  # 21
            ".....AAAAAAAAAAAAAAA.........",  # 22
            "....AAAAAAAAAAAAAAAAA........",  # 23
            "....AAALAAAAAAAAAAAAA........",  # 24
            "....AAAAAAAAAAAAAAAAA........",  # 25
            "...AAAAAAAAAAAAAAAAAAA.......",  # 26
            "...AAAAAAAAAAAAAAAAAAA.......",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
        # Reuses idle frame 2 (blink)
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAAKKAAAAAAKKAAAAAAA........",  # 12
            "AAAAKKAAAAAAKKAAAAAAA........",  # 13
            "AAAAAAAAAAAAAAAAAAAAAA.......",  # 14
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAANWWWNAAAH..............",  # 18
            "....AAAAAAAAAAAAH............",  # 19
            ".....AAAAAAAAAAA.............",  # 20
            "......AAAAAAAAAAA............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
    ],

    # ── CELEBRATING: 2 frames with happy expression ──
    "celebrating": [
        # Frame 0: happy open mouth
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAWEEAAAAAAWEEAAAAAA........",  # 12 happy eyes
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16 blush
            "..AAANNHNNNNAAAH.............",  # 17 nose
            "...AAAKWWWKAAAH..............",  # 18 happy open mouth
            "....AAAKKKAAAH...............",  # 19
            "....AAAAAAAAAAAAH............",  # 20
            ".....AAAAAAAAAAA.............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
        # Frame 1: bouncing up (body shifted up, feet off ground)
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAWEEAAAAAAWEEAAAAAA........",  # 12
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAAKWWWKAAAH..............",  # 18
            "....AAAKKKAAAH...............",  # 19
            "....AAAAAAAAAAAAH............",  # 20
            ".....AAAAAAAAAAA.............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AHHA......AHHA............",  # 27 feet moved up (bounce)
            "................................",  # 28 (feet off ground)
            "................................",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
    ],

    # ── HUNGRY: 2 frames with droopy look ──
    "hungry": [
        # Frame 0: sad droopy eyes, slight drool
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAKBBBBAAAAAKBBBBAAAA.......",  # 12 droopy brow (K over eyes)
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13 eyes
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14
            "AAAAAAAAAAAAAAAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAAKWKKAAAH...............",  # 18 drool from mouth
            "....AAAAAAAAAAAAH............",  # 19
            ".....AAAAAAAAAAA.............",  # 20
            "......AAAAAAAAAAA............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
        # Frame 1: sadder, longer drool
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAKBBBBAAAAAKBBBBAAAA.......",  # 12 droopy brow
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14
            "AAAAAAAAAAAAAAAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAAKWKKAAAH...............",  # 18
            ".......K....AAAH.............",  # 19 drool extends down
            ".....AAAAAAAAAAA.............",  # 20
            "......AAAAAAAAAAA............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
    ],

    # ── SLEEPING: 2 frames with closed eyes ──
    "sleeping": [
        # Frame 0: eyes closed, peaceful
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAAKKAAAAAAKKAAAAAAA........",  # 12 closed eyes (K lines)
            "AAAAKKAAAAAAKKAAAAAAA........",  # 13
            "AAAAAAAAAAAAAAAAAAAAAA.......",  # 14
            "AAAAAAAAAAAAAAAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAAKKKKAAAH...............",  # 18 small sleeping mouth
            "....AAAAAAAAAAAAH............",  # 19
            ".....AAAAAAAAAAA.............",  # 20
            "......AAAAAAAAAAA............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
        # Frame 1: breathing while asleep (slightly wider)
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAAKKAAAAAAKKAAAAAAA........",  # 12 closed eyes
            "AAAAKKAAAAAAKKAAAAAAA........",  # 13
            "AAAAAAAAAAAAAAAAAAAAAA.......",  # 14
            "AAAAAAAAAAAAAAAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAAKKKKAAAH...............",  # 18
            "....AAAAAAAAAAAAH............",  # 19
            ".....AAAAAAAAAAAA............",  # 20 (wider = breathe)
            "......AAAAAAAAAAAA...........",  # 21
            ".....AAAAAAAAAAAAAAA.........",  # 22
            "....AAAAAAAAAAAAAAAAA........",  # 23
            "....AAALAAAAAAAAAAAAA........",  # 24
            "....AAAAAAAAAAAAAAAAA........",  # 25
            "...AAAAAAAAAAAAAAAAAAA.......",  # 26
            "...AAAAAAAAAAAAAAAAAAA.......",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
    ],

    # ── TALKING: 2 frames with open mouth ──
    "talking": [
        # Frame 0: mouth wide open
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAWEEAAAAAAWEEAAAAAA........",  # 12
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAKKKKKKAAAH..............",  # 18 wide open mouth
            "....AAKWWKKAAAH..............",  # 19 mouth open
            "....AAAAAAAAAAAAH............",  # 20
            ".....AAAAAAAAAAA.............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
        # Frame 1: mouth smaller (talking rhythm)
        [
            "................................",  # 0
            "................................",  # 1
            ".......AA........AA...........",  # 2
            "......AAAA......AAAA..........",  # 3
            ".....AAAAA......AAAAA.........",  # 4
            ".....HAAAA......AAAH.........",  # 5
            "....AAAAAA....AAAAAA.........",  # 6
            "...AAAAAAAAAAAAAAAA..........",  # 7
            "..AAAAAAAAAAAAAAAAAA.........",  # 8
            ".AAAAAAAAAAAAAAAAAAAA........",  # 9
            ".AALLAAAAAAAAAAAAALAAA.......",  # 10
            "AAALLAAAAAAAAAAAAALAAA.......",  # 11
            "AAAWEEAAAAAAWEEAAAAAA........",  # 12
            "AAAWEEAAAAAAWEEAAAAAA........",  # 13
            "AAAAWWAAAAAAWWAAAAAAA........",  # 14
            "AAAAKAAAAAAAAKAAAAAAAA.......",  # 15
            ".AACCAAAAAACCAAAAH...........",  # 16
            "..AAANNHNNNNAAAH.............",  # 17
            "...AAAKKKKAAAH...............",  # 18 smaller mouth
            "....AAKWWKKAAAH..............",  # 19
            "....AAAAAAAAAAAAH............",  # 20
            ".....AAAAAAAAAAA.............",  # 21
            ".....AAAAAAAAAAAAAA..........",  # 22
            "....AAAAAAAAAAAAAAAA.........",  # 23
            "....AAALAAAAAAAAAAAA.........",  # 24
            "....AAAAAAAAAAAAAAAA.........",  # 25
            "...AAAAAAAAAAAAAAAAAA........",  # 26
            "...AAAAAAAAAAAAAAAAAA........",  # 27
            "...AHHA......AHHA............",  # 28
            "...AHHA......AHHA............",  # 29
            "................................",  # 30
            "................................",  # 31
        ],
    ],
}

# ── Normalize all rows to exactly 32 chars (pad with '.' or truncate) ──
for _state, _frames in FRAMES.items():
    for _i, _frame in enumerate(_frames):
        FRAMES[_state][_i] = [_r(_row) for _row in _frame]
