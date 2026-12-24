"""helpers for the question videos Q06 and Q07"""
from ph import *

TOP = 2.6


def head(num, name):
    t = ttl(num + "  " + name)
    if t.width > 13.2:
        t.scale_to_fit_width(13.2)
    return t


def E(s, x, y, fs=30, col=WHITE, w=6.6):
    """equation centred at (x, y), shrunk to width w"""
    m = MathTex(s, font_size=fs, color=col)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m.move_to(P2(x, y))


def N(s, x, y, col=GREY_B, fs=22, w=6.0):
    t = words(s, fs, col, w)
    if t.width > w + 0.5:
        t.scale_to_fit_width(w + 0.5)
    return t.move_to(P2(x, y))


def box(m, col=GLD):
    return SurroundingRectangle(m, color=col, buff=0.14, stroke_width=3)


def take(s, y=-3.45):
    return N(s, 0, y, GLD, 22, 13.6)


def vec(a, b, col=EC, w=4, tl=0.18):
    return arr(P2(*a), P2(*b), col, w, tl)


def q(x, y, sign=1, r=0.2):
    return chg(P2(x, y), sign, r)


def dot(x, y, col=WHITE, r=0.08):
    return Dot(P2(x, y), radius=r, color=col)


def circ(x, y, r, col=GREY_B, w=3, op=0.0, fill=None):
    c = Circle(radius=r, color=col, stroke_width=w).move_to(P2(x, y))
    if op:
        c.set_fill(fill or col, opacity=op)
    return c


def radial(x, y, r0, r1, n=10, col=EC, inward=False, phase=0.0, w=3):
    g = VGroup()
    for a in np.linspace(0, TAU, n, endpoint=False) + phase:
        u = P2(np.cos(a), np.sin(a))
        p, s = P2(x, y) + r0 * u, P2(x, y) + r1 * u
        g.add(arr(s, p, col, w, 0.14) if inward else arr(p, s, col, w, 0.14))
    return g


def path(pts, col=EC, w=4):
    m = VMobject(color=col, stroke_width=w)
    m.set_points_as_corners([P2(*p) for p in pts])
    return m


def curve(f, a, b, col=EC, n=160, w=4):
    return path([f(t) for t in np.linspace(a, b, n)], col, w)


class Graph:
    """a small plot frame: data ranges mapped onto a box in the scene"""

    def __init__(self, x0, y0, W, H, xr, yr):
        self.x0, self.y0, self.W, self.H, self.xr, self.yr = x0, y0, W, H, xr, yr

    def p(self, x, y):
        return (self.x0 + self.W * (x - self.xr[0]) / (self.xr[1] - self.xr[0]),
                self.y0 + self.H * (y - self.yr[0]) / (self.yr[1] - self.yr[0]))

    def P(self, x, y):
        return P2(*self.p(x, y))

    def axes(self, zero=True):
        yb = 0.0 if zero and self.yr[0] < 0 < self.yr[1] else self.yr[0]
        return VGroup(arr(self.P(self.xr[0], yb), self.P(self.xr[1], yb), GREY_B, 2.5, 0.14),
                      arr(self.P(self.xr[0], self.yr[0]), self.P(self.xr[0], self.yr[1]), GREY_B, 2.5, 0.14))

    def plot(self, f, a, b, col=EC, n=200, w=4):
        pts = [self.p(x, f(x)) for x in np.linspace(a, b, n)]
        lo, hi = self.y0 - 1e-6, self.y0 + self.H + 1e-6
        pts = [p for p in pts if lo <= p[1] <= hi]
        return path(pts, col, w)


def P2l(x):
    return 0.5 * (3 * x * x - 1)
