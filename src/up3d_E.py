"""3D drawing helpers and narrator placement for the boundary value lecture and its practice video."""
from manim import *
import numpy as np
from omega import Omega, bubble

__all__ = ["Up3D", "V3", "surf", "shell", "path3", "arrow3", "dots3", "ramp", "fib3", "sign_col", "keep"]


class Up3D:
    """mix in before ThreeD: places the 3D origin at a chosen screen point; flat (fixed) items never move"""

    def look(self, phi, theta, at=(0.0, 0.0), zoom=1.0):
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

    def pin(self, *mobs):
        """fix several flat items on the screen at once"""
        for m in mobs:
            self.fix(m)

    def ask(self, pose, text, corner=DR, side=LEFT, size=0.46):
        om = Omega(pose).scale(size).to_corner(corner, buff=0.22)
        b = bubble(text, om, side=side, font_size=22)
        return self.fix(om), self.fix(b)


def V3(x=0.0, y=0.0, z=0.0):
    return np.array([x, y, z], dtype=float)


def keep(m):
    """mark a picture the narrator must never cover"""
    m.important = True
    return m


def ramp(x, lo="#58C4DD", mid="#6b6f7d", hi="#FF6B6B"):
    """colour for a value between -1 and 1"""
    x = float(np.clip(x, -1, 1))
    return interpolate_color(ManimColor(mid), ManimColor(hi if x > 0 else lo), abs(x))


def surf(f, ur, vr, col="#58C4DD", op=0.4, res=(10, 16), sw=0.5, sop=0.4, colfn=None):
    """low resolution surface; colfn(u, v) gives the colour of each face"""
    s = Surface(lambda u, v: V3(*f(u, v)), u_range=list(ur), v_range=list(vr), resolution=res,
                checkerboard_colors=False, fill_color=col, fill_opacity=op, stroke_color=col, stroke_width=sw)
    s.set_stroke(opacity=sop)
    if colfn:
        nu, nv = res
        for i, face in enumerate(s.submobjects):
            u = ur[0] + (ur[1] - ur[0]) * (i // nv + 0.5) / nu
            v = vr[0] + (vr[1] - vr[0]) * (i % nv + 0.5) / nv
            c = colfn(u, v)
            face.set_fill(c, op)
            face.set_stroke(c, opacity=sop)
    return s


def shell(R, c=(0, 0, 0), col="#BBBBBB", op=0.14, res=(9, 16), colfn=None, th=(0.001, PI - 0.001), ph=(0, TAU), sop=0.4):
    """sphere (or a band of it); R may be a number or a function of (theta, phi)"""
    c = V3(*c)
    rad = R if callable(R) else (lambda t, p: R)
    return surf(lambda t, p: c + rad(t, p) * V3(np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)),
                th, ph, col, op, res, 0.5, sop, colfn)


def path3(pts, col=WHITE, w=3.0, op=1.0, piece=4):
    """a curve in space, cut into short pieces so that surfaces can hide it"""
    pts = [V3(*p) for p in pts]
    if len(pts) == 2:
        a, b = pts
        pts = [a + (b - a) * s for s in np.linspace(0, 1, piece + 1)]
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


def arrow3(a, b, col=WHITE, w=4, size=0.18):
    """shaft plus two crossed triangles, visible from any side"""
    a, b = V3(*a), V3(*b)
    d = b - a
    L = np.linalg.norm(d)
    u = d / L
    size = min(size, 0.55 * L)
    n1 = np.cross(u, V3(0, 0, 1) if abs(u[2]) < 0.9 else V3(1, 0, 0))
    n1 /= np.linalg.norm(n1)
    n2 = np.cross(u, n1)
    base = b - u * size
    g = VGroup(path3([a, base], col, w, piece=2))
    for n in (n1, n2):
        tri = VMobject(stroke_width=0)
        tri.set_points_as_corners([b, base + 0.45 * size * n, base - 0.45 * size * n, b])
        tri.set_fill(col, 1)
        tri.shade_in_3d = True
        g.add(tri)
    return g


def dots3(pts, col="#F2D16B", w=10, op=1.0):
    """round dots (very short strokes), which look the same from every side; col may be a list"""
    g = VGroup()
    for i, p in enumerate(pts):
        m = Line(V3(*p), V3(*p) + V3(0.006, 0, 0.006))
        m.set_stroke(col[i] if isinstance(col, list) else col, w, opacity=op)
        m.set_cap_style(CapStyleType.ROUND)
        m.shade_in_3d = True
        g.add(m)
    return g


def sign_col(v):
    return "#FF6B6B" if v > 0 else "#58C4DD"


def fib3(n):
    """n directions spread evenly over the sphere"""
    out = []
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        r = np.sqrt(1 - z * z)
        a = PI * (3 - np.sqrt(5)) * i
        out.append(V3(r * np.cos(a), r * np.sin(a), z))
    return out
