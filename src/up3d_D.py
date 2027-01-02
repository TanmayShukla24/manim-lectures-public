"""3D drawing helpers and narrator placement for the basic laws lecture and its practice video."""
from ph import *
from omega import Omega, bubble


class Up3D:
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

    def flat(self, *ms):
        """titles, equations and notes: flat on the screen"""
        for m in ms:
            self.fix(m)
        return ms[0] if len(ms) == 1 else ms

    def ask(self, text, pose="curious", at=(5.9, -2.9), side=LEFT, size=0.5):
        """Omega with a speech bubble, both flat on the screen"""
        om = Omega(pose).scale(size).move_to(np.array([at[0], at[1], 0.0]))
        b = bubble(text, om, side=side, font_size=22)
        return self.fix(om), self.fix(b)


def V(*p):
    return np.array(p, dtype=float)


def key(m):
    """mark a picture the narrator must never cover"""
    m.important = True
    return m


def line3(a, b, col=WHITE, w=4, op=1.0):
    return Line(V(*a), V(*b), color=col, stroke_width=w, stroke_opacity=op)


def path3(pts, col=BLUEc, w=2.5, op=1.0):
    m = VMobject(color=col, stroke_width=w, stroke_opacity=op)
    m.set_points_as_corners([V(*p) for p in pts])
    return m


def ring3(c, r, u=(1, 0, 0), v=(0, 1, 0), col=WHITE, w=3, op=1.0, n=48):
    """circle of radius r in the plane spanned by u and v"""
    c, u, v = V(*c), V(*u), V(*v)
    return path3([c + r * (np.cos(t) * u + np.sin(t) * v) for t in np.linspace(0, TAU, n)], col, w, op)


def head3(tip, direction, col, size=0.18):
    """arrow head made of two crossed triangles, visible from any side"""
    d = V(*direction)
    d = d / np.linalg.norm(d)
    a = np.cross(d, V(0, 0, 1) if abs(d[2]) < 0.9 else V(1, 0, 0))
    a /= np.linalg.norm(a)
    b = np.cross(d, a)
    tip = V(*tip)
    base = tip - size * d
    g = VGroup()
    for s in (a, b):
        t = VMobject(stroke_width=0).set_points_as_corners([tip, base + 0.45 * size * s, base - 0.45 * size * s, tip])
        g.add(t.set_fill(col, 1))
    return g


def arrow3(a, b, col=WHITE, w=4, size=0.18):
    a, b = V(*a), V(*b)
    d = b - a
    L = np.linalg.norm(d)
    size = min(size, 0.5 * L)
    return VGroup(line3(a, b - d / L * size * 0.8, col, w), head3(b, d, col, size))


def cloud3(pts, col=GLD, w=5, op=0.7):
    """a point cloud: very short round capped strokes, which look the same from every side"""
    g = VGroup()
    for p in pts:
        m = Line(V(*p), V(*p) + V(0.006, 0, 0.006), color=col, stroke_width=w, stroke_opacity=op)
        m.set_cap_style(CapStyleType.ROUND)
        g.add(m)
    return g


def surf(f, ur, vr, col=BLUEc, op=0.4, res=(10, 20), sw=0.6, sop=0.5):
    s = Surface(lambda u, v: V(*f(u, v)), u_range=list(ur), v_range=list(vr), resolution=res,
                checkerboard_colors=False, fill_color=col, fill_opacity=op, stroke_color=col, stroke_width=sw)
    s.set_stroke(opacity=sop)
    return s


def sphere3(R, col=GREY_B, op=0.08, res=(8, 16), th=(0.001, PI - 0.001), c=(0, 0, 0), sop=0.45):
    c = V(*c)
    return surf(lambda t, p: c + R * V(np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)),
                th, (0, TAU), col, op, res, 0.8, sop)


def disc3(R, z, col=GREY_B, op=0.35, res=(2, 24), axis="z"):
    def f(r, p):
        if axis == "x":
            return (z, r * np.cos(p), r * np.sin(p))
        return (r * np.cos(p), r * np.sin(p), z)
    return surf(f, (0.001, R), (0, TAU), col, op, res, 0.8, 0.5)


def fib(n):
    out = []
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        r = np.sqrt(1 - z * z)
        a = PI * (3 - np.sqrt(5)) * i
        out.append(V(r * np.cos(a), r * np.sin(a), z))
    return out


def radial3(r0, r1, n=18, col=EC, inward=False, w=3.5, size=0.18):
    g = VGroup()
    for u in fib(n):
        g.add(arrow3(r1 * u, r0 * u, col, w, size) if inward else arrow3(r0 * u, r1 * u, col, w, size))
    return g
