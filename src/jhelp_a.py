"""helpers for lectures J00 to J03"""
from ph import *
import contourpy


def E(s, pos, fs=32, w=7.2, col=WHITE):
    m = X(s, fs, col)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m.move_to(P2(*pos))


def N(s, pos, col=GREY_B, fs=22, w=6.0):
    t = words(s, fs, col, w)
    if t.width > w + 0.6:
        t.scale_to_fit_width(w + 0.6)
    return t.move_to(P2(*pos))


def box(m, col=GLD):
    return SurroundingRectangle(m, color=col, buff=0.13, stroke_width=3)


def sec(num, name):
    t = ttl(num + "  " + name)
    if t.width > 13.2:
        t.scale_to_fit_width(13.2)
    return t


def dot(pos, col=WHITE, r=0.09):
    return Dot(P2(*pos), radius=r, color=col)


def q(pos, sign=1, r=0.2):
    return chg(P2(*pos), sign, r)


def vec(a, b, col=EC, w=4, tl=0.18):
    return arr(P2(*a), P2(*b), col, w, tl)


def radial(c, r0, r1, n=10, col=EC, inward=False, phase=0.0):
    g = VGroup()
    for a in np.linspace(0, TAU, n, endpoint=False) + phase:
        u = P2(np.cos(a), np.sin(a))
        p, s = P2(*c) + r0 * u, P2(*c) + r1 * u
        g.add(arr(s, p, col, 3, 0.16) if inward else arr(p, s, col, 3, 0.16))
    return g


def grid_field(F, xr, yr, nx, ny, col=EC, L=0.45, scale=None, w=2.5):
    """arrows of a computed planar field F(x,y)->(u,v); length grows with strength up to L"""
    pts = [(x, y) for x in np.linspace(xr[0], xr[1], nx) for y in np.linspace(yr[0], yr[1], ny)]
    vals = [np.array(F(x, y), dtype=float) for x, y in pts]
    top = scale or np.percentile([np.linalg.norm(v) for v in vals], 90) + 1e-12
    g = VGroup()
    for (x, y), v in zip(pts, vals):
        m = np.linalg.norm(v)
        if m < 0.04 * top:
            g.add(Dot(P2(x, y), radius=0.025, color=col).set_opacity(0.5))
            continue
        d = P2(*(v / m)) * L * min(1.0, (m / top) ** 0.45)
        g.add(Arrow(P2(x, y) - d / 2, P2(x, y) + d / 2, buff=0, color=col, stroke_width=w,
                    max_tip_length_to_length_ratio=0.4, max_stroke_width_to_length_ratio=50, tip_length=0.12))
    return g


def axes2(origin, xl, yl, col=GREY_B):
    o = P2(*origin)
    return VGroup(arr(o, o + RIGHT * xl, col, 2.5, 0.14), arr(o, o + UP * yl, col, 2.5, 0.14))


def plot(fn, a, b, col=EC, n=200, w=4):
    ts = np.linspace(a, b, n)
    m = VMobject(color=col, stroke_width=w)
    m.set_points_as_corners([P2(*fn(t)) for t in ts])
    return m


def blob(c, rx, ry, col=GREY_B, seed=0.0, w=3, op=0.0):
    f = lambda t: (c[0] + rx * (1 + 0.12 * np.sin(3 * t + seed) + 0.06 * np.cos(5 * t)) * np.cos(t),
                   c[1] + ry * (1 + 0.12 * np.sin(3 * t + seed) + 0.06 * np.cos(5 * t)) * np.sin(t))
    m = plot(f, 0, TAU, col, 160, w)
    if op:
        m.set_fill(col, opacity=op)
    return m


def blob_pt(c, rx, ry, t, seed=0.0):
    k = 1 + 0.12 * np.sin(3 * t + seed) + 0.06 * np.cos(5 * t)
    return (c[0] + rx * k * np.cos(t), c[1] + ry * k * np.sin(t))
