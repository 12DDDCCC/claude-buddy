"""Generate cat.py pixel data with guaranteed 32-char rows.

This script generates the cat.py file and writes it.
Run it once, then delete this generator.
"""

def r(s: str) -> str:
    """Pad or trim a row string to exactly 32 chars with dots."""
    if len(s) < 32:
        return s + '.' * (32 - len(s))
    return s[:32]

# Idle frame 0 - neutral stance
idle_0 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r(".......BB......BB"),               #  2 ear tips
    r("......BBD.....BBD"),               #  3 ear shadow
    r(".....BBBD....BBBD"),               #  4
    r("....BBBBD...BBBBD"),               #  5
    r("...BBBBBB..BBBBBB"),               #  6
    r("..BBBBBBBBBBBBBBBB"),              #  7 head top
    r(".BBBBBBBBBBBBBBBBBB"),             #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r("BBBLLBBBBBBBBBLBBBB"),             # 10 forehead highlight
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r("BBWEEWWBBBWEEWWBBBB"),             # 12 eye row
    r("BBWEEWWBBBWEEWWBBBB"),             # 13 EYE_OFFSET
    r("BBBWWBBBBBBWWBBBBB"),              # 14 below eyes
    r("BBBKBBBBBBBKBBBBBB"),              # 15 brow line
    r(".BBCCBBBBBBCCBBBD"),               # 16 blush
    r("..BBKNNNNNKBBBBD"),                # 17 nose
    r("...BBKWWKBBBBBD"),                 # 18 mouth
    r("....BBBBBBBBBD"),                  # 19 chin
    r(".....BBBBBBBD"),                   # 20 neck
    r("......BBBBBBD"),                   # 21
    r(".....BBBBBBBBB"),                  # 22 body top
    r("....BBBBBBBBBBB"),                 # 23
    r("....BBBLBBBBBBBB"),                # 24 body highlight
    r("....BBBBBBBBBBB"),                 # 25
    r("....BBBBDBBBBBBD"),                # 26 tail start
    r("....BBBBD.BBBBD"),                 # 27 tail
    r("....BBBD...BBBD"),                 # 28 tail tip
    r("....PPPP..PPPPP"),                 # 29 paws
    r("....PPPP..PPPPP"),                 # 30 paws
    r("................................"),  # 31
]

# Idle frame 1 - slight shift (1px right)
idle_1 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r("........BB......BB"),              #  2 ear tips
    r(".......BBD.....BBD"),              #  3
    r("......BBBD....BBBD"),              #  4
    r(".....BBBBD...BBBBD"),              #  5
    r("....BBBBBB..BBBBBB"),              #  6
    r("...BBBBBBBBBBBBBBBB"),             #  7
    r("..BBBBBBBBBBBBBBBBBB"),            #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r(".BBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r(".BBWEEWWBBBWEEWWBBBB"),            # 12
    r(".BBWEEWWBBBWEEWWBBBB"),            # 13
    r("..BBBWWBBBBBBWWBBBBB"),            # 14
    r("..BBKBBBBBBBKBBBBBB"),             # 15
    r("..BBCCBBBBBBCCBBBD"),              # 16
    r("...BBKNNNNNKBBBBD"),               # 17
    r("....BBKWWKBBBBBD"),                # 18
    r(".....BBBBBBBBBD"),                 # 19
    r("......BBBBBBBD"),                  # 20
    r(".......BBBBBBD"),                  # 21
    r("......BBBBBBBBB"),                 # 22
    r(".....BBBBBBBBBBB"),                # 23
    r(".....BBBLBBBBBBBB"),               # 24
    r(".....BBBBBBBBBBB"),                # 25
    r(".....BBBBDBBBBBBD"),               # 26
    r(".....BBBBD.BBBBD"),                # 27
    r(".....BBBD...BBBD"),                # 28
    r(".....PPPP..PPPPP"),                # 29
    r(".....PPPP..PPPPP"),                # 30
    r("................................"),  # 31
]

# Idle frame 2 - blink (K instead of E/W)
idle_2 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r(".......BB......BB"),               #  2
    r("......BBD.....BBD"),               #  3
    r(".....BBBD....BBBD"),               #  4
    r("....BBBBD...BBBBD"),               #  5
    r("...BBBBBB..BBBBBB"),               #  6
    r("..BBBBBBBBBBBBBBBB"),              #  7
    r(".BBBBBBBBBBBBBBBBBB"),             #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r("BBBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r("BBBKKBBBBBBBKKBBBB"),              # 12 blink: K lines
    r("BBBKKBBBBBBBKKBBBB"),              # 13 blink
    r("BBBBBBBBBBBBBBBBB"),               # 14
    r("BBBKBBBBBBBKBBBBBB"),              # 15
    r(".BBCCBBBBBBCCBBBD"),               # 16
    r("..BBKNNNNNKBBBBD"),                # 17
    r("...BBKWWKBBBBBD"),                 # 18
    r("....BBBBBBBBBD"),                  # 19
    r(".....BBBBBBBD"),                   # 20
    r("......BBBBBBD"),                   # 21
    r(".....BBBBBBBBB"),                  # 22
    r("....BBBBBBBBBBB"),                 # 23
    r("....BBBLBBBBBBBB"),                # 24
    r("....BBBBBBBBBBB"),                 # 25
    r("....BBBBDBBBBBBD"),                # 26
    r("....BBBBD.BBBBD"),                 # 27
    r("....BBBD...BBBD"),                 # 28
    r("....PPPP..PPPPP"),                 # 29
    r("....PPPP..PPPPP"),                 # 30
    r("................................"),  # 31
]

# Celebrating frame 0 - right paw raised
celeb_0 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r(".......BB......BB"),               #  2
    r("......BBD.....BBD"),               #  3
    r(".....BBBD....BBBD"),               #  4
    r("....BBBBD...BBBBD"),               #  5
    r("...BBBBBB..BBBBBB"),               #  6
    r("..BBBBBBBBBBBBBBBB"),              #  7
    r(".BBBBBBBBBBBBBBBBBB"),             #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r("BBBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r("BBWEEWWBBBWEEWWBBBB"),             # 12 happy eyes
    r("BBWEEWWBBBWEEWWBBBB"),             # 13
    r("BBBWWBBBBBBWWBBBBB"),              # 14
    r("BBBKBBBBBBBKBBBBBB"),              # 15
    r(".BBCCBBBBBBCCBBBD"),               # 16
    r("..BBKNNNNNKBBBBD"),                # 17
    r("...BBKWWKBBBBBD"),                 # 18 happy mouth
    r("....BBBBBBBBBD"),                  # 19
    r(".....BBBBBBBD"),                   # 20
    r("......BBBBBBD"),                   # 21
    r(".....BBBBBBBBB"),                  # 22
    r("....BBBBBBBBBBB"),                 # 23
    r("....BBBLBBBBBBBB"),                # 24
    r("....BBBBBBBBBBB"),                 # 25
    r("....BBBBDBBBBBBD"),                # 26
    r("....BBBBD.BBBBD"),                 # 27
    r("....BBBD...BBDBB"),                # 28 raised paw start
    r("....PPPP..BPPPPB"),                # 29 raised paw
    r("....PPPP...PPPP"),                 # 30
    r("................................"),  # 31
]

# Celebrating frame 1 - paw wave
celeb_1 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r(".......BB......BB"),               #  2
    r("......BBD.....BBD"),               #  3
    r(".....BBBD....BBBD"),               #  4
    r("....BBBBD...BBBBD"),               #  5
    r("...BBBBBB..BBBBBB"),               #  6
    r("..BBBBBBBBBBBBBBBB"),              #  7
    r(".BBBBBBBBBBBBBBBBBB"),             #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r("BBBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r("BBWEEWWBBBWEEWWBBBB"),             # 12
    r("BBWEEWWBBBWEEWWBBBB"),             # 13
    r("BBBWWBBBBBBWWBBBBB"),              # 14
    r("BBBKBBBBBBBKBBBBBB"),              # 15
    r(".BBCCBBBBBBCCBBBD"),               # 16
    r("..BBKNNNNNKBBBBD"),                # 17
    r("...BBKWWKBBBBBD"),                 # 18
    r("....BBBBBBBBBD"),                  # 19
    r(".....BBBBBBBD"),                   # 20
    r("......BBBBBBD"),                   # 21
    r(".....BBBBBBBBB"),                  # 22
    r("....BBBBBBBBBBB"),                 # 23
    r("....BBBLBBBBBBBB"),                # 24
    r("....BBBBBBBBBBB"),                 # 25
    r("....BBBBDBBBBBBD"),                # 26
    r("....BBBBD..BBBDBB"),               # 27
    r("....BBBD....BDBBB"),               # 28
    r("....PPPP.....PPPP"),               # 29
    r("....PPPP.....PPPP"),               # 30
    r("................................"),  # 31
]

# Hungry frame 0 - sad droopy eyes
hungry_0 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r(".......BB......BB"),               #  2
    r("......BBD.....BBD"),               #  3
    r(".....BBBD....BBBD"),               #  4
    r("....BBBBD...BBBBD"),               #  5
    r("...BBBBBB..BBBBBB"),               #  6
    r("..BBBBBBBBBBBBBBBB"),              #  7
    r(".BBBBBBBBBBBBBBBBBB"),             #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r("BBBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r("BBKBBBBBBBBKBBBBBB"),              # 12 droopy brow
    r("BBWEEWWBBBWEEWWBBBB"),             # 13 eyes
    r("BBBWWBBBBBBWWBBBBB"),              # 14
    r("BBBBBBBBBBBBBBBBB"),               # 15
    r(".BBCCBBBBBBCCBBBD"),               # 16
    r("..BBKNNNNNKBBBBD"),                # 17
    r("...BBBBKWKKBBBBBD"),               # 18 drool from mouth
    r("....BBBBBBBBBD"),                  # 19
    r(".....BBBBBBBD"),                   # 20
    r("......BBBBBBD"),                   # 21
    r(".....BBBBBBBBB"),                  # 22
    r("....BBBBBBBBBBB"),                 # 23
    r("....BBBLBBBBBBBB"),                # 24
    r("....BBBBBBBBBBB"),                 # 25
    r("....BBBBDBBBBBBD"),                # 26
    r("....BBBBD.BBBBD"),                 # 27
    r("....BBBD...BBBD"),                 # 28
    r("....PPPP..PPPPP"),                 # 29
    r("....PPPP..PPPPP"),                 # 30
    r("................................"),  # 31
]

# Hungry frame 1 - longer drool
hungry_1 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r(".......BB......BB"),               #  2
    r("......BBD.....BBD"),               #  3
    r(".....BBBD....BBBD"),               #  4
    r("....BBBBD...BBBBD"),               #  5
    r("...BBBBBB..BBBBBB"),               #  6
    r("..BBBBBBBBBBBBBBBB"),              #  7
    r(".BBBBBBBBBBBBBBBBBB"),             #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r("BBBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r("BBKBBBBBBBBKBBBBBB"),              # 12 droopy brow
    r("BBWEEWWBBBWEEWWBBBB"),             # 13
    r("BBBWWBBBBBBWWBBBBB"),              # 14
    r("BBBBBBBBBBBBBBBBB"),               # 15
    r(".BBCCBBBBBBCCBBBD"),               # 16
    r("..BBKNNNNNKBBBBD"),                # 17
    r("...BBBBKWKKBBBBBD"),               # 18
    r(".......K...BBBBBD"),               # 19 drool extends down
    r(".....BBBBBBBD"),                   # 20
    r("......BBBBBBD"),                   # 21
    r(".....BBBBBBBBB"),                  # 22
    r("....BBBBBBBBBBB"),                 # 23
    r("....BBBLBBBBBBBB"),                # 24
    r("....BBBBBBBBBBB"),                 # 25
    r("....BBBBDBBBBBBD"),                # 26
    r("....BBBBD.BBBBD"),                 # 27
    r("....BBBD...BBBD"),                 # 28
    r("....PPPP..PPPPP"),                 # 29
    r("....PPPP..PPPPP"),                 # 30
    r("................................"),  # 31
]

# Sleeping frame 0 - eyes closed
sleep_0 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r(".......BB......BB"),               #  2
    r("......BBD.....BBD"),               #  3
    r(".....BBBD....BBBD"),               #  4
    r("....BBBBD...BBBBD"),               #  5
    r("...BBBBBB..BBBBBB"),               #  6
    r("..BBBBBBBBBBBBBBBB"),              #  7
    r(".BBBBBBBBBBBBBBBBBB"),             #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r("BBBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r("BBBKKBBBBBBBKKBBBB"),              # 12 closed eyes
    r("BBBKKBBBBBBBKKBBBB"),              # 13
    r("BBBBBBBBBBBBBBBBB"),               # 14
    r("BBBBBBBBBBBBBBBBB"),               # 15
    r(".BBCCBBBBBBCCBBBD"),               # 16
    r("..BBKNNNNNKBBBBD"),                # 17
    r("...BBBBKKKKBBBBBD"),               # 18 sleeping mouth
    r("....BBBBBBBBBD"),                  # 19
    r(".....BBBBBBBD"),                   # 20
    r("......BBBBBBD"),                   # 21
    r(".....BBBBBBBBB"),                  # 22
    r("....BBBBBBBBBBB"),                 # 23
    r("....BBBLBBBBBBBB"),                # 24
    r("....BBBBBBBBBBB"),                 # 25
    r("....BBBBDBBBBBBD"),                # 26
    r("....BBBBD.BBBBD"),                 # 27
    r("....BBBD...BBBD"),                 # 28
    r("....PPPP..PPPPP"),                 # 29
    r("....PPPP..PPPPP"),                 # 30
    r("................................"),  # 31
]

# Sleeping frame 1 - shifted
sleep_1 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r("........BB......BB"),              #  2
    r(".......BBD.....BBD"),              #  3
    r("......BBBD....BBBD"),              #  4
    r(".....BBBBD...BBBBD"),              #  5
    r("....BBBBBB..BBBBBB"),              #  6
    r("...BBBBBBBBBBBBBBBB"),             #  7
    r("..BBBBBBBBBBBBBBBBBB"),            #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r(".BBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r(".BBBKKBBBBBBBKKBBBB"),             # 12 closed eyes
    r(".BBBKKBBBBBBBKKBBBB"),             # 13
    r("..BBBBBBBBBBBBBBBBBB"),            # 14
    r("..BBBBBBBBBBBBBBBBBB"),            # 15
    r("..BBCCBBBBBBCCBBBD"),              # 16
    r("...BBKNNNNNKBBBBD"),               # 17
    r("....BBBBKKKKBBBBBD"),              # 18
    r(".....BBBBBBBBBD"),                 # 19
    r("......BBBBBBBD"),                  # 20
    r(".......BBBBBBD"),                  # 21
    r("......BBBBBBBBB"),                 # 22
    r(".....BBBBBBBBBBB"),                # 23
    r(".....BBBLBBBBBBBB"),               # 24
    r(".....BBBBBBBBBBB"),                # 25
    r(".....BBBBDBBBBBBD"),               # 26
    r(".....BBBBD.BBBBD"),                # 27
    r(".....BBBD...BBBD"),                # 28
    r(".....PPPP..PPPPP"),                # 29
    r(".....PPPP..PPPPP"),                # 30
    r("................................"),  # 31
]

# Talking frame 0 - mouth open wide
talk_0 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r(".......BB......BB"),               #  2
    r("......BBD.....BBD"),               #  3
    r(".....BBBD....BBBD"),               #  4
    r("....BBBBD...BBBBD"),               #  5
    r("...BBBBBB..BBBBBB"),               #  6
    r("..BBBBBBBBBBBBBBBB"),              #  7
    r(".BBBBBBBBBBBBBBBBBB"),             #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r("BBBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r("BBWEEWWBBBWEEWWBBBB"),             # 12
    r("BBWEEWWBBBWEEWWBBBB"),             # 13
    r("BBBWWBBBBBBWWBBBBB"),              # 14
    r("BBBKBBBBBBBKBBBBBB"),              # 15
    r(".BBCCBBBBBBCCBBBD"),               # 16
    r("..BBKNNNNNKBBBBD"),                # 17
    r("...BBKKKKKKBBBBBD"),               # 18 open mouth
    r("....BBKWWKKBBBBBD"),               # 19
    r(".....BBBBBBBBBD"),                 # 20
    r("......BBBBBBD"),                   # 21
    r(".....BBBBBBBBB"),                  # 22
    r("....BBBBBBBBBBB"),                 # 23
    r("....BBBLBBBBBBBB"),                # 24
    r("....BBBBBBBBBBB"),                 # 25
    r("....BBBBDBBBBBBD"),                # 26
    r("....BBBBD.BBBBD"),                 # 27
    r("....BBBD...BBBD"),                 # 28
    r("....PPPP..PPPPP"),                 # 29
    r("....PPPP..PPPPP"),                 # 30
    r("................................"),  # 31
]

# Talking frame 1 - mouth slightly closed
talk_1 = [
    r("................................"),  #  0
    r("................................"),  #  1
    r(".......BB......BB"),               #  2
    r("......BBD.....BBD"),               #  3
    r(".....BBBD....BBBD"),               #  4
    r("....BBBBD...BBBBD"),               #  5
    r("...BBBBBB..BBBBBB"),               #  6
    r("..BBBBBBBBBBBBBBBB"),              #  7
    r(".BBBBBBBBBBBBBBBBBB"),             #  8
    r(".BBBBBBBBBBBBBBBBBBB"),            #  9
    r("BBBLLBBBBBBBBBLBBBB"),             # 10
    r("BBBLLBBBBBBBBBLBBBB"),             # 11
    r("BBWEEWWBBBWEEWWBBBB"),             # 12
    r("BBWEEWWBBBWEEWWBBBB"),             # 13
    r("BBBWWBBBBBBWWBBBBB"),              # 14
    r("BBBKBBBBBBBKBBBBBB"),              # 15
    r(".BBCCBBBBBBCCBBBD"),               # 16
    r("..BBKNNNNNKBBBBD"),                # 17
    r("...BBKKKKKBBBBBD"),                # 18 smaller mouth
    r("....BBKWWKBBBBBD"),                # 19
    r(".....BBBBBBBBBD"),                 # 20
    r("......BBBBBBD"),                   # 21
    r(".....BBBBBBBBB"),                  # 22
    r("....BBBBBBBBBBB"),                 # 23
    r("....BBBLBBBBBBBB"),                # 24
    r("....BBBBBBBBBBB"),                 # 25
    r("....BBBBDBBBBBBD"),                # 26
    r("....BBBBD.BBBBD"),                 # 27
    r("....BBBD...BBBD"),                 # 28
    r("....PPPP..PPPPP"),                 # 29
    r("....PPPP..PPPPP"),                 # 30
    r("................................"),  # 31
]

# Validate all frames
all_frames = {
    "idle": [idle_0, idle_1, idle_2],
    "thinking": [idle_0, idle_1, idle_2],  # reuse idle
    "celebrating": [celeb_0, celeb_1],
    "hungry": [hungry_0, hungry_1],
    "sleeping": [sleep_0, sleep_1],
    "talking": [talk_0, talk_1],
}

errors = []
for state, frames in all_frames.items():
    for fi, frame in enumerate(frames):
        if len(frame) != 32:
            errors.append(f"{state} frame {fi}: {len(frame)} rows (need 32)")
        for ri, row in enumerate(frame):
            if len(row) != 32:
                errors.append(f"{state} frame {fi} row {ri}: len={len(row)} '{row}'")

if errors:
    print("VALIDATION ERRORS:")
    for e in errors:
        print(f"  {e}")
    raise SystemExit(1)
else:
    print("All frames validated: 15 frames x 32 rows x 32 chars")

# Generate the output file
def fmt_row(row, idx):
    return f'            "{row}",  # {idx:2d}'

def fmt_frame(frame, label):
    lines = [f'        # {label}']
    lines.append('        [')
    for i, row in enumerate(frame):
        lines.append(fmt_row(row, i))
    lines.append('        ],')
    return lines

output_lines = []
output_lines.append('"""Cat species pixel data - 32x32 cute pixel art cat"""')
output_lines.append('from render.pixel_data._base import make_palette')
output_lines.append('')
output_lines.append('# Species-specific extra palette keys')
output_lines.append('# I = inner ear pink, P = paw pad')
output_lines.append('_EXTRAS = {')
output_lines.append("    'I': (255, 180, 200),   # inner ear pink")
output_lines.append("    'P': (255, 160, 170),   # paw pad pink")
output_lines.append('}')
output_lines.append('')
output_lines.append('PALETTE = make_palette((80, 140, 220), extras=_EXTRAS)')
output_lines.append('')
output_lines.append('EYE_OFFSET = (12, 13)')
output_lines.append('HAT_OFFSET = (10, 0)')
output_lines.append('')
output_lines.append('FRAMES = {')

frame_labels = {
    "idle": [("neutral stance", idle_0), ("slight shift", idle_1), ("blink (K instead of E/W)", idle_2)],
    "thinking": [("reuse idle 0", idle_0), ("reuse idle 1", idle_1), ("reuse idle 2 (blink)", idle_2)],
    "celebrating": [("right paw raised", celeb_0), ("paw wave", celeb_1)],
    "hungry": [("sad droopy eyes", hungry_0), ("longer drool", hungry_1)],
    "sleeping": [("eyes closed", sleep_0), ("shifted pose", sleep_1)],
    "talking": [("mouth open wide", talk_0), ("mouth slightly closed", talk_1)],
}

for state, labels_frames in frame_labels.items():
    output_lines.append(f'    "{state}": [')
    for label, frame in labels_frames:
        output_lines.extend(fmt_frame(frame, label))
    output_lines.append('    ],')
    output_lines.append('')

# Remove trailing empty line before closing
if output_lines and output_lines[-1] == '':
    output_lines.pop()
output_lines.append('}')

result = '\n'.join(output_lines) + '\n'

with open('render/pixel_data/cat.py', 'w', encoding='utf-8') as f:
    f.write(result)

print("cat.py generated successfully!")
