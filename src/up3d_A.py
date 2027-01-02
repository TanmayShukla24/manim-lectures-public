"""3D helpers for the images lecture and its question video (own module, no scene methods)."""
from manim import *
import numpy as np

BASE = "#1b2230"


def cam3(sc, phi, theta, ox=0.0, oy=0.0, zoom=1.0):
    """set the camera and put the 3D origin at screen position (ox, oy); flat (fixed) items are not moved"""
    sc.view(phi, theta, zoom)
    cam = sc.camera
    plain = ThreeDCamera.project_points

    def moved(points):
        out = np.array(plain(cam, points), dtype=float)
        out[:, 0] += ox
        out[:, 1] += oy
        return out

    cam.project_points = moved


def V3(x=0.0, y=0.0, z=0.0):
    return np.array([x, y, z], dtype=float)


def mix(c0, c1, t):
    return interpolate_color(ManimColor(c0), ManimColor(c1), float(np.clip(t, 0, 1)))


def surf(fn, ur, vr, res=(12, 20), col=GREY_B, op=0.5, colfn=None, sw=0.4):
    """surface with low resolution; colfn(point) gives (color, opacity) for each face"""
    s = Surface(fn, u_range=list(ur), v_range=list(vr), resolution=res, checkerboard_colors=False,
                fill_color=col, fill_opacity=op, stroke_color=col, stroke_width=sw, stroke_opacity=0.35)
    if colfn:
        for f in s:
            c, o = colfn(f.get_center())
            f.set_fill(c, o)
            f.set_stroke(c, sw, opacity=0.3 * o)
    return s


def ball3(c, R, colfn=None, col=GREY_B, op=0.45, res=(12, 20), axis="z", th=(0.001, PI - 0.001), ph=(0.0, TAU)):
    """sphere (or part) around c; th is the polar angle from the chosen axis, ph the azimuth"""
    def fn(t, p):
        a, b, h = R * np.sin(t) * np.cos(p), R * np.sin(t) * np.sin(p), R * np.cos(t)
        v = V3(a, b, h) if axis == "z" else V3(h, a, b)
        return c + v

    return surf(fn, th, ph, res, col, op, colfn)


def path(pts, col, w=2.5, piece=5, op=1.0):
    """a curve in space, cut into short pieces so that surfaces hide it correctly"""
    g = VGroup()
    pts = [np.array(p, dtype=float) for p in pts]
    i = 0
    while i < len(pts) - 1:
        sel = pts[i:i + piece + 1]
        m = VMobject()
        m.set_points_as_corners(sel)
        m.set_stroke(col, w, opacity=op)
        m.set_fill(opacity=0)
        m.shade_in_3d = True
        g.add(m)
        i += piece
    return g


def trace(F, p0, sgn=1, h=0.05, n=500, stop=None, every=3):
    p = np.array(p0, dtype=float)
    pts = [p.copy()]
    for _ in range(n):
        v = F(p)
        L = np.linalg.norm(v)
        if L < 1e-9:
            break
        q = p + sgn * h * 0.5 * v / L
        v2 = F(q)
        p = p + sgn * h * v2 / (np.linalg.norm(v2) + 1e-12)
        pts.append(p.copy())
        if stop and stop(p):
            break
    sel = pts[::every]
    if not np.allclose(sel[-1], pts[-1]):
        sel.append(pts[-1])
    return sel


def coul(charges):
    def F(p):
        E = np.zeros(3)
        for pos, q in charges:
            d = p - pos
            E += q * d / (np.linalg.norm(d) ** 3 + 1e-12)
        return E

    return F


def fib(n):
    """n directions spread evenly over the sphere"""
    ga = PI * (3 - np.sqrt(5))
    out = []
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        r = np.sqrt(1 - z * z)
        out.append(V3(z, r * np.cos(ga * i), r * np.sin(ga * i)))
    return out


def arrow(a, b, col, w=3.5, tl=0.16):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    d = b - a
    L = np.linalg.norm(d)
    u = d / L
    n1 = np.cross(u, V3(0, 0, 1))
    if np.linalg.norm(n1) < 0.1:
        n1 = np.cross(u, V3(1, 0, 0))
    n1 /= np.linalg.norm(n1)
    n2 = np.cross(u, n1)
    t = min(tl, 0.6 * L)
    base = b - u * t
    g = VGroup(path([a, base], col, w))
    for n in (n1, n2):
        tri = Polygon(b, base + n * t * 0.45, base - n * t * 0.45, color=col, stroke_width=0).set_fill(col, 1)
        tri.shade_in_3d = True
        g.add(tri)
    return g


def dot(p, col, r=0.17):
    return Dot3D(point=p, radius=r, color=col, resolution=(8, 8))


def charge(p, q, r=0.17):
    return dot(p, "#FF6B6B" if q > 0 else "#58C4DD", r)


def lab(sc, tex, pos, col=WHITE, fs=28):
    """label that sits at a point in space but always faces the viewer"""
    m = MathTex(tex, font_size=fs, color=col).move_to(pos)
    return sc.face(m)
