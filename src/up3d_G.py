"""3D and narrator helpers for the Laplace lecture, rectangular coordinates part."""
from ph import *
from omega import Omega


class Up3G:
    """mix in before ThreeD: the 3D picture is drawn around a chosen screen point; the frame never moves"""

    def look(self, phi, theta, at=(0.0, 0.0), zoom=1.0):
        cam = self.camera
        if not hasattr(cam, "_off_g"):
            plain = cam.project_points
            cam.project_points = lambda pts: plain(pts) + cam._off_g
        cam._off_g = np.array([at[0], at[1], 0.0])
        self.view(phi, theta, zoom)

    def clear(self, rt=0.8):
        super().clear(rt)
        if hasattr(self.camera, "_off_g"):
            self.camera._off_g = np.zeros(3)
        self.view(0, -90)

    def hud(self, *mobs):
        for m in mobs:
            self.fix(m)

    def lab3(self, tex, pos, col=WHITE, fs=28):
        return self.face(MathTex(tex, font_size=fs, color=col).move_to(np.array(pos, dtype=float)))

    def asker(self, text, at=(6.35, -3.25), pose="curious"):
        """Omega in a low corner with its speech bubble to the left of it (not above)"""
        om = Omega(pose, look=(-0.7, 0.2)).scale(0.4).move_to(P2(*at))
        t = Text(text, font_size=22, color=WHITE)
        e = Ellipse(width=t.width + 0.8, height=t.height + 0.55).set_stroke(WHITE, 3).set_fill("#0d1117", 0.95)
        e.next_to(om, LEFT, buff=0.3).shift(UP * 0.1)
        t.move_to(e)
        tip = om.get_left() + LEFT * 0.04
        base = e.get_right() + LEFT * 0.12
        tail = VMobject().set_points_as_corners([base + UP * 0.12, tip, base + DOWN * 0.12])
        tail.set_stroke(WHITE, 3).set_fill("#0d1117", 0.95)
        b = VGroup(e, tail, t)
        b.is_narrator = True
        return om, b


def V3(*p):
    return np.array(p, dtype=float)


def surf(f, ur, vr, col=BLUEc, op=0.55, res=(12, 12), sw=0.6, sop=0.5):
    s = Surface(lambda u, v: V3(*f(u, v)), u_range=list(ur), v_range=list(vr), resolution=res,
                checkerboard_colors=False)
    s.set_fill(col, opacity=op)
    s.set_stroke(col, width=sw, opacity=sop)
    return s


def recolour(s, f, ur, vr, res, cols, op=0.65):
    """colour each face of a surface by the value f(u, v) at its centre; cols(value) -> colour"""
    nu, nv = res
    for i, face in enumerate(s.submobjects):
        u = ur[0] + (ur[1] - ur[0]) * (i // nv + 0.5) / nu
        v = vr[0] + (vr[1] - vr[0]) * (i % nv + 0.5) / nv
        col = cols(f(u, v))
        face.set_fill(col, op)
        face.set_stroke(col, opacity=0.4)
    return s


def path3(pts, col=PHI, w=3):
    m = VMobject(color=col, stroke_width=w)
    m.set_points_as_corners([V3(*p) for p in pts])
    return m


def quad(a, b, c, d, col=GREY_B, op=0.3, sw=2):
    m = VMobject(color=col, stroke_width=sw)
    m.set_points_as_corners([V3(*a), V3(*b), V3(*c), V3(*d), V3(*a)])
    return m.set_fill(col, op)
