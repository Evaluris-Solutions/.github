"""Original pixel sprites drawn for the Evaluris README banners.

The small full-body operator is a chibi take on the Evaluris Arena operator
look (dark suit, grey chest plate, glowing visor helmet). Each sprite is a
grid of characters; the palette maps characters to colours, '.' is empty.
"""
from svglib import ACCENT, SAND, TEXT, MUTED, OK, ALERT

OUT = "#060609"

# --- operator: 12 x 17 ---------------------------------------------------
OP_TOP = [
    "....kkkk....",
    "..kkhhhhkk..",
    ".khHHhhhhhk.",
    ".khvvvvvvhk.",
    ".kvVvvvvvvk.",
    ".khvvvvvvhk.",
    "..khhhhhhk..",
    ".kkSkkkkSkk.",
    "kSspppppPsSk",
    "kSspPPPPpsSk",
    "kSspppppPsSk",
    "kgkoooooookg",
    ".kksssssskk.",
]
OP_LEGS_A = [
    "..kssk.kssk.",
    ".kssk...kssk",
    ".kbbk...kbbk",
    "kbbbk...kbbk",
]
OP_LEGS_B = [
    "...kssssk...",
    "...ksskssk..",
    "...kbbkbbk..",
    "..kbbbkbbbk.",
]
OP_LEGS_STAND = [
    "..ksskksk...",
    "..kssk.kssk.",
    "..kbbk.kbbk.",
    ".kbbbk.kbbbk",
]


def op_palette(visor=ACCENT, trim=ACCENT, glint="#ffc79e"):
    return {
        "k": OUT, "h": "#2b2d36", "H": "#4a4d59", "v": visor, "V": glint,
        "S": "#3a3d48", "s": "#1b1c22", "p": "#a3a9b4", "P": "#6f7581",
        "o": trim, "g": "#26272e", "b": "#101116",
    }


def operator(frame="stand"):
    legs = {"a": OP_LEGS_A, "b": OP_LEGS_B, "stand": OP_LEGS_STAND}[frame]
    return OP_TOP + legs


# --- icons ----------------------------------------------------------------
SERVER = [
    "kkkkkkkkkkkk",
    "kddddddddddk",
    "kdLdddddmmdk",
    "kddddddddddk",
    "kkkkkkkkkkkk",
    "kddddddddddk",
    "kdLdddddmmdk",
    "kddddddddddk",
    "kkkkkkkkkkkk",
    "kddddddddddk",
    "kdLdddddmmdk",
    "kddddddddddk",
    "kkkkkkkkkkkk",
]


def server_palette(led):
    return {"k": "#2b2d36", "d": "#14151a", "L": led, "m": "#3a3d48"}


DOC = [
    "kkkkkkkk....",
    "kwwwwwwkk...",
    "kwwwwwwkwk..",
    "kwggggwkkkk.",
    "kwwwwwwwwwk.",
    "kwgggggggwk.",
    "kwwwwwwwwwk.",
    "kwgggggggwk.",
    "kwwwwwwwwwk.",
    "kwggggwwwwk.",
    "kwwwwwwwwwk.",
    "kkkkkkkkkkk.",
]
DOC_PAL = {"k": "#2b2d36", "w": TEXT, "g": MUTED}

ENVELOPE = [
    "kkkkkkkkkkkkkk",
    "kwwwwwwwwwwwwk",
    "kowwwwwwwwwwok",
    "kwoowwwwwwoowk",
    "kwwwoowwoowwwk",
    "kwwwwwoowwwwwk",
    "kwwwwwwwwwwwwk",
    "kwwwwwwwwwwwwk",
    "kkkkkkkkkkkkkk",
]
ENVELOPE_PAL = {"k": "#2b2d36", "w": TEXT, "o": ACCENT}

LOOKING_GLASS = [
    "...kkkkk....",
    "..koooook...",
    ".kowwwwwok..",
    ".kowwwwwok..",
    ".kowwwwwok..",
    ".kowwwwwok..",
    "..koooook...",
    "...kkkkkkk..",
    "........kkk.",
    ".........kkk",
    "..........kk",
]
LOOKING_GLASS_PAL = {"k": "#2b2d36", "o": ACCENT, "w": "#1c1e26"}

WRENCH = [
    "........kkk.",
    ".......kook.",
    "......koo...",
    "......koo.kk",
    ".....koooook",
    "....kooookk.",
    "...kook.kk..",
    "..kook......",
    ".kook.......",
    "kook........",
    "kok.........",
    ".k..........",
]
WRENCH_PAL = {"k": "#2b2d36", "o": ACCENT}

STAR = [
    ".....k.....",
    "....kok....",
    "....kok....",
    "kkkkoookkkk",
    ".koooooook.",
    "..koooook..",
    "..koooook..",
    ".kookkkook.",
    ".kok...kok.",
    ".kk.....kk.",
]
STAR_PAL = {"k": "#7a3a10", "o": ACCENT}

SHIELD = [
    "kkkkkkkkkk",
    "kooooooook",
    "kowwwwwwok",
    "kowwwwwwok",
    "kowwwwwwok",
    "kowwwwwwok",
    ".kowwwwok.",
    ".kowwwwok.",
    "..kowwok..",
    "...kook...",
    "....kk....",
]
SHIELD_PAL = {"k": "#0e3a28", "o": OK, "w": "#0f2a20"}

CHECK = [
    "......kk",
    ".....kk.",
    "kk..kk..",
    ".kkkk...",
    "..kk....",
]

CHIP = [
    "..k.k.k.k.k..",
    "..k.k.k.k.k..",
    "kkkkkkkkkkkkk",
    ".kdddddddddk.",
    "kkdooooooodkk",
    ".kdodddddodk.",
    "kkdodLLLdodkk",
    ".kdodddddodk.",
    "kkdooooooodkk",
    ".kdddddddddk.",
    "kkkkkkkkkkkkk",
    "..k.k.k.k.k..",
    "..k.k.k.k.k..",
]

FLAG = [
    "kk.......",
    "kooooooo.",
    "koooooo..",
    "kooooooo.",
    "kk.......",
    "kk.......",
    "kk.......",
    "kk.......",
]
FLAG_PAL = {"k": SAND, "o": ACCENT}

PIN = [
    "..kkkk..",
    ".koooook",
    "koowwook",
    "koowwook",
    ".koooook",
    "..kook..",
    "...kk...",
]
PIN_PAL = {"k": "#7a3a10", "o": ACCENT, "w": "#050509"}

ALERT_PAL = {"k": "#5a1414", "o": ALERT}
CHIP_PAL = {"k": "#2b2d36", "d": "#14151a", "o": ACCENT, "L": "#ffd2b0"}
