"""3D and narrator helpers for the Laplace lecture (part 2) and its question video."""
from manim import *
import numpy as np
from common import cont, P2, GRNc
from omega import Omega, bubble


def unit(th, ph):
    return np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])


def s2w(sx, sy, phi, theta):
    """the world vector that appears as the screen offset (sx, sy) for camera angles in degrees"""
    p, t = phi * DEGREES, theta * DEGREES
    right = np.array([-np.sin(t), np.cos(t), 0.0])
    up = np.array([-np.cos(p) * np.cos(t), -np.cos(p) * np.sin(t), np.sin(p)])
    return sx * right + sy * up


def surf(func, u, v, res, col, op=0.5, sw=0.6, sop=0.6):
    s = Surface(func, u_range=list(u), v_range=list(v), resolution=res, checkerboard_colors=False)
    s.set_fill(col, opacity=op)
    s.set_stroke(col, width=sw, opacity=sop)
    return s


def pline(pts, col, w=3):
    m = VMobject(color=col, stroke_width=w)
    m.set_points_as_corners([np.array(p, dtype=float) for p in pts])
    return m


def arrow3(a, b, col, w=4, tip=0.24):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    d = b - a
    d = d / np.linalg.norm(d)
    side = np.cross(d, [0.0, 0.0, 1.0])
    if np.linalg.norm(side) < 1e-3:
        side = np.array([1.0, 0.0, 0.0])
    side = side / np.linalg.norm(side)
    other = np.cross(d, side)
    base = b - tip * d
    g = VGroup(Line(a, base, color=col, stroke_width=w))
    for s in (side, other):
        t = Polygon(b, base + 0.4 * tip * s, base - 0.4 * tip * s, color=col, stroke_width=1).set_fill(col, 1)
        g.add(t)
    return g


class Up3D:
    """mixin, used with ThreeD; the world origin is kept at a chosen screen point while the camera turns"""

    def _offset(self, at):
        """shift the projected 3D picture on screen; fixed mobjects (titles, equations) do not move.
        The camera frame_center is left alone because moving it would drag the fixed mobjects too."""
        c = self.camera
        if not hasattr(c, "_off"):
            orig = c.project_points

            def moved(points):
                p = orig(points)
                p[:, 0] += c._off[0]
                p[:, 1] += c._off[1]
                return p

            c.project_points = moved
        c._off = np.array(at, dtype=float)

    def cam(self, phi, theta, at=(0.0, 0.0), zoom=1.0):
        self.view(phi, theta, zoom=zoom)
        self._offset(at)

    def swing(self, secs, phi, theta, zoom=1.0):
        return self.go(secs, phi, theta, zoom)

    def hud(self, *mobs):
        for m in mobs:
            self.fix(m)
        return mobs[0] if len(mobs) == 1 else mobs

    def lab3(self, tex, pos, col=WHITE, fs=28):
        return self.face(MathTex(tex, font_size=fs, color=col).move_to(np.array(pos, dtype=float)))

    def omg(self, pose="curious", at=(6.1, -3.25), s=0.45):
        om = Omega(pose, look=(-0.7, 0.4)).scale(s).move_to(P2(*at))
        return self.fix(om)

    def ask(self, text, om, side=LEFT):
        return self.fix(bubble(text, om, side=side, font_size=23))

    def clear(self, rt=0.8):
        super().clear(rt)
        self.cam(0, -90)
