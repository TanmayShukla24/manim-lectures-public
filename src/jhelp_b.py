from ph import *


def E(s, x=0.0, y=0.0, fs=34, col=WHITE, w=6.6):
    """one displayed equation centred at (x, y), shrunk only if wider than w"""
    m = MathTex(s, font_size=fs, color=col)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m.move_to(P2(x, y))


def H(sec, title):
    return ttl(sec + "   " + title)


def note(s, x, y, col=GREY_B, fs=22, w=6.0):
    return tg(s, P2(x, y), col, fs, w)


def boxed(m, col=GRNc):
    return SurroundingRectangle(m, color=col, buff=0.14, stroke_width=3)


def plot(x0, y0, w, h, xr, yr, xt=(), yt=(), xlab="", ylab="", fs=24):
    """plain axes; returns (group, c2p). (x0, y0) is the lower left corner of the box."""
    def c2p(u, v):
        return P2(x0 + w * (u - xr[0]) / (xr[1] - xr[0]), y0 + h * (v - yr[0]) / (yr[1] - yr[0]))

    g = VGroup()
    ax_v = min(max(0.0, yr[0]), yr[1])
    g.add(Line(c2p(xr[0], ax_v), c2p(xr[1], ax_v), color=GREY_B, stroke_width=2))
    g.add(Line(c2p(xr[0], yr[0]), c2p(xr[0], yr[1]), color=GREY_B, stroke_width=2))
    for val, lab in xt:
        p = c2p(val, ax_v)
        g.add(Line(p + DOWN * 0.06, p + UP * 0.06, color=GREY_B, stroke_width=2))
        g.add(MathTex(lab, font_size=fs, color=GREY_B).next_to(p, DOWN, buff=0.12))
    for val, lab in yt:
        p = c2p(xr[0], val)
        g.add(Line(p + LEFT * 0.06, p + RIGHT * 0.06, color=GREY_B, stroke_width=2))
        g.add(MathTex(lab, font_size=fs, color=GREY_B).next_to(p, LEFT, buff=0.12))
    if xlab:
        g.add(MathTex(xlab, font_size=fs + 4, color=WHITE).next_to(c2p(xr[1], ax_v), RIGHT, buff=0.15))
    if ylab:
        g.add(MathTex(ylab, font_size=fs + 4, color=WHITE).next_to(c2p(xr[0], yr[1]), UP, buff=0.15))
    return g, c2p


def curve(c2p, f, u0, u1, col=EC, w=4, n=200, clip=None):
    us = np.linspace(u0, u1, n)
    pts = []
    for u in us:
        v = f(u)
        if clip and (v < clip[0] or v > clip[1]):
            continue
        pts.append(c2p(u, v))
    m = VMobject(color=col, stroke_width=w)
    m.set_points_as_corners(pts)
    return m


def lbl(s, pos, col=WHITE, fs=28):
    return MathTex(s, font_size=fs, color=col).move_to(pos)
