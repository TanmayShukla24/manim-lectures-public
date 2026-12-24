"""helpers for the question videos q01 and q02 (agent D)"""
from ph import *
import re


CMQ = {r"\mathbf{E}": EC, r"\mathbf{B}": BC, r"\rho": RHO, r"\mathbf{J}": RHO, r"\Phi": PHI, r"\mathbf{A}": PUR}
UNSAFE = re.compile(r"(_|\^|\\dot|\\ddot|\\boldsymbol|\\bar|\\hat|\\sqrt)\s*\\(rho|Phi|mathbf)")


def E(s, pos=(0, 0), fs=32, w=7.0, col=WHITE):
    if UNSAFE.search(s):
        m = MathTex(s, font_size=fs, color=col)
    else:
        try:
            m = MathTex(s, font_size=fs, color=col, tex_to_color_map=CMQ)
        except ValueError:
            print("COLOURFALLBACK", s, flush=True)
            m = MathTex(s, font_size=fs, color=col)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m.move_to(P2(*pos))


def N(s, pos=(0, 0), col=GREY_B, fs=22, w=6.0):
    t = words(s, fs, col, w)
    if t.width > w + 0.4:
        t.scale_to_fit_width(w + 0.4)
    return t.move_to(P2(*pos))


def box(m, col=GLD):
    return SurroundingRectangle(m, color=col, buff=0.12, stroke_width=3)


def head(num, name):
    t = ttl(num + "  " + name)
    if t.width > 13.2:
        t.scale_to_fit_width(13.2)
    return t


def col(items, x=3.2, top=2.75, w=7.0, fs=30, gap=0.34):
    """a column of rows that can never overlap. str = maths; (text, colour) = words"""
    out = []
    y = top
    for it in items:
        if isinstance(it, tuple):
            m = N(it[0], (0, 0), it[1], 22, w)
        else:
            m = E(it, (0, 0), fs, w)
        m.move_to(P2(x, y - m.height / 2))
        y -= m.height + gap
        out.append(m)
    if y + gap < -3.8:
        print("LAYOUT column too tall", round(y + gap, 2), str(items[0])[:40], flush=True)
    return out


def dot(pos, c=WHITE, r=0.09):
    return Dot(P2(*pos), radius=r, color=c)


def q(pos, sign=1, r=0.2):
    return chg(P2(*pos), sign, r)


def vec(a, b, c=EC, w=4, tl=0.18):
    return arr(P2(*a), P2(*b), c, w, tl)


def radial(c, r0, r1, n=10, color=EC, inward=False, phase=0.0, w=3):
    g = VGroup()
    for a in np.linspace(0, TAU, n, endpoint=False) + phase:
        u = P2(np.cos(a), np.sin(a))
        p, s = P2(*c) + r0 * u, P2(*c) + r1 * u
        g.add(arr(s, p, color, w, 0.15) if inward else arr(p, s, color, w, 0.15))
    return g


def plot(fn, a, b, c=EC, n=200, w=4):
    ts = np.linspace(a, b, n)
    m = VMobject(color=c, stroke_width=w)
    m.set_points_as_corners([P2(*fn(t)) for t in ts])
    return m


class Ax:
    """small plot frame: data (x,y) -> screen"""

    def __init__(self, origin, wd, ht, x0, x1, y0, y1):
        self.o, self.wd, self.ht = origin, wd, ht
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1

    def p(self, x, y):
        return (self.o[0] + (x - self.x0) / (self.x1 - self.x0) * self.wd,
                self.o[1] + (y - self.y0) / (self.y1 - self.y0) * self.ht)

    def P(self, x, y):
        return P2(*self.p(x, y))

    def frame(self, c=GREY_B):
        yz = min(max(0, self.y0), self.y1)
        return VGroup(arr(self.P(self.x0, yz), self.P(self.x1, yz) + RIGHT * 0.2, c, 2.5, 0.13),
                      arr(self.P(self.x0, self.y0), self.P(self.x0, self.y1) + UP * 0.2, c, 2.5, 0.13))

    def curve(self, f, c=EC, a=None, b=None, n=200, w=4):
        a = self.x0 if a is None else a
        b = self.x1 if b is None else b
        return plot(lambda t: self.p(t, f(t)), a, b, c, n, w)

    def hline(self, y, c=GREY_B):
        return DashedLine(self.P(self.x0, y), self.P(self.x1, y), color=c, stroke_width=2)

    def vline(self, x, c=GREY_B):
        return DashedLine(self.P(x, self.y0), self.P(x, self.y1), color=c, stroke_width=2)

    def lab(self, s, x, y, c=GREY_B, fs=24, shift=ORIGIN):
        m = E(s, (0, 0), fs, 20, c)
        return m.move_to(self.P(x, y) + shift)


def flow(path, n=3, c=GLD, r=0.08, run=3.0):
    """dots travelling along a path: returns (dots, animation)"""
    dots = VGroup(*[Dot(path.point_from_proportion(i / n), radius=r, color=c) for i in range(n)])
    anims = []
    for i, d in enumerate(dots):
        def upd(m, a, i=i):
            m.move_to(path.point_from_proportion((i / n + a) % 1.0))
        anims.append(UpdateFromAlphaFunc(d, upd, rate_func=linear))
    ag = AnimationGroup(*anims, run_time=run)
    return dots, cont(ag, run)


class QB(PH):
    def statement(self, num, name, lines, pic_anims=None):
        pass
