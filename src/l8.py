from ph import *


def dcurve(L, sgn=1, rmin=0.55, col=BC, w=3, n=200):
    th = np.linspace(0.02, PI - 0.02, n)
    r = L * np.sin(th) ** 2
    keep = r > rmin
    pts = [np.array([sgn * r[i] * np.sin(th[i]), r[i] * np.cos(th[i]), 0.0]) for i in range(n) if keep[i]]
    return pts


def curve_group(c, Ls, rmin, col):
    g = VGroup()
    for L in Ls:
        for sg in (1, -1):
            pts = [c + p for p in dcurve(L, sg, rmin)]
            g.add(poly_line(pts, col, 3, 2))
    return g


def eq_arrows(c, Ls, col):
    g = VGroup()
    for L in Ls:
        for sg in (1, -1):
            p = c + np.array([sg * L, 0.0, 0.0])
            g.add(arr(p + DOWN * 0.2, p + DOWN * 0.55, col, 4, 0.16))
    return g


class Lecture8(PH):
    def sc00_title(self):
        self.title_card("Lecture 8", "Magnetic multipoles")

    def sc00b_recap(self):
        h = ttl("Last time")
        p1 = pill("iron draws field lines in", BC, 5.4).move_to(P2(-3.2, 0.6))
        p2 = pill("a superconductor pushes them out", BC, 7.0).move_to(P2(-2.6, -0.7))
        p3 = pill("today: the far field", GLD, 4.6).move_to(P2(3.6, 0.9))
        kb = X(r"\mathbf{K}_b=\mathbf{M}\times\hat{\mathbf{n}}", 40).move_to(P2(-3.0, 2.0))
        self.nar("Last time we described magnetized matter through its bound currents. Then we borrowed the methods of electrostatics to solve for the field. Iron drew field lines in, and a superconductor pushed them out. Today we study the magnetic field far from a current, and the dipole moment that controls it.",
                 [FadeIn(h), FadeIn(kb)],
                 still(),
                 [FadeIn(p1), FadeIn(p2)],
                 FadeIn(p3))

    def sc01_nomono(self):
        h = ttl("There is no magnetic monopole")
        def magnet(c):
            n = Rectangle(width=1.6, height=0.8, color=BC, fill_color=BC, fill_opacity=0.5, stroke_width=3).move_to(c + P2(-0.8, 0))
            s = Rectangle(width=1.6, height=0.8, color=EC, fill_color=EC, fill_opacity=0.5, stroke_width=3).move_to(c + P2(0.8, 0))
            return VGroup(n, s, X(r"N", 30).move_to(n), X(r"S", 30).move_to(s))
        m1 = magnet(P2(-3.4, 1.6))
        m2 = magnet(P2(-4.6, -0.5)).scale(0.62)
        m3 = magnet(P2(-2.2, -0.5)).scale(0.62)
        e1 = X(r"\nabla\cdot\mathbf{B}=0", 40).move_to(P2(3.2, 2.2))
        e2 = X(r"\mathbf{A}=\frac{\mu_0I}{4\pi}\sum_l\frac{1}{r^{l+1}}\oint r'^lP_l(\cos\gamma)\,d\mathbf{l}'", 28).move_to(P2(2.4, 0.7))
        e3 = X(r"l=0:\ \ \oint d\mathbf{l}'=0", 38).move_to(P2(3.2, -0.7))
        p4 = pill("the dipole is the leading term", GRNc, 5.8, 0.7, 24).move_to(P2(3.2, -2.1))
        self.nar("Magnetic charge has never been found, and the divergence of B is zero. Cut a magnet in half, and you get two smaller magnets, never a lone pole. So in the expansion of the vector potential, the monopole term is absent. The l equals zero term is the integral of dl prime around a closed loop, which vanishes. The dipole is therefore the leading term.",
                 [FadeIn(h), FadeIn(m1), FadeIn(e1)],
                 [FadeIn(m2), FadeIn(m3)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(p4))

    def sc02_loop(self):
        h = ttl("The current loop")
        c = P2(-3.3, -0.3)
        lp = Ellipse(width=2.6, height=0.9, color=GLD, stroke_width=5).move_to(c)
        tips = VGroup(arr(c + P2(-0.3, -0.45), c + P2(0.25, -0.45), GLD, 5, 0.2), arr(c + P2(0.3, 0.45), c + P2(-0.25, 0.45), GLD, 5, 0.2))
        il = X(r"I", 32, GLD).move_to(c + P2(1.7, -0.5))
        ma = arr(c, c + P2(0, 2.0), BC, 6, 0.25)
        ml = X(r"\mathbf{m}", 34, BC).move_to(c + P2(0.4, 1.9))
        e2 = X(r"\mathbf{m}=I\,A\,\hat{\mathbf{n}}", 40).move_to(P2(3.2, 2.1))
        e3 = X(r"\mathbf{A}=\frac{\mu_0}{4\pi}\frac{\mathbf{m}\times\hat{\mathbf{r}}}{r^2}", 38).move_to(P2(3.2, 0.6))
        e4 = X(r"\mathbf{B}=\frac{\mu_0}{4\pi r^3}\left[3(\mathbf{m}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}-\mathbf{m}\right]", 32).move_to(P2(3.2, -1.1))
        bx = SurroundingRectangle(e4, color=GRNc, buff=0.2, stroke_width=3)
        self.nar("The simplest source is a small loop, carrying current I around an area A. Its magnetic dipole moment is I times the area, pointing along the normal by the right hand rule. The vector potential falls like one over r squared, and circles around the axis. The field has exactly the same form as the electric dipole field.",
                 [FadeIn(h), FadeIn(lp), FadeIn(tips), FadeIn(il)],
                 [FadeIn(ma), FadeIn(ml), FadeIn(e2)],
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)])

    def sc03_origin(self):
        h = ttl("Where magnetic moments come from")
        c = P2(-3.3, -0.2)
        orb = Ellipse(width=2.6, height=0.8, color=GREY_B, stroke_width=3).move_to(c)
        ch = chg(c + P2(1.3, 0), 1, 0.17)
        la = arr(c, c + P2(0, 1.8), GLD, 5, 0.22)
        ll = X(r"\mathbf{L}", 32, GLD).move_to(c + P2(0.4, 1.7))
        ma = arr(c + P2(0.9, 0.0), c + P2(0.9, 1.5), BC, 5, 0.22)
        ml = X(r"\mathbf{m}", 32, BC).move_to(c + P2(1.35, 1.5))
        el = chg(c + P2(1.3, 0), -1, 0.17)
        ma2 = arr(c + P2(0.9, 1.5), c + P2(0.9, 0.0), BC, 5, 0.22)
        e1 = X(r"\mathbf{m}=\frac12\int\mathbf{r}'\times\mathbf{J}\,dV", 34).move_to(P2(3.2, 2.1))
        e2 = X(r"\mathbf{m}=\frac{q}{2M}\mathbf{L}", 38).move_to(P2(3.2, 0.7))
        t3 = tg("electron: q < 0, so m points against L", P2(3.2, -0.6), GREY_B, 24, 5.6)
        e4 = X(r"\mu_B=\frac{e\hbar}{2m_e}\approx9.27\times10^{-24}\ \mathrm{J/T}", 30).move_to(P2(3.2, -1.9))
        self.nar("For any steady current distribution, the dipole moment is one half the integral of r cross J. A charge q of mass M circling an orbit has angular momentum L, and a moment proportional to it. For an electron the charge is negative, so m points opposite to L. Spin adds its own moment, and the natural unit is the Bohr magneton.",
                 [FadeIn(h), FadeIn(e1)],
                 [FadeIn(orb), FadeIn(ch), FadeIn(la), FadeIn(ll), FadeIn(ma), FadeIn(ml), FadeIn(e2)],
                 [FadeOut(ch), FadeOut(ma), FadeIn(el), FadeIn(ma2), FadeIn(t3)],
                 FadeIn(e4))

    def sc04_compare(self):
        h = ttl("Two dipoles, one pattern outside")
        cl = P2(-3.4, -0.2)
        cr = P2(3.4, -0.2)
        Ls = [0.9, 1.5, 2.1, 2.7]
        el = curve_group(cl, Ls, 0.55, EC)
        mg = curve_group(cr, Ls, 0.55, BC)
        qp = chg(cl + P2(0, 0.28), 1, 0.13)
        qm = chg(cl + P2(0, -0.28), -1, 0.13)
        lp = Ellipse(width=0.9, height=0.3, color=GLD, stroke_width=4).move_to(cr)
        ea = eq_arrows(cl, Ls[1:], EC)
        ma = eq_arrows(cr, Ls[1:], BC)
        ti1 = tg("electric dipole", cl + P2(0, 1.5), EC, 24, 3.4)
        ti2 = tg("current loop", cr + P2(0, 1.5), BC, 24, 3.4)
        inner_m = VGroup(*[arr(cr + P2(x, -0.5), cr + P2(x, 0.5), BC, 4, 0.14) for x in (-0.15, 0.0, 0.15)])
        inner_e = VGroup(*[arr(cl + P2(x, 0.15), cl + P2(x, -0.15), EC, 4, 0.1) for x in (-0.1, 0.1)])
        self.nar("Far from the source, a current loop and an electric dipole make the same field pattern. Magnetic lines never end, so they close by passing up through the loop. Electric lines end on charges, so inside they run the other way, from plus to minus.",
                 [FadeIn(h), Create(el), Create(mg), FadeIn(qp), FadeIn(qm), FadeIn(lp), FadeIn(ea), FadeIn(ma), FadeIn(ti1), FadeIn(ti2)],
                 FadeIn(inner_m),
                 FadeIn(inner_e))

    def sc05_torque(self):
        h = ttl("A loop in a magnetic field")
        c = P2(-3.2, -0.2)
        fa = VGroup(*[arr(P2(-6.3, y), P2(-0.3, y), BC, 3, 0.2).set_opacity(0.6) for y in (1.8, 0.6, -0.6, -1.8)])
        lp = Ellipse(width=0.3, height=1.2, color=GLD, stroke_width=5).move_to(c)
        ma = arr(c, c + P2(1.1, 0), WHITE, 5, 0.2)
        dip = VGroup(lp, ma)
        dip.rotate(120 * DEGREES, about_point=c)
        tq = X(r"\boldsymbol{\tau}=\mathbf{m}\times\mathbf{B}", 38).move_to(P2(3.2, 2.0))
        u = X(r"U=-\mathbf{m}\cdot\mathbf{B}", 38).move_to(P2(3.2, 0.3))
        t3 = tg("lowest when aligned", P2(3.2, -0.5), GREY_B, 24, 5.6)
        f = X(r"\mathbf{F}=\nabla(\mathbf{m}\cdot\mathbf{B})", 38).move_to(P2(3.2, -1.4))
        self.nar("Place a current loop in a uniform magnetic field B. The field exerts a torque, m cross B, which turns the moment toward the field. The energy is minus m dot B, lowest when m is aligned with B. In a non uniform field there is also a force, the gradient of m dot B.",
                 [FadeIn(h), FadeIn(fa), FadeIn(dip)],
                 [FadeIn(tq), cont(Rotate(dip, angle=-120 * DEGREES, about_point=c), 3.5)],
                 [FadeIn(u), FadeIn(t3)],
                 FadeIn(f))

    def sc06_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("no magnetic charge, so the dipole is the leading term", BC, 10.4, 0.75, 24),
                    pill("a current loop has moment m = I A, along its normal", GLD, 10.4, 0.75, 24),
                    pill("far away its field has the same form as an electric dipole", PHI, 10.4, 0.75, 24),
                    pill("it feels torque m × B and energy −m · B", GRNc, 10.4, 0.75, 24)).arrange(DOWN, buff=0.35).move_to(P2(0, 0.3))
        ps = with_icons(ps, ['nomono', 'loop', 'dipole', 'torque'])
        nx = pill("next: Ampère's law in media", GLD, 6.4, 0.75, 24).move_to(P2(0, -2.9))
        self.nar("Here is what to keep. There is no magnetic charge, so the dipole is the leading term. A current loop has moment I times area, along its normal. Far away, its field has the same form as an electric dipole. It feels a torque and has energy, just like the electric dipole. Next time we look at Ampère's law in media.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(nx))

    def sc99_end(self):
        self.end_card("Lecture 9", "Ampère's law in media")
