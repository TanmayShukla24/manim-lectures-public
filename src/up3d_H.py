"""3D pictures for the polarization lecture and its practice video."""
from ph import *
from up3d_C import V, line3, path3, arrow3, cloud3, surf, head3, fib, key


def colour_faces(s, pick, op):
    """recolour the faces of a surface by the position of their centre"""
    for f in s.submobjects:
        col = pick(f.get_center())
        f.set_fill(col, op)
        f.set_stroke(col, opacity=0.5)
    return s


def bound_boxes():
    """illustrative: dipoles straddling the two x faces of a cube, longer on the right"""
    h = 0.85
    box_ = VGroup()
    for a in (-h, h):
        for b in (-h, h):
            box_.add(line3((-h, a, b), (h, a, b), GREY_B, 2.5), line3((a, -h, b), (a, h, b), GREY_B, 2.5),
                     line3((a, b, -h), (a, b, h), GREY_B, 2.5))
    rods, plus, minus = VGroup(), [], []
    for x, L, grid in ((-h, 0.34, (-0.4, 0.4)), (h, 0.62, (-0.56, 0.0, 0.56))):
        for y in grid:
            for z in grid:
                rods.add(line3((x - L / 2, y, z), (x + L / 2, y, z), GREY_A, 2.5))
                minus.append((x - L / 2, y, z))
                plus.append((x + L / 2, y, z))
    return box_, VGroup(rods, cloud3(plus, REDc, 11, 1.0), cloud3(minus, BLUEc, 11, 1.0))


def charge_sphere(R=1.15, n=130):
    """surface charge proportional to cos(angle from the x axis): colour is sign, dot size is magnitude"""
    shell = surf(lambda t, p: (R * np.sin(t) * np.cos(p), R * np.sin(t) * np.sin(p), R * np.cos(t)),
                 (0.001, PI - 0.001), (0, TAU), GREY_B, 0.08, (8, 16), 0.6, 0.35)
    dots = VGroup()
    for u in fib(n):
        c = u[0]
        if abs(c) > 0.12:
            dots.add(cloud3([R * u], REDc if c > 0 else BLUEc, 3 + 12 * abs(c), 0.95))
    return VGroup(shell, dots)


def orient_dirs(x, n=240, R=1.6):
    """n directions drawn evenly from the weight exp(x cos theta); the field is along z"""
    pts = []
    az = np.random.RandomState(5).uniform(0, TAU, n)
    for i in range(n):
        u = (i + 0.5) / n
        c = 1 - 2 * u if x == 0 else np.log(np.exp(-x) + u * (np.exp(x) - np.exp(-x))) / x
        s = np.sqrt(max(0.0, 1 - c * c))
        a = az[i]
        pts.append((R * s * np.cos(a), R * s * np.sin(a), R * c))
    return cloud3(pts, GLD, 7, 0.9)


def micro_average():
    """potential of a jittered array of small dipoles in an applied field (illustrative),
    and the same function smoothed with a Gaussian. Returns (rough, smooth, molecule positions)."""
    rng = np.random.RandomState(4)
    mols = [(0.72 * i + 0.36 + rng.uniform(-0.08, 0.08), 0.72 * j + 0.36 + rng.uniform(-0.08, 0.08))
            for i in range(-6, 6) for j in range(-5, 5)]
    step = 0.04
    xs = np.arange(-4.0, 4.0 + step / 2, step)
    ys = np.arange(-3.2, 3.2 + step / 2, step)
    Xg, Yg = np.meshgrid(xs, ys)
    Z = -0.22 * Xg
    for mx, my in mols:
        dx, dy = Xg - mx, Yg - my
        Z = Z + 0.028 * dx / (dx * dx + dy * dy + 0.15 ** 2) ** 1.5
    k = np.exp(-0.5 * (np.arange(-30, 31) * step / 0.4) ** 2)
    k /= k.sum()
    S = np.apply_along_axis(lambda r: np.convolve(r, k, mode="same"), 1, Z)
    S = np.apply_along_axis(lambda r: np.convolve(r, k, mode="same"), 0, S)

    def look_up(A):
        # bilinear: Surface differentiates the function, so it must be continuous
        def f(x, y):
            u, v = (x - xs[0]) / step, (y - ys[0]) / step
            i, j = int(u), int(v)
            u, v = u - i, v - j
            return float((1 - v) * ((1 - u) * A[j, i] + u * A[j, i + 1]) + v * ((1 - u) * A[j + 1, i] + u * A[j + 1, i + 1]))
        return f

    shown = [m for m in mols if abs(m[0]) < 2.2 and abs(m[1]) < 1.5]
    return look_up(Z), look_up(S), shown


def height(f, xr, yr, res, col=BLUEc, op=0.45, k=1.0, s=1.0, sop=0.55):
    """surface z = k f(x, y), drawn with horizontal scale s"""
    return surf(lambda x, y: (s * x, s * y, k * f(x, y)), xr, yr, col, op, res, 0.6, sop)


def sphere_phi(x, y, kap=4.0, a=1.3):
    """potential of a dielectric sphere in a unit uniform field along x, in a plane through the axis"""
    r = np.hypot(x, y)
    if r < a:
        return -3.0 / (kap + 2.0) * x
    return -x + (kap - 1.0) / (kap + 2.0) * a ** 3 * x / r ** 3


def lattice(a=1.25):
    """simple cubic lattice of 27 sites with equal dipoles; the centre site is left empty"""
    edges, dips = VGroup(), VGroup()
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            edges.add(line3((-a, i * a, j * a), (a, i * a, j * a), GREY_D, 2),
                      line3((i * a, -a, j * a), (i * a, a, j * a), GREY_D, 2),
                      line3((i * a, j * a, -a), (i * a, j * a, a), GREY_D, 2))
    u = V(1, 0, 2) / np.sqrt(5)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            for k in (-1, 0, 1):
                if (i, j, k) != (0, 0, 0):
                    p = a * V(i, j, k)
                    dips.add(arrow3(p - 0.22 * u, p + 0.22 * u, WHITE, 3.5, 0.13))
    return edges, dips


# ---- practice video ------------------------------------------------------------
def tube_side(R, z0, z1, col, op, phis=(0, TAU), axis="z", res=(2, 20)):
    def f(t, p):
        if axis == "x":
            return (t, R * np.cos(p), R * np.sin(p))
        return (R * np.cos(p), R * np.sin(p), t)
    return surf(f, (z0, z1), phis, col, op, res, 0.6, 0.45)


def flat_ring(r0, r1, col, op, a0=0.0, a1=TAU, plane="xz", res=(2, 20), sop=0.4, shift=0.0):
    """annular sector in one of the coordinate planes"""
    def f(r, t):
        c, s = r * np.cos(t), r * np.sin(t)
        if plane == "xz":
            return (c, shift, s)
        if plane == "xy":
            return (c, s, shift)
        return (shift, c, s)
    return surf(f, (r0, r1), (a0, a1), col, op, res, 0.5, sop)


def cyl_charge(col, z):
    """uniformly charged cylinder along x, axis lifted to height z"""
    side = tube_side(1.2, -1.7, 1.7, col, 0.2, axis="x")
    rim = VGroup(*[path3([(x, 1.2 * np.cos(t), 1.2 * np.sin(t)) for t in np.linspace(0, TAU, 49)], col, 4)
                   for x in (-1.7, 1.7)])
    return VGroup(side, rim).shift(OUT * z)


def shell_cut():
    """spherical shell with the front half removed, with its bound charges"""
    a, b = 0.9, 2.0
    outer = surf(lambda t, p: (b * np.sin(t) * np.cos(p), b * np.sin(t) * np.sin(p), b * np.cos(t)),
                 (0.001, PI - 0.001), (0, PI), GREY_B, 0.12, (10, 10), 0.6, 0.35)
    inner = surf(lambda t, p: (a * np.sin(t) * np.cos(p), a * np.sin(t) * np.sin(p), a * np.cos(t)),
                 (0.001, PI - 0.001), (0, PI), GREY_B, 0.18, (8, 8), 0.6, 0.35)
    face = flat_ring(a, b, GREY_B, 0.16, res=(3, 24))
    plus = [(b * np.cos(t), -0.02, b * np.sin(t)) for t in np.linspace(0, TAU, 20, endpoint=False)]
    plus += [tuple(b * np.array([u[0], abs(u[1]), u[2]])) for u in fib(30)]
    minus = [(a * np.cos(t), -0.02, a * np.sin(t)) for t in np.linspace(0, TAU, 12, endpoint=False)]
    vol = [(r * np.cos(t), -0.03, r * np.sin(t)) for r in (1.25, 1.65) for t in np.linspace(0.2, TAU + 0.2, 10, endpoint=False)]
    return VGroup(outer, inner, face), cloud3(plus, REDc, 10, 1.0), cloud3(minus, BLUEc, 11, 1.0), cloud3(vol, BLUEc, 7, 0.9)


def capacitor_cut():
    """half filled spherical capacitor, front half removed; the dielectric fills x > 0"""
    a, b = 0.8, 2.1
    inner = surf(lambda t, p: (a * np.sin(t) * np.cos(p), a * np.sin(t) * np.sin(p), a * np.cos(t)),
                 (0.001, PI - 0.001), (0, TAU), GREY_B, 0.5, (8, 16), 0.6, 0.5)
    left = surf(lambda t, p: (b * np.sin(t) * np.cos(p), b * np.sin(t) * np.sin(p), b * np.cos(t)),
                (0.001, PI - 0.001), (PI / 2, PI), GREY_B, 0.08, (10, 6), 0.6, 0.35)
    right = surf(lambda t, p: (b * np.sin(t) * np.cos(p), b * np.sin(t) * np.sin(p), b * np.cos(t)),
                 (0.001, PI - 0.001), (0, PI / 2), GREEN, 0.2, (10, 6), 0.6, 0.4)
    face = VGroup(flat_ring(a, b, GREEN, 0.35, -PI / 2, PI / 2, res=(3, 12)),
                  flat_ring(a, b, GREY_B, 0.08, PI / 2, 3 * PI / 2, res=(3, 12)))
    return VGroup(left, right, face, inner)


def radial_arrows(col=BLUEc, r0=0.95, r1=1.9):
    g = VGroup()
    for t in np.linspace(0, TAU, 14, endpoint=False) + PI / 14:
        u = V(np.cos(t), -0.02, np.sin(t))
        g.add(arrow3(r0 * u, r1 * u, col, 4, 0.18))
    return g


def dashed_circle(r, col=GLD, n=36):
    return VGroup(*[path3([(r * np.cos(t), -0.05, r * np.sin(t)) for t in np.linspace(s, s + TAU / n * 0.6, 4)], col, 4)
                    for s in np.linspace(0, TAU, n, endpoint=False)])


def coax(h, zb=-2.4, z0=-1.4, top=2.0):
    """two coaxial tubes cut open at the front, liquid inside raised by h above the outer level"""
    ri, ro = 0.4, 1.1
    z1 = z0 + max(h, 0.02)
    walls = VGroup(tube_side(ro, zb, top, BLUE, 0.12, (0, PI), res=(2, 10)),
                   tube_side(ri, zb, top, RED, 0.45, res=(2, 14)))
    rims = VGroup(path3([(ro * np.cos(t), ro * np.sin(t), top) for t in np.linspace(0, TAU, 49)], BLUEc, 4),
                  *[line3((s * ro, 0, zb), (s * ro, 0, top), BLUEc, 5) for s in (-1, 1)])
    liq = VGroup(flat_ring(ri, ro, BLUEc, 0.55, plane="xy", res=(1, 20), shift=z1))
    for s in (-1, 1):
        liq.add(Polygon(V(s * ri, -0.01, zb), V(s * ro, -0.01, zb), V(s * ro, -0.01, z1), V(s * ri, -0.01, z1),
                        stroke_width=0).set_fill(BLUEc, 0.55))
    pool = VGroup(path3([(2.0 * np.cos(t), 2.0 * np.sin(t), z0) for t in np.linspace(0, TAU, 49)], BLUE, 2.5, 0.8))
    return VGroup(walls, liq, rims, pool)
