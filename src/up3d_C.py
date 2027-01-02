"""3D drawing helpers and narrator placement for the multipole lecture and its practice video."""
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

    def narrator(self, pose, text, corner=DR, side=LEFT, size=0.55):
        om = Omega(pose).scale(size).to_corner(corner, buff=0.25)
        b = bubble(text, om, side=side, font_size=22)
        return self.fix(om), self.fix(b)


def V(*p):
    return np.array(p, dtype=float)


def line3(a, b, col=WHITE, w=4, op=1.0):
    return Line(V(*a), V(*b), color=col, stroke_width=w, stroke_opacity=op)


def path3(pts, col=BLUEc, w=2.5, op=1.0):
    m = VMobject(color=col, stroke_width=w, stroke_opacity=op)
    m.set_points_as_corners([V(*p) for p in pts])
    return m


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


def spheroid(c, b, a, col=GLD, op=0.35, res=(10, 20), phis=(0, TAU)):
    """surface of revolution with semi axis a along z and b across"""
    c = V(*c)
    return surf(lambda t, p: c + V(b * np.sin(t) * np.cos(p), b * np.sin(t) * np.sin(p), a * np.cos(t)),
                (0.001, PI - 0.001), phis, col, op, res)


def ang_surf(c, f, scale, pos=REDc, neg=BLUEc, op=0.75, res=(16, 20)):
    """radius = |f(theta)|, coloured by the sign of f"""
    c = V(*c)

    def P(t, p):
        r = scale * abs(f(t))
        return c + V(r * np.sin(t) * np.cos(p), r * np.sin(t) * np.sin(p), r * np.cos(t))

    s = surf(P, (0.001, PI - 0.001), (0, TAU), pos, op, res, 0.5, 0.35)
    nu, nv = res
    for i, face in enumerate(s.submobjects):
        t = 0.001 + (PI - 0.002) * (i // nv + 0.5) / nu
        col = pos if f(t) >= 0 else neg
        face.set_fill(col, op)
        face.set_stroke(col, opacity=0.35)
    return s


def trace3(F, p0, stop, step=0.05, nmax=300):
    p = V(*p0)
    pts = [p.copy()]
    for _ in range(nmax):
        v = F(p)
        k = p + 0.5 * step * v / np.linalg.norm(v)
        v = F(k)
        p = p + step * v / np.linalg.norm(v)
        if stop(p):
            break
        pts.append(p.copy())
    return pts


def fib(n):
    out = []
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        r = np.sqrt(1 - z * z)
        a = PI * (3 - np.sqrt(5)) * i
        out.append(V(r * np.cos(a), r * np.sin(a), z))
    return out


def key(m):
    """mark a picture the narrator must never cover"""
    m.important = True
    return m


def H(name):
    """scene title of the practice video"""
    t = ttl(name)
    if t.width > 13.2:
        t.scale_to_fit_width(13.2)
    return t
