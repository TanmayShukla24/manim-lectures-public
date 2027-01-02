"""3D helpers for the magnetostatic boundary value lecture and its practice video."""
from up3d_C import *
import contourpy


class Up3I(Up3D):
    def hud(self, *mobs):
        for m in mobs:
            self.fix(m)

    def tag(self, tex, pos, col=WHITE, fs=28):
        """a maths label in space that faces the viewer"""
        return self.face(MathTex(tex, font_size=fs, color=col).move_to(V(*pos)))


def curves3(fn, levels, ur, vr, maps, col=REDc, w=2.5, op=1.0, n=170):
    """level lines of fn(u, v), drawn in space once for every map (u, v) -> point"""
    us = np.linspace(ur[0], ur[1], n)
    vs = np.linspace(vr[0], vr[1], n)
    U, W = np.meshgrid(us, vs)
    with np.errstate(all="ignore"):
        Z = np.ma.masked_invalid(fn(U, W))
    gen = contourpy.contour_generator(us, vs, Z)
    found = [ln for lv in levels for ln in gen.lines(lv) if len(ln) > 8]
    out = VGroup()
    for mp in maps:
        for ln in found:
            pts = list(ln[::3])
            if not np.allclose(pts[-1], ln[-1]):
                pts.append(ln[-1])
            out.add(path3([mp(a, b) for a, b in pts], col, w, op))
    return out


def meridian(angle):
    """(radius, height) -> the half plane pair at this angle about the z axis"""
    return lambda s, z: (s * np.cos(angle), s * np.sin(angle), z)


def circle3(r, z=0.0, col=RHO, w=4, op=1.0, n=48):
    return path3([(r * np.cos(t), r * np.sin(t), z) for t in np.linspace(0, TAU, n + 1)], col, w, op)


def heads3(r, z=0.0, col=RHO, k=4, sense=1, size=0.22, phase=0.4):
    """arrow heads running round a circle about the z axis"""
    return VGroup(*[head3((r * np.cos(t), r * np.sin(t), z), (-sense * np.sin(t), sense * np.cos(t), 0), col, size)
                    for t in phase + np.linspace(0, TAU, k, endpoint=False)])


def panel(pts, col=GREY_B, op=0.25, sw=1.5):
    m = VMobject(color=col, stroke_width=sw)
    m.set_points_as_corners([V(*p) for p in pts] + [V(*pts[0])])
    return m.set_fill(col, op)


def shade(s, res, value, pos=REDc, neg=BLUEc, lo=0.12, hi=0.7):
    """colour the faces of a surface by value(i_u, i_v) in [-1, 1], index fractions of the parameter ranges"""
    nu, nv = res
    for i, face in enumerate(s.submobjects):
        v = value((i // nv + 0.5) / nu, (i % nv + 0.5) / nv)
        col = pos if v >= 0 else neg
        face.set_fill(col, lo + (hi - lo) * min(1.0, abs(v)))
        face.set_stroke(col, opacity=0.3)
    return s
