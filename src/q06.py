"""Q06: practice problems Q29 to Q33, electric multipole expansion"""
from qhelp_F import *


def rho29(x, z):
    r = np.hypot(x, z)
    return r * r * np.exp(-r) * (x * x / (r * r + 1e-9)) / (64 * PI)


def A0(r):
    return 1 / r - np.exp(-r) * (1 / r + 0.75 + r / 4 + r * r / 24)


def A2(r):
    if r < 0.6:
        return -r * r / 120
    return -6 / r ** 3 + np.exp(-r) * (6 / r ** 3 + 6 / r ** 2 + 3 / r + 1 + r / 4 + r * r / 24)


def cloud(cx, cy, half=2.5, ext=8.0, n=240):
    """meridional-plane picture of rho: brightness proportional to the computed density"""
    xs = np.linspace(-ext, ext, n)
    X_, Z_ = np.meshgrid(xs, xs[::-1])
    d = rho29(X_, Z_)
    d = d / d.max()
    img = np.zeros((n, n, 4), dtype=np.uint8)
    img[..., 0], img[..., 1], img[..., 2] = 242, 209, 107
    img[..., 3] = (255 * d).astype(np.uint8)
    m = ImageMobject(img)
    m.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    m.height = 2 * half
    m.move_to(P2(cx, cy))
    return m


def zaxis(cx, cy, h=2.7):
    return VGroup(arr(P2(cx, cy - h), P2(cx, cy + h), GREY_B, 2, 0.14), N("z", cx + 0.25, cy + h - 0.1))


class Q06(PH):
    def sc00_title(self):
        self.title_card("Q06", "Practice problems: electric multipoles")

    # ---------------- Q29 ----------------
    def sc29a_state(self):
        h = head("Q29", "Moments of a smooth charge cloud")
        img = cloud(-3.6, -0.3)
        ax = zaxis(-3.6, -0.3)
        eq = E(r"\rho=\frac{1}{64\pi}\,r^2e^{-r}\sin^2\theta", 3.2, 2.0, 36, RHO)
        t1 = N("1. every nonzero multipole moment", 3.2, 0.5, WHITE, 24)
        t2 = N("2. the exact potential everywhere", 3.2, -0.3, WHITE, 24)
        t3 = E(r"3.\quad 4\pi\epsilon_0\Phi\simeq\frac14-\frac{r^2}{120}P_2(\cos\theta)", 3.2, -1.5, 30)
        note = N("lengths in units of a0", -3.6, -3.4, GREY_B, 20)
        self.nar("Here is a charge cloud that fills all of space. Its density is r squared, times e to the minus r, times sine squared theta, over sixty four pi. In this picture brightness is density, drawn in a plane that contains the z axis. First we want every multipole moment that is not zero. Then the potential at every point, inside the cloud as well as outside. Finally we show that near the origin it is one quarter, minus r squared over one hundred and twenty times P two.",
                 [FadeIn(h), Create(ax)],
                 FadeIn(eq),
                 [FadeIn(img), FadeIn(note)],
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(t3))

    def sc29b_idea(self):
        h = head("Q29", "Key idea: split the angle")
        c1, c2, c3 = (-4.4, 0.4), (-0.0, 0.4), (4.4, 0.4)

        def polar(c, f, col, s=1.5):
            return curve(lambda t: (c[0] + s * f(t) * np.sin(t), c[1] + s * f(t) * np.cos(t)), 0, TAU, col, 240)

        s2 = polar(c1, lambda t: np.sin(t) ** 2, RHO)
        p0 = polar(c2, lambda t: 2 / 3, EC, 1.5)
        pos = VGroup(polar(c3, lambda t: -2 / 3 * P2l(np.cos(t)), BC, 1.5))
        l1 = N("sine squared", c1[0], -1.3, RHO, 22, 3)
        l2 = N("l = 0: a ball", c2[0], -1.3, EC, 22, 3)
        l3 = N("l = 2: its correction", c3[0], -1.3, BC, 22, 4)
        eqs = VGroup(E(r"\sin^2\theta", c1[0], 2.3, 34, RHO), E("=", -2.2, 2.3, 34),
                     E(r"\tfrac23 P_0", c2[0], 2.3, 34, EC), E("-", 2.2, 2.3, 34),
                     E(r"\tfrac23 P_2(\cos\theta)", c3[0], 2.3, 34, BC))
        a1 = E(r"\int_{-1}^{1}P_l\,P_{l'}\,dx=0\quad(l\neq l')", -3.3, -2.3, 30)
        a2 = E(r"\text{no }\phi\text{ dependence}\;\Rightarrow\; m=0", 3.4, -2.3, 30)
        fin = take("so only l = 0 and l = 2, with m = 0, can survive")
        self.nar("The whole problem rests on one rewriting of the angle. Sine squared theta is this figure eight turned on its side. It equals two thirds of P zero, which is a round ball. Minus two thirds of P two, which squeezes the poles and fills the equator. Legendre polynomials of different order are orthogonal, so no other l can appear. There is no dependence on the azimuth, so only m equals zero survives. So the cloud has a monopole, a quadrupole, and nothing else.",
                 FadeIn(h),
                 [FadeIn(eqs[0]), Create(s2), FadeIn(l1)],
                 [FadeIn(eqs[1]), FadeIn(eqs[2]), Create(p0), FadeIn(l2)],
                 [FadeIn(eqs[3]), FadeIn(eqs[4]), Create(pos), FadeIn(l3)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(fin))

    def sc29c_moments(self):
        h = head("Q29", "The two moments")
        x = -2.9
        e1 = E(r"q=\int\rho\,d^3x=\frac{2\pi}{64\pi}\int_0^\infty r^4e^{-r}dr\int_0^\pi\sin^3\theta\,d\theta", x, 2.3, 30, w=7.6)
        e2 = E(r"q=\frac{1}{32}\cdot 24\cdot\frac43=1", x, 1.2, 32)
        e3 = E(r"\int r^2P_2\,\rho\,d^3x=\frac{1}{32}\int_0^\infty r^6e^{-r}dr\int_{-1}^{1}P_2(x)(1-x^2)\,dx", x, -0.1, 30, w=7.6)
        e4 = E(r"=\frac{720}{32}\cdot\left(-\frac{4}{15}\right)=-6", x, -1.3, 32)
        e5 = E(r"q_{00}=\frac{1}{\sqrt{4\pi}},\qquad q_{20}=-3\sqrt{\frac5\pi},\qquad Q_{33}=-12", x, -2.6, 32, GLD, 7.6)
        g = Graph(2.2, -1.2, 4.4, 2.8, (-0.6, 4.6), (-6.5, 2))
        ax = g.axes()
        bars = VGroup()
        for l, v in enumerate([1, 0, -6, 0, 0]):
            a, b = g.p(l, 0), g.p(l, v)
            if v:
                bars.add(Rectangle(width=0.45, height=abs(b[1] - a[1]), stroke_width=0).set_fill(EC if v > 0 else BC, 0.9).move_to(P2(a[0], (a[1] + b[1]) / 2)))
            else:
                bars.add(dot(a[0], a[1], GREY_B, 0.07))
        lab = VGroup(*[N(str(l), g.p(l, 0)[0], g.p(l, 0)[1] - 0.3 if l != 2 else g.p(l, 0)[1] + 0.3, GREY_B, 22) for l in range(5)])
        cap = N("moment number l (radial integral)", 4.4, -2.0, GREY_B, 20, 5)
        v0 = N("+1", g.p(0, 1)[0], g.p(0, 1)[1] + 0.3, EC, 22)
        v2 = N("-6", g.p(2, -6)[0] + 0.7, g.p(2, -6)[1] + 0.2, BC, 22)
        bx = box(e5)
        self.nar("Start with the total charge. The integral splits into a radial part and an angular part. The radial integral is four factorial, the angular one is four thirds, and the total charge is exactly one. For the quadrupole, weight the density with r squared times P two. Now the radial integral is six factorial, and the angular integral is minus four fifteenths. The result is minus six. In spherical notation these are q zero zero and q two zero, and the Cartesian component Q three three is minus twelve.",
                 [FadeIn(h), Create(ax), FadeIn(lab), FadeIn(cap)],
                 FadeIn(e1),
                 [FadeIn(e2), FadeIn(bars[0]), FadeIn(v0)],
                 FadeIn(e3),
                 e3.animate.set_color(RHO),
                 [FadeIn(e4), FadeIn(bars[2]), FadeIn(v2), FadeIn(VGroup(bars[1], bars[3], bars[4]))],
                 [FadeIn(e5), Create(bx)])

    def sc29d_exact(self):
        h = head("Q29", "Exact potential: inner and outer shells")
        c = (-4.2, -0.2)
        rings = VGroup(*[circ(c[0], c[1], r, RHO, 9, 0).set_stroke(opacity=0.12 + 0.5 * r * r * np.exp(-r * 2.0) * 2) for r in np.arange(0.25, 2.6, 0.25)])
        R = ValueTracker(1.3)
        obs = always_redraw(lambda: VGroup(circ(c[0], c[1], R.get_value(), WHITE, 3),
                                          dot(c[0] + R.get_value() * np.cos(0.7), c[1] + R.get_value() * np.sin(0.7), WHITE, 0.11),
                                          arr(P2(*c), P2(c[0] + R.get_value() * np.cos(0.7), c[1] + R.get_value() * np.sin(0.7)), WHITE, 2.5, 0.14)))
        t_in = N("inner shells: act from the centre", -4.2, -3.05, EC, 20, 7)
        t_out = N("outer shells: act from their radius", -4.2, -3.55, GF, 20, 7)
        e1 = E(r"\rho=\rho_0(r)\,\big[P_0-P_2\big],\quad\rho_0=\frac{r^2e^{-r}}{96\pi}", 3.0, 2.3, 30, RHO, 7.2)
        e2 = E(r"\frac{1}{|\mathbf{x}-\mathbf{x}'|}=\sum_l\frac{r_<^{\,l}}{r_>^{\,l+1}}P_l(\cos\gamma)", 3.0, 0.9, 30, w=7.2)
        e3 = E(r"4\pi\epsilon_0\Phi_l=\frac{4\pi}{2l+1}\left[\frac{1}{r^{l+1}}\int_0^r s^{l+2}\rho_l\,ds+r^l\int_r^\infty s^{1-l}\rho_l\,ds\right]", 3.0, -0.8, 30, w=7.4)
        e4 = E(r"\Phi=\Phi_0(r)+\Phi_2(r)\,P_2(\cos\theta),\qquad\rho_2=-\rho_0", 3.0, -2.6, 30, GLD, 7.0)
        self.nar("Outside an ordinary bounded source the moments would be enough, but this cloud has no edge. So pick an observation radius r, and split the cloud into shells. The density has the same radial factor in both angular pieces. The inverse distance expands in Legendre polynomials, with the smaller radius upstairs and the larger downstairs. Shells inside r contribute like a moment seen from outside. Shells beyond r contribute a term that grows like r to the l. Only two values of l are needed, and the second radial function is just minus the first.",
                 [FadeIn(h), FadeIn(rings)],
                 [FadeIn(obs), cont(ApplyMethod(R.set_value, 2.0), 3.0)],
                 FadeIn(e1),
                 FadeIn(e2),
                 [FadeIn(e3), FadeIn(t_in), cont(ApplyMethod(R.set_value, 2.5), 2.5)],
                 [FadeIn(t_out), cont(ApplyMethod(R.set_value, 0.8), 3.0)],
                 FadeIn(e4))

    def sc29e_result(self):
        h = head("Q29", "Do the integrals")
        e1 = E(r"4\pi\epsilon_0\Phi_0=\frac{1}{24}\left[\frac1r\int_0^r s^4e^{-s}ds+\int_r^\infty s^3e^{-s}ds\right]", -3.2, 2.4, 28, w=6.8)
        e2 = E(r"4\pi\epsilon_0\Phi_2=-\frac{1}{120}\left[\frac{1}{r^3}\int_0^r s^6e^{-s}ds+r^2\int_r^\infty s\,e^{-s}ds\right]", -3.2, 1.0, 28, w=6.8)
        f0 = E(r"4\pi\epsilon_0\Phi_0=\frac1r-e^{-r}\left(\frac1r+\frac34+\frac r4+\frac{r^2}{24}\right)", -3.2, -0.6, 30, EC, 6.8)
        f2 = E(r"4\pi\epsilon_0\Phi_2=-\frac{6}{r^3}+e^{-r}\left(\frac{6}{r^3}+\frac{6}{r^2}+\frac3r+1+\frac r4+\frac{r^2}{24}\right)", -3.2, -2.1, 30, BC, 6.8)
        g = Graph(1.0, -2.2, 5.6, 4.4, (0, 10), (-0.12, 0.3))
        ax = g.axes()
        lx = N("r", 6.75, g.p(0, 0)[1] - 0.25)
        c0 = g.plot(A0, 0.05, 10, EC)
        c2 = g.plot(A2, 0.05, 10, BC)
        d0 = DashedVMobject(g.plot(lambda r: 1 / r, 3.4, 10, GREY_B, w=3), num_dashes=30)
        d2 = DashedVMobject(g.plot(lambda r: -6 / r ** 3, 3.8, 10, GREY_B, w=3), num_dashes=30)
        l0 = N("monopole part", 2.5, 0.55, EC, 22, 3)
        l2 = N("quadrupole part", 4.4, -1.9, BC, 22, 3)
        ld = N("dashed: 1/r and -6/r³", 4.3, 2.4, GREY_B, 20, 4)
        self.nar("For l equals zero the two integrals are of s to the fourth and s cubed against the exponential. For l equals two they are s to the sixth and s itself. Integrating by parts, the monopole part is one over r, minus an exponentially small correction. The quadrupole part is minus six over r cubed, plus another correction that dies exponentially. Plotted from these formulas, the monopole part starts finite at one quarter. The quadrupole part starts at zero, dips, and then recovers. Far away both curves lie on the pure multipole terms, one over r and minus six over r cubed.",
                 [FadeIn(h), FadeIn(e1), Create(ax), FadeIn(lx)],
                 FadeIn(e2),
                 FadeIn(f0),
                 FadeIn(f2),
                 [cont(Create(c0), 3.0), FadeIn(l0)],
                 [cont(Create(c2), 3.0), FadeIn(l2)],
                 [Create(d0), Create(d2), FadeIn(ld)])

    def sc29f_near(self):
        h = head("Q29", "Near the origin")
        c = (-3.8, -0.2)

        def phi(Xg, Yg):
            x, z = (Xg - c[0]) / 0.5, (Yg - c[1]) / 0.5
            r = np.hypot(x, z) + 1e-6
            ct = z / r
            return np.where(r < 0.6, 0.25 - r * r / 120 * P2l(ct),
                            A0(r) + (-6 / r ** 3 + np.exp(-r) * (6 / r ** 3 + 6 / r ** 2 + 3 / r + 1 + r / 4 + r * r / 24)) * P2l(ct))

        def inner(Xg, Yg):
            x, z = Xg - c[0], Yg - c[1]
            return (x * x - 2 * z * z) / 2.0

        cont_far = contours(phi, [0.14, 0.16, 0.18, 0.2, 0.215, 0.23, 0.24, 0.247], (c[0] - 2.7, c[0] + 2.7), (c[1] - 2.7, c[1] + 2.7))
        near = contours(inner, [-2.4, -1.4, -0.6, -0.15, 0.15, 0.6, 1.4, 2.4], (c[0] - 2.4, c[0] + 2.4), (c[1] - 2.4, c[1] + 2.4), GF)
        t1 = N("equipotentials of the exact potential", -3.8, -2.95, PHI, 20, 6)
        t2 = N("zoom on the centre: a saddle", -3.8, -2.95, GF, 20, 6)
        e1 = E(r"\Phi_0\to\frac{1}{4\pi\epsilon_0}\left(\frac14+O(r^4)\right)", 3.3, 2.2, 32, EC)
        e2 = E(r"\Phi_2\to\frac{1}{4\pi\epsilon_0}\left(-\frac{r^2}{120}\right)", 3.3, 0.9, 32, BC)
        e3 = E(r"\Phi\simeq\frac{1}{4\pi\epsilon_0}\left[\frac14-\frac{r^2}{120}P_2(\cos\theta)\right]", 3.3, -0.6, 34)
        bx = box(e3)
        ck = E(r"\nabla^2\!\left(r^2P_2\right)=0\;\text{ and }\;\rho(0)=0", 3.3, -2.0, 30)
        tk = take("far away you read off moments; near the centre you read off the field gradient")
        self.nar("Now look close to the centre. The curves are equipotentials computed from the exact result. Expanding the exponential, the monopole part becomes one quarter with no r squared term. The quadrupole part starts as minus r squared over one hundred and twenty. Adding them gives the required expression. Near the centre the equipotentials form a saddle, the mark of an r squared P two term. As a check, that term solves Laplace's equation, which it must, because the density vanishes at the origin. Remember that moments describe the outside, while the same shell integrals give the field gradient inside.",
                 FadeIn(h),
                 [Create(cont_far), FadeIn(t1)],
                 FadeIn(e1),
                 FadeIn(e2),
                 [FadeIn(e3), Create(bx)],
                 [FadeOut(cont_far), FadeOut(t1), FadeIn(near), FadeIn(t2)],
                 FadeIn(ck),
                 FadeIn(tk))

    # ---------------- Q30 ----------------
    def sc30a_state(self):
        h = head("Q30", "The point dipole and its hidden spike")
        c = (-3.8, -0.2)

        def F(p):
            return coul_field([(P2(c[0], c[1] + 0.3), 1), (P2(c[0], c[1] - 0.3), -1)])(p)

        lines = VGroup()
        for a in np.linspace(0.25, TAU - 0.25, 12):
            st = P2(c[0] + 0.2 * np.sin(a), c[1] + 0.3 + 0.2 * np.cos(a))
            pts = stream(F, st, 0.04, 500, lambda p: np.linalg.norm(p[:2] - np.array([c[0], c[1] - 0.3])) < 0.15, (-6.8, -0.8, -3.0, 2.6))
            lines.add(poly_line(pts, EC, 2.5))
        dip = VGroup(q(c[0], c[1] + 0.3, 1, 0.17), q(c[0], c[1] - 0.3, -1, 0.17))
        t1 = N("(a) effective charge density of a point dipole", 3.3, 2.0, WHITE, 24)
        e1 = E(r"\rho_{\rm eff}=-\mathbf{p}\cdot\nabla\delta(\mathbf{x}-\mathbf{x}_0)", 3.3, 1.2, 32, RHO)
        t2 = N("(b) field averaged over a ball of radius R", 3.3, 0.0, WHITE, 24)
        e2 = E(r"\bar{\mathbf{E}}_{\rm inside\ charges}=-\frac{\mathbf{p}}{4\pi\epsilon_0R^3}", 3.3, -0.8, 30, EC)
        t3 = N("(c) integrate the ideal dipole field over the same ball, and repair the clash", 3.3, -2.3, WHITE, 24)
        self.nar("This question is about what an ideal dipole really is at its own location. A dipole is two opposite charges, squeezed together while their strength grows. Part a asks for one charge density that does the job of a point dipole. Part b asks for the electric field averaged over a whole ball, from charges inside it and charges outside it. Part c integrates the familiar dipole field over the same ball, and finds a contradiction that we must repair.",
                 [FadeIn(h), Create(lines)],
                 FadeIn(dip),
                 [FadeIn(t1), FadeIn(e1)],
                 [FadeIn(t2), FadeIn(e2)],
                 FadeIn(t3))

    def sc30b_delta(self):
        h = head("Q30", "(a) The derivative of a delta function")
        g = Graph(-6.6, -0.4, 5.6, 2.0, (-3, 3), (-4, 4))
        ax = g.axes()
        eps = ValueTracker(0.9)

        def two():
            e = eps.get_value()
            f = lambda x: (np.exp(-((x - e) / 0.45) ** 2) - np.exp(-((x + e) / 0.45) ** 2)) * min(3.2, 1.1 / e)
            return g.plot(f, -3, 3, RHO, 300)

        cv = always_redraw(two)
        cap = N("plus and minus charge densities, pushed together", -3.8, -2.9, RHO, 20, 5.6)
        e1 = E(r"4\pi\epsilon_0\,\Phi(\mathbf{x})=\int\frac{-\mathbf{p}\cdot\nabla'\delta(\mathbf{x}'-\mathbf{x}_0)}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", 3.2, 2.3, 30, w=6.8)
        e2 = E(r"=\int\delta(\mathbf{x}'-\mathbf{x}_0)\;\mathbf{p}\cdot\nabla'\frac{1}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", 3.2, 0.9, 30, w=6.8)
        e3 = E(r"\Phi=\frac{1}{4\pi\epsilon_0}\,\frac{\mathbf{p}\cdot(\mathbf{x}-\mathbf{x}_0)}{|\mathbf{x}-\mathbf{x}_0|^3}", 3.2, -0.6, 34, PHI)
        e4 = E(r"W=\int\rho_{\rm eff}\,\Phi_{\rm ext}\,d^3x=\mathbf{p}\cdot\nabla\Phi_{\rm ext}=-\mathbf{p}\cdot\mathbf{E}_{\rm ext}", 3.2, -2.2, 30, w=6.8)
        bx = box(e3)
        bx2 = box(e4)
        self.nar("Picture the dipole as a positive lump and a negative lump of charge. As the separation shrinks, we raise the charge so that their product stays fixed. The limit is the derivative of a delta function. Put it into Coulomb's integral. Integrate by parts, and the derivative moves onto the inverse distance, changing the sign. The delta function then sets the source point to x zero, and out comes the dipole potential. The same step gives the energy in an outside field, minus p dot E.",
                 [FadeIn(h), Create(ax), FadeIn(cv), FadeIn(cap)],
                 cont(eps.animate.set_value(0.3), 4.0),
                 cv.animate.set_stroke(width=6),
                 FadeIn(e1),
                 FadeIn(e2),
                 [FadeIn(e3), Create(bx)],
                 [FadeIn(e4), Create(bx2)])

    def sc30c_average(self):
        h = head("Q30", "(b) Average over a ball: swap the roles")
        c = (-3.8, -0.1)
        ball = circ(c[0], c[1], 2.2, GREY_B, 3)
        s = (c[0] + 0.8, c[1] + 0.7)
        src = q(s[0], s[1], 1, 0.18)
        ls = N("q at s", s[0] + 0.1, s[1] + 0.45, REDc, 22)
        fields = VGroup()
        for x in np.linspace(-1.6, 1.6, 5):
            for y in np.linspace(-1.6, 1.6, 5):
                d = np.array([c[0] + x - s[0], c[1] + y - s[1]])
                r = np.linalg.norm(d)
                if x * x + y * y > 4.0 or r < 0.45:
                    continue
                u = d / r * min(0.55, 0.35 / r ** 0.6)
                fields.add(vec((c[0] + x - u[0] / 2, c[1] + y - u[1] / 2), (c[0] + x + u[0] / 2, c[1] + y + u[1] / 2), EC, 2.5, 0.1))
        fill = circ(c[0], c[1], 2.2, RHO, 0, 0.18)
        avg = vec(s, (c[0], c[1]), GF, 6, 0.2)
        e1 = E(r"\bar{\mathbf{E}}=\frac1V\int_{\rm ball}\frac{q}{4\pi\epsilon_0}\frac{\mathbf{x}-\mathbf{s}}{|\mathbf{x}-\mathbf{s}|^3}\,d^3x", 3.3, 2.3, 30)
        e2 = E(r"=-\frac1V\left[\frac{1}{4\pi\epsilon_0}\int_{\rm ball} q\,\frac{\mathbf{s}-\mathbf{x}}{|\mathbf{s}-\mathbf{x}|^3}\,d^3x\right]", 3.3, 0.9, 30)
        e3 = E(r"\left[\ \ \right]=\text{field at }\mathbf{s}\text{ of uniform density }q=\frac{q\,\mathbf{s}}{3\epsilon_0}", 3.3, -0.4, 28)
        e4 = E(r"\bar{\mathbf{E}}=-\frac{q\,\mathbf{s}}{3\epsilon_0V}=-\frac{q\,\mathbf{s}}{4\pi\epsilon_0R^3}", 3.3, -1.9, 34, EC)
        cap = N("inside: Gauss's law for a uniform ball", -3.8, -3.0, RHO, 20, 6)
        self.nar("Take one charge q at position s inside the ball. Its field points in all directions and is very strong nearby, yet we want the average over the whole ball. Write that average as an integral over the field points. Now reverse the sign of the separation vector. The bracket is the field at s produced by a ball filled with uniform charge density q. Gauss's law gives that at once, q s over three epsilon zero. So the average field is minus q s over four pi epsilon zero R cubed, pointing from the charge toward the centre.",
                 [FadeIn(h), Create(ball), FadeIn(src), FadeIn(ls)],
                 FadeIn(fields),
                 FadeIn(e1),
                 FadeIn(e2),
                 [FadeOut(fields), FadeIn(fill), FadeIn(e3), FadeIn(cap)],
                 e3.animate.set_color(RHO),
                 [FadeIn(e4), Create(avg)])

    def sc30d_super(self):
        h = head("Q30", "(b) Add the charges up")
        c1, c2 = (-4.4, 0.0), (2.6, 0.0)
        b1 = circ(c1[0], c1[1], 1.8, GREY_B)
        cs = [(-0.6, 0.6, 1), (0.7, 0.2, -1), (-0.2, -0.8, 1), (0.4, 0.9, -1)]
        g1 = VGroup(*[q(c1[0] + x, c1[1] + y, s, 0.15) for x, y, s in cs])
        p = np.sum([[s * x, s * y] for x, y, s in cs], axis=0)
        pa = vec((c1[0], c1[1]), (c1[0] + p[0] * 0.6, c1[1] + p[1] * 0.6), WHITE, 5)
        ea = vec((c1[0], c1[1]), (c1[0] - p[0] * 0.6, c1[1] - p[1] * 0.6), EC, 5)
        lp = N("p", c1[0] + p[0] * 0.6 - 0.25, c1[1] + p[1] * 0.6, WHITE, 24)
        lE = N("average E", c1[0] - p[0] * 0.6 + 0.2, c1[1] - p[1] * 0.6 - 0.35, EC, 20)
        e1 = E(r"\bar{\mathbf{E}}_{\rm in}=-\frac{\sum q_i\mathbf{s}_i}{4\pi\epsilon_0R^3}=-\frac{\mathbf{p}}{4\pi\epsilon_0R^3}", -3.6, -2.8, 32, EC, 6.4)
        b2 = circ(2.0, c2[1], 1.3, GREY_B)
        out = q(5.4, 1.0, 1, 0.18)
        arr_c = vec((2.0, 0.0), (0.9, -0.33), GF, 5)
        le = N("field at centre", 1.7, -1.6, GF, 20)
        lo = N("outside charge", 5.4, 1.45, REDc, 20)
        e2 = E(r"\bar{\mathbf{E}}_{\rm out}=-\frac1V\,\frac{qV}{4\pi\epsilon_0}\frac{\mathbf{s}}{s^3}=\mathbf{E}_q(0)", 3.4, -2.8, 32, GF, 6.4)
        bx1, bx2 = box(e1), box(e2)
        self.nar("Superpose many charges inside. The positions weighted by the charges add up to the dipole moment about the centre. So the average field depends only on p, whatever the details, and it points against p. Now put the charge outside. The same swap holds, but the uniform ball now acts at s like a point charge at its centre. The volume cancels, and what remains is exactly the field of that charge at the centre of the ball. So outside charges average to their value at the centre.",
                 [FadeIn(h), Create(b1), FadeIn(g1)],
                 [Create(pa), FadeIn(lp), FadeIn(e1)],
                 [Create(ea), FadeIn(lE), Create(bx1)],
                 [Create(b2), FadeIn(out), FadeIn(lo)],
                 FadeIn(e2),
                 [Create(arr_c), FadeIn(le)],
                 Create(bx2))

    def sc30e_clash(self):
        h = head("Q30", "(c) The integral that gives zero")
        c = (-3.9, -0.2)
        sph = circ(c[0], c[1], 1.5, GREY_B)
        arrs = VGroup()
        for a in np.linspace(0, TAU, 16, endpoint=False):
            n = np.array([np.sin(a), np.cos(a)])
            v = 3 * n[1] * n - np.array([0, 1])
            b = np.array(c) + 1.5 * n
            arrs.add(vec(tuple(b - v * 0.22), tuple(b + v * 0.22), EC, 3, 0.12))
        pz = vec((c[0], c[1] - 0.45), (c[0], c[1] + 0.45), WHITE, 5)
        cap = N("dipole field on one shell", -3.9, -3.1, EC, 20)
        e1 = E(r"\mathbf{E}_{\rm dip}=\frac{3(\mathbf{p}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}-\mathbf{p}}{4\pi\epsilon_0r^3}", 3.1, 2.3, 32)
        e2 = E(r"\oint\hat r_i\hat r_j\,d\Omega=\frac{4\pi}{3}\delta_{ij}", 3.1, 0.9, 30)
        e3 = E(r"\oint\big[3(\mathbf{p}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}-\mathbf{p}\big]d\Omega=4\pi\mathbf{p}-4\pi\mathbf{p}=0", 3.1, -0.4, 30)
        e4 = E(r"\text{but (b) requires}\quad\int_{\rm ball}\mathbf{E}\,d^3x=V\bar{\mathbf{E}}=-\frac{\mathbf{p}}{3\epsilon_0}", 3.1, -2.2, 30, BC)
        self.nar("Now integrate the ideal dipole field over the ball, doing the angles first. On any one sphere the arrows point along p near the poles and against p around the equator. The average of the product of two unit vector components is one third of the identity. So the two terms cancel exactly, shell by shell. Adding zeros over all radii should give zero. But part b says the integral must be minus p over three epsilon zero. Both cannot be right.",
                 [FadeIn(h), FadeIn(e1), Create(sph), FadeIn(pz)],
                 [Create(arrs), FadeIn(cap)],
                 FadeIn(e2),
                 FadeIn(e3),
                 sph.animate.scale(0.45),
                 FadeIn(e4),
                 box(e4, BC).animate.set_stroke(width=4))

    def sc30f_fix(self):
        h = head("Q30", "(c) The missing delta function")
        c = (-3.9, -0.2)
        a = ValueTracker(1.7)
        scale = lambda r: 1.7 / r

        def ball():
            r = a.get_value()
            g = VGroup(circ(c[0], c[1], r, WHITE, 3, 0.12, GREY_B))
            L = 0.8 * r
            for x in (-0.45, 0.0, 0.45):
                g.add(vec((c[0] + x * r, c[1] + L / 2), (c[0] + x * r, c[1] - L / 2), EC, min(11, 3.5 * scale(r)), 0.14))
            return g

        b = always_redraw(ball)
        cap = N("real polarized ball: field -P/3ε₀ inside", -3.9, -2.45, EC, 20, 8)
        e1 = E(r"\int_{r<a}\mathbf{E}\,d^3x=\left(-\frac{\mathbf{P}}{3\epsilon_0}\right)\left(\frac{4\pi a^3}{3}\right)=-\frac{\mathbf{p}}{3\epsilon_0}", 3.1, 2.3, 30)
        e2 = E(r"\int\frac{dr}{r^3}\,r^2\;\text{ diverges at }0:\ \text{the order of integration matters}", 3.1, 0.9, 26, GREY_B)
        e3 = E(r"\mathbf{E}=\frac{1}{4\pi\epsilon_0}\frac{3(\mathbf{p}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}-\mathbf{p}}{r^3}-\frac{\mathbf{p}}{3\epsilon_0}\,\delta^3(\mathbf{x})", 3.1, -0.6, 32, EC, 6.8)
        e4 = E(r"\text{check: }\int\mathbf{E}\,d^3x=-\oint\Phi\,\hat{\mathbf{n}}\,da=-\frac{\mathbf{p}}{3\epsilon_0}", 3.1, -2.2, 30)
        bx = box(e3)
        tk = take("an ideal dipole carries a hidden spike of field, pointing against p, at its centre")
        self.nar("A real example shows where the missing amount lives. A small uniformly polarized ball has a uniform field inside, pointing against its polarization. Shrink it. The field grows as the volume falls, and their product never changes. A point dipole keeps that finite amount at a single point. The shell by shell argument missed it, because the integral near the origin is only conditionally convergent. So we add minus p over three epsilon zero times a delta function. A surface integral of the potential, which never touches the origin, confirms the number.",
                 [FadeIn(h), FadeIn(b), FadeIn(cap)],
                 FadeIn(e1),
                 cont(a.animate.set_value(0.6), 4.0),
                 b.animate.set_opacity(1),
                 FadeIn(dot(c[0], c[1], GLD, 0.13)),
                 FadeIn(e2),
                 [FadeIn(e3), Create(bx)],
                 [FadeIn(e4), FadeIn(tk)])

    # ---------------- Q31 ----------------
    def sc31a_state(self):
        h = head("Q31", "A nucleus in a field gradient")
        c = (-3.8, -0.1)
        nuc = Ellipse(width=1.5, height=2.3, color=RHO, stroke_width=4).set_fill(RHO, 0.25).move_to(P2(*c))
        arrs = VGroup()
        for x in (-2.0, -1.0, 0.0, 1.0, 2.0):
            for z in (-2.0, -1.0, 0.0, 1.0, 2.0):
                if abs(x) <= 1.0 and abs(z) <= 1.0:
                    continue
                v = np.array([-x / 2, z]) * 0.22
                if np.linalg.norm(v) < 0.05:
                    continue
                arrs.add(vec((c[0] + x - v[0] / 2, c[1] + z - v[1] / 2), (c[0] + x + v[0] / 2, c[1] + z + v[1] / 2), EC, 3, 0.11))
        ax = N("symmetry axis z", -3.8, -3.1, GREY_B, 20)
        t1 = N("(a) show that the quadrupole energy is", 3.3, 2.1, WHITE, 24)
        e1 = E(r"W=-\frac{e}{4}\,Q\left(\frac{\partial E_z}{\partial z}\right)_0", 3.3, 1.0, 36, GLD)
        t2 = N("(b) model the nucleus as a uniform spheroid and find its shape", 3.3, -0.5, WHITE, 24)
        e2 = E(r"{}^{153}{\rm Eu}:\ Z=63,\ Q=2.5\times10^{-28}\,{\rm m}^2,\ R=7\times10^{-15}\,{\rm m}", 3.3, -1.7, 28)
        self.nar("A nucleus sits in an electric field produced by the charges around it, and that field varies across the nucleus. The field has symmetry about the z axis, the same axis as the nucleus. First we show that the energy is minus e over four, times the quadrupole moment, times the gradient of E z. Then we treat europium one hundred and fifty three as a uniformly charged spheroid. From its measured quadrupole moment we find how far it is from a sphere.",
                 [FadeIn(h), FadeIn(nuc), Create(arrs), FadeIn(ax)],
                 nuc.animate.set_fill(RHO, 0.45),
                 [FadeIn(t1), FadeIn(e1)],
                 [FadeIn(t2), FadeIn(e2)],
                 e2.animate.set_color(RHO))

    def sc31b_grad(self):
        h = head("Q31", "(a) What symmetry says about the field")
        g = Graph(-6.4, -1.9, 5.2, 4.0, (-2.6, 2.6), (-2, 2))
        c = (-3.8, 0.1)
        lines = VGroup()
        for x0 in (-2.0, -1.2, -0.5, 0.5, 1.2, 2.0):
            for sgn in (1, -1):
                z0 = 0.25
                xs = np.linspace(x0, x0 / np.sqrt(1.9 / z0), 40)
                pts = [(c[0] + x, c[1] + sgn * z0 * (x0 / x) ** 2) for x in xs]
                lines.add(path(pts, EC, 2.5))
        axz = vec((c[0], c[1] - 2.3), (c[0], c[1] + 2.4), GREY_B, 2, 0.14)
        lz = N("z", c[0] + 0.25, c[1] + 2.2)
        cap = N("field lines of a pure gradient: x z² = constant", -3.8, -3.0, EC, 20, 6)
        e0 = E(r"W=q\Phi(0)-\mathbf{p}\cdot\mathbf{E}(0)-\frac16\sum_{ij}Q_{ij}\frac{\partial E_j}{\partial x_i}(0)", 3.2, 2.3, 30, w=6.8)
        e1 = E(r"\nabla\cdot\mathbf{E}=0\quad(\text{outside sources only})", 3.2, 0.9, 30)
        e2 = E(r"\frac{\partial E_x}{\partial x}=\frac{\partial E_y}{\partial y}=-\frac12\frac{\partial E_z}{\partial z}", 3.2, -0.4, 32, EC)
        e3 = E(r"Q_{33}=eQ,\qquad Q_{11}=Q_{22}=-\frac{eQ}{2}", 3.2, -1.9, 32, RHO)
        self.nar("Begin with the energy of a charge distribution in an outside field, term by term. The quadrupole term couples each component of the quadrupole tensor to a field gradient. The sources of the outside field are elsewhere, so its divergence vanishes at the nucleus. By symmetry the two transverse gradients are equal, so each is minus one half of the z gradient. These curves are the field lines of such a field. The off diagonal gradients vanish. On the nuclear side the tensor is traceless, with Q three three equal to e Q and the other two minus half of that.",
                 [FadeIn(h), FadeIn(e0)],
                 e0.animate.set_color(GLD),
                 FadeIn(e1),
                 [FadeIn(e2), Create(axz), FadeIn(lz)],
                 [Create(lines), FadeIn(cap)],
                 e2.animate.set_color(WHITE),
                 FadeIn(e3))

    def sc31c_contract(self):
        h = head("Q31", "(a) Contract the two tensors")
        e1 = E(r"W=-\frac16\left[Q_{11}\frac{\partial E_x}{\partial x}+Q_{22}\frac{\partial E_y}{\partial y}+Q_{33}\frac{\partial E_z}{\partial z}\right]", 0, 2.2, 36, w=12)
        e2 = E(r"=-\frac16\left[\left(-\frac{eQ}{2}\right)\left(-\frac G2\right)+\left(-\frac{eQ}{2}\right)\left(-\frac G2\right)+eQ\,G\right],\qquad G=\frac{\partial E_z}{\partial z}", 0, 0.6, 34, w=12)
        e3 = E(r"=-\frac16\cdot\frac32\,eQ\,G", 0, -0.8, 36)
        e4 = E(r"W=-\frac{e}{4}\,Q\left(\frac{\partial E_z}{\partial z}\right)_0", 0, -2.3, 44, GLD)
        bx = box(e4)
        parts = VGroup()
        x0 = 3.2
        for w_, col, lab in ((0.6, EC, "1/4"), (0.6, EC, "1/4"), (2.4, RHO, "1")):
            rr = Rectangle(width=w_, height=0.35, stroke_width=2, color=WHITE).set_fill(col, 0.7).move_to(P2(x0 + w_ / 2, -2.3))
            parts.add(VGroup(rr, N(lab, x0 + w_ / 2, -2.75, col, 20)))
            x0 += w_
        e4.shift(LEFT * 3.2)
        bx = box(e4)
        e3.shift(LEFT * 3.2)
        self.nar("Only the three diagonal products survive. Insert the values, writing G for the z gradient. The two transverse terms each give one quarter of e Q G, and the axial term gives one whole. Their sum is three halves, and one sixth of three halves is one quarter. That is the result.",
                 [FadeIn(h), FadeIn(e1)],
                 [FadeIn(e2), FadeIn(parts)],
                 e2.animate.set_color(RHO),
                 [FadeIn(e3), parts.animate.shift(UP * 0.4)],
                 [FadeIn(e4), Create(bx)])

    def sc31d_spheroid(self):
        h = head("Q31", "(b) Quadrupole moment of a spheroid")
        c = (-3.9, -0.1)
        a, b = ValueTracker(1.8), ValueTracker(1.8)
        el = always_redraw(lambda: Ellipse(width=2 * b.get_value(), height=2 * a.get_value(), color=RHO, stroke_width=4).set_fill(RHO, 0.25).move_to(P2(*c)))
        la = always_redraw(lambda: vec(c, (c[0], c[1] + a.get_value()), WHITE, 3, 0.14))
        lb = always_redraw(lambda: vec(c, (c[0] + b.get_value(), c[1]), GF, 3, 0.14))
        ta = N("a", c[0] - 0.3, c[1] + 0.9, WHITE, 26)
        tb = N("b", c[0] + 0.8, c[1] - 0.35, GF, 26)
        cap = N("stretch a sphere along z", -3.9, -3.0, GREY_B, 20, 6)
        e1 = E(r"eQ=\int(3z^2-r^2)\,\rho\,d^3x=\int(2z^2-x^2-y^2)\,\rho\,d^3x", 3.0, 2.3, 30, w=7.0)
        e2 = E(r"\langle z^2\rangle=\frac{a^2}{5},\qquad\langle x^2\rangle=\langle y^2\rangle=\frac{b^2}{5}", 3.0, 1.0, 30, w=7.0)
        e3 = E(r"eQ=\frac{2Ze}{5}\,(a^2-b^2)", 3.0, -0.3, 32)
        e4 = E(r"a^2-b^2=(a-b)(a+b)=2R\,(a-b)", 3.0, -1.4, 30, w=7.0)
        e5 = E(r"\frac{a-b}{R}=\frac{5Q}{4ZR^2}", 3.0, -2.7, 36, GLD)
        bx = box(e5)
        self.nar("For a spheroid, take a as the semi axis along z and b as the two equal transverse ones. Stretching a sphere along the axis gives a positive quadrupole moment. By definition e Q is the integral of three z squared minus r squared. A uniform ellipsoid has a mean square coordinate equal to its semi axis squared over five. So e Q is two Z e over five, times a squared minus b squared. Factor the difference of squares, using the mean radius R, the average of a and b. Solving gives the fractional difference in terms of known numbers.",
                 [FadeIn(h), FadeIn(el), FadeIn(la), FadeIn(lb), FadeIn(ta), FadeIn(tb), FadeIn(cap)],
                 [cont(a.animate.set_value(2.3), 3.0), cont(b.animate.set_value(1.35), 3.0)],
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(e5), Create(bx)])

    def sc31e_numbers(self):
        h = head("Q31", "Numbers for europium 153")
        c = (-3.9, -0.1)
        k = 2.0
        d = 0.101
        sph = DashedVMobject(circ(c[0], c[1], k, GREY_B, 3), num_dashes=50)
        el = Ellipse(width=2 * k * (1 - d / 2), height=2 * k * (1 + d / 2), color=RHO, stroke_width=4).set_fill(RHO, 0.2).move_to(P2(*c))
        cap = N("drawn to scale: a/b = 1.11; dashed: sphere", -3.9, -2.65, GREY_B, 20, 8)
        e1 = E(r"\frac{a-b}{R}=\frac{5\times2.5\times10^{-28}}{4\times63\times(7\times10^{-15})^2}", 3.1, 1.9, 34)
        e2 = E(r"=\frac{1.25\times10^{-27}}{1.23\times10^{-26}}", 3.1, 0.4, 34)
        e3 = E(r"\frac{a-b}{R}\approx0.10", 3.1, -1.1, 46, GLD)
        bx = box(e3)
        ck = E(r"a=b\;\Rightarrow\;Q=0;\qquad Q>0\;\Leftrightarrow\;\text{stretched along }z", 3.1, -2.6, 28)
        tk = take("quadrupole energy: the nuclear shape meets the field gradient")
        self.nar("Now the numbers. The numerator is five times the quadrupole moment, and the denominator is four Z times the radius squared. The ratio is about one tenth. So the europium nucleus is a slightly stretched spheroid, long axis about eleven percent longer than the short one. As a check, a sphere gives zero, and the sign of Q tells stretched from flattened. The quadrupole energy is therefore a probe of nuclear shape.",
                 [FadeIn(h), FadeIn(sph)],
                 FadeIn(e1),
                 [FadeIn(e2), FadeIn(e3), Create(bx)],
                 [FadeIn(el), FadeIn(cap)],
                 FadeIn(ck),
                 FadeIn(tk))

    # ---------------- Q32 ----------------
    def sc32a_state(self):
        h = head("Q32", "Which moments depend on the origin?")
        O = (-5.4, -2.0)
        Op = (-3.6, -1.0)
        axes = VGroup(vec(O, (O[0] + 2.4, O[1]), GREY_B, 2.5), vec(O, (O[0], O[1] + 2.4), GREY_B, 2.5))
        axes2_ = VGroup(vec(Op, (Op[0] + 2.4, Op[1]), GF, 2.5), vec(Op, (Op[0], Op[1] + 2.4), GF, 2.5))
        R = vec(O, Op, WHITE, 4)
        lR = N("R", -4.3, -1.8, WHITE, 26)
        cs = [(-4.4, 1.3, 1), (-3.3, 1.9, -1), (-2.4, 0.9, 1), (-3.4, 0.6, 1), (-4.1, 2.2, -1)]
        chs = VGroup(*[q(x, y, s, 0.17) for x, y, s in cs])
        t1 = N("(a) the lowest nonzero multipole is the same for every origin; higher ones are not", 3.1, 2.0, WHITE, 24)
        t2 = E(r"(b)\quad q',\ \mathbf{p}',\ Q'_{ij}\ \text{about an origin moved by }\mathbf{R}", 3.1, 0.3, 30)
        t3 = N("(c) if q is not zero, can R kill p'? Can it kill all of Q'?", 3.1, -1.4, WHITE, 24)
        self.nar("The multipole moments are integrals of position against charge, so they seem to depend on where we put the origin. Here the same charges are described with two sets of axes, shifted by a vector R. Part a says the lowest moment that does not vanish is the same in both. Part b asks how charge, dipole and quadrupole transform. Part c asks whether a clever choice of origin can remove the dipole or the quadrupole.",
                 [FadeIn(h), FadeIn(chs), Create(axes)],
                 [Create(axes2_), Create(R), FadeIn(lR)],
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(t3))

    def sc32b_proof(self):
        h = head("Q32", "(a) Shifting a solid harmonic")
        e1 = E(r"q_{lm}\ \text{is the integral of}\ \rho\ \text{against}\ f_{lm}^*(\mathbf{x}),\qquad f_{lm}=r^lY_{lm}", 0, 2.4, 32, w=12)
        e2 = E(r"f_{lm}(\mathbf{x}-\mathbf{R})=f_{lm}(\mathbf{x})-(\mathbf{R}\cdot\nabla)f_{lm}+\tfrac12(\mathbf{R}\cdot\nabla)^2f_{lm}-\dots", 0, 1.1, 32, w=12)
        cards = VGroup(pill("degree l", RHO, 2.4).move_to(P2(-3.4, -0.3)),
                       pill("degree l - 1", EC, 2.8).move_to(P2(-0.1, -0.3)),
                       pill("degree l - 2", GF, 2.8).move_to(P2(3.3, -0.3)))
        t = N("each term is still harmonic and homogeneous: a mix of solid harmonics of that degree", 0, -1.3, GREY_B, 22, 11)
        e3 = E(r"q'_{lm}=q_{lm}+\sum_{k\ge1}\sum_{m'}c_{km'}(\mathbf{R})\,q_{l-k,m'}", 0, -2.3, 36, GLD)
        e4 = N("all lower moments zero  ⇒  q'_lm = q_lm", 0, -3.4, GLD, 24, 10)
        bx = box(e3)
        self.nar("Each spherical moment is the charge integrated against a solid harmonic, r to the l times Y l m. That function is a polynomial of degree l, and it satisfies Laplace's equation. Shift its argument and expand in powers of R. The expansion stops, because every derivative lowers the degree by one. Each derivative of a harmonic function is still harmonic, so each term is a combination of solid harmonics of lower degree. The new moment is the old one plus lower moments. If all the lower moments vanish, nothing changes.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(cards[0]),
                 FadeIn(e2),
                 [FadeIn(cards[1]), FadeIn(cards[2])],
                 FadeIn(t),
                 [FadeIn(e3), Create(bx)],
                 FadeIn(e4))

    def sc32c_formulas(self):
        h = head("Q32", "(b) The first three moments")
        e1 = E(r"q'=\int\rho\,d^3x=q", -2.6, 2.4, 34, RHO)
        e2 = E(r"\mathbf{p}'=\int(\mathbf{x}-\mathbf{R})\,\rho\,d^3x=\mathbf{p}-q\mathbf{R}", -2.6, 1.3, 34, EC)
        e3 = E(r"Q'_{ij}=\int\big[3(x_i-R_i)(x_j-R_j)-|\mathbf{x}-\mathbf{R}|^2\delta_{ij}\big]\rho\,d^3x", 0, -0.1, 32, w=12.5)
        e4 = E(r"3(x_i-R_i)(x_j-R_j)=3x_ix_j-3(R_ix_j+x_iR_j)+3R_iR_j", 0, -1.3, 30, GREY_B, 12)
        e5 = E(r"Q'_{ij}=Q_{ij}-3(R_ip_j+p_iR_j)+2(\mathbf{R}\cdot\mathbf{p})\,\delta_{ij}+q\,(3R_iR_j-R^2\delta_{ij})", 0, -2.7, 34, GLD, 12.5)
        bx = box(e5)
        pic = VGroup(vec((3.6, 1.0), (4.8, 1.0), GREY_B, 2.5, 0.12), vec((3.6, 1.0), (3.6, 2.2), GREY_B, 2.5, 0.12),
                     vec((3.6, 1.0), (4.7, 1.6), WHITE, 3, 0.14), vec((4.7, 1.6), (5.9, 1.6), GF, 2.5, 0.12), vec((4.7, 1.6), (4.7, 2.8), GF, 2.5, 0.12),
                     q(5.6, 2.4, 1, 0.14), N("R", 4.35, 1.15, WHITE, 22), N("x", 5.9, 2.5, REDc, 22))
        self.nar("Now do it explicitly. The total charge is unchanged, because nothing in it refers to the origin. The dipole moment changes by minus q R, so it is fixed only when the charge vanishes. For the quadrupole, replace every coordinate by its shifted value. Expand the product, and the squared distance in the same way. Collecting terms, we get the old quadrupole, a part mixing R with the dipole moment, and a part from the charge alone.",
                 [FadeIn(h), FadeIn(e1), FadeIn(pic)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(e5), Create(bx)],
                 e5.animate.set_color(WHITE))

    def sc32d_dipole(self):
        h = head("Q32", "(c) Removing the dipole")
        cs = [(-5.2, 0.9, 2), (-2.6, -0.9, 1), (-4.0, -1.5, 1)]
        chs = VGroup(*[q(x, y, 1, 0.14 + 0.06 * s) for x, y, s in cs])
        labs = VGroup(N("+2", -5.2, 1.45, REDc, 22), N("+1", -2.6, -0.35, REDc, 22), N("+1", -4.0, -2.05, REDc, 22))
        cx = sum(x * s for x, y, s in cs) / 4
        cy = sum(y * s for x, y, s in cs) / 4
        px = ValueTracker(-1.6)
        py = ValueTracker(1.8)
        org = always_redraw(lambda: VGroup(vec((px.get_value() - 0.35, py.get_value()), (px.get_value() + 0.6, py.get_value()), GF, 3, 0.14),
                                          vec((px.get_value(), py.get_value() - 0.35), (px.get_value(), py.get_value() + 0.6), GF, 3, 0.14)))
        dp = always_redraw(lambda: vec((px.get_value(), py.get_value()),
                                       (px.get_value() + 0.6 * (cx - px.get_value()), py.get_value() + 0.6 * (cy - py.get_value())), GLD, 5, 0.18))
        cap = N("gold arrow: dipole moment about the green origin", -3.8, -3.0, GLD, 20, 6.4)
        e1 = E(r"\mathbf{p}'=\mathbf{p}-q\mathbf{R}=0", 3.3, 1.8, 38)
        e2 = E(r"\mathbf{R}=\frac{\mathbf{p}}{q}", 3.3, 0.2, 44, GLD)
        bx = box(e2)
        t = N("the centre of charge: one point, always exists when q is not zero", 3.3, -1.6, WHITE, 24)
        self.nar("First the dipole. Watch three positive charges and a movable origin, shown in green. The dipole moment about that origin points from it toward the weighted middle of the charges. Set the new dipole moment to zero. There is exactly one solution, R equals p over q. That point is the centre of charge, just like the centre of mass, and there the dipole disappears.",
                 [FadeIn(h), FadeIn(chs), FadeIn(labs)],
                 [FadeIn(org), FadeIn(dp), FadeIn(cap)],
                 cont(ApplyMethod(px.set_value, -5.8), 3.0),
                 FadeIn(e1),
                 [FadeIn(e2), Create(bx)],
                 [cont(ApplyMethod(px.set_value, cx), 3.0), cont(py.animate.set_value(cy), 3.0), FadeIn(t)])

    def sc32e_quad(self):
        h = head("Q32", "(c) Can all of Q' vanish?")
        e1 = E(r"\mathbf{R}=\frac{\mathbf{p}}{q}+\mathbf{s}:\qquad Q'=Q^{c}+q\,\big(3\,\mathbf{s}\mathbf{s}^{T}-s^2\mathbf{1}\big)", 0, 2.4, 34, w=12)
        t0 = E(r"Q^c:\ \text{quadrupole about the centre of charge}", 0, 1.55, 24, GREY_B, 10)
        t1 = pill("Q has 5 independent numbers", BC, 4.8).move_to(P2(-3.9, 0.6))
        t2 = pill("s offers only 3", EC, 3.2).move_to(P2(-3.9, -0.4))
        t3 = N("in general: impossible", -3.9, -1.3, GLD, 26, 5)
        e2 = E(r"Q'=0\iff Q^c=-qs^2\,{\rm diag}(-1,-1,2)\ \text{(axis along }\mathbf{s})", 2.6, 0.4, 28, w=7.6)
        e3 = E(r"\text{needs two equal eigenvalues, and odd one }\lambda\text{ with }\lambda/q\le0", 2.6, -0.8, 28, GF, 7.6)
        e4 = E(r"s^2=-\frac{\lambda}{2q}", 2.6, -2.1, 34, GLD)
        self.nar("Now the quadrupole. Measure the extra shift s from the centre of charge, where the dipole is already zero. The mixed terms drop out, and only the charge term remains. The tensor to be cancelled has five independent numbers, while the shift has three. So in general no origin exists. The exception is a tensor that looks exactly like a point charge displaced along one axis. It must have two equal eigenvalues, with the odd one of opposite sign to q. Then the shift along that axis follows.",
                 [FadeIn(h), FadeIn(e1), FadeIn(t0)],
                 ApplyMethod(e1.set_color, RHO),
                 ApplyMethod(e1.set_color, WHITE),
                 FadeIn(t1),
                 [FadeIn(t2), FadeIn(t3)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4))

    def sc32f_ring(self):
        h = head("Q32", "Check: a charged ring")
        c = (-4.2, -0.3)
        ring = Ellipse(width=3.4, height=1.0, color=REDc, stroke_width=7).move_to(P2(*c))
        ax = vec((c[0], c[1] - 1.8), (c[0], c[1] + 2.4), GREY_B, 2, 0.14)
        s = ValueTracker(0.0)
        org = always_redraw(lambda: dot(c[0], c[1] + 1.7 * s.get_value(), GF, 0.14))
        cap = N("green: origin moved up the axis by s", -4.2, -2.5, GF, 20, 5)
        g = Graph(0.6, -0.9, 5.6, 2.8, (0, 1.2), (-1.3, 2.0))
        axg = g.axes()
        czz = g.plot(lambda t: 2 * t * t - 1, 0, 1.2, BC)
        cxx = g.plot(lambda t: 0.5 - t * t, 0, 1.2, EC)
        mark = DashedLine(g.P(1 / np.sqrt(2), -1.2), g.P(1 / np.sqrt(2), 1.6), color=GLD)
        lz = N("Q'zz / qb²", 5.8, 1.9, BC, 22)
        lx = N("Q'xx / qb²", 5.9, -1.0, EC, 22)
        ls = N("s/b", 6.45, g.p(0, 0)[1] - 0.25, GREY_B, 20)
        lm = N("1/√2", g.p(1 / np.sqrt(2), 0)[0], -1.35, GLD, 22)
        e1 = E(r"Q^c_{zz}=-qb^2,\qquad s=\pm\frac{b}{\sqrt2}", 3.3, -2.3, 34, GLD)
        tk = take("the first nonzero moment is intrinsic; all higher ones depend on where you stand")
        self.nar("A ring of positive charge of radius b is exactly the special case. Its quadrupole about the centre is flattened, with a negative z z component. Now move the origin up the axis. These curves show the two diagonal components of the new quadrupole. Both cross zero together, at a height b over root two. So the ring has two such origins, one above and one below. The lesson is that only the first nonzero moment belongs to the charges alone.",
                 [FadeIn(h), Create(ring), Create(ax)],
                 [FadeIn(org), FadeIn(cap), Create(axg), FadeIn(ls)],
                 [cont(ApplyMethod(s.set_value, 1 / np.sqrt(2)), 3.0), FadeIn(e1)],
                 [Create(czz), Create(cxx), FadeIn(lz), FadeIn(lx)],
                 [Create(mark), FadeIn(lm)],
                 ApplyMethod(s.set_value, -1 / np.sqrt(2)),
                 FadeIn(tk))

    # ---------------- Q33 ----------------
    def blob33(self, c):
        f = lambda t: (c[0] + 1.3 * (1 + 0.14 * np.sin(3 * t) + 0.06 * np.cos(5 * t)) * np.cos(t),
                       c[1] + 1.0 * (1 + 0.14 * np.sin(3 * t) + 0.06 * np.cos(5 * t)) * np.sin(t))
        return curve(f, 0, TAU, RHO, 200).set_fill(RHO, 0.18)

    def sc33a_state(self):
        h = head("Q33", "Force and torque from the moments")
        c = (-3.6, -0.3)
        src = (-6.0, 2.2)
        blob = self.blob33(c)
        lines = VGroup()
        for x in np.linspace(-5.2, -1.8, 5):
            for y in (-1.0, -0.3, 0.4):
                d = np.array([x - src[0], y - src[1]])
                r = np.linalg.norm(d)
                u = d / r * min(0.7, 2.2 / r ** 1.3)
                lines.add(vec((x - u[0] / 2, y - u[1] / 2), (x + u[0] / 2, y + u[1] / 2), EC, 3, 0.11))
        sq = q(src[0], src[1], 1, 0.25)
        cap = N("localized charge in a slowly varying outside field", -3.6, -2.9, GREY_B, 20, 6.4)
        t1 = N("force, up to the quadrupole term", 3.3, 2.0, WHITE, 24)
        t2 = N("one component of the torque, same order", 3.3, 0.8, WHITE, 24)
        t3 = N("how is the force related to the energy expansion?", 3.3, -0.4, WHITE, 24)
        e1 = E(r"\mathbf{F}=\int\rho\,\mathbf{E}\,d^3x,\qquad\mathbf{N}=\int\rho\,\mathbf{x}\times\mathbf{E}\,d^3x", 3.3, -2.0, 32)
        self.nar("A small blob of charge sits in the field of distant sources, which changes gently across it. We want the total force, keeping terms up to the quadrupole. Then one component of the torque to the same order. Finally we explain how the force is connected with the energy expansion. Everything starts from two exact integrals over the blob.",
                 [FadeIn(h), FadeIn(blob), FadeIn(sq), Create(lines), FadeIn(cap)],
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(t3),
                 FadeIn(e1))

    def sc33b_taylor(self):
        h = head("Q33", "Expand the field about one point")
        g = Graph(-6.5, -1.6, 5.4, 3.6, (-2, 2), (0, 2.6))
        f = lambda x: 4.0 / (x - 3.2) ** 2 + 0.3
        f0, f1, f2 = f(0), 8.0 / 3.2 ** 3, 24.0 / 3.2 ** 4
        ax = g.axes(False)
        exact = g.plot(f, -2, 1.6, EC)
        l0 = g.plot(lambda x: f0, -2, 1.6, GREY_B, w=3)
        l1 = g.plot(lambda x: f0 + f1 * x, -2, 1.6, GF, w=3)
        l2 = g.plot(lambda x: f0 + f1 * x + 0.5 * f2 * x * x, -1.6, 1.6, GLD, w=3)
        band = Rectangle(width=g.p(0.6, 0)[0] - g.p(-0.6, 0)[0], height=3.6, stroke_width=0).set_fill(RHO, 0.15).move_to(g.P(0, 1.3))
        cap = N("one field component across the blob (shaded)", -3.8, -2.4, GREY_B, 20, 6)
        e1 = E(r"E_i(\mathbf{x})=E_i+x_j\,\partial_jE_i+\tfrac12x_jx_k\,\partial_j\partial_kE_i+\dots", 3.0, 2.2, 32, w=7.0)
        e2 = E(r"F_i=qE_i+p_j\,\partial_jE_i+\tfrac12S_{jk}\,\partial_j\partial_kE_i", 3.0, 0.6, 32, GLD, 7.0)
        e3 = E(r"S_{jk}=\int x_jx_k\,\rho\,d^3x=\tfrac13\big(Q_{jk}+\delta_{jk}\,{\rm tr}\,S\big)", 3.0, -1.0, 30, w=7.0)
        t = N("field and derivatives taken at the origin; repeated indices are summed", 3.0, -2.4, GREY_B, 20, 6.6)
        self.nar("Because the field varies slowly, a Taylor series about a point inside the blob converges quickly. The constant term is the flat line. Adding the slope gives the tilted line, and adding the curvature follows the curve across the shaded blob. Multiply by the density and integrate, and each term meets one moment of the charge. The zeroth meets q, the first meets p. The second meets the second moment S. S is one third of the quadrupole tensor plus a pure trace.",
                 [FadeIn(h), Create(ax), FadeIn(band), Create(exact), FadeIn(cap)],
                 Create(l0),
                 [Create(l1), Create(l2), FadeIn(e1)],
                 FadeIn(e2),
                 [ApplyMethod(e2.set_color, WHITE), FadeIn(t)],
                 ApplyMethod(e2.set_color, GLD),
                 FadeIn(e3))

    def sc33c_force(self):
        h = head("Q33", "Force: two facts about an outside field")
        f1 = pill("curl E = 0", EC, 3.4).move_to(P2(-3.6, 2.3))
        f2 = pill("no sources here: div E = 0", GF, 5.4).move_to(P2(2.4, 2.3))
        e1 = E(r"\partial_jE_i=\partial_iE_j\;\Rightarrow\;p_j\partial_jE_i=\partial_i(\mathbf{p}\cdot\mathbf{E})", 0, 1.1, 34, w=11)
        e2 = E(r"\partial_j\partial_kE_i=\partial_i\,\partial_jE_k,\qquad\partial_j\partial_jE_i=\partial_i(\nabla\cdot\mathbf{E})=0", 0, -0.1, 34, w=11)
        e3 = E(r"\tfrac12S_{jk}\partial_j\partial_kE_i=\tfrac16Q_{jk}\,\partial_i\partial_jE_k", 0, -1.3, 34, w=11)
        e4 = E(r"\mathbf{F}=q\mathbf{E}(0)+\big\{\nabla[\mathbf{p}\cdot\mathbf{E}]\big\}_0+\Big\{\nabla\Big[\tfrac16\sum_{jk}Q_{jk}\frac{\partial E_j}{\partial x_k}\Big]\Big\}_0", 0, -2.7, 36, GLD, 12)
        bx = box(e4)
        self.nar("Two properties of the outside field do the work. Its curl vanishes, and because its sources are elsewhere, its divergence vanishes too. Zero curl lets us swap indices, so the dipole term becomes the gradient of p dot E. The same swap in the second order term pulls the derivative with index i to the front. The trace part of S then multiplies the Laplacian of E, which is zero. What is left involves only the quadrupole tensor. So the force is a sum of three terms, each a moment times derivatives of the field.",
                 [FadeIn(h), FadeIn(f1)],
                 FadeIn(f2),
                 FadeIn(e1),
                 FadeIn(e2),
                 e2.animate.set_color(GF),
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)])

    def sc33d_energy(self):
        h = head("Q33", "Where the energy comes in")
        c = ValueTracker(-5.2)
        blob = always_redraw(lambda: self.blob33((c.get_value(), 0.2)).scale(0.6))
        g = Graph(-6.5, -3.0, 5.6, 1.8, (-5.6, -1.6), (0, 1))
        W = lambda x: 0.95 - 0.8 / ((x + 6.4) ** 1.2)
        ax = g.axes(False)
        cv = g.plot(W, -5.6, -1.6, PHI)
        pt = always_redraw(lambda: dot(*g.p(c.get_value(), W(c.get_value())), GLD, 0.11))
        lw = N("energy W against position of the blob", -3.7, -3.5, PHI, 20, 6)
        e1 = E(r"W=q\Phi(0)-\mathbf{p}\cdot\mathbf{E}(0)-\tfrac16\textstyle\sum Q_{jk}\,\partial_kE_j(0)", 3.1, 2.3, 30)
        t1 = N("this is one number, with nothing left to differentiate", 3.1, 1.3, BC, 22)
        e2 = E(r"W(\mathbf{x})=q\Phi(\mathbf{x})-\mathbf{p}\cdot\mathbf{E}(\mathbf{x})-\tfrac16\textstyle\sum Q_{jk}\,\partial_kE_j(\mathbf{x})", 3.1, -0.1, 30, PHI)
        e3 = E(r"\mathbf{F}=-\nabla W(\mathbf{x})\Big|_{0}", 3.1, -1.7, 40, GLD)
        t2 = N("moments held fixed: the blob is moved rigidly", 3.1, -2.9, GREY_B, 22)
        bx = box(e3)
        self.nar("The energy expansion looks similar, but with the field evaluated at the origin it is just one number. A number cannot be differentiated. Instead, imagine carrying the blob rigidly to a nearby point x. Its moments are unchanged, and the field is now sampled at x, giving an energy function W of x. The force is minus the gradient of that function at the starting point. The minus sign turns minus p dot E back into plus the gradient of p dot E.",
                 [FadeIn(h), FadeIn(e1), FadeIn(blob)],
                 FadeIn(t1),
                 [Create(ax), Create(cv), FadeIn(pt), FadeIn(lw), cont(ApplyMethod(c.set_value, -3.0), 3.0)],
                 [FadeIn(e2), FadeIn(t2), cont(ApplyMethod(c.set_value, -4.2), 2.5)],
                 [FadeIn(e3), Create(bx)],
                 e2.animate.set_color(WHITE))

    def sc33e_torque(self):
        h = head("Q33", "Torque, first component")
        c = (-4.6, 0.1)
        blob = self.blob33(c)
        pv = vec((c[0] - 0.7, c[1] - 0.4), (c[0] + 0.6, c[1] + 0.5), WHITE, 5)
        ev = vec((-6.4, -1.9), (-3.4, -1.9), EC, 5)
        lp = N("p", c[0] + 0.85, c[1] + 0.65, WHITE, 26)
        le = N("E(0)", -3.0, -1.9, EC, 24)
        arc = CurvedArrow(P2(-5.6, 1.6), P2(-3.6, 1.6), angle=-1.4, color=GLD, stroke_width=4)
        e1 = E(r"N_1=\int\rho\,(x_2E_3-x_3E_2)\,d^3x", 2.6, 2.4, 32, w=7.6)
        e2 = E(r"N_1=p_2E_3-p_3E_2+S_{2k}\,\partial_kE_3-S_{3k}\,\partial_kE_2", 2.6, 1.1, 30, w=7.6)
        e3 = E(r"=(\mathbf{p}\times\mathbf{E})_1+\partial_3(S_{2k}E_k)-\partial_2(S_{3k}E_k)", 2.6, -0.1, 30, w=7.6)
        e4 = E(r"\text{trace part: }\tfrac13{\rm tr}\,S\,(\partial_3E_2-\partial_2E_3)=0", 2.6, -1.3, 28, GREY_B, 7.6)
        e5 = E(r"N_1=[\mathbf{p}\times\mathbf{E}]_1+\frac13\Big[\partial_3\big(\textstyle\sum_jQ_{2j}E_j\big)-\partial_2\big(\sum_jQ_{3j}E_j\big)\Big]_0", 1.0, -2.8, 32, GLD, 11.5)
        bx = box(e5)
        self.nar("Now the first component of the torque. Insert the same series, this time one order lower, because the lever arm already supplies one power of x. The first terms are simply p cross E, which twists the dipole into line with the field. For the next terms use zero curl once more, swapping the two indices. Replace S by the quadrupole tensor plus its trace. The trace part cancels, again because the curl vanishes. The result is p cross E plus one third of a quadrupole term.",
                 [FadeIn(h), FadeIn(blob), FadeIn(e1)],
                 FadeIn(e2),
                 [Create(pv), Create(ev), FadeIn(lp), FadeIn(le), Create(arc)],
                 FadeIn(e3),
                 e3.animate.set_color(GF),
                 FadeIn(e4),
                 [FadeIn(e5), Create(bx)])

    def sc33f_check(self):
        h = head("Q33", "A numerical check")
        rng = np.random.default_rng(0)
        pts = rng.normal(size=(6, 3))
        w = rng.normal(size=6)
        S = [(np.array([3, 1, 2.0]), 2.0), (np.array([-2, 4, -1.0]), -1.5)]
        Ef = lambda x: sum(c * (x - s) / np.linalg.norm(x - s) ** 3 for s, c in S)
        d = 1e-4
        I = np.eye(3)
        dE = lambda x: np.array([(Ef(x + d * I[k]) - Ef(x - d * I[k])) / (2 * d) for k in range(3)])
        data = []
        for eps in (0.2, 0.1, 0.05, 0.025):
            X_ = eps * pts
            exact = sum(c * Ef(x) for x, c in zip(X_, w))
            p = w @ X_
            Q = 3 * np.einsum('i,ij,ik->jk', w, X_, X_) - np.einsum('i,i->', w, (X_ * X_).sum(1)) * I
            Wf = lambda x: p @ Ef(x) + (Q * dE(x)).sum() / 6
            approx = w.sum() * Ef(0 * I[0]) + np.array([(Wf(1e-2 * I[i]) - Wf(-1e-2 * I[i])) / 2e-2 for i in range(3)])
            data.append((eps, np.linalg.norm(exact - approx)))
        lx = [np.log10(e) for e, _ in data]
        ly = [np.log10(v) for _, v in data]
        g = Graph(-6.0, -2.3, 4.8, 4.3, (min(lx) - 0.15, max(lx) + 0.15), (min(ly) - 0.3, max(ly) + 0.3))
        ax = g.axes(False)
        dots = VGroup(*[dot(*g.p(a, b), GLD, 0.11) for a, b in zip(lx, ly)])
        line = path([g.p(lx[0], ly[0]), g.p(lx[-1], ly[0] + 3 * (lx[-1] - lx[0]))], EC, 3)
        xl = N("log of blob size", -3.6, -2.75, GREY_B, 20)
        yl = N("log of force error", -5.0, 2.4, GREY_B, 20)
        ll = N("line of slope 3", -2.4, -1.4, EC, 20)
        e1 = E(r"\text{error}=|\mathbf{F}_{\rm exact}-\mathbf{F}_{\rm series}|\propto({\rm size})^3", 3.2, 1.4, 30)
        t = N("six random charges, two distant sources (illustrative)", 3.2, 0.0, GREY_B, 22)
        t2 = N("uniform field: F = qE and N = p × E, as they must", 3.2, -1.4, WHITE, 24)
        tk = take("force and torque read the field's derivatives, one order per multipole")
        self.nar("As a test, take six charges with randomly chosen strengths and positions, in the field of two distant charges. Compute the exact force by adding Coulomb forces, and compare it with our three terms. Then shrink the blob. The dots are the computed differences. They fall on a line of slope three, the size of the first term we dropped. In a uniform field all the derivatives vanish, leaving q E and p cross E.",
                 [FadeIn(h), FadeIn(t), Create(ax), FadeIn(xl), FadeIn(yl)],
                 FadeIn(e1),
                 e1.animate.set_color(GF),
                 FadeIn(dots),
                 [Create(line), FadeIn(ll)],
                 [FadeIn(t2), FadeIn(tk)])

    def sc99_end(self):
        self.end_card("Q07", "Practice problems: electric polarization")
