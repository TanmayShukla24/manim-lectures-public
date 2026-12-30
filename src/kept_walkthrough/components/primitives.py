from common import *


def icon(kind, col=BLUEc, s=1.0):
    if kind == "database":
        top = Ellipse(width=1.0, height=0.3, color=col, stroke_width=3).set_fill(col, 0.2)
        mid = Ellipse(width=1.0, height=0.3, color=col, stroke_width=3).shift(DOWN * 0.35)
        bot = Ellipse(width=1.0, height=0.3, color=col, stroke_width=3).shift(DOWN * 0.7)
        sides = VGroup(Line(LEFT * 0.5, LEFT * 0.5 + DOWN * 0.7, color=col, stroke_width=3), Line(RIGHT * 0.5, RIGHT * 0.5 + DOWN * 0.7, color=col, stroke_width=3))
        g = VGroup(bot, mid, sides, top)
    elif kind == "document":
        r = Rectangle(width=0.8, height=1.0, color=col, stroke_width=3).set_fill(col, 0.15)
        lines = VGroup(*[Line(LEFT * 0.28, RIGHT * 0.28, color=col, stroke_width=3).shift(UP * (0.28 - 0.2 * i)) for i in range(4)])
        g = VGroup(r, lines)
    elif kind == "gear":
        c = Circle(radius=0.38, color=col, stroke_width=3).set_fill(col, 0.2)
        teeth = VGroup(*[Square(0.2, color=col, stroke_width=3).set_fill(col, 0.5).move_to(0.5 * np.array([np.cos(a), np.sin(a), 0])).rotate(a) for a in np.linspace(0, 2 * PI, 8, endpoint=False)])
        g = VGroup(teeth, c, Circle(radius=0.14, color=col, stroke_width=3))
    elif kind == "bell":
        body = Arc(radius=0.4, start_angle=0, angle=PI, color=col, stroke_width=3)
        sides = VGroup(Line(LEFT * 0.4, LEFT * 0.5 + DOWN * 0.5, color=col, stroke_width=3), Line(RIGHT * 0.4, RIGHT * 0.5 + DOWN * 0.5, color=col, stroke_width=3))
        base = Line(LEFT * 0.5 + DOWN * 0.5, RIGHT * 0.5 + DOWN * 0.5, color=col, stroke_width=3)
        g = VGroup(body, sides, base, Dot(DOWN * 0.65, radius=0.07, color=col))
    elif kind == "person":
        g = VGroup(Circle(radius=0.22, color=col, stroke_width=3).set_fill(col, 0.2), Arc(radius=0.45, start_angle=0, angle=PI, color=col, stroke_width=3).shift(DOWN * 0.55))
    elif kind == "chip":
        r = Square(0.8, color=col, stroke_width=3).set_fill(col, 0.15)
        pins = VGroup(*[Line(ORIGIN, DOWN * 0.15, color=col, stroke_width=3).move_to(np.array([x, y, 0])) for x in (-0.2, 0, 0.2) for y in (0.5, -0.5)])
        g = VGroup(r, pins)
    elif kind == "brain":
        g = VGroup(Circle(radius=0.3, color=col, stroke_width=3).shift(LEFT * 0.2), Circle(radius=0.3, color=col, stroke_width=3).shift(RIGHT * 0.2), Circle(radius=0.3, color=col, stroke_width=3).shift(UP * 0.25))
    elif kind == "stream":
        g = VGroup(*[Line(LEFT * 0.5, RIGHT * 0.5, color=col, stroke_width=3).shift(UP * (0.3 - 0.3 * i)) for i in range(3)])
    else:
        g = Circle(radius=0.4, color=col, stroke_width=3)
    g.scale(s)
    return g


def node(label, kind="gear", col=BLUEc, w=2.3, h=1.7, fs=22):
    r = RoundedRectangle(corner_radius=0.15, width=w, height=h, color=col, stroke_width=3).set_fill(col, 0.1)
    ic = icon(kind, col, 0.8).move_to(r.get_center() + UP * 0.27)
    t = Text(label, font_size=fs, color=WHITE).move_to(r.get_bottom() + UP * 0.35)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    return VGroup(r, ic, t)


def link(a, b, col=GREY_B, w=3):
    return arrow_c(a.get_right(), b.get_left(), col, w, 0.2)


def packet(path_start, path_end, col=GLD, r=0.1, run_time=1.0):
    d = Dot(path_start, radius=r, color=col)
    return d, d.animate(run_time=run_time).move_to(path_end)


def ticker(n=8, col=BLUEc, width=6.0, y=0.0, seed=1):
    rng = np.random.default_rng(seed)
    g = VGroup()
    for i in range(n):
        x = -width / 2 + width * i / max(n - 1, 1)
        h = 0.15 + 0.35 * rng.random()
        g.add(Rectangle(width=0.18, height=h, color=col, stroke_width=0).set_fill(col, 0.8).move_to(np.array([x, y + h / 2, 0])))
    return g


def counter(label, start=0, col=GLD, fs=34, fmt="{:,.0f}"):
    vt = ValueTracker(start)
    num = always_redraw(lambda: Text(fmt.format(vt.get_value()), font_size=fs, color=col).shift(DOWN * 0))
    lab = Text(label, font_size=22, color=GREY_B)
    return vt, num, lab


def bars(values, col=BLUEc, width=0.5, gap=0.2, maxh=2.5, base=ORIGIN):
    mx = max(values)
    g = VGroup()
    for i, v in enumerate(values):
        h = maxh * v / mx
        b = Rectangle(width=width, height=h, color=col, stroke_width=0).set_fill(col, 0.85)
        b.move_to(base + RIGHT * i * (width + gap), aligned_edge=DOWN)
        b.move_to(np.array([base[0] + i * (width + gap), base[1] + h / 2, 0]))
        g.add(b)
    return g


def sliding_window(n=12, win=4, col=BLUEc, cell=0.5):
    cells = VGroup(*[Square(cell, color=GREY_B, stroke_width=2) for _ in range(n)]).arrange(RIGHT, buff=0)
    frame = Rectangle(width=cell * win, height=cell + 0.15, color=col, stroke_width=5).move_to(cells[win - 1].get_center() * 0 + (cells[0].get_center() + cells[win - 1].get_center()) / 2)
    return cells, frame
