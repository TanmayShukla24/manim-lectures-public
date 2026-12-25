"""helpers for SM03 (canonical ensemble) and SM04 (grand canonical ensemble)"""
from ph import *

COURSE = "PHY 412: Statistical Mechanics"
HOT = '#FF9F5A'


def H(s):
    t = ttl(s)
    if t.width > 13.0:
        t.scale_to_fit_width(13.0)
    return t


def E(s, x, y, fs=34, w=6.6, col=WHITE):
    m = MathTex(s, font_size=fs, color=col)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m.move_to(P2(x, y))


def N(s, x, y, col=GREY_B, fs=22, w=6.0):
    t = words(s, fs, col, w)
    if t.width > w + 0.6:
        t.scale_to_fit_width(w + 0.6)
    return t.move_to(P2(x, y))


def B(m, col=GLD):
    return SurroundingRectangle(m, color=col, buff=0.12, stroke_width=3)


def L(a, b, col=WHITE, w=4):
    return Line(P2(*a), P2(*b), color=col, stroke_width=w)


def V(a, b, col=WHITE, w=4, tl=0.18):
    return arr(P2(*a), P2(*b), col, w, tl)


def D(x, y, col=WHITE, r=0.08):
    return Dot(P2(x, y), radius=r, color=col)


def R(x, y, w, h, col=GREY_B, op=0.08, sw=3):
    return Rectangle(width=w, height=h, color=col, stroke_width=sw).set_fill(col, opacity=op).move_to(P2(x, y))


def cloud(x, y, w, h, n, col=BLUEc, seed=1, r=0.07):
    """scattered particles"""
    g = np.random.default_rng(seed)
    cols = int(np.ceil(np.sqrt(n * w / h)))
    rows = int(np.ceil(n / cols))
    cells = g.permutation(cols * rows)[:n]
    out = VGroup()
    for c in cells:
        i, j = c % cols, c // cols
        px = x - w / 2 + (i + 0.5 + 0.5 * (g.random() - 0.5)) * w / cols
        py = y - h / 2 + (j + 0.5 + 0.5 * (g.random() - 0.5)) * h / rows
        out.add(D(px, py, col, r))
    return out


class Ax:
    """a small plot: data ranges xr, yr mapped into the rectangle with lower left (x0, y0)"""

    def __init__(self, x0, y0, w, h, xr, yr):
        self.x0, self.y0, self.w, self.h, self.xr, self.yr = x0, y0, w, h, xr, yr

    def pt(self, x, y):
        return P2(self.x0 + self.w * (x - self.xr[0]) / (self.xr[1] - self.xr[0]),
                  self.y0 + self.h * (y - self.yr[0]) / (self.yr[1] - self.yr[0]))

    def frame(self, xl="", yl="", col=GREY_B):
        o = P2(self.x0, self.y0)
        g = VGroup(arr(o, o + RIGHT * (self.w + 0.25), col, 2.5, 0.14), arr(o, o + UP * (self.h + 0.2), col, 2.5, 0.14))
        if xl:
            g.add(words(xl, 20, col).move_to(o + RIGHT * (self.w - 0.2) + DOWN * 0.55))
        if yl:
            t = words(yl, 20, col)
            t.move_to(o + UP * (self.h + 0.45))
            t.shift(RIGHT * max(0, -6.8 - t.get_left()[0]))
            g.add(t)
        return g

    def curve(self, fn, col=BLUEc, a=None, b=None, n=200, w=4):
        a = self.xr[0] if a is None else a
        b = self.xr[1] if b is None else b
        pts = []
        for t in np.linspace(a, b, n):
            y = fn(t)
            if self.yr[0] - 1e-9 <= y <= self.yr[1] + 1e-9:
                pts.append(self.pt(t, y))
        m = VMobject(color=col, stroke_width=w)
        m.set_points_as_corners(pts)
        return m

    def dot(self, x, y, col=WHITE, r=0.08):
        return Dot(self.pt(x, y), radius=r, color=col)

    def seg(self, p, q, col=GREY_B, w=2.5, dashed=True):
        cls = DashedLine if dashed else Line
        return cls(self.pt(*p), self.pt(*q), color=col, stroke_width=w)

    def lab(self, s, x, y, col=WHITE, fs=20):
        return words(s, fs, col).move_to(self.pt(x, y))

    def tick(self, x, s, col=GREY_B, fs=20):
        p = self.pt(x, self.yr[0])
        return VGroup(Line(p, p + DOWN * 0.1, color=col, stroke_width=2), words(s, fs, col).move_to(p + DOWN * 0.3))


def bars(x0, y0, vals, scale, dx=0.6, bw=0.4, col=BLUEc, labels=None, fs=20):
    g = VGroup()
    for i, v in enumerate(vals):
        h = max(0.02, v * scale)
        r = Rectangle(width=bw, height=h, color=col, stroke_width=2).set_fill(col, opacity=0.6)
        r.move_to(P2(x0 + i * dx, y0 + h / 2))
        item = VGroup(r)
        if labels:
            item.add(words(labels[i], fs, GREY_B).move_to(P2(x0 + i * dx, y0 - 0.3)))
        g.add(item)
    return g


def levels(x, ys, w=1.6, col=GREY_B):
    return VGroup(*[L((x - w / 2, y), (x + w / 2, y), col, 3) for y in ys])


def bath(x=-3.6, y=-0.2, w=5.6, h=4.4, lab="reservoir", sys_lab="system"):
    """large reservoir rectangle with a small system inside"""
    outer = R(x, y, w, h, HOT, 0.07)
    inner = R(x, y - 0.2, 1.9, 1.4, BLUEc, 0.2, 4)
    a = words(lab, 22, HOT).move_to(P2(x, y + h / 2 - 0.4))
    b = words(sys_lab, 22, BLUEc).move_to(P2(x, y + 0.85))
    return VGroup(outer, inner, a, b)
