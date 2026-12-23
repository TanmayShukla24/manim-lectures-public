from ph import *


def charge(pos, q=1, r=0.22):
    return chg(np.array([pos[0], pos[1], 0.0]), q, r)


def dip_lines(c, sep=0.4, n=12, box=(-6.3, -0.5, -2.8, 2.8), col=EC):
    p_pos = P2(c[0], c[1] + sep / 2)
    p_neg = P2(c[0], c[1] - sep / 2)
    F = coul_field([(p_pos, 1.0), (p_neg, -1.0)])
    g = VGroup()
    for a in np.linspace(0.2, TAU + 0.2, n, endpoint=False):
        p0 = p_pos + 0.22 * P2(np.cos(a), np.sin(a))
        pts = stream(F, p0, 0.06, 500, lambda p: np.linalg.norm(p - p_neg) < 0.2, box)
        if len(pts) > 4:
            g.add(poly_line(pts, col, 3, 3))
    return g


def signed_contours(fn, levels, xr, yr, w=2.8, n=170):
    g = VGroup()
    g.add(contours(fn, levels, xr, yr, col=GLD, w=w, n=n))
    g.add(contours(fn, [-l for l in levels], xr, yr, col=GRNc, w=w, n=n))
    return g


class Lecture5(PH):
    def sc00_title(self):
        self.title_card("Lecture 5", "The electric multipole expansion")

    def sc00b_recap(self):
        h = ttl("Last time")
        e1 = X(r"\Phi\to\frac{3V}{2}\frac{a^2}{r^2}\cos\theta", 44).move_to(P2(-2.6, 0.9))
        p1 = pill("far from the shell, one term wins", GLD, 6.8).move_to(P2(-2.6, -0.5))
        p2 = pill("today: why, for any source", PHI, 5.6).move_to(P2(4.0, 0.2))
        gen = X(r"\Phi=\sum_l\left(A_lr^l+\frac{B_l}{r^{l+1}}\right)P_l(\cos\theta)", 32).move_to(P2(-2.6, -2.0))
        self.nar("Last time we solved Laplace's equation on spheres, using powers of r and Legendre polynomials. The potential outside two charged hemispheres fell like one over r squared far away. Only one term of the series was left that far out. Today we ask why, and the answer works for any source.",
                 [FadeIn(h), FadeIn(gen)],
                 FadeIn(e1),
                 FadeIn(p1),
                 FadeIn(p2))

    def sc01_zoom(self):
        h = ttl("Zooming out from a cluster")
        c0 = P2(-3.4, 0.2)
        pts = [(-0.7, 0.5, 1), (0.1, 0.9, 1), (0.8, 0.3, -1), (0.4, -0.6, 1), (-0.5, -0.7, -1), (-0.1, 0.0, 1)]
        cl = VGroup(*[charge((c0[0] + x, c0[1] + y), q, 0.13) for x, y, q in pts])
        circs = VGroup(*[Circle(radius=r, color=GLD, stroke_width=3, stroke_opacity=1 - 0.2 * i).move_to(c0) for i, r in enumerate([0.9, 1.5, 2.1])])
        qt = X(r"Q=\sum q_i", 36).move_to(P2(3.2, 1.2))
        t4 = tg("closer look: smaller corrections, falling faster with distance", P2(3.2, -0.3), GREY_B, 24, 5.6)
        p5 = pill("one power of 1/r at a time", GRNc, 5.2, 0.7, 24).move_to(P2(3.2, -1.6))
        self.nar("Suppose we have a complicated cluster of charges, and we only care about the potential far away. From far away the details blur, as if we were zooming out. The cluster looks like a single point charge carrying the total charge. Look more carefully, and there are corrections, each smaller than the last. The multipole expansion organises these corrections, one power of one over r at a time.",
                 [FadeIn(h), FadeIn(cl)],
                 cont(cl.animate.scale(0.15), 3.5),
                 [Create(circs), FadeIn(qt)],
                 FadeIn(t4),
                 FadeIn(p5))

    def sc02_geometry(self):
        h = ttl("Expanding the inverse distance")
        O = P2(-5.2, -1.3)
        Pp = P2(-0.9, 1.4)
        S = P2(-2.9, -1.0)
        ol = Dot(O, radius=0.08, color=WHITE)
        a1 = arr(O, Pp, EC, 4, 0.2)
        a2 = arr(O, S, GLD, 4, 0.2)
        a3 = DashedLine(S, Pp, color=GREY_B, stroke_width=3)
        pd = Dot(Pp, radius=0.1, color=WHITE)
        sd = chg(S, 1, 0.16)
        lr = X("r", 30, EC).move_to(O + 0.55 * (Pp - O) + UP * 0.35)
        lrp = X("r'", 30, GLD).move_to(O + 0.5 * (S - O) + DOWN * 0.38)
        lR = X(r"|\mathbf{r}-\mathbf{r}'|", 26).move_to(S + 0.5 * (Pp - S) + RIGHT * 0.95)
        ang = Angle(Line(O, S), Line(O, Pp), radius=1.3, color=WHITE)
        lg = X(r"\gamma", 28).move_to(O + 1.7 * np.array([np.cos(0.31), np.sin(0.31), 0]))
        e1 = X(r"|\mathbf{r}-\mathbf{r}'|^2=r^2+r'^2-2rr'\cos\gamma", 30).move_to(P2(2.9, 2.0))
        e2 = X(r"\frac{1}{|\mathbf{r}-\mathbf{r}'|}=\frac{1}{r}\left(1-2t\cos\gamma+t^2\right)^{-1/2},\ \ t=\frac{r'}{r}", 28).move_to(P2(2.9, 0.6))
        e3 = X(r"=\sum_{l=0}^{\infty}\frac{r'^l}{r^{l+1}}P_l(\cos\gamma)", 34).move_to(P2(2.9, -0.8))
        bx = SurroundingRectangle(e3, color=GRNc, buff=0.18, stroke_width=3)
        pl = pill("valid when r > r′", GLD, 4.0, 0.65, 24).move_to(P2(2.9, -2.2))
        self.nar("To expand the potential we need the inverse distance between the observation point and a source point. The law of cosines gives that distance in terms of r, r prime, and the angle gamma between them. Factor out r, and write t for r prime over r, which is small far away. The square root is the generating function of the Legendre polynomials. So the inverse distance becomes a sum of powers, each multiplying a Legendre polynomial of cosine gamma. It converges when the observer is farther out than the source.",
                 [FadeIn(h), FadeIn(ol), FadeIn(a1), FadeIn(a2), FadeIn(pd), FadeIn(sd), FadeIn(lr), FadeIn(lrp), FadeIn(a3), FadeIn(lR), FadeIn(ang), FadeIn(lg)],
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 Create(bx),
                 FadeIn(pl))

    def sc03_series(self):
        h = ttl("The multipole series")
        e = X(r"\Phi(\mathbf{r})=\frac{1}{4\pi\epsilon_0}\sum_l\frac{1}{r^{l+1}}\int r'^lP_l(\cos\gamma)\,\rho(\mathbf{r}')\,d^3r'", 30).move_to(P2(0, 2.15))
        ax = Axes(x_range=[1, 4, 1], y_range=[0, 1.1, 0.5], x_length=5.4, y_length=2.9, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(-3.4, -0.8))
        g1 = ax.plot(lambda r: 1 / r, x_range=[1, 4, 0.02], color=GLD, stroke_width=5)
        g2 = ax.plot(lambda r: 1 / r ** 2, x_range=[1, 4, 0.02], color=EC, stroke_width=5)
        g3 = ax.plot(lambda r: 1 / r ** 3, x_range=[1, 4, 0.02], color=GRNc, stroke_width=5)
        xl = tg("distance r", P2(-3.4, -2.55), GREY_B, 22, 4)
        l0 = pill(r"$l=0$ monopole $\sim\frac{1}{r}$", GLD, 5.0, 0.65, 24).move_to(P2(3.2, 0.6))
        l1 = pill(r"$l=1$ dipole $\sim\frac{1}{r^2}$", EC, 5.0, 0.65, 24).move_to(P2(3.2, -0.4))
        l2 = pill(r"$l=2$ quadrupole $\sim\frac{1}{r^3}$", GRNc, 5.0, 0.65, 24).move_to(P2(3.2, -1.4))
        p5 = pill("far away, the lowest nonzero term wins", PHI, 6.6, 0.65, 24).move_to(P2(3.2, -2.5))
        self.nar("Insert this series into the potential of a charge distribution. The l equals zero term falls like one over r, and is the monopole. The l equals one term falls like one over r squared, and is the dipole. The l equals two term falls like one over r cubed, and is the quadrupole. The farther we go, the fewer terms matter, and the lowest nonzero one wins.",
                 [FadeIn(h), FadeIn(e)],
                 [Create(ax), Create(g1), FadeIn(l0), FadeIn(xl)],
                 [Create(g2), FadeIn(l1)],
                 [Create(g3), FadeIn(l2)],
                 FadeIn(p5))

    def sc04_dipole(self):
        h = ttl("Monopole and dipole")
        c = P2(-3.6, 0.1)
        cs = signed_contours(lambda x, y: (y - c[1]) / ((x - c[0]) ** 2 + (y - c[1]) ** 2 + 1e-4) ** 1.5, [0.12, 0.25, 0.5, 1.0, 2.0], (-6.3, -0.9), (-2.8, 3.0))
        qp = charge((c[0], c[1] + 0.5), 1, 0.16)
        qm = charge((c[0], c[1] - 0.5), -1, 0.16)
        pa = arr(c + DOWN * 0.15, c + UP * 0.95, WHITE, 5, 0.2)
        pl = X(r"\mathbf{p}", 32).next_to(pa, RIGHT, buff=0.12)
        e1 = X(r"Q=\int\rho\,d^3r'", 38).move_to(P2(3.2, 2.1))
        e2 = X(r"\mathbf{p}=\int\mathbf{r}'\rho\,d^3r'", 38).move_to(P2(3.2, 0.9))
        e3 = X(r"\mathbf{p}=q\,\mathbf{d}", 36).move_to(P2(3.2, -0.2))
        e4 = X(r"\Phi_{\text{dip}}=\frac{\mathbf{p}\cdot\hat{\mathbf{r}}}{4\pi\epsilon_0r^2}", 36).move_to(P2(3.2, -1.5))
        bx = SurroundingRectangle(e4, color=GRNc, buff=0.18, stroke_width=3)
        self.nar("The monopole moment is just the total charge, Q. The dipole moment p is the first moment of the charge distribution, and it is a vector. For two opposite charges, plus q and minus q, separated by d, the dipole moment is q d, pointing from minus to plus. The potential of a dipole is p dot r hat over four pi epsilon zero r squared. It is positive on the side the dipole points to, negative on the other side, and zero on the equator.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 [FadeIn(qp), FadeIn(qm), FadeIn(pa), FadeIn(pl), FadeIn(e3)],
                 [FadeIn(e4), Create(bx)],
                 Create(cs))

    def sc05_dfield(self):
        h = ttl("The field of a dipole")
        c = P2(-3.6, -0.9)
        ln = dip_lines(c, 0.8, 18, (-6.4, -0.8, -3.2, 2.4))
        qp = charge((c[0], c[1] + 0.4), 1, 0.14)
        qm = charge((c[0], c[1] - 0.4), -1, 0.14)
        e1 = X(r"\mathbf{E}=\frac{1}{4\pi\epsilon_0r^3}\left[3(\mathbf{p}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}-\mathbf{p}\right]", 30).move_to(P2(3.2, 2.2))
        t2 = pill(r"falls like $\frac{1}{r^3}$", GLD, 3.6, 0.6, 24).move_to(P2(3.2, 1.2))
        axp = c + UP * 1.9
        aa = arr(axp + DOWN * 0.5, axp + UP * 0.6, WHITE, 5, 0.2)
        e4 = X(r"\text{axis:}\ \ E=\frac{2p}{4\pi\epsilon_0r^3}", 32).move_to(P2(3.2, 0.0))
        eqp = c + RIGHT * 2.3
        ab = arr(eqp + UP * 0.2, eqp + DOWN * 0.45, WHITE, 5, 0.2)
        e5 = X(r"\text{equator:}\ \ E=-\frac{p}{4\pi\epsilon_0r^3}", 32).move_to(P2(3.2, -1.3))
        self.nar("The electric field of a dipole is minus the gradient of this potential. It falls like one over r cubed, faster than the field of a point charge. Field lines leave the positive charge, and curl round to the negative one. On the axis the field points along p, and equals two p over four pi epsilon zero r cubed. On the equator it points against p, and is half as large.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(t2),
                 [FadeIn(qp), FadeIn(qm), Create(ln)],
                 [FadeIn(aa), FadeIn(e4)],
                 [FadeIn(ab), FadeIn(e5)])

    def sc06_quad(self):
        h = ttl("The quadrupole")
        c = P2(-3.6, 0.1)
        p0 = pill("total charge zero, dipole moment zero", GREY_B, 5.4, 0.65, 24).move_to(P2(3.2, 2.1))
        cA = charge((c[0], c[1] + 0.9), 1, 0.16)
        cB = charge((c[0], c[1]), -1, 0.22)
        cC = charge((c[0], c[1] - 0.9), 1, 0.16)
        t2 = VGroup(X("+q", 26).next_to(cA, RIGHT, buff=0.15), X("-2q", 26).next_to(cB, RIGHT, buff=0.15), X("+q", 26).next_to(cC, RIGHT, buff=0.15))
        cs = signed_contours(lambda x, y: (2 * (y - c[1]) ** 2 - (x - c[0]) ** 2) / (2 * ((x - c[0]) ** 2 + (y - c[1]) ** 2) ** 2.5 + 1e-6), [0.04, 0.1, 0.25], (-6.3, -0.9), (-2.8, 3.0))
        e3 = X(r"\Phi=\frac{q\,d^2\left(3\cos^2\theta-1\right)}{4\pi\epsilon_0r^3}", 34).move_to(P2(3.2, 0.5))
        e4 = X(r"Q_{ij}=\int\left(3x'_ix'_j-r'^2\delta_{ij}\right)\rho\,d^3r'", 28).move_to(P2(3.2, -0.8))
        t4 = tg("symmetric and traceless: five independent components", P2(3.2, -1.8), GREY_B, 24, 5.6)
        p5 = pill("each moment falls one power faster", GRNc, 5.0, 0.65, 24).move_to(P2(3.2, -3.0))
        self.nar("Next comes the quadrupole, which matters when both the total charge and the dipole moment vanish. A simple example is plus q at plus d, minus two q at the centre, and plus q at minus d, all on the z axis. Its potential falls like one over r cubed, and has the angular shape of P two. In general the quadrupole is a symmetric traceless tensor, with five independent components. Higher multipoles follow the same pattern, each falling one power of r faster.",
                 [FadeIn(h), FadeIn(p0)],
                 [FadeIn(cA), FadeIn(cB), FadeIn(cC), FadeIn(t2)],
                 [Create(cs), FadeIn(e3)],
                 [FadeIn(e4), FadeIn(t4)],
                 FadeIn(p5))

    def sc07_origin(self):
        h = ttl("Moments depend on the origin")
        O1 = P2(-3.4, 0.0)
        O2 = P2(-5.4, -1.4)
        q = charge(O1, 1, 0.2)
        m1 = X(r"O", 30).move_to(O1 + UP * 0.55)
        m2 = X(r"O'", 30).move_to(O2 + DOWN * 0.5)
        d2 = Dot(O2, radius=0.1, color=WHITE)
        pa = arr(O1, O2, GLD, 5, 0.22)
        pl = X(r"\mathbf{a}", 30, GLD).move_to(O2 + 0.5 * (O1 - O2) + DOWN * 0.4 + RIGHT * 0.2)
        t2 = tg("a single charge at O has no dipole moment", P2(3.0, 1.9), GREY_B, 24, 5.8)
        t3 = tg("about O′ its dipole moment is −q a", P2(3.0, 0.6), GREY_B, 24, 5.8)
        e4 = X(r"\mathbf{p}'=\mathbf{p}-Q\,\mathbf{a}", 40).move_to(P2(3.0, -0.8))
        p1 = pill("a moment is origin independent only if all lower moments vanish", GLD, 10.6, 0.7, 24).move_to(P2(0, -2.8))
        self.nar("One subtlety is that a multipole moment depends on the choice of origin. A single charge sitting at the origin has no dipole moment. Shift the origin away, by a displacement a, and the same charge now has a dipole moment of minus q times a. The new moment is the old one minus Q times the shift. So the lowest nonzero moment is the one that does not depend on the origin.",
                 [FadeIn(h)],
                 [FadeIn(q), FadeIn(m1), FadeIn(t2)],
                 [FadeIn(d2), FadeIn(m2), FadeIn(pa), FadeIn(pl), FadeIn(t3)],
                 FadeIn(e4),
                 FadeIn(p1))

    def sc08_infield(self):
        h = ttl("A dipole in an external field")
        c = P2(-3.2, 0.1)
        fa = VGroup(*[arr(P2(-6.3, y), P2(-0.3, y), EC, 3, 0.2).set_opacity(0.5) for y in (-2.2, -1.1, 1.3, 2.4)])
        dip = VGroup(Line(c + DOWN * 0.7, c + UP * 0.7, color=WHITE, stroke_width=5), charge(c + UP * 0.7, 1, 0.17), charge(c + DOWN * 0.7, -1, 0.17))
        dip.rotate(120 * DEGREES - PI / 2, about_point=c)
        tq = X(r"\boldsymbol{\tau}=\mathbf{p}\times\mathbf{E}", 38).move_to(P2(3.2, 2.0))
        u = X(r"U=-\mathbf{p}\cdot\mathbf{E}", 38).move_to(P2(3.2, 0.3))
        f = X(r"\mathbf{F}=(\mathbf{p}\cdot\nabla)\mathbf{E}", 38).move_to(P2(3.2, -1.4))
        t3 = tg("lowest when aligned", P2(3.2, -0.5), GREY_B, 24, 5.6)
        t5 = tg("pulled toward stronger field", P2(3.2, -2.3), GREY_B, 24, 5.6)
        self.nar("Now place a dipole in an external field. The two charges feel equal and opposite forces, which give a torque, p cross E. The torque turns the dipole until it points along the field. The energy is minus p dot E, lowest when the dipole is aligned. In a non uniform field there is also a net force, which pulls the dipole toward stronger field.",
                 [FadeIn(h), FadeIn(fa), FadeIn(dip)],
                 FadeIn(tq),
                 cont(Rotate(dip, angle=-120 * DEGREES, about_point=c), 3.5),
                 [FadeIn(u), FadeIn(t3)],
                 [FadeIn(f), FadeIn(t5)])

    def sc09_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("far away, the potential is a sum of multipole terms", GLD, 10.6, 0.75, 24),
                    pill("monopole Q, dipole p, quadrupole tensor", EC, 10.6, 0.75, 24),
                    pill(r"dipole: $E\sim\frac{1}{r^3}$, torque $\mathbf{p}\times\mathbf{E}$, energy $-\mathbf{p}\cdot\mathbf{E}$", PHI, 10.6, 0.75, 24),
                    pill("the lowest nonzero moment does not depend on the origin", GRNc, 10.6, 0.75, 24)).arrange(DOWN, buff=0.35).move_to(P2(0, 0.3))
        ps = with_icons(ps, ['falloff', 'moments', 'dipole', 'origin'])
        nx = pill("next: matter is made of tiny dipoles", GLD, 7.4, 0.75, 24).move_to(P2(0, -2.9))
        self.nar("Here is what to keep. Far from a source, the potential is a sum of terms falling like one over r to the l plus one. The first are the total charge, the dipole moment and the quadrupole tensor. A dipole makes a field of one over r cubed, feels a torque, and has energy minus p dot E. The lowest nonzero moment does not depend on the origin. Next time we use dipoles to understand what happens inside matter.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(nx))

    def sc99_end(self):
        self.end_card("Lecture 6", "Dielectrics and polarization")
