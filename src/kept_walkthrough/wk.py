"""Small drawing helpers for the Kept walkthrough. No scenes in here."""

import os

from common import *

HERE = os.path.dirname(os.path.abspath(__file__))
MONO = "Consolas" if os.name == "nt" else "DejaVu Sans Mono"
if os.environ.get("WIDEFONT"):  # local check with a font as wide as the render machine's
    Text.set_default(font="Verdana")
DIM = "#8b949e"
PANEL = "#161b22"


def words(s, fs=26, col=WHITE, w=None, font=None):
    """Text with even letter spacing (drawn large, then scaled), no wider than w."""
    extra = {"font": font} if font else {}
    # Very long lines would wrap when drawn three times larger, so they are drawn twice as large.
    k = 3 if len(s) * fs < 1500 else 2
    t = Text(s, font_size=fs * k, color=col, **extra).scale(1 / k)
    if w and t.width > w:
        t.scale_to_fit_width(w)
    return t


def lines(items, fs=26, col=WHITE, w=None, buff=0.14, center=False):
    g = VGroup(*[words(s, fs, col, w) for s in items])
    if center:
        return g.arrange(DOWN, buff=buff)
    return g.arrange(DOWN, buff=buff, aligned_edge=LEFT)


def mono(items, fs=22, cols=None, w=None):
    """Lines of code or terminal output, keeping leading spaces. cols gives a colour per line."""
    step = words("M" * 20, fs, font=MONO).width / 20
    g = VGroup()
    top = 0.0
    for i, raw in enumerate(items):
        col = cols[i] if cols else WHITE
        indent = len(raw) - len(raw.lstrip(" "))
        t = words(raw.strip() or ".", fs, col, font=MONO)
        if not raw.strip():
            t.set_opacity(0)
        t.move_to(np.array([indent * step, top, 0]), aligned_edge=LEFT)
        top -= fs * 0.019
        g.add(t)
    if w and g.width > w:
        g.scale_to_fit_width(w)
    return g


def panel(content, col=DIM, pad=0.3, fill=PANEL):
    r = RoundedRectangle(corner_radius=0.15, width=content.width + 2 * pad, height=content.height + 2 * pad,
                         color=col, stroke_width=2).set_fill(fill, 1).move_to(content)
    return VGroup(r, content)


def box(label, col=BLUEc, w=2.6, h=1.0, fs=24, sub=None, sub_fs=20):
    r = RoundedRectangle(corner_radius=0.15, width=w, height=h, color=col, stroke_width=3).set_fill(col, 0.12)
    t = words(label, fs, WHITE, w - 0.25)
    if sub:
        s = words(sub, sub_fs, DIM, w - 0.25)
        inner = VGroup(t, s).arrange(DOWN, buff=0.14).move_to(r)
    else:
        inner = t.move_to(r)
    return VGroup(r, inner)


def chip(label, col=BLUEc, fs=22, w=None):
    t = words(label, fs, WHITE)
    r = RoundedRectangle(corner_radius=0.2, width=w or t.width + 0.5, height=t.height + 0.32,
                         color=col, stroke_width=2.5).set_fill(col, 0.18)
    t.move_to(r)
    return VGroup(r, t)


def arrow(a, b, col=GREY_B, w=4):
    return arrow_c(a, b, col, w, 0.2)


def table(headers, rows, widths, fs=20, h=0.44, head=BLUEc):
    """A small grid. Returns VGroup(header_row, row1, row2, ...), each a VGroup of cells."""
    out = VGroup()
    for r, row in enumerate([headers] + rows):
        line = VGroup()
        x = 0.0
        for c, value in enumerate(row):
            cell = Rectangle(width=widths[c], height=h, color="#30363d", stroke_width=2)
            cell.set_fill(head if r == 0 else PANEL, 0.3 if r == 0 else 1)
            cell.move_to(np.array([x + widths[c] / 2, -r * h, 0]))
            text = words(value or " ", fs, WHITE, widths[c] - 0.16)
            if not value:
                text.set_opacity(0)
            text.move_to(cell)
            line.add(VGroup(cell, text))
            x += widths[c]
        out.add(line)
    return out.move_to(ORIGIN)


def strip(active):
    """The map of the four steps, shown at the top of each step's scene."""
    names = ["1  Read", "2  Match", "3  Check", "4  Report"]
    g = VGroup()
    for i, name in enumerate(names, 1):
        on = i == active
        b = box(name, GLD if on else "#30363d", w=2.3, h=0.55, fs=22)
        if not on:
            b[1].set_opacity(0.55)
        g.add(b)
    return g.arrange(RIGHT, buff=0.25).to_edge(UP, buff=0.25)


def heading(s, col=GLD):
    return words(s, 34, col, 12.0).to_edge(UP, buff=0.45)


def ring(mob, col=GLD, pad=0.12):
    return SurroundingRectangle(mob, color=col, buff=pad, stroke_width=4, corner_radius=0.08)


def at_pixel(image, px, py, size):
    """The point on screen of pixel (px, py) of a picture that is size = (width, height) pixels."""
    corner = image.get_corner(UL)
    return corner + RIGHT * image.width * px / size[0] + DOWN * image.height * py / size[1]


def pixel_box(image, x0, y0, x1, y1, size, col=GLD):
    a = at_pixel(image, x0, y0, size)
    b = at_pixel(image, x1, y1, size)
    return Rectangle(width=b[0] - a[0], height=a[1] - b[1], color=col, stroke_width=5).move_to((a + b) / 2)


def picture(name, height=None, width=None):
    image = ImageMobject(os.path.join(HERE, name))
    if height:
        image.height = height
    if width and image.width > width:
        image.width = width
    return image
