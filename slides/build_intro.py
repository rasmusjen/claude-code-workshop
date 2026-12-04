"""Build the workshop introduction deck (block 1) in Aarhus University colours.

Usage (from the repository root):
    pip install python-pptx
    python slides/build_intro.py            # writes slides/01-introduction.pptx

Fonts: AU Passata (AU's signature font). PowerPoint substitutes another font
on machines where it is not installed.
"""
import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

OUT = sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).with_name("01-introduction.pptx"))

# --- AU design identity -------------------------------------------------------
AU_BLUE = "003D73"
AU_DARK = "002546"
CYAN = "37A0CB"
CYAN_DARK = "003E5C"
TURQ = "00ABA4"
GREEN = "8BAD3F"
GOLD = "FABB00"
GOLD_DARK = "634B03"
ORANGE = "EE7F00"
GREY = "878787"
GREY_DARK = "4B4B4A"
INK = "1E2B38"
LIGHT = "EEF3F8"
LINE = "D5DDE5"
WHITE = "FFFFFF"
MID_BLUE = "1F6FA8"

FONT = "AU Passata"
FONT_LIGHT = "AU Passata Light"
MONO = "Consolas"
TOTAL = 12


def rgb(h):
    return RGBColor.from_string(h)


prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


# --- helpers -----------------------------------------------------------------
def box(s, x, y, w, h, fill=None, line=None, lw=1.0, shape=MSO_SHAPE.RECTANGLE, radius=None, dash=False):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.shadow.inherit = False
    if fill:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line)
        sh.line.width = Pt(lw)
        if dash:
            sh.line.dash_style = 4  # dash
    else:
        sh.line.fill.background()
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    sh.text_frame.text = ""
    return sh


def text(s, x, y, w, h, paras, anchor="top", align="left", margin=(0.0, 0.0, 0.0, 0.0), shape=None):
    """paras: list of paragraphs; each paragraph is a list of runs (str, style-dict)
    or a single (str, style) tuple, optionally a dict with 'runs', 'align', 'after', 'spacing'."""
    if shape is None:
        tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    else:
        tb = shape
    tf = tb.text_frame
    tf.word_wrap = True
    l, t, r, b = margin
    tf.margin_left, tf.margin_top, tf.margin_right, tf.margin_bottom = (Inches(l), Inches(t), Inches(r), Inches(b))
    tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE, "bottom": MSO_ANCHOR.BOTTOM}[anchor]
    first = True
    for p in paras:
        if isinstance(p, tuple):
            p = {"runs": [p]}
        elif isinstance(p, list):
            p = {"runs": p}
        para = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        para.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}[p.get("align", align)]
        if "after" in p:
            para.space_after = Pt(p["after"])
        if "before" in p:
            para.space_before = Pt(p["before"])
        if "spacing" in p:
            para.line_spacing = p["spacing"]
        for t_, st in p["runs"]:
            run = para.add_run()
            run.text = t_
            f = run.font
            f.name = st.get("font", FONT)
            f.size = Pt(st.get("size", 14))
            f.bold = st.get("bold", False)
            f.italic = st.get("italic", False)
            f.color.rgb = rgb(st.get("color", INK))
    return tb


def S(size=14, color=INK, bold=False, italic=False, font=FONT):
    return dict(size=size, color=color, bold=bold, italic=italic, font=font)


def arrow(s, x1, y1, x2, y2, color=GREY, w=1.5):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    tail = etree.SubElement(ln, qn("a:tailEnd"))
    tail.set("type", "triangle")
    tail.set("w", "med")
    tail.set("len", "med")
    return c


def notes(s, txt):
    s.notes_slide.notes_text_frame.text = txt


def chrome(kicker, title, n, tag=None):
    s = prs.slides.add_slide(BLANK)
    box(s, 0, 0, 13.333, 7.5, fill=WHITE)
    box(s, 0, 0, 0.18, 7.5, fill=AU_BLUE)  # brand edge
    text(s, 0.6, 0.42, 9, 0.3, [(kicker.upper(), S(11, CYAN, bold=True))])
    text(s, 0.6, 0.68, 12.1, 0.8, [(title, S(32, AU_BLUE, bold=True))])
    # footer
    box(s, 0.6, 6.98, 12.13, 0.012, fill=LINE)
    text(s, 0.6, 7.06, 9, 0.3, [[("AARHUS UNIVERSITY", S(9, AU_BLUE, bold=True)),
                                  ("   Department of Ecoscience  ·  Arctic Ecosystem Ecology", S(9, GREY))]])
    text(s, 10.73, 7.06, 2.0, 0.3, [(f"{n} / {TOTAL}", S(9, GREY))], align="right")
    if tag:
        pill(s, 10.53, 0.38, 2.2, 0.34, tag, fill=GOLD, color=AU_DARK, size=9.5, bold=True, align="center")
    return s


def pill(s, x, y, w, h, label, fill=WHITE, line=None, color=INK, size=13, bold=False, font=FONT, accent=None, align="left"):
    b = box(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
    pad = 0.18 if accent else 0.12
    if accent:
        box(s, x, y + 0.08, 0.07, h - 0.16, fill=accent)
    text(s, x + pad, y, w - pad - 0.08, h, [(label, S(size, color, bold=bold, font=font))], anchor="middle", align=align)
    return b


# =============================================================================
# 1. Title
# =============================================================================
s = prs.slides.add_slide(BLANK)
box(s, 0, 0, 13.333, 7.5, fill=AU_BLUE)
# decorative contour rings (Arctic contour-line feel), partly off-slide
cx, cy = 11.4, 3.9
for i, (r, col) in enumerate([(4.6, "0B4A82"), (3.8, "135690"), (3.0, "1C639E"), (2.2, CYAN), (1.4, "5DB4D8")]):
    box(s, cx - r, cy - r, 2 * r, 2 * r, line=col, lw=1.75 if i < 3 else 2.25, shape=MSO_SHAPE.OVAL)
box(s, cx - 0.35, cy - 0.35, 0.7, 0.7, fill=GOLD, shape=MSO_SHAPE.OVAL)
# terminal glyph inside the rings
text(s, cx - 1.2, cy + 0.55, 2.4, 0.6, [(">_ claude", S(20, WHITE, bold=True, font=MONO))], align="center")

text(s, 0.8, 0.6, 7, 0.4, [("AARHUS UNIVERSITY", S(14, WHITE, bold=True))])
text(s, 0.8, 0.92, 7, 0.4, [("Department of Ecoscience  ·  Section for Arctic Ecosystem Ecology", S(12, "B9D3E8"))])
box(s, 0.8, 2.25, 0.9, 0.06, fill=GOLD)
text(s, 0.8, 2.45, 7.6, 2.2, [
    {"runs": [("Claude Code CLI", S(48, WHITE, bold=True))], "after": 4},
    {"runs": [("From unstructured vibe coding to\nstructured project workflows", S(26, "DCEAF5", font=FONT_LIGHT))]},
])
text(s, 0.8, 5.2, 7.5, 0.9, [
    {"runs": [("Hands-on workshop  ·  2 hours  ·  bring your own project", S(15, WHITE))], "after": 4},
    {"runs": [("Block 1: Introduction", S(13, GOLD, bold=True))]},
])
notes(s, "Welcome. Two hours, guided tour: short presentation blocks, then hands-on work in your own terminal.\n"
         "Central question for today: how far can we get in 2 hours, on a project of your own choice?\n"
         "Block 1 is slides only (max 10 min). No typing yet.")

# =============================================================================
# 2. At a glance + schedule
# =============================================================================
s = chrome("Workshop at a glance", "Two hours, one project of your own", 2)
cards = [
    ("2 hours", "Six blocks, mostly hands-on work", AU_BLUE),
    ("10–15", "researchers, mostly new to Claude Code and the terminal", CYAN),
    ("Guided tour", "Short talks, then you work in your own terminal", TURQ),
    ("Your project", "How far can we get in two hours?", GOLD),
]
cw, gap, x0 = 2.88, 0.2, 0.6
for i, (big, small, col) in enumerate(cards):
    x = x0 + i * (cw + gap)
    box(s, x, 1.7, cw, 1.25, fill=LIGHT)
    box(s, x, 1.7, 0.08, 1.25, fill=col)
    text(s, x + 0.25, 1.78, cw - 0.35, 1.1, [
        {"runs": [(big, S(24, AU_BLUE, bold=True))], "after": 2},
        {"runs": [(small, S(11.5, GREY_DARK))]},
    ], anchor="middle")

text(s, 0.6, 3.22, 6, 0.3, [("SCHEDULE  ·  120 MIN", S(11, CYAN, bold=True))])
blocks = [
    (10, "Intro", "Slides", AU_BLUE, WHITE),
    (10, "Terminal", "Follow along", CYAN, WHITE),
    (10, "Workflow", "Talk + demo", TURQ, WHITE),
    (15, "Scaffold", "Follow along", GREEN, WHITE),
    (65, "Hands-on: your own project", "Individual work, facilitators circulate", GOLD, INK),
    (10, "Wrap-up", "Show and tell", ORANGE, WHITE),
]
scale = 12.13 / 120
x, t = 0.6, 0
for i, (m, name, mode, col, fg) in enumerate(blocks):
    w = m * scale
    box(s, x + 0.015, 3.72, w - 0.03, 1.0, fill=col)
    text(s, x + 0.1, 3.72, w - 0.15, 1.0, [
        {"runs": [(f"{i + 1}  ·  {m} min", S(9.5, fg))], "after": 1},
        {"runs": [(name, S(13 if m > 10 else 12, fg, bold=True))]},
    ], anchor="middle")
    text(s, x + 0.1, 4.8, w - 0.15, 0.5, [(mode, S(10, GREY_DARK))])
    text(s, x - 0.05, 5.28, 0.6, 0.25, [(f"{t // 60}:{t % 60:02d}", S(9, GREY))])
    x += w
    t += m
text(s, 12.25, 5.28, 0.6, 0.25, [("2:00", S(9, GREY))])
# you-are-here marker
tri = box(s, 0.6 + 5 * scale - 0.11, 3.48, 0.22, 0.18, fill=GOLD, shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
tri.rotation = 180
text(s, 0.6 + 5 * scale + 0.18, 3.43, 2, 0.28, [("you are here", S(10, GOLD_DARK, bold=True))])

box(s, 0.6, 5.75, 12.13, 1.0, fill=AU_BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
text(s, 0.95, 5.75, 11.5, 1.0, [
    {"runs": [("MAIN MESSAGE", S(10, GOLD, bold=True))], "after": 2},
    {"runs": [("Going from vibe coding to a structured workflow is a small step. "
               "It lets you plan clearly, move fast and build checks into the process.", S(16, WHITE))]},
], anchor="middle")
notes(s, "Schedule: Intro 10, Terminal 10, Workflow 10, Scaffold 15, Hands-on 65, Show and tell 10.\n"
         "Block 5 (hands-on) gets all the remaining time. If setup eats time, we shorten block 6, never block 5.")

# =============================================================================
# 3. What is Claude Code?
# =============================================================================
s = chrome("1.1  ·  What is Claude Code?", "An AI assistant that works on your files", 3)
text(s, 0.6, 1.75, 5.6, 1.6, [
    {"runs": [("Claude Code runs in your ", S(20, INK)), ("terminal", S(20, AU_BLUE, bold=True)),
              (" and works directly on the files in a ", S(20, INK)), ("folder", S(20, AU_BLUE, bold=True)), (".", S(20, INK))],
     "after": 10},
    {"runs": [("It does not only chat. It works on code, but equally on text, notes, data files and documents.",
               S(14, GREY_DARK))]},
])
# terminal strip example
box(s, 0.6, 3.65, 5.6, 2.35, fill=AU_DARK, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
for j, c in enumerate(["E2001A", GOLD, GREEN]):
    box(s, 0.8 + j * 0.22, 3.82, 0.12, 0.12, fill=c, shape=MSO_SHAPE.OVAL)
text(s, 0.8, 4.05, 5.25, 1.85, [
    {"runs": [("> ", S(12, GOLD, font=MONO, bold=True)),
              ("Which columns in flux_2024.csv have gaps?", S(12, WHITE, font=MONO))], "after": 8},
    {"runs": [("● ", S(12, TURQ, font=MONO)), ("Read(data/raw/flux_2024.csv)", S(12, "9FC6E3", font=MONO))], "after": 6},
    {"runs": [("  NEE, LE and Tair have gaps; the longest is", S(12, "C9D8E6", font=MONO))]},
    {"runs": [("  6 days in March (sensor maintenance?)", S(12, "C9D8E6", font=MONO))], "after": 6},
    {"runs": [("● ", S(12, TURQ, font=MONO)), ("Bash(Rscript scripts/plot_gaps.R)", S(12, "9FC6E3", font=MONO))], "after": 3},
    {"runs": [("  Saved figures/gaps_2024.png", S(12, "C9D8E6", font=MONO))]},
])

caps = [
    ("Reads files", "Opens your scripts, data, notes and PDFs to understand the project.", "read"),
    ("Writes and edits", "Creates new files and changes existing ones. Risky actions are checked first.", "edit"),
    ("Runs commands", "Runs R, Python and other tools, reads the output and reacts to it.", "run"),
]
for i, (t_, d, kind) in enumerate(caps):
    y = 1.75 + i * 1.42
    box(s, 6.75, y, 5.98, 1.25, fill=LIGHT, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    ix, iy = 6.95, y + 0.19
    box(s, ix, iy, 0.87, 0.87, fill=AU_BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
    if kind in ("read", "edit"):
        box(s, ix + 0.24, iy + 0.16, 0.4, 0.52, fill=WHITE, shape=MSO_SHAPE.FOLDED_CORNER)
        for k in range(3):
            box(s, ix + 0.31, iy + 0.3 + k * 0.1, 0.24 - (0.08 if k == 2 else 0), 0.035, fill=AU_BLUE)
        if kind == "edit":
            p = box(s, ix + 0.47, iy + 0.34, 0.11, 0.42, fill=GOLD)
            p.rotation = 35
    else:
        text(s, ix, iy, 0.87, 0.87, [(">_", S(22, WHITE, bold=True, font=MONO))], anchor="middle", align="center")
    text(s, 8.05, y, 4.5, 1.25, [
        {"runs": [(t_, S(17, AU_BLUE, bold=True))], "after": 3},
        {"runs": [(d, S(12.5, GREY_DARK))]},
    ], anchor="middle")

text(s, 0.6, 6.25, 1.3, 0.42, [("Works on", S(12, GREY, bold=True))], anchor="middle")
chips = ["R and Python scripts", "Sensor and flux data", "Field notes", "Manuscripts", "Metadata and docs"]
x = 1.75
for c in chips:
    w = 0.32 + len(c) * 0.095
    pill(s, x, 6.25, w, 0.42, c, fill=WHITE, line=CYAN, color=CYAN_DARK, size=11.5, align="center")
    x += w + 0.15
notes(s, "1.1 (2 min). An AI assistant in the terminal that works directly on the files in a folder.\n"
         "It reads files, writes and edits files, and runs commands. Not only chat.\n"
         "In auto mode (the start mode) routine steps run without asking; a safety check stops risky actions.\n"
         "Works on code, but equally on text, notes, data and documents.")

# =============================================================================
# 4. Context in, context out
# =============================================================================
s = chrome("1.2  ·  How it works", "Context in, context out", 4)
ins = [("Your instructions", AU_BLUE), ("The conversation so far", CYAN), ("Files it has read", TURQ),
       ("Output of commands it ran", GREEN), ("Standing instructions (CLAUDE.md)", GOLD)]
outs = [("Text answers", AU_BLUE), ("Edits to files", TURQ), ("Commands to run", GREEN)]
text(s, 0.6, 1.6, 3.2, 0.3, [("CONTEXT IN", S(11, CYAN, bold=True))])
text(s, 9.73, 1.6, 3.0, 0.3, [("CONTEXT OUT", S(11, CYAN, bold=True))])
BX, BY, BW, BH = 4.5, 1.95, 4.33, 3.45
for i, (lab, col) in enumerate(ins):
    y = 2.0 + i * 0.68
    pill(s, 0.6, y, 3.2, 0.55, lab, fill=LIGHT, accent=col, size=12.5)
    arrow(s, 3.85, y + 0.275, BX - 0.04, y + 0.275, color="9AA8B5")
for i, (lab, col) in enumerate(outs):
    y = 2.55 + i * 0.8
    arrow(s, BX + BW + 0.04, y + 0.275, 9.68, y + 0.275, color="9AA8B5")
    pill(s, 9.73, y, 3.0, 0.55, lab, fill=LIGHT, accent=col, size=12.5)

box(s, BX, BY, BW, BH, fill=AU_BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
text(s, BX + 0.3, BY + 0.25, BW - 0.6, 0.9, [
    {"runs": [("Context window", S(24, WHITE, bold=True))], "after": 2},
    {"runs": [("Everything Claude can see right now", S(12.5, "B9D3E8"))]},
])
# fill gauges: focused vs full and cluttered
gx, gw, gh = BX + 0.3, BW - 0.6, 0.42
def gauge(gy, segs, label, note):
    text(s, gx, gy - 0.32, gw, 0.3, [[(label, S(11.5, WHITE, bold=True)), (note, S(10.5, "9FC6E3"))]])
    box(s, gx, gy, gw, gh, fill=AU_DARK)
    xx = gx
    for frac, col in segs:
        box(s, xx, gy, gw * frac, gh, fill=col, line=AU_BLUE, lw=0.75)
        xx += gw * frac
    box(s, gx, gy, gw, gh, line="9FC6E3", lw=1.25)
    return xx
xx = gauge(BY + 1.5, [(0.08, CYAN), (0.18, TURQ), (0.06, GREEN), (0.06, GOLD)], "Focused", "   only what this task needs")
text(s, xx + 0.05, BY + 1.5, gx + gw - xx - 0.1, gh, [("room to work", S(10, "9FC6E3"))], anchor="middle", align="center")
import random
random.seed(3)
pal = [CYAN, TURQ, GREEN, GOLD, "7FB3DA", "5DB4D8"]
segs = [(1 / 26, pal[random.randrange(len(pal))]) for _ in range(26)]
gauge(BY + 2.3, segs, "Full and cluttered", "   old chat, stray files, long logs")
text(s, BX + 0.3, BY + 2.85, BW - 0.6, 0.5, [
    {"runs": [("Finite. ", S(13, GOLD, bold=True)),
              ("Quality drops when it is full or cluttered.", S(13, WHITE))]},
], anchor="middle")

box(s, 0.6, 5.75, 12.13, 0.95, fill=LIGHT)
box(s, 0.6, 5.75, 0.08, 0.95, fill=GOLD)
text(s, 0.95, 5.75, 11.6, 0.95, [
    {"runs": [("The core skill: give Claude ", S(20, AU_BLUE, bold=True)),
              ("the right context, at the right time.", S(20, AU_BLUE, bold=True))], "after": 1},
    {"runs": [("Most of what you learn today is a way of doing exactly that.", S(12.5, GREY_DARK))]},
], anchor="middle")
notes(s, "1.2 (2 min). Context in: instructions, conversation, files read, command output, standing instructions like CLAUDE.md.\n"
         "Context out: text, file edits, commands.\n"
         "The window is finite; quality drops when it is full or cluttered. Core skill: right context, right time.")

# =============================================================================
# 5. Terminal + working directory
# =============================================================================
s = chrome("1.3  ·  What is the terminal?", "A text window where you type instead of click", 5)
TX, TY, TW, TH = 0.6, 1.7, 6.75, 3.3
box(s, TX, TY, TW, TH, fill=AU_DARK, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
box(s, TX, TY, TW, 0.42, fill="0C3A63", shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.25)
box(s, TX, TY + 0.25, TW, 0.17, fill="0C3A63")
for j, c in enumerate(["E2001A", GOLD, GREEN]):
    box(s, TX + 0.2 + j * 0.22, TY + 0.15, 0.12, 0.12, fill=c, shape=MSO_SHAPE.OVAL)
text(s, TX + 1.0, TY, TW - 2, 0.42, [("Terminal (PowerShell on Windows)", S(10, "9FC6E3"))], anchor="middle")
M = 12.5
text(s, TX + 0.25, TY + 0.6, TW - 0.4, TH - 0.7, [
    {"runs": [("PS C:\\Users\\you> ", S(M, "7FB3DA", font=MONO)), ("cd Documents\\fieldwork-2024", S(M, WHITE, font=MONO, bold=True))], "after": 6},
    {"runs": [("PS C:\\Users\\you\\Documents\\fieldwork-2024> ", S(M, "7FB3DA", font=MONO)), ("claude", S(M, WHITE, font=MONO, bold=True))], "after": 14},
    {"runs": [("* Welcome to Claude Code", S(M, GOLD, font=MONO))], "after": 2},
    {"runs": [("  cwd: C:\\Users\\you\\Documents\\fieldwork-2024", S(M, "8FA9C2", font=MONO))], "after": 14},
    {"runs": [("> ", S(M, GOLD, font=MONO, bold=True)), ("What can you see in this folder?", S(M, WHITE, font=MONO))], "after": 6},
    {"runs": [("● ", S(M, TURQ, font=MONO)), ("Three folders: data/, scripts/, notes/", S(M, "C9D8E6", font=MONO))]},
])
text(s, 0.6, 5.25, 6.75, 0.9, [
    {"runs": [("cd", S(12, AU_BLUE, bold=True, font=MONO)), ("  =  change directory: move into a folder", S(12, GREY_DARK))], "after": 3},
    {"runs": [("claude", S(12, AU_BLUE, bold=True, font=MONO)), ("  =  start Claude Code in the folder you are in", S(12, GREY_DARK))]},
])

# folder tree
RX = 7.85
text(s, RX, 1.65, 4.9, 0.4, [("The working directory", S(17, AU_BLUE, bold=True))])
rows = [("Documents", 0, False), ("photos-2023", 1, False), ("fieldwork-2024", 1, True),
        ("data", 2, True), ("scripts", 2, True), ("notes", 2, True), ("other-project", 1, False)]
RY, RH = 2.2, 0.4
hy0 = RY + 2 * RH - 0.05
box(s, RX + 0.2, hy0, 4.0, 4 * RH + 0.1, fill="E6F2F9", line=CYAN, lw=1.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, dash=True)
for i, (name, lvl, inside) in enumerate(rows):
    y = RY + i * RH
    x = RX + 0.1 + lvl * 0.45
    col = AU_BLUE if inside else "B4BEC8"
    # folder icon: tab + body
    box(s, x, y + 0.1, 0.14, 0.06, fill=col)
    box(s, x, y + 0.14, 0.3, 0.2, fill=col)
    bold = name == "fieldwork-2024"
    text(s, x + 0.4, y, 3, RH, [(name, S(13, INK if inside else "9AA6B2", bold=bold, font=MONO))], anchor="middle")
text(s, RX + 2.6, hy0 + 0.02, 1.55, 0.36, [("Claude sees this", S(10.5, CYAN_DARK, bold=True))], anchor="middle", align="right")
text(s, RX, 5.2, 4.9, 1.6, [
    {"runs": [("The folder you are \u201cin\u201d is your ", S(13, INK)), ("working directory", S(13, AU_BLUE, bold=True)), (".", S(13, INK))], "after": 6},
    {"runs": [("Claude only sees that folder.", S(13, INK, bold=True)), (" The terminal gives it direct access to your files and tools, on any machine.", S(13, GREY_DARK))], "after": 6},
    {"runs": [("You try this yourself in block 2.", S(12, CYAN_DARK, italic=True))]},
])
notes(s, "1.3 (1 min). The terminal is a text window where you type commands instead of clicking.\n"
         "Claude Code lives there because it gives direct, scriptable access to your files and tools, on any machine.\n"
         "The working directory is the folder you are 'in'. Claude only sees that folder. Hands-on follows in block 2.")

# =============================================================================
# 6. Why the CLI for projects
# =============================================================================
s = chrome("1.4  ·  Why use the Claude Code CLI for projects?", "One way of working, whatever the project", 6)
tiles = [
    ("Code", "Scripts and analysis in R and Python", AU_BLUE),
    ("Data", "Organise, document and version datasets", TURQ),
    ("Writing", "Literature, notes and manuscripts", CYAN),
    ("Project management", "Plans, notes and documentation", GREEN),
]
tw, th = 2.95, 1.72
for i, (t_, d, col) in enumerate(tiles):
    x = 0.6 + (i % 2) * (tw + 0.2)
    y = 1.75 + (i // 2) * (th + 0.2)
    box(s, x, y, tw, th, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    lpad = 0.6 if i % 2 else 0.25
    text(s, x + lpad, y + 0.2, tw - lpad - (0.6 if i % 2 == 0 else 0.2), th - 0.35, [
        {"runs": [(t_, S(19, WHITE, bold=True))], "after": 4},
        {"runs": [(d, S(12.5, WHITE))]},
    ], anchor="bottom")
# centre badge
bx, by = 0.6 + tw + 0.1 - 0.55, 1.75 + th + 0.1 - 0.55
box(s, bx, by, 1.1, 1.1, fill=WHITE, line=AU_BLUE, lw=2.5, shape=MSO_SHAPE.OVAL)
text(s, bx, by, 1.1, 1.1, [("One\nworkflow", S(11.5, AU_BLUE, bold=True))], anchor="middle", align="center")

princ = [
    ("Plan now, execute later", "Write a clear plan first. Then carry it out in separate, small steps."),
    ("Dose the context", "Slash commands, linked documents and instruction files give each phase only what it needs. "
                         "Context engineering in practice."),
    ("Checks built in", "Tests, quality control and review are part of the loop, not an afterthought."),
]
for i, (t_, d) in enumerate(princ):
    y = 1.75 + i * 1.25
    box(s, 7.15, y + 0.08, 0.72, 0.72, fill=GOLD, shape=MSO_SHAPE.OVAL)
    text(s, 7.15, y + 0.08, 0.72, 0.72, [(str(i + 1), S(22, AU_DARK, bold=True))], anchor="middle", align="center")
    text(s, 8.1, y, 4.63, 1.15, [
        {"runs": [(t_, S(18, AU_BLUE, bold=True))], "after": 3},
        {"runs": [(d, S(12.5, GREY_DARK))]},
    ])
    if i < 2:
        box(s, 8.1, y + 1.14, 4.63, 0.012, fill=LINE)
text(s, 0.6, 5.95, 12.13, 0.7, [("Same tool, same habits, whether you are cleaning flux data or drafting a methods section.",
                                  S(16, AU_BLUE, italic=True))], anchor="middle")
notes(s, "1.4 (2 min). One way of working across project types: code, project management, data, writing.\n"
         "Plan now, execute later. Dose the context (slash commands, linked docs, instruction files). Checks built in.")

# =============================================================================
# 7. Vocabulary
# =============================================================================
s = chrome("1.5  ·  Vocabulary", "Five phrases you will hear today", 7)
steps = [
    ("Vibe coding", "Describe what you want loosely and accept what comes back, with little structure or checking.",
     "\u201cMake me a plot of the flux data\u201d, and hope.", CYAN, 0.75),
    ("Prompt engineering", "Write one instruction carefully so the answer is better.",
     "Name variables, units, plot type and output format in one message.", MID_BLUE, 1.15),
    ("Context engineering", "Design everything Claude sees: instructions, files, plans, tools, and what is left out.",
     "A CLAUDE.md that describes your site, variables and conventions.", AU_BLUE, 1.55),
]
base = 3.55
sw = 2.2
for i, (t_, m, ex, col, h) in enumerate(steps):
    x = 0.6 + i * (sw + 0.2)
    box(s, x, base - h, sw, h, fill=col)
    text(s, x + 0.15, base - h + 0.08, sw - 0.25, 0.6, [(t_, S(14.5, WHITE, bold=True))])
    text(s, x, base + 0.15, sw, 1.2, [(m, S(12, INK))])
    text(s, x, base + 1.35, sw, 0.8, [[("e.g. ", S(11, GREY, bold=True)), (ex, S(11, GREY_DARK, italic=True))]])
box(s, 0.6, base, 7.0, 0.025, fill=GREY)
arrow(s, 0.75, 2.45, 4.9, 1.75, color=GOLD, w=2.25)
text(s, 0.6, 1.62, 4.4, 0.35, [("more structure, better results", S(11, GOLD_DARK, bold=True))])

HX, HY, HW, HH = 8.0, 1.65, 4.73, 4.2
box(s, HX, HY, HW, HH, fill="F4F7FA", line=AU_BLUE, lw=2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
text(s, HX + 0.25, HY + 0.12, HW - 0.4, 0.75, [
    {"runs": [("Agent harness", S(15, AU_BLUE, bold=True))], "after": 1},
    {"runs": [("The software around the model: tools, permissions, memory and the loop. Claude Code is a harness.",
               S(10.5, GREY_DARK))]},
])
cx, cy, r = HX + HW / 2, HY + 2.35, 1.15
box(s, cx - r, cy - r, 2 * r, 2 * r, line=CYAN, lw=2, shape=MSO_SHAPE.OVAL, dash=True)
box(s, cx - 0.43, cy - 0.43, 0.86, 0.86, fill=AU_BLUE, shape=MSO_SHAPE.OVAL)
text(s, cx - 0.43, cy - 0.43, 0.86, 0.86, [
    {"runs": [("Agent", S(13, WHITE, bold=True))]},
    {"runs": [("\u21bb", S(14, GOLD, bold=True, font="Segoe UI Symbol"))]},
], anchor="middle", align="center")
import math
for ang, lab in [(-90, "Decide a step"), (30, "Use a tool"), (150, "Look at result")]:
    px = cx + r * math.cos(math.radians(ang))
    py = cy + r * math.sin(math.radians(ang))
    pill(s, px - 0.68, py - 0.2, 1.36, 0.4, lab, fill=WHITE, line=CYAN, color=CYAN_DARK, size=10, bold=True, align="center")
text(s, HX + 0.25, HY + 3.62, HW - 0.4, 0.5, [[("e.g. ", S(10.5, GREY, bold=True)),
                                               ("reads your data, runs a script, sees an error, fixes it", S(10.5, GREY_DARK, italic=True))]],
     align="center")

box(s, 0.6, 6.08, 12.13, 0.72, fill=AU_BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
text(s, 0.9, 6.08, 11.6, 0.72, [[("Most people start at vibe coding, and that is fine. ", S(15, WHITE)),
                                  ("Today is about not getting stuck there.", S(15, GOLD, bold=True))]], anchor="middle")
notes(s, "1.5 (3 min). Vibe coding, prompt engineering, context engineering: increasing structure.\n"
         "Agent: an AI that works in a loop (decide a step, use a tool, look at the result, continue).\n"
         "Agent harness: the software around the model that provides tools, permissions, memory and the loop. Claude Code is a harness.\n"
         "Message to land: going from vibe coding to a structured workflow is a small move.")

# =============================================================================
# 8. Workflow preview
# =============================================================================
s = chrome("Coming up in block 3", "The workflow in a nutshell", 8)
chev = [
    ("Folder + template", "Make a project folder and download WORKFLOW.md."),
    ("Scaffold", "One prompt: Claude builds CLAUDE.md, plan and progress files, folders, six commands and helper agents."),
    ("Plan", "/model opusplan, then plan mode: Claude interviews you and writes small phases with visible done checks."),
    ("Build, phase by phase", "Each phase starts from a fresh session and ends with a check."),
]
colors = [CYAN, TURQ, MID_BLUE, AU_BLUE]
cw = 3.15
for i, (t_, d) in enumerate(chev):
    x = 0.6 + i * (cw - 0.15)
    shp = MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON
    c = box(s, x, 1.7, cw, 0.85, fill=colors[i], shape=shp)
    c.adjustments[0] = 0.32
    text(s, x + (0.3 if i == 0 else 0.45), 1.7, cw - 0.8, 0.85, [[(f"{i + 1}  ", S(18, GOLD, bold=True)), (t_, S(14, WHITE, bold=True))]],
         anchor="middle")
    text(s, x + (0.05 if i == 0 else 0.3), 2.7, cw - 0.55, 1.0, [(d, S(11.5, GREY_DARK))])

text(s, 0.6, 3.85, 8, 0.3, [("THE BUILD LOOP  ·  STEP 4", S(11, CYAN, bold=True))])
loop = [("/clear", "Fresh session"), ("/continue", "Reads plan + progress"), ("go ahead", "Claude builds the phase"),
        ("/finish-phase", "Review, evidence, log")]
pw, pg = 2.2, 0.55
for i, (cmd, sub) in enumerate(loop):
    x = 0.6 + i * (pw + pg)
    pill(s, x, 4.25, pw, 0.6, cmd, fill=AU_DARK, color=WHITE, size=14, bold=True, font=MONO, align="center")
    text(s, x, 4.92, pw, 0.35, [(sub, S(10.5, GREY_DARK))], align="center")
    if i < 3:
        arrow(s, x + pw + 0.06, 4.55, x + pw + pg - 0.06, 4.55, color=GOLD, w=2.25)
lx = 0.6 + 4 * (pw + pg) - pg
arrow(s, lx + 0.06, 4.55, lx + 0.5, 4.55, color=GOLD, w=2.25)
text(s, lx + 0.55, 4.25, 1.5, 0.6, [[("\u21bb ", S(16, GOLD_DARK, bold=True, font="Segoe UI Symbol")), ("repeat", S(14, GOLD_DARK, bold=True))]],
     anchor="middle")

box(s, 0.6, 5.6, 12.13, 1.15, fill=LIGHT)
box(s, 0.6, 5.6, 0.08, 1.15, fill=GOLD)
text(s, 0.95, 5.6, 6.2, 1.15, [
    {"runs": [("The chat is forgotten. Files are not.", S(22, AU_BLUE, bold=True))], "after": 2},
    {"runs": [("The plan and the progress live in files, so every phase can start fresh.", S(12.5, GREY_DARK))]},
], anchor="middle")
fx = 7.45
for f in ["CLAUDE.md", "docs/PLAN.md", "docs/PROGRESS.md"]:
    w = 0.3 + len(f) * 0.095
    pill(s, fx, 5.98, w, 0.42, f, fill=WHITE, line=AU_BLUE, color=AU_BLUE, size=11.5, bold=True, font=MONO, align="center")
    fx += w + 0.15
notes(s, "Preview only; block 3 shows it in more detail and blocks 4-5 use it.\n"
         "Four steps: folder + template, scaffold, plan, build one phase at a time.\n"
         "Build loop: /clear, /continue, 'go ahead', /finish-phase, repeat. /finish-phase also runs the reviewer and specialist helpers.\n"
         "Point to land: the chat is forgotten, files are not. Next: block 2, open your terminal.")


# =============================================================================
# TOOLBOX (shown at the first hands-on check-in, block 5)
# =============================================================================
TAG = "TOOLBOX  ·  BLOCK 5"
MODEL_COL = {"Opus": AU_BLUE, "Sonnet": TURQ, "Haiku": GREEN}

# 9. Model and effort ----------------------------------------------------------
s = chrome("Toolbox  ·  Model and effort", "Pick the model and effort for the task", 9, tag=TAG)
pill(s, 0.6, 1.7, 5.8, 0.66, "", fill=AU_DARK)
text(s, 0.85, 1.7, 5.4, 0.66, [[("/model opusplan", S(17, WHITE, bold=True, font=MONO)),
                                 ("    one setting, two models", S(11.5, "9FC6E3"))]], anchor="middle")
cards9 = [
    (0.6, "PLAN MODE", "Opus", "/effort high", "Think long, decide well", AU_BLUE),
    (3.6, "BUILD PHASES", "Sonnet", "/effort medium", "Fast, and saves your limit", TURQ),
]
for x, k, m, e, d, col in cards9:
    arrow(s, x + 1.4, 2.4, x + 1.4, 2.7, color=GOLD, w=2.25)
    box(s, x, 2.75, 2.8, 1.85, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    text(s, x + 0.25, 2.85, 2.4, 1.7, [
        {"runs": [(k, S(10, GOLD, bold=True))], "after": 2},
        {"runs": [(m, S(26, WHITE, bold=True))], "after": 2},
        {"runs": [(e, S(12.5, WHITE, font=MONO, bold=True))], "after": 4},
        {"runs": [(d, S(11.5, "DCEAF5"))]},
    ], anchor="middle")
box(s, 0.6, 4.8, 5.8, 0.75, fill=LIGHT)
box(s, 0.6, 4.8, 0.07, 0.75, fill=GOLD)
text(s, 0.85, 4.8, 5.45, 0.75, [[("Helpers pick their own model: ", S(12, AU_BLUE, bold=True)),
                                  ("reviewer on Opus, the others on Sonnet.", S(12, GREY_DARK))]], anchor="middle")

rows9 = [("Plan and interview", "Opus", "high"), ("Build a phase", "Sonnet", "medium"),
         ("Hard bug, tricky statistics", "Opus", "ultrathink"), ("Manuscript or methods text", "Opus", "medium"),
         ("Review", "Opus", "high"), ("Literature lookup", "Sonnet", "medium"),
         ("Rename, reformat, summarise", "Haiku", "low")]
TX0 = 6.95
text(s, TX0, 1.7, 3.0, 0.3, [("TASK", S(10, CYAN, bold=True))])
text(s, TX0 + 3.3, 1.7, 1.2, 0.3, [("MODEL", S(10, CYAN, bold=True))])
text(s, TX0 + 4.55, 1.7, 1.3, 0.3, [("EFFORT", S(10, CYAN, bold=True))])
for i, (t_, m, e) in enumerate(rows9):
    y = 2.05 + i * 0.5
    box(s, TX0, y + 0.49, 5.78, 0.01, fill=LINE)
    text(s, TX0, y, 3.25, 0.5, [(t_, S(12.5, INK))], anchor="middle")
    pill(s, TX0 + 3.3, y + 0.1, 1.05, 0.32, m, fill=MODEL_COL[m], color=WHITE, size=10.5, bold=True, align="center")
    text(s, TX0 + 4.55, y, 1.3, 0.5, [(e, S(11.5, AU_BLUE, font=MONO, bold=True))], anchor="middle")

chips9 = [("/model", "pick model + effort"), ("Alt+P", "Option+P on a Mac"), ("/effort high", "or low, medium, xhigh"),
          ("ultrathink", "in one message"), ("/model sonnet", "hit the Opus limit?")]
cw9 = (12.13 - 4 * 0.15) / 5
for i, (c, d) in enumerate(chips9):
    x = 0.6 + i * (cw9 + 0.15)
    box(s, x, 5.95, cw9, 0.8, fill=LIGHT, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    text(s, x, 5.95, cw9, 0.8, [{"runs": [(c, S(13, AU_BLUE, bold=True, font=MONO))], "align": "center", "after": 1},
                                 {"runs": [(d, S(10, GREY_DARK))], "align": "center"}], anchor="middle")
notes(s, "Toolbox talk, 5 min at the first check-in (after planning, before building). About 1.5 min for this slide.\n"
         "opusplan: Opus while in plan mode, Sonnet while building. Effort: high for planning, medium for building.\n"
         "Hard problem: write 'ultrathink' in the message. Opus limit hit: /model sonnet. Don't use /fast (costs extra credits).")

# 10. Modes --------------------------------------------------------------------
s = chrome("Toolbox  ·  Modes", "Shift+Tab switches the mode", 10, tag=TAG)
modes = [("auto", "Routine steps run. A safety check stops risky actions.", AU_BLUE, WHITE, "start mode"),
         ("manual", "Asks before every edit and command.", CYAN, WHITE, None),
         ("accept edits", "Edits without asking, asks before commands.", GREEN, WHITE, None),
         ("plan", "Reads and asks. Cannot change files.", GOLD, AU_DARK, None)]
mw, mg = 2.6, 0.57
for i, (name, d, col, fg, tagtxt) in enumerate(modes):
    x = 0.6 + i * (mw + mg)
    box(s, x, 1.95, mw, 1.55, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    text(s, x + 0.2, 1.95, mw - 0.35, 1.55, [
        {"runs": [(name, S(19, fg, bold=True))], "after": 3},
        {"runs": [(d, S(11.5, fg))]},
    ], anchor="middle")
    if tagtxt:
        pill(s, x + 0.2, 1.75, 1.15, 0.3, tagtxt, fill=GOLD, color=AU_DARK, size=9, bold=True, align="center")
    if i < 3:
        arrow(s, x + mw + 0.06, 2.72, x + mw + mg - 0.06, 2.72, color=GREY_DARK, w=1.75)
# return arrow under the row: plan -> auto
xr_end = 0.6 + 3 * (mw + mg) + mw / 2
xr_start = 0.6 + mw / 2
for (x1, y1, x2, y2, last) in [(xr_end, 3.52, xr_end, 3.85, False), (xr_end, 3.85, xr_start, 3.85, False),
                               (xr_start, 3.85, xr_start, 3.55, True)]:
    if last:
        arrow(s, x1, y1, x2, y2, color=GREY_DARK, w=1.75)
    else:
        c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        c.line.color.rgb = rgb(GREY_DARK)
        c.line.width = Pt(1.75)
text(s, 3.67, 3.9, 6.0, 0.35, [("Shift+Tab  ·  Windows: Alt+M if Shift+Tab does nothing", S(10.5, GREY_DARK))], align="center")

uses = [("Building phases", "auto", "The normal mode. Watch what Claude does, and press Esc if it heads the wrong way. Auto is no guarantee.", AU_BLUE),
        ("Planning", "plan", "Claude reads your files and interviews you, but cannot change anything until you approve the plan.", GOLD),
        ("Want to approve every step?", "manual", "Use it for a sensitive step, for example anything that touches shared data.", CYAN)]
uw = (12.13 - 2 * 0.25) / 3
for i, (t_, m, d, col) in enumerate(uses):
    x = 0.6 + i * (uw + 0.25)
    box(s, x, 4.5, uw, 1.95, fill=LIGHT)
    box(s, x, 4.5, uw, 0.07, fill=col)
    text(s, x + 0.25, 4.7, uw - 0.45, 1.9, [
        {"runs": [(t_, S(15, AU_BLUE, bold=True))], "after": 2},
        {"runs": [("use ", S(12, GREY_DARK)), (m, S(12, AU_BLUE, bold=True, font=MONO))], "after": 6},
        {"runs": [(d, S(12, GREY_DARK))]},
    ])
notes(s, "About 1 min. Team/Enterprise sessions start in auto mode: routine steps run without asking, a classifier blocks risky actions.\n"
         "Shift+Tab cycles auto, manual, accept edits, plan. Plan mode for planning; auto for building. Esc stops Claude at any time.")

# 11. Helpers: skills and subagents ---------------------------------------------
s = chrome("Toolbox  ·  Skills and subagents", "Helpers built into your project", 11, tag=TAG)
C1, C2, C3 = 0.6, 3.75, 8.35
W1, W2, W3 = 2.35, 3.85, 4.38
text(s, C1, 1.6, W1, 0.3, [("YOU TYPE  ·  skill", S(10, CYAN, bold=True))])
text(s, C2, 1.6, W2, 0.3, [("HELPER  ·  subagent, fresh context", S(10, CYAN, bold=True))])
text(s, C3, 1.6, W3, 0.3, [("REPORTS BACK", S(10, CYAN, bold=True))])
agents = [("reviewer", "Opus", "Problems and suggestions for the phase"),
          ("specialist", "Sonnet", "Data QC, script test or claim check"),
          ("researcher", "Sonnet", "Summary with checked sources, saved in docs/research/"),
          ("citation-checker", "Sonnet", "Are references real? DOI, version, retractions"),
          ("docs-writer", "Sonnet", "README, metadata or a methods paragraph")]
skills = ["/review", "/finish-phase", "/research", "/check-sources", "/write-docs"]
RH, R0, GAP = 0.56, 1.98, 0.16
for i, ((a, m, out), sk) in enumerate(zip(agents, skills)):
    y = R0 + i * (RH + GAP)
    cy = y + RH / 2
    pill(s, C1, y, W1, RH, sk, fill=AU_DARK, color=WHITE, size=13, bold=True, font=MONO, align="center")
    box(s, C2, y, W2, RH, fill=WHITE, line=AU_BLUE, lw=1.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
    text(s, C2 + 0.2, y, 2.3, RH, [(a, S(14, AU_BLUE, bold=True, font=MONO))], anchor="middle")
    pill(s, C2 + W2 - 1.2, y + 0.17, 1.02, 0.32, m, fill=MODEL_COL[m], color=WHITE, size=10, bold=True, align="center")
    box(s, C3, y, W3, RH, fill=LIGHT)
    text(s, C3 + 0.2, y, W3 - 0.3, RH, [(out, S(12, GREY_DARK))], anchor="middle")
    arrow(s, C1 + W1 + 0.06, cy, C2 - 0.06, cy, color=GOLD, w=2)
    arrow(s, C2 + W2 + 0.06, cy, C3 - 0.06, cy, color="9AA8B5", w=1.5)
# /finish-phase also calls the reviewer
y1 = R0 + RH / 2
y2 = R0 + (RH + GAP) + RH / 2
arrow(s, C1 + W1 + 0.06, y2 - 0.12, C2 - 0.06, y1 + 0.2, color=GOLD, w=2)
text(s, C1, R0 + 5 * (RH + GAP) - 0.12, 7.5, 0.35,
     [("Specialist by project type: data-qc (data), code-checker (coding), claim-checker (research)", S(10.5, GREY_DARK, italic=True))])
box(s, 0.6, 5.9, 12.13, 0.85, fill=AU_BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
text(s, 0.9, 5.9, 11.6, 0.85, [[("Fresh context, summary back.  ", S(16, GOLD, bold=True)),
                                 ("The helper does the reading. Your main conversation only gets the result.", S(15, WHITE))]],
     anchor="middle")
notes(s, "About 2 min. A skill is a command you type; its instructions live in .claude/skills/. A subagent is a helper with its own fresh context, defined in .claude/agents/ with its own model.\n"
         "/finish-phase runs the reviewer (Opus) and the specialist for your project type. /research saves answers in docs/research/ because the chat is forgotten, files are not. /check-sources looks up every DOI, so made-up or retracted references are caught; the integrity rules in CLAUDE.md say the same for the main conversation.\n"
         "Open the files: they are plain text and you can change them.")

# 12. More tools ------------------------------------------------------------------
s = chrome("Toolbox  ·  Beyond the workshop", "More tools: hooks, MCP and plugins", 12, tag=TAG)
more = [("Hooks", "->|", "Commands that run automatically at set moments, for example before every file edit.",
         "Block any edit to data/raw/."),
        ("MCP servers", "<->", "Connect Claude to outside tools and data sources.",
         "Search a literature database, or read from a shared data portal."),
        ("Plugins", "[+]", "Ready-made bundles of skills, subagents, hooks and MCP servers.",
         "Type /plugin to browse and install.")]
mw12 = (12.13 - 2 * 0.3) / 3
for i, (t_, glyph, d, ex) in enumerate(more):
    x = 0.6 + i * (mw12 + 0.3)
    box(s, x, 1.8, mw12, 3.35, fill=LIGHT, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05)
    box(s, x + 0.3, 2.1, 0.9, 0.9, fill=AU_BLUE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.18)
    text(s, x + 0.3, 2.1, 0.9, 0.9, [(glyph, S(17, WHITE, bold=True, font=MONO))], anchor="middle", align="center")
    text(s, x + 0.3, 3.2, mw12 - 0.6, 2.2, [
        {"runs": [(t_, S(19, AU_BLUE, bold=True))], "after": 4},
        {"runs": [(d, S(12.5, GREY_DARK))], "after": 8},
        {"runs": [("e.g. ", S(11.5, GREY, bold=True)), (ex, S(11.5, GREY_DARK, italic=True))]},
    ])
text(s, 0.6, 5.5, 12.13, 0.8, [("Not needed today. Come back to these when the plan-and-build loop feels natural.",
                                  S(16, AU_BLUE, italic=True))], anchor="middle")
notes(s, "About 30 seconds. Just name them so people recognise the words.\n"
         "Hooks: automatic commands at set moments. MCP: connections to outside tools and data. Plugins: bundles of all of the above, browsed with /plugin.\n"
         "Then: back to work. /effort medium, /clear, /continue.")

prs.save(OUT)
print("saved", OUT)
