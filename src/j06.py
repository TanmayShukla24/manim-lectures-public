from ph import *
from up3d_C import *
from jhelp_c import *
from three_d import ThreeD


class J06(Up3D, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Lecture J06", "Electric multipole expansion")

    # ------------------------------------------------------------------ 4.1
    def sc01_setup(self):
        self.look(68, -110, at=(-3.6, -0.3))
        h = self.fix(ttl("Multipole expansion"))
        rng = np.random.default_rng(3)
        pts = []
        while len(pts) < 260:
            p = rng.uniform(-1.0, 1.0, 3)
            if (p[0] / 0.95) ** 2 + (p[1] / 0.75) ** 2 + ((p[2] - 0.25 * p[0] ** 2) / 0.65) ** 2 < 1:
                pts.append(p)
        bl = key(cloud3(pts, RHO, 6, 0.75))
        lab = self.fix(N("ρ(x′), illustrative", -3.6, -2.55, RHO, 22))
        R = 1.6
        sph = surf(lambda t, p: (R * np.sin(t) * np.cos(p), R * np.sin(t) * np.sin(p), R * np.cos(t)),
                   (0.001, PI - 0.001), (0, TAU), GREY_B, 0.07, (10, 18), 0.8, 0.45)
        rl = arrow3((0, 0, 0), (R * np.cos(-2.5), R * np.sin(-2.5), 0), GREY_A, 3)
        rt = self.face(Text("R", font_size=28, color=GREY_A).move_to(V(-1.0, -0.75, -0.35)))
        P = (1.2, 0.0, 2.2)
        obs = Dot3D(V(*P), radius=0.09, color=WHITE)
        ox = arrow3((0, 0, 0), P, EC, 4)
        ot = self.face(Text("x", font_size=32, color=EC, weight=BOLD).move_to(V(1.55, 0, 2.35)))
        e1 = self.fix(Q(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\sum_{l=0}^{\infty}\sum_{m=-l}^{l}\frac{4\pi}{2l+1}\,q_{lm}\,\frac{Y_{lm}(\theta,\phi)}{r^{l+1}}", 3.0, 1.2, 32, WHITE, 6.6))
        t1 = self.fix(N("valid outside the sphere", 3.0, 0.15, GREY_B, 22))
        m0 = self.fix(pill("l = 0: monopole", GLD, 3.6, 0.65, 24).move_to(P2(3.0, -0.8)))
        m1 = self.fix(pill("l = 1: dipole", EC, 3.6, 0.65, 24).move_to(P2(3.0, -1.65)))
        m2 = self.fix(pill("l = 2: quadrupole", PHI, 3.6, 0.65, 24).move_to(P2(3.0, -2.5)))
        s0 = key(ang_surf((0, 0, 2.1), lambda t: 1.0, 0.68, res=(10, 16)))
        s1 = key(ang_surf((0, 0, 0.35), np.cos, 1.0, res=(12, 16)))
        s2 = key(ang_surf((0, 0, -1.75), lambda t: 0.5 * (3 * np.cos(t) ** 2 - 1), 1.05, res=(14, 16)))
        sn = self.fix(N("radius: size of angular factor; colour: sign", -3.6, -3.6, GREY_B, 20, 9))
        ask = self.fix(N("the task: find the constants q_lm from ρ", 3.0, -3.45, GRNc, 24, 8))
        om, bub = self.narrator("curious", "Why a sphere at all?")
        self.nar("The multipole expansion starts from a simple question. A charge distribution is confined to a finite region. What does its potential look like from outside?",
                 FadeIn(h),
                 [FadeIn(bl), FadeIn(lab)],
                 [FadeIn(obs), Create(ox), FadeIn(ot)] + self.go(3.0, 72, -85))
        self.nar("So draw a sphere of radius R around the origin that encloses all the charge. The sphere is only a bookkeeping device that separates the region with charge from the region without it.",
                 [FadeIn(sph), Create(rl), FadeIn(rt)] + self.go(3.0, 68, -65),
                 [FadeIn(om), FadeIn(bub)])
        self.nar("Outside, the potential solves the Laplace equation, so it can be expanded in spherical harmonics with falling powers of r. The factor four pi over two l plus one is chosen now to make later formulas clean.",
                 [FadeOut(om), FadeOut(bub), FadeIn(e1)],
                 FadeIn(t1))
        self.nar("This is the multipole expansion. The l equals zero term is the monopole. The three l equals one terms are the dipole terms. The five l equals two terms are the quadrupole, and so on.",
                 [FadeOut(bl, lab, sph, rl, rt, obs, ox, ot)] + self.go(2.0, 74, -75),
                 [FadeIn(m0), FadeIn(s0), FadeIn(sn)],
                 [FadeIn(m1), FadeIn(s1)],
                 [FadeIn(m2), FadeIn(s2)])
        self.nar("The problem is to find the constants q l m in terms of the charge density itself.",
                 [FadeIn(ask)] + self.go(3.0, 68, -45))

    def sc02_coeffs(self):
        h = ttl("Finding the coefficients")
        a = Q(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", -0.9, 2.3, 34)
        ta = N("integral solution", 5.0, 2.3)
        b = Q(r"\frac{1}{|\mathbf{x}-\mathbf{x}'|}=4\pi\sum_{l,m}\frac{1}{2l+1}\frac{r_<^{\,l}}{r_>^{\,l+1}}\,Y^*_{lm}(\theta',\phi')\,Y_{lm}(\theta,\phi)", -0.9, 1.0, 34, WHITE, 8.4)
        tb = N("addition theorem result", 5.3, 1.0, GREY_B, 22, 3.2)
        c = Q(r"r_<=r',\qquad r_>=r", -0.9, -0.15, 34, GLD)
        tc = N("we look outside the charge", 4.6, -0.15)
        d = Q(r"\Phi(\mathbf{x})=\frac{1}{\epsilon_0}\sum_{l,m}\frac{1}{2l+1}\left[\int Y^*_{lm}(\theta',\phi')\,r'^{\,l}\rho(\mathbf{x}')\,d^3x'\right]\frac{Y_{lm}(\theta,\phi)}{r^{l+1}}", 0, -1.45, 34, WHITE, 11.5)
        e = Q(r"q_{lm}=\int Y^*_{lm}(\theta',\phi')\,r'^{\,l}\,\rho(\mathbf{x}')\,d^3x'", -0.9, -2.95, 40, EC)
        bx = box(e)
        te = N("multipole moments", 4.9, -2.95, GRNc, 24)
        self.nar("We already have everything we need. The potential of any charge density in free space is the Coulomb integral.",
                 FadeIn(h),
                 [FadeIn(a), FadeIn(ta)])
        self.nar("Earlier, the inverse distance was expanded in spherical harmonics. It uses the smaller and the larger of the two radii.",
                 [FadeIn(b), FadeIn(tb)],
                 still())
        self.nar("We are standing outside the charge, so the smaller radius is always the source radius r prime, and the larger one is r.",
                 [FadeIn(c), FadeIn(tc)])
        self.nar("Insert this into the integral. Everything that depends on the source point stays inside the integral, and everything about the field point comes out.",
                 FadeIn(d),
                 still())
        self.nar("Compare term by term with the expansion we wrote down. The bracket is exactly q l m. These numbers are called the multipole moments of the charge distribution.",
                 still(),
                 [FadeIn(e), Create(bx)],
                 FadeIn(te))

    def sc03_monodip(self):
        h = ttl("Cartesian form: charge and dipole moment")
        y00 = Q(r"Y_{00}=\frac{1}{\sqrt{4\pi}}", -4.3, 2.25, 32, GREY_A)
        q00 = Q(r"q_{00}=\frac{1}{\sqrt{4\pi}}\int\rho(\mathbf{x}')\,d^3x'=\frac{1}{\sqrt{4\pi}}\,q", 1.4, 2.25, 34, GLD)
        y1 = Q(r"r\,Y_{11}=-\sqrt{\tfrac{3}{8\pi}}\,(x+iy),\qquad r\,Y_{10}=\sqrt{\tfrac{3}{4\pi}}\,z", 0, 0.95, 32, GREY_A)
        q11 = Q(r"q_{11}=-\sqrt{\tfrac{3}{8\pi}}\int(x'-iy')\,\rho\,d^3x'=-\sqrt{\tfrac{3}{8\pi}}\,(p_x-ip_y)", 0, -0.3, 34, EC)
        q10 = Q(r"q_{10}=\sqrt{\tfrac{3}{4\pi}}\int z'\,\rho\,d^3x'=\sqrt{\tfrac{3}{4\pi}}\,p_z", 0, -1.55, 34, EC)
        p = Q(r"\mathbf{p}=\int\mathbf{x}'\,\rho(\mathbf{x}')\,d^3x'", -2.4, -2.95, 40, WHITE)
        bx = box(p)
        tp = N("electric dipole moment", 3.0, -2.95, GRNc, 24)
        self.nar("Spherical moments are compact, but it helps to see what they mean in ordinary Cartesian coordinates. Start with the lowest one.",
                 FadeIn(h),
                 still())
        self.nar("Y zero zero is a constant. So q zero zero is just the total charge q divided by the square root of four pi.",
                 FadeIn(y00),
                 FadeIn(q00))
        self.nar("For l equals one, multiply the spherical harmonic by r and you get simple linear functions of x, y and z.",
                 FadeIn(y1))
        self.nar("Take the complex conjugate, and q one one becomes an integral of x minus i y against the charge density.",
                 FadeIn(q11))
        self.nar("In the same way, q one zero is an integral of z.",
                 FadeIn(q10))
        self.nar("All three are built from a single vector, the integral of position times charge density. This is the electric dipole moment p.",
                 [FadeIn(p), Create(bx)],
                 FadeIn(tp))

    def sc04_quad(self):
        h = ttl("The quadrupole moments")
        Qd = Q(r"Q_{ij}=\int(3x'_ix'_j-r'^2\delta_{ij})\,\rho(\mathbf{x}')\,d^3x'", -1.6, 2.4, 36, PHI)
        bq = box(Qd)
        tq = N("traceless quadrupole tensor", 4.5, 2.4, GRNc, 22, 4.6)
        a = Q(r"q_{22}=\tfrac14\sqrt{\tfrac{15}{2\pi}}\int(x'-iy')^2\rho\,d^3x'=\tfrac{1}{12}\sqrt{\tfrac{15}{2\pi}}\,(Q_{11}-2iQ_{12}-Q_{22})", 0, 1.0, 32, WHITE, 12.5)
        chk = Q(r"Q_{11}-2iQ_{12}-Q_{22}=3\int(x'^2-2ix'y'-y'^2)\,\rho\,d^3x'", 0, -0.05, 28, GREY_A)
        b = Q(r"q_{21}=-\sqrt{\tfrac{15}{8\pi}}\int z'(x'-iy')\,\rho\,d^3x'=-\tfrac13\sqrt{\tfrac{15}{8\pi}}\,(Q_{13}-iQ_{23})", 0, -1.1, 32)
        c = Q(r"q_{20}=\tfrac12\sqrt{\tfrac{5}{4\pi}}\int(3z'^2-r'^2)\,\rho\,d^3x'=\tfrac12\sqrt{\tfrac{5}{4\pi}}\,Q_{33}", 0, -2.25, 32)
        d = Q(r"q_{l,-m}=(-1)^m\,q^*_{lm}", -2.0, -3.35, 34, GLD)
        td = N("real charge density: negative m adds nothing new", 3.6, -3.35, GREY_B, 22, 5.8)
        self.nar("Next come the five moments with l equals two. They involve products of two coordinates.",
                 FadeIn(h),
                 still())
        self.nar("Jackson packages them into a tensor Q i j. It is three x i x j, minus r squared on the diagonal, weighted by the charge density.",
                 FadeIn(Qd),
                 [Create(bq), FadeIn(tq)])
        self.nar("Then q two two is an integral of x minus i y, squared.",
                 FadeIn(a))
        self.nar("To check the second form, note that the diagonal r squared terms cancel in Q one one minus Q two two, leaving three times the square.",
                 FadeIn(chk))
        self.nar("The m equals one moment uses z times x minus i y, which is the one three and two three parts of the tensor.",
                 FadeIn(b))
        self.nar("The m equals zero moment uses three z squared minus r squared, which is just Q three three.",
                 FadeIn(c))
        self.nar("Negative m needs no separate work. For a real charge density it follows from the positive ones by complex conjugation.",
                 FadeIn(d),
                 FadeIn(td))

    def sc05_cartpot(self):
        h = ttl("The potential in rectangular coordinates")
        a = Q(r"\frac{1}{|\mathbf{x}-\mathbf{x}'|}=\frac{1}{r}\left(1-\frac{2\,\mathbf{x}\cdot\mathbf{x}'}{r^2}+\frac{r'^2}{r^2}\right)^{-1/2}", 0, 2.25, 36)
        s = Q(r"(1+u)^{-1/2}=1-\tfrac12 u+\tfrac38 u^2-\dots", 0, 1.05, 32, GREY_A)
        b = Q(r"=\frac1r+\frac{\mathbf{x}\cdot\mathbf{x}'}{r^3}+\frac{3(\mathbf{x}\cdot\mathbf{x}')^2-r^2r'^2}{2r^5}+\dots", 0, -0.15, 36)
        c = Q(r"3(\mathbf{x}\cdot\mathbf{x}')^2-r^2r'^2=\sum_{i,j}x_ix_j\,(3x'_ix'_j-r'^2\delta_{ij})", 0, -1.45, 34, PHI)
        d = Q(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\left[\frac{q}{r}+\frac{\mathbf{p}\cdot\mathbf{x}}{r^3}+\frac12\sum_{i,j}Q_{ij}\frac{x_ix_j}{r^5}+\dots\right]", -0.4, -2.95, 38, EC, 10.5)
        bx = box(d)
        self.nar("The same expansion can be written entirely in rectangular coordinates. Jackson leaves the derivation as an exercise, so let us do it.",
                 FadeIn(h),
                 still())
        self.nar("Pull one over r out of the inverse distance. What remains is a square root of one plus a small quantity.",
                 FadeIn(a),
                 FadeIn(s))
        self.nar("Expand in powers of r prime over r, and collect equal powers. There is a constant term, a linear term, and a quadratic term.",
                 FadeIn(b),
                 still())
        self.nar("The quadratic term can be rearranged. All the source coordinates gather into the same traceless combination that defines the quadrupole.",
                 still(),
                 FadeIn(c))
        self.nar("Now integrate against the charge density. We get charge over r, then dipole moment dotted into x over r cubed, then the quadrupole term.",
                 FadeIn(d),
                 Create(bx))
        self.nar("Going past the quadrupole this way becomes clumsy, which is why the spherical form is the general one.",
                 still())

    def sc06_fields(self):
        h = ttl("The field of one multipole")
        a = Q(r"\Phi_{lm}=\frac{1}{\epsilon_0}\,\frac{q_{lm}}{2l+1}\,\frac{Y_{lm}(\theta,\phi)}{r^{l+1}}", 0, 2.2, 36, GLD)
        g = Q(r"\mathbf{E}=-\nabla\Phi,\qquad\nabla=\hat{\mathbf r}\,\frac{\partial}{\partial r}+\hat{\boldsymbol\theta}\,\frac1r\frac{\partial}{\partial\theta}+\hat{\boldsymbol\phi}\,\frac{1}{r\sin\theta}\frac{\partial}{\partial\phi}", 0, 0.95, 30, GREY_A)
        er = Q(r"E_r=\frac{(l+1)}{(2l+1)\,\epsilon_0}\,q_{lm}\,\frac{Y_{lm}(\theta,\phi)}{r^{l+2}}", -1.0, -0.4, 36, EC)
        et = Q(r"E_\theta=-\frac{1}{(2l+1)\,\epsilon_0}\,q_{lm}\,\frac{1}{r^{l+2}}\,\frac{\partial Y_{lm}(\theta,\phi)}{\partial\theta}", -1.0, -1.7, 36, EC)
        ep = Q(r"E_\phi=-\frac{1}{(2l+1)\,\epsilon_0}\,q_{lm}\,\frac{1}{r^{l+2}}\,\frac{im}{\sin\theta}\,Y_{lm}(\theta,\phi)", -1.0, -3.0, 36, EC)
        v = N("the general vector treatment uses vector spherical harmonics (used for radiation)", 5.0, -0.3, GREY_B, 21, 3.4)
        self.nar("For the electric field, take one term with a definite l and m, and take minus its gradient.",
                 [FadeIn(h), FadeIn(a)],
                 FadeIn(g))
        self.nar("The radial derivative lowers the power of r by one and brings down a factor l plus one.",
                 FadeIn(er))
        self.nar("The theta derivative acts only on the spherical harmonic.",
                 FadeIn(et))
        self.nar("The phi dependence is e to the i m phi, so the phi derivative just multiplies by i m.",
                 FadeIn(ep))
        self.nar("Every multipole field of order l falls off as r to the minus l minus two. A tidy vector form exists, but it waits until we study radiation.",
                 still(),
                 FadeIn(v))

    def sc07_dipfield(self):
        self.look(90, -90, at=(-3.9, -0.3))
        h = self.fix(ttl("The dipole field"))

        def lines_at(ph):
            g = VGroup()
            u = V(np.cos(ph), np.sin(ph), 0)
            for C in (0.9, 1.7, 2.6):
                for side in (1, -1):
                    pts = []
                    for th in np.linspace(0.16, PI - 0.16, 44):
                        r = C * np.sin(th) ** 2
                        if r > 0.14:
                            pts.append(side * r * np.sin(th) * u + V(0, 0, r * np.cos(th)))
                    if len(pts) > 3:
                        ln = path3(pts, EC, 2.6, 0.95)
                        g.add(ln)
                        i = len(pts) // 2
                        g.add(head3(pts[i + 1], pts[i + 1] - pts[i], EC, 0.16))
            return g

        main = key(lines_at(0.0))
        others = VGroup(*[lines_at(a) for a in (PI / 4, PI / 2, 3 * PI / 4)])
        others.set_stroke(opacity=0.45)
        pv = key(arrow3((0, 0, -0.4), (0, 0, 0.5), WHITE, 7, 0.24))
        pt = self.face(Text("p", font_size=30, weight=BOLD).move_to(V(0.28, 0, 0.35)))
        a = self.fix(Q(r"E_r=\frac{2p\cos\theta}{4\pi\epsilon_0 r^3}", 1.9, 2.1, 34, EC))
        b = self.fix(Q(r"E_\theta=\frac{p\sin\theta}{4\pi\epsilon_0 r^3},\qquad E_\phi=0", 2.9, 0.9, 34, EC))
        d = self.fix(Q(r"\mathbf{p}=p\cos\theta\,\mathbf{n}-p\sin\theta\,\hat{\boldsymbol\theta}", 2.8, -0.4, 32, GREY_A))
        e = self.fix(Q(r"3\mathbf{n}(\mathbf{p}\cdot\mathbf{n})-\mathbf{p}=2p\cos\theta\,\mathbf{n}+p\sin\theta\,\hat{\boldsymbol\theta}", 2.8, -1.35, 30, GREY_A, 7.0))
        f = self.fix(Q(r"\mathbf{E}(\mathbf{x})=\frac{3\mathbf{n}(\mathbf{p}\cdot\mathbf{n})-\mathbf{p}}{4\pi\epsilon_0\,|\mathbf{x}-\mathbf{x}_0|^3}", 2.8, -2.7, 38, EC))
        bx = self.fix(box(f))
        nn = self.fix(N("n: unit vector from x₀ towards x", -3.8, -3.4, GREY_B, 21, 9))
        sym = self.fix(N("same in every plane through the axis", -3.9, 2.6, GREY_B, 20, 9))
        self.nar("Put a dipole at the origin, pointing along the z axis, which is drawn upward here.",
                 [FadeIn(h), FadeIn(pv), FadeIn(pt)])
        self.nar("Only q one zero survives. Set l equals one and m equals zero in the general components.",
                 still(),
                 still())
        self.nar("The radial part goes as two p cosine theta over r cubed.",
                 FadeIn(a))
        self.nar("The angular part goes as p sine theta over r cubed, and there is no phi component.",
                 FadeIn(b))
        self.nar("Tracing these components gives the familiar dipole field lines, leaving along the dipole axis and curving back from behind.",
                 cont(Create(main), 4.0))
        self.nar("To write this without coordinates, resolve p itself into a radial part and a theta part.",
                 [FadeIn(d), FadeIn(others), FadeIn(sym)] + self.go(4.0, 68, -50))
        self.nar("Then three n times p dot n, minus p, reproduces exactly our two components.",
                 [FadeIn(e)] + self.go(4.0, 60, -15))
        self.nar("So the field at x of a dipole sitting at x zero takes this compact form, with n pointing from the dipole to the field point.",
                 [FadeIn(f), Create(bx)],
                 [FadeIn(nn)] + self.go(3.0, 75, -60))

    def sc08_counts(self):
        h = ttl("Two kinds of moments")
        xs = [-4.2, -1.3, 1.9]
        hd = VGroup(N("order l", xs[0], 2.2, GLD, 26, 3), N("Cartesian", xs[1], 2.2, PHI, 26, 3), N("spherical", xs[2], 2.2, EC, 26, 3))
        sub = VGroup(Q(r"\int x^\alpha y^\beta z^\gamma\rho", xs[1], 1.45, 28, PHI), Q(r"q_{lm}", xs[2], 1.45, 30, EC))
        rows = VGroup()
        for i, (l, c, s) in enumerate([(0, 1, 1), (1, 3, 3), (2, 6, 5), (3, 10, 7)]):
            y = 0.55 - 0.7 * i
            rows.add(VGroup(Q(str(l), xs[0], y, 34), Q(str(c), xs[1], y, 34, PHI), Q(str(s), xs[2], y, 34, EC)))
        f1 = Q(r"\frac{(l+1)(l+2)}{2}", xs[1], -2.55, 30, PHI)
        f2 = Q(r"2l+1", xs[2], -2.55, 30, EC)
        tr = N("trace of Q is zero: 6 − 1 = 5", 5.0, -0.85, GRNc, 22, 3.4)
        ir = N("spherical: irreducible under rotation. Cartesian: reducible", 0, -3.4, GREY_B, 23, 12)
        self.nar("Jackson pauses for two important remarks. The first is about counting.",
                 FadeIn(h),
                 FadeIn(hd))
        self.nar("Cartesian moments of order l are integrals of all the products of l coordinates. Spherical moments of order l are the q l m.",
                 FadeIn(sub[0]),
                 FadeIn(sub[1]))
        self.nar("For the charge and the dipole the two counts agree, one and three.",
                 [FadeIn(rows[0]), FadeIn(rows[1])])
        self.nar("From order two onwards there are more Cartesian numbers than spherical ones, six against five, then ten against seven.",
                 FadeIn(rows[2]),
                 [FadeIn(rows[3]), FadeIn(f1), FadeIn(f2)])
        self.nar("There is no contradiction. The two sets transform differently under rotations: the spherical ones are irreducible, while the raw Cartesian tensors are not.",
                 still(),
                 FadeIn(ir))
        self.nar("For order two we already removed the extra piece, by making the quadrupole tensor traceless.",
                 FadeIn(tr))

    def sc09_origin(self):
        h = ttl("The moments depend on the origin")
        O = P2(-5.2, -1.25)
        ax = VGroup(vec(O, O + P2(3.6, 0), GREY_B, 3), vec(O, O + P2(0, 3.2), GREY_B, 3))
        pos0 = P2(-2.6, 0.7)
        pos1 = P2(-4.0, -0.4)
        c0 = chg(pos0, 1, 0.18)
        l0 = Q(r"+e,\ \mathbf{x}_0", -2.1, 1.15, 28)
        r0 = vec(O, pos0, EC, 3)
        c1 = chg(pos1, -1, 0.18)
        l1 = Q(r"-e,\ \mathbf{x}_1", -4.2, 0.1, 28)
        sep = vec(pos1, pos0, GLD, 5)
        a = Q(r"q_{lm}=e\,r_0^{\,l}\,Y^*_{lm}(\theta_0,\phi_0)", 2.6, 2.2, 34)
        b = Q(r"q_{00}=\frac{e}{\sqrt{4\pi}}\quad\text{only this one ignores }\mathbf{x}_0", 2.6, 1.1, 30, GLD, 8)
        c = Q(r"q_{lm}=e\left[r_0^{\,l}Y^*_{lm}(\theta_0,\phi_0)-r_1^{\,l}Y^*_{lm}(\theta_1,\phi_1)\right]", 2.9, -0.1, 30, WHITE, 7.4)
        d0 = Q(r"q_{00}=0", 2.6, -1.1, 34, GLD)
        d1 = Q(r"q_{10}=\sqrt{\tfrac{3}{4\pi}}\,e\,(z_0-z_1)", 2.6, -1.95, 32, EC)
        d2 = Q(r"q_{11}=-\sqrt{\tfrac{3}{8\pi}}\,e\,[(x_0-x_1)-i(y_0-y_1)]", 2.8, -2.95, 30, EC, 7.4)
        rule = N("the lowest nonvanishing multipole does not depend on the origin", 0, -3.6, GRNc, 23, 12)
        om, bub = self.narrator("doubtful", "Can I trust any of them?", DL, RIGHT, 0.4)
        key(c0)
        key(c1)
        self.nar("The second remark is that moments depend on where we put the origin. Take the most blatant case, a single point charge e away from the origin.",
                 [FadeIn(h), FadeIn(ax)],
                 [FadeIn(c0), FadeIn(l0), Create(r0)])
        self.nar("Its moments are e times r zero to the l, times a spherical harmonic of its angles. In general none of them vanish.",
                 FadeIn(a),
                 still())
        self.nar("Only the monopole is independent of where the charge sits.",
                 FadeIn(b))
        self.nar("Now take two opposite charges, plus e at x zero and minus e at x one. The moments simply add.",
                 [FadeIn(c1), FadeIn(l1), FadeOut(r0)],
                 FadeIn(c))
        self.nar("The total charge cancels. The dipole moments contain only differences of coordinates, the arrow from the negative charge to the positive one.",
                 FadeIn(d0),
                 [Create(sep), FadeIn(d1), FadeIn(d2)])
        self.nar("So sliding the pair, or the origin, leaves the dipole moment unchanged, although the higher moments generally change.",
                 [VGroup(c0, c1, sep, l0, l1).animate.shift(RIGHT * 0.5 + UP * 0.3), FadeIn(om), FadeIn(bub)])
        self.nar("This is a general theorem: the lowest nonvanishing multipole of any distribution is the same for every choice of origin.",
                 [FadeOut(om), FadeOut(bub), FadeIn(rule)])

    def _fig41(self, c, inside):
        pos = c + P2(0.15, 0.0)
        neg = c + P2(-0.55, 0.3)
        chs = [(pos, 2.0), (neg, -1.0)]
        F = coul_field(chs)
        lines = VGroup()
        for a in np.linspace(0, TAU, 14, endpoint=False):
            pts = stream(F, pos + 0.16 * P2(np.cos(a), np.sin(a)), 0.04, 500,
                         stop=lambda p: np.linalg.norm(p - neg) < 0.15,
                         box=(c[0] - 2.6, c[0] + 2.6, c[1] - 1.9, c[1] + 1.9))
            lines.add(poly_line(pts, EC, 2.5))
        cen = c + (P2(-0.1, 0.1) if inside else P2(1.1, -0.95))
        circ = DashedVMobject(Circle(radius=1.35 if inside else 0.95, color=GLD, stroke_width=4).move_to(cen), num_dashes=32)
        charges = VGroup(chg(pos, 1, 0.17), chg(neg, -1, 0.13))
        return lines, charges, circ

    def _fig3d(self, c, inside):
        c = V(*c)
        pos = c + V(0.15, 0, 0)
        neg = c + V(-0.55, 0, 0.3)

        def F(p):
            return 2 * (p - pos) / np.linalg.norm(p - pos) ** 3 - (p - neg) / np.linalg.norm(p - neg) ** 3

        def stop(p):
            d = p - c
            return np.linalg.norm(p - neg) < 0.14 or np.hypot(d[0], d[1]) > 2.4 or abs(d[2]) > 1.6

        lines = VGroup(*[path3(trace3(F, pos + 0.16 * u, stop, 0.08, 160)[::2], EC, 2.2, 0.75) for u in fib(16)])
        cen = c + (V(-0.1, 0, 0.1) if inside else V(1.1, 0, -0.95))
        R = 1.35 if inside else 0.8
        sph = surf(lambda t, p: cen + R * V(np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)),
                   (0.001, PI - 0.001), (0, TAU), GLD, 0.14, (9, 16), 1.0, 0.6)
        charges = VGroup(Dot3D(pos, radius=0.15, color=REDc), Dot3D(neg, radius=0.11, color=BLUEc))
        return lines, key(charges), key(sph), cen, R

    def sc10_volint(self):
        self.look(74, -90, at=(0.0, 1.0))
        h = self.fix(ttl("The integral of E over a sphere"))
        l1, c1, s1, cen1, R1 = self._fig3d((-3.6, 0, 0), True)
        l2, c2, s2, cen2, R2 = self._fig3d((3.6, 0, 0), False)
        normals = VGroup(*[arrow3(cen1 + R1 * u, cen1 + (R1 + 0.4) * u, GLD, 3, 0.12) for u in fib(22)])
        ta = self.fix(N("(a) all the charge inside", -3.6, -1.15, GLD, 24))
        tb = self.fix(N("(b) all the charge outside", 3.6, -1.15, GLD, 24))
        a = self.fix(Q(r"\int_{r<R}\mathbf{E}(\mathbf{x})\,d^3x=-\int_{r<R}\nabla\Phi\,d^3x", -3.2, -2.3, 34, WHITE, 6.4))
        b = self.fix(Q(r"=-\int_{r=R}\Phi(\mathbf{x})\,\mathbf{n}\,R^2\,d\Omega", 3.4, -2.3, 34, EC, 6.0))
        n = self.fix(N("n = x/R, the outward normal (yellow arrows)", 0, -3.4, GREY_B, 23, 12))
        ax = V(0, 0, 1)
        self.nar("Before leaving the general theory, Jackson proves a result that will later separate electric dipoles from magnetic ones.",
                 FadeIn(h),
                 still())
        self.nar("Take any localized charge and ask for the volume integral of its electric field over a sphere of radius R.",
                 [FadeIn(c1), Create(l1)],
                 FadeIn(s1))
        self.nar("There are two extreme cases. The sphere may contain all the charge, or all the charge may lie outside it.",
                 [FadeIn(ta), cont(Rotate(VGroup(l1, c1, s1), 0.9, axis=ax, about_point=V(-3.6, 0, 0)), 3.5)],
                 [FadeIn(c2), Create(l2), FadeIn(s2), FadeIn(tb)])
        self.nar("Put the origin at the centre of the sphere. The field is minus the gradient of the potential.",
                 [cont(Rotate(VGroup(l1, c1, s1), -0.9, axis=ax, about_point=V(-3.6, 0, 0)), 3.0)] + self.go(3.0, 66, -90),
                 FadeIn(a))
        self.nar("The volume integral of a gradient is the surface integral of the function times the outward normal n.",
                 [FadeIn(b), FadeIn(n), FadeIn(normals)] + self.go(4.0, 76, -90))

    def sc11_angint(self):
        h = ttl("Doing the angular integral")
        a = Q(r"\int_{r<R}\mathbf{E}\,d^3x=-\frac{R^2}{4\pi\epsilon_0}\int d^3x'\,\rho(\mathbf{x}')\int_{r=R}d\Omega\,\frac{\mathbf{n}}{|\mathbf{x}-\mathbf{x}'|}", 0, 2.3, 34, WHITE, 11.5)
        b = Q(r"\mathbf{n}=\mathbf{i}\sin\theta\cos\phi+\mathbf{j}\sin\theta\sin\phi+\mathbf{k}\cos\theta\quad(\text{only }l=1)", 0, 1.15, 30, GREY_A, 11)
        c = Q(r"\int d\Omega\,\frac{\mathbf{n}}{|\mathbf{x}-\mathbf{x}'|}=\frac{r_<}{r_>^2}\int d\Omega\,\mathbf{n}\cos\gamma", 0, -0.05, 34)
        d = Q(r"\cos\gamma=\mathbf{n}\cdot\mathbf{n}',\qquad\int n_in_j\,d\Omega=\frac{4\pi}{3}\delta_{ij}\ \Rightarrow\ \int d\Omega\,\mathbf{n}\cos\gamma=\frac{4\pi}{3}\,\mathbf{n}'", 0, -1.3, 32, PHI, 12)
        e = Q(r"\int_{r<R}\mathbf{E}\,d^3x=-\frac{R^2}{3\epsilon_0}\int d^3x'\,\frac{r_<}{r_>^2}\,\mathbf{n}'\,\rho(\mathbf{x}')", 0, -2.65, 38, EC)
        bx = box(e)
        f = N("(r<, r>) is (r′, R) or (R, r′), whichever is in order.   n′ = x′ / r′", 0, -3.55, GREY_B, 22, 12)
        self.nar("Insert the Coulomb integral for the potential and swap the order of integration. The inner integral now involves only geometry.",
                 [FadeIn(h), FadeIn(a)],
                 still())
        self.nar("Each component of n is a combination of spherical harmonics with l equal to one, and nothing else.",
                 FadeIn(b))
        self.nar("So when the inverse distance is expanded, orthogonality removes every term except l equal to one.",
                 FadeIn(c))
        self.nar("That term is r smaller over r larger squared, times the cosine of the angle gamma between n and the direction of the source.",
                 still())
        self.nar("The cosine is n dotted into n prime, and the average of n i n j over a sphere is one third of delta i j.",
                 FadeIn(d))
        self.nar("Collecting the factors, the whole volume integral reduces to one integral over the charge.",
                 [FadeIn(e), Create(bx)])
        self.nar("Here the smaller and larger radii are r prime and R, taken in whichever order is correct.",
                 FadeIn(f))

    def sc12_cases(self):
        h = ttl("The two cases")
        l1, c1, s1 = self._fig41(P2(-4.2, 1.45), True)
        l2, c2, s2 = self._fig41(P2(-4.2, -2.0), False)
        for g in (l1, c1, s1):
            g.scale(0.72, about_point=P2(-4.2, 1.45))
        for g in (l2, c2, s2):
            g.scale(0.72, about_point=P2(-4.2, -2.0))
        a = Q(r"r_<=r',\ r_>=R:\qquad\int_{r<R}\mathbf{E}\,d^3x=-\frac{\mathbf{p}}{3\epsilon_0}", 2.4, 2.2, 36, EC)
        ba = box(a)
        ta = N("independent of R, as long as all charge is inside", 2.4, 1.15, GREY_B, 22, 9.5)
        b = Q(r"r_<=R,\ r_>=r':\qquad\int_{r<R}\mathbf{E}\,d^3x=-\frac{R^3}{3\epsilon_0}\int d^3x'\,\frac{\mathbf{n}'}{r'^2}\,\rho(\mathbf{x}')", 2.3, -0.2, 32, WHITE, 8.6)
        c = Q(r"\mathbf{E}(0)=-\frac{1}{4\pi\epsilon_0}\int d^3x'\,\frac{\mathbf{n}'}{r'^2}\,\rho(\mathbf{x}')", 2.3, -1.4, 32, GREY_A)
        d = Q(r"\int_{r<R}\mathbf{E}\,d^3x=\frac{4\pi}{3}R^3\,\mathbf{E}(0)", 2.3, -2.48, 36, EC)
        bd = box(d)
        td = N("average over the ball = field at the centre", 2.3, -3.6, GRNc, 22, 10)
        self.nar("First let the sphere enclose all the charge. Then every source radius is smaller than R.",
                 [FadeIn(h), Create(l1), FadeIn(c1)],
                 Create(s1))
        self.nar("The radii cancel neatly, and what is left is the dipole moment. The integral equals minus p over three epsilon zero.",
                 FadeIn(a),
                 Create(ba))
        self.nar("It does not depend on the size of the sphere, provided the sphere holds all the charge.",
                 FadeIn(ta))
        self.nar("Now the other extreme, with all the charge outside. The source radius is always the larger one.",
                 [Create(l2), FadeIn(c2), Create(s2)],
                 FadeIn(b))
        self.nar("By Coulomb's law, the remaining integral is just the electric field at the centre, up to a constant.",
                 FadeIn(c))
        self.nar("So the volume integral is the volume of the ball times the field at its centre. In words, the average field over a charge free ball equals its central value.",
                 [FadeIn(d), Create(bd)],
                 FadeIn(td))

    def sc13_delta(self):
        h = ttl("The delta function in the dipole field")
        c = P2(-4.0, -0.2)
        ball = Circle(radius=1.5, color=GREY_B, stroke_width=3).move_to(c).set_fill(GREY_D, 0.35)
        inside = VGroup(*[vec(c + P2(x, 0.55), c + P2(x, -0.55), EC, 4) for x in (-0.6, 0.0, 0.6)])
        P = vec(c + P2(1.05, -0.45), c + P2(1.05, 0.45), WHITE, 5)
        pl = Q(r"\mathbf{p}", -2.6, -0.2, 28)
        ex = dipole_lines(c, (2.3, 2.9, 4.2), EC, 2.6, 2.4, rmin=1.55)
        a = Q(r"\int_{\text{ball}}\frac{3\mathbf{n}(\mathbf{p}\cdot\mathbf{n})-\mathbf{p}}{4\pi\epsilon_0 r^3}\,d^3x=0\quad(\text{angles first})", 2.7, 2.1, 30, WHITE, 8)
        b = Q(r"\text{but the integral theorem requires}\ \ -\frac{\mathbf{p}}{3\epsilon_0}", 2.7, 0.8, 34, GLD, 8)
        d = Q(r"\mathbf{E}(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\left[\frac{3\mathbf{n}(\mathbf{p}\cdot\mathbf{n})-\mathbf{p}}{|\mathbf{x}-\mathbf{x}_0|^3}-\frac{4\pi}{3}\,\mathbf{p}\,\delta(\mathbf{x}-\mathbf{x}_0)\right]", 2.7, -0.8, 34, EC, 7.8)
        bx = box(d)
        t = N("zero away from the dipole; it stands for the field inside a small but real charge distribution", 2.7, -3.0, GREY_B, 22, 8)
        om, bub = self.narrator("surprised", "Zero, and not zero?")
        self.nar("This result forces a correction to our dipole formula. Picture a small ball that contains the whole charge distribution behind the dipole.",
                 [FadeIn(h), FadeIn(ball), FadeIn(P), FadeIn(pl)],
                 Create(ex))
        self.nar("The formula we found averages to zero over a ball centred on the dipole, if we integrate over angles first.",
                 FadeIn(a),
                 still())
        self.nar("Yet the true integral must equal minus p over three epsilon zero, however small the ball is.",
                 FadeIn(b),
                 [FadeIn(om), FadeIn(bub)])
        self.nar("The missing piece lives at the dipole itself, where the true field, on average, points against p.",
                 [Create(inside), om.to_pose("thinking")])
        self.nar("So we add a delta function, with just the strength needed to restore the integral.",
                 [FadeOut(om), FadeOut(bub), FadeIn(d), Create(bx)])
        self.nar("It changes nothing away from the dipole. With the angle first convention, an idealised point dipole now carries the essential information about a real one.",
                 still(),
                 FadeIn(t))

    # ------------------------------------------------------------------ 4.2
    def _ext(self):
        lines = VGroup()
        for y0 in (-1.5, -0.75, 0.0, 0.75, 1.5):
            pts = [P2(x, -0.2 + y0 * (1 + 0.09 * (x + 3.6) ** 2 / 2)) for x in np.linspace(-6.4, -1.0, 40)]
            lines.add(curve(pts, EC, 2.5))
        return lines

    def sc14_energy(self):
        self.look(72, -105, at=(-4.1, -0.5))
        h = self.fix(ttl("Energy in an external field"))
        s = -2.8
        k, f0 = 4.2, 1 / 2.8

        def true(x, y):
            return k * (1 / np.hypot(x - s, y) - f0)

        def lin(x, y):
            return k * (-x / 2.8 ** 2)

        def quad(x, y):
            return k * (-x / 2.8 ** 2 + (2 * x * x - y * y) / (2 * 2.8 ** 3))

        rg = (-1.6, 1.6)

        def sheet(fn, col, op):
            return surf(lambda x, y: (x, y, fn(x, y)), rg, rg, col, op, (10, 10), 0.8, 0.7)

        real = key(sheet(true, PHI, 0.45))
        flat = sheet(lambda x, y: 0.0, GREY_B, 0.18)
        tang = sheet(lin, GRNc, 0.3)
        par = sheet(quad, GLD, 0.3)
        dot = Dot3D(V(0, 0, 0), radius=0.1, color=WHITE)
        lines = VGroup(*[path3([(x, y0 * (1 + 0.045 * x * x), 0) for x in np.linspace(-2.2, 2.2, 30)], EC, 2.5) for y0 in (-1.2, -0.6, 0.0, 0.6, 1.2)])
        heads = VGroup(*[head3((1.9, y0 * (1 + 0.045 * 3.61), 0), (1, y0 * 0.171, 0), EC) for y0 in (-1.2, -0.6, 0.0, 0.6, 1.2)])
        rng = np.random.default_rng(5)
        pts = [p for p in rng.uniform(-1, 1, (500, 3)) if (p[0] / 0.75) ** 2 + (p[1] / 0.6) ** 2 + (p[2] / 0.5) ** 2 < 1][:110]
        bl = key(cloud3(pts, RHO, 6, 0.8))
        lab = self.fix(N("ρ(x) in an external field", -4.1, -2.9, RHO, 22))
        hl = self.fix(N("height: Φ on a plane (illustrative)", -4.1, -2.65, PHI, 20, 9))
        tl = self.fix(N("grey: constant\ngreen: add slope\nyellow: add curvature", -4.1, -3.35, GREY_B, 20, 9))
        a = self.fix(Q(r"W=\int\rho(\mathbf{x})\,\Phi(\mathbf{x})\,d^3x", 2.8, 2.2, 36, GLD))
        ta = self.fix(N("Φ is produced by other charges: no factor one half", 2.8, 1.25, GREY_B, 21, 10))
        b = self.fix(Q(r"\Phi(\mathbf{x})=\Phi(0)+\mathbf{x}\cdot\nabla\Phi(0)+\tfrac12\sum_{ij}x_ix_j\frac{\partial^2\Phi}{\partial x_i\partial x_j}(0)+\dots", 2.9, 0.15, 30, WHITE, 7.4))
        c = self.fix(Q(r"\Phi(\mathbf{x})=\Phi(0)-\mathbf{x}\cdot\mathbf{E}(0)-\tfrac12\sum_{ij}x_ix_j\frac{\partial E_j}{\partial x_i}(0)+\dots", 2.9, -1.1, 30, WHITE, 7.4))
        d = self.fix(Q(r"\nabla\cdot\mathbf{E}=0\ \ \text{(external field, sources elsewhere)}", 2.8, -2.6, 30, PHI, 7.4))
        self.nar("Now turn the question around. Instead of the field a distribution makes, ask for its energy in a field made by someone else.",
                 [FadeIn(h), Create(lines), FadeIn(heads)],
                 [FadeIn(bl), FadeIn(lab)] + self.go(3.0, 66, -90))
        self.nar("The energy is the charge density times the external potential, integrated over space.",
                 FadeIn(a))
        self.nar("There is no factor of one half, because the potential does not come from this charge.",
                 FadeIn(ta))
        self.nar("Suppose the potential varies slowly across the distribution. Then expand it in a Taylor series about a convenient origin inside.",
                 [FadeOut(lines, heads, bl, lab), FadeIn(real), FadeIn(dot), FadeIn(hl)] + self.go(3.0, 78, -80),
                 [FadeIn(b), FadeIn(flat), FadeIn(tang)])
        self.nar("The derivatives of the potential are the external field and its gradient, with a minus sign.",
                 [FadeIn(c), FadeOut(flat, tang), FadeIn(par), FadeIn(tl)] + self.go(4.0, 74, -110))
        self.nar("The external charges are somewhere else, so near the origin the divergence of this field is zero.",
                 [FadeIn(d)] + self.go(4.0, 70, -70))

    def sc15_energy2(self):
        h = ttl("Each moment feels something different")
        a = Q(r"-\tfrac12\sum_{ij}x_ix_j\frac{\partial E_j}{\partial x_i}\ \ \text{and add}\ \ \tfrac16\,r^2\,\nabla\cdot\mathbf{E}(0)=0", 0, 2.3, 32, GREY_A)
        b = Q(r"\Phi(\mathbf{x})=\Phi(0)-\mathbf{x}\cdot\mathbf{E}(0)-\tfrac16\sum_{ij}(3x_ix_j-r^2\delta_{ij})\frac{\partial E_j}{\partial x_i}(0)+\dots", 0, 1.1, 34, WHITE, 11.8)
        c = Q(r"W=q\,\Phi(0)-\mathbf{p}\cdot\mathbf{E}(0)-\tfrac16\sum_{ij}Q_{ij}\frac{\partial E_j}{\partial x_i}(0)+\dots", 0, -0.25, 40, EC, 11.5)
        bx = box(c)
        p1 = VGroup(chg(P2(-4.3, -1.95), 1, 0.3), N("charge ↔ potential", -4.3, -2.85, GLD, 23, 4))
        c2 = P2(0.0, -1.95)
        qm, qp = chg(c2 + P2(-0.35, -0.35), -1, 0.16), chg(c2 + P2(0.35, 0.35), 1, 0.16)
        bar = Line(c2 + P2(-0.25, -0.25), c2 + P2(0.25, 0.25), color=WHITE, stroke_width=3)
        dv = VGroup(bar, qm, qp)
        ef = VGroup(*[vec(P2(-1.2, y), P2(1.2, y), EC, 2.5, 0.12) for y in (-1.45, -2.45)])
        t2 = N("dipole ↔ field", 0.0, -2.95, EC, 23, 4)
        c3 = P2(4.3, -1.95)
        qd = VGroup(*[chg(c3 + P2(x, y), s, 0.14) for x, y, s in [(0.45, 0, 1), (-0.45, 0, 1), (0, 0.45, -1), (0, -0.45, -1)]])
        grad = VGroup(*[vec(c3 + P2(0.6 * sx, y), c3 + P2((0.6 + L) * sx, y), EC, 2.5, 0.1) for sx in (1, -1) for y, L in [(0.0, 0.7)]],
                      *[vec(c3 + P2(x, (0.6 + 0.35) * sy), c3 + P2(x, 0.6 * sy), EC, 2.5, 0.1) for sy in (1, -1) for x in (0.0,)])
        t3 = N("quadrupole ↔ field gradient", 4.3, -3.4, PHI, 23, 6)
        self.nar("That lets us add a multiple of r squared times the divergence, at no cost.",
                 [FadeIn(h), FadeIn(a)])
        self.nar("The second derivative term now has exactly the traceless combination that appears in the quadrupole moment.",
                 FadeIn(b))
        self.nar("Integrate against the charge density, using total charge, dipole moment and quadrupole tensor.",
                 [FadeIn(c), Create(bx)])
        self.nar("This formula shows the characteristic pattern. The total charge couples to the potential itself.",
                 still(),
                 FadeIn(p1))
        self.nar("The dipole couples to the electric field, and the energy is lowest when p lines up with E.",
                 [FadeIn(ef), FadeIn(dv), FadeIn(t2)],
                 [qm.animate.move_to(c2 + P2(-0.5, 0)), qp.animate.move_to(c2 + P2(0.5, 0)), Transform(bar, Line(c2 + P2(-0.35, 0), c2 + P2(0.35, 0), color=WHITE, stroke_width=3))])
        self.nar("The quadrupole couples only to the gradient of the field. A uniform field cannot act on it.",
                 [FadeIn(qd), FadeIn(t3)],
                 Create(grad))

    def sc16_nuclear(self):
        self.look(76, -90, at=(-3.85, 0.75))
        h = self.fix(ttl("Nuclear quadrupole moments"))
        pro = key(spheroid((-1.35, 0, 0), 0.62, 1.15, RHO, 0.45))
        obl = key(spheroid((1.35, 0, 0), 1.05, 0.55, RHO, 0.45))
        zz = VGroup(*[line3((x, 0, -1.5), (x, 0, 1.6), GREY_A, 3) for x in (-1.35, 1.35)],
                    *[head3((x, 0, 1.75), (0, 0, 1), GREY_A) for x in (-1.35, 1.35)])
        tp = self.fix(N("elongated: Q > 0", -5.25, -1.05, GLD, 21, 3.6))
        to = self.fix(N("flattened: Q < 0", -2.45, -1.05, GLD, 21, 3.6))
        a = self.fix(Q(r"Q_{JM\alpha}=\frac1e\int(3z^2-r^2)\,\rho_{JM\alpha}(\mathbf{x})\,d^3x", 2.8, 2.2, 34, EC, 7.6))
        na = self.fix(N("units: length squared;  e = proton charge;  Q₃₃ = eQ", 2.8, 1.25, GREY_B, 20, 10))
        b = self.fix(Q(r"Q_{11}=Q_{22}=-\tfrac12 Q_{33},\qquad Q_{ij}=0\ \ (i\neq j)", 2.8, 0.25, 30, GREY_A, 7.6))
        c = self.fix(Q(r"W_Q=-\tfrac16\,Q_{33}\left[\frac{\partial E_z}{\partial z}-\tfrac12\left(\frac{\partial E_x}{\partial x}+\frac{\partial E_y}{\partial y}\right)\right]", 2.8, -0.95, 30, WHITE, 7.6))
        d = self.fix(Q(r"W_Q=-\tfrac14\,Q_{33}\,\frac{\partial E_z}{\partial z}(0)", 2.8, -2.25, 36, PHI))
        bx = self.fix(box(d))
        base = self.fix(Line(P2(-6.3, -2.5), P2(-4.7, -2.5), color=WHITE, stroke_width=4))
        u = self.fix(Line(P2(-3.2, -1.95), P2(-1.6, -1.95), color=EC, stroke_width=4))
        lo = self.fix(Line(P2(-3.2, -3.05), P2(-1.6, -3.05), color=EC, stroke_width=4))
        d1 = self.fix(DashedLine(P2(-4.7, -2.5), P2(-3.2, -1.95), color=GREY_B))
        d2 = self.fix(DashedLine(P2(-4.7, -2.5), P2(-3.2, -3.05), color=GREY_B))
        t1 = self.fix(N("same J", -5.5, -2.9, GREY_B, 21, 2))
        t2 = self.fix(N("|M| values", -2.4, -2.5, GREY_B, 21, 2))
        e = self.fix(N("splittings measured by radio frequency (schematic)", 2.6, -3.45, GRNc, 22, 10))
        self.nar("Nuclear physics is a good place to see the quadrupole at work. Nuclei can carry electric quadrupole moments, and their size and sign reveal the shape.",
                 [FadeIn(h), FadeIn(zz)],
                 [FadeIn(pro), FadeIn(obl)] + self.go(3.0, 62, -90))
        self.nar("A nuclear state is labelled by its angular momentum J, its projection M on the z axis, and other quantum numbers alpha.",
                 self.go(3.0, 82, -90))
        self.nar("Its charge density is symmetric about that axis. So only Q three three matters, and Jackson defines the moment of the state by this integral.",
                 self.go(3.0, 35, -90),
                 [FadeIn(a), FadeIn(na)] + self.go(3.0, 74, -90))
        self.nar("A charge cloud stretched along the axis gives a positive value, and a flattened one gives a negative value.",
                 [FadeIn(tp), FadeIn(to)])
        self.nar("Axial symmetry also fixes the other diagonal entries at minus one half of Q three three, and the rest vanish.",
                 FadeIn(b))
        self.nar("Put this into the energy formula.",
                 FadeIn(c))
        self.nar("Since the external field has zero divergence, the whole coupling is proportional to the z derivative of E z at the nucleus.",
                 [FadeIn(d), Create(bx)])
        self.nar("Nuclei in atoms, molecules and crystals usually sit in such a field gradient, unless the surroundings are exceptionally symmetric.",
                 still())
        self.nar("States with the same J but different M have different quadrupole moments, so a degeneracy in M is lifted.",
                 [Create(base), FadeIn(t1)],
                 [Create(d1), Create(d2), Create(u), Create(lo), FadeIn(t2)])
        self.nar("Detecting these small splittings by radio frequency methods measures the quadrupole moment. The moment quoted for a nucleus is the one with M equal to J.",
                 FadeIn(e),
                 still())

    def sc17_dipdip(self):
        h = ttl("Interaction of two dipoles")
        a = Q(r"W_{12}=\frac{\mathbf{p}_1\cdot\mathbf{p}_2-3(\mathbf{n}\cdot\mathbf{p}_1)(\mathbf{n}\cdot\mathbf{p}_2)}{4\pi\epsilon_0\,|\mathbf{x}_1-\mathbf{x}_2|^3}", 0, 2.25, 38, EC)
        bx = box(a)
        na = N("n along x₁ − x₂,  x₁ ≠ x₂", 0, 1.15, GREY_B, 22, 8)

        def pair(x, y, kind):
            g = VGroup()
            if kind in ("line", "antiline"):
                g.add(vec(P2(x - 1.0, y), P2(x - 0.35, y), WHITE, 5))
                if kind == "line":
                    g.add(vec(P2(x + 0.35, y), P2(x + 1.0, y), WHITE, 5))
                else:
                    g.add(vec(P2(x + 1.0, y), P2(x + 0.35, y), WHITE, 5))
            else:
                g.add(vec(P2(x - 0.55, y - 0.35), P2(x - 0.55, y + 0.35), WHITE, 5))
                if kind == "side":
                    g.add(vec(P2(x + 0.55, y - 0.35), P2(x + 0.55, y + 0.35), WHITE, 5))
                else:
                    g.add(vec(P2(x + 0.55, y + 0.35), P2(x + 0.55, y - 0.35), WHITE, 5))
            g.add(DashedLine(P2(x - 1.1, y - 0.55), P2(x + 1.1, y - 0.55), color=GREY_D))
            return g

        data = [(-5.0, "line", r"-2", "attract", GRNc), (-1.7, "side", r"+1", "repel", REDc),
                (1.7, "anti", r"-1", "attract", GRNc), (5.0, "antiline", r"+2", "repel", REDc)]
        pics, vals = [], []
        for x, k, v, word, col in data:
            pics.append(pair(x, -0.2, k))
            vals.append(VGroup(Q(v, x, -1.25, 34, col), N(word, x, -1.8, col, 22, 2.5)))
        u = Q(r"\text{in units of }\frac{p_1p_2}{4\pi\epsilon_0 d^3}", 0, -2.65, 30, GREY_A)
        avg = N("averaged over all relative positions, the interaction is zero", 0, -3.5, GLD, 23, 12)
        self.nar("The last example is the force between two dipoles. Let dipole one sit in the field of dipole two, and use the energy formula.",
                 FadeIn(h),
                 still())
        self.nar("The dipole couples through minus p one dotted into the field of p two, which gives this mutual energy.",
                 [FadeIn(a), Create(bx), FadeIn(na)])
        self.nar("Whether it attracts or repels depends on orientation. First line both moments up along the line joining them.",
                 still(),
                 [FadeIn(pics[0]), FadeIn(vals[0]), FadeIn(u)])
        self.nar("The energy is negative, so they attract. Side by side and parallel, it is positive, so they repel.",
                 still(),
                 [FadeIn(pics[1]), FadeIn(vals[1])])
        self.nar("For antiparallel moments the verdicts swap: side by side attracts, and in line repels.",
                 [FadeIn(pics[2]), FadeIn(vals[2])],
                 [FadeIn(pics[3]), FadeIn(vals[3])])
        self.nar("The two extreme values are equal in size and opposite in sign. And at fixed separation, the average over all relative positions vanishes.",
                 still(),
                 FadeIn(avg))

    def sc18_angle(self):
        self.look(76, -100, at=(-4.7, 1.0))
        h = self.fix(ttl("Parallel dipoles: the angle dependence"))
        ax = Axes(x_range=[0, 180, 30], y_range=[-2.3, 1.4, 1], x_length=8.0, y_length=4.6, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 2}).shift(RIGHT * 1.9 + DOWN * 0.3)
        self.fix(ax)
        xl = self.fix(N("angle θ between p and the joining line (degrees)", 2.2, -3.3, GREY_B, 22, 9))
        ticks = self.fix(VGroup(*[Q(str(v), 0, 0, 24, GREY_B).move_to(ax.c2p(v, 0) + DOWN * 0.28) for v in (90, 180)]))
        yt = self.fix(VGroup(*[Q(s, 0, 0, 24, GREY_B).move_to(ax.c2p(0, v) + LEFT * 0.4) for v, s in [(-2, "-2"), (1, "1")]]))
        g = self.fix(ax.plot(lambda t: 1 - 3 * np.cos(t * DEGREES) ** 2, x_range=[0, 180], color=EC, stroke_width=4))
        f = self.fix(Q(r"W\propto 1-3\cos^2\theta", 2.0, 2.6, 34, EC))
        z = self.fix(VGroup(Dot(ax.c2p(54.74, 0), color=GLD), Dot(ax.c2p(125.26, 0), color=GLD)))
        zt = self.fix(N("zero at 54.7° and 125.3°", 1.9, 1.75, GLD, 22, 4))
        d = 1.45
        shell = surf(lambda t, p: (d * np.sin(t) * np.cos(p), d * np.sin(t) * np.sin(p), d * np.cos(t)),
                     (0.001, PI - 0.001), (0, TAU), GRNc, 0.22, (18, 20), 0.5, 0.3)
        for i, face in enumerate(shell.submobjects):
            t = 0.001 + (PI - 0.002) * (i // 20 + 0.5) / 18
            col = GRNc if 1 - 3 * np.cos(t) ** 2 < 0 else REDc
            face.set_fill(col, 0.22)
            face.set_stroke(col, opacity=0.3)
        key(shell)
        cap = self.fix(N("second dipole placed on\ngreen: attracts\nred: repels", -4.7, -1.6, GREY_A, 20, 9))
        first = key(arrow3((0, 0, -0.35), (0, 0, 0.4), WHITE, 7, 0.22))
        th = ValueTracker(0.001)

        def pics():
            t = th.get_value()
            b = d * V(np.sin(t), 0, np.cos(t))
            return VGroup(line3((0, 0, 0), b, GLD, 3), arrow3(b + V(0, 0, -0.35), b + V(0, 0, 0.4), WHITE, 7, 0.22))

        pr = always_redraw(pics)
        dot = self.fix(always_redraw(lambda: Dot(ax.c2p(th.get_value() / DEGREES, 1 - 3 * np.cos(th.get_value()) ** 2), color=GLD, radius=0.11)))
        om, bub = self.narrator("curious", "Why 55°?", DL, RIGHT, 0.45)
        self.nar("For parallel dipoles of fixed separation, everything depends on one angle, between the moments and the line joining them.",
                 [FadeIn(h), FadeIn(first), FadeIn(pr)],
                 [Create(ax), FadeIn(ticks), FadeIn(yt), FadeIn(xl)])
        self.nar("The energy follows one minus three cosine squared theta.",
                 [FadeIn(f), Create(g), FadeIn(dot), FadeIn(shell), FadeIn(cap)])
        self.nar("Now swing the second dipole around the first. When it sits near the axis of the moments they attract, and when it sits broadside they repel.",
                 cont(ApplyMethod(th.set_value, PI / 2), 4.5),
                 [cont(ApplyMethod(th.set_value, PI), 4.5)] + self.go(4.5, 70, -75))
        self.nar("The crossover is where cosine squared theta equals one third, near fifty five degrees.",
                 [FadeIn(z), FadeIn(zt), FadeOut(cap), FadeIn(om), FadeIn(bub)] + self.go(3.0, 74, -90))

    def sc19_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("outside the charge: a series in moments over growing powers of r", GLD, 10.4, 0.75, 23),
                    pill("charge, dipole p, traceless quadrupole Q are the first three", PHI, 10.4, 0.75, 23),
                    pill("only the lowest nonvanishing moment ignores the origin", EC, 10.4, 0.75, 23),
                    pill("volume integral of E: −p over 3ε₀, hence a delta term", GRNc, 10.4, 0.75, 23),
                    pill("energy: q with Φ, p with E, Q with the gradient of E", BC, 10.4, 0.75, 23)).arrange(DOWN, buff=0.35).move_to(P2(0, -0.2))
        ps = with_icons(ps, ['falloff', 'moments', 'origin', 'dipole', 'torque'])
        self.nar("Here is the picture to keep. Outside a localized charge the potential is a series of multipole terms, each falling faster than the last.",
                 FadeIn(h),
                 FadeIn(ps[0]))
        self.nar("The first moments are the charge, the dipole vector and the traceless quadrupole tensor. Only the lowest nonvanishing one is independent of the origin.",
                 FadeIn(ps[1]),
                 FadeIn(ps[2]))
        self.nar("The volume integral of the field fixes a delta function in the point dipole field. And in an external field, each moment couples to one more derivative of the potential.",
                 FadeIn(ps[3]),
                 FadeIn(ps[4]))

    def sc99_end(self):
        self.end_card("Lecture J07", "Electric polarization and dielectrics")
