"""3D helpers for the Green function lecture and its question video (own module, no scene methods)."""
from ph import *
from omega import Omega, bubble


class Up3F:
    """mix in before ThreeD: keeps the 3D object at a chosen screen position while the camera moves"""

    def look(self, phi, theta, at=(0.0, 0.0), zoom=1.0):
        """3D view with the world origin drawn at screen position `at`. The frame itself never moves,
        so titles, equations and the narrator stay where they are put."""
        cam = self.camera
        cam._screen_offset = np.array([at[0], at[1], 0.0])
        if not getattr(cam, "_offset_on", False):
            cam._offset_on = True
            plain = cam.project_points
            cam.project_points = lambda pts: plain(pts) + cam._screen_offset
        self.view(phi, theta, zoom)

    def clear(self, rt=0.8):
        super().clear(rt)
        self.camera._screen_offset = np.zeros(3)
        self.view(0, -90)

    def flat(self, *mobs):
        """keep all of these flat on the screen"""
        for m in mobs:
            self.fix(m)

    def narrator(self, pose, text, pos, side=LEFT, size=0.5):
        om = Omega(pose).scale(size).move_to(P2(*pos))
        b = bubble(text, om, side=side, font_size=22)
        self.fix(om)
        self.fix(b)
        return om, b


def V(*p):
    return np.array(p, dtype=float)


def key(m):
    """mark a picture the narrator must never cover"""
    m.important = True
    return m


def line3(a, b, col=WHITE, w=4, op=1.0):
    m = Line(V(*a), V(*b), color=col, stroke_width=w, stroke_opacity=op)
    m.shade_in_3d = True
    return m


def dash3(a, b, col=WHITE, w=3, n=12):
    a, b = V(*a), V(*b)
    return VGroup(*[line3(a + (b - a) * i / n, a + (b - a) * (i + 0.55) / n, col, w) for i in range(n)])


def path3(pts, col=BLUEc, w=2.5, op=1.0, piece=6):
    """a curve in space, cut into short pieces so that surfaces hide it correctly"""
    pts = [V(*p) for p in pts]
    g = VGroup()
    i = 0
    while i < len(pts) - 1:
        m = VMobject()
        m.set_points_as_corners(pts[i:i + piece + 1])
        m.set_stroke(col, w, opacity=op)
        m.set_fill(opacity=0)
        m.shade_in_3d = True
        g.add(m)
        i += piece
    return g


def ring3(c, r, col=WHITE, w=4, n=72):
    c = V(*c)
    return path3([c + V(r * np.cos(t), r * np.sin(t), 0) for t in np.linspace(0, TAU, n + 1)], col, w)


def dot3(p, col=REDc, w=20):
    """a charge: a very short round capped stroke, which looks like a ball from every side"""
    p = V(*p)
    m = Line(p, p + V(0.004, 0.0, 0.004), color=col, stroke_width=w)
    m.set_cap_style(CapStyleType.ROUND)
    m.shade_in_3d = True
    return m


def arrow3(a, b, col=WHITE, w=4, size=0.18):
    """shaft plus a head of two crossed triangles, visible from any side"""
    a, b = V(*a), V(*b)
    d = b - a
    L = np.linalg.norm(d)
    d = d / L
    size = min(size, 0.5 * L)
    u = np.cross(d, V(0, 0, 1) if abs(d[2]) < 0.9 else V(1, 0, 0))
    u /= np.linalg.norm(u)
    v = np.cross(d, u)
    base = b - size * d
    g = VGroup(line3(a, base + 0.2 * size * d, col, w))
    for s in (u, v):
        t = VMobject(stroke_width=0).set_points_as_corners([b, base + 0.45 * size * s, base - 0.45 * size * s, b])
        t.set_fill(col, 1)
        t.shade_in_3d = True
        g.add(t)
    return g


def surf(f, ur, vr, col=BLUEc, op=0.45, res=(10, 20), sw=0.6, sop=0.55):
    s = Surface(lambda u, v: V(*f(u, v)), u_range=list(ur), v_range=list(vr), resolution=res,
                checkerboard_colors=False, fill_color=col, fill_opacity=op, stroke_color=col, stroke_width=sw)
    s.set_stroke(opacity=sop)
    return s


def plane3(z, xr, yr, col=GREY_B, op=0.18, res=(8, 8)):
    return surf(lambda x, y: (x, y, z), xr, yr, col, op, res, 0.6, 0.45)


def ball_surf(c, R, col=BLUEc, op=0.15, res=(10, 18), f=None):
    """closed surface around c with radius R times f(theta, phi)"""
    c = V(*c)

    def P(t, p):
        r = R * (f(t, p) if f else 1.0)
        return c + V(r * np.sin(t) * np.cos(p), r * np.sin(t) * np.sin(p), r * np.cos(t))

    return surf(P, (0.001, PI - 0.001), (0, TAU), col, op, res, 0.6, 0.35)


def fib(n):
    out = []
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        r = np.sqrt(1 - z * z)
        a = PI * (3 - np.sqrt(5)) * i
        out.append(V(r * np.cos(a), r * np.sin(a), z))
    return out


def root(f, lo, hi, n=50):
    """bisection for a decreasing function f"""
    for _ in range(n):
        m = 0.5 * (lo + hi)
        if f(m) > 0:
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi)


def disc_pot(rho, z, a=1.0, n=96):
    """potential over V above a disc of radius a held at V in a grounded plane (solid angle over 2 pi),
    integrating analytically along rays drawn in the plane from the foot of the field point"""
    rho = max(float(rho), 0.0)
    z = max(float(z), 1e-6)
    if rho < a:
        ps = (np.arange(n) + 0.5) * TAU / n
        s = -rho * np.cos(ps) + np.sqrt(a * a - (rho * np.sin(ps)) ** 2)
        return float(np.mean(1 - z / np.sqrt(z * z + s * s)))
    # outside the disc: only directions within asin(a/rho) of the centre cross it
    half = np.arcsin(min(1.0, a / rho))
    u = (np.arange(n) + 0.5) / n * PI - PI / 2          # substitution removes the end point square root
    ps = half * np.sin(u)
    d = np.sqrt(np.clip(a * a - (rho * np.sin(ps)) ** 2, 0, None))
    s1, s2 = rho * np.cos(ps) - d, rho * np.cos(ps) + d
    val = z / np.sqrt(z * z + s1 * s1) - z / np.sqrt(z * z + s2 * s2)
    return float(np.sum(val * half * np.cos(u)) * (PI / n) / TAU)
