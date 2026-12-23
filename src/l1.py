from ph import *


def charge(pos, q=1, r=0.22):
    return chg(np.array([pos[0], pos[1], 0.0]), q, r)


def row(*m, buff=0.16):
    return VGroup(*m).arrange(RIGHT, buff=buff)


def mag(xc, y, w):
    n = Rectangle(width=w, height=0.8, color=WHITE, stroke_width=3).set_fill(GREY_D, 1).move_to(P2(xc - w / 2, y))
    s = Rectangle(width=w, height=0.8, color=WHITE, stroke_width=3).set_fill(GREY_B, 0.55).move_to(P2(xc + w / 2, y))
    a = Text("N", font_size=24, color=WHITE).move_to(n)
    b = Text("S", font_size=24, color=WHITE).move_to(s)
    return VGroup(n, s, a, b)


class Lecture1(PH):
    def sc00_title(self):
        self.title_card("Lecture 1", "Maxwell's equations and the potentials")

    def sc00b_recap(self):
        h = ttl("Last time")
        q0 = P2(-3.0, 0.2)
        T = ValueTracker(0)
        q = charge(q0)
        rad = VGroup(*[arr(q0 + 0.45 * P2(np.cos(a), np.sin(a)), q0 + 1.6 * P2(np.cos(a), np.sin(a)), EC, 3, 0.18) for a in np.linspace(0, TAU, 10, endpoint=False)])

        def rings():
            t = T.get_value()
            g = VGroup()
            for k in range(5):
                r = (t - 0.9 * k) * 1.0
                if 0.3 < r < 3.3:
                    g.add(Circle(radius=r, color=GLD, stroke_width=3, stroke_opacity=max(0, 1 - r / 3.3)).move_to(q0))
            return g

        rg = always_redraw(rings)
        self.add(rg)
        right = VGroup(pill("the four equations", EC, 4.2), pill("a cleverer way to solve them", PHI, 4.2)).arrange(DOWN, buff=0.5).move_to(P2(3.4, 0.2))
        self.nar("Last time we saw the course in one picture. A charge makes a field. A shaking charge sends out a ripple that travels at the speed of light. Today we write down the four equations behind that picture, and then find a cleverer way to solve them.",
                 FadeIn(h),
                 [FadeIn(q), Create(rad)],
                 cont(T.animate.set_value(4.0), 3.5),
                 LaggedStart(*[FadeIn(p) for p in right], lag_ratio=0.6))

    def sc01_fields(self):
        h = ttl("Two fields, two sources")
        c0 = P2(-3.3, 0.7)
        rng = np.random.RandomState(1)
        dots = VGroup()
        for k in range(14):
            a = rng.uniform(0, TAU)
            r = 0.7 * np.sqrt(rng.uniform(0, 1))
            dots.add(Dot(c0 + r * P2(np.cos(a), np.sin(a)), radius=0.06, color=GLD))
        cloud = Circle(radius=0.85, color=GLD, stroke_width=2).move_to(c0).set_stroke(opacity=0.5)
        w0 = P2(3.3, 0.7)
        wire = Line(w0 + DOWN * 1.0, w0 + UP * 1.0, color=GLD, stroke_width=7)
        jar = arr(w0 + RIGHT * 0.25 + DOWN * 0.3, w0 + RIGHT * 0.25 + UP * 0.6, WHITE, 3, 0.18)
        src = VGroup(cloud, dots, wire, jar)
        lab1 = row(X(r"\rho", 36), Text("charge density", font_size=24, color=GREY_B), buff=0.3).move_to(P2(-3.3, -1.45))
        lab2 = row(X(r"\mathbf{J}", 36), Text("current density", font_size=24, color=GREY_B), buff=0.3).move_to(P2(3.3, -1.45))
        Earr = VGroup(*[arr(c0 + 1.0 * P2(np.cos(a), np.sin(a)), c0 + 1.7 * P2(np.cos(a), np.sin(a)), EC, 3, 0.18) for a in np.linspace(0, TAU, 10, endpoint=False)])
        Brings = VGroup(Ellipse(width=1.4, height=0.5, color=BC, stroke_width=4).move_to(w0 + UP * 1.4),
                        Ellipse(width=2.0, height=0.7, color=BC, stroke_width=4).move_to(w0 + UP * 0.7),
                        Ellipse(width=1.4, height=0.5, color=BC, stroke_width=4).move_to(w0 + UP * 0.0))
        comp1 = X(r"E_x,\ E_y,\ E_z", 30, EC).move_to(P2(-3.3, -2.3))
        comp2 = X(r"B_x,\ B_y,\ B_z", 30, BC).move_to(P2(3.3, -2.3))
        end = tg("six unknown functions of x, y, z and t", P2(0, -3.1), GLD, 26, 10)
        self.nar("Electrodynamics has two fields and two sources. The sources are the charge density rho, and the current density J, which is charge in motion. Charge makes the electric field E. Current makes the magnetic field B. Each field is a vector with three components, so together they are six unknown functions of space and time. Maxwell's equations are the rules that fix all six.",
                 FadeIn(h),
                 [FadeIn(src), FadeIn(lab1), FadeIn(lab2)],
                 Create(Earr),
                 Create(Brings),
                 [FadeIn(comp1), FadeIn(comp2), FadeIn(end)],
                 still())

    def sc02_gauss(self):
        h = ttl("Gauss: charge makes the field")
        c0 = P2(-3.5, 0.2)
        q = charge(c0)
        arrs = VGroup(*[arr(c0 + 0.35 * P2(np.cos(a), np.sin(a)), c0 + 2.1 * P2(np.cos(a), np.sin(a)), EC, 3, 0.18) for a in np.linspace(0, TAU, 8, endpoint=False)])
        surf = DashedVMobject(Circle(radius=1.7, color=GLD, stroke_width=4).move_to(c0), num_dashes=36)
        q2 = charge(P2(-0.3, -1.2), 1, 0.18)
        a2 = arr(P2(-0.55, -1.2), P2(-5.9, -1.2), GREY_B, 2, 0.16)
        t2 = tg("a line that enters and leaves adds nothing", P2(-3.3, -2.75), GREY_B, 22, 6.5)
        lhs = X(r"\nabla\cdot\mathbf{E}", 46)
        eq = X("=", 46)
        rhs = X(r"\frac{\rho}{\epsilon_0}", 46)
        e = row(lhs, eq, rhs, buff=0.25).move_to(P2(3.0, 0.9))
        tag1 = tg("ε₀ is a constant that sets the units", P2(3.0, -0.3), GREY_B, 24, 5.4)
        tag2 = tg("charge is where field lines begin", P2(3.0, -1.5), GLD, 26, 5.4)
        self.nar("The first equation is Gauss's law. Draw any closed surface and count the electric field lines poking out through it. The count depends only on the charge inside. Written locally, it says the divergence of E equals the charge density divided by epsilon zero. Epsilon zero is just a constant that sets the units. So charge is where field lines begin.",
                 [FadeIn(h), FadeIn(q), Create(arrs)],
                 Create(surf),
                 [FadeIn(q2), Create(a2), FadeIn(t2)],
                 LaggedStart(FadeIn(lhs), FadeIn(eq), FadeIn(rhs), lag_ratio=0.5),
                 FadeIn(tag1),
                 FadeIn(tag2))

    def sc03_nomono(self):
        h = ttl("No magnetic charges")
        m1 = mag(0, 0.3, 1.5)
        m2 = VGroup(mag(-1.6, 0.3, 0.75), mag(1.6, 0.3, 0.75))
        loops = VGroup(*[Ellipse(width=w, height=hh, color=BC, stroke_width=3).move_to(P2(0, 0.3)) for w, hh in [(5.2, 2.0), (6.8, 2.9), (8.4, 3.8)]])
        eq = row(X(r"\nabla\cdot\mathbf{B}", 46), X("=", 46), X("0", 46), buff=0.25).move_to(P2(0, -2.6))
        self.nar("The second equation says magnetic field lines never begin or end. Cut a magnet in half and you do not get a lone north pole, you get two smaller magnets. Every magnetic field line closes on itself. In symbols, the divergence of B is zero.",
                 [FadeIn(h), FadeIn(m1)],
                 ReplacementTransform(m1, m2),
                 Create(loops),
                 LaggedStart(*[FadeIn(p) for p in eq], lag_ratio=0.5))

    def sc04_faraday(self):
        h = ttl("Faraday: changing B makes E")
        c = P2(-3.5, -0.9)
        loop = Ellipse(width=3.2, height=1.0, color=GREY_B, stroke_width=5).move_to(c)
        mg = VGroup(Rectangle(width=0.6, height=0.6, color=WHITE, stroke_width=3).set_fill(GREY_D, 1),
                    Rectangle(width=0.6, height=0.6, color=WHITE, stroke_width=3).set_fill(GREY_B, 0.55).shift(DOWN * 0.6),
                    Text("N", font_size=22, color=WHITE), Text("S", font_size=22, color=WHITE).shift(DOWN * 0.6)).move_to(P2(-3.5, 2.0))
        Es = VGroup()
        for a in np.linspace(0.4, TAU + 0.4, 7)[:-1]:
            p = c + P2(1.6 * np.cos(a), 0.5 * np.sin(a))
            tn = P2(-1.6 * np.sin(a), 0.5 * np.cos(a))
            tn = tn / np.linalg.norm(tn)
            Es.add(arr(p - tn * 0.2, p + tn * 0.25, EC, 4, 0.16))
        eq = row(X(r"\nabla\times\mathbf{E}", 44), X("=", 44), X(r"-\frac{\partial\mathbf{B}}{\partial t}", 44), buff=0.25).move_to(P2(3.0, 0.9))
        tag = tg("Lenz: the loop pushes back against the change", P2(3.0, -0.6), GLD, 24, 5.4)
        self.nar("The third equation is Faraday's law. Move a magnet toward a loop of wire and a current flows, even though nothing touched the wire. A changing magnetic field must therefore create an electric field that curls around it. The curl of E equals minus the rate of change of B. The minus sign is Lenz's law.",
                 [FadeIn(h), FadeIn(loop)],
                 [FadeIn(mg), cont(mg.animate.shift(DOWN * 1.2), 3.0)],
                 Create(Es),
                 LaggedStart(*[FadeIn(p) for p in eq], lag_ratio=0.5),
                 FadeIn(tag))

    def sc05_ampere(self):
        h = ttl("Ampère, and Maxwell's fix")
        yv = 0.2
        wl = Line(P2(-6.2, yv), P2(-3.7, yv), color=GLD, stroke_width=6)
        wr = Line(P2(-2.2, yv), P2(-0.2, yv), color=GLD, stroke_width=6)
        j = arr(P2(-6.0, 0.6), P2(-5.0, 0.6), GLD, 3, 0.18)
        ring = Ellipse(width=0.7, height=1.5, color=BC, stroke_width=4).move_to(P2(-5.5, yv))
        p1 = Line(P2(-3.7, -0.5), P2(-3.7, 0.9), color=WHITE, stroke_width=6)
        p2 = Line(P2(-2.2, -0.5), P2(-2.2, 0.9), color=WHITE, stroke_width=6)
        nj = tg("no current between the plates", P2(-3.0, -1.85), GREY_B, 22, 4.6)
        loop = Ellipse(width=0.7, height=2.4, color=GLD, stroke_width=3).move_to(P2(-4.5, 0.2))
        flat = Ellipse(width=0.7, height=2.4, color=GLD, stroke_width=0).set_fill(GLD, 0.18).move_to(P2(-4.5, 0.2))
        bowl = DashedVMobject(ArcBetweenPoints(P2(-4.5, 1.4), P2(-4.5, -1.0), angle=-3.6, color=GLD, stroke_width=3), num_dashes=30)
        Es = VGroup(*[arr(P2(-3.5, yy), P2(-2.4, yy), EC, 4, 0.16) for yy in (-0.2, 0.2, 0.6)])
        ed = tg("the electric field between the plates is changing", P2(-3.0, 1.9), EC, 22, 5.0)
        e1 = row(X(r"\nabla\times\mathbf{B}", 40), X("=", 40), X(r"\mu_0\mathbf{J}", 40), buff=0.2).move_to(P2(3.6, 0.9))
        e2 = X(r"+\,\mu_0\epsilon_0\frac{\partial\mathbf{E}}{\partial t}", 40).next_to(e1, DOWN, buff=0.5, aligned_edge=LEFT)
        bx = SurroundingRectangle(e2, color=GLD, buff=0.15, stroke_width=3)
        self.nar("The fourth equation began as Ampère's law. A current through a wire makes a magnetic field that circles it. Now charge a capacitor. Current flows in the wire, but between the plates there is no current at all. Yet the field around the wire must not depend on which surface we stretch across a loop. Maxwell fixed this by adding a term, the changing electric field between the plates. Now the curl of B equals mu zero J, plus mu zero epsilon zero times the rate of change of E.",
                 [FadeIn(h), FadeIn(wl), FadeIn(j)],
                 Create(ring),
                 [FadeIn(p1), FadeIn(p2), FadeIn(wr)],
                 FadeIn(nj),
                 [FadeIn(loop), FadeIn(flat), Create(bowl)],
                 [Create(Es), FadeIn(ed)],
                 [LaggedStart(*[FadeIn(p) for p in e1], lag_ratio=0.4), FadeIn(e2), Create(bx)])

    def sc06_continuity(self):
        h = ttl("Charge conservation is built in")
        L = -6.2
        l1 = X(r"\nabla\cdot(\nabla\times\mathbf{B})=\mu_0\nabla\cdot\mathbf{J}+\mu_0\epsilon_0\frac{\partial}{\partial t}(\nabla\cdot\mathbf{E})", 32).move_to(P2(L, 1.9), aligned_edge=LEFT)
        l2 = X(r"0=\mu_0\nabla\cdot\mathbf{J}+\mu_0\epsilon_0\frac{\partial}{\partial t}(\nabla\cdot\mathbf{E})", 32).move_to(P2(L, 0.7), aligned_edge=LEFT)
        l3 = X(r"0=\mu_0\nabla\cdot\mathbf{J}+\mu_0\frac{\partial\rho}{\partial t}", 32).move_to(P2(L, -0.5), aligned_edge=LEFT)
        l4 = X(r"\frac{\partial\rho}{\partial t}+\nabla\cdot\mathbf{J}=0", 38).move_to(P2(L, -1.9), aligned_edge=LEFT)
        bx = SurroundingRectangle(l4, color=GRNc, buff=0.2, stroke_width=3)
        t2 = tg("the divergence of a curl is zero", P2(4.6, 0.7), GREY_B, 22, 3.4)
        t3 = tg("Gauss's law replaces ∇·E", P2(4.6, -0.5), GREY_B, 22, 3.4)
        t4 = tg("continuity equation", P2(4.6, -1.9), GRNc, 24, 3.4)
        b1 = tg("if the density at a point drops, current flows out of it", P2(0, -3.0), GLD, 24, 10)
        self.nar("Take the divergence of Ampère's law with Maxwell's term. The divergence of a curl is always zero, so the left side vanishes. On the right, Gauss's law lets us replace the divergence of E by rho over epsilon zero. What remains is the continuity equation. It says that if the density at a point drops, current flows out of it. Without Maxwell's extra term, charge would not be conserved.",
                 [FadeIn(h), FadeIn(l1)],
                 [FadeIn(l2), FadeIn(t2)],
                 [FadeIn(l3), FadeIn(t3)],
                 [FadeIn(l4), Create(bx), FadeIn(t4)],
                 FadeIn(b1),
                 still())

    def sc07_potentials(self):
        h = ttl("From six unknowns to four")
        X0 = -1.6
        p0 = pill("six unknowns: E and B", GREY_B, 4.6).move_to(P2(X0, 2.3))
        l1 = X(r"\mathbf{B}=\nabla\times\mathbf{A}", 40).move_to(P2(X0, 1.3))
        l2 = X(r"\nabla\times\left(\mathbf{E}+\frac{\partial\mathbf{A}}{\partial t}\right)=0", 36).move_to(P2(X0, 0.2))
        l3 = X(r"\mathbf{E}+\frac{\partial\mathbf{A}}{\partial t}=-\nabla\Phi", 36).move_to(P2(X0, -0.9))
        l4 = X(r"\mathbf{E}=-\nabla\Phi-\frac{\partial\mathbf{A}}{\partial t}", 40).move_to(P2(X0, -2.0))
        bx = SurroundingRectangle(l4, color=PHI, buff=0.2, stroke_width=3)
        t1 = tg("allowed because ∇·B = 0", P2(4.7, 1.3), GREY_B, 22, 3.4)
        t2 = tg("Faraday's law", P2(4.7, 0.2), GREY_B, 22, 3.4)
        t3 = tg("zero curl means a gradient", P2(4.7, -0.9), GREY_B, 22, 3.4)
        p1 = pill("four unknowns: one scalar and three components of A", PHI, 8.4).move_to(P2(-0.6, -3.15))
        self.nar("Six unknowns are awkward, so we look for a shortcut. Since the divergence of B is zero, B can always be written as the curl of a vector field A, the vector potential. Put that into Faraday's law, and the curl of E plus the rate of change of A vanishes. A vector with zero curl is a gradient, so that sum equals minus the gradient of a scalar, phi. This gives E in terms of both potentials. Four functions, phi and the three components of A, now describe everything.",
                 [FadeIn(h), FadeIn(p0)],
                 [FadeIn(l1), FadeIn(t1)],
                 [FadeIn(l2), FadeIn(t2)],
                 [FadeIn(l3), FadeIn(t3)],
                 [FadeIn(l4), Create(bx)],
                 FadeIn(p1))

    def sc08_gauge(self):
        h = ttl("Potentials are not unique")
        chi = lambda x, y: np.sin(0.9 * x) * np.cos(0.9 * y) + 0.15 * x
        cs = contours(lambda x, y: chi(x, y), np.linspace(-1.0, 1.0, 9), (-6.2, -3.0), (-2.4, 2.2), col=GRNc, w=2.5, n=120)
        lab = row(X(r"\chi(\mathbf{r},t)", 36, GRNc), buff=0.1).move_to(P2(-4.6, -2.85))
        a1 = X(r"\mathbf{A}'=\mathbf{A}+\nabla\chi", 36).move_to(P2(2.6, 2.1))
        a2 = X(r"\Phi'=\Phi-\frac{\partial\chi}{\partial t}", 36).move_to(P2(2.6, 1.0))
        b1 = X(r"\nabla\times\mathbf{A}'=\mathbf{B}+\nabla\times\nabla\chi=\mathbf{B}", 30).move_to(P2(2.6, -0.2))
        e1 = X(r"-\nabla\Phi'-\frac{\partial\mathbf{A}'}{\partial t}=\mathbf{E}", 32).move_to(P2(2.6, -1.4))
        g = pill("gauge freedom: pick the choice that simplifies", GLD, 8.0, 0.7, 24).move_to(P2(2.4, -2.7))
        self.nar("The potentials come with a freedom. Choose any smooth function chi of space and time. Add its gradient to A, and subtract its time derivative from phi. B is unchanged, because the curl of a gradient is zero. E is unchanged too, because the two changes cancel. This is gauge freedom, and we can spend it to make the equations simpler.",
                 [FadeIn(h)],
                 [Create(cs), FadeIn(lab)],
                 LaggedStart(FadeIn(a1), FadeIn(a2), lag_ratio=0.6),
                 FadeIn(b1),
                 FadeIn(e1),
                 FadeIn(g))

    def sc09_lorenz(self):
        h = ttl("Choosing a gauge: Lorenz")
        pe = X(r"-\nabla^2\Phi-\frac{\partial}{\partial t}(\nabla\cdot\mathbf{A})=\frac{\rho}{\epsilon_0}", 32).move_to(P2(0, 2.1))
        a_l = X(r"\nabla^2\mathbf{A}-\frac{1}{c^2}\frac{\partial^2\mathbf{A}}{\partial t^2}-\nabla", 32)
        a_m = X(r"\left(\nabla\cdot\mathbf{A}+\frac{1}{c^2}\frac{\partial\Phi}{\partial t}\right)", 32)
        a_r = X(r"=-\mu_0\mathbf{J}", 32)
        ae = row(a_l, a_m, a_r, buff=0.1).move_to(P2(0, 0.7))
        bx = SurroundingRectangle(a_m, color=GLD, buff=0.1, stroke_width=3)
        lz = X(r"\nabla\cdot\mathbf{A}+\frac{1}{c^2}\frac{\partial\Phi}{\partial t}=0", 36).move_to(P2(0, -0.9))
        lzt = tg("Lorenz gauge", P2(0, -1.8), GLD, 26, 5)
        f1 = X(r"\left(\nabla^2-\frac{1}{c^2}\frac{\partial^2}{\partial t^2}\right)\Phi=-\frac{\rho}{\epsilon_0}", 34).move_to(P2(0, 1.9))
        f2 = X(r"\left(\nabla^2-\frac{1}{c^2}\frac{\partial^2}{\partial t^2}\right)\mathbf{A}=-\mu_0\mathbf{J}", 34).move_to(P2(0, 0.5))
        bw = pill("both are wave equations, travelling at the speed c", GRNc, 8.6, 0.75, 24).move_to(P2(0, -3.0))
        self.nar("Substitute the potentials into the two remaining equations, Gauss and Ampère. The result is messy, but one combination keeps appearing, the divergence of A plus one over c squared times the rate of change of phi. We are free to set that combination to zero. This choice is called the Lorenz gauge. Now both equations take the same form, with the charge density as the source for phi and the current density as the source for A. Each one is a wave equation, so the potentials travel at the speed c.",
                 [FadeIn(h), FadeIn(pe), FadeIn(ae)],
                 Create(bx),
                 FadeIn(lz),
                 FadeIn(lzt),
                 [FadeOut(pe), FadeOut(ae), FadeOut(bx), FadeIn(f1), FadeIn(f2)],
                 FadeIn(bw))

    def sc10_coulomb(self):
        h = ttl("Another choice: Coulomb gauge")
        L = -6.0
        l1 = X(r"\nabla\cdot\mathbf{A}=0", 42).move_to(P2(-2.6, 1.5))
        l2 = X(r"\nabla^2\Phi=-\frac{\rho}{\epsilon_0}", 42).move_to(P2(-2.6, 0.1))
        t1 = tg("the gauge condition", P2(3.4, 1.5), GREY_B, 24, 5.0)
        t2 = tg("Poisson's equation: no time derivatives", P2(3.4, 0.1), GREY_B, 24, 5.0)
        b1 = pill("Φ answers to the charges instantly, but only E and B are measured", PHI, 9.6, 0.8, 24).move_to(P2(0, -1.4))
        b2 = pill("natural for static problems: where the next lecture begins", GRNc, 9.6, 0.8, 24).move_to(P2(0, -2.6))
        self.nar("There is a second popular choice. In the Coulomb gauge we demand that the divergence of A is zero. Then Gauss's law becomes Poisson's equation for phi alone, with no time derivatives. So phi answers to the charges instantly, which sounds wrong, but phi by itself is not measured, and the vector potential carries a compensating piece. For static problems this is the natural choice, and it is where the next lecture begins.",
                 FadeIn(h),
                 [FadeIn(l1), FadeIn(t1)],
                 [FadeIn(l2), FadeIn(t2)],
                 FadeIn(b1),
                 FadeIn(b2))

    def sc11_static(self):
        h = ttl("Check: a static point charge")
        c0 = P2(-3.5, -0.1)
        q = charge(c0)
        cs = VGroup(*[Circle(radius=r, color=PHI, stroke_width=2.5).move_to(c0) for r in (0.7, 1.1, 1.6, 2.3)])
        Es = VGroup(*[arr(c0 + 0.45 * P2(np.cos(a), np.sin(a)), c0 + 2.6 * P2(np.cos(a), np.sin(a)), EC, 3, 0.18) for a in np.linspace(0, TAU, 8, endpoint=False)])
        l1 = X(r"\nabla^2\Phi=-\frac{\rho}{\epsilon_0}", 40).move_to(P2(3.0, 2.0))
        l2 = X(r"\Phi=\frac{q}{4\pi\epsilon_0 r}", 44).move_to(P2(3.0, 0.7))
        l3 = X(r"\mathbf{E}=-\nabla\Phi=\frac{q}{4\pi\epsilon_0 r^2}\hat{\mathbf{r}}", 38).move_to(P2(3.0, -0.8))
        t3 = tg(r"the Coulomb field, falling off as $\frac{1}{r^2}$", P2(3.0, -1.9), GREY_B, 24, 5.4)
        self.nar("Test the machinery on the simplest case, a single point charge at rest. Nothing depends on time, so the wave equation for phi collapses to Poisson's equation. Its solution is phi equals q over four pi epsilon zero r. Taking minus the gradient recovers the Coulomb field, pointing away from the charge and falling as one over r squared.",
                 [FadeIn(h), FadeIn(q)],
                 FadeIn(l1),
                 [FadeIn(l2), Create(cs)],
                 [FadeIn(l3), Create(Es), FadeIn(t3)])

    def sc12_retarded(self):
        h = ttl("The news travels at c")
        eq = X(r"\Phi(\mathbf{r},t)=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{r}',t_r)}{|\mathbf{r}-\mathbf{r}'|}\,d^3r'", 36).move_to(P2(0, 2.15))
        src0 = P2(-4.0, -0.5)
        obs0 = P2(2.8, -0.5)
        src = charge(src0, 1, 0.2)
        obs = Dot(obs0, radius=0.14, color=WHITE)
        obt = tg("observer", obs0 + RIGHT * 1.1, GREY_B, 22, 3)
        dl = DashedLine(src0 + RIGHT * 0.3, obs0 - RIGHT * 0.2, color=GREY_B, stroke_width=2)
        tr = X(r"t_r=t-\frac{|\mathbf{r}-\mathbf{r}'|}{c}", 40).move_to(P2(-3.4, -1.9))
        a0 = Arc(radius=0.3, start_angle=-PI / 10, angle=PI / 5, arc_center=src0, color=GLD, stroke_width=4)
        a1 = Arc(radius=6.8, start_angle=-PI / 10, angle=PI / 5, arc_center=src0, color=GLD, stroke_width=4)
        end = pill("a distant source is seen as it was, not as it is", GRNc, 8.6, 0.75, 24).move_to(P2(0, -3.05))
        self.nar("Solving these wave equations gives a striking result. The potential at a point is built from the charge as it was a moment earlier, not as it is now. That earlier moment, the retarded time, is the present time minus the distance divided by c. If the source changes, the observer learns about it only after the light travel delay. The radiation lectures later in the course rest on this one idea.",
                 [FadeIn(h), FadeIn(eq)],
                 [FadeIn(src), FadeIn(obs), FadeIn(obt), Create(dl)],
                 FadeIn(tr),
                 [FadeIn(a0), cont(Transform(a0, a1), 4.5)],
                 FadeIn(end))

    def sc13_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("charge and current are the sources of E and B", GLD, 9.6, 0.8, 24),
                    pill("four equations: Gauss, no monopoles, Faraday, Ampère–Maxwell", EC, 9.6, 0.8, 24),
                    pill("potentials trade six unknowns for four, with a gauge freedom", PHI, 9.6, 0.8, 24),
                    pill("Lorenz gauge: wave equations, retarded solutions", GRNc, 9.6, 0.8, 24)).arrange(DOWN, buff=0.4).move_to(P2(0, 0.1))
        ps = with_icons(ps, ['charge', 'eqs', 'pot', 'wave'])
        nx = pill("next: boundaries, and the Green function", GLD, 7.6, 0.8, 24).move_to(P2(0, -3.0))
        self.nar("Here is the picture to keep. Charge and current are the sources, and four equations tell us the fields. The potentials trade six unknowns for four, at the price of a gauge freedom. In the Lorenz gauge they obey wave equations, whose solutions are retarded. Next time we turn to boundaries, which is where the real work of the course starts.",
                 FadeIn(h),
                 [FadeIn(ps[0]), FadeIn(ps[1])],
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(nx))

    def sc99_end(self):
        self.end_card("Lecture 2", "Boundary value problems and the Green function")
