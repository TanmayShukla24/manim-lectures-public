from ph import *


def cross_or_dot(pos, kind, col=WHITE, r=0.17):
    pos = np.array([pos[0], pos[1], 0.0])
    c = Circle(radius=r, color=col, stroke_width=3).move_to(pos)
    if kind == "dot":
        return VGroup(c, Dot(pos, radius=0.05, color=col))
    a = r * 0.7
    return VGroup(c, Line(pos + P2(-a, -a), pos + P2(a, a), color=col, stroke_width=3), Line(pos + P2(-a, a), pos + P2(a, -a), color=col, stroke_width=3))


def sphere_lines(c, a, kap, ys, xr=(-6.4, -0.3), yr=(-3.3, 3.2)):
    al = (kap - 1) / (kap + 2)

    def F(p):
        q = p - c
        r = np.linalg.norm(q[:2])
        if r < a:
            return np.array([3 * kap / (kap + 2), 0.0, 0.0])
        u = np.array([q[0] / r, q[1] / r, 0.0])
        x = np.array([1.0, 0.0, 0.0])
        return x + al * a ** 3 * (3 * u[0] * u - x) / r ** 3

    g = VGroup()
    for y in ys:
        pts = stream(F, P2(xr[0], c[1] + y), 0.05, 500, (lambda p: np.linalg.norm((p - c)[:2]) < a * 0.97) if kap == 0 else None, (xr[0], xr[1], yr[0], yr[1]))
        g.add(poly_line(pts, BC, 3, 3))
    return g


class Lecture7(PH):
    def sc00_title(self):
        self.title_card("Lecture 7", "Magnetostatic boundary value problems")

    def sc00b_recap(self):
        h = ttl("Last time")
        p1 = pill("bound charge changes the field", GLD, 6.2).move_to(P2(-3.0, 0.6))
        p2 = pill("D has only free charge as its source", EC, 7.4).move_to(P2(-2.4, -0.7))
        p3 = pill("today: the same story for B", BC, 5.2).move_to(P2(4.0, 0.0))
        dd = X(r"\mathbf{D}=\epsilon_0\mathbf{E}+\mathbf{P}", 40).move_to(P2(-2.6, -2.1))
        self.nar("Last time we saw that a polarized material carries bound charge, which changes the electric field. We collected the polarization into a new field D, with only free charge as its source. In a linear material the result is simply a weaker electric field. Today the magnetic field gets the same treatment, with currents in place of charges.",
                 [FadeIn(h), FadeIn(p1)],
                 [FadeIn(p2), FadeIn(dd)],
                 still(),
                 FadeIn(p3))

    def sc02_scalar(self):
        h = ttl("A scalar potential for H")
        reg = RoundedRectangle(corner_radius=0.2, width=5.0, height=3.6, color=GREY_B, stroke_width=3).move_to(P2(-3.4, -0.3))
        rl = tg("no free current in this region", P2(-3.4, 1.0), GREY_B, 24, 4.4)
        ha = VGroup(*[arr(P2(-5.4, y), P2(-1.9, y), BC, 4, 0.2) for y in (-0.6, -1.3)])
        e1 = X(r"\nabla\times\mathbf{H}=\mathbf{J}_f=0", 38).move_to(P2(3.2, 2.1))
        e2 = X(r"\mathbf{H}=-\nabla\Phi_M", 38).move_to(P2(3.2, 0.9))
        e3 = X(r"\nabla\cdot\mathbf{B}=0\ \Rightarrow\ \nabla^2\Phi_M=0", 34).move_to(P2(3.2, -0.4))
        bx = SurroundingRectangle(e3, color=GRNc, buff=0.2, stroke_width=3)
        p4 = pill("all the electric methods apply", GLD, 5.4, 0.7, 24).move_to(P2(3.2, -2.0))
        self.nar("Where there are no free currents, the curl of H is zero. So H is minus the gradient of a magnetic scalar potential. Since the divergence of B is always zero, the potential obeys Laplace's equation. Every method from the electric lectures now applies.",
                 [FadeIn(h), FadeIn(reg), FadeIn(rl), FadeIn(e1)],
                 [FadeIn(ha), FadeIn(e2)],
                 [FadeIn(e3), Create(bx)],
                 FadeIn(p4))

    def sc01_magnetization(self):
        h = ttl("Magnetization and bound current")
        c = P2(-3.4, -0.2)
        cyl = Rectangle(width=2.0, height=3.2, color=GREY_B, stroke_width=3, fill_color=GREY_D, fill_opacity=0.25).move_to(c)
        ma = VGroup(*[arr(c + P2(x, -1.2), c + P2(x, 1.2), BC, 4, 0.2) for x in (-0.5, 0.5)])
        ml = X(r"\mathbf{M}", 34, BC).move_to(c + P2(0, 1.95))
        cs = VGroup(*[cross_or_dot(c + P2(-1.4, y), "dot") for y in (-1.0, 0.0, 1.0)] + [cross_or_dot(c + P2(1.4, y), "cross") for y in (-1.0, 0.0, 1.0)])
        e1 = X(r"\mathbf{M}=\frac{d\mathbf{m}}{dV}", 38).move_to(P2(3.2, 2.2))
        e2 = X(r"\mathbf{K}_b=\mathbf{M}\times\hat{\mathbf{n}}", 38).move_to(P2(3.2, 0.9))
        e3 = X(r"\mathbf{J}_b=\nabla\times\mathbf{M}", 38).move_to(P2(3.2, -0.3))
        e4 = X(r"\mathbf{H}=\frac{\mathbf{B}}{\mu_0}-\mathbf{M},\ \ \nabla\times\mathbf{H}=\mathbf{J}_f", 32).move_to(P2(3.2, -1.7))
        bx = SurroundingRectangle(e4, color=GRNc, buff=0.2, stroke_width=3)
        self.nar("The magnetization M is the magnetic dipole moment per unit volume. A uniformly magnetized cylinder has no net current inside, but a surface current circulating around its side. The bound surface current is M cross n hat. Where M varies, there is also a bound volume current, the curl of M. Ampère's law then involves a new field H, equal to B over mu zero minus M, whose curl is sourced only by free current.",
                 [FadeIn(h), FadeIn(cyl), FadeIn(ma), FadeIn(ml), FadeIn(e1)],
                 FadeIn(cs),
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)])

    def sc03_analogy(self):
        h = ttl("The electric problem in magnetic dress")
        hd1 = X(r"\text{electric}", 34, GREY_B).move_to(P2(-3.2, 2.3))
        hd2 = X(r"\text{magnetic}", 34, GREY_B).move_to(P2(3.2, 2.3))
        r1 = VGroup(X(r"\mathbf{E}", 44, EC).move_to(P2(-3.2, 1.0)), X(r"\longleftrightarrow", 36).move_to(P2(0, 1.0)), X(r"\mathbf{H}", 44, BC).move_to(P2(3.2, 1.0)))
        r2 = VGroup(X(r"\mathbf{D}", 44, EC).move_to(P2(-3.2, -0.2)), X(r"\longleftrightarrow", 36).move_to(P2(0, -0.2)), X(r"\mathbf{B}", 44, BC).move_to(P2(3.2, -0.2)))
        r3 = VGroup(X(r"\epsilon", 44, EC).move_to(P2(-3.2, -1.4)), X(r"\longleftrightarrow", 36).move_to(P2(0, -1.4)), X(r"\mu=\kappa_m\mu_0", 44, BC).move_to(P2(3.2, -1.4)))
        e5 = X(r"B_{1\perp}=B_{2\perp},\ \ H_{1\parallel}=H_{2\parallel}", 36).move_to(P2(0, -2.8))
        self.nar("Compare the two sets of equations, and the magnetic problem is the electric one with new names. E becomes H, because both are curl free. D becomes B, because both have zero divergence when there are no free sources. Epsilon becomes mu, so a linear magnetic material has B equal to mu times H. The boundary conditions follow, with the normal part of B and the tangential part of H continuous.",
                 [FadeIn(h), FadeIn(hd1), FadeIn(hd2)],
                 FadeIn(r1),
                 FadeIn(r2),
                 FadeIn(r3),
                 FadeIn(e5))

    def sc04_sphere(self):
        h = ttl("A permeable sphere in a uniform field")
        c = P2(-3.3, -0.2)
        a = 1.2
        sph = Circle(radius=a, color=GREY_B, stroke_width=4, fill_color=GREY_D, fill_opacity=0.3).move_to(c)
        ua = VGroup(arr(P2(-6.3, 2.4), P2(-4.3, 2.4), BC, 5, 0.22), X(r"\mathbf{B}_0", 32, BC).move_to(P2(-3.5, 2.4)))
        lines = sphere_lines(c, a, 5.0, np.linspace(-1.5, 1.5, 7))
        e1 = X(r"B_{\text{in}}=\frac{3\kappa_m}{\kappa_m+2}B_0", 36).move_to(P2(3.2, 1.6))
        p2 = pill("κ = 5 (example): lines crowd in", BC, 4.0, 0.7, 24).move_to(P2(3.2, 0.2))
        e3 = X(r"m=4\pi a^3\frac{\kappa_m-1}{\kappa_m+2}\frac{B_0}{\mu_0}", 32).move_to(P2(3.2, -1.3))
        self.nar("Place a sphere of permeability mu in a uniform field B zero. By the electric analogy, the interior field is uniform, and B inside is three kappa over kappa plus two, times B zero. For large kappa the field lines crowd into the sphere, which is why iron concentrates flux. Outside, the sphere looks like a magnetic dipole of moment m.",
                 [FadeIn(h), FadeIn(sph), FadeIn(ua)],
                 FadeIn(e1),
                 [Create(lines), FadeIn(p2)],
                 FadeIn(e3))

    def sc05_super(self):
        h = ttl("The superconducting limit")
        c = P2(-3.3, -0.2)
        a = 1.2
        sph = Circle(radius=a, color=GREY_B, stroke_width=4, fill_color=GREY_D, fill_opacity=0.3).move_to(c)
        ua = VGroup(arr(P2(-6.3, 2.4), P2(-4.3, 2.4), BC, 5, 0.22), X(r"\mathbf{B}_0", 32, BC).move_to(P2(-3.5, 2.4)))
        lines = sphere_lines(c, a, 0.0, np.linspace(-1.8, 1.8, 7))
        ma = arr(c + P2(0.5, 0.0), c + P2(-0.5, 0.0), WHITE, 5, 0.2)
        e1 = X(r"\kappa_m=0:\ \ \mathbf{B}_{\text{in}}=0", 36).move_to(P2(3.2, 1.6))
        p2 = pill("lines are pushed around", BC, 4.4, 0.7, 24).move_to(P2(3.2, 0.3))
        e3 = X(r"m=-2\pi a^3\frac{B_0}{\mu_0}", 36).move_to(P2(3.2, -1.2))
        self.nar("Now take the opposite limit, a superconducting sphere, where kappa is zero. The field cannot penetrate, so B inside is zero. Field lines are pushed around the sphere, which is the Meissner effect. Outside, the sphere acts like a dipole pointing against the applied field.",
                 [FadeIn(h), FadeIn(sph), FadeIn(ua)],
                 FadeIn(e1),
                 [Create(lines), FadeIn(p2)],
                 [FadeIn(ma), FadeIn(e3)])

    def sc06_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("no free current: H comes from a potential obeying Laplace", BC, 10.4, 0.75, 24),
                    pill("magnetization gives bound surface and volume currents", GLD, 10.4, 0.75, 24),
                    pill("the electric results carry over: E → H, D → B, ε → μ", PHI, 10.4, 0.75, 24),
                    pill("iron draws field lines in, a superconductor pushes them out", GRNc, 10.4, 0.75, 24)).arrange(DOWN, buff=0.35).move_to(P2(0, 0.3))
        ps = with_icons(ps, ['laplace', 'surfcurrent', 'swap', 'crowd'])
        nx = pill("next: magnetic multipoles", GLD, 5.6, 0.75, 24).move_to(P2(0, -2.9))
        self.nar("Here is what to keep. With no free current, H is the gradient of a potential that obeys Laplace's equation. Magnetization gives bound currents, on surfaces and inside. The electric results carry over, with E to H, D to B, and epsilon to mu. Iron draws field lines in, while a superconductor pushes them out. Next time we study magnetic multipoles.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(nx))

    def sc99_end(self):
        self.end_card("Lecture 8", "Magnetic multipoles")
