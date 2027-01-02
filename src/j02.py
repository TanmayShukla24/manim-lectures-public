"""J02: Boundary value problems, Dirichlet and Neumann. follows the order of ideas in Jackson, 3rd ed."""
from up3d_E import *
from three_d import ThreeD
from jhelp_a import *


def efield(charges):
    def F(x, y):
        v = np.zeros(2)
        for (cx, cy), s in charges:
            d = np.array([x - cx, y - cy])
            r = np.linalg.norm(d)
            if r < 0.28:
                return np.zeros(2)
            v += s * d / r ** 3
        return v
    return F


class J02(Up3D, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("J02", "Boundary value problems: Dirichlet and Neumann")

    def sc01_plan(self):
        h = ttl("Electrostatics: the road to boundary problems")
        names = ["Coulomb", "Field", "Gauss", "Divergence", "Potential",
                 "Surface layers", "Poisson", "Green", "Uniqueness"]
        cards = VGroup(*[pill(n, c, 3.6, 0.9, 22) for n, c in zip(names, [RHO, EC, GF, GF, PHI, PUR, PHI, GLD, BC])])
        for i, c in enumerate(cards):
            c.move_to(P2(-4.3 + 4.3 * (i % 3), 1.8 - 1.5 * (i // 3)))
        t = N("goal: which data on a boundary fix the potential inside?", (0, -2.8), GLD, 24, 12)
        self.nar("This lecture is about boundary value problems in electrostatics. The question at the end is simple to state. What must we know on the walls of a region to fix the potential inside it? To get there we build up electrostatics step by step. The road runs from Coulomb's law, through Gauss and the potential, to Green's theorem and uniqueness.",
                 FadeIn(h),
                 FadeIn(t),
                 still(),
                 LaggedStart(*[FadeIn(c) for c in cards[:4]], lag_ratio=0.3),
                 LaggedStart(*[FadeIn(c) for c in cards[4:]], lag_ratio=0.3))

    # ------------------------------------------------------------ 1.1
    def sc10_coulomb(self):
        h = ttl("Coulomb's law")
        a, b = q((-5.6, 0.4), 1, 0.28), q((-2.2, 0.4), 1, 0.28)
        dl = DashedLine(P2(-5.3, 0.4), P2(-2.5, 0.4), color=GREY_B)
        f1 = vec((-6.0, 0.4), (-6.9, 0.4), GF, 5)
        f2 = vec((-1.8, 0.4), (-0.9, 0.4), GF, 5)
        qneg = q((-2.2, 0.4), -1, 0.28)
        g1 = vec((-5.2, 0.4), (-4.3, 0.4), GF, 5)
        g2 = vec((-2.6, 0.4), (-3.5, 0.4), GF, 5)
        c = q((-4.0, -2.3), 1, 0.25)
        s1 = vec((-2.2, 0.4), (-1.3, 0.4), GREY_B, 4)
        s2 = vec((-2.2, 0.4), (-1.7, 1.15), GREY_B, 4)
        s3 = vec((-2.2, 0.4), (-0.8, 1.15), GLD, 6)
        l1 = N("force grows with each charge", (3.4, 2.2), WHITE, 22, 6)
        l2 = N("falls as the inverse square of the distance", (3.4, 1.2), WHITE, 22, 6)
        l3 = N("acts along the line joining them", (3.4, 0.2), WHITE, 22, 6)
        l4 = N("like charges repel, unlike attract", (3.4, -0.8), WHITE, 22, 6)
        l5 = N("many charges: add the forces as vectors", (3.4, -1.8), GLD, 22, 6)
        l6 = N("stated for vacuum; dielectrics come later", (3.4, -3.0), GREY_B, 20, 6)
        self.nar("All of electrostatics grows from Coulomb's law for charges at rest. His experiments used two small charged bodies in air, far apart compared with their size. The force is proportional to the size of each charge. It falls off as the inverse square of the distance. It acts along the line joining them. It repels for charges of the same sign, and attracts for opposite signs. A further experimental fact concerns several charges. The force on one of them is the vector sum of the forces from each of the others. Strictly this holds in vacuum, or in media that are hardly polarisable.",
                 [FadeIn(h), FadeIn(a), FadeIn(b), Create(dl)],
                 still(),
                 [FadeIn(l1), a.animate.scale(1.3), b.animate.scale(1.3)],
                 [FadeIn(l2), Create(f1), Create(f2)],
                 FadeIn(l3),
                 [FadeIn(l4), FadeOut(f1), FadeOut(f2), ReplacementTransform(b, qneg), Create(g1), Create(g2)],
                 [FadeOut(g1), FadeOut(g2), ReplacementTransform(qneg, q((-2.2, 0.4), 1, 0.28)), FadeIn(c), FadeOut(dl)],
                 [FadeIn(l5), Create(s1), Create(s2), Create(s3)],
                 FadeIn(l6))

    # ------------------------------------------------------------ 1.2
    def sc20_field(self):
        h = ttl("The electric field")
        src = [q((-5.6, 1.4), 1, 0.22), q((-5.9, -0.2), -1, 0.2), q((-4.9, -1.3), 1, 0.2)]
        big = q((-2.3, 0.2), 1, 0.5)
        small = q((-2.3, 0.2), 1, 0.12)
        Ev = vec((-2.3, 0.2), (-0.7, 0.7), EC, 6, 0.25)
        a1 = E(r"\mathbf{F}=q\mathbf{E}", (3.3, 2.3), 40)
        a2 = E(r"\mathbf{E}=\lim_{q\to0}\frac{\mathbf{F}}{q}", (3.3, 1.0), 40)
        a3 = E(r"\mathbf{F}=k\,q_1q_2\,\frac{\mathbf{x}_1-\mathbf{x}_2}{|\mathbf{x}_1-\mathbf{x}_2|^3}", (3.3, -0.4), 34, 6.6)
        a4 = E(r"\mathbf{E}(\mathbf{x})=k\,q_1\,\frac{\mathbf{x}-\mathbf{x}_1}{|\mathbf{x}-\mathbf{x}_1|^3}", (3.3, -1.8), 34, 6.6)
        a5 = N("q₁, q₂ carry their signs", (3.3, -2.9), GREY_B, 20, 6)
        t = N("large test charge disturbs the sources", (-3.2, -2.4), REDc, 20, 6)
        t2 = N("shrink it: the ratio F/q settles", (-3.2, -3.0), GF, 20, 6)
        om, bub = self.ask("curious", "Why not use a big test charge?")
        self.nar("What we measure is a force, but it helps to introduce a quantity one step removed. The electric field is the force per unit charge at a given point. It is a vector function of position. The definition needs care. A large test charge would push around the very charges that make the field. So we take the ratio of force to charge for smaller and smaller test charges. Its limit defines the magnitude and direction of E, and then F equals q times E. Coulomb's law gives the force on a charge at x one due to a second charge at x two. Both charges are signed numbers, and k depends on the units. It follows that the field of one point charge points along the line from the charge, and falls as one over distance squared.",
                 [FadeIn(h)] + [FadeIn(s) for s in src],
                 still(),
                 [FadeIn(big), Create(Ev)],
                 [FadeIn(om), FadeIn(bub)],
                 [FadeIn(t), ApplyMethod(src[0].shift, LEFT * 0.4), ApplyMethod(src[1].shift, RIGHT * 0.4), ApplyMethod(src[2].shift, LEFT * 0.4)],
                 [FadeOut(om), FadeOut(bub), ReplacementTransform(big, small), FadeIn(t2), ApplyMethod(src[0].shift, RIGHT * 0.4), ApplyMethod(src[1].shift, LEFT * 0.4), ApplyMethod(src[2].shift, RIGHT * 0.4)],
                 [FadeIn(a2), FadeIn(a1)],
                 FadeIn(a3),
                 FadeIn(a5),
                 FadeIn(a4))

    def sc21_units(self):
        h = ttl("Units")
        a1 = E(r"k=\frac{1}{4\pi\epsilon_0}=10^{-7}c^2", (-3.0, 2.0), 40)
        a2 = E(r"\epsilon_0\approx 8.854\times10^{-12}\ \mathrm{F/m}", (-3.0, 0.6), 36)
        a3 = N("charge in coulomb (C), field in volt per metre (V/m)", (-3.0, -0.6), GREY_B, 22, 7)
        a4 = E(r"q=1\ \mathrm{C},\ r=1\ \mathrm{m}:\quad E\approx8.99\times10^{9}\ \mathrm{V/m}", (-3.0, -1.7), 32, 7)
        a5 = E(r"q=e,\ r=1\ \mathrm{m}:\quad E\approx1.44\times10^{-9}\ \mathrm{V/m}", (-3.0, -2.9), 32, 7)
        t = N("Gaussian (esu) units take k = 1", (3.9, 2.0), GLD, 22, 5)
        c = q((3.9, -1.1), 1, 0.3)
        ar = radial((3.9, -1.1), 0.5, 1.9, 12, EC)
        ring = Circle(radius=1.5, color=GREY_B, stroke_width=2).move_to(P2(3.9, -1.1))
        self.nar("The constant k differs between unit systems. In electrostatic units it is set to one. In SI, which we use, it is one over four pi epsilon zero. Epsilon zero, the permittivity of free space, is about eight point eight five times ten to the minus twelve farad per metre. Charge is measured in coulombs and field in volts per metre. One coulomb makes an enormous field, about nine billion volts per metre at one metre. A single electron makes only about one and a half nanovolts per metre at the same distance.",
                 FadeIn(h),
                 FadeIn(t),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(a4), FadeIn(c), Create(ar)],
                 [FadeIn(a5), Create(ring), ar.animate.set_opacity(0.25)])

    def sc22_superpose(self):
        self.look(68, -68, at=(-3.8, -0.5))
        h = self.fix(ttl("Superposition: from charges to a density"))
        chs = [(V3(-1.2, -0.6, 0.8), 1), (V3(1.1, 0.4, -0.2), -1), (V3(-0.4, 0.8, -1.1), 1)]
        dots = keep(dots3([p for p, _ in chs], [sign_col(s) for _, s in chs], 30))

        def field(x):
            return sum(s * (x - p) / np.linalg.norm(x - p) ** 3 for p, s in chs)
        grid = [V3(x, y, z) for x in (-1.8, 0.0, 1.8) for y in (-1.8, 0.0, 1.8) for z in (-1.7, 0.0, 1.7)]
        grid = [g for g in grid if min(np.linalg.norm(g - p) for p, _ in chs) > 0.75]
        vals = [field(g) for g in grid]
        top = np.percentile([np.linalg.norm(v) for v in vals], 85)
        fld = VGroup()
        for g, v in zip(grid, vals):
            m = np.linalg.norm(v)
            d = v / m * 0.65 * min(1.0, (m / top) ** 0.4)
            fld.add(arrow3(g - d / 2, g + d / 2, EC, 3, 0.16))
        rng = np.random.default_rng(2)
        pts = []
        while len(pts) < 230:
            u = rng.uniform(-1, 1, 3)
            if np.dot(u, u) < 1:
                pts.append(u * V3(1.4, 1.1, 0.9) + V3(0, 0, -0.5))
        pts = np.array(pts)
        cloud = keep(dots3(pts, RHO, 6, 0.65))
        src = V3(0.55, -0.35, -0.2)
        x = V3(0.9, -0.3, 2.0)
        cube = Cube(side_length=0.36, fill_color=GF, fill_opacity=0.8, stroke_width=2, stroke_color=WHITE).move_to(src)
        u = (x - src) / np.linalg.norm(x - src)
        join = path3([src, x], GREY_B, 2.5)
        de = keep(arrow3(x, x + 0.9 * u, GF, 5))
        tot = sum((x - p) / np.linalg.norm(x - p) ** 3 for p in pts)
        tot = tot / np.linalg.norm(tot)
        etot = keep(arrow3(x, x + 1.3 * tot, EC, 7, 0.24))
        xd = dots3([x], WHITE, 14)
        lx = self.face(Text("x", font_size=28, color=WHITE, weight=BOLD).move_to(x + V3(-0.3, 0, 0.1)))
        lp = self.face(Text("x′", font_size=28, color=GF, weight=BOLD).move_to(src + V3(0.5, 0, -0.1)))
        a1 = E(r"\mathbf{E}(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\sum_{i=1}^{n}q_i\frac{\mathbf{x}-\mathbf{x}_i}{|\mathbf{x}-\mathbf{x}_i|^3}", (3.4, 2.1), 34, 6.6)
        a2 = E(r"\Delta q=\rho(\mathbf{x}')\,\Delta x\,\Delta y\,\Delta z", (3.4, 0.5), 34, 6.6)
        a3 = E(r"\mathbf{E}(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\rho(\mathbf{x}')\,\frac{\mathbf{x}-\mathbf{x}'}{|\mathbf{x}-\mathbf{x}'|^3}\,d^3x'", (3.4, -1.1), 34, 6.6)
        a4 = E(r"d^3x'=dx'\,dy'\,dz'", (3.4, -2.5), 34)
        bx = box(a3, EC)
        self.pin(a1, a2, a3, a4, bx)
        cap = self.fix(N("charge cloud is illustrative", (-3.8, -3.6), GREY_B, 20, 6))
        self.nar("Forces add linearly, so fields do too. For a set of point charges, the field at x is the vector sum of the individual Coulomb fields. The picture shows this sum computed in space for two positive charges and one negative charge. Now suppose the charges are so small and so many that they are better described by a charge density. The charge in a small box is the density times the volume of the box. The sum then turns into an integral over the source points x prime.",
                 [FadeIn(h), FadeIn(dots)],
                 [FadeIn(a1)],
                 [Create(fld)] + self.go(3.0, 72, -40),
                 [FadeOut(dots), FadeOut(fld), FadeIn(cloud), FadeIn(cap)],
                 [FadeIn(a2), FadeIn(cube), FadeIn(lp), Create(join), FadeIn(xd), FadeIn(lx), Create(de)],
                 [FadeIn(a3), Create(bx), FadeIn(a4), Create(etot)] + self.go(3.0, 70, -70))

    def sc23_delta(self):
        h = ttl("The Dirac delta function")
        ax = axes2((-6.4, -2.2), 5.6, 4.4)
        def g(w, col):
            return plot(lambda t: (-3.6 + t, -2.2 + 0.56 / w * np.exp(-t * t / (2 * w * w))), -2.6, 2.6, col, 300, 4)
        g1, g2, g3 = g(0.7, EC), g(0.33, GF), g(0.15, GLD)
        an = N("x = a", (-3.6, -2.55), GREY_B, 20, 2)
        cap = N("narrower and taller, same area", (-3.6, -3.25), GLD, 20, 5)
        a1 = E(r"1.\ \ \delta(x-a)=0\ \text{ for }x\neq a", (3.0, 2.4), 32, 7)
        a2 = E(r"2.\ \ \int\delta(x-a)\,dx=1\ \text{ if }a\text{ is inside, else }0", (3.0, 1.4), 32, 7)
        a3 = E(r"3.\ \ \int f(x)\,\delta(x-a)\,dx=f(a)", (3.0, 0.3), 32, 7)
        a4 = E(r"4.\ \ \int f(x)\,\delta'(x-a)\,dx=-f'(a)", (3.0, -0.9), 32, 7)
        a5 = E(r"5.\ \ \delta(f(x))=\sum_i\frac{\delta(x-x_i)}{\left|\frac{df}{dx}(x_i)\right|}", (3.0, -2.4), 32, 7)
        t = N("x_i: simple zeros of f", (5.6, -3.45), GREY_B, 20, 3)
        om, bub = self.ask("doubtful", "Is that really a function?")
        self.nar("To treat point charges and densities together we need the Dirac delta function. Strictly it is not an ordinary function. It only has a meaning inside an integral. It vanishes everywhere except at x equals a. Its integral is one if the range includes a, and zero otherwise. Picture a Gaussian peak that gets narrower and taller while its area stays fixed. From the first two properties, integrating a function against the delta function picks out its value at a. The derivative of the delta function is defined by moving the derivative onto f, with a minus sign. If the argument is itself a function f of x, each simple zero contributes a delta function. It is divided by the size of the slope there.",
                 [FadeIn(h), Create(ax), FadeIn(an)],
                 [FadeIn(om), FadeIn(bub)],
                 still(),
                 [FadeOut(om), FadeOut(bub), FadeIn(a1)],
                 [FadeIn(a2), Create(g1)],
                 [Transform(g1, g2), FadeIn(cap)],
                 [Transform(g1, g3), FadeIn(a3)],
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(t))

    def sc24_delta3(self):
        self.look(70, -55, at=(-3.9, -0.9))
        h = self.fix(ttl("Delta functions in three dimensions"))
        a1 = E(r"\delta(\mathbf{x}-\mathbf{X})=\delta(x_1-X_1)\,\delta(x_2-X_2)\,\delta(x_3-X_3)", (0, 2.5), 36, 11)
        P = V3(0.35, -0.25, 0.2)
        s = 1.5
        px = surf(lambda u, v: (P[0], u, v), (-s, s), (-s, s), EC, 0.22, (4, 4), 1, 0.7)
        py = surf(lambda u, v: (u, P[1], v), (-s, s), (-s, s), PHI, 0.22, (4, 4), 1, 0.7)
        pz = surf(lambda u, v: (u, v, P[2]), (-s, s), (-s, s), GF, 0.22, (4, 4), 1, 0.7)
        pt = keep(dots3([P], RHO, 26))
        out = dots3([V3(1.9, -1.0, -0.9)], GREY_B, 20)
        cube = keep(Cube(side_length=1.5, fill_color=GF, fill_opacity=0.1, stroke_width=2.5, stroke_color=GF).move_to(P + V3(-0.25, 0.15, 0.1)))
        lv = self.face(Text("ΔV", font_size=28, color=GF).move_to(P + V3(-1.2, 0, 1.05)))
        lx = self.face(Text("X", font_size=28, color=RHO, weight=BOLD).move_to(P + V3(0.35, 0, 0.3)))
        a2 = E(r"\int_{\Delta V}\delta(\mathbf{x}-\mathbf{X})\,d^3x=\begin{cases}1&\Delta V\text{ contains }\mathbf{X}\\0&\text{otherwise}\end{cases}", (3.0, 0.9), 34, 7.6)
        t = N("dimension of δ: one over volume (in 3D)", (3.0, -0.5), GREY_B, 22, 7)
        a3 = E(r"\rho(\mathbf{x})=\sum_{i=1}^{n}q_i\,\delta(\mathbf{x}-\mathbf{x}_i)", (3.0, -1.7), 38, 7)
        bx = box(a3, RHO)
        t2 = N("put this into the field integral: the discrete sum returns", (3.0, -3.1), GF, 22, 7)
        self.pin(a1, a2, t, a3, bx, t2)
        cap = self.fix(N("each delta picks out a plane", (-3.9, -3.55), GREY_B, 20, 6))
        self.nar("In three dimensions we multiply one delta function for each coordinate. The product vanishes except at one point in space. Its integral over a volume is one if the point lies inside, and zero if not. So a delta function carries the dimension of inverse volume. With it, a set of point charges can be written as a charge density. Putting this density into the integral formula for the field gives back the discrete sum.",
                 [FadeIn(h), FadeIn(a1), LaggedStart(FadeIn(px), FadeIn(py), FadeIn(pz), lag_ratio=0.5), FadeIn(cap)],
                 [FadeIn(pt), FadeIn(lx)] + self.go(3.0, 72, -25),
                 [FadeOut(px, py, pz, cap), FadeIn(a2), FadeIn(cube), FadeIn(lv), FadeIn(out)] + self.go(2.0, 70, -50),
                 FadeIn(t),
                 [FadeIn(a3), Create(bx)],
                 FadeIn(t2))

    # ------------------------------------------------------------ 1.3
    def sc30_gauss(self):
        self.look(72, -62, at=(-3.8, -0.5))
        h = self.fix(ttl("Gauss's law for one point charge"))
        qp = V3(-0.5, 0.0, -0.2)

        def R(t, p):
            return 1.9 * (1 + 0.1 * np.sin(3 * t) * np.cos(2 * p))

        def S_pt(t, p):
            return R(t, p) * V3(np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t))
        S = keep(shell(R, col="#BBBBBB", op=0.12, res=(12, 24)))
        ch = keep(dots3([qp], REDc, 26))
        t0, p0, dt, dp = 1.25, -0.45, 0.17, 0.2
        P = S_pt(t0, p0)
        tu = S_pt(t0 + 1e-4, p0) - S_pt(t0 - 1e-4, p0)
        tv = S_pt(t0, p0 + 1e-4) - S_pt(t0, p0 - 1e-4)
        n = np.cross(tu, tv)
        n /= np.linalg.norm(n)
        if np.dot(n, P) < 0:
            n = -n
        u = (P - qp) / np.linalg.norm(P - qp)
        patch = surf(lambda t, p: S_pt(t, p) * 1.005, (t0 - dt, t0 + dt), (p0 - dp, p0 + dp), GLD, 0.85, (3, 3), 1, 0.9)
        keep(patch)
        ray = path3([qp, P], GREY_B, 2.5)
        nv = keep(arrow3(P, P + 1.25 * n, GLD, 5))
        ev = keep(arrow3(P, P + 1.35 * u, EC, 5))
        ln = self.face(Text("n", font_size=28, color=GLD, weight=BOLD).move_to(P + 1.55 * n))
        le = self.face(Text("E", font_size=28, color=EC, weight=BOLD).move_to(P + 1.65 * u))
        corners = [S_pt(t0 + a * dt, p0 + b * dp) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
        cone = VGroup(*[path3([qp, c], GF, 2.5) for c in corners])

        def unit(t, p):
            d = S_pt(t, p) - qp
            return qp + 0.85 * d / np.linalg.norm(d)
        cap_ = keep(surf(unit, (t0 - dt, t0 + dt), (p0 - dp, p0 + dp), GF, 0.9, (3, 3), 1, 0.9))
        ldo = self.face(Text("dΩ", font_size=26, color=GF).move_to(unit(t0, p0) + V3(-0.1, 0, 0.55)))
        a1 = E(r"\mathbf{E}\cdot\mathbf{n}\,da=\frac{q}{4\pi\epsilon_0}\frac{\cos\theta}{r^2}\,da", (3.4, 2.2), 34, 6.6)
        a2 = E(r"\cos\theta\,da=r^2\,d\Omega", (3.4, 0.9), 36, 6)
        a3 = E(r"\mathbf{E}\cdot\mathbf{n}\,da=\frac{q}{4\pi\epsilon_0}\,d\Omega", (3.4, -0.4), 36, 6.6)
        bx = box(a3, GF)
        a4 = E(r"\oint_S\mathbf{E}\cdot\mathbf{n}\,da=\begin{cases}q/\epsilon_0&q\text{ inside }S\\0&q\text{ outside }S\end{cases}", (3.4, -2.3), 34, 6.6)
        self.pin(a1, a2, a3, bx, a4)
        out = V3(-3.0, 0.0, 0.3)
        self.nar("The integral for E is not always the easiest route. Gauss's law is another integral statement, and it leads to a differential equation. Take a point charge q and a closed surface S. At a small patch of area da, let n be the outward unit normal. The field there points along the line from the charge, at an angle theta to n. So the normal component times the area is the charge factor, times cosine theta over r squared, times da. The patch projected along the line of sight, cosine theta da, equals r squared times the solid angle. The distances cancel, and the flux through the patch depends only on the solid angle it subtends. Integrate over the whole surface. A charge inside sees the full solid angle of four pi, giving q over epsilon zero. A charge outside gives zero.",
                 [FadeIn(h), FadeIn(ch)],
                 still(),
                 Create(S),
                 [FadeIn(patch), Create(nv), FadeIn(ln)],
                 [Create(ray), Create(ev), FadeIn(le)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(cone), FadeIn(cap_), FadeIn(ldo)],
                 [FadeIn(a3), Create(bx)],
                 self.go(4.0, 66, -20),
                 FadeIn(a4),
                 [FadeOut(patch, nv, ln, ray, ev, le, cone, cap_, ldo), cont(ApplyMethod(ch.shift, out - qp), 2.0)] + self.go(2.0, 72, -80))

    def sc31_outside(self):
        self.look(72, -72, at=(-2.7, -0.6))
        h = self.fix(ttl("Why an outside charge gives zero"))
        qp = V3(-3.6, 0, 0)
        Rs = 1.6
        S = keep(shell(Rs, col="#BBBBBB", op=0.1, res=(12, 24)))
        ch = keep(dots3([qp], REDc, 26))
        axis = V3(1.0, -0.06, 0.07)
        axis /= np.linalg.norm(axis)
        e1 = np.cross(axis, V3(0, 0, 1))
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(axis, e1)
        al = 0.17

        def ray(a, ph):
            return np.cos(a) * axis + np.sin(a) * (np.cos(ph) * e1 + np.sin(ph) * e2)

        def hit(d, far):
            b = -np.dot(qp, d)
            disc = np.sqrt(b * b - np.dot(qp, qp) + Rs ** 2)
            return qp + (b + disc if far else b - disc) * d
        near = keep(surf(lambda a, ph: hit(ray(a, ph), False), (0.001, al), (0, TAU), BLUEc, 0.9, (3, 12), 0.8, 0.8))
        far = keep(surf(lambda a, ph: hit(ray(a, ph), True), (0.001, al), (0, TAU), REDc, 0.9, (3, 12), 0.8, 0.8))
        cone = VGroup(*[path3([qp, qp + 6.0 * ray(al, ph)], GF, 2.2, 0.8, 8) for ph in np.linspace(0, TAU, 8, endpoint=False)])
        arrows = VGroup()
        labs = []
        for far_side, col in ((False, BLUEc), (True, REDc)):
            p = hit(axis, far_side)
            arrows.add(arrow3(p, p + 1.0 * p / Rs, GLD, 5), arrow3(p, p + 0.8 * axis, EC, 5))
        ln = self.face(Text("n: gold,  E: blue", font_size=22, color=GREY_B).move_to(V3(0, 0, -2.25)))
        t1 = N("enters: flux −q dΩ / 4πε₀", (4.0, 2.2), BLUEc, 22, 5.6)
        t2 = N("leaves: flux +q dΩ / 4πε₀", (4.0, 1.2), REDc, 22, 5.6)
        t3 = N("same cone, same solid angle: they cancel", (4.0, 0.1), GF, 22, 5.6)
        self.pin(t1, t2, t3)
        om, bub = self.ask("curious", "Does the outside charge do nothing?")
        self.nar("Here is the reason an outside charge contributes nothing. Every cone from the charge that enters the surface must also leave it. Where it enters, the field points against the outward normal, so the flux is negative. Where it leaves, the flux is positive. Both patches subtend the same solid angle at the charge, so they cancel exactly. It does change the field on the surface. Only the total flux through the surface stays zero.",
                 [FadeIn(h), FadeIn(ch), Create(S)],
                 Create(cone),
                 [FadeIn(near), Create(arrows[0]), Create(arrows[1]), FadeIn(ln), FadeIn(t1)],
                 [FadeIn(far), Create(arrows[2]), Create(arrows[3]), FadeIn(t2)] + self.go(3.0, 76, -95),
                 FadeIn(t3),
                 [FadeIn(om), FadeIn(bub)] + self.go(3.0, 70, -65),
                 still())

    def sc32_general(self):
        h = ttl("Many charges, and what Gauss rests on")
        a1 = E(r"\oint_S\mathbf{E}\cdot\mathbf{n}\,da=\frac{1}{\epsilon_0}\sum_i q_i\quad\text{(charges inside)}", (0, 2.4), 34, 11)
        a2 = E(r"\oint_S\mathbf{E}\cdot\mathbf{n}\,da=\frac{1}{\epsilon_0}\int_V\rho(\mathbf{x})\,d^3x", (0, 1.0), 38, 10)
        t = N("V: the volume enclosed by S", (0, 0.05), GREY_B, 22, 8)
        r1 = pill("inverse square law of force", EC, 5.4).move_to(P2(-3.2, -1.0))
        r2 = pill("central force", GF, 5.4).move_to(P2(-3.2, -2.1))
        r3 = pill("linear superposition", PHI, 5.4).move_to(P2(-3.2, -3.2))
        g1 = N("so Newtonian gravity obeys a Gauss law too, with mass density", (3.7, -1.3), WHITE, 22, 6)
        g2 = N("Priestley: no charge inside a metal cup, so he inferred an inverse square force", (3.7, -2.8), GREY_B, 20, 6.2)
        self.nar("For several charges, add their contributions. The total flux equals the sum of the charges inside, divided by epsilon zero. Charges outside do not count. For a continuous density, the sum becomes an integral over the volume enclosed. This is one of the basic equations of electrostatics. It rests on three things. The force obeys an inverse square law. The force is central. And the effects of different charges add linearly. So Newtonian gravity obeys a law of the same form, with mass density in place of charge density. Priestley had guessed the inverse square law from the absence of charge inside a metal cup, by analogy with gravity.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 [FadeIn(a2), FadeIn(t), Create(box(a2, GF))],
                 still(),
                 still(),
                 FadeIn(r1),
                 FadeIn(r2),
                 FadeIn(r3),
                 FadeIn(g1),
                 FadeIn(g2))

    # ------------------------------------------------------------ 1.4
    def sc40_diff(self):
        self.look(70, -55, at=(-3.9, -0.5))
        h = self.fix(ttl("Differential form of Gauss's law"))
        a0 = E(r"\oint_S\mathbf{A}\cdot\mathbf{n}\,da=\int_V\nabla\cdot\mathbf{A}\,d^3x", (2.8, 2.4), 36, 7)
        t0 = N("divergence theorem: any well behaved A", (2.8, 1.55), GREY_B, 20, 7)
        a1 = E(r"\oint_S\mathbf{E}\cdot\mathbf{n}\,da=\frac{1}{\epsilon_0}\int_V\rho\,d^3x", (2.8, 0.4), 36, 7)
        a2 = E(r"\int_V\left(\nabla\cdot\mathbf{E}-\rho/\epsilon_0\right)d^3x=0", (2.8, -0.9), 36, 7)
        a3 = E(r"\nabla\cdot\mathbf{E}=\rho/\epsilon_0", (2.8, -2.3), 44, 7)
        bx = box(a3, GF)
        t3 = N("because V is arbitrary", (2.8, -3.2), GLD, 22, 6)
        self.pin(a0, t0, a1, a2, a3, bx, t3)
        side, gap = 1.2, 0.7
        cells, outer, inner, shifts = VGroup(), VGroup(), VGroup(), []
        for i in (-1, 1):
            for j in (-1, 1):
                for k in (-1, 1):
                    c = V3(i, j, k) * (side + gap) / 2
                    cube = Cube(side_length=side, fill_color=EC, fill_opacity=0.08, stroke_width=2, stroke_color=GREY_B).move_to(c)
                    out_, in_ = VGroup(), VGroup()
                    for ax in range(3):
                        for s in (-1, 1):
                            u = np.zeros(3)
                            u[ax] = s
                            f = c + u * side / 2
                            isout = s == (i, j, k)[ax]
                            (out_ if isout else in_).add(arrow3(f, f + 0.42 * u, EC if isout else GLD, 3.5, 0.14))
                    cells.add(cube)
                    outer.add(out_)
                    inner.add(in_)
                    shifts.append(-V3(i, j, k) * gap / 2)
        keep(cells)
        cap = self.fix(N("shared faces: equal and opposite, they cancel", (-3.9, -3.55), GLD, 20, 6.4))
        big = Cube(side_length=2 * side, fill_opacity=0, stroke_width=6, stroke_color=GLD)
        join = [ApplyMethod(g.shift, v) for grp in (cells, outer, inner) for g, v in zip(grp, shifts)]
        self.nar("Gauss's law is an integral statement. To get a local one we use the divergence theorem. It says the outward flux of a vector field through a closed surface equals the volume integral of its divergence. Picture the volume cut into small cells, each with its own outflow. Flux through a shared face leaves one cell and enters its neighbour, so it cancels. Only the outer surface remains. Now apply the theorem to E in Gauss's law. Both sides become volume integrals, which we bring together. This holds for every volume V, however small. So the integrand itself must vanish, and the divergence of E equals rho over epsilon zero. This equation could be used directly, but it is often simpler to work with a scalar function and get the vectors afterwards.",
                 FadeIn(h),
                 still(),
                 [FadeIn(a0), FadeIn(t0)],
                 [FadeIn(cells), FadeIn(outer), FadeIn(inner)],
                 join + [FadeIn(cap)],
                 [FadeOut(inner), FadeOut(cap), Create(big)] + self.go(3.0, 66, -30),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(t3),
                 [FadeIn(a3), Create(bx)],
                 self.go(3.0, 72, -60))

    # ------------------------------------------------------------ 1.5
    def sc50_curl(self):
        h = ttl("The other equation: curl E = 0")
        t0 = N("one scalar equation cannot fix three components; we also need the curl", (0, 2.6), WHITE, 22, 12)
        a1 = E(r"\frac{\mathbf{x}-\mathbf{x}'}{|\mathbf{x}-\mathbf{x}'|^3}=-\nabla\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)", (2.8, 1.4), 36, 7)
        a2 = E(r"\mathbf{E}(\mathbf{x})=-\frac{1}{4\pi\epsilon_0}\nabla\int\frac{\rho(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", (2.8, -0.1), 34, 7.2)
        a3 = E(r"\nabla\times\nabla\psi=0\ \Rightarrow\ \nabla\times\mathbf{E}=0", (2.8, -1.6), 36, 7.2)
        t3 = N("needs only a central force depending on separation, not the inverse square", (2.8, -2.9), GLD, 22, 7)
        chs = [((-5.6, 0.2), 1), ((-3.2, -1.2), -1)]
        dots = VGroup(*[q(p, s, 0.22) for p, s in chs])
        fld = grid_field(efield(chs), (-6.6, -2.2), (-2.9, 1.8), 10, 11, EC, 0.4)
        loop = Circle(radius=0.8, color=GF, stroke_width=4).move_to(P2(-4.2, 0.9))
        self.nar("A single equation for the divergence does not determine all three components of E. A vector field is fixed, apart from a harmonic gradient, once its divergence and curl are given everywhere. So we need the curl of E. It follows from the integral form of Coulomb's law. The vector factor inside the integral is minus the gradient of one over the distance. The gradient acts on x and not on the integration variable, so it can be taken outside the integral. The field is then the gradient of something. The curl of a gradient is always zero, so the curl of E vanishes. This relies on the force being central and depending only on the separation. It does not need the inverse square.",
                 [FadeIn(h), FadeIn(t0), FadeIn(dots)],
                 Create(fld),
                 still(),
                 still(),
                 FadeIn(a1),
                 [FadeIn(a2)],
                 still(),
                 [FadeIn(a3), Create(box(a3, EC)), Create(loop)],
                 FadeIn(t3),
                 still())

    def sc51_potential(self):
        self.look(68, -75, at=(-3.8, -0.5))
        h = self.fix(ttl("The scalar potential"))
        a1 = E(r"\mathbf{E}=-\nabla\Phi", (3.3, 2.4), 42)
        a2 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", (3.3, 1.0), 36, 6.6)
        bx = box(a2, PHI)
        t = N("over all charges; Φ is fixed up to an added constant", (3.3, -0.1), GREY_B, 20, 6.6)
        a3 = E(r"\Phi:\ \text{one function instead of three}", (3.3, -1.5), 32, 6.4)
        self.pin(a1, a2, bx, t, a3)
        chs = [((-0.85, 0.3), 1), ((0.85, -0.3), -1)]
        K = 0.6

        def phi(x, y):
            return sum(s / np.sqrt((x - p[0]) ** 2 + (y - p[1]) ** 2 + 0.12) for p, s in chs)
        sf_ = keep(surf(lambda x, y: (x, y, K * phi(x, y)), (-2.4, 2.4), (-2.0, 2.0), op=0.55, res=(22, 20), sw=0.4, sop=0.35,
                        colfn=lambda x, y: ramp(phi(x, y) / 1.2, BLUEc, "#6F56AD", REDc)))
        levels = [-1.4, -0.8, -0.45, -0.2, 0.0, 0.2, 0.45, 0.8, 1.4]
        xs, ys = np.linspace(-2.4, 2.4, 200), np.linspace(-2.0, 2.0, 180)
        Xg, Yg = np.meshgrid(xs, ys)
        gen = contourpy.contour_generator(xs, ys, phi(Xg, Yg))
        lifted, flat = VGroup(), VGroup()
        for lv in levels:
            for ln in gen.lines(lv):
                if len(ln) < 8:
                    continue
                sel = ln[::4]
                if not np.allclose(sel[-1], ln[-1]):
                    sel = np.vstack([sel, ln[-1]])
                lifted.add(path3([(x, y, K * lv + 0.03) for x, y in sel], WHITE, 2.5))
                flat.add(path3([(x, y, 0) for x, y in sel], PHI, 2.8))
        arrows = VGroup()
        for x in np.linspace(-2.0, 2.0, 7):
            for y in np.linspace(-1.6, 1.6, 6):
                e = sum(s * np.array([x - p[0], y - p[1]]) / ((x - p[0]) ** 2 + (y - p[1]) ** 2 + 0.12) ** 1.5 for p, s in chs)
                m = np.linalg.norm(e)
                if min(np.hypot(x - p[0], y - p[1]) for p, _ in chs) < 0.45 or m < 0.03:
                    continue
                d = e / m * 0.36 * min(1.0, (m / 0.8) ** 0.35)
                arrows.add(arrow3((x - d[0] / 2, y - d[1] / 2, 0), (x + d[0] / 2, y + d[1] / 2, 0), EC, 3, 0.13))
        dots = dots3([(p[0], p[1], 0) for p, _ in chs], [sign_col(s) for _, s in chs], 28)
        cap = self.fix(N("height: Φ, computed (peaks are softened)", (-3.8, -3.5), GREY_B, 20, 6.4))
        t2 = self.fix(N("level lines of Φ, field arrows point downhill", (-3.8, -3.5), PHI, 20, 6.4))
        self.nar("Because a scalar is easier to handle than a vector, we give it a name. The scalar potential Phi is defined so that E is minus its gradient. Comparing with the previous result, Phi is the charge density divided by distance, integrated over all charges. Only its differences matter, so a constant may be added. The picture shows the computed potential of a positive and a negative charge as a height, with its level lines. Seen from above, the field arrows cross the level lines at right angles and point toward lower potential.",
                 [FadeIn(h), FadeIn(a3), Create(sf_), FadeIn(cap)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(bx)],
                 [FadeIn(t)] + self.go(4.0, 74, -110),
                 [Create(lifted)] + self.go(3.0, 55, -90),
                 [FadeOut(sf_, lifted, cap), FadeIn(flat), FadeIn(dots), Create(arrows), FadeIn(t2)] + self.go(3.0, 0, -90))

    def sc52_work(self):
        h = ttl("Work, path independence, and Stokes")
        A, B = (-1.2, -2.0), (-6.0, 1.3)
        def path(k, col):
            return plot(lambda s: (A[0] + (B[0] - A[0]) * s + k * np.sin(PI * s), A[1] + (B[1] - A[1]) * s + k * np.sin(PI * s)), 0, 1, col, 100, 4)
        p1, p2 = path(0.8, GF), path(-0.8, GLD)
        flds = VGroup(*[Arrow(P2(-0.7, y + 0.6), P2(-6.6, y - 0.6), buff=0, color=EC, stroke_width=2, max_tip_length_to_length_ratio=0.05).set_opacity(0.55) for y in np.linspace(-1.8, 1.8, 6)])
        da, db = dot(A), dot(B)
        la = N("A", (-0.85, -2.3), WHITE, 24, 1)
        lb = N("B", (-6.4, 1.6), WHITE, 24, 1)
        test = dot(A, RHO, 0.16)
        a1 = E(r"W=-\int_A^B\mathbf{F}\cdot d\mathbf{l}=-q\int_A^B\mathbf{E}\cdot d\mathbf{l}", (3.4, 2.3), 32, 6.6)
        a2 = E(r"W=q\int_A^B\nabla\Phi\cdot d\mathbf{l}=q(\Phi_B-\Phi_A)", (3.4, 1.0), 32, 6.6)
        t2 = N("qΦ: potential energy of the test charge", (3.4, 0.1), GF, 22, 6.4)
        a3 = E(r"\int_A^B\mathbf{E}\cdot d\mathbf{l}=-(\Phi_B-\Phi_A)", (3.4, -0.9), 32, 6.6)
        a4 = E(r"\oint\mathbf{E}\cdot d\mathbf{l}=0", (3.4, -2.0), 34)
        a5 = E(r"\oint_C\mathbf{A}\cdot d\mathbf{l}=\int_S(\nabla\times\mathbf{A})\cdot\mathbf{n}\,da", (3.4, -3.15), 32, 6.6)
        self.nar("The potential has a physical meaning. Carry a test charge q from point A to point B in the field. The work done on the charge is minus the line integral of the force, since we work against the field. Putting in minus the gradient of Phi, the integrand becomes an exact differential. So the work is q times the difference in Phi between the end points. That is why q times Phi is the potential energy of the test charge. The line integral of E does not depend on the path taken. Around any closed path it therefore vanishes, a result that also follows directly from Coulomb's law. Stokes's theorem turns this around. The line integral around a closed curve C equals the flux of the curl through any surface bounded by C. Since it vanishes for every curve, the curl of E must be zero.",
                 [FadeIn(h), Create(flds)],
                 [FadeIn(da), FadeIn(db), FadeIn(la), FadeIn(lb), Create(p1), FadeIn(test)],
                 [FadeIn(a1), cont(MoveAlongPath(test, p1), 3.0)],
                 FadeIn(a2),
                 a2.animate.set_color(GF),
                 FadeIn(t2),
                 [FadeIn(a3), Create(p2), cont(test.animate.move_to(P2(*A)), 1.5)],
                 [FadeIn(a4), cont(MoveAlongPath(test, p2), 3.0)],
                 still(),
                 FadeIn(a5),
                 Create(box(a4, EC)))

    # ------------------------------------------------------------ 1.6
    def sc60_surface(self):
        self.look(74, -68, at=(-3.8, -0.5))
        h = self.fix(ttl("Across a charged surface"))
        sheet = keep(surf(lambda x, y: (x, y, 0), (-2.2, 2.2), (-1.6, 1.6), GLD, 0.28, (6, 8), 0.8, 0.6))
        plus = VGroup()
        for x in np.linspace(-1.8, 1.8, 6):
            for y in np.linspace(-1.2, 1.2, 4):
                plus.add(path3([(x - 0.08, y, 0.02), (x + 0.08, y, 0.02)], REDc, 3), path3([(x, y - 0.08, 0.02), (x, y + 0.08, 0.02)], REDc, 3))
        l1 = self.face(Text("side 1", font_size=24, color=GREY_B).move_to(V3(-2.3, 0, -0.9)))
        l2 = self.face(Text("side 2", font_size=24, color=GREY_B).move_to(V3(-2.3, 0, 1.0)))
        nv = arrow3((1.5, -0.4, 0), (1.5, -0.4, 1.4), GLD, 5)
        ln = self.face(Text("n", font_size=28, color=GLD, weight=BOLD).move_to(V3(1.78, -0.4, 1.3)))
        R = 0.65
        pill_ = VGroup(surf(lambda p, z: (R * np.cos(p), R * np.sin(p), z), (0, TAU), (-0.4, 0.4), GF, 0.2, (16, 2), 1, 0.7),
                       path3([(R * np.cos(p), R * np.sin(p), 0.4) for p in np.linspace(0, TAU, 33)], GF, 4),
                       path3([(R * np.cos(p), R * np.sin(p), -0.4) for p in np.linspace(0, TAU, 33)], GF, 4))
        e1 = keep(arrow3((-0.55, 0, -1.65), (0.0, 0, -0.4), EC, 6, 0.22))
        e2 = keep(arrow3((0.0, 0, 0.4), (0.55, 0, 2.3), EC, 6, 0.22))
        le1 = self.face(Text("E₁", font_size=26, color=EC).move_to(V3(-0.85, 0, -1.55)))
        le2 = self.face(Text("E₂", font_size=26, color=EC).move_to(V3(0.95, 0, 2.15)))
        a1 = E(r"(\mathbf{E}_2-\mathbf{E}_1)\cdot\mathbf{n}=\sigma/\epsilon_0", (3.4, 2.3), 38, 6.4)
        t1 = N("pillbox with vanishing height: only the two faces contribute", (3.4, 1.2), GREY_B, 20, 6.4)
        bx = box(a1, GF)
        a2 = E(r"\oint\mathbf{E}\cdot d\mathbf{l}=0\ \Rightarrow\ \mathbf{E}_{\rm tang}\ \text{continuous}", (3.4, -0.1), 34, 6.6)
        a3 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_S\frac{\sigma(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,da'", (3.4, -1.6), 34, 6.6)
        t3 = N("Φ is continuous everywhere, even across the sheet (not so for points, lines, dipole layers)", (3.4, -3.0), GLD, 20, 6.6)
        self.pin(a1, t1, bx, a2, a3, t3)
        rect = path3([(-1.2, -0.02, -0.3), (1.2, -0.02, -0.3), (1.2, -0.02, 0.3), (-1.2, -0.02, 0.3), (-1.2, -0.02, -0.3)], BC, 5, piece=1)
        tang = VGroup(arrow3((-0.35, -0.03, 0.55), (0.35, -0.03, 0.55), GF, 5), arrow3((-0.35, -0.03, -0.55), (0.35, -0.03, -0.55), GF, 5))
        self.nar("A common problem is the field of charge spread on a surface, with density sigma in coulombs per square metre. Let the unit normal n point from side one to side two. Apply Gauss's law to a thin pillbox straddling the surface. Only the two flat faces count, so the normal component of E jumps by sigma over epsilon zero. This does not fix the two fields separately, except in very simple geometries. It only fixes their difference. For the tangential part, take a narrow rectangular path with one long side on each face. The line integral of E around it is zero, and the short ends contribute nothing. So the tangential component is continuous. The potential anywhere follows from the earlier integral, with rho d cubed x replaced by sigma da. For volume or surface charge, the potential is continuous everywhere, because E stays bounded. For point charges, line charges and dipole layers it is not.",
                 [FadeIn(h), FadeIn(sheet), FadeIn(plus), FadeIn(l1), FadeIn(l2)],
                 [Create(nv), FadeIn(ln)],
                 [Create(pill_), Create(e1), Create(e2), FadeIn(le1), FadeIn(le2)],
                 [FadeIn(a1), FadeIn(t1)],
                 self.go(4.0, 70, -40),
                 Create(bx),
                 [FadeOut(pill_), Create(rect)] + self.go(2.0, 76, -80),
                 [Create(tang)] + self.go(3.0, 90, -90),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeOut(rect, tang), FadeIn(t3)] + self.go(2.0, 74, -68),
                 still())

    def sc61_layer(self):
        self.look(74, -70, at=(-4.0, -0.3))
        h = self.fix(ttl("The dipole layer"))

        def z0(x, y):
            return -0.09 * x * x - 0.05 * y * y

        def sheet(dz, col):
            return surf(lambda x, y: (x, y, z0(x, y) + dz), (-2.0, 2.0), (-1.4, 1.4), col, 0.3, (8, 8), 0.8, 0.5)

        def marks(dz, col, sign, nx, ny):
            g = VGroup()
            for x in np.linspace(-1.75, 1.75, nx):
                for y in np.linspace(-1.15, 1.15, ny):
                    c = V3(x, y, z0(x, y) + dz + 0.03)
                    g.add(path3([c - V3(0.08, 0, 0), c + V3(0.08, 0, 0)], col, 3))
                    if sign > 0:
                        g.add(path3([c - V3(0, 0.08, 0), c + V3(0, 0.08, 0)], col, 3))
            return g
        hi, lo, near = 0.75, -0.75, 0.33
        S, S2 = keep(sheet(hi, REDc)), keep(sheet(lo, BLUEc))
        plus, minus = marks(hi, REDc, 1, 5, 3), marks(lo, BLUEc, -1, 5, 3)
        S2c = sheet(near, BLUEc)
        plus_d, minus_d = marks(hi, REDc, 1, 8, 5), marks(near, BLUEc, -1, 8, 5)
        ls = self.face(Text("S  (+σ)", font_size=24, color=REDc).move_to(V3(2.2, -0.6, 1.0)))
        ls2 = self.face(Text("S'  (−σ)", font_size=24, color=BLUEc).move_to(V3(2.2, -0.6, -1.35)))
        d = arrow3((-2.15, -1.4, lo - 0.45), (-2.15, -1.4, hi - 0.6), GF, 4)
        ld = self.face(Text("d(x)", font_size=24, color=GF).move_to(V3(-2.0, -1.4, -1.55)))
        dips = VGroup(*[arrow3((x, y, z0(x, y) + near - 0.2), (x, y, z0(x, y) + hi + 0.25), GF, 4, 0.16) for x in (-1.2, 0, 1.2) for y in (-0.7, 0.7)])
        a1 = E(r"\lim_{d(\mathbf{x})\to0}\sigma(\mathbf{x})\,d(\mathbf{x})=D(\mathbf{x})", (3.4, 2.2), 40, 6)
        t1 = N("σ grows as d shrinks; the moment points from minus to plus", (3.4, 1.1), GREY_B, 20, 6.4)
        a2 = E(r"\Phi=\frac{1}{4\pi\epsilon_0}\int_S\frac{\sigma\,da'}{|\mathbf{x}-\mathbf{x}'|}-\frac{1}{4\pi\epsilon_0}\int_{S'}\frac{\sigma\,da''}{|\mathbf{x}-\mathbf{x}'+\mathbf{n}d|}", (3.4, -0.25), 30, 6.8)
        a3 = E(r"\frac{1}{|\mathbf{x}+\mathbf{a}|}=\frac{1}{x}+\mathbf{a}\cdot\nabla\left(\frac{1}{x}\right)+\cdots", (3.4, -1.75), 32, 6.8)
        a4 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_S D(\mathbf{x}')\,\mathbf{n}\cdot\nabla'\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)da'", (3.4, -3.15), 30, 6.8)
        bx = box(a4, PHI)
        self.pin(a1, t1, a2, a3, a4, bx)
        self.nar("The second surface problem is a dipole layer. Think of the surface S carrying charge density sigma, with a second surface S prime very close by carrying the opposite density. Now bring the two together while increasing sigma, so that the product of sigma and the separation stays finite. That limit is the dipole moment per unit area, D, directed along the normal from negative to positive. We can superpose point dipoles, or carry out the limit directly. The second way is good vector calculus. Write the potential as the sum of the two sheets, the second one displaced by d along the normal. For small d, expand one over the distance in a Taylor series in three dimensions. The leading terms cancel between the sheets. What survives is D times the normal derivative, with respect to the source point, of one over the distance.",
                 [FadeIn(h), FadeIn(S), FadeIn(S2), FadeIn(plus), FadeIn(minus), FadeIn(ls), FadeIn(ls2), Create(d), FadeIn(ld)],
                 self.go(3.0, 78, -50),
                 [FadeOut(d, ld, ls2, plus, minus), FadeIn(plus_d), cont(Transform(S2, S2c), 2.5), FadeIn(minus_d, shift=OUT * (near - lo))],
                 [FadeIn(a1), FadeIn(t1)],
                 [FadeOut(plus_d, minus_d), Create(dips)],
                 self.go(3.0, 72, -75),
                 FadeIn(a2),
                 FadeIn(a3),
                 self.go(3.0, 80, -90),
                 [FadeIn(a4), Create(bx)])

    def sc62_solid(self):
        self.look(74, -68, at=(-3.3, 0.6))
        h = self.fix(ttl("Dipole layer and solid angle"))
        P = V3(-2.4, 0, 0)
        a, x0 = 1.5, 0.4

        def bowl(off, bumps):
            def f(r, w):
                y, z = r * np.cos(w), r * np.sin(w)
                k = 1 - (r / a) ** 2
                bx_ = k * (0.95 + bumps * (0.55 * np.sin(3.2 * y) * np.cos(2.8 * z) - 0.35))
                return (x0 + off + bx_, y, z)
            return f

        def layer(bumps):
            return VGroup(surf(bowl(0.0, bumps), (0.001, a), (0, TAU), BLUEc, 0.4, (7, 20), 0.6, 0.5),
                          surf(bowl(0.09, bumps), (0.001, a), (0, TAU), REDc, 0.4, (7, 20), 0.6, 0.5))
        S, S2 = keep(layer(0.0)), layer(0.9)
        rim = keep(path3([(x0 + 0.05, a * np.cos(w), a * np.sin(w)) for w in np.linspace(0, TAU, 49)], GF, 5))
        cone = VGroup(*[path3([P, (x0, a * np.cos(w), a * np.sin(w))], GF, 2.2, 0.9, 8) for w in np.linspace(0, TAU, 12, endpoint=False)])
        half = np.arctan(a / (x0 - P[0]))
        om_cap = surf(lambda t, w: P + 1.0 * V3(np.cos(t), np.sin(t) * np.cos(w), np.sin(t) * np.sin(w)), (0.001, half), (0, TAU), GF, 0.55, (4, 16), 0.6, 0.6)
        pdot = keep(dots3([P], WHITE, 22))
        lp = self.face(Text("P", font_size=28, color=WHITE).move_to(P + V3(-0.35, 0, 0)))
        lo = self.face(Text("Ω", font_size=30, color=GF).move_to(P + V3(0.55, 0, 0.95)))
        nv = arrow3((x0 + 1.0, 0, 0), (x0 + 2.0, 0, 0), GLD, 5)
        ln = self.face(Text("n", font_size=28, color=GLD, weight=BOLD).move_to(V3(x0 + 2.2, 0, 0.25)))
        a1 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\,\frac{\mathbf{p}\cdot(\mathbf{x}-\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|^3}", (3.4, 2.4), 34, 6.6)
        t1 = N("the integrand is a point dipole p = n D da'", (3.4, 1.4), GREY_B, 20, 6.6)
        a2 = E(r"\mathbf{n}\cdot\nabla'\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)da'=-\frac{\cos\theta\,da'}{|\mathbf{x}-\mathbf{x}'|^2}=-d\Omega", (3.4, 0.2), 32, 6.8)
        a3 = E(r"\Phi(\mathbf{x})=-\frac{1}{4\pi\epsilon_0}\int_S D(\mathbf{x}')\,d\Omega", (3.4, -1.1), 36, 6.6)
        bx = box(a3, PHI)
        t3 = N("θ: angle between n and the line from P. dΩ > 0 when P sees the negative (blue) side", (3.4, -2.2), GLD, 20, 6.6)
        t4 = N("D constant: Φ = −D Ω / 4πε₀, set by the rim", (3.4, -3.25), GF, 22, 6.6)
        self.pin(a1, t1, a2, a3, bx, t3, t4)
        om, bub = self.ask("doubtful", "Bend it any way I like?", DL, RIGHT, 0.42)
        self.nar("The integrand has a familiar meaning. It is the potential of a point dipole, with moment D times the area, along the normal. There is also a neat geometrical reading. The normal derivative of one over the distance, times the area, is minus the solid angle that the patch subtends at the observation point. The solid angle is counted positive when the observer sees the inner side of the layer, the negative side. So the potential is minus the integral of D over solid angle. If D is constant, the potential is D times the total solid angle, apart from the constant. The shape of the surface does not matter, only its rim. You may bend it freely, as long as you never push it across the observation point.",
                 [FadeIn(h), FadeIn(a1)],
                 [FadeIn(t1), FadeIn(S), Create(rim), FadeIn(pdot), FadeIn(lp), Create(nv), FadeIn(ln)],
                 self.go(3.0, 76, -82),
                 [FadeIn(a2), Create(cone), FadeIn(om_cap), FadeIn(lo)],
                 [FadeIn(t3)] + self.go(3.0, 72, -55),
                 [FadeIn(a3), Create(bx)],
                 FadeIn(t4),
                 [FadeOut(nv, ln), cont(Transform(S, S2), 3.0)],
                 [FadeIn(om), FadeIn(bub)] + self.go(3.0, 76, -78))

    def sc63_jump(self):
        h = ttl("The jump in potential")
        o = (-3.4, -0.2)
        ax = VGroup(arr(P2(-6.6, -0.2), P2(-0.2, -0.2), GREY_B, 2.5, 0.14), arr(P2(-3.4, -3.0), P2(-3.4, 2.3), GREY_B, 2.5, 0.14))
        lz = N("z (axis of a disc)", (-1.0, -0.6), GREY_B, 20, 3)
        lP = N("Φ", (-3.1, 2.4), PHI, 24, 1)
        a, hgt = 1.0, 1.7
        def phi(z):
            return np.sign(z) * hgt * (1 - abs(z) / np.sqrt(z * z + a * a))
        right = plot(lambda z: (o[0] + z, o[1] + phi(z)), 0.001, 3.0, PHI, 200, 5)
        left = plot(lambda z: (o[0] + z, o[1] + phi(z)), -3.0, -0.001, PHI, 200, 5)
        jump = DashedLine(P2(-3.4, -0.2 - hgt), P2(-3.4, -0.2 + hgt), color=GLD, stroke_width=4)
        lu = N("+D/2ε₀", (-4.4, 1.55), PHI, 20, 2)
        ld = N("-D/2ε₀", (-2.4, -1.9), PHI, 20, 2)
        a1 = E(r"\text{small disc: }\ \Phi_{\rm disc}=\mp\frac{D}{2\epsilon_0}\ \text{ on the two sides}", (3.4, 2.2), 30, 6.4)
        a2 = E(r"\text{rest of the layer (with hole): continuous}", (3.4, 1.0), 30, 6.4)
        a3 = E(r"\Phi_2-\Phi_1=D/\epsilon_0", (3.4, -0.3), 40, 6.4)
        t = N("like the jump of the normal field across a charge sheet", (3.4, -1.4), GREY_B, 20, 6.4)
        a4 = E(r"\text{inside: }\ E\,d=\frac{\sigma}{\epsilon_0}\,d\ \to\ \frac{D}{\epsilon_0}", (3.4, -2.6), 34, 6.4)
        self.nar("There is a jump in the potential on crossing a dipole layer. Let the observation point come very close to the layer. Split the layer into a small disc just under the point, and everything else. The disc is small enough to be flat with constant D. Seen from very close, it fills half of all directions. So on the inner side its potential is minus D over two epsilon zero, and on the outer side plus that. The curve shows the exact potential on the axis of a uniformly polarised disc. The remainder, with its hole, is continuous across the plane of the hole. So the total jump in potential is D over epsilon zero. It plays the role that the jump in normal field played for a charge sheet. Physically it is the potential drop inside the layer, the field between the two sheets times their separation, taken before the limit.",
                 [FadeIn(h), Create(ax), FadeIn(lz), FadeIn(lP)],
                 still(),
                 still(),
                 still(),
                 [FadeIn(a1), FadeIn(lu), FadeIn(ld)],
                 [Create(left), Create(right), Create(jump)],
                 FadeIn(a2),
                 [FadeIn(a3), Create(box(a3, PHI))],
                 FadeIn(t),
                 FadeIn(a4),
                 still())

    # ------------------------------------------------------------ 1.7
    def sc70_poisson(self):
        h = ttl("Poisson and Laplace equations")
        a1 = E(r"\nabla\cdot\mathbf{E}=\rho/\epsilon_0", (-3.4, 2.2), 38)
        a2 = E(r"\mathbf{E}=-\nabla\Phi", (3.4, 2.2), 38)
        a3 = E(r"\nabla^2\Phi=-\rho/\epsilon_0", (0, 0.7), 46, 9)
        t3 = N("Poisson equation", (0, -0.2), GLD, 24, 6)
        a4 = E(r"\nabla^2\Phi=0", (0, -1.4), 44, 9)
        t4 = N("Laplace equation: wherever there is no charge", (0, -2.3), GF, 24, 9)
        t5 = N("is our integral really a solution of Poisson's equation? the integrand is singular", (0, -3.3), WHITE, 20, 12)
        self.nar("We now have two differential equations for the electrostatic field. The divergence of E equals rho over epsilon zero. The vanishing curl says that E is minus the gradient of Phi. Combine them, and a single equation for Phi appears. This is the Poisson equation. Where there is no charge, it becomes the Laplace equation. We already have a solution, the integral of the density over distance. Let us check directly that it solves Poisson's equation, which needs care because the integrand is singular.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(t3), Create(box(a3, PHI))],
                 [FadeIn(a4), FadeIn(t4)],
                 still(),
                 FadeIn(t5))

    def sc71_apot(self):
        h = ttl("The a-potential")
        a1 = E(r"\Phi_a(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{x}')}{\sqrt{(\mathbf{x}-\mathbf{x}')^2+a^2}}\,d^3x'", (3.0, 2.3), 34, 7)
        a2 = E(r"\nabla^2\Phi_a=-\frac{1}{4\pi\epsilon_0}\int\rho(\mathbf{x}')\left[\frac{3a^2}{(r^2+a^2)^{5/2}}\right]d^3x'", (3.0, 0.8), 32, 7.4)
        a3 = E(r"4\pi\int_0^\infty\frac{3a^2\,r^2\,dr}{(r^2+a^2)^{5/2}}=4\pi\quad\text{for every }a", (3.0, -0.7), 32, 7)
        a4 = E(r"\nabla^2\Phi_a=-\frac{1}{\epsilon_0}\int_0^R\frac{3a^2}{(r^2+a^2)^{5/2}}\left[\rho(\mathbf{x})+\frac{r^2}{6}\nabla^2\rho+\cdots\right]r^2dr+O(a^2)", (0, -2.0), 30, 13)
        a5 = E(r"\nabla^2\Phi_a=-\frac{\rho(\mathbf{x})}{\epsilon_0}\left(1+O(a^2/R^2)\right)+O(a^2,a^2\log a)\,\nabla^2\rho+\cdots", (0, -3.2), 30, 13)
        ax = axes2((-6.6, -0.6), 5.0, 3.4)
        def f(a, col):
            return plot(lambda r: (-6.6 + 2.0 * r, -0.6 + 0.75 * 3 * a * a * r * r / (r * r + a * a) ** 2.5), 0.0, 2.3, col, 300, 4)
        c1, c2, c3 = f(1.0, EC), f(0.5, GF), f(0.25, GLD)
        cap = N("r² × bracket: same area, packed toward r = 0", (-4.2, -0.95), GLD, 20, 5)
        self.nar("The trick is to soften the singularity. Replace one over the distance by one over the square root of distance squared plus a squared. Call the result the a potential. The true potential is its limit as a goes to zero. Now the Laplacian can be taken inside safely. The bracket is well behaved for any nonzero a, and as a shrinks it piles up at r equals zero. Yet its volume integral stays equal to four pi for every a. Split space by a sphere of fixed radius R around the point x, with rho nearly constant inside and a much smaller than R. The outside contributes something that vanishes like a squared. Inside, expand rho in a Taylor series about x. Doing the radial integral gives minus rho over epsilon zero, plus terms that vanish with a. In the limit we recover the Poisson equation.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(a2),
                 [Create(ax), Create(c1), FadeIn(cap)],
                 [Create(c2), Create(c3), FadeIn(a3)],
                 still(),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 Create(box(a5, GF)))

    def sc72_delta(self):
        h = ttl("The delta function form")
        a1 = E(r"\nabla^2\left(\frac1r\right)=0\quad(r\neq0),\qquad\int\nabla^2\left(\frac1r\right)d^3x=-4\pi", (0, 2.0), 36, 12)
        a2 = E(r"\nabla^2\left(\frac{1}{r}\right)=-4\pi\,\delta(\mathbf{x})", (0, 0.5), 44, 9)
        a3 = E(r"\nabla^2\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)=-4\pi\,\delta(\mathbf{x}-\mathbf{x}')", (0, -1.1), 44, 11)
        t = N("the potential of a unit point source", (0, -2.3), GLD, 24, 9)
        d = dot((-5.6, -3.0), RHO, 0.12)
        rings = VGroup(*[Circle(radius=r, color=PHI, stroke_width=2).move_to(P2(-5.6, -2.4)) for r in (0.25, 0.55, 0.9)])
        rings.move_to(P2(-5.6, -2.8))
        d.move_to(rings)
        self.nar("The same facts can be stated compactly. The Laplacian of one over r vanishes away from the origin. Its volume integral is minus four pi. Those are exactly the properties of minus four pi times a delta function. Moving the source to x prime gives the form we will use again and again. It says that one over the distance is the potential of a unit point source.",
                 FadeIn(h),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 [FadeIn(a3), Create(box(a3, GF))],
                 [FadeIn(t), FadeIn(d), Create(rings)])

    # ------------------------------------------------------------ 1.8
    def sc80_why(self):
        self.look(72, -70, at=(-3.7, -0.4))
        h = self.fix(ttl("Green's theorem: why we need it"))

        def R(t, p):
            return 1.7 * (1 + 0.14 * np.sin(3 * t) * np.sin(2 * p) + 0.08 * np.cos(2 * t))
        V = keep(shell(R, col=GLD, op=0.14, res=(12, 24)))
        inside = keep(dots3([(-0.6, 0.2, 0.4), (0.5, -0.4, -0.5)], [REDc, BLUEc], 26))
        outside = keep(dots3([(-2.6, 0.3, 1.2), (2.5, -0.4, 0.9), (-2.4, -0.3, -1.4), (2.5, 0.4, -1.3)], [REDc, BLUEc, BLUEc, REDc], 22))
        lv = self.fix(N("V, bounded by S", (-3.7, -3.1), GLD, 22, 4))
        lb = self.fix(N("prescribed conditions on S", (-3.7, 2.3), GLD, 22, 5))
        a1 = N("with no boundaries, the integral over charge is all we need", (3.4, 2.0), WHITE, 22, 6)
        a2 = N("real problems: a finite region, with conditions on its surface", (3.4, 0.7), WHITE, 22, 6)
        a3 = N("charges outside could mimic them, but the integral is then awkward (except e.g. images)", (3.4, -0.9), GREY_B, 22, 6)
        a4 = N("tool: Green's identities (1828), from the divergence theorem", (3.4, -2.6), GF, 22, 6)
        self.pin(a1, a2, a3, a4)
        self.nar("If charges were always given and there were no boundaries, the integral for Phi would settle every problem. We would not need Poisson or Laplace equations at all. In fact many problems concern a finite region, with or without charge inside, and prescribed conditions on its surface. Those conditions can be imagined as produced by suitable charges outside the region. But then the integral over all charges is an awkward way to compute, except in simple cases such as image charges. To handle boundaries we need new tools, the identities that George Green published in 1828. They follow from the divergence theorem.",
                 [FadeIn(h), FadeIn(a1), FadeIn(inside)],
                 self.go(3.0, 70, -50),
                 [FadeIn(a2), Create(V), FadeIn(lv), FadeIn(lb)],
                 [FadeIn(outside)] + self.go(3.0, 74, -90),
                 [FadeIn(a3)],
                 FadeIn(a4),
                 self.go(3.0, 70, -65))

    def sc81_identities(self):
        h = ttl("Green's first and second identities")
        a1 = E(r"\int_V\nabla\cdot\mathbf{A}\,d^3x=\oint_S\mathbf{A}\cdot\mathbf{n}\,da,\qquad\mathbf{A}=\phi\nabla\psi", (0, 2.45), 34, 11)
        a2 = E(r"\nabla\cdot(\phi\nabla\psi)=\phi\nabla^2\psi+\nabla\phi\cdot\nabla\psi", (0, 1.35), 34, 11)
        a3 = E(r"\phi\nabla\psi\cdot\mathbf{n}=\phi\frac{\partial\psi}{\partial n}", (0, 0.3), 34, 9)
        a4 = E(r"\int_V\left(\phi\nabla^2\psi+\nabla\phi\cdot\nabla\psi\right)d^3x=\oint_S\phi\frac{\partial\psi}{\partial n}\,da", (0, -0.9), 34, 11)
        a5 = E(r"\int_V\left(\psi\nabla^2\phi+\nabla\psi\cdot\nabla\phi\right)d^3x=\oint_S\psi\frac{\partial\phi}{\partial n}\,da\qquad\text{(swapped)}", (0, -2.0), 32, 11)
        a6 = E(r"\int_V\left(\phi\nabla^2\psi-\psi\nabla^2\phi\right)d^3x=\oint_S\left[\phi\frac{\partial\psi}{\partial n}-\psi\frac{\partial\phi}{\partial n}\right]da", (0, -3.25), 34, 11)
        t = N("∂/∂n: normal derivative, outward from V", (5.0, 0.3), GREY_B, 20, 3.6)
        self.nar("Apply the divergence theorem to a special vector field, phi times the gradient of psi, where both are arbitrary scalar fields. Its divergence has two terms, phi times the Laplacian of psi, and the dot product of the two gradients. On the surface, its normal component is phi times the normal derivative of psi, taken outward from the volume. Substituting gives Green's first identity. Now write the same identity with phi and psi exchanged. Subtract one from the other. The products of gradients cancel. What remains is Green's second identity, usually called Green's theorem.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(t)],
                 [FadeIn(a4), Create(box(a4, EC))],
                 FadeIn(a5),
                 a5.animate.set_color(GLD),
                 [a4[0].animate.set_color(WHITE)],
                 [FadeIn(a6), Create(box(a6, GF))])

    def sc82_integral(self):
        h = ttl("Poisson's equation as an integral equation")
        a1 = E(r"\psi=\frac{1}{R}=\frac{1}{|\mathbf{x}-\mathbf{x}'|},\quad\phi=\Phi,\quad\nabla^2\Phi=-\rho/\epsilon_0", (0, 2.45), 34, 11)
        a2 = E(r"\int_V\left[-4\pi\Phi(\mathbf{x}')\,\delta(\mathbf{x}-\mathbf{x}')+\frac{\rho(\mathbf{x}')}{\epsilon_0R}\right]d^3x'=\oint_S\left[\Phi\frac{\partial}{\partial n'}\left(\frac1R\right)-\frac1R\frac{\partial\Phi}{\partial n'}\right]da'", (0, 1.15), 32, 13)
        a3 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_V\frac{\rho(\mathbf{x}')}{R}\,d^3x'+\frac{1}{4\pi}\oint_S\left[\frac1R\frac{\partial\Phi}{\partial n'}-\Phi\frac{\partial}{\partial n'}\left(\frac1R\right)\right]da'", (0, -0.4), 34, 13)
        t = N("x inside V. x is the observation point, x' is integrated over", (0, -1.45), GREY_B, 22, 11)
        t2 = N("x outside V: the left side is zero", (-3.6, -2.4), GLD, 22, 6)
        t3 = E(r"\text{surface terms}=\ \sigma=\epsilon_0\frac{\partial\Phi}{\partial n'}\ \text{ and }\ D=-\epsilon_0\Phi", (3.1, -2.4), 30, 7)
        t4 = N("their jumps across S give zero field and zero potential outside", (0, -3.3), GF, 22, 12)
        self.nar("Choose psi to be one over R, the distance from the observation point x to the integration point x prime. Choose phi to be the potential itself. The Laplacian of one over R is minus four pi times a delta function, and the Laplacian of Phi is minus rho over epsilon zero. So Green's theorem takes this form. If x lies inside V, the delta function picks out Phi at x, and we can solve for it. The first term is the potential of the charge inside. The second is a surface integral of the potential and its normal derivative. If x lies outside, the left side is zero instead. One might object that one over R is singular. Cutting out a small sphere around x deals with that. The surface terms have a physical reading. One is the potential of a surface charge, epsilon zero times the normal derivative. The other is that of a dipole layer, minus epsilon zero times Phi. Their jumps across S produce exactly zero field and zero potential outside.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 still(),
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(t), Create(box(a3, PHI))],
                 still(),
                 still(),
                 still(),
                 FadeIn(t2),
                 still(),
                 FadeIn(t3),
                 still(),
                 still(),
                 FadeIn(t4))

    def sc83_remarks(self):
        h = ttl("Two remarks on the result")
        S = Circle(radius=0.8, color=GLD, stroke_width=5).move_to(P2(-4.6, 0.8))
        S2 = Circle(radius=2.0, color=GLD, stroke_width=2).move_to(P2(-4.6, 0.3))
        ch = q((-4.6, 0.8), 1, 0.2)
        a1 = E(r"S\to\infty,\ E \text{ falls faster than }R^{-1}:\ \text{only the charge integral is left}", (2.6, 2.1), 32, 8)
        V = blob((-4.6, -1.9), 1.5, 0.9, RHO, 0.3, 4, 0.1)
        a2 = E(r"\rho=0:\ \ \Phi\ \text{inside from}\ \Phi\ \text{and}\ \frac{\partial\Phi}{\partial n}\ \text{on}\ S", (2.6, 0.5), 32, 8)
        a3 = N("this is an integral statement, not yet a solution", (2.6, -0.9), WHITE, 24, 8)
        a4 = N("giving both Φ and ∂Φ/∂n arbitrarily (Cauchy conditions) over-specifies the problem", (2.6, -2.3), REDc, 22, 8)
        self.nar("Two remarks follow. First, push the surface out to infinity. If the field on it falls off faster than one over R, the surface integral vanishes, and we get back the familiar integral over charge. Second, take a region with no charge. Then the potential everywhere inside is expressed through its value and its normal derivative on the surface alone. This may look like the answer to any boundary problem, but it is not. We are not free to choose both of them. Prescribing both, called Cauchy conditions, over specifies the problem.",
                 [FadeIn(h)],
                 [FadeIn(ch), Create(S)],
                 [FadeIn(a1), cont(Transform(S, S2), 2.5)],
                 [FadeOut(S), FadeOut(ch), Create(V)],
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4))

    # ------------------------------------------------------------ 1.9
    def sc90_types(self):
        self.look(74, -90, at=(0.0, -0.4))
        h = self.fix(ttl("Dirichlet and Neumann conditions"))
        Rr = 1.5

        def val(t, p):
            # the harmonic function z + 0.8 x z / R on the sphere r = R
            return np.cos(t) + 0.8 * np.sin(t) * np.cos(p) * np.cos(t)
        d = keep(shell(Rr, c=(-3.5, 0, 0), op=0.75, res=(12, 24), colfn=lambda t, p: ramp(val(t, p)), sop=0.25))
        n = keep(shell(Rr, c=(3.5, 0, 0), col="#BBBBBB", op=0.14, res=(12, 24)))
        narr = VGroup()
        for u in fib3(44):
            x, y, z = u
            slope = z * (1 + 1.6 * x)
            if abs(slope) < 0.12:
                continue
            base = V3(3.5, 0, 0) + Rr * u
            L = 0.38 * np.sign(slope) * min(1.0, abs(slope)) ** 0.6
            if L > 0:
                narr.add(arrow3(base, base + L * u, REDc, 3.5, 0.15))
            else:
                narr.add(arrow3(base - L * u, base, BLUEc, 3.5, 0.15))
        t1 = self.fix(N("Dirichlet: Φ given on S", (-3.5, 2.3), PHI, 26, 6))
        t2 = self.fix(N("Neumann: ∂Φ/∂n given on S", (3.5, 2.3), EC, 26, 6))
        e1 = self.fix(N("colour: the value (red +, blue −)", (-3.5, -2.75), GREY_B, 20, 5.6))
        e2 = self.fix(N("arrows: the outward slope (red +, blue −)", (3.5, -2.75), GREY_B, 20, 5.6))
        q_ = self.fix(N("does each give a unique solution?", (0, -3.45), GLD, 24, 9))
        self.nar("So which boundary conditions give a unique and sensible solution inside a bounded region? Physical experience suggests one answer. Fix the potential on a closed surface, for example with conductors held at chosen potentials. This is the Dirichlet problem. It is also plausible that fixing the normal derivative, which is the normal field or surface charge, everywhere on the surface determines the solution. This is the Neumann condition. We now prove both expectations with Green's first identity.",
                 [FadeIn(h), FadeIn(n), FadeIn(d)],
                 self.go(3.0, 66, -90),
                 [FadeIn(t1), FadeIn(e1)],
                 self.go(3.0, 78, -80),
                 [FadeIn(t2), Create(narr), FadeIn(e2)],
                 self.go(3.0, 72, -100),
                 FadeIn(q_))

    def sc91_unique(self):
        self.look(66, -70, at=(-4.0, -0.1))
        h = self.fix(ttl("Uniqueness proof"))
        a1 = E(r"U=\Phi_2-\Phi_1\quad\text{(two solutions, same data)}", (2.9, 2.45), 34, 7.6)
        a2 = E(r"\nabla^2U=0\ \text{in }V;\quad U=0\ \text{ or }\ \frac{\partial U}{\partial n}=0\ \text{on }S", (2.9, 1.35), 34, 7.6)
        a3 = E(r"\int_V\left(U\nabla^2U+\nabla U\cdot\nabla U\right)d^3x=\oint_SU\frac{\partial U}{\partial n}\,da", (2.9, 0.15), 34, 7.6)
        a4 = E(r"\int_V|\nabla U|^2\,d^3x=0\ \Rightarrow\ \nabla U=0\ \Rightarrow\ U=\text{const}", (2.9, -1.1), 36, 7.6)
        bx = box(a4, GF)
        t = N("a square integrates to zero only if zero everywhere", (2.9, -1.95), GLD, 20, 8)
        a5 = E(r"\text{Dirichlet: }U=0,\ \ \Phi_1=\Phi_2", (2.9, -2.7), 36, 7)
        a6 = E(r"\text{Neumann: unique up to a constant}", (2.9, -3.45), 34, 7)
        self.pin(a1, a2, a3, a4, bx, t, a5, a6)
        A = 1.9

        def bump(k):
            def f(r, w):
                return (r * np.cos(w), r * np.sin(w), k * 1.5 * (1 - (r / A) ** 2) * (1 + 0.6 * r / A * np.cos(w)))
            return surf(f, (0.001, A), (0, TAU), EC, 0.5, (8, 24), 0.8, 0.7)
        U = keep(bump(1.0))
        flat = bump(0.0)
        rim = path3([(A * np.cos(w), A * np.sin(w), 0) for w in np.linspace(0, TAU, 49)], GF, 5)
        cap = self.fix(N("a trial U with U = 0 on the rim (illustrative)", (-3.9, -1.95), GREY_B, 20, 6))
        om, bub = self.ask("thinking", "What about that constant?", DL, RIGHT, 0.42)
        self.nar("Suppose, on the contrary, that there are two solutions of Poisson's equation with the same boundary data. Let U be their difference. The charge cancels, so U satisfies Laplace's equation inside. On the surface, either U vanishes or its normal derivative does. Put U in both places in Green's first identity. On the right side, one factor in the integrand is zero, so the surface term vanishes. On the left, the Laplacian term vanishes too. What is left is the integral of the square of the gradient of U. A square is never negative, so the gradient must vanish everywhere, and U is constant. With Dirichlet data U is zero on the surface, so the constant is zero and the solutions coincide. With Neumann data the solution is unique apart from an additive constant. It never shows in the field, because the gradient of a constant is zero.",
                 [FadeIn(h), FadeIn(U), Create(rim), FadeIn(cap)],
                 FadeIn(a1),
                 FadeIn(a2),
                 self.go(3.0, 72, -45),
                 FadeIn(a3),
                 self.go(3.0, 60, -80),
                 still(),
                 [FadeIn(a4), Create(bx)],
                 [FadeIn(t), cont(Transform(U, flat), 3.0)],
                 FadeIn(a5),
                 FadeIn(a6),
                 [FadeOut(cap), FadeIn(om), FadeIn(bub)])

    def sc92_mixed(self):
        self.look(76, -90, at=(-3.8, -0.15))
        h = self.fix(ttl("Mixed, Cauchy, open surfaces"))
        Rr = 1.75
        top = keep(shell(Rr, col=PHI, op=0.55, res=(6, 24), th=(0.001, PI / 2)))
        bot = keep(shell(Rr, col=EC, op=0.16, res=(6, 24), th=(PI / 2, PI - 0.001)))
        narr = VGroup(*[arrow3(Rr * u, (Rr + 0.45) * u, EC, 3.5, 0.15) for u in fib3(30) if u[2] < -0.05])
        l1 = self.fix(N("Φ given here", (-3.8, 2.25), PHI, 22, 5))
        l2 = self.fix(N("∂Φ/∂n given here", (-3.8, -2.6), EC, 22, 5))
        a1 = N("mixed conditions: still a unique solution", (3.2, 2.3), GF, 24, 7)
        a2 = N("both Φ and ∂Φ/∂n on a closed surface: in general no solution", (3.2, 1.25), REDc, 22, 7)
        a3 = N("the two separate problems are each already unique, and need not agree", (3.2, 0.05), GREY_B, 20, 7)
        a4 = N("open surfaces with Cauchy data need more care (not treated here)", (3.2, -1.5), GREY_B, 20, 7)
        a5 = N("electrostatics: Dirichlet or Neumann on a closed surface, part or all of it possibly at infinity", (3.2, -3.0), GLD, 20, 7)
        self.pin(a1, a2, a3, a4, a5)
        om, bub = self.ask("curious", "Why not fix both, to be safe?", DR, LEFT, 0.42)
        self.nar("The same identity gives a further result. The right side still vanishes if we fix the potential on part of the surface and the normal derivative on the rest. So mixed boundary conditions also give a unique solution. Cauchy conditions, with both fixed on a closed surface, generally give no solution. The reason is that each kind of data alone already fixes a solution, and the two will usually disagree. One can also check that such values, put into the integral relation, do not come back at the surface. The case of Cauchy data on an open surface needs a longer discussion. The conclusion is that an electrostatic problem is specified by Dirichlet or Neumann conditions on a closed surface.",
                 [FadeIn(h), FadeIn(bot), FadeIn(top), Create(narr)],
                 [FadeIn(l1), FadeIn(l2)] + self.go(3.0, 70, -75),
                 FadeIn(a1),
                 [FadeIn(a2), FadeIn(om), FadeIn(bub)],
                 FadeIn(a3),
                 self.go(3.0, 80, -105),
                 [FadeOut(om), FadeOut(bub), FadeIn(a4)],
                 FadeIn(a5))

    def sc95_summary(self):
        h = ttl("What we built")
        ps = VGroup(pill("Coulomb, superposition and Gauss: div E = ρ/ε₀", EC, 9.8, 0.75, 22),
                    pill("curl E = 0, so E = -grad Φ, and Poisson's equation", PHI, 9.8, 0.75, 22),
                    pill("charge sheet: field jumps. dipole layer: potential jumps", PUR, 9.8, 0.75, 22),
                    pill("Green's theorem gives an integral relation for Φ", GF, 9.8, 0.75, 22),
                    pill("Dirichlet or Neumann data give a unique solution", GLD, 9.8, 0.75, 22)).arrange(DOWN, buff=0.35).move_to(P2(0, -0.3))
        ps = with_icons(ps, ["charge", "pot", "capacitor", "region", "one"])
        self.nar("To summarise, Coulomb's law and superposition give Gauss's law. The curl free field has a potential, which obeys Poisson's equation. Surface charge makes the normal field jump, and a dipole layer makes the potential jump. Green's theorem turns Poisson's equation into an integral relation with surface terms. And Dirichlet or Neumann data fix the solution. Next we find that solution formally, using Green functions.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(ps[4]))

    def sc99_end(self):
        self.end_card("J03", "Formal solution with the Green function")
