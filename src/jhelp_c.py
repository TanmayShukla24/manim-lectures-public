"""Small layout and drawing helpers shared by j06 to j09."""
from ph import *


def E(tex, fs=36, col=WHITE):
    return MathTex(tex, font_size=fs, color=col)


def at(m, x, y):
    m.move_to(P2(x, y))
    return m


def Q(tex, x, y, fs=36, col=WHITE, w=None):
    """equation centred at (x, y), shrunk to width w if needed"""
    m = MathTex(tex, font_size=fs, color=col)
    if w and m.width > w:
        m.scale_to_fit_width(w)
    return m.move_to(P2(x, y))


def N(s, x, y, col=GREY_B, fs=22, w=6.0):
    """short label or note"""
    return tg(s, P2(x, y), col, fs, w)


def box(m, col=GRNc):
    return SurroundingRectangle(m, color=col, buff=0.14, stroke_width=3)


def blob(c, a=1.0, b=0.75, col=RHO, op=0.3):
    """an irregular localized charge distribution"""
    pts = []
    for t in np.linspace(0, TAU, 14, endpoint=False):
        r = 1 + 0.16 * np.sin(3 * t + 0.6) + 0.09 * np.cos(2 * t)
        pts.append(c + P2(a * r * np.cos(t), b * r * np.sin(t)))
    pts.append(pts[0])
    m = VMobject(color=col, stroke_width=3)
    m.set_points_smoothly(pts)
    m.set_fill(col, opacity=op)
    return m


def vec(a, b, col=WHITE, w=4, tl=0.18):
    return arr(a, b, col, w, tl)


def curve(pts, col=EC, w=3):
    m = VMobject(color=col, stroke_width=w)
    m.set_points_smoothly([np.array(p, dtype=float) for p in pts])
    return m


def polyline(pts, col=EC, w=3):
    m = VMobject(color=col, stroke_width=w)
    m.set_points_as_corners([np.array(p, dtype=float) for p in pts])
    return m


def dipole_lines(c, sizes=(0.9, 1.6, 2.7), col=EC, xmax=3.0, ymax=2.7, w=2.5, rmin=0.14):
    """field lines of a point dipole along +y: rho = C sin^2(theta), clipped to a box"""
    g = VGroup()
    for C in sizes:
        for side in (1, -1):
            run = []
            for th in np.linspace(0.06, PI - 0.06, 90):
                r = C * np.sin(th) ** 2
                x, y = side * r * np.sin(th), r * np.cos(th)
                if abs(x) <= xmax and abs(y) <= ymax and r > rmin:
                    run.append(c + P2(x, y))
                else:
                    if len(run) > 3:
                        g.add(polyline(run, col, w))
                    run = []
            if len(run) > 3:
                g.add(polyline(run, col, w))
    return g


def line_heads(lines, col=EC, frac=0.5, size=0.09, rev=False):
    """arrow heads that follow the direction of already drawn curves"""
    g = VGroup()
    for ln in lines:
        a = ln.point_from_proportion(max(frac - 0.02, 0.0))
        b = ln.point_from_proportion(min(frac + 0.02, 1.0))
        d = b - a
        if np.linalg.norm(d) < 1e-6:
            continue
        ang = np.arctan2(d[1], d[0]) + (PI if rev else 0)
        tri = Triangle(color=col, stroke_width=0).set_fill(col, 1).scale(size).rotate(ang - PI / 2)
        g.add(tri.move_to(ln.point_from_proportion(frac)))
    return g
