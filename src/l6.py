from ph import *


def charge(pos, q=1, r=0.16):
    return chg(np.array([pos[0], pos[1], 0.0]), q, r)


def mol(pos, ang, d=0.2, r=0.36):
    pos = np.array([pos[0], pos[1], 0.0])
    u = np.array([np.cos(ang), np.sin(ang), 0.0])
    body = Circle(radius=r, color=GREY_B, stroke_width=2, fill_color=GREY_D, fill_opacity=0.25).move_to(pos)
    pl = Dot(pos + d * u, radius=0.09, color=REDc)
    mn = Dot(pos - d * u, radius=0.09, color=BLUEc)
    return VGroup(body, pl, mn)


class Lecture6(PH):
    def sc00_title(self):
        self.title_card("Lecture 6", "Dielectrics and polarization")

    def sc00b_recap(self):
        h = ttl("Last time")
        e1 = X(r"U=-\mathbf{p}\cdot\mathbf{E}", 44).move_to(P2(-3.0, 0.8))
        p1 = pill("a dipole turns to line up with E", GLD, 6.0).move_to(P2(-3.0, -0.6))
        p2 = pill("today: matter is full of dipoles", PHI, 6.0).move_to(P2(3.6, 0.1))
        series = X(r"\Phi=\frac{Q}{4\pi\epsilon_0r}+\frac{\mathbf{p}\cdot\hat{\mathbf{r}}}{4\pi\epsilon_0r^2}+\cdots", 38).move_to(P2(0, 2.2))
        self.nar("Last time we expanded the potential of any source into a series of moments. The total charge comes first, and the dipole moment comes next. A dipole in an external field turns to line up with it. Today we ask what happens when matter, which is full of tiny dipoles, sits in a field.",
                 FadeIn(h),
                 FadeIn(series),
                 [FadeIn(e1), FadeIn(p1)],
                 FadeIn(p2))

    def sc01_molecules(self):
        h = ttl("Matter in an electric field")
        rng = np.random.RandomState(4)
        mols = VGroup()
        angs = []
        for i in range(4):
            for j in range(3):
                a = rng.uniform(0, TAU)
                angs.append(a)
                mols.add(mol((-5.6 + 1.25 * i, 1.2 - 1.2 * j), a))
        fa = VGroup(*[arr(P2(-6.2, y), P2(-0.3, y), EC, 3, 0.2).set_opacity(0.6) for y in (1.8, 0.6, -0.6, -1.8)])
        t1 = tg("polar molecule: permanent dipole, random directions", P2(3.2, 1.8), GREY_B, 24, 5.8)
        t2 = tg("field turns them, thermal motion resists", P2(3.2, 0.2), GREY_B, 24, 5.8)
        t3 = tg("nonpolar atom: the field induces a dipole", P2(3.2, -1.4), GREY_B, 24, 5.8)
        rots = AnimationGroup(*[m.animate.rotate(-a + 0.25 * np.sin(5 * a), about_point=m[0].get_center()) for m, a in zip(mols, angs)])
        self.nar("Matter is made of atoms and molecules, which are neutral overall but can carry electric dipole moments. Some molecules, like water, have a permanent dipole moment, but thermal motion points them in random directions. An applied field exerts a torque, and the dipoles line up a little against the thermal jiggling. Even nonpolar atoms acquire an induced dipole, as the field pulls the charge clouds apart.",
                 [FadeIn(h), FadeIn(mols)],
                 FadeIn(t1),
                 [FadeIn(fa), cont(rots, 3.0), FadeIn(t2)],
                 FadeIn(t3))

    def sc02_polarization(self):
        h = ttl("Polarization and bound charge")
        c = P2(-3.2, -0.1)
        slab = Rectangle(width=3.4, height=2.4, color=GREY_B, stroke_width=3, fill_color=GREY_D, fill_opacity=0.25).move_to(c)
        pa = VGroup(*[arr(c + P2(-1.2, y), c + P2(1.2, y), WHITE, 4, 0.2) for y in (-0.8, 0.0, 0.8)])
        pl = X(r"\mathbf{P}", 34).move_to(c + P2(0.0, 1.65))
        sp = VGroup(*[charge(c + P2(1.7, y), 1, 0.11) for y in (-0.9, -0.45, 0.0, 0.45, 0.9)])
        sn = VGroup(*[charge(c + P2(-1.7, y), -1, 0.11) for y in (-0.9, -0.45, 0.0, 0.45, 0.9)])
        e1 = X(r"\mathbf{P}=\frac{d\mathbf{p}}{dV}", 40).move_to(P2(3.2, 2.0))
        e2 = X(r"\sigma_b=\mathbf{P}\cdot\hat{\mathbf{n}}", 40).move_to(P2(3.2, 0.6))
        e3 = X(r"\rho_b=-\nabla\cdot\mathbf{P}", 40).move_to(P2(3.2, -0.8))
        p5 = pill("bound charge is real but stays put", GRNc, 5.6, 0.7, 24).move_to(P2(3.2, -2.2))
        self.nar("The polarization P is the dipole moment per unit volume. In a uniform slab the dipole ends cancel inside, but leave a layer of charge on each surface. This bound surface charge density is P dot n hat. If P varies in space, the cancellation fails inside too, leaving bound volume charge equal to minus the divergence of P. Bound charge is real charge, it just cannot leave its molecule.",
                 [FadeIn(h), FadeIn(slab), FadeIn(pa), FadeIn(pl), FadeIn(e1)],
                 [FadeIn(sp), FadeIn(sn)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(p5))

    def sc03_displacement(self):
        h = ttl("The displacement field D")
        e1 = X(r"\nabla\cdot\mathbf{E}=\frac{\rho_f+\rho_b}{\epsilon_0}", 36).move_to(P2(0, 2.1))
        e2 = X(r"\nabla\cdot\left(\epsilon_0\mathbf{E}+\mathbf{P}\right)=\rho_f", 36).move_to(P2(0, 0.9))
        e3 = X(r"\mathbf{D}=\epsilon_0\mathbf{E}+\mathbf{P},\ \ \nabla\cdot\mathbf{D}=\rho_f", 36).move_to(P2(0, -0.3))
        bx = SurroundingRectangle(e3, color=GRNc, buff=0.2, stroke_width=3)
        e4 = X(r"\mathbf{P}=\epsilon_0\chi\,\mathbf{E}", 36).move_to(P2(-3.0, -1.6))
        e5 = X(r"\mathbf{D}=\epsilon\mathbf{E},\ \ \epsilon=\kappa\epsilon_0,\ \ \kappa=1+\chi", 34).move_to(P2(2.4, -1.6))
        p6 = pill("D is sourced only by free charge", GLD, 6.4, 0.7, 24).move_to(P2(0, -2.7))
        self.nar("Gauss's law for E now needs the bound charge as well as the free charge. Substituting rho bound equals minus the divergence of P, we can move the polarization to the left side. The combination in brackets is called D, the displacement field. For most materials P is proportional to E, with susceptibility chi. Then D is epsilon times E, where epsilon is kappa times epsilon zero, and kappa is one plus chi. So D is sourced only by free charge, which is the charge we control.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 [FadeIn(e3), Create(bx)],
                 FadeIn(e4),
                 FadeIn(e5),
                 FadeIn(p6))

    def sc04_capacitor(self):
        h = ttl("A slab in a capacitor")
        c = P2(-3.3, -0.1)
        top = Line(c + P2(-2.3, 1.5), c + P2(2.3, 1.5), color=WHITE, stroke_width=6)
        bot = Line(c + P2(-2.3, -1.5), c + P2(2.3, -1.5), color=WHITE, stroke_width=6)
        fx = [-1.8, -1.2, -0.6, 0.0, 0.6, 1.2, 1.8]
        fp = VGroup(*[charge(c + P2(x, 1.72), 1, 0.1) for x in fx])
        fn = VGroup(*[charge(c + P2(x, -1.72), -1, 0.1) for x in fx])
        slab = Rectangle(width=4.0, height=2.0, color=GREY_B, stroke_width=2, fill_color=GREY_D, fill_opacity=0.3).move_to(c)
        bn = VGroup(*[charge(c + P2(x, 0.78), -1, 0.1) for x in fx[::1]])
        bp = VGroup(*[charge(c + P2(x, -0.78), 1, 0.1) for x in fx[::1]])
        ea = VGroup(*[arr(c + P2(x, 0.55), c + P2(x, -0.55), EC, 4, 0.18) for x in (-1.2, 0.0, 1.2)])
        e1 = X(r"E=\frac{\sigma_f}{\kappa\,\epsilon_0}", 40).move_to(P2(3.2, 1.6))
        e2 = X(r"V=\frac{V_0}{\kappa}", 40).move_to(P2(3.2, 0.0))
        e3 = X(r"C=\kappa\,C_0", 44).move_to(P2(3.2, -1.5))
        bx = SurroundingRectangle(e3, color=GRNc, buff=0.2, stroke_width=3)
        self.nar("Put a dielectric slab between the plates of a capacitor that holds free charge sigma. The field polarizes the slab, which puts negative bound charge next to the positive plate, and positive bound charge next to the negative one. The bound charge partly cancels the free charge, so the field inside is reduced by the factor kappa. With the same charge but a smaller field, the voltage drops by the same factor. So the capacitance grows by the factor kappa, which is why capacitors are filled with dielectrics.",
                 [FadeIn(h), FadeIn(top), FadeIn(bot), FadeIn(fp), FadeIn(fn), FadeIn(slab)],
                 [FadeIn(bn), FadeIn(bp)],
                 [FadeIn(ea), FadeIn(e1)],
                 FadeIn(e2),
                 [FadeIn(e3), Create(bx)])

    def sc05_boundary(self):
        h = ttl("Field lines at an interface")
        O = P2(-3.2, -0.2)
        L = 2.2
        t1 = 30 * DEGREES
        t2 = np.arctan(4 * np.tan(t1))
        d1 = np.array([np.sin(t1), -np.cos(t1), 0])
        d2 = np.array([np.sin(t2), -np.cos(t2), 0])
        iface = Line(O + LEFT * 2.8, O + RIGHT * 2.8, color=WHITE, stroke_width=4)
        nrm = DashedLine(O + UP * 2.0, O + DOWN * 2.0, color=GREY_B, stroke_width=2)
        l1 = arr(O - L * d1, O, EC, 5, 0.2)
        l2 = arr(O, O + 1.5 * d2, EC, 5, 0.2)
        a1 = X(r"\theta_1", 30).move_to(O + P2(0.35, 0.9))
        a2 = X(r"\theta_2", 30).move_to(O + P2(0.6, -0.75))
        m1 = tg("medium 1, ε₁", O + P2(2.0, 1.6), GREY_B, 24, 3.0)
        m2 = tg("medium 2, ε₂ = 4ε₁ (example)", O + P2(2.1, -1.7), GREY_B, 24, 3.4)
        e1 = X(r"D_{1\perp}=D_{2\perp}", 38).move_to(P2(3.2, 2.1))
        e2 = X(r"E_{1\parallel}=E_{2\parallel}", 38).move_to(P2(3.2, 0.8))
        e3 = X(r"\frac{\tan\theta_1}{\tan\theta_2}=\frac{\epsilon_1}{\epsilon_2}", 40).move_to(P2(3.2, -0.7))
        p4 = pill("bigger ε, flatter line", GLD, 4.4, 0.7, 24).move_to(P2(3.2, -2.2))
        self.nar("At the boundary between two dielectrics, the normal component of D is continuous, because there is no free surface charge. The tangential component of E is continuous, because E has no curl. Combine the two, and a field line bends at the interface, with the tangent of the angle proportional to epsilon. The line lies closer to the interface in the medium with the larger epsilon.",
                 [FadeIn(h), FadeIn(iface), FadeIn(nrm), FadeIn(m1), FadeIn(m2), FadeIn(e1)],
                 FadeIn(e2),
                 [FadeIn(l1), FadeIn(l2), FadeIn(a1), FadeIn(a2), FadeIn(e3)],
                 FadeIn(p4))

    def sc06_sphere(self):
        h = ttl("A dielectric sphere in a uniform field")
        c = P2(-3.3, -0.2)
        a = 1.2
        kap = 5.0
        al = (kap - 1) / (kap + 2)

        def F(p):
            q = p - c
            r = np.linalg.norm(q[:2])
            if r < a:
                return np.array([3 / (kap + 2), 0.0, 0.0])
            u = np.array([q[0] / r, q[1] / r, 0.0])
            x = np.array([1.0, 0.0, 0.0])
            return x + al * a ** 3 * (3 * u[0] * u - x) / r ** 3

        sph = Circle(radius=a, color=GREY_B, stroke_width=4, fill_color=GREY_D, fill_opacity=0.3).move_to(c)
        kt = X(r"\kappa=5\ \text{(example)}", 28).move_to(c + P2(0, 0.0))
        ua = VGroup(arr(P2(-6.3, 2.4), P2(-4.3, 2.4), EC, 5, 0.22), X(r"\mathbf{E}_0", 32).move_to(P2(-3.6, 2.4)))
        lines = VGroup()
        for y in np.linspace(-1.0, 1.0, 6):
            pts = stream(F, P2(-6.4, c[1] + y), 0.06, 400, None, (-6.4, -0.3, -3.3, 3.2))
            lines.add(poly_line(pts, EC, 3, 3))
        e1 = X(r"\Phi_{\text{out}}=-E_0r\cos\theta+\frac{\kappa-1}{\kappa+2}\frac{E_0a^3\cos\theta}{r^2}", 26).move_to(P2(3.2, 2.2))
        e2 = X(r"\Phi_{\text{in}}=-\frac{3}{\kappa+2}E_0\,r\cos\theta", 28).move_to(P2(3.2, 1.0))
        t3 = pill("match Φ and D⊥ at r = a", GLD, 4.8, 0.65, 24).move_to(P2(3.2, 0.0))
        e4 = X(r"E_{\text{in}}=\frac{3}{\kappa+2}E_0", 34).move_to(P2(3.2, -1.1))
        e5 = X(r"p=4\pi\epsilon_0a^3\frac{\kappa-1}{\kappa+2}E_0", 30).move_to(P2(3.2, -2.3))
        p6 = pill("κ → ∞: a conductor, no field inside", GRNc, 6.2, 0.65, 24).move_to(P2(0.2, -3.3))
        self.nar("As an example, place a dielectric sphere in a uniform field E zero. Outside the sphere the potential is the uniform field plus a dipole term, and inside it is a uniform field. Matching the potential and the normal component of D at the surface fixes the coefficients. Inside, the field is uniform and weaker than E zero, by the factor three over kappa plus two. The sphere acts like a dipole, with a moment proportional to kappa minus one over kappa plus two. A conductor is the limit of large kappa, where the interior field vanishes.",
                 [FadeIn(h), FadeIn(sph), FadeIn(ua)],
                 [FadeIn(e1), FadeIn(e2)],
                 FadeIn(t3),
                 [Create(lines), FadeIn(e4), FadeIn(kt)],
                 FadeIn(e5),
                 FadeIn(p6))

    def sc07_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("polarization P is the dipole moment per volume", GLD, 10.4, 0.75, 24),
                    pill("bound charge appears on surfaces and inside the material", EC, 10.4, 0.75, 24),
                    pill("D = ε₀E + P has free charge as its only source", PHI, 10.4, 0.75, 24),
                    pill("a linear dielectric weakens E by κ and raises C by κ", GRNc, 10.4, 0.75, 24)).arrange(DOWN, buff=0.35).move_to(P2(0, 0.3))
        ps = with_icons(ps, ['polar', 'bound', 'free', 'capacitor'])
        nx = pill("next: a magnetic field with no currents", GLD, 7.4, 0.75, 24).move_to(P2(0, -2.9))
        self.nar("Here is what to keep. Polarization is the dipole moment per unit volume. It produces bound charge on surfaces and inside the material. D equals epsilon zero E plus P, and only free charge sources it. A linear dielectric weakens the field by kappa, and raises capacitance by kappa. Next time we turn to magnetic fields.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(nx))

    def sc99_end(self):
        self.end_card("Lecture 7", "Magnetostatic boundary value problems")
