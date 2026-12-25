"""Small layout and plotting helpers for the PHY 412 lectures (agent H)."""
from ph import *

COURSE = "PHY 412: Statistical Mechanics"


def sec(s, col=GLD):
    t = Text(s, font_size=32, color=col)
    if t.width > 13.0:
        t.scale_to_fit_width(13.0)
    return t.to_edge(UP, buff=0.3)


def N(s, pos, col=WHITE, fs=23, w=6.0):
    t = Text(wrap(s, w, fs), font_size=fs, color=col, line_spacing=0.9)
    if t.width > w:
        t.scale_to_fit_width(w)
    return t.move_to(P2(*pos))


def E(tex, pos, fs=36, col=WHITE, w=6.4):
    m = MathTex(tex, font_size=fs, color=col)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m.move_to(P2(*pos))


def hl(m, col=GLD):
    return Create(SurroundingRectangle(m, color=col, buff=0.1, stroke_width=3))


def rect(m, col=GLD):
    return SurroundingRectangle(m, color=col, buff=0.1, stroke_width=3)


class Ax:
    """plain axes: data coordinates to scene coordinates"""

    def __init__(self, x0, y0, w, h, xl, yl, xlab="", ylab="", xt=(), yt=(), col=GREY_B):
        self.x0, self.y0, self.w, self.h, self.xl, self.yl = x0, y0, w, h, xl, yl
        self.g = VGroup()
        yax = self.pt(xl[0] if -1 < xl[0] < 0 else max(xl[0], min(0, xl[1])), yl[0])[0]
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
            lx = MathTex(xlab, font_size=28, color=col)
            if lx.width > 1.1:
                lx.move_to(P2(x0 + w - lx.width / 2, y0 - 0.62))
            elif x0 + w + 0.2 + lx.width > 6.95:
                lx.move_to(P2(6.95 - lx.width / 2, y0 + 0.28))
            else:
                lx.move_to(P2(x0 + w + 0.2 + lx.width / 2, y0))
            self.g.add(lx)
        if ylab:
            self.g.add(MathTex(ylab, font_size=30, color=col).move_to(P2(yax, y0 + h + 0.42)))

    def pt(self, x, y):
        return P2(self.x0 + (x - self.xl[0]) / (self.xl[1] - self.xl[0]) * self.w,
                  self.y0 + (y - self.yl[0]) / (self.yl[1] - self.yl[0]) * self.h)

    def curve(self, f, col=EC, a=None, b=None, n=240, sw=4):
        a = self.xl[0] if a is None else a
        b = self.xl[1] if b is None else b
        pts = [self.pt(x, min(max(f(x), self.yl[0]), self.yl[1])) for x in np.linspace(a, b, n)]
        return VMobject(color=col, stroke_width=sw).set_points_as_corners(pts)

    def area(self, f, a, b, col=EC, op=0.35, n=80):
        pts = [self.pt(a, 0)] + [self.pt(x, min(f(x), self.yl[1])) for x in np.linspace(a, b, n)] + [self.pt(b, 0)]
        return Polygon(*pts, stroke_width=0).set_fill(col, op)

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


def die(pos, k, s=0.8, col=WHITE):
    q = 0.26 * s
    spots = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)],
             4: [(-1, -1), (-1, 1), (1, -1), (1, 1)], 5: [(-1, -1), (-1, 1), (1, -1), (1, 1), (0, 0)],
             6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}[k]
    c = P2(*pos)
    g = VGroup(RoundedRectangle(corner_radius=0.12 * s, width=s, height=s, color=col, stroke_width=3).move_to(c))
    for a, b in spots:
        g.add(Dot(c + np.array([a * q, b * q, 0.0]), radius=0.065 * s, color=col))
    return g


def cluster(groups, pos, gap=0.34, col=(BLUEc, REDc, GRNc, GLD)):
    """points in a row; each group of indices enclosed in one bubble"""
    n = sum(len(g) for g in groups)
    g = VGroup()
    x = pos[0]
    for i, grp in enumerate(groups):
        m = len(grp)
        c = col[(m - 1) % 4]
        dots = VGroup(*[Dot(P2(x + gap * j, pos[1]), radius=0.08, color=WHITE) for j in range(m)])
        bub = RoundedRectangle(corner_radius=0.17, width=gap * (m - 1) + 0.34, height=0.38, color=c, stroke_width=3).move_to(dots)
        g.add(VGroup(bub, dots))
        x += gap * (m - 1) + 0.52
    return g
