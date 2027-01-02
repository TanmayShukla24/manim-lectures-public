"""3D pictures for the magnetic multipole lecture and its practice video."""
from up3d_I import *


class Up3K(Up3I):
    def hud(self, *mobs):
        """keep flat on the screen; returns the first object"""
        for m in mobs:
            self.fix(m)
        return mobs[0]


def _frame(normal):
    n = V(*normal)
    n = n / np.linalg.norm(n)
    u = np.cross(V(0, 1, 0) if abs(n[1]) < 0.9 else V(0, 0, 1), n)
    u /= np.linalg.norm(u)
    return n, u, np.cross(n, u)


def ring(c, R, normal=(0, 0, 1), col=RHO, w=5, n=40):
    """a circle in space, counterclockwise about `normal`"""
    _, u, v = _frame(normal)
    return path3([V(*c) + R * (np.cos(t) * u + np.sin(t) * v) for t in np.linspace(0, TAU, n + 1)], col, w)


def ring_heads(c, R, normal=(0, 0, 1), col=RHO, k=3, size=0.2, phase=0.5):
    _, u, v = _frame(normal)
    return VGroup(*[head3(V(*c) + R * (np.cos(t) * u + np.sin(t) * v), -np.sin(t) * u + np.cos(t) * v, col, size)
                    for t in phase + np.linspace(0, TAU, k, endpoint=False)])


def loop3d(c, R, normal=(0, 0, 1), col=RHO, w=5, k=3):
    return VGroup(ring(c, R, normal, col, w), ring_heads(c, R, normal, col, k))


def loop_field(loops, n=72):
    """Biot-Savart field (arbitrary units) of circular loops given as (centre, radius, normal, current)"""
    mids, dls = [], []
    t = np.linspace(0, TAU, n + 1)
    for c, R, normal, cur_ in loops:
        _, u, v = _frame(normal)
        pts = V(*c) + R * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * v)
        mids.append((pts[1:] + pts[:-1]) / 2)
        dls.append(cur_ * (pts[1:] - pts[:-1]))
    mids, dls = np.vstack(mids), np.vstack(dls)

    def F(p):
        r = p - mids
        d = np.linalg.norm(r, axis=1) + 1e-9
        return (np.cross(dls, r) / d[:, None] ** 3).sum(axis=0)
    return F


def field_line(F, p0, inside, step=0.08, nmax=160, col=BC, w=2.5, both=False, op=1.0):
    """field line through p0, followed while inside(p); with an arrow head in the middle"""
    stop = lambda p: not inside(p)
    pts = trace3(F, p0, stop, step, nmax)
    if both:
        back = trace3(lambda p: -F(p), p0, stop, step, nmax)
        pts = back[::-1] + pts[1:]
    sel = pts[::2] + ([pts[-1]] if len(pts) % 2 == 0 else [])
    i = len(pts) // 2
    return VGroup(path3(sel, col, w, op), head3(pts[i], pts[min(i + 1, len(pts) - 1)] - pts[i - 1], col, 0.17))


def dipole3(c, sizes=(1.0, 1.7), phis=(0, PI / 3, 2 * PI / 3, PI, 4 * PI / 3, 5 * PI / 3), col=BC, w=2.5, rmax=3.0):
    """field lines of a point dipole along +z: r = C sin^2(theta), heads pointing along B"""
    c = V(*c)
    g = VGroup()
    for C in sizes:
        for ph_ in phis:
            def P(t):
                r = C * np.sin(t) ** 2
                return c + V(r * np.sin(t) * np.cos(ph_), r * np.sin(t) * np.sin(ph_), r * np.cos(t))
            ts = [t for t in np.linspace(0.1, PI - 0.1, 60) if np.linalg.norm(P(t) - c) <= rmax]
            if len(ts) < 4:
                continue
            i = len(ts) // 2
            # outside the source B runs from the north pole round to the south pole (theta increasing)
            g.add(VGroup(path3([P(t) for t in ts], col, w), head3(P(ts[i]), P(ts[i + 1]) - P(ts[i - 1]), col, 0.16)))
    return g


def shell(c, R, col=GREY_B, op=0.08, res=(8, 16), sop=0.35):
    c = V(*c)
    return surf(lambda t, p: c + R * V(np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)),
                (0.001, PI - 0.001), (0, TAU), col, op, res, 0.5, sop)
