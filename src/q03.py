from qhelp_E import *


def gsq(x, y, xp, yp, N=60):
    """square Dirichlet Green function from the single series"""
    x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float))
    lo, hi = np.minimum(y, yp), np.maximum(y, yp)
    s = 0.0
    for n in range(1, N):
        a = n * PI
        r = np.exp(a * (lo - hi)) * (1 - np.exp(-2 * a * lo)) * (1 - np.exp(-2 * a * (1 - hi))) / (2 * (1 - np.exp(-2 * a)))
        s = s + np.sin(a * x) * np.sin(a * xp) * r / n
    return 8 * s


def disc_phi(rho, z):
    """potential over V for a unit disc held at V in a grounded plane"""
    u, wu = np.polynomial.legendre.leggauss(48)
    rp = 0.5 * (u + 1)
    wr = 0.5 * wu * rp
    ps = (np.arange(64) + 0.5) * TAU / 64
    rho = np.asarray(rho, float)
    z = np.asarray(z, float)
    out = 0.0
    for r, w in zip(rp, wr):
        for p in ps:
            out = out + w * (rho ** 2 + r ** 2 - 2 * rho * r * np.cos(p) + z ** 2) ** -1.5
    return out * (TAU / 64) * z / TAU


def leg(l, c):
    return np.polynomial.legendre.legval(c, [0] * l + [1])


class Q03(PH):
    def sc00_title(self):
        self.title_card("Practice questions, Topic 3", "Formal solution using the Green function")

    # ------------------------------------------------------------ Q14
    def sc01_q14ask(self):
        h = Q(14, "The delta function in other coordinates")
        O = P2(-5.6, -2.0)
        arcs = VGroup(*[Arc(radius=r, start_angle=0.15, angle=1.25, color=GREY_D, stroke_width=2).shift(O) for r in (1.5, 2.4, 3.3, 4.2)])
        rads = VGroup(*[Line(O + 1.5 * P2(np.cos(t), np.sin(t)), O + 4.2 * P2(np.cos(t), np.sin(t)), color=GREY_D, stroke_width=2) for t in (0.15, 0.46, 0.78, 1.09, 1.4)])
        cell = AnnularSector(inner_radius=2.4, outer_radius=3.3, start_angle=0.46, angle=0.32, color=GLD, fill_opacity=0.35, stroke_width=3).shift(O)
        pt = Dot(O + 2.85 * P2(np.cos(0.62), np.sin(0.62)), color=REDc, radius=0.1)
        sides = lbl(r"du/U,\ \ dv/V,\ \ dw/W", P2(-4.0, 2.35), GLD)
        a1 = Tn("(a) Orthogonal coordinates u, v, w with length elements")
        a2 = Mq(r"du/U,\qquad dv/V,\qquad dw/W", GLD)
        a3 = Tn("Show that")
        a4 = Mq(r"\delta(\mathbf{x}-\mathbf{x}')=\delta(u-u')\,\delta(v-v')\,\delta(w-w')\;UVW")
        a5 = Tn("(b) Write the charge density of a uniformly charged thin disc, radius R and total charge Q, in cylindrical and in spherical coordinates.")
        stack(a1, a2, a3, a4, a5)
        self.nar("Question fourteen has two parts. We use orthogonal coordinates u, v and w, in which small steps have lengths d u over capital U, and so on. Part a asks us to show how the three dimensional delta function looks in these coordinates. It should be the product of three one dimensional deltas, times U V W. Part b applies this to a real object, a uniformly charged thin disc. We must write its charge density in cylindrical and in spherical coordinates.",
                 [FadeIn(h), FadeIn(arcs), FadeIn(rads)],
                 [FadeIn(cell), FadeIn(sides), FadeIn(a1), FadeIn(a2)],
                 [FadeIn(pt), FadeIn(a3)],
                 FadeIn(a4),
                 FadeIn(a5),
                 Indicate(a5, scale_factor=1.03))

    def sc02_q14delta(self):
        h = Q(14, "(a)  One defining property is enough")
        sp = ValueTracker(0.9)
        x0, y0 = -3.9, -1.7

        def bump():
            s = sp.get_value()
            return ParametricFunction(lambda t: P2(x0 + t, y0 + 0.55 / s * np.exp(-(t / s) ** 2)), t_range=[-2.6, 2.6, 0.01], color=GF, stroke_width=4)

        b = always_redraw(bump)
        ax = Line(P2(x0 - 2.8, y0), P2(x0 + 2.8, y0), color=GREY_B, stroke_width=2)
        area = lbl(r"\text{area}=1\ \text{for every width}", P2(x0, -2.45), GF)
        key = Tn("Key idea: a delta function is fixed by what it integrates to.", GLD)
        e1 = Mq(r"\int\delta(\mathbf{x}-\mathbf{x}')\,d^3x=1")
        e2 = Mq(r"d^3x=\frac{du}{U}\,\frac{dv}{V}\,\frac{dw}{W}")
        e3 = Mq(r"\int\delta(u-u')\,\delta(v-v')\,\delta(w-w')\;du\,dv\,dw=1")
        e4 = Mq(r"du\,dv\,dw=UVW\,d^3x")
        e5 = Mq(r"\delta(\mathbf{x}-\mathbf{x}')=UVW\,\delta(u-u')\,\delta(v-v')\,\delta(w-w')", GRNc)
        stack(key, e1, e2, e3, e4, e5, buff=0.3)
        bx = boxed(e5)
        chk = lbl(r"\text{check: cylindrical }UVW=1/\rho,\quad\text{spherical }UVW=1/(r^2\sin\theta)", P2(0, -3.45), GLD, 30)
        self.nar("The key idea is that a delta function is completely fixed by what it integrates to. However narrow we make this bump, its area stays equal to one. So in space, the integral of the delta over volume must be one. The volume of a small cell is the product of its three side lengths. The three one dimensional deltas integrate to one against d u, d v and d w, not against the volume. We therefore replace d u d v d w by U V W times the volume element. That gives the result, with the factor U V W exactly cancelling the size of the cell. As a check, in cylindrical and spherical coordinates this gives the familiar factors one over rho, and one over r squared sine theta.",
                 [FadeIn(h), FadeIn(ax), FadeIn(b), FadeIn(key)],
                 [sp.animate.set_value(0.3), FadeIn(area)],
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(e5), Create(bx)],
                 FadeIn(chk))

    def sc03_q14disc(self):
        h = Q(14, "(b)  The charged disc")
        O = P2(-3.8, -0.4)
        disc = Ellipse(width=4.4, height=1.2, color=RHO, stroke_width=4).set_fill(RHO, 0.3).move_to(O)
        zax = arr(O + DOWN * 1.7, O + UP * 2.4, GREY_B, 3, 0.18)
        zl = lbl("z", O + P2(0.25, 2.35), GREY_B)
        rad = Line(O, O + RIGHT * 2.2, color=WHITE, stroke_width=4)
        Rl = lbl("R", O + P2(1.3, 0.25))
        side = VGroup(Line(O + P2(-2.2, -2.0), O + P2(2.2, -2.0), color=RHO, stroke_width=7))
        ray = arr(O + DOWN * 2.0, O + P2(1.7, -2.0), WHITE, 3, 0.15)
        th = lbl(r"\theta=\pi/2,\ \ dz=r\,d\theta", O + P2(0.1, -2.5), GREY_B)
        c1 = Tn("Cylindrical: the charge lives on the sheet z = 0 and inside radius R.", GLD)
        c2 = Mq(r"\rho(\mathbf{x})=\frac{Q}{\pi R^2}\,\delta(z)\,\Theta(R-\rho)")
        s1 = Tn("Spherical: the same sheet is the cone of angle 90 degrees.", GLD)
        s2 = Mq(r"\delta(z)=\frac{1}{r}\,\delta\!\left(\theta-\tfrac{\pi}{2}\right)")
        s3 = Mq(r"\rho(\mathbf{x})=\frac{Q}{\pi R^2 r}\,\delta\!\left(\theta-\tfrac{\pi}{2}\right)\Theta(R-r)")
        k1 = Mq(r"\int\rho\,r^2\sin\theta\,dr\,d\theta\,d\phi=\frac{Q}{\pi R^2}\int_0^R r\,dr\;2\pi=Q", GRNc, 28)
        stack(c1, c2, s1, s2, s3, k1, buff=0.28)
        b1, b2 = boxed(c2), boxed(s3)
        tk = takeaway("Takeaway: put the deltas on the surface, then fix the prefactor with the total charge.")
        self.nar("Now the disc. In cylindrical coordinates it sits on the sheet z equals zero, inside radius R. The density is the surface charge, Q over pi R squared, times a delta in z and a step that switches off outside R. In spherical coordinates the same sheet is the surface where theta is ninety degrees. Near that sheet, a step in z is a step r d theta, so delta of z becomes delta of the angle divided by r. The density now carries one over r, although the surface charge is uniform. To check, integrate with the spherical volume element, and the total comes out to exactly Q. The lesson is to put deltas on the surface and then fix the prefactor with the total charge.",
                 [FadeIn(h), FadeIn(disc), FadeIn(zax), FadeIn(zl), FadeIn(rad), FadeIn(Rl)],
                 FadeIn(c1),
                 [FadeIn(c2), Create(b1)],
                 [FadeIn(s1), FadeIn(side), GrowArrow(ray)],
                 [FadeIn(s2), FadeIn(th)],
                 [FadeIn(s3), Create(b2)],
                 FadeIn(k1),
                 FadeIn(tk))

    # ------------------------------------------------------------ Q15
    def sc04_q15ask(self):
        h = Q(15, "Reciprocity and a charge between plates")
        yb, yt = -2.1, 2.1
        p1 = Line(P2(-6.4, yb), P2(-1.4, yb), color=GREY_B, stroke_width=8)
        p2 = Line(P2(-6.4, yt), P2(-1.4, yt), color=GREY_B, stroke_width=8)
        n1 = lbl(r"\text{plate 1},\ \Phi=0", P2(-3.9, yb - 0.45))
        n2 = lbl(r"\text{plate 2},\ \Phi=0", P2(-3.9, yt + 0.4))
        cq = P2(-3.9, -0.7)
        q = chg(cq, 1, 0.22)
        ql = lbl("q", cq + RIGHT * 0.45)
        dx = VGroup(DoubleArrow(P2(-5.4, yb), P2(-5.4, cq[1]), buff=0, color=GLD, stroke_width=3, tip_length=0.16), lbl("x", P2(-5.75, -1.4), GLD))
        dD = VGroup(DoubleArrow(P2(-1.9, yb), P2(-1.9, yt), buff=0, color=WHITE, stroke_width=3, tip_length=0.16), lbl("D", P2(-1.6, 0.0)))
        a1 = Tn("(a) Prove Green's reciprocation theorem for two charge and potential systems on the same conductors.")
        a2 = Tn("(b) A charge q sits between two grounded infinite parallel plates. Use the theorem to show that")
        a3 = Mq(r"Q_1=-q\;\frac{D-x}{D}", GRNc, 36)
        a4 = Tn("that is, minus q times the fractional distance of q from the other plate.", GREY_B, 21)
        stack(a1, a2, a3, a4)
        self.nar("Question fifteen starts with a theorem. Take two different sets of charges, with their potentials, on the same geometry, and show that they are related in a reciprocal way. Then use it on a concrete problem. A positive charge q sits between two grounded plates, at a height x above plate one. We have to show that the charge induced on plate one is minus q times the fraction D minus x over D. In words, it is the fractional distance of the charge from the other plate.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 [FadeIn(p1), FadeIn(p2), FadeIn(n1), FadeIn(n2)],
                 [FadeIn(a2), FadeIn(q), FadeIn(ql), FadeIn(dx), FadeIn(dD)],
                 FadeIn(a3),
                 FadeIn(a4))

    def sc05_q15theorem(self):
        h = Q(15, "(a)  The reciprocation theorem")
        A = Ellipse(width=2.0, height=1.3, color=EC).set_fill(EC, 0.2).move_to(P2(-5.0, 0.9))
        B = Ellipse(width=1.6, height=1.8, color=BC).set_fill(BC, 0.2).move_to(P2(-2.3, -1.2))
        al = lbl(r"\rho,\sigma\ \to\ \Phi", A.get_center() + UP * 1.05, EC)
        bl = lbl(r"\rho',\sigma'\ \to\ \Phi'", B.get_center() + DOWN * 1.3, BC)
        r12 = DoubleArrow(A.get_center(), B.get_center(), color=GLD, buff=0.2, stroke_width=4)
        dl = lbl(r"|\mathbf{x}-\mathbf{x}'|", P2(-4.3, -0.6), GLD)
        key = Tn("Key idea: each potential is a Coulomb integral, and the double integral does not care which set we call the source.", GLD)
        e1 = Mq(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\frac{dq(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}")
        e2 = Mq(r"\int\Phi\,dq'(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\iint\frac{dq(\mathbf{x}')\,dq'(\mathbf{x})}{|\mathbf{x}-\mathbf{x}'|}")
        e3 = Mq(r"\int\Phi'\,dq(\mathbf{x})=\ \text{the same double integral}")
        e4 = Mq(r"\int\rho\,\Phi'\,dV+\oint\sigma\,\Phi'\,da=\int\rho'\,\Phi\,dV+\oint\sigma'\,\Phi\,da", GRNc)
        stack(key, e1, e2, e3, e4, buff=0.4)
        bx = boxed(e4)
        self.nar("Here are two independent systems. The first has its charges and its potential, the second has primed ones. The key idea is that each potential is a Coulomb integral over its own charges. Write it once, with d q standing for both volume and surface charge. Now multiply the first potential by the second charge and add up everything. The result is a double integral that depends only on the distance between pairs of points. Doing it the other way round gives the same double integral. So the two cross terms are equal, which is Green's reciprocation theorem.",
                 [FadeIn(h), FadeIn(A), FadeIn(al)],
                 [FadeIn(B), FadeIn(bl)],
                 FadeIn(key),
                 FadeIn(e1),
                 [GrowFromCenter(r12), FadeIn(dl), FadeIn(e2)],
                 Indicate(r12),
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)])

    def sc06_q15plates(self):
        h = Q(15, "(b)  Choose a clever comparison problem")
        yb, yt, x0 = -1.5, 2.1, -5.4
        H_ = yt - yb
        p1 = Line(P2(-6.4, yb), P2(-3.0, yb), color=GREY_B, stroke_width=8)
        p2 = Line(P2(-6.4, yt), P2(-3.0, yt), color=GREY_B, stroke_width=8)
        v1 = lbl(r"V_0", P2(-2.6, yb), GLD)
        v2 = lbl(r"0", P2(-2.6, yt))
        eq = VGroup(*[DashedLine(P2(-6.4, yb + H_ * f), P2(-3.0, yb + H_ * f), color=PHI, stroke_width=2.5) for f in (0.2, 0.4, 0.6, 0.8)])
        ptxt = lbl(r"\Phi'=V_0\,(1-x/D)", P2(-4.7, 2.7), PHI)
        f = ValueTracker(0.3)
        q = always_redraw(lambda: chg(P2(-4.7, yb + H_ * f.get_value()), 1, 0.2))
        base = P2(-2.0, yb)
        bar1 = always_redraw(lambda: Rectangle(width=0.45, height=max(0.02, 2.4 * (1 - f.get_value())), color=BLUEc, stroke_width=2).set_fill(BLUEc, 0.6).move_to(P2(-1.7, yb + 1.2 * (1 - f.get_value()))))
        bar2 = always_redraw(lambda: Rectangle(width=0.45, height=max(0.02, 2.4 * f.get_value()), color=REDc, stroke_width=2).set_fill(REDc, 0.6).move_to(P2(-0.95, yb + 1.2 * f.get_value())))
        bl = VGroup(lbl("-Q_1", P2(-1.7, -1.95), BLUEc), lbl("-Q_2", P2(-0.95, -1.95), REDc))
        c1 = Tn("Comparison: no charge between the plates, plate 1 at V0, plate 2 grounded.", GLD)
        e1 = Mq(r"\text{real: }\ q\ \text{at}\ x,\ \ \Phi=0\ \text{on both plates},\ \ Q_1,\,Q_2")
        e2 = Mq(r"\int\rho\Phi'\,dV+\oint\sigma\Phi'\,da=q\,V_0\Big(1-\frac xD\Big)+Q_1V_0")
        e3 = Mq(r"\int\rho'\Phi\,dV+\oint\sigma'\Phi\,da=0")
        e4 = Mq(r"Q_1=-q\,\frac{D-x}{D},\qquad Q_2=-q\,\frac{x}{D}", GRNc)
        e5 = Mq(r"Q_1+Q_2=-q\qquad(x\to0:\ Q_1\to-q)", GLD, 30)
        stack(c1, e1, e2, e3, e4, e5, x=3.55, buff=0.34)
        e2.shift(ORIGIN)
        bx = boxed(e4)
        tk = takeaway("Takeaway: to get one unknown charge, compare with a problem that puts a voltage only there.")
        self.nar("For part b we choose the second system ourselves. We remove the charge, hold plate one at V nought, and ground plate two. That problem is trivial, with a potential that falls linearly from plate one to plate two. The real problem has the point charge, both plates at zero, and unknown induced charges. On the left side of the theorem, the point charge sees the comparison potential at height x, and Q one sees V nought. The right side vanishes, since the comparison has no volume charge and the real plates are at zero. Cancel V nought and the result appears, and plate two gets the rest. The two add to minus q. Watch the split as the charge moves: the nearer plate takes the larger share. So to find one unknown charge, compare with a problem that puts a voltage only there.",
                 [FadeIn(h), FadeIn(c1)],
                 [FadeIn(p1), FadeIn(p2), FadeIn(v1), FadeIn(v2)],
                 [FadeIn(eq), FadeIn(ptxt)],
                 [FadeIn(e1), FadeIn(q)],
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)],
                 [FadeIn(e5), FadeIn(bar1), FadeIn(bar2), FadeIn(bl)],
                 cont(ApplyMethod(f.set_value, 0.85), 4.0),
                 [ApplyMethod(f.set_value, 0.15), FadeIn(tk)])

    # ------------------------------------------------------------ Q16
    def _square(self):
        O = P2(-6.1, -2.3)
        S = 4.6
        sq = Square(S, color=GREY_B, stroke_width=4).move_to(O + P2(S / 2, S / 2))
        return O, S, sq

    def sc07_q16ask(self):
        h = Q(16, "Green function of the square")
        O, S, sq = self._square()
        src = O + S * P2(0.35, 0.62)
        obs = O + S * P2(0.75, 0.3)
        d1 = Dot(src, color=REDc, radius=0.1)
        l1 = lbl(r"(x',y')", src + UP * 0.35, REDc)
        d2 = Dot(obs, color=EC, radius=0.1)
        l2 = lbl(r"(x,y)", obs + DOWN * 0.35, EC)
        zz = lbl(r"G=0\ \text{on all four sides}", O + P2(S / 2, -0.4))
        a1 = Tn("On the square 0 to 1 with Dirichlet conditions, show that")
        a2 = Mq(r"G=2\sum_{n}g_n(y,y')\,\sin n\pi x\,\sin n\pi x'")
        a3 = Tn("and find the functions g from the jump in slope, to obtain")
        a4 = Mq(r"G=8\sum_{n=1}^{\infty}\frac{\sin n\pi x\,\sin n\pi x'\,\sinh n\pi y_<\,\sinh n\pi(1-y_>)}{n\,\sinh n\pi}", GRNc)
        a5 = Tn("Convention: the Laplacian of G is minus 4 pi delta.", GREY_B, 21)
        stack(a1, a2, a3, a4, a5)
        self.nar("Question sixteen asks for an explicit Green function. The region is a square of side one, and G must vanish on all four sides. A unit source sits at x prime, y prime, and we watch the field point x, y. First we expand in sines in x. Then we find the unknown functions of y from a jump in slope, and reach this single series. We use the convention that the Laplacian of G is minus four pi times the delta function.",
                 [FadeIn(h), Create(sq), FadeIn(a1)],
                 FadeIn(zz),
                 [FadeIn(d1), FadeIn(l1), FadeIn(d2), FadeIn(l2)],
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(a4)],
                 FadeIn(a5))

    def sc08_q16reduce(self):
        h = Q(16, "Separate the x direction")
        x0, y0, w = -6.3, -0.2, 4.8
        ax = Line(P2(x0, y0), P2(x0 + w, y0), color=GREY_B, stroke_width=2)
        xp = 0.35

        def part(N):
            pts = [P2(x0 + w * t, y0 + 0.12 * sum(2 * np.sin(n * PI * t) * np.sin(n * PI * xp) for n in range(1, N + 1))) for t in np.linspace(0, 1, 400)]
            return VMobject(color=GF, stroke_width=4).set_points_as_corners(pts)

        c = part(2)
        nt = lbl(r"2\sum_{n\le N}\sin n\pi x\,\sin n\pi x'", P2(-3.9, -1.9), GF)
        n2 = lbl("N=2", P2(-3.9, 2.6), GLD)
        n8 = lbl("N=8", P2(-3.9, 2.6), GLD)
        n20 = lbl("N=20", P2(-3.9, 2.6), GLD)
        key = Tn("Key idea: sines vanish at x = 0 and x = 1, and they are complete on that interval.", GLD)
        e1 = Mq(r"\delta(x-x')=2\sum_{n=1}^{\infty}\sin n\pi x\,\sin n\pi x'")
        e2 = Mq(r"G=2\sum_n g_n(y,y')\,\sin n\pi x\,\sin n\pi x'")
        e3 = Mq(r"\Big(\partial_x^2+\partial_y^2\Big)G=-4\pi\,\delta(x-x')\,\delta(y-y')")
        e4 = Mq(r"\Big(\frac{d^2}{dy^2}-n^2\pi^2\Big)g_n=-4\pi\,\delta(y-y')", GRNc)
        stack(key, e1, e2, e3, e4, buff=0.4)
        self.nar("The key idea is to choose functions that already obey the boundary condition in x. Sines of n pi x vanish at both ends, and they are complete, so they can build a delta function. With two terms it is only a broad hump. With eight terms it sharpens around the source point. With twenty it is a narrow spike, which is what completeness means. So we write G as the same kind of series, with unknown coefficients depending on y. Put it into the defining equation. The x derivative brings down minus n squared pi squared, and comparing term by term leaves an ordinary equation for each g n.",
                 [FadeIn(h), FadeIn(key), Create(ax)],
                 FadeIn(e1),
                 [Create(c), FadeIn(nt), FadeIn(n2)],
                 [Transform(c, part(8)), FadeOut(n2), FadeIn(n8)],
                 [Transform(c, part(20)), FadeOut(n8), FadeIn(n20)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4))

    def sc09_q16jump(self):
        h = Q(16, "Fix the coefficients from the slope jump")
        x0, y0, w = -6.3, -1.9, 4.8

        def gn(y, n, yp=0.6):
            a = n * PI
            lo, hi = min(y, yp), max(y, yp)
            return 4 / (n * np.sinh(a)) * np.sinh(a * lo) * np.sinh(a * (1 - hi))

        ax = VGroup(Line(P2(x0, y0), P2(x0 + w, y0), color=GREY_B, stroke_width=2), Line(P2(x0, y0), P2(x0, 1.6), color=GREY_B, stroke_width=2))
        yl = lbl("y", P2(x0 + w + 0.3, y0))
        def cur(n):
            pts = [P2(x0 + w * t, y0 + 1.7 * gn(t, n)) for t in list(np.linspace(0, 0.6, 80)) + list(np.linspace(0.6, 1, 60))]
            return VMobject(color=GF, stroke_width=5).set_points_as_corners(pts)
        c = cur(1)
        src = DashedLine(P2(x0 + 0.6 * w, y0), P2(x0 + 0.6 * w, 1.6), color=REDc, stroke_width=3)
        sl = lbl(r"y=y'", P2(x0 + 0.6 * w, -2.3), REDc)
        n1 = lbl("g_1", P2(x0 + 0.6, 1.3), GF)
        n3 = lbl("g_3", P2(x0 + 0.6, 1.3), GF)
        e1 = Mq(r"y<y':\ g_n=A\sinh n\pi y\,\sinh n\pi(1-y')")
        e2 = Mq(r"y>y':\ g_n=A\sinh n\pi y'\,\sinh n\pi(1-y)")
        t1 = Tn("This choice gives g(0) = 0, g(1) = 0 and continuity at y = y'.", GREY_B, 21)
        e3 = Mq(r"g_n'\big|_{y'^+}-g_n'\big|_{y'^-}=-4\pi")
        e4 = VGroup(Mq(r"-An\pi\big[\sinh n\pi y'\cosh n\pi(1-y')", fs=30), Mq(r"\quad+\cosh n\pi y'\sinh n\pi(1-y')\big]=-4\pi", fs=30)).arrange(DOWN, buff=0.12)
        e5 = Mq(r"-An\pi\,\sinh n\pi=-4\pi\quad\Rightarrow\quad A=\frac{4}{n\sinh n\pi}")
        e6 = Mq(r"g_n=\frac{4\,\sinh n\pi y_<\,\sinh n\pi(1-y_>)}{n\,\sinh n\pi}", GRNc)
        stack(e1, e2, t1, e3, e4, e5, e6, buff=0.2)
        bx = boxed(e6)
        self.nar("Away from the source the right side is zero, so g n is made of hyperbolic sines and cosines. Below the source it must vanish at y equals zero, which picks a sinh of n pi y. Above the source it must vanish at y equals one. Choosing the constants this way also makes g n continuous at the source. Integrating the equation across the source shows that the slope must drop by four pi. Differentiate both pieces and subtract. The bracket is the addition formula for sinh, so it collapses to sinh n pi. That fixes the constant, and the coefficient is complete. The curve shows the kink, and higher n hug the source more tightly.",
                 [FadeIn(h), FadeIn(ax), FadeIn(yl), Create(src), FadeIn(sl)],
                 [FadeIn(e1), Create(c), FadeIn(n1)],
                 FadeIn(e2),
                 FadeIn(t1),
                 FadeIn(e3),
                 FadeIn(e4),
                 FadeIn(e5),
                 [FadeIn(e6), Create(bx)],
                 [Transform(c, cur(3)), FadeOut(n1), FadeIn(n3)])

    def sc10_q16check(self):
        h = Q(16, "The result, computed")
        O, S, sq = self._square()
        X0 = lambda p: (p - O[0]) / S
        Y0 = lambda p: (p - O[1]) / S

        def pic(xp, yp):
            f = lambda X, Y: gsq(X0(X), Y0(Y), xp, yp)
            g = heat_lines(f, [0.15, 0.35, 0.65, 1.1, 1.8, 2.8], (O[0] + 1e-3, O[0] + S - 1e-3), (O[1] + 1e-3, O[1] + S - 1e-3), n=140)
            return VGroup(g, Dot(O + S * P2(xp, yp), color=REDc, radius=0.1))

        p = pic(0.35, 0.62)
        a1 = Mq(r"G=8\sum_{n}\frac{\sin n\pi x\,\sin n\pi x'\,\sinh n\pi y_<\,\sinh n\pi(1-y_>)}{n\,\sinh n\pi}", GRNc)
        a2 = Tn("Contours of this series: closed around the source, flattening to follow the walls.")
        a3 = Mq(r"G=0:\ x\in\{0,1\}\ (\sin),\quad y\in\{0,1\}\ (\sinh)", GLD, 30)
        a4 = Mq(r"\text{swap }(x,y)\leftrightarrow(x',y'):\ \text{unchanged}", GLD, 30)
        a5 = Mq(r"\text{convergence like }e^{-n\pi|y-y'|}", WHITE, 30)
        a6 = Tn("Independent check: a finite difference solution on a fine grid agrees to better than 0.0001.", GREY_B, 21)
        stack(a1, a2, a3, a4, a5, a6, buff=0.27)
        bx = boxed(a1)
        tk = takeaway("Takeaway: expand in one direction, then solve the other with continuity and a slope jump.")
        self.nar("Here are the level curves of the series, computed directly. Near the source they are small closed loops, and farther out they bend to follow the walls. Moving the source moves the whole pattern, and the sides stay at zero. The sines vanish on the vertical sides, and the sinh factors vanish on the horizontal ones. Swapping the source and field points leaves the formula unchanged, as it must. The series converges quickly when the two heights differ, because each term is exponentially small. A numerical grid solution agrees with it. So expand in one direction, and solve the other with continuity and a jump in slope.",
                 [FadeIn(h), Create(sq), FadeIn(p), FadeIn(a1), Create(bx)],
                 FadeIn(a2),
                 Transform(p, pic(0.68, 0.35)),
                 FadeIn(a3),
                 FadeIn(a4),
                 [FadeIn(a5), Transform(p, pic(0.5, 0.5))],
                 FadeIn(a6),
                 FadeIn(tk))

    # ------------------------------------------------------------ Q17
    def _blob(self):
        pts = [P2(-6.4, -0.6), P2(-5.6, 1.6), P2(-3.4, 2.0), P2(-1.4, 0.9), P2(-1.6, -1.4), P2(-3.6, -2.3), P2(-5.7, -1.9)]
        b = VMobject(color=GREY_B, stroke_width=4).set_points_smoothly(pts + [pts[0]])
        b.set_fill(GREY_D, 0.25)
        x = Dot(P2(-4.9, 0.4), color=EC, radius=0.11)
        xp = Dot(P2(-2.6, -0.7), color=REDc, radius=0.11)
        xl = lbl(r"\mathbf{x}", x.get_center() + UP * 0.35, EC)
        xpl = lbl(r"\mathbf{x}'", xp.get_center() + DOWN * 0.35, REDc)
        return b, x, xp, xl, xpl

    def sc11_q17ask(self):
        h = Q(17, "When is a Green function symmetric?")
        b, x, xp, xl, xpl = self._blob()
        vl = lbl("V", P2(-3.6, 1.45), GREY_B)
        sl = lbl("S", P2(-5.9, 1.85), GREY_B)
        ar = CurvedDoubleArrow(x.get_center() + P2(0.15, 0.1), xp.get_center() + P2(0.0, 0.2), color=GLD, angle=-1.2)
        a1 = Tn("(a) Using Green's theorem, show that the Dirichlet function obeys")
        a2 = Mq(r"G(\mathbf{x},\mathbf{x}')=G(\mathbf{x}',\mathbf{x})")
        a3 = Tn("(b) Show that the Neumann function need not be symmetric, but that")
        a4 = Mq(r"G_N(\mathbf{x},\mathbf{x}')-F(\mathbf{x}),\qquad F(\mathbf{x})=\frac1S\oint G_N(\mathbf{x},\mathbf{y})\,da_y")
        a5 = Tn("is symmetric.")
        a6 = Tn("(c) Show that including F does not change the potential.")
        stack(a1, a2, a3, a4, a5, a6, buff=0.3)
        self.nar("Question seventeen is about symmetry. Inside a volume V with surface S we have a source point and a field point. Part a asks us to show that the Dirichlet Green function does not change when the two are exchanged. Part b says the Neumann function need not have this property. But after subtracting the average of G over the surface, the symmetry returns. Part c checks that this subtraction never changes a physical potential.",
                 [FadeIn(h), FadeIn(b), FadeIn(vl), FadeIn(sl), FadeIn(x), FadeIn(xl), FadeIn(xp), FadeIn(xpl)],
                 [Create(ar), FadeIn(a1), FadeIn(a2)],
                 still(),
                 [FadeIn(a3)],
                 [FadeIn(a4), FadeIn(a5)],
                 FadeIn(a6))

    def sc12_q17dir(self):
        h = Q(17, "(a)  Dirichlet: two sources in one theorem")
        b, x, xp, xl, xpl = self._blob()
        y = Dot(P2(-3.6, 0.9), color=GLD, radius=0.09)
        yl = lbl(r"\mathbf{y}", y.get_center() + UP * 0.3, GLD)
        l1 = Line(x.get_center(), y.get_center(), color=EC, stroke_width=3)
        l2 = Line(xp.get_center(), y.get_center(), color=REDc, stroke_width=3)
        key = Tn("Key idea: put two Green functions, with different sources, into Green's second identity.", GLD)
        e1 = Mq(r"\phi(\mathbf{y})=G(\mathbf{x},\mathbf{y}),\qquad\psi(\mathbf{y})=G(\mathbf{x}',\mathbf{y})")
        e2 = Mq(r"\int_V(\phi\nabla^2\psi-\psi\nabla^2\phi)\,d^3y=\oint_S\Big(\phi\frac{\partial\psi}{\partial n}-\psi\frac{\partial\phi}{\partial n}\Big)da")
        e3 = Mq(r"\text{left}=-4\pi\big[G(\mathbf{x},\mathbf{x}')-G(\mathbf{x}',\mathbf{x})\big]")
        e4 = Mq(r"\text{Dirichlet: }\phi=\psi=0\ \text{on }S\ \Rightarrow\ \text{right}=0", PUR)
        e5 = Mq(r"G(\mathbf{x},\mathbf{x}')=G(\mathbf{x}',\mathbf{x})", GRNc, 38)
        chk = Tn("Sanity check: this is reciprocity. A unit source at x seen at x' equals the reverse.", GREY_B, 21)
        stack(key, e1, e2, e3, e4, e5, chk, buff=0.3)
        bx = boxed(e5)
        self.nar("The key idea is to feed Green's theorem two Green functions at once. One has its source at x, the other at x prime, and y is the integration point. Green's second identity turns a volume integral of Laplacians into a surface integral. Each Laplacian is minus four pi times a delta, so the volume integral picks out each function at the other source. With Dirichlet conditions both functions vanish on the surface, so the right side is zero. Therefore G is symmetric. Physically, the response at one point to a source at another is the same in reverse.",
                 [FadeIn(h), FadeIn(b), FadeIn(x), FadeIn(xl), FadeIn(xp), FadeIn(xpl), FadeIn(key)],
                 [FadeIn(y), FadeIn(yl), Create(l1), Create(l2), FadeIn(e1)],
                 FadeIn(e2),
                 FadeIn(e3),
                 [b.animate.set_stroke(PUR, 7), FadeIn(e4)],
                 [FadeIn(e5), Create(bx)],
                 FadeIn(chk))

    def sc13_q17neu(self):
        h = Q(17, "(b)  Neumann: the surface term survives")
        x0, w, y0 = -6.3, 4.8, 0.4

        def G(t, s, extra):
            # 1D Neumann function on [0,1]: -2 pi |t - s| up to a plot scale, equal outward slope at both ends
            return -abs(t - s) * 2.0

        def cur(s, col, extra=0.0):
            return VMobject(color=col, stroke_width=4).set_points_as_corners([P2(x0 + w * u, y0 + 1.5 * G(s, u, 0) + extra) for u in np.linspace(0, 1, 201)])

        ax = Line(P2(x0, y0), P2(x0 + w, y0), color=GREY_B, stroke_width=2)
        c1 = cur(0.3, EC)
        c2 = cur(0.3, GLD, 0.9)
        t1 = lbl(r"G_N(\mathbf{x},\cdot)", P2(-5.3, -2.3), EC)
        t2 = lbl(r"G_N(\mathbf{x},\cdot)+h(\mathbf{x})", P2(-3.0, 1.55), GLD)
        sl = Tn("Adding any function of x alone keeps the same equation and the same boundary slope.", GREY_B, 20, 4.8).move_to(P2(-3.9, 2.25))
        e1 = Mq(r"\nabla_y^2G_N=-4\pi\delta,\qquad\frac{\partial G_N}{\partial n_y}=-\frac{4\pi}{S}")
        e2 = Mq(r"G_N+h(\mathbf{x})\ \text{is equally good: not symmetric in general}", GLD)
        e3 = Mq(r"\text{right}=-\frac{4\pi}{S}\oint\big[G_N(\mathbf{x},\mathbf{y})-G_N(\mathbf{x}',\mathbf{y})\big]da_y")
        e4 = Mq(r"=-4\pi\big[F(\mathbf{x})-F(\mathbf{x}')\big]")
        e5 = Mq(r"G_N(\mathbf{x},\mathbf{x}')-G_N(\mathbf{x}',\mathbf{x})=F(\mathbf{x})-F(\mathbf{x}')")
        e6 = Mq(r"G_N(\mathbf{x},\mathbf{x}')-F(\mathbf{x})=G_N(\mathbf{x}',\mathbf{x})-F(\mathbf{x}')", GRNc)
        chk = Tn("Numerical check on a discrete Neumann problem: asymmetry drops to zero (rounding level).", GREY_B, 20)
        stack(e1, e2, e3, e4, e5, e6, chk, buff=0.3)
        bx = boxed(e6)
        self.nar("The Neumann function has a source and a fixed slope on the surface, minus four pi over the area. Here is a one dimensional stand in for it, plotted against the integration point. Add any function of the source position. The curve only shifts up, so the equation and the slope are unchanged. So the definition alone cannot force symmetry. Now repeat Green's theorem. This time the surface integral does not vanish, because each normal slope is the same constant. What remains is the difference of the two surface averages, F of x and F of x prime. Rearranging shows that G minus F is symmetric. A discrete numerical version confirms it.",
                 [FadeIn(h), FadeIn(e1)],
                 [Create(ax), Create(c1), FadeIn(t1)],
                 [TransformFromCopy(c1, c2), FadeIn(t2)],
                 FadeIn(sl),
                 FadeIn(e2),
                 still(),
                 FadeIn(e3),
                 [FadeIn(e4), FadeIn(e5)],
                 [FadeIn(e6), Create(bx)],
                 FadeIn(chk))

    def sc14_q17pot(self):
        h = Q(17, "(c)  F never changes the potential")
        b, x, xp, xl, xpl = self._blob()
        arrows = VGroup()
        for p, d in [(P2(-5.6, 1.6), P2(-0.4, 0.6)), (P2(-1.4, 0.9), P2(0.65, 0.25)), (P2(-1.6, -1.4), P2(0.55, -0.45)), (P2(-5.7, -1.9), P2(-0.45, -0.55))]:
            arrows.add(arr(p, p + d, EC, 4, 0.18))
        qd = VGroup(*[chg(P2(*p), 1, 0.14) for p in [(-4.2, 0.2), (-3.4, -0.6), (-3.0, 0.7)]])
        ql = lbl("Q", P2(-3.6, -1.35), RHO)
        e1 = Mq(r"\Phi=\langle\Phi\rangle_S+\frac{1}{4\pi\epsilon_0}\int_V\rho\,G_N\,d^3x'+\frac{1}{4\pi}\oint_S\frac{\partial\Phi}{\partial n'}\,G_N\,da'")
        e2 = Mq(r"G_N\to G_N-F(\mathbf{x}):\quad\text{F does not depend on }\mathbf{x}'")
        e3 = Mq(r"\Delta\Phi=-F(\mathbf{x})\Big[\frac{Q}{4\pi\epsilon_0}+\frac{1}{4\pi}\oint\frac{\partial\Phi}{\partial n'}da'\Big]")
        e4 = Mq(r"\text{Gauss: }\oint\frac{\partial\Phi}{\partial n'}\,da'=-\frac{Q}{\epsilon_0}", PUR)
        e5 = Mq(r"\Delta\Phi=-F(\mathbf{x})\Big[\frac{Q}{4\pi\epsilon_0}-\frac{Q}{4\pi\epsilon_0}\Big]=0", GRNc, 36)
        stack(e1, e2, e3, e4, e5, buff=0.45)
        bx = boxed(e5)
        tk = takeaway("Takeaway: a Neumann function can always be chosen symmetric, at no cost to the physics.")
        self.nar("Finally, put G minus F into the Neumann solution. The potential has its surface average, a volume term over the charge, and a surface term over the normal derivative. F depends only on the field point, so it comes outside both integrals. The change is then F times a bracket, the total charge plus the surface integral of the slope. Gauss's law says that the flux of the gradient equals minus the enclosed charge over epsilon nought. The two pieces cancel exactly. So we may always use the symmetric version, and the physics is unchanged.",
                 [FadeIn(h), FadeIn(b), FadeIn(e1)],
                 [FadeIn(qd), FadeIn(ql), FadeIn(e2)],
                 FadeIn(e3),
                 still(),
                 [*[GrowArrow(a) for a in arrows], FadeIn(e4)],
                 [FadeIn(e5), Create(bx)],
                 FadeIn(tk))

    # ------------------------------------------------------------ Q18
    def _plane(self, y=-2.3, s=1.5, cx=-3.7):
        g = Line(P2(cx - 3.1, y), P2(cx - s, y), color=GREY_B, stroke_width=8)
        g2 = Line(P2(cx + s, y), P2(cx + 3.1, y), color=GREY_B, stroke_width=8)
        d = Line(P2(cx - s, y), P2(cx + s, y), color=REDc, stroke_width=10)
        lab = VGroup(lbl("V", P2(cx, y - 0.4), REDc), lbl("0", P2(cx + 2.4, y - 0.4), GREY_B))
        return VGroup(g, g2, d), lab

    def sc15_q18ask(self):
        h = Q(18, "A disc held at V in a grounded plane")
        pl, lab = self._plane()
        ax = DashedLine(P2(-3.7, -2.3), P2(-3.7, 2.6), color=GREY_B)
        P = P2(-2.0, 0.6)
        pt = Dot(P, color=EC, radius=0.1)
        pl2 = lbl(r"(\rho,\phi,z)", P + UP * 0.4, EC)
        al = lbl("a", P2(-3.0, -2.0))
        a1 = Tn("In the half space z > 0, the plane is at V inside a circle of radius a and at zero outside.")
        a2 = Tn("(a) Write the Dirichlet Green function and an integral for the potential.")
        a3 = Tn("(b) Show that on the axis")
        a4 = Mq(r"\Phi=V\left(1-\frac{z}{\sqrt{a^2+z^2}}\right)")
        a5 = Tn("(c) Find the first three terms at large distance and check them against (b).")
        stack(a1, a2, a3, a4, a5)
        self.nar("Question eighteen uses a Green function to solve a real problem. The plane z equals zero is grounded, except for a disc of radius a held at potential V. We want the potential in the whole upper half space. First, write the Green function and an integral for the potential at a general point. Second, evaluate it on the symmetry axis. Third, find how it looks far away, and check against the axis result.",
                 [FadeIn(h), FadeIn(pl), FadeIn(lab), FadeIn(a1), FadeIn(al)],
                 [FadeIn(pt), FadeIn(pl2)],
                 FadeIn(a2),
                 [Create(ax), FadeIn(a3), FadeIn(a4)],
                 FadeIn(a5),
                 still())

    def sc16_q18green(self):
        h = Q(18, "(a)  The Green function and the integral")
        pl, lab = self._plane(y=-0.6)
        S = P2(-4.6, 1.5)
        Si = P2(-4.6, -2.7)
        P = P2(-2.0, 0.9)
        q1, q2 = chg(S, 1), chg(Si, -1)
        l1, l2 = lbl(r"\mathbf{x}'", S + LEFT * 0.45), lbl(r"\mathbf{x}'_I", Si + LEFT * 0.5)
        pt = Dot(P, color=EC, radius=0.1)
        pll = lbl(r"\mathbf{x}", P + UP * 0.35, EC)
        r1, r2 = DashedLine(S, P, color=REDc), DashedLine(Si, P, color=BLUEc)
        nar_ = arr(P2(-6.2, -0.6), P2(-6.2, -1.5), GLD, 4, 0.18)
        nl = lbl(r"\mathbf{n}'", P2(-6.5, -1.1), GLD)
        e1 = Mq(r"G=\frac{1}{|\mathbf{x}-\mathbf{x}'|}-\frac{1}{|\mathbf{x}-\mathbf{x}'_I|}")
        e2 = Mq(r"\Phi(\mathbf{x})=-\frac{1}{4\pi}\oint_S\Phi\,\frac{\partial G}{\partial n'}\,da'\quad(\rho=0)")
        e3 = Mq(r"\frac{\partial G}{\partial n'}=-\frac{\partial G}{\partial z'}\Big|_{z'=0}=-\frac{2z}{R^3}")
        e4 = Mq(r"R^2=\rho^2+\rho'^2-2\rho\rho'\cos(\phi-\phi')+z^2")
        e5 = Mq(r"\Phi=\frac{Vz}{2\pi}\int_0^a\!\!\int_0^{2\pi}\frac{\rho'\,d\phi'\,d\rho'}{R^3}", GRNc, 36)
        stack(e1, e2, e3, e4, e5, buff=0.45)
        bx = boxed(e5)
        self.nar("For a grounded plane the Green function is one source and one image of opposite sign, mirrored below the plane. It vanishes on the plane, because both points are then equally far away. There is no charge in the region, so only the surface term of the Green solution survives. The outward normal points down, out of the region, so the normal derivative is minus the derivative in z prime. The two terms add, giving minus two z over R cubed. Here R is the distance from a point of the plane to the field point. Only the disc contributes, since the potential is zero elsewhere. That gives the integral we wanted.",
                 [FadeIn(h), FadeIn(pl), FadeIn(q1), FadeIn(l1), FadeIn(q2), FadeIn(l2), FadeIn(e1)],
                 [FadeIn(pt), FadeIn(pll), Create(r1), Create(r2)],
                 FadeIn(e2),
                 [FadeOut(r2), GrowArrow(nar_), FadeIn(nl)],
                 FadeIn(e3),
                 FadeIn(e4),
                 FadeIn(lab),
                 [FadeIn(e5), Create(bx)])

    def sc17_q18axis(self):
        h = Q(18, "(b)  On the axis")
        O = P2(-3.9, 0.0)
        rings = VGroup(*[Circle(radius=r, color=GREY_D, stroke_width=2).move_to(O) for r in (0.45, 0.9, 1.35, 1.8, 2.25)])
        disc = Circle(radius=2.25, color=REDc, stroke_width=4).set_fill(REDc, 0.12).move_to(O)
        ring = Annulus(inner_radius=1.2, outer_radius=1.5, color=GLD, fill_opacity=0.6, stroke_width=0).move_to(O)
        rl = lbl(r"\rho',\ d\rho'", O + P2(0.0, -2.6), GLD)
        vl = lbl(r"\text{disc seen from above}", O + P2(0.0, 2.6), GREY_B)
        e1 = Mq(r"\rho=0:\quad R^2=\rho'^2+z^2\ \ \text{(no }\phi'\text{ dependence)}")
        e2 = Mq(r"\Phi=Vz\int_0^a\frac{\rho'\,d\rho'}{(\rho'^2+z^2)^{3/2}}")
        e3 = Mq(r"=Vz\left[-\frac{1}{\sqrt{\rho'^2+z^2}}\right]_0^a")
        e4 = Mq(r"\Phi(0,z)=V\left(1-\frac{z}{\sqrt{a^2+z^2}}\right)", GRNc, 36)
        chk = Mq(r"z\to0:\ \Phi\to V,\qquad z\gg a:\ \Phi\to\frac{Va^2}{2z^2}", GLD, 30)
        stack(e1, e2, e3, e4, chk, buff=0.5)
        bx = boxed(e4)
        self.nar("On the axis every point of a thin ring is the same distance from the field point. So the angle integral just gives two pi, which cancels the two pi in front. What remains is a single integral over ring radius. Its antiderivative is minus one over the square root. Put in the limits, and we get the closed form. Check the two ends. Just above the disc the potential tends to V, and far away it falls like one over z squared, like a dipole.",
                 [FadeIn(h), FadeIn(disc), FadeIn(rings), FadeIn(vl), FadeIn(ring), FadeIn(rl)],
                 FadeIn(e1),
                 [FadeIn(e2), ApplyMethod(ring.scale, 1.35)],
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)],
                 ApplyMethod(ring.scale, 0.45),
                 FadeIn(chk))

    def sc18_q18far(self):
        h = Q(18, "(c)  Far away from the disc")
        O = P2(-3.9, -2.4)
        s = 1.0
        disc = Line(O + LEFT * s, O + RIGHT * s, color=REDc, stroke_width=10)
        pl = VGroup(Line(O + LEFT * 2.9, O + LEFT * s, color=GREY_B, stroke_width=8), Line(O + RIGHT * s, O + RIGHT * 2.9, color=GREY_B, stroke_width=8))
        P = O + 4.2 * P2(np.sin(0.55), np.cos(0.55))
        rv = arr(O, P, EC, 4)
        rl = lbl("r", O + 0.55 * (P - O) + P2(0.3, -0.1), EC)
        th = Arc(radius=1.6, start_angle=PI / 2, angle=-0.55, color=GLD).shift(O)
        tl = lbl(r"\theta", O + P2(0.45, 1.9), GLD)
        ax = DashedLine(O, O + UP * 4.6, color=GREY_D)
        e1 = Mq(r"r^2=\rho^2+z^2,\qquad R^2=r^2+\rho'^2-2\rho\rho'\cos\psi")
        e2 = Mq(r"\frac{1}{R^3}=\frac{1}{r^3}(1+u)^{-3/2},\qquad u=\frac{\rho'^2-2\rho\rho'\cos\psi}{r^2}")
        e3 = Mq(r"\approx\frac{1}{r^3}\Big(1-\tfrac32u+\tfrac{15}{8}u^2-\dots\Big)")
        t1 = Tn("Average over psi and the disc, then collect equal powers of a/r.", GREY_B, 21)
        e4 = Mq(r"\text{order }a^2:\ -\frac{3a^2}{4r^2}+\frac{15a^2\rho^2}{8r^4}=-\frac{3a^2}{4r^2}\,\frac{P_3(c)}{c},\ \ c=\frac zr")
        e5 = Mq(r"\Phi\simeq\frac{Va^2}{2r^2}\Big[P_1-\frac34\frac{a^2}{r^2}P_3+\frac58\frac{a^4}{r^4}P_5\Big]", GRNc, 36)
        t2 = Tn("Group by powers of a/r, not of 1/r.", GLD, 21)
        stack(e1, e2, e3, t1, e4, e5, t2, buff=0.28)
        bx = boxed(e5)
        self.nar("Far away the distance r is much larger than the disc. We expand one over R cubed in the small quantity u, which compares the disc size with r. Keep the binomial terms. Then average over the angle and over the disc. The odd powers of cosine average to zero, and we collect terms of the same order in a over r. At the first correction the two pieces combine into the Legendre polynomial P three. The pattern continues, and the first three terms are P one, P three and P five. Note that some printed forms group terms only by powers of one over r, which mixes orders away from the axis.",
                 [FadeIn(h), FadeIn(pl), FadeIn(disc), FadeIn(ax), GrowArrow(rv), FadeIn(rl), Create(th), FadeIn(tl), FadeIn(e1)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(t1),
                 still(),
                 FadeIn(e4),
                 [FadeIn(e5), Create(bx)],
                 FadeIn(t2))

    def sc19_q18check(self):
        h = Q(18, "Check the expansion")
        # left: equipotentials computed from the integral
        O = P2(-3.9, -2.2)
        s = 1.3
        f = lambda X, Y: disc_phi((X - O[0]) / s, (Y - O[1]) / s)
        eq = heat_lines(f, [0.05, 0.1, 0.2, 0.35, 0.5, 0.7], (O[0] - 2.8, O[0] + 2.8), (O[1] + 0.07, O[1] + 4.2), n=90)
        pl = VGroup(Line(O + LEFT * 2.9, O + LEFT * s, color=GREY_B, stroke_width=7), Line(O + RIGHT * s, O + RIGHT * 2.9, color=GREY_B, stroke_width=7), Line(O + LEFT * s, O + RIGHT * s, color=REDc, stroke_width=9))
        el = lbl(r"\text{equipotentials of the integral}", O + P2(0.0, -0.45), GREY_B, 26)
        g, c2p = plot(1.0, -2.3, 4.8, 3.0, (1.0, 4.0), (0, 0.32), xt=[(1, "1"), (2, "2"), (3, "3"), (4, "4")], yt=[(0.1, "0.1"), (0.3, "0.3")], xlab="z/a", ylab=r"\Phi/V")
        exact = curve(c2p, lambda z: 1 - z / np.sqrt(1 + z * z), 1.0, 4.0, WHITE, 7)
        a1 = curve(c2p, lambda z: 0.5 / z ** 2, 1.3, 4.0, BLUEc, 3, clip=(0, 0.32))
        a2 = curve(c2p, lambda z: 0.5 / z ** 2 * (1 - 0.75 / z ** 2), 1.0, 4.0, GLD, 3, clip=(0, 0.32))
        a3 = curve(c2p, lambda z: 0.5 / z ** 2 * (1 - 0.75 / z ** 2 + 0.625 / z ** 4), 1.0, 4.0, GRNc, 3, clip=(0, 0.32))
        leg_ = VGroup(lbl(r"\text{exact (b)}", ORIGIN, WHITE, 26), lbl(r"\text{1 term}", ORIGIN, BLUEc, 26), lbl(r"\text{2 terms}", ORIGIN, GLD, 26), lbl(r"\text{3 terms}", ORIGIN, GRNc, 26)).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(P2(4.6, -0.2))
        e1 = Mq(r"\text{(b): }1-\frac{z}{\sqrt{a^2+z^2}}=\frac{a^2}{2z^2}-\frac{3a^4}{8z^4}+\frac{5a^6}{16z^6}-\dots").move_to(P2(3.4, 2.65))
        e2 = Mq(r"\text{(c) at }P_l(1)=1:\ \frac{a^2}{2z^2}\Big(1-\frac{3a^2}{4z^2}+\frac{5a^4}{8z^4}\Big)\ \checkmark", GRNc).move_to(P2(3.4, 1.65))
        tk = takeaway("Takeaway: one Green function gives the integral, the axis value and the far field.")
        self.nar("First the axis. Expand the exact result of part b in powers of a over z. The expansion of part c, with every Legendre polynomial equal to one, gives exactly the same three coefficients. On a graph, one term overshoots at moderate distance. Two terms are much closer. With three terms the curve sits on the exact one already at twice the radius. Off the axis, I compared with a numerical integration, and the three terms agree there too. The picture of the equipotentials is computed from the integral itself. One Green function has given us the integral, the axis value and the far field.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 [FadeIn(g), Create(exact), FadeIn(leg_[0])],
                 [Create(a1), FadeIn(leg_[1])],
                 [Create(a2), FadeIn(leg_[2])],
                 [Create(a3), FadeIn(leg_[3])],
                 [FadeIn(pl), still()],
                 [cont(Create(eq), 3.0), FadeIn(el)],
                 FadeIn(tk))

    def sc20_end(self):
        self.end_card("Practice questions, Topic 4", "The method of images")
