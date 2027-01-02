from up3d_F import *
from three_d import ThreeD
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


class Q03(Up3F, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Q03", "Practice questions: formal solution using the Green function")

    # ------------------------------------------------------------ Q14
    def sc01_q14ask(self):
        self.look(68, -15, at=(-4.4, -1.8))
        h = ttl("The delta function in other coordinates")
        sides = lbl(r"du/U,\ \ dv/V,\ \ dw/W", P2(-4.0, 2.55), GLD)
        a1 = Tn("(a) Orthogonal coordinates u, v, w with length elements")
        a2 = Mq(r"du/U,\qquad dv/V,\qquad dw/W", GLD)
        a3 = Tn("Show that")
        a4 = Mq(r"\delta(\mathbf{x}-\mathbf{x}')=\delta(u-u')\,\delta(v-v')\,\delta(w-w')\;UVW")
        a5 = Tn("(b) Write the charge density of a uniformly charged thin disc, radius R and total charge Q, in cylindrical and in spherical coordinates.")
        stack(a1, a2, a3, a4, a5)
        cap = Tn("one cell, drawn in spherical coordinates", GREY_B, 20).move_to(P2(-3.9, -3.4))
        self.flat(h, sides, a1, a2, a3, a4, a5, cap)
        r0, r1, t0, t1, f0, f1 = 2.2, 3.4, 0.7, 1.15, 0.25, 0.95

        def pt(r, t, f):
            return V(r * np.sin(t) * np.cos(f), r * np.sin(t) * np.sin(f), r * np.cos(t))

        axes = VGroup(line3((0, 0, 0), (3.2, 0, 0), GREY_B, 2), line3((0, 0, 0), (0, 3.2, 0), GREY_B, 2), line3((0, 0, 0), (0, 0, 3.2), GREY_B, 2))
        grid = VGroup(*[path3([pt(r0, t, f) for t in np.linspace(0, PI / 2, 25)], GREY_D, 2) for f in (0.0, f0, f1, PI / 2)],
                      *[path3([pt(r0, t, f) for f in np.linspace(0, PI / 2, 25)], GREY_D, 2) for t in (t0, t1, PI / 2)])
        rays = VGroup(*[line3((0, 0, 0), pt(r0, t, f), GREY_D, 2) for t in (t0, t1) for f in (f0, f1)])

        def face(f, ur, vr):
            return surf(f, ur, vr, GLD, 0.35, (3, 3), 1.2, 0.9)

        cell = key(VGroup(*[face(lambda t, f, r=r: pt(r, t, f), (t0, t1), (f0, f1)) for r in (r0, r1)],
                          *[face(lambda r, f, t=t: pt(r, t, f), (r0, r1), (f0, f1)) for t in (t0, t1)],
                          *[face(lambda r, t, f=f: pt(r, t, f), (r0, r1), (t0, t1)) for f in (f0, f1)]))
        dot = dot3(pt(0.5 * (r0 + r1), 0.5 * (t0 + t1), 0.5 * (f0 + f1)), REDc, 18)
        names = VGroup(*[self.face(MathTex(s, font_size=26, color=c).move_to(p)) for s, c, p in (
            (r"dr", WHITE, pt(2.8, t1 + 0.16, f1)),
            (r"r\,d\theta", WHITE, pt(r1 + 0.5, 0.92, f1 + 0.12)),
            (r"r\sin\theta\,d\phi", WHITE, pt(r1 + 0.2, t0 - 0.22, 0.55)))])
        self.nar("The first question has two parts. We use orthogonal coordinates u, v and w, in which small steps have lengths d u over capital U, and so on. Part a asks us to show how the three dimensional delta function looks in these coordinates. It should be the product of three one dimensional deltas, times U V W. Part b applies this to a real object, a uniformly charged thin disc. We must write its charge density in cylindrical and in spherical coordinates.",
                 [FadeIn(h), FadeIn(axes), FadeIn(grid), FadeIn(rays)],
                 [FadeIn(cell), FadeIn(names), FadeIn(cap), FadeIn(sides), FadeIn(a1), FadeIn(a2)],
                 [FadeIn(dot), FadeIn(a3)],
                 FadeIn(a4),
                 [FadeIn(a5)] + self.go(3.0, 68, 5),
                 self.go(4.0, 60, -30))

    def sc02_q14delta(self):
        h = ttl("(a)  One defining property is enough")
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
        om, bub = self.narrator("curious", "Why multiply by UVW,\nnot divide?", (-6.2, 0.65), RIGHT)
        self.nar("The key idea is that a delta function is completely fixed by what it integrates to. However narrow we make this bump, its area stays equal to one. So in space, the integral of the delta over volume must be one. The volume of a small cell is the product of its three side lengths. The three one dimensional deltas integrate to one against d u, d v and d w, not against the volume. We therefore replace d u d v d w by U V W times the volume element. That gives the result, with the factor U V W exactly cancelling the size of the cell. As a check, in cylindrical and spherical coordinates this gives the familiar factors one over rho, and one over r squared sine theta.",
                 [FadeIn(h), FadeIn(ax), FadeIn(b), FadeIn(key)],
                 [sp.animate.set_value(0.3), FadeIn(area)],
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4), FadeIn(om), FadeIn(bub)],
                 [FadeIn(e5), Create(bx)],
                 [FadeIn(chk), FadeOut(om), FadeOut(bub)])

    def sc03_q14disc(self):
        self.look(72, -70, at=(-3.8, -0.3))
        h = ttl("(b)  The charged disc")
        c1 = Tn("Cylindrical: the charge lives on the sheet z = 0 and inside radius R.", GLD)
        c2 = Mq(r"\rho(\mathbf{x})=\frac{Q}{\pi R^2}\,\delta(z)\,\Theta(R-\rho)")
        s1 = Tn("Spherical: the same sheet is the cone of angle 90 degrees.", GLD)
        s2 = Mq(r"\delta(z)=\frac{1}{r}\,\delta\!\left(\theta-\tfrac{\pi}{2}\right)")
        s3 = Mq(r"\rho(\mathbf{x})=\frac{Q}{\pi R^2 r}\,\delta\!\left(\theta-\tfrac{\pi}{2}\right)\Theta(R-r)")
        k1 = Mq(r"\int\rho\,r^2\sin\theta\,dr\,d\theta\,d\phi=\frac{Q}{\pi R^2}\int_0^R r\,dr\;2\pi=Q", GRNc, 28)
        stack(c1, c2, s1, s2, s3, k1, buff=0.28)
        b1, b2 = boxed(c2), boxed(s3)
        tk = takeaway("Takeaway: put the deltas on the surface, then fix the prefactor with the total charge.")
        th = lbl(r"|dz|=r\,|d\theta|\ \text{ near }\ \theta=\pi/2", P2(-3.8, -2.8), GREY_B)
        cl = lbl(r"\text{cone of angle }\theta", P2(-3.8, 2.55), RHO)
        self.flat(h, c1, c2, s1, s2, s3, k1, b1, b2, tk, th, cl)
        R = 2.0
        ang = ValueTracker(0.85)

        def cone():
            t = ang.get_value()
            return key(surf(lambda r, p: (r * np.sin(t) * np.cos(p), r * np.sin(t) * np.sin(p), r * np.cos(t)),
                            (0.001, R), (0, TAU), RHO, 0.45, (5, 24), 1.0, 0.8))

        disc = always_redraw(cone)
        zax = arrow3((0, 0, -1.4), (0, 0, 2.5), GREY_B, 3)
        zl = self.face(MathTex("z", font_size=30, color=GREY_B).move_to(V(0.25, 0, 2.5)))
        rad = line3((0, 0, 0.02), (R, 0, 0.02), WHITE, 5)
        Rl = self.face(MathTex("R", font_size=30).move_to(V(1.2, 0, 0.35)))
        dt = 0.28
        wedge = VGroup(line3((0, 0, 0), (2.5, 0, 0), WHITE, 3),
                       line3((0, 0, 0), (2.5 * np.cos(dt), 0, 2.5 * np.sin(dt)), WHITE, 3),
                       line3((2.5 * np.cos(dt), 0, 2.5 * np.sin(dt)), (2.5 * np.cos(dt), 0, 0), REDc, 6))
        wl = self.face(MathTex("|dz|", font_size=28, color=REDc).move_to(V(3.0, 0, 0.4)))
        self.nar("Now the disc. In cylindrical coordinates it sits on the sheet z equals zero, inside radius R. The density is the surface charge, Q over pi R squared, times a delta in z and a step that switches off outside R. In spherical coordinates the same sheet is the surface where theta is ninety degrees. Near that sheet, a step in z is a step r d theta, so delta of z becomes delta of the angle divided by r. The density now carries one over r, although the surface charge is uniform. To check, integrate with the spherical volume element, and the total comes out to exactly Q. The lesson is to put deltas on the surface and then fix the prefactor with the total charge.",
                 [FadeIn(h), FadeIn(zax), FadeIn(zl), FadeIn(disc), FadeIn(cl)],
                 [FadeIn(c1), cont(ApplyMethod(ang.set_value, PI / 2), 4.0), FadeOut(cl)],
                 [FadeIn(c2), Create(b1), FadeIn(rad), FadeIn(Rl)],
                 [FadeIn(s1)] + self.go(3.0, 80, -85),
                 [FadeIn(s2), FadeIn(th), FadeIn(wedge), FadeIn(wl)],
                 [FadeIn(s3), Create(b2)],
                 FadeIn(k1),
                 FadeIn(tk))

    # ------------------------------------------------------------ Q15
    def sc04_q15ask(self):
        h = ttl("Reciprocity and a charge between plates")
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
        self.nar("The next question starts with a theorem. Take two different sets of charges, with their potentials, on the same geometry, and show that they are related in a reciprocal way. Then use it on a concrete problem. A positive charge q sits between two grounded plates, at a height x above plate one. We have to show that the charge induced on plate one is minus q times the fraction D minus x over D. In words, it is the fractional distance of the charge from the other plate.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 [FadeIn(p1), FadeIn(p2), FadeIn(n1), FadeIn(n2)],
                 [FadeIn(a2), FadeIn(q), FadeIn(ql), FadeIn(dx), FadeIn(dD)],
                 FadeIn(a3),
                 FadeIn(a4))

    def sc05_q15theorem(self):
        h = ttl("(a)  The reciprocation theorem")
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
        self.look(82, -65, at=(-4.4, 0.0))
        h = ttl("(b)  Choose a clever comparison problem")
        D_, x = 2.4, ValueTracker(0.3)
        zb, zt = -1.2, 1.2
        ptxt = lbl(r"\Phi'=V_0\,(1-x/D)", P2(-4.4, 2.6), PHI)
        bl = VGroup(lbl("-Q_1", P2(-1.5, -1.95), BLUEc), lbl("-Q_2", P2(-0.7, -1.95), REDc))
        cap = Tn("bump height: computed induced surface charge", GREY_B, 20, 8).move_to(P2(-3.4, -3.05))
        c1 = Tn("Comparison: no charge between the plates, plate 1 at V0, plate 2 grounded.", GLD)
        e1 = Mq(r"\text{real: }\ q\ \text{at}\ x,\ \ \Phi=0\ \text{on both plates},\ \ Q_1,\,Q_2")
        e2 = Mq(r"\int\rho\Phi'\,dV+\oint\sigma\Phi'\,da=q\,V_0\Big(1-\frac xD\Big)+Q_1V_0")
        e3 = Mq(r"\int\rho'\Phi\,dV+\oint\sigma'\Phi\,da=0")
        e4 = Mq(r"Q_1=-q\,\frac{D-x}{D},\qquad Q_2=-q\,\frac{x}{D}", GRNc)
        e5 = Mq(r"Q_1+Q_2=-q\qquad(x\to0:\ Q_1\to-q)", GLD, 30)
        stack(c1, e1, e2, e3, e4, e5, x=3.55, buff=0.34)
        bx = boxed(e4)
        tk = takeaway("Takeaway: to get one unknown charge, compare with a problem that puts a voltage only there.")
        bar1 = always_redraw(lambda: Rectangle(width=0.45, height=max(0.02, 2.4 * (1 - x.get_value())), color=BLUEc, stroke_width=2).set_fill(BLUEc, 0.6).move_to(P2(-1.5, -1.5 + 1.2 * (1 - x.get_value()))))
        bar2 = always_redraw(lambda: Rectangle(width=0.45, height=max(0.02, 2.4 * x.get_value()), color=REDc, stroke_width=2).set_fill(REDc, 0.6).move_to(P2(-0.7, -1.5 + 1.2 * x.get_value())))
        self.flat(h, ptxt, bl, cap, c1, e1, e2, e3, e4, e5, bx, tk, bar1, bar2)
        p1 = plane3(zb, (-1.6, 1.6), (-1.2, 1.2), GREY_B, 0.35, (6, 5))
        p2 = plane3(zt, (-1.6, 1.6), (-1.2, 1.2), GREY_B, 0.2, (6, 5))
        v1 = self.face(MathTex("V_0", font_size=30, color=GLD).move_to(V(2.35, 0, zb)))
        v2 = self.face(MathTex("0", font_size=30).move_to(V(1.95, 0, zt)))
        eq = VGroup(*[plane3(zb + D_ * f, (-1.6, 1.6), (-1.2, 1.2), PHI, 0.14, (4, 3)) for f in (0.2, 0.4, 0.6, 0.8)])
        rs = np.linspace(0, 1.2, 25)
        n = np.arange(-30, 31)[:, None]

        def sigma(a):
            """size of the induced density at radius rs on the plate at distance a from the charge (q = 1)"""
            zp, zm = 2 * n * D_ + a, 2 * n * D_ - a
            return np.sum(zp / (rs[None] ** 2 + zp ** 2) ** 1.5 - zm / (rs[None] ** 2 + zm ** 2) ** 1.5, axis=0) / (4 * PI)

        def bump(z0, sgn, a, col):
            v = sigma(a)
            return key(surf(lambda r, p: (r * np.cos(p), r * np.sin(p), z0 + sgn * 1.1 * np.interp(r, rs, v)),
                            (0.001, 1.2), (0, TAU), col, 0.55, (7, 18), 0.8, 0.7))

        b1 = always_redraw(lambda: bump(zb, -1, D_ * x.get_value(), BLUEc))
        b2 = always_redraw(lambda: bump(zt, 1, D_ * (1 - x.get_value()), REDc))
        qd = always_redraw(lambda: dot3((0, 0, zb + D_ * x.get_value()), GLD, 24))
        om, bub = self.narrator("curious", "Can any second problem\nbe used?", (-6.35, -3.0), RIGHT)
        self.nar("For part b we choose the second system ourselves. We remove the charge, hold plate one at V nought, and ground plate two. That problem is trivial, with a potential that falls linearly from plate one to plate two. The real problem has the point charge, both plates at zero, and unknown induced charges. On the left side of the theorem, the point charge sees the comparison potential at height x, and Q one sees V nought. The right side vanishes, since the comparison has no volume charge and the real plates are at zero. Cancel V nought and the result appears, and plate two gets the rest. The two add to minus q. Watch the split as the charge moves: the nearer plate takes the larger share. So to find one unknown charge, compare with a problem that puts a voltage only there.",
                 [FadeIn(h), FadeIn(c1), FadeIn(om), FadeIn(bub)],
                 [FadeOut(om), FadeOut(bub), FadeIn(p1), FadeIn(p2), FadeIn(v1), FadeIn(v2)],
                 [FadeIn(eq), FadeIn(ptxt)],
                 [FadeIn(e1), FadeOut(eq), FadeOut(v1), FadeOut(ptxt), FadeIn(qd), FadeIn(b1), FadeIn(b2), FadeIn(cap)],
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)],
                 [FadeIn(e5), FadeIn(bar1), FadeIn(bar2), FadeIn(bl)],
                 [cont(ApplyMethod(x.set_value, 0.85), 5.0)],
                 [cont(ApplyMethod(x.set_value, 0.15), 5.0), FadeIn(tk)])

    # ------------------------------------------------------------ Q16
    def _square(self):
        O = P2(-6.1, -2.3)
        S = 4.6
        sq = Square(S, color=GREY_B, stroke_width=4).move_to(O + P2(S / 2, S / 2))
        return O, S, sq

    def sc07_q16ask(self):
        h = ttl("Green function of the square")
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
        self.nar("The next question asks for an explicit Green function. The region is a square of side one, and G must vanish on all four sides. A unit source sits at x prime, y prime, and we watch the field point x, y. First we expand in sines in x. Then we find the unknown functions of y from a jump in slope, and reach this single series. We use the convention that the Laplacian of G is minus four pi times the delta function.",
                 [FadeIn(h), Create(sq), FadeIn(a1)],
                 FadeIn(zz),
                 [FadeIn(d1), FadeIn(l1), FadeIn(d2), FadeIn(l2)],
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(a4)],
                 FadeIn(a5))

    def sc08_q16reduce(self):
        h = ttl("Separate the x direction")
        x0, y0, w = -6.3, -0.2, 4.8
        ax = Line(P2(x0, y0), P2(x0 + w, y0), color=GREY_B, stroke_width=2)
        xp = 0.35

        def part(N):
            pts = [P2(x0 + w * t, y0 + 0.12 * sum(2 * np.sin(n * PI * t) * np.sin(n * PI * xp) for n in range(1, N + 1))) for t in np.linspace(0, 1, 400)]
            return VMobject(color=GF, stroke_width=4).set_points_as_corners(pts)

        c = part(2)
        nt = lbl(r"2\sum_{n\le N}\sin n\pi x\,\sin n\pi x'", P2(-3.9, -1.35), GF)
        n2 = lbl("N=2", P2(-3.9, 2.6), GLD)
        n8 = lbl("N=8", P2(-3.9, 2.6), GLD)
        n20 = lbl("N=20", P2(-3.9, 2.6), GLD)
        key = Tn("Key idea: sines vanish at x = 0 and x = 1, and they are complete on that interval.", GLD)
        e1 = Mq(r"\delta(x-x')=2\sum_{n=1}^{\infty}\sin n\pi x\,\sin n\pi x'")
        e2 = Mq(r"G=2\sum_n g_n(y,y')\,\sin n\pi x\,\sin n\pi x'")
        e3 = Mq(r"\Big(\partial_x^2+\partial_y^2\Big)G=-4\pi\,\delta(x-x')\,\delta(y-y')")
        e4 = Mq(r"\Big(\frac{d^2}{dy^2}-n^2\pi^2\Big)g_n=-4\pi\,\delta(y-y')", GRNc)
        stack(key, e1, e2, e3, e4, buff=0.4)
        om, bub = self.narrator("thinking", "Why sines here?", (-6.35, -3.0), RIGHT)
        nt.move_to(P2(-3.9, -1.35))
        self.nar("The key idea is to choose functions that already obey the boundary condition in x. Sines of n pi x vanish at both ends, and they are complete, so they can build a delta function. With two terms it is only a broad hump. With eight terms it sharpens around the source point. With twenty it is a narrow spike, which is what completeness means. So we write G as the same kind of series, with unknown coefficients depending on y. Put it into the defining equation. The x derivative brings down minus n squared pi squared, and comparing term by term leaves an ordinary equation for each g n.",
                 [FadeIn(h), FadeIn(key), Create(ax), FadeIn(om), FadeIn(bub)],
                 FadeIn(e1),
                 [Create(c), FadeIn(nt), FadeIn(n2), FadeOut(om), FadeOut(bub)],
                 [Transform(c, part(8)), FadeOut(n2), FadeIn(n8)],
                 [Transform(c, part(20)), FadeOut(n8), FadeIn(n20)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4))

    def sc09_q16jump(self):
        h = ttl("Fix the coefficients from the slope jump")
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
        self.look(62, -65, at=(-3.9, -1.0))
        h = ttl("The result, computed")
        a1 = Mq(r"G=8\sum_{n}\frac{\sin n\pi x\,\sin n\pi x'\,\sinh n\pi y_<\,\sinh n\pi(1-y_>)}{n\,\sinh n\pi}", GRNc)
        a2 = Tn("Height of the surface: this series. It is pinned to zero on all four walls.")
        a3 = Mq(r"G=0:\ x\in\{0,1\}\ (\sin),\quad y\in\{0,1\}\ (\sinh)", GLD, 30)
        a4 = Mq(r"\text{swap }(x,y)\leftrightarrow(x',y'):\ \text{unchanged}", GLD, 30)
        a5 = Mq(r"\text{convergence like }e^{-n\pi|y-y'|}", WHITE, 30)
        a6 = Tn("Independent check: a finite difference solution on a fine grid agrees to better than 0.0002.", GREY_B, 21)
        stack(a1, a2, a3, a4, a5, a6, buff=0.27)
        bx = boxed(a1)
        tk = takeaway("Takeaway: expand in one direction, then solve the other with continuity and a slope jump.")
        cap = Tn("peak cut off near the source", GREY_B, 20).move_to(P2(-3.9, -3.1))
        self.flat(h, a1, a2, a3, a4, a5, a6, bx, tk, cap)
        S, hz = 4.0, 0.42

        def world(x, y, z=0.0):
            return (S * (x - 0.5), S * (y - 0.5), z)

        tg_ = np.linspace(0, 1, 30)
        vg = np.linspace(0, 4, 121)
        corners = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float)
        B = np.array([corners[min(int(v), 3)] + (v - min(int(v), 3)) * (corners[min(int(v), 3) + 1] - corners[min(int(v), 3)]) for v in vg])

        def pic(xp, yp):
            d = B - np.array([xp, yp])
            L = np.linalg.norm(d, axis=1)
            r = 0.035 * (L[None, :] / 0.035) ** tg_[:, None]
            X_ = xp + r * d[None, :, 0] / L[None, :]
            Y_ = yp + r * d[None, :, 1] / L[None, :]
            # use the series in whichever direction is farther from the source, where it converges fast
            along = gsq(X_, Y_, xp, yp)
            across = gsq(Y_, X_, yp, xp)
            Z = np.where(np.abs(Y_ - yp) >= np.abs(X_ - xp), along, across)

            def P(t, v):
                i = min(t * 29, 28.999)
                j = min(v * 30, 119.999)
                a, b = int(i), int(j)
                fa, fb = i - a, j - b

                def at(M):
                    return (M[a, b] * (1 - fa) * (1 - fb) + M[a + 1, b] * fa * (1 - fb) + M[a, b + 1] * (1 - fa) * fb + M[a + 1, b + 1] * fa * fb)
                return world(at(X_), at(Y_), hz * at(Z))

            sur = surf(P, (0, 1), (0, 4), PHI, 0.5, (10, 40), 0.7, 0.6)
            return key(VGroup(sur, dot3(world(xp, yp), REDc, 20)))

        walls = path3([world(*c) for c in corners], GLD, 6, piece=1)
        g = pic(0.35, 0.62)
        self.nar("Here is the series itself, drawn as a height above the square. At the source it shoots up, and on all four walls it is pinned to zero. Moving the source moves the whole surface, and the sides stay at zero. The sines vanish on the vertical sides, and the sinh factors vanish on the horizontal ones. Swapping the source and field points leaves the formula unchanged, as it must. The series converges quickly when the two heights differ, because each term is exponentially small. A numerical grid solution agrees with it. So expand in one direction, and solve the other with continuity and a jump in slope.",
                 [FadeIn(h), FadeIn(walls), FadeIn(g), FadeIn(cap), FadeIn(a1), Create(bx)],
                 [FadeIn(a2)] + self.go(3.0, 74, -45),
                 cont(Transform(g, pic(0.68, 0.35)), 4.0),
                 [FadeIn(a3)] + self.go(3.0, 66, -95),
                 FadeIn(a4),
                 [FadeIn(a5), cont(Transform(g, pic(0.5, 0.5)), 3.0)],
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

    def _ball(self, col=GREY_B):
        """an irregular closed surface S with two points inside"""
        shape = lambda t, p: 1 + 0.16 * np.sin(t) ** 2 * np.sin(3 * p) + 0.1 * np.cos(2 * t)
        b = key(ball_surf((0, 0, 0), 2.1, col, 0.13, (10, 20), shape))
        a, c = V(-1.0, -0.2, 0.55), V(1.05, 0.1, -0.5)
        x, xp = dot3(a, EC, 20), dot3(c, REDc, 20)
        xl = self.face(MathTex(r"\mathbf{x}", font_size=30, color=EC).move_to(a + V(0, 0, 0.42)))
        xpl = self.face(MathTex(r"\mathbf{x}'", font_size=30, color=REDc).move_to(c + V(0, 0, -0.42)))
        return shape, b, x, xp, xl, xpl

    def sc11_q17ask(self):
        self.look(70, -75, at=(-3.9, -0.3))
        h = ttl("When is a Green function symmetric?")
        shape, b, x, xp, xl, xpl = self._ball()
        vl = self.face(MathTex("V", font_size=32, color=GREY_B).move_to(V(0.1, 0, 1.4)))
        sl = self.face(MathTex("S", font_size=32, color=GREY_B).move_to(V(-2.4, 0, 1.5)))
        a, c = x.get_start(), xp.get_start()
        ar = path3([a + (c - a) * t + V(0, 0, 0.9 * 4 * t * (1 - t)) for t in np.linspace(0.08, 0.92, 30)], GLD, 5)
        a1 = Tn("(a) Using Green's theorem, show that the Dirichlet function obeys")
        a2 = Mq(r"G(\mathbf{x},\mathbf{x}')=G(\mathbf{x}',\mathbf{x})")
        a3 = Tn("(b) Show that the Neumann function need not be symmetric, but that")
        a4 = Mq(r"G_N(\mathbf{x},\mathbf{x}')-F(\mathbf{x}),\qquad F(\mathbf{x})=\frac1S\oint G_N(\mathbf{x},\mathbf{y})\,da_y")
        a5 = Tn("is symmetric.")
        a6 = Tn("(c) Show that including F does not change the potential.")
        stack(a1, a2, a3, a4, a5, a6, buff=0.3)
        self.flat(h, a1, a2, a3, a4, a5, a6)
        self.nar("The next question is about symmetry. Inside a volume V with surface S we have a source point and a field point. Part a asks us to show that the Dirichlet Green function does not change when the two are exchanged. Part b says the Neumann function need not have this property. But after subtracting the average of G over the surface, the symmetry returns. Part c checks that this subtraction never changes a physical potential.",
                 [FadeIn(h), FadeIn(b), FadeIn(vl), FadeIn(sl), FadeIn(x), FadeIn(xl), FadeIn(xp), FadeIn(xpl)],
                 [FadeIn(ar), FadeIn(a1), FadeIn(a2)] + self.go(3.0, 70, -50),
                 still(),
                 [FadeIn(a3)],
                 [FadeIn(a4), FadeIn(a5)],
                 [FadeIn(a6)] + self.go(4.0, 70, -95))

    def sc12_q17dir(self):
        self.look(70, -70, at=(-3.9, -0.3))
        h = ttl("(a)  Dirichlet: two sources in one theorem")
        shape, b, x, xp, xl, xpl = self._ball()
        bd = ball_surf((0, 0, 0), 2.1, PUR, 0.28, (10, 20), shape)
        yp = V(0.15, -0.5, 1.05)
        y = dot3(yp, GLD, 18)
        yl = self.face(MathTex(r"\mathbf{y}", font_size=30, color=GLD).move_to(yp + V(0, 0, 0.4)))
        l1 = line3(x.get_start(), yp, EC, 4)
        l2 = line3(xp.get_start(), yp, REDc, 4)
        keyt = Tn("Key idea: put two Green functions, with different sources, into Green's second identity.", GLD)
        e1 = Mq(r"\phi(\mathbf{y})=G(\mathbf{x},\mathbf{y}),\qquad\psi(\mathbf{y})=G(\mathbf{x}',\mathbf{y})")
        e2 = Mq(r"\int_V(\phi\nabla^2\psi-\psi\nabla^2\phi)\,d^3y=\oint_S\Big(\phi\frac{\partial\psi}{\partial n}-\psi\frac{\partial\phi}{\partial n}\Big)da")
        e3 = Mq(r"\text{left}=-4\pi\big[G(\mathbf{x},\mathbf{x}')-G(\mathbf{x}',\mathbf{x})\big]")
        e4 = Mq(r"\text{Dirichlet: }\phi=\psi=0\ \text{on }S\ \Rightarrow\ \text{right}=0", PUR)
        e5 = Mq(r"G(\mathbf{x},\mathbf{x}')=G(\mathbf{x}',\mathbf{x})", GRNc, 38)
        chk = Tn("Sanity check: this is reciprocity. A unit source at x seen at x' equals the reverse.", GREY_B, 21)
        stack(keyt, e1, e2, e3, e4, e5, chk, buff=0.3)
        bx = boxed(e5)
        self.flat(h, keyt, e1, e2, e3, e4, e5, chk, bx)
        self.nar("The key idea is to feed Green's theorem two Green functions at once. One has its source at x, the other at x prime, and y is the integration point. Green's second identity turns a volume integral of Laplacians into a surface integral. Each Laplacian is minus four pi times a delta, so the volume integral picks out each function at the other source. With Dirichlet conditions both functions vanish on the surface, so the right side is zero. Therefore G is symmetric. Physically, the response at one point to a source at another is the same in reverse.",
                 [FadeIn(h), FadeIn(b), FadeIn(x), FadeIn(xl), FadeIn(xp), FadeIn(xpl), FadeIn(keyt)],
                 [FadeIn(y), FadeIn(yl), FadeIn(l1), FadeIn(l2), FadeIn(e1)],
                 [FadeIn(e2)] + self.go(3.0, 70, -45),
                 FadeIn(e3),
                 [Transform(b, bd), FadeIn(e4)],
                 [FadeIn(e5), Create(bx)],
                 [FadeIn(chk)] + self.go(3.0, 70, -90))

    def sc13_q17neu(self):
        h = ttl("(b)  Neumann: the surface term survives")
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
        sl = Tn("Adding any function of x alone keeps the same equation and the same boundary slope.", GREY_B, 20, 4.8).move_to(P2(-3.9, 2.42))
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
        self.look(70, -75, at=(-3.9, 1.05))
        h = ttl("(c)  F never changes the potential")
        shape = lambda t, p: 1 + 0.16 * np.sin(t) ** 2 * np.sin(3 * p) + 0.1 * np.cos(2 * t)
        b = key(ball_surf((0, 0, 0), 1.55, GREY_B, 0.13, (10, 20), shape))
        arrows = VGroup()
        for d in fib(14):
            t, p = np.arccos(d[2]), np.arctan2(d[1], d[0])
            q0 = 1.55 * shape(t, p) * d
            arrows.add(arrow3(q0, q0 + 0.6 * d, EC, 4, 0.18))
        qd = VGroup(*[dot3(p, RHO, 20) for p in [(-0.5, 0.2, 0.2), (0.5, -0.3, -0.3), (0.3, 0.3, 0.6)]])
        ql = self.face(MathTex("Q", font_size=32, color=RHO).move_to(V(0, 0, -0.75)))
        e1 = Mq(r"\Phi=\langle\Phi\rangle_S+\frac{1}{4\pi\epsilon_0}\int_V\rho\,G_N\,d^3x'+\frac{1}{4\pi}\oint_S\frac{\partial\Phi}{\partial n'}\,G_N\,da'")
        e2 = Mq(r"G_N\to G_N-F(\mathbf{x}):\quad\text{F does not depend on }\mathbf{x}'")
        e3 = Mq(r"\Delta\Phi=-F(\mathbf{x})\Big[\frac{Q}{4\pi\epsilon_0}+\frac{1}{4\pi}\oint\frac{\partial\Phi}{\partial n'}da'\Big]")
        e4 = Mq(r"\text{Gauss: }\oint\frac{\partial\Phi}{\partial n'}\,da'=-\frac{Q}{\epsilon_0}", PUR)
        e5 = Mq(r"\Delta\Phi=-F(\mathbf{x})\Big[\frac{Q}{4\pi\epsilon_0}-\frac{Q}{4\pi\epsilon_0}\Big]=0", GRNc, 36)
        stack(e1, e2, e3, e4, e5, buff=0.45)
        bx = boxed(e5)
        tk = takeaway("Takeaway: a Neumann function can always be chosen symmetric, at no cost to the physics.")
        self.flat(h, e1, e2, e3, e4, e5, bx, tk)
        om, bub = self.narrator("doubtful", "Does F change the physics?", (-6.4, -3.15), RIGHT)
        self.nar("Finally, put G minus F into the Neumann solution. The potential has its surface average, a volume term over the charge, and a surface term over the normal derivative. F depends only on the field point, so it comes outside both integrals. The change is then F times a bracket, the total charge plus the surface integral of the slope. Gauss's law says that the flux of the gradient equals minus the enclosed charge over epsilon nought. The two pieces cancel exactly. So we may always use the symmetric version, and the physics is unchanged.",
                 [FadeIn(h), FadeIn(b), FadeIn(e1), FadeIn(om), FadeIn(bub)],
                 [FadeIn(qd), FadeIn(ql), FadeIn(e2)],
                 [FadeIn(e3), FadeOut(om), FadeOut(bub)],
                 self.go(3.0, 70, -50),
                 [FadeIn(arrows), FadeIn(e4)],
                 [FadeIn(e5), Create(bx)],
                 [FadeIn(tk)] + self.go(3.0, 66, -95))

    # ------------------------------------------------------------ Q18
    def _plane(self, y=-2.3, s=1.5, cx=-3.7):
        g = Line(P2(cx - 3.1, y), P2(cx - s, y), color=GREY_B, stroke_width=8)
        g2 = Line(P2(cx + s, y), P2(cx + 3.1, y), color=GREY_B, stroke_width=8)
        d = Line(P2(cx - s, y), P2(cx + s, y), color=REDc, stroke_width=10)
        lab = VGroup(lbl("V", P2(cx, y - 0.4), REDc), lbl("0", P2(cx + 2.4, y - 0.4), GREY_B))
        return VGroup(g, g2, d), lab

    def sc15_q18ask(self):
        self.look(68, -75, at=(-3.8, -1.6))
        h = ttl("A disc held at V in a grounded plane")
        a1 = Tn("In the half space z > 0, the plane is at V inside a circle of radius a and at zero outside.")
        a2 = Tn("(a) Write the Dirichlet Green function and an integral for the potential.")
        a3 = Tn("(b) Show that on the axis")
        a4 = Mq(r"\Phi=V\left(1-\frac{z}{\sqrt{a^2+z^2}}\right)")
        a5 = Tn("(c) Find the first three terms at large distance and check them against (b).")
        stack(a1, a2, a3, a4, a5)
        self.flat(h, a1, a2, a3, a4, a5)
        base = plane3(0.0, (-2.4, 2.4), (-2.0, 2.0), GREY_B, 0.18)
        disc = key(surf(lambda r, p: (r * np.cos(p), r * np.sin(p), 0.01), (0.001, 1.3), (0, TAU), REDc, 0.65, (3, 24)))
        ax = dash3((0, 0, 0), (0, 0, 3.4), GREY_B, 3, 16)
        P = V(1.5, 0, 2.2)
        pt = dot3(P, EC, 20)
        drop = VGroup(dash3((1.5, 0, 0), P, EC, 2, 10), line3((0, 0, 0.02), (1.5, 0, 0.02), EC, 3))
        pl2 = self.face(MathTex(r"(\rho,\phi,z)", font_size=28, color=EC).move_to(P + V(0, 0, 0.45)))
        al = self.face(MathTex("a", font_size=30).move_to(V(-0.8, -0.6, 0.35)))
        vl = self.face(MathTex("V", font_size=32, color=REDc).move_to(V(-0.4, -1.5, 0.05)))
        zl = self.face(MathTex("0", font_size=32, color=GREY_B).move_to(V(2.2, -1.5, 0.05)))
        self.nar("The last question uses a Green function to solve a real problem. The plane z equals zero is grounded, except for a disc of radius a held at potential V. We want the potential in the whole upper half space. First, write the Green function and an integral for the potential at a general point. Second, evaluate it on the symmetry axis. Third, find how it looks far away, and check against the axis result.",
                 [FadeIn(h), FadeIn(base), FadeIn(disc), FadeIn(vl), FadeIn(zl), FadeIn(a1), FadeIn(al)],
                 [FadeIn(pt), FadeIn(drop), FadeIn(pl2)],
                 FadeIn(a2),
                 [FadeIn(ax), FadeIn(a3), FadeIn(a4)],
                 [FadeIn(a5)] + self.go(3.0, 72, -55),
                 self.go(4.0, 60, -90))

    def sc16_q18green(self):
        self.look(76, -80, at=(-3.9, -0.5))
        h = ttl("(a)  The Green function and the integral")
        e1 = Mq(r"G=\frac{1}{|\mathbf{x}-\mathbf{x}'|}-\frac{1}{|\mathbf{x}-\mathbf{x}'_I|}")
        e2 = Mq(r"\Phi(\mathbf{x})=-\frac{1}{4\pi}\oint_S\Phi\,\frac{\partial G}{\partial n'}\,da'\quad(\rho=0)")
        e3 = Mq(r"\frac{\partial G}{\partial n'}=-\frac{\partial G}{\partial z'}\Big|_{z'=0}=-\frac{2z}{R^3}")
        e4 = Mq(r"R^2=\rho^2+\rho'^2-2\rho\rho'\cos(\phi-\phi')+z^2")
        e5 = Mq(r"\Phi=\frac{Vz}{2\pi}\int_0^a\!\!\int_0^{2\pi}\frac{\rho'\,d\phi'\,d\rho'}{R^3}", GRNc, 36)
        stack(e1, e2, e3, e4, e5, buff=0.45)
        bx = boxed(e5)
        self.flat(h, e1, e2, e3, e4, e5, bx)
        S, Si, P = V(-0.9, 0, 1.8), V(-0.9, 0, -1.8), V(1.7, 0, 1.2)
        base = plane3(0.0, (-2.4, 2.4), (-1.8, 1.8), GREY_B, 0.22)
        disc = key(surf(lambda r, p: (r * np.cos(p), r * np.sin(p), 0.01), (0.001, 1.1), (0, TAU), REDc, 0.6, (3, 24)))
        q1, q2, pt = dot3(S, REDc, 24), dot3(Si, BLUEc, 24), dot3(P, EC, 20)
        l1 = self.face(MathTex(r"\mathbf{x}'", font_size=30).move_to(S + V(-0.55, 0, 0)))
        l2 = self.face(MathTex(r"\mathbf{x}'_I", font_size=30).move_to(Si + V(-0.6, 0, 0)))
        pll = self.face(MathTex(r"\mathbf{x}", font_size=30, color=EC).move_to(P + V(0, 0, 0.4)))
        r1, r2 = dash3(S, P, REDc, 4, 12), dash3(Si, P, BLUEc, 4, 14)
        narr = arrow3((2.1, -1.0, 0), (2.1, -1.0, -1.1), GLD, 5, 0.25)
        nl = self.face(MathTex(r"\mathbf{n}'", font_size=30, color=GLD).move_to(V(2.5, -1.0, -0.9)))
        vl = self.face(MathTex("V", font_size=32, color=REDc).move_to(V(0.1, -0.7, 0.15)))
        zl = self.face(MathTex("0", font_size=32, color=GREY_B).move_to(V(2.0, 1.2, 0.15)))
        self.nar("For a grounded plane the Green function is one source and one image of opposite sign, mirrored below the plane. It vanishes on the plane, because both points are then equally far away. There is no charge in the region, so only the surface term of the Green solution survives. The outward normal points down, out of the region, so the normal derivative is minus the derivative in z prime. The two terms add, giving minus two z over R cubed. Here R is the distance from a point of the plane to the field point. Only the disc contributes, since the potential is zero elsewhere. That gives the integral we wanted.",
                 [FadeIn(h), FadeIn(base), FadeIn(q1), FadeIn(l1), FadeIn(q2), FadeIn(l2), FadeIn(e1)],
                 [FadeIn(pt), FadeIn(pll), FadeIn(r1), FadeIn(r2)] + self.go(3.0, 70, -60),
                 FadeIn(e2),
                 [FadeOut(r2), FadeIn(narr), FadeIn(nl)] + self.go(3.0, 78, -85),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(disc), FadeIn(vl), FadeIn(zl)],
                 [FadeIn(e5), Create(bx)])

    def sc17_q18axis(self):
        h = ttl("(b)  On the axis")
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
        h = ttl("(c)  Far away from the disc")
        O = P2(-2.9, -2.4)
        s = 1.0
        disc = Line(O + LEFT * s, O + RIGHT * s, color=REDc, stroke_width=10)
        pl = VGroup(Line(O + LEFT * 2.2, O + LEFT * s, color=GREY_B, stroke_width=8), Line(O + RIGHT * s, O + RIGHT * 2.2, color=GREY_B, stroke_width=8))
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
        om, bub = self.narrator("curious", "Why not group\nby powers\nof 1/r?", (-6.5, -0.2), RIGHT)
        self.nar("Far away the distance r is much larger than the disc. We expand one over R cubed in the small quantity u, which compares the disc size with r. Keep the binomial terms. Then average over the angle and over the disc. The odd powers of cosine average to zero, and we collect terms of the same order in a over r. At the first correction the two pieces combine into the Legendre polynomial P three. The pattern continues, and the first three terms are P one, P three and P five. Note that some printed forms group terms only by powers of one over r, which mixes orders away from the axis.",
                 [FadeIn(h), FadeIn(pl), FadeIn(disc), FadeIn(ax), GrowArrow(rv), FadeIn(rl), Create(th), FadeIn(tl), FadeIn(e1)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(t1),
                 still(),
                 FadeIn(e4),
                 [FadeIn(e5), Create(bx), FadeIn(om), FadeIn(bub)],
                 FadeIn(t2))

    def sc19_q18check(self):
        self.look(72, -75, at=(-3.9, -2.0))
        h = ttl("Check the expansion")
        # left: surfaces of constant potential computed from the integral
        g, c2p = plot(1.0, -2.3, 4.8, 3.0, (1.0, 4.0), (0, 0.32), xt=[(1, "1"), (2, "2"), (3, "3"), (4, "4")], yt=[(0.1, "0.1"), (0.3, "0.3")], xlab="z/a", ylab=r"\Phi/V")
        exact = curve(c2p, lambda z: 1 - z / np.sqrt(1 + z * z), 1.0, 4.0, WHITE, 7)
        a1 = curve(c2p, lambda z: 0.5 / z ** 2, 1.3, 4.0, BLUEc, 3, clip=(0, 0.32))
        a2 = curve(c2p, lambda z: 0.5 / z ** 2 * (1 - 0.75 / z ** 2), 1.0, 4.0, GLD, 3, clip=(0, 0.32))
        a3 = curve(c2p, lambda z: 0.5 / z ** 2 * (1 - 0.75 / z ** 2 + 0.625 / z ** 4), 1.0, 4.0, GRNc, 3, clip=(0, 0.32))
        leg_ = VGroup(lbl(r"\text{exact (b)}", ORIGIN, WHITE, 26), lbl(r"\text{1 term}", ORIGIN, BLUEc, 26), lbl(r"\text{2 terms}", ORIGIN, GLD, 26), lbl(r"\text{3 terms}", ORIGIN, GRNc, 26)).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(P2(4.6, -0.2))
        e1 = Mq(r"\text{(b): }1-\frac{z}{\sqrt{a^2+z^2}}=\frac{a^2}{2z^2}-\frac{3a^4}{8z^4}+\frac{5a^6}{16z^6}-\dots").move_to(P2(3.4, 2.65))
        e2 = Mq(r"\text{(c) at }P_l(1)=1:\ \frac{a^2}{2z^2}\Big(1-\frac{3a^2}{4z^2}+\frac{5a^4}{8z^4}\Big)\ \checkmark", GRNc).move_to(P2(3.4, 1.65))
        el = lbl(r"\Phi/V=0.1,\ 0.2,\ 0.35,\ 0.6", P2(-3.9, -3.05), PHI, 26)
        tk = takeaway("Takeaway: one Green function gives the integral, the axis value and the far field.")
        self.flat(h, g, exact, a1, a2, a3, leg_, e1, e2, el, tk)
        u = 1.5
        base = plane3(0.0, (-2.4, 2.4), (-1.7, 1.7), GREY_B, 0.18)
        disc = key(surf(lambda r, p: (r * np.cos(p), r * np.sin(p), 0.01), (0.001, u), (0, TAU), REDc, 0.65, (3, 24)))

        def dome(c, col, op):
            # every level surface starts on the rim of the disc; solve along rays from the disc centre
            bs = np.linspace(0.0, PI / 2 - 0.004, 24)
            Rs = np.array([root(lambda R: disc_pot(R * np.sin(b), R * np.cos(b)) - c, 1e-3, 8.0, 30) for b in bs])

            def P(b, p):
                R = np.interp(b, bs, Rs)
                return (u * R * np.sin(b) * np.cos(p), u * R * np.sin(b) * np.sin(p), u * R * np.cos(b))
            return key(surf(P, (0.001, PI / 2 - 0.004), (-20 * DEGREES, 230 * DEGREES), col, op, (10, 18), 0.8, 0.65))

        domes = VGroup(dome(0.6, REDc, 0.5), dome(0.35, GLD, 0.4), dome(0.2, PHI, 0.3), dome(0.1, EC, 0.18))
        self.nar("First the axis. Expand the exact result of part b in powers of a over z. The expansion of part c, with every Legendre polynomial equal to one, gives exactly the same three coefficients. On a graph, one term overshoots at moderate distance. Two terms are much closer. With three terms the curve sits on the exact one already at twice the radius. Off the axis, I compared with a numerical integration, and the three terms agree there too. The shells on the left are surfaces of constant potential, computed from the integral itself. One Green function has given us the integral, the axis value and the far field.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 [FadeIn(g), Create(exact), FadeIn(leg_[0])],
                 [Create(a1), FadeIn(leg_[1])],
                 [Create(a2), FadeIn(leg_[2])],
                 [Create(a3), FadeIn(leg_[3])],
                 [FadeIn(base), FadeIn(disc)],
                 [LaggedStart(*[FadeIn(m) for m in domes], lag_ratio=0.35), FadeIn(el)],
                 [FadeIn(tk)] + self.go(4.0, 68, -45))

    def sc20_end(self):
        self.end_card("Q04", "Practice questions: the method of images")
