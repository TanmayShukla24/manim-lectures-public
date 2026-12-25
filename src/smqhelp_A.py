"""helpers for the PHY 412 question videos smq01 and smq02"""
from smhelp_H import *


_AxBase = Ax


class Ax(_AxBase):
    """the same axes, with the x label placed clear of the end of the axis"""

    def __init__(self, x0, y0, w, h, xl, yl, xlab="", ylab="", **kw):
        super().__init__(x0, y0, w, h, xl, yl, "", ylab, **kw)
        if xlab:
            m = MathTex(xlab, font_size=30, color=GREY_B)
            m.move_to(P2(x0 + w + 0.28 + m.width / 2, y0))
            self.g.add(m)


def head(n, name):
    return sec("Q%d  %s" % (n, name))


def col(items, x=3.45, top=2.75, w=6.5, fs=30, gap=0.34):
    """a column of rows that cannot overlap. str = maths; (text, colour) = words"""
    out = []
    y = top
    for it in items:
        if isinstance(it, tuple):
            m = N(it[0], (0, 0), it[1], 22, w)
        else:
            m = E(it, (0, 0), fs, col=WHITE, w=w)
        m.move_to(P2(x, y - m.height / 2))
        y -= m.height + gap
        out.append(m)
    if y + gap < -3.8:
        print("LAYOUT column too tall", round(y + gap, 2), str(items[0])[:40], flush=True)
    return out


def box(m, c=GLD):
    return Create(rect(m, c))


def path(pts, c=EC, w=4):
    return VMobject(color=c, stroke_width=w).set_points_as_corners([np.array(p, dtype=float) for p in pts])


def cloudpts(n, c, sx, sy, seed, col=EC, r=0.045):
    rng = np.random.RandomState(seed)
    return VGroup(*[Dot(P2(c[0] + rng.uniform(-sx, sx), c[1] + rng.uniform(-sy, sy)), radius=r, color=col) for _ in range(n)])
