"""Layout and plotting helpers for the PHY 412 lectures sm05 and sm06."""
from ph import *

COURSE = "PHY 412: Statistical Mechanics"


def sec(s, col=GLD):
    t = Text(s, font_size=32, color=col)
    if t.width > 13.0:
        t.scale_to_fit_width(13.0)
    return t.to_edge(UP, buff=0.3)


def N(s, pos, col=WHITE, fs=23, w=6.2):
    t = Text(wrap(s, w, fs), font_size=fs, color=col, line_spacing=0.9)
    if t.width > w:
        t.scale_to_fit_width(w)
    return t.move_to(P2(*pos))


def E(tex, pos, fs=34, col=WHITE, w=6.4):
    m = MathTex(tex, font_size=fs, color=col)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m.move_to(P2(*pos))


def R(tex, y, col=WHITE, fs=34):
    """equation in the right column"""
    return E(tex, (3.45, y), fs, col, 6.4)


def T(s, y, col=GREY_B, fs=22):
    """plain note in the right column"""
    return N(s, (3.45, y), col, fs, 6.2)


def rect(m, col=GLD):
    return SurroundingRectangle(m, color=col, buff=0.1, stroke_width=3)


class Ax:
    """plain axes: data coordinates to scene coordinates"""

    def __init__(self, x0, y0, w, h, xl, yl, xlab="", ylab="", xt=(), yt=(), col=GREY_B):
        self.x0, self.y0, self.w, self.h, self.xl, self.yl = x0, y0, w, h, xl, yl
        self.g = VGroup()
        yax = self.pt(max(xl[0], min(0, xl[1])), yl[0])[0]
        self.g.add(Line(P2(x0, y0), P2(x0 + w + 0.15, y0), color=col, stroke_width=2))
        self.g.add(Line(P2(yax, y0), P2(yax, y0 + h + 0.15), color=col, stroke_width=2))
        for v in xt:
            p = self.pt(v, yl[0])
            self.g.add(Line(p, p + DOWN * 0.08, color=col, stroke_width=2))
            self.g.add(Text("%g" % v, font_size=20, color=col).move_to(p + DOWN * 0.27))
        for v in yt:
            p = np.array([yax, self.pt(0, v)[1], 0.0])
            self.g.add(Line(p, p + LEFT * 0.08, color=col, stroke_width=2))
            self.g.add(Text("%g" % v, font_size=20, color=col).next_to(p, LEFT, buff=0.14))
        if xlab:
            self.g.add(MathTex(xlab, font_size=28, color=col).next_to(P2(x0 + w + 0.15, y0), RIGHT, buff=0.08))
        if ylab:
            self.g.add(MathTex(ylab, font_size=30, color=col).move_to(P2(yax, y0 + h + 0.45)))

    def pt(self, x, y):
        return P2(self.x0 + (x - self.xl[0]) / (self.xl[1] - self.xl[0]) * self.w,
                  self.y0 + (y - self.yl[0]) / (self.yl[1] - self.yl[0]) * self.h)

    def curve(self, f, col=EC, a=None, b=None, n=240, sw=4):
        a = self.xl[0] if a is None else a
        b = self.xl[1] if b is None else b
        pts = [self.pt(x, min(max(f(x), self.yl[0]), self.yl[1])) for x in np.linspace(a, b, n)]
        return VMobject(color=col, stroke_width=sw).set_points_as_corners(pts)

    def line(self, xs, ys, col=EC, sw=3):
        return VMobject(color=col, stroke_width=sw).set_points_as_corners([self.pt(x, y) for x, y in zip(xs, ys)])

    def bars(self, xs, hs, col=EC, bw=0.8, op=0.6):
        g = VGroup()
        unit = self.w / (self.xl[1] - self.xl[0])
        for x, v in zip(xs, hs):
            hh = max((self.pt(x, v) - self.pt(x, 0))[1], 0.004)
            r = Rectangle(width=bw * unit, height=hh, color=col, stroke_width=1.5).set_fill(col, op)
            r.move_to(self.pt(x, 0) + UP * hh / 2)
            g.add(r)
        return g

    def vline(self, x, col=GLD, top=None):
        top = self.yl[1] if top is None else top
        return DashedLine(self.pt(x, self.yl[0]), self.pt(x, top), color=col, stroke_width=3)

    def dot(self, x, y, col=GLD, r=0.07):
        return Dot(self.pt(x, y), radius=r, color=col)


def path(pts, col=EC, sw=2.5):
    return VMobject(color=col, stroke_width=sw).set_points_as_corners([P2(p[0], p[1]) for p in pts])


def fit(xy, center, w, h):
    """scale a set of planar points into a box of size w x h around center"""
    xy = np.asarray(xy, dtype=float)
    lo, hi = xy.min(0), xy.max(0)
    s = min(w / max(hi[0] - lo[0], 1e-9), h / max(hi[1] - lo[1], 1e-9))
    return (xy - (lo + hi) / 2) * s + np.asarray(center, dtype=float)
