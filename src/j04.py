from jhelp_b import *
from three_d import ThreeD
from omega import Omega, bubble
from up3d_A import *


def ball(c, r, col=GREY_B):
    return Circle(radius=r, color=col, stroke_width=4).set_fill(GREY_D, 0.55).move_to(c)


def lines_from(charges, src, n, inside, col=EC, sgn=1, h=0.04, w=2.5, phase=0.0, r0=0.14, box=(6.9, 3.0)):
    pos = [p for p, q in charges]
    starts = [(pos[src] + r0 * P2(np.cos(a), np.sin(a)), sgn) for a in np.linspace(0, TAU, n, endpoint=False) + phase]
    return lines_vm(trace_lines(charges, starts, inside, h=h, box=box), col, w, every=3)


def sig(s, c):
    """induced density in units of -q/(4 pi a^2), s = y/a, c = cos(gamma)"""
    return (1 / s) * (1 - 1 / s ** 2) / (1 + 1 / s ** 2 - 2 * c / s) ** 1.5


class J04(ThreeD, ThreeDScene, PH):
    def clear(self, rt=0.8):
        super().clear(rt)
        cam3(self, 0, -90)

    def sc00_title(self):
        self.title_card("Topic 4", "The method of images, and Green functions from images")

    # ---------------------------------------------------------------- 2.1
    def sc01_idea(self):
        h = ttl("The method of images")
        reg = Rectangle(width=4.6, height=4.2, color=EC, stroke_width=3).set_fill(EC, 0.07).move_to(P2(-3.2, 0.0))
        rl = note("region of interest V", -3.2, 1.7, EC)
        wall = Rectangle(width=0.5, height=4.2, color=GREY_B, stroke_width=2).set_fill(GREY_D, 0.8).move_to(P2(-5.75, 0.0))
        wl = note("conductor", -5.5, -2.45)
        q = chg(P2(-4.2, 0.0), 1)
        ql = lbl("q", P2(-4.2, 0.5))
        gh = chg(P2(-6.8, 0.0), -1)
        t1 = note("point charges near conductors that are grounded or held at a fixed potential", 3.2, 2.1, WHITE, 24, 6.2)
        t2 = note("guess a few extra charges outside V that reproduce the boundary condition", 3.2, 0.55, GLD, 24, 6.2)
        t3 = E(r"\Phi_{\rm total}=\underbrace{\Phi_{\rm real}}_{\text{Poisson, inside }V}+\underbrace{\Phi_{\rm images}}_{\text{Laplace inside }V}", 3.3, -1.1, 34)
        t4 = note("so the images must sit outside V", 3.3, -2.6, GRNc, 24)
        self.nar("The formal Green function solution of the last topic needs the right Green function, and finding it is often the hard part. There are special techniques for this, and the first is the method of images. We have one or more point charges near boundary surfaces, such as conductors that are grounded or held at fixed potentials. Sometimes the geometry tells us that a few extra charges, placed outside the region of interest, will imitate the boundary condition. These are the image charges. We then throw the boundary away and solve an easier problem in a larger space. Inside the region, the potential of the real charges solves the Poisson equation. The images may only add solutions of the Laplace equation there, so they must lie outside the region.",
                 [FadeIn(h), FadeIn(reg), FadeIn(rl)],
                 [FadeIn(wall), FadeIn(wl), FadeIn(q), FadeIn(ql)],
                 FadeIn(t1),
                 FadeIn(t2),
                 [FadeOut(wl), FadeIn(gh)],
                 [FadeOut(wall), reg.animate.set_stroke(opacity=0.4)],
                 FadeIn(t3),
                 FadeIn(t4))

    def sc02_plane(self):
        cam3(self, 0, -90, -3.2, -0.2)
        h = self.fix(ttl("Charge in front of a conducting plane"))
        d = 1.5
        cq, ci = V3(d), V3(-d)
        sq = [V3(0, -2.4, -2.4), V3(0, 2.4, -2.4), V3(0, 2.4, 2.4), V3(0, -2.4, 2.4), V3(0, -2.4, -2.4)]
        plane = VGroup(surf(lambda u, v: V3(0, u, v), (-2.4, 2.4), (-2.4, 2.4), (10, 10), GREY_B, 0.35),
                       path([V3(0, -2.4, 0), V3(0, 2.4, 0)], GREY_B, 7), path(sq, GREY_B, 2))
        mid = VGroup(surf(lambda u, v: V3(0, u, v), (-2.4, 2.4), (-2.4, 2.4), (10, 10), GLD, 0.12), path(sq, GLD, 2),
                     *[path([V3(0, y, 0), V3(0, y + 0.22, 0)], GLD, 5) for y in np.arange(-2.4, 2.3, 0.4)])
        plane.important = True

        def dcol(c):
            v = (d * d / (d * d + c[1] ** 2 + c[2] ** 2)) ** 1.5
            return mix(BASE, BLUEc, v * 1.2), 0.25 + 0.6 * v

        dens = surf(lambda u, v: V3(0, u, v), (-2.4, 2.4), (-2.4, 2.4), (16, 16), GREY_B, 0.35, dcol)
        q, qi = charge(cq, 1, 0.2), charge(ci, -1, 0.2)
        l1, l2 = lab(self, "q", cq + V3(0, -0.45, -0.4)), lab(self, "-q", ci + V3(0, -0.45, -0.4))
        phi0 = lab(self, r"\Phi=0", V3(0.65, 1.7, 2.35), PUR)
        ch2 = [(P2(d, 0), 1), (P2(-d, 0), -1)]

        def flat(src, sgn, inside):
            pos = [p for p, s in ch2]
            starts = [(pos[src] + 0.14 * P2(np.cos(a), np.sin(a)), sgn) for a in np.linspace(0, TAU, 16, endpoint=False)]
            return trace_lines(ch2, starts, inside, h=0.04, box=(3.0, 2.4))

        def spin(trs, col, op):
            g = VGroup()
            for al in (0.0, PI / 2, -PI / 2):
                for tr in trs:
                    if al != 0.0 and (len(tr) < 4 or tr[len(tr) // 4][1] <= 0.02):
                        continue
                    pts = [V3(p[0], p[1] * np.cos(al), p[1] * np.sin(al)) for p in tr[::4]] + [V3(tr[-1][0], tr[-1][1] * np.cos(al), tr[-1][1] * np.sin(al))]
                    g.add(path(pts, col, 2.4, 4, op))
            return g

        right = spin(flat(0, 1, lambda p: 0.03 < p[0]), BLUEc, 1.0)
        left = spin(flat(1, -1, lambda p: p[0] < -0.03), "#FF6B6B", 0.4)
        P = V3(0, 1.8)
        r1, r2 = DashedLine(cq, P, color=WHITE), DashedLine(ci, P, color=WHITE)
        e1 = self.fix(E(r"\Phi=\frac{1}{4\pi\epsilon_0}\left(\frac{q}{r_+}-\frac{q}{r_-}\right)", 3.5, 2.2, 36))
        e2 = self.fix(E(r"r_+=r_-\ \ \text{on the midplane}", 3.5, 1.05, 34))
        e3 = self.fix(E(r"\Rightarrow\ \Phi=0\ \text{on the plane}", 3.5, 0.15, 36, GRNc))
        t = self.fix(note("the left half is fictitious: only the region in front of the plane is physical", 3.7, -1.0, GLD, 24, 6.0))
        om = self.fix(Omega("curious").scale(0.45).to_corner(DR, buff=0.3))
        bub = self.fix(bubble("Is a charge really back there?", om, font_size=22))
        self.nar("The simplest example is a point charge q in front of an infinite plane conductor held at zero potential. Our claim is that this is the same problem as two charges. We remove the conductor, and put a charge minus q at the mirror image point behind where the surface was. The potential is just the two Coulomb terms. Every point of the midplane is equally far from both charges. So the two terms cancel there, and the boundary condition is satisfied. In front of the plane the field lines meet the surface at right angles, exactly as they should on a conductor. But is there really a charge behind the plane? No. The half behind the plane is pure fiction, a tool for building the answer in front.",
                 [FadeIn(h), FadeIn(plane), FadeIn(q), FadeIn(l1), FadeIn(phi0)],
                 self.go(3.5, 66, -62),
                 [FadeOut(plane), FadeIn(mid), FadeIn(qi), FadeIn(l2)],
                 FadeIn(e1),
                 [Create(r1), Create(r2), FadeIn(e2)],
                 FadeIn(e3),
                 [FadeOut(r1), FadeOut(r2), FadeOut(mid), FadeIn(dens), cont(Create(right, lag_ratio=0.0), 3.0)],
                 [FadeIn(om), FadeIn(bub)],
                 [FadeIn(left)] + self.go(3.0, 74, -78),
                 [FadeOut(bub), FadeOut(om), FadeIn(t)])

    # ---------------------------------------------------------------- 2.2
    def _setup_sphere(self):
        O = P2(-4.2, -0.6)
        a = 1.5
        nq = P2(np.cos(0.35), np.sin(0.35))
        Q = O + 3.2 * nq
        Qi = O + (a * a / 3.2) * nq
        return O, a, nq, Q, Qi

    def sc03_sphere_setup(self):
        h = ttl("Point charge and a grounded sphere")
        O, a, nq, Q, Qi = self._setup_sphere()
        s = ball(O, a)
        dot = Dot(O, radius=0.05)
        al = VGroup(Line(O, O + a * P2(np.cos(3.5), np.sin(3.5)), color=GREY_B), lbl("a", O + P2(-0.8, -0.1), GREY_B))
        q = chg(Q, 1)
        ray = DashedLine(O, Q, color=GREY_B)
        ql = lbl("q", Q + P2(0.3, -0.3))
        yv = arr(O, Q, GLD, 3)
        yl = lbl(r"\mathbf{y}", O + 0.68 * (Q - O) + P2(0.1, -0.35), GLD)
        qi = chg(Qi, -1, 0.14)
        qil = lbl("q'", Qi + P2(0.05, 0.38))
        yil = lbl(r"y'", O + 0.5 * (Qi - O) + P2(0.1, -0.3), BLUEc)
        P = O + 2.9 * P2(np.cos(1.2), np.sin(1.2))
        pv = arr(O, P, EC, 3)
        pl = lbl(r"\mathbf{x}", P + P2(0.25, 0.1), EC)
        nv = arr(O, O + 0.75 * P2(np.cos(1.2), np.sin(1.2)), WHITE, 5, 0.18)
        nl = lbl(r"\mathbf{n}", O + P2(-0.1, 0.85), WHITE)
        npv = arr(O, O + 0.75 * nq, WHITE, 5, 0.18)
        npl = lbl(r"\mathbf{n}'", O + P2(0.95, 0.0), WHITE)
        X_ = 3.1
        e0 = E(r"\text{want:}\ \ \Phi(|\mathbf{x}|=a)=0", X_, 2.4, 34, PUR)
        e1 = E(r"\Phi(\mathbf{x})=\frac{q/4\pi\epsilon_0}{|\mathbf{x}-\mathbf{y}|}+\frac{q'/4\pi\epsilon_0}{|\mathbf{x}-\mathbf{y}'|}", X_, 1.0, 34)
        e2 = E(r"\Phi(\mathbf{x})=\frac{q/4\pi\epsilon_0}{|x\mathbf{n}-y\mathbf{n}'|}+\frac{q'/4\pi\epsilon_0}{|x\mathbf{n}-y'\mathbf{n}'|}", X_, -0.6, 34)
        e3 = E(r"\Phi(x{=}a)=\frac{q/4\pi\epsilon_0}{a\left|\mathbf{n}-\frac{y}{a}\mathbf{n}'\right|}+\frac{q'/4\pi\epsilon_0}{y'\left|\mathbf{n}'-\frac{a}{y'}\mathbf{n}\right|}", X_, -2.4, 34)
        self.nar("Now a case with a less obvious answer: a point charge q outside a grounded conducting sphere of radius a. The charge sits at the position y, measured from the center of the sphere. We want the potential that vanishes everywhere on the surface. By symmetry, if one image is enough, it lies on the ray from the center to the charge. The charge is outside, so the image q prime must be inside, at a distance y prime. The potential at any point x is then the sum of the two Coulomb potentials. Write x as its length times a unit vector n, and both positions along the unit vector n prime. Now set x equal to a. Factor a out of the first denominator, and y prime out of the second.",
                 [FadeIn(h), FadeIn(s), FadeIn(dot), FadeIn(al), FadeIn(q), FadeIn(ql)],
                 [GrowArrow(yv), FadeIn(yl)],
                 FadeIn(e0),
                 [FadeOut(yv), FadeOut(yl), Create(ray)],
                 [FadeIn(qi), FadeIn(qil), FadeIn(yil)],
                 [GrowArrow(pv), FadeIn(pl), FadeIn(e1)],
                 [GrowArrow(nv), GrowArrow(npv), FadeIn(nl), FadeIn(npl), FadeIn(e2)],
                 still(),
                 FadeIn(e3))

    def sc04_solve(self):
        h = ttl("Choosing the image")
        a1 = E(r"\left|\mathbf{n}-c\,\mathbf{n}'\right|^2=1+c^2-2c\,\mathbf{n}\cdot\mathbf{n}'=\left|\mathbf{n}'-c\,\mathbf{n}\right|^2", 3.2, 2.45, 32)
        a2 = E(r"\frac{q}{a}=-\frac{q'}{y'}\,,\qquad \frac{y}{a}=\frac{a}{y'}", 3.2, 1.2, 36)
        a3 = E(r"q'=-\frac{a}{y}\,q\,,\qquad y'=\frac{a^2}{y}", 3.2, -0.2, 38, GRNc)
        bx = boxed(a3)
        r = E(r"\text{e.g. }y=2a:\ \ q'=-\tfrac12 q,\ \ y'=\tfrac12 a", 3.2, -1.45, 30, GLD)
        t = note("closer charge: the image grows and moves out toward the surface", 3.2, -2.55, GREY_B, 23, 6.4)
        O = P2(-4.3, -0.3)
        a = 1.5
        Y = ValueTracker(2.0)
        s = ball(O, a)
        axis = DashedLine(O, O + RIGHT * 4.0, color=GREY_D)
        q = always_redraw(lambda: chg(O + RIGHT * a * Y.get_value(), 1, 0.2))
        qi = always_redraw(lambda: chg(O + RIGHT * a / Y.get_value(), -1, 0.22 * np.sqrt(1 / Y.get_value())))
        tq = lbl("q", O + P2(2.0 * a, 0.5))
        tqi = lbl("q'", O + P2(a / 2.0, 0.5))
        rd = VGroup(MathTex(r"|q'/q|=", font_size=34), DecimalNumber(1 / 2.0, num_decimal_places=2, font_size=34, color=GLD)).arrange(RIGHT).move_to(O + DOWN * 2.3)
        rd[1].add_updater(lambda m: m.set_value(1 / Y.get_value()).next_to(rd[0], RIGHT))
        self.nar("The potential must vanish for every direction n. The two absolute values look different, but look at the square of each. The dot product of n and n prime enters both in the same way, so they are equal when the two coefficients are equal. Then the sum is zero for all angles if q over a equals minus q prime over y prime, and y over a equals a over y prime. Solving these gives the image: q prime is minus a over y times q, placed at a squared over y. For a charge at twice the radius, the image is half as strong and halfway out. Now bring the charge closer. The image grows and moves outward from the center. When q is just outside the surface, the image is nearly equal and opposite, just beneath the surface.",
                 [FadeIn(h), FadeIn(s), FadeIn(axis), FadeIn(q), FadeIn(qi), FadeIn(tq), FadeIn(tqi), FadeIn(rd)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 [FadeIn(a3), Create(bx)],
                 FadeIn(r),
                 [FadeOut(tq), FadeOut(tqi), cont(ApplyMethod(Y.set_value, 1.6), 3.0)],
                 [FadeIn(t)],
                 cont(ApplyMethod(Y.set_value, 1.06), 3.5))
        q.clear_updaters()
        qi.clear_updaters()
        rd[1].clear_updaters()

    def sc05_sigma(self):
        h = ttl("The induced surface charge")
        e1 = E(r"\sigma=-\epsilon_0\left.\frac{\partial\Phi}{\partial x}\right|_{x=a}", -3.4, 2.45, 34)
        e2 = E(r"\Phi=\frac{q}{4\pi\epsilon_0}\left[\frac{1}{D_1}-\frac{a/y}{D_2}\right]", 3.3, 2.45, 32)
        e3 = E(r"D_1^2=x^2+y^2-2xy\cos\gamma", -3.4, 1.25, 30)
        e4 = E(r"D_2^2=x^2+\frac{a^4}{y^2}-2x\frac{a^2}{y}\cos\gamma", 3.3, 1.25, 30)
        e5 = E(r"\text{at }x=a:\qquad D_2=\frac{a}{y}\,D_1", 0, 0.2, 30, GLD, 12)
        e6 = E(r"\left.\frac{\partial\Phi}{\partial x}\right|_{a}=\frac{q}{4\pi\epsilon_0}\,\frac{(-a+y\cos\gamma)+(y^2/a-y\cos\gamma)}{D_1^3}", 0, -0.95, 30, WHITE, 12)
        e7 = E(r"\sigma=-\frac{q}{4\pi a^2}\left(\frac{a}{y}\right)\frac{1-\dfrac{a^2}{y^2}}{\left(1+\dfrac{a^2}{y^2}-2\dfrac{a}{y}\cos\gamma\right)^{3/2}}", 0, -2.65, 32, GRNc, 12)
        self.nar("With the image in hand we go back to the real problem. The surface charge density follows from the normal derivative of the potential at the sphere. Let gamma be the angle between x and y. The potential has two terms, with distances D one and D two. The first distance is the usual law of cosines. The second uses the image distance a squared over y. On the surface these are proportional: D two is a over y times D one. Differentiate both terms in x, set x equal to a, and the two cosine pieces cancel. What remains is y squared minus a squared, over a times D one cubed. Multiplying by minus epsilon zero gives the induced density, written with the ratio a over y.",
                 FadeIn(h),
                 FadeIn(e1),
                 still(),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 FadeIn(e5),
                 FadeIn(e6),
                 still(),
                 [FadeIn(e7), Create(boxed(e7))])

    def sc06_sigma_plot(self):
        cam3(self, 0, -90, 4.1, -0.35)
        h = self.fix(ttl("Where the charge gathers"))
        g, c2p = plot(-6.0, -2.6, 5.4, 4.7, (0, PI), (0, 3.2),
                      xt=[(PI / 2, r"\pi/2"), (PI, r"\pi")], yt=[(1, "1"), (2, "2"), (3, "3")],
                      xlab=r"\gamma", ylab=r"4\pi a^2\sigma/(-q)")
        self.fix(g)
        c2 = self.fix(curve(c2p, lambda t: sig(2, np.cos(t)), 0, PI, EC, 4))
        c4 = self.fix(curve(c2p, lambda t: sig(4, np.cos(t)), 0, PI, GLD, 4))
        l2 = self.fix(lbl("y/a=2", c2p(0.95, 2.1), EC))
        l4 = self.fix(lbl("y/a=4", c2p(0.45, 0.82), GLD))
        a = 1.15
        O = V3()
        cq = V3(-2 * a)
        s = ball3(O, a, op=0.5, axis="x", res=(14, 20))

        def dcol(c):
            v = sig(2, -c[0] / np.linalg.norm(c)) / 3.0
            return mix(BASE, BLUEc, v ** 0.5 * 1.05), 0.35 + 0.6 * v ** 0.5

        painted = ball3(O, a, dcol, axis="x", res=(16, 24))
        painted.important = True
        q = charge(cq, 1, 0.17)
        F = coul([(cq, 1.0), (V3(-a / 2), -0.5)])
        fl = VGroup()
        for u in fib(30):
            pts = trace(F, cq + 0.2 * u, 1, 0.05, 260, lambda p: np.linalg.norm(p) < a + 0.03 or np.linalg.norm(p) > 2.75, 4)
            fl.add(path(pts, BLUEc, 2.0, 4, 0.9))
        t1 = self.fix(note("field lines for y = 2a, computed in three dimensions", 3.7, -3.4, GREY_B, 20, 7.0))
        self.nar("Here is that density, plotted against the angle gamma in units of minus q over four pi a squared. For a charge at twice the radius it peaks at three, right under the charge. Move the charge to four radii, and the distribution is much flatter and weaker. The picture on the right shows the field lines for the closer case. Half of them end on the sphere, mostly on its near side, and the rest escape to infinity. The shading on the sphere shows how strongly the negative charge is concentrated on the side facing the charge.",
                 [FadeIn(h), FadeIn(g)],
                 [cont(Create(c2), 3.0), FadeIn(l2)],
                 [cont(Create(c4), 3.0), FadeIn(l4)],
                 [FadeIn(s), FadeIn(q), FadeIn(t1)],
                 [cont(Create(fl, lag_ratio=0.0), 3.5)] + self.go(3.5, 70, -100),
                 [FadeOut(s), FadeIn(painted)] + self.go(3.5, 72, -128))

    def sc07_total(self):
        h = ttl("Total induced charge")
        e1 = E(r"Q_{\rm ind}=\oint\sigma\,da=2\pi a^2\int_{-1}^{1}\sigma(\mu)\,d\mu\,,\qquad\mu=\cos\gamma", 0, 2.3, 36, WHITE, 12)
        e2 = E(r"=-\frac{q}{4\pi a}\,(y^2-a^2)\,2\pi a^2\int_{-1}^{1}\frac{d\mu}{(a^2+y^2-2ay\mu)^{3/2}}", 0, 0.9, 36, WHITE, 12)
        e3 = E(r"\int_{-1}^{1}\frac{d\mu}{(a^2+y^2-2ay\mu)^{3/2}}=\frac{1}{ay}\left[\frac{1}{y-a}-\frac{1}{y+a}\right]=\frac{2}{y(y^2-a^2)}", 0, -0.6, 36, GLD, 12)
        e4 = E(r"Q_{\rm ind}=-\frac{a}{y}\,q=q'", 0, -2.1, 46, GRNc)
        t = note("Gauss: the sphere must look like the image charge from outside", 0, -3.3, GREY_B, 22, 13)
        self.nar("How much charge is on the sphere in total? Integrate sigma over the surface, using the cosine of gamma as the variable. Pull out everything that does not depend on the angle. The remaining integral is elementary: its antiderivative is one over the distance, divided by a y. The two limits give one over y minus a, minus one over y plus a. Putting it together, the total induced charge is minus a over y times q. That is exactly the image charge, as Gauss's law says it must be.",
                 [FadeIn(h)],
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 still(),
                 [FadeIn(e4), Create(boxed(e4))],
                 FadeIn(t))

    def sc08_force_image(self):
        h = ttl("Force on the charge: from the image")
        O = P2(-4.6, 1.2)
        a = 1.0
        s = ball(O, a)
        cq, ci = O + RIGHT * 2.4, O + RIGHT * a / 2.4
        q, qi = chg(cq, 1), chg(ci, -1, 0.14)
        br = BraceBetweenPoints(ci + DOWN * 1.05, cq + DOWN * 1.05, DOWN, color=GREY_B)
        bl = lbl(r"y-y'=y\left(1-\frac{a^2}{y^2}\right)", br.get_bottom() + DOWN * 0.45, GLD, 30)
        fa = arr(cq + UP * 0.35, cq + UP * 0.35 + LEFT * 1.0, GRNc, 6, 0.22)
        e1 = E(r"|\mathbf{F}|=\frac{1}{4\pi\epsilon_0}\,\frac{|q\,q'|}{(y-y')^2}", 3.3, 2.2, 36)
        e2 = E(r"|\mathbf{F}|=\frac{1}{4\pi\epsilon_0}\,\frac{q^2}{a^2}\left(\frac{a}{y}\right)^{3}\left(1-\frac{a^2}{y^2}\right)^{-2}", 3.3, 0.7, 34, GRNc)
        e3 = E(r"y\gg a:\quad |\mathbf{F}|\simeq\frac{q^2 a}{4\pi\epsilon_0\,y^3}", 3.3, -0.9, 34)
        e4 = E(r"y=a+d,\ d\ll a:\quad |\mathbf{F}|\simeq\frac{q^2}{16\pi\epsilon_0\,d^2}", 3.3, -2.3, 34)
        g, c2p = plot(-6.4, -3.4, 4.2, 1.8, (1, 3), (0, 2.2), xt=[(2, "2"), (3, "3")], xlab="y/a", ylab="F")
        c = curve(c2p, lambda s_: (1 / s_ ** 3) / (1 - 1 / s_ ** 2) ** 2, 1.2, 3, EC, 4, clip=(0, 2.2))
        self.nar("Next, the force on the charge. The easiest route is to take the force between q and its image. The distance between them is y minus y prime, which is y times one minus a squared over y squared. Coulomb's law then gives an attractive force. Written out, it is q squared over a squared, times a over y cubed, divided by the square of one minus a squared over y squared. Far away the force falls as the inverse cube of the distance, because the image charge itself shrinks as one over y. Close to the surface, call the gap d. Then the force goes as the inverse square of d, like a charge facing a flat plane.",
                 [FadeIn(h), FadeIn(s), FadeIn(q), FadeIn(qi)],
                 FadeIn(e1),
                 [FadeIn(br), FadeIn(bl)],
                 [GrowArrow(fa)],
                 FadeIn(e2),
                 [FadeIn(e3), FadeIn(g), Create(c)],
                 still(),
                 FadeIn(e4))

    def sc09_force_surface(self):
        cam3(self, 0, -90, -4.3, 0.0)
        h = self.fix(ttl("Force again: pulling on the surface"))
        a = 1.5
        O = V3()
        cq = V3(2 * a)

        def rel(c):
            return (0.25 / (1.25 - c)) ** 3

        def dcol(p):
            v = rel(p[0] / np.linalg.norm(p)) ** 0.25
            return mix(BASE, BLUEc, v), 0.3 + 0.55 * v

        s = ball3(O, a, dcol, axis="x", res=(16, 24))
        q = charge(cq, 1, 0.2)
        ql = lab(self, "q", cq + V3(0, -0.35, -0.4))
        ax = DashedLine(O, cq, color=GREY_B)
        arrows = VGroup()
        for g_, n_ in ((0.0, 1), (0.33, 6), (0.62, 9), (0.92, 11)):
            for ph in np.linspace(0, TAU, n_, endpoint=False) + 0.35:
                u = V3(np.cos(g_), np.sin(g_) * np.cos(ph), np.sin(g_) * np.sin(ph))
                arrows.add(arrow(a * u, (a + 1.25 * rel(np.cos(g_))) * u, GRNc, 3.5, 0.13))
        arrows.important = True
        g0 = 0.6
        pair = VGroup(*[arrow(a * V3(np.cos(g0), s_ * np.sin(g0)), (a + 0.75) * V3(np.cos(g0), s_ * np.sin(g0)), GLD, 6, 0.18) for s_ in (1, -1)])
        gl = VGroup(DashedLine(O, a * V3(np.cos(g0), np.sin(g0)), color=GLD), lab(self, r"\gamma", V3(0.75, 0.22, 0), GLD))
        dFl = self.fix(lbl(r"d\mathbf{F}=\frac{\sigma^2}{2\epsilon_0}\,da\,\mathbf{n}", P2(-4.5, 2.45), GRNc, 30))
        sc_ = self.fix(note("green arrow length: pull per unit area", -3.9, -3.05, GREY_B, 20, 6.0))
        e1 = self.fix(E(r"|\mathbf{F}|=\frac{q^2}{32\pi^2\epsilon_0a^2}\left(\frac{a}{y}\right)^{2}\left(1-\frac{a^2}{y^2}\right)^{2}I", 3.1, 2.35, 32))
        e2 = self.fix(E(r"I=\int\frac{\cos\gamma\;d\Omega}{\left(1+\alpha^2-2\alpha\cos\gamma\right)^{3}}\,,\qquad\alpha=\frac{a}{y}", 3.1, 1.05, 32))
        e3 = self.fix(E(r"w=1+\alpha^2-2\alpha\cos\gamma", 3.1, -0.15, 30, GLD))
        e4 = self.fix(E(r"I=\frac{\pi}{2\alpha^2}\int_{(1-\alpha)^2}^{(1+\alpha)^2}\left(\frac{1+\alpha^2}{w^3}-\frac{1}{w^2}\right)dw", 3.1, -1.25, 30))
        e5 = self.fix(E(r"I=\frac{8\pi\alpha}{(1-\alpha^2)^4}", 3.1, -2.45, 34))
        e6 = self.fix(E(r"|\mathbf{F}|=\frac{q^2}{4\pi\epsilon_0a^2}\,\frac{\alpha^3}{(1-\alpha^2)^2}\quad\text{same as the image result}", 0.6, -3.35, 32, GRNc, 8))
        self.nar("There is a second way, which uses the real induced charge and no image. Each element of the conducting surface feels an outward force, sigma squared over two epsilon zero per unit area. By symmetry only the component along the line to q survives, which brings in the cosine of gamma. So the total force on the sphere, equal and opposite to the force on q, is an integral over solid angle. Call a over y alpha, and call the integral I. Substitute w for the quantity inside the bracket. The integral turns into two simple powers of w. Evaluating them gives eight pi alpha, over one minus alpha squared to the fourth. Inserted into the force, this reproduces the image result exactly.",
                 [FadeIn(h), FadeIn(s), FadeIn(q), FadeIn(ql), FadeIn(ax)],
                 [FadeIn(arrows), FadeIn(dFl), FadeIn(sc_)] + self.go(4.0, 68, -62),
                 [FadeIn(pair), FadeIn(gl)] + self.go(3.0, 30, -90),
                 [FadeIn(e1)] + self.go(3.0, 65, -70),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 FadeIn(e5),
                 [FadeOut(sc_), FadeIn(e6)])

    def sc10_inside(self):
        cam3(self, 0, -90, -4.5, -0.1)
        h = self.fix(ttl("The charge inside the sphere"))
        a = 1.9
        y = 0.5 * a
        cq, ci = V3(y), V3(2 * a)

        def dcol(p):
            v = (a * a - y * y) / (a * a + y * y - 2 * a * y * p[0] / np.linalg.norm(p)) ** 1.5
            v = (v / ((a + y) / (a - y) ** 2)) ** 0.5
            return mix(BASE, BLUEc, v * 1.1), 0.35 + 0.55 * v

        low = (PI / 2 + 0.001, PI - 0.001)
        bowl = ball3(V3(), a, op=0.35, th=low, res=(8, 28))
        painted = ball3(V3(), a, dcol, th=low, res=(8, 28))
        painted.important = True
        rim = path([a * V3(np.cos(t), np.sin(t)) for t in np.linspace(0, TAU, 81)], GREY_B, 7)
        q = charge(cq, 1, 0.17)
        qi = charge(ci, -1, 0.26)
        ql = lab(self, "q", cq + V3(0.1, 0.35, 0.4))
        qil = lab(self, "q'", ci + V3(0, -0.6))
        ch = [(P2(y, 0), 1.0), (P2(2 * a, 0), -2.0)]
        starts = [(P2(y, 0) + 0.14 * P2(np.cos(t), np.sin(t)), 1) for t in np.linspace(0, TAU, 16, endpoint=False) + 0.05]
        trs = trace_lines(ch, starts, lambda p: np.linalg.norm(p[:2]) < a - 0.02, h=0.04, box=(6.9, 2.8))
        fl = VGroup()
        for al in (0.0, -PI / 4, -PI / 2, -3 * PI / 4):
            for tr in trs:
                if len(tr) < 5 or (al != 0.0 and tr[len(tr) // 2][1] <= 0.02):
                    continue
                sel = tr[::5] + [tr[-1]]
                fl.add(path([V3(p[0], p[1] * np.cos(al), p[1] * np.sin(al)) for p in sel], BLUEc, 2.4, 4))
        e1 = self.fix(E(r"y<a:\qquad q'=-\frac{a}{y}q,\quad y'=\frac{a^2}{y}>a", 4.0, 2.1, 34, WHITE, 6.0))
        e2 = self.fix(E(r"\begin{array}{c}\sigma:\ \text{the normal is now inward,}\\ \text{so the sign of }\partial\Phi/\partial x\text{ flips}\end{array}", 4.0, 0.8, 30, WHITE, 6.0))
        e3 = self.fix(E(r"Q_{\rm ind}=-q\quad\text{for every }y", 4.0, -0.35, 40, GRNc))
        t = self.fix(note("drawn: y = a/2, image at 2a with charge -2q", -4.3, -3.4, GLD, 22, 6.0))
        om = self.fix(Omega("curious").scale(0.45).to_corner(DR, buff=0.3))
        bub = self.fix(bubble("Move q. New total?", om, font_size=22))
        self.nar("Everything so far assumed the charge is outside. The same formulas hold when q is inside a grounded spherical cavity. Then y is less than a, so the image lies outside, at a squared over y, and is larger than q. The only change is in the surface density. The normal out of the conductor now points radially inward, which flips the sign of the derivative. The density varies with angle much as before. But does the total induced charge change when the charge moves? No. It is exactly minus q, wherever the charge sits, because the conductor must cancel its flux.",
                 [FadeIn(h), FadeIn(bowl), FadeIn(rim), FadeIn(q), FadeIn(ql)],
                 [FadeIn(t)] + self.go(3.0, 48, -96),
                 [FadeIn(e1), FadeIn(qi), FadeIn(qil)],
                 cont(Create(fl, lag_ratio=0.0), 3.0),
                 FadeIn(e2),
                 [FadeOut(bowl), FadeIn(painted)] + self.go(3.5, 55, -118),
                 [FadeIn(om), FadeIn(bub)],
                 [FadeOut(bub), om.to_pose("happy")],
                 [FadeIn(e3)] + self.go(3.0, 45, -75))

    # ---------------------------------------------------------------- 2.3
    def sc11_charged(self):
        h = ttl("Charged, insulated sphere")
        O = P2(-4.2, -0.3)
        a = 1.4
        s = ball(O, a)
        cq = O + RIGHT * 3.0
        q = chg(cq, 1)
        near = VGroup(*[chg(O + 1.4 * P2(np.cos(t), np.sin(t)), -1, 0.11) for t in np.linspace(-0.8, 0.8, 5)])
        gnd = VGroup(Line(O + DOWN * a, O + DOWN * 2.3, color=WHITE), *[Line(O + P2(-w, y), O + P2(w, y), color=GREY_B) for w, y in [(0.35, -2.3), (0.23, -2.45), (0.1, -2.6)]])
        extra = VGroup(*[chg(O + 1.4 * P2(np.cos(t), np.sin(t)), 1, 0.11) for t in np.linspace(0, TAU, 12, endpoint=False) + PI / 12])
        s1 = note("1. ground it: charge q' = -aq/y is induced", 3.0, 2.3, WHITE, 24, 10.0)
        s2 = note("2. cut the ground wire", 3.0, 1.55, WHITE, 24, 10.0)
        s3 = note("3. add the charge Q - q', total is now Q", 3.0, 0.8, WHITE, 24, 10.0)
        s4 = note("the added charge spreads uniformly: it acts like a point charge at the center", 3.0, -0.25, GLD, 24, 6.6)
        e = E(r"\Phi=\frac{1}{4\pi\epsilon_0}\left[\frac{q}{|\mathbf{x}-\mathbf{y}|}-\frac{aq}{y\left|\mathbf{x}-\frac{a^2}{y^2}\mathbf{y}\right|}+\frac{Q+\frac{a}{y}q}{|\mathbf{x}|}\right]", 2.7, -2.1, 34, GRNc, 8.0)
        self.nar("Now let the sphere be insulated and carry a total charge Q. We build the solution by superposition, and it helps to think of it as an experiment. First ground the sphere. The charge q prime is induced, and it sits on the surface in equilibrium under all the forces. Then disconnect the ground wire. Now add to the sphere the amount Q minus q prime, which brings its total up to Q. The forces from the point charge are already balanced by q prime. So the added charge spreads itself uniformly over the surface. Outside, a uniform shell acts like a point charge at the center. Adding that term to the grounded solution gives the potential.",
                 [FadeIn(h), FadeIn(s), FadeIn(q)],
                 still(),
                 [FadeIn(gnd), FadeIn(s1)],
                 FadeIn(near),
                 [FadeOut(gnd), FadeIn(s2)],
                 [FadeIn(extra), FadeIn(s3)],
                 still(),
                 still(),
                 FadeIn(s4),
                 FadeIn(e))

    def sc12_force(self):
        h = ttl("The force on q")
        e1 = E(r"\text{center charge }Q-q':\qquad F_1=\frac{q\,(Q+aq/y)}{4\pi\epsilon_0\,y^2}", 0, 2.3, 36, WHITE, 12)
        e2 = E(r"\text{image }q':\qquad F_2=\frac{q\,q'}{4\pi\epsilon_0\,(y-y')^2}=-\frac{q^2\,a\,y}{4\pi\epsilon_0\,(y^2-a^2)^2}", 0, 0.8, 36, WHITE, 12)
        e3 = E(r"\frac{a}{y}-\frac{a y^3}{(y^2-a^2)^2}=-\frac{a^3(2y^2-a^2)}{y\,(y^2-a^2)^2}", 0, -0.7, 34, GLD, 12)
        e4 = E(r"\mathbf{F}=\frac{1}{4\pi\epsilon_0}\frac{q}{y^2}\left[Q-\frac{qa^3(2y^2-a^2)}{y(y^2-a^2)^2}\right]\frac{\mathbf{y}}{y}", 0, -2.3, 40, GRNc, 12)
        t = note("y much larger than a: ordinary Coulomb law between two small charged bodies", 0, -3.45, GREY_B, 22, 13)
        self.nar("The force on q follows directly from Coulomb's law, and it points along the radius. There are two contributions. The first is from the central charge, Q minus q prime. The second is from the image, which attracts. Combine the two terms that carry an extra q, using a common denominator. The result is a plain Coulomb force from Q, minus a correction from the induced charge. Far from the sphere the correction dies away quickly, and we get the usual law for two small charged bodies.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4), Create(boxed(e4))],
                 FadeIn(t))

    def sc13_force_plot(self):
        h = ttl("Attraction close in")
        g, c2p = plot(-6.2, -3.0, 6.4, 5.2, (1, 5), (-4, 4),
                      xt=[(2, "2"), (3, "3"), (4, "4"), (5, "5")], yt=[(-3, "-3"), (-1, "-1"), (1, "1"), (3, "3")],
                      xlab="y/a", ylab=r"4\pi\epsilon_0 F y^2/q^2")
        cs = VGroup()
        labs = VGroup()
        for Q, col in [(3, GLD), (1, GRNc), (0, EC), (-1, BC)]:
            cs.add(curve(c2p, lambda s, Q=Q: Q - (2 * s * s - 1) / (s * (s * s - 1) ** 2), 1.15, 5, col, 4, 400, clip=(-4, 4)))
            labs.add(lbl("Q/q=%d" % Q, c2p(4.4, Q + (0.42 if Q >= 0 else -0.42)), col, 26))
        up = lbl(r"\text{repulsion}", c2p(2.2, 3.7), GREY_B, 26)
        dn = lbl(r"\text{attraction}", c2p(2.6, -3.6), GREY_B, 26)
        t1 = note("uncharged or oppositely charged sphere: always attracted", 4.3, 2.45, WHITE, 22, 4.8)
        t2 = note("like charges: repelled far away, still attracted very close", 4.3, 0.95, GLD, 22, 4.8)
        t3 = E(r"Q\gg q:\ \ y_0\simeq a\left(1+\tfrac12\sqrt{q/Q}\right)", 4.2, -0.4, 32, GRNc, 5.2)
        t4 = E(r"y=a+d:\ \ Q\approx\frac{qa^2}{4d^2}", 4.2, -1.6, 32, WHITE, 5.0)
        t5 = note("the zero-force point is unstable", 4.2, -2.6, GREY_B, 23, 4.8)
        z = 3.0
        lo, hi = 1.01, 3.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if z - (2 * mid * mid - 1) / (mid * (mid * mid - 1) ** 2) > 0:
                hi = mid
            else:
                lo = mid
        dot = Dot(c2p(lo, 0), radius=0.1, color=WHITE)
        om = Omega("surprised").scale(0.45).to_corner(DR, buff=0.3)
        bub = bubble("Like charges can attract?", om, font_size=22)
        self.nar("This graph shows the force, with the inverse square behavior divided out. Positive values mean repulsion and negative values mean attraction. Here are four ratios of the sphere charge to the point charge. If the sphere is uncharged, or charged oppositely to q, the force is attractive at every distance. If the charges have the same sign, they repel far away. Can like charges really attract? Yes, because close enough to the surface the curve always dives into attraction. So there is a point of zero force. When Q is much larger than q it lies very near the sphere. Put y equal to a plus d in the bracket and keep the leading term. Setting it to zero gives d as half of a times the square root of q over Q. Push q either way and it moves further away from that point, so the balance is unstable.",
                 [FadeIn(h), FadeIn(g)],
                 [FadeIn(up), FadeIn(dn)],
                 cont(LaggedStart(*[Create(c) for c in cs], lag_ratio=0.3), 4.0),
                 [FadeIn(labs), FadeIn(t1)],
                 FadeIn(t2),
                 [FadeIn(om), FadeIn(bub)],
                 [FadeOut(bub), om.to_pose("happy")],
                 [FadeOut(om), FadeIn(dot)],
                 FadeIn(t3),
                 FadeIn(t4),
                 still(),
                 FadeIn(t5))

    def sc14_remark(self):
        h = ttl("Why charge stays on a surface")
        surf = Rectangle(width=12, height=1.6, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.7).move_to(P2(0, -2.0))
        cs = VGroup(*[chg(P2(x, -1.05), -1, 0.17) for x in np.arange(-5.4, 5.5, 1.2) if abs(x - 0.6) > 0.3])
        lone = chg(P2(0.6, -1.05), -1, 0.2)
        img = chg(P2(0.6, -2.0), 1, 0.2)
        push = VGroup(arr(P2(0.95, -0.45), P2(0.95, 0.55), BC, 5), lbl(r"\text{repulsion by its neighbours}", P2(3.7, 0.1), BC, 30))
        pull = arr(P2(0.25, -0.35), P2(0.25, -1.3), GRNc, 6)
        pl = lbl(r"\text{image attraction}", P2(-1.9, -0.35), GRNc, 30)
        t = note("work function of a metal: largely the work done against this image force", 0, 2.3, GLD, 24, 13.5)
        self.nar("This example also answers an old puzzle. Excess charge on a conductor repels itself, so why does it not simply leave the surface? Take one element of charge and try to pull it away. As soon as it leaves, the rest of the surface responds, and it is attracted back by its own image. With enough work, the charge can still be carried off to infinity. For an electron in a metal, the work function is in large part the work done against this image force.",
                 [FadeIn(h), FadeIn(surf), FadeIn(cs), FadeIn(lone)],
                 FadeIn(push),
                 ApplyMethod(lone.move_to, P2(0.6, -0.4)),
                 [FadeIn(img), GrowArrow(pull), FadeIn(pl)],
                 [FadeOut(push), FadeOut(pull), FadeOut(pl), cont(ApplyMethod(lone.move_to, P2(0.6, 1.5)), 2.5)],
                 FadeIn(t))

    # ---------------------------------------------------------------- 2.4
    def sc15_fixedV(self):
        h = ttl("Sphere held at a fixed potential V")
        O = P2(-4.6, 0.3)
        a = 1.2
        s = ball(O, a)
        cq = O + RIGHT * 2.6
        q = chg(cq, 1)
        bat = VGroup(Line(O + DOWN * a, O + DOWN * 2.2, color=WHITE), pill("battery, V", GLD, 2.2, 0.6, 22).move_to(O + DOWN * 2.5))
        e1 = E(r"\text{replace the central charge }\ Q-q'\ \to\ 4\pi\epsilon_0Va", 2.6, 2.35, 30, WHITE, 8.0)
        e2 = E(r"\Phi=\frac{1}{4\pi\epsilon_0}\left[\frac{q}{|\mathbf{x}-\mathbf{y}|}-\frac{aq}{y\left|\mathbf{x}-\frac{a^2}{y^2}\mathbf{y}\right|}\right]+\frac{Va}{|\mathbf{x}|}", 2.6, 0.95, 32, GRNc, 8.2)
        e3 = E(r"|\mathbf{x}|=a:\quad [\ldots]=0,\quad \Phi=V", 2.6, -0.45, 32, WHITE, 8.0)
        e4 = E(r"\mathbf{F}=\frac{q}{y^2}\left[Va-\frac{1}{4\pi\epsilon_0}\frac{qay^3}{(y^2-a^2)^2}\right]\frac{\mathbf{y}}{y}", 2.6, -1.85, 32, GRNc, 8.2)
        e5 = E(r"Va\gg q/4\pi\epsilon_0:\quad y_0\simeq a\left(1+\tfrac12\sqrt{q/4\pi\epsilon_0Va}\right)", 1.6, -3.3, 30, GLD, 9.0)
        self.nar("A closely related problem is a sphere held at a fixed potential V, say by a battery. The solution looks like the charged sphere. Only the charge at the center changes: it becomes four pi epsilon zero V times a. To see why, look at the surface. There the first two terms cancel each other, as in the grounded case, and the last term equals V. The force again comes from Coulomb's law with the central and image charges. For matching values of V a and Q it looks much like the charged sphere, but it approaches its large distance form more gradually. When V a is large, the unstable equilibrium point sits here, just outside the surface.",
                 [FadeIn(h), FadeIn(s), FadeIn(q), FadeIn(bat)],
                 still(),
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 still(),
                 FadeIn(e5))

    # ---------------------------------------------------------------- 2.5
    def sc16_uniform_setup(self):
        h = ttl("Conducting sphere in a uniform field")
        yy = 0.9
        O = P2(0, yy)
        axis = Line(P2(-6.6, yy), P2(6.6, yy), color=GREY_D)
        qp, qm = chg(P2(-5.8, yy), 1, 0.25), chg(P2(5.8, yy), -1, 0.25)
        l1 = lbl(r"+Q,\ z=-R", P2(-5.6, yy - 0.6))
        l2 = lbl(r"-Q,\ z=+R", P2(5.6, yy - 0.6))
        zoom = DashedVMobject(Circle(radius=1.3, color=GLD).move_to(O), num_dashes=40)
        inner = VGroup(*[arr(P2(-0.8, yy + d), P2(0.8, yy + d), EC, 4) for d in (-0.6, 0.0, 0.6)])
        e1 = E(r"E_0\simeq\frac{2Q}{4\pi\epsilon_0R^2}\qquad (r\ll R)", 0, -1.3, 40, WHITE, 8)
        e2 = E(r"R,\,Q\to\infty\ \text{ with }\ Q/R^2\ \text{fixed: exactly uniform}", 0, -2.6, 36, GRNc, 10)
        t = note("z axis along the applied field", 0, 2.7, GREY_B, 23)
        self.nar("The last example of images is a conducting sphere of radius a placed in a uniform electric field E zero. There is no point charge in sight, so we make one. A uniform field can be thought of as produced by charges at infinity. Put a charge plus Q at z equals minus R, and a charge minus Q at z equals plus R. In a region near the origin, small compared with R, the two fields add up. The result is nearly constant, two Q over four pi epsilon zero R squared, pointing along the z axis. Now let R and Q grow together, keeping Q over R squared fixed. In that limit the approximation becomes exact.",
                 [FadeIn(h), Create(axis)],
                 still(),
                 FadeIn(t),
                 [FadeIn(qp), FadeIn(qm), FadeIn(l1), FadeIn(l2)],
                 [Create(zoom), FadeIn(inner)],
                 FadeIn(e1),
                 [qp.animate.shift(LEFT * 0.7), qm.animate.shift(RIGHT * 0.7)],
                 FadeIn(e2))

    def sc17_uniform_expand(self):
        h = ttl("Images, expansion and the limit")
        e1 = E(r"\text{images: }\ \mp\frac{Qa}{R}\ \text{ at }\ z=\mp\frac{a^2}{R}", 0, 2.6, 32, GLD, 12)
        e2 = E(r"4\pi\epsilon_0\Phi=\frac{Q}{(r^2+R^2+2rR\cos\theta)^{1/2}}-\frac{Q}{(r^2+R^2-2rR\cos\theta)^{1/2}}", 0, 1.55, 30, WHITE, 12.5)
        e3 = E(r"-\frac{aQ}{R\left(r^2+\frac{a^4}{R^2}+\frac{2a^2r}{R}\cos\theta\right)^{1/2}}+\frac{aQ}{R\left(r^2+\frac{a^4}{R^2}-\frac{2a^2r}{R}\cos\theta\right)^{1/2}}", 0, 0.35, 30, WHITE, 12.5)
        e4 = E(r"\text{first pair:}\ \ \frac{Q}{R}\left[\left(1-\frac{r}{R}\cos\theta\right)-\left(1+\frac{r}{R}\cos\theta\right)\right]=-\frac{2Q}{R^2}\,r\cos\theta", 0, -0.9, 30, EC, 12.5)
        e5 = E(r"\text{second pair:}\ \ \frac{aQ}{Rr}\left[-\left(1-\frac{a^2}{rR}\cos\theta\right)+\left(1+\frac{a^2}{rR}\cos\theta\right)\right]=\frac{2Q}{R^2}\,\frac{a^3}{r^2}\cos\theta", 0, -2.0, 30, BC, 12.5)
        e6 = E(r"\Phi=-E_0\left(r-\frac{a^3}{r^2}\right)\cos\theta", 0, -3.2, 38, GRNc, 12)
        self.nar("Now put the sphere at the origin. Each distant charge gets its own image inside the sphere. Its magnitude is Q a over R, at a distance a squared over R from the center. The potential is that of four charges, written in spherical coordinates. The first two terms are the distant charges, and the last two are their images. In the first pair R is much larger than r, so factor out R and expand the square roots. The unit terms cancel, leaving a term linear in r cosine theta. In the second pair factor out r instead, since a squared over R is tiny. That leaves a term falling as one over r squared. The neglected terms vanish as R goes to infinity, where two Q over four pi epsilon zero R squared becomes E zero.",
                 [FadeIn(h)],
                 FadeIn(e1),
                 still(),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 still(),
                 FadeIn(e5),
                 still(),
                 [FadeIn(e6), Create(boxed(e6))])

    def sc18_uniform_field(self):
        cam3(self, 0, -90, -3.25, -0.35)
        h = self.fix(ttl("The field, the dipole and the charge"))
        a = 1.2
        xh = V3(1)

        def F(p):
            r = np.linalg.norm(p)
            u = p / r
            return xh + a ** 3 * (3 * u[0] * u - xh) / r ** 3

        fl = VGroup()
        seeds = [(0.0, 0.0)]
        for rho, n, ph0 in ((0.9, 4, 0.0), (1.7, 8, 0.0), (2.35, 4, 0.0)):
            seeds += [(rho * np.cos(t), rho * np.sin(t)) for t in np.linspace(0, TAU, n, endpoint=False) + ph0]
        for yy, zz in seeds:
            pts = trace(F, V3(-2.7, yy, zz), 1, 0.05, 300, lambda p: np.linalg.norm(p) < a + 0.02 or p[0] > 2.7, 4)
            fl.add(path(pts, BLUEc, 2.4, 4))
            if np.linalg.norm(pts[-1]) < a + 0.1:
                fl.add(path([V3(-p[0], p[1], p[2]) for p in pts][::-1], BLUEc, 2.4, 4))

        def dcol(p):
            c = p[0] / np.linalg.norm(p)
            return mix(BASE, "#FF6B6B" if c > 0 else "#58C4DD", abs(c)), 0.4 + 0.5 * abs(c)

        s = ball3(V3(), a, axis="x", op=0.55, res=(14, 20))
        painted = ball3(V3(), a, dcol, axis="x", res=(16, 24))
        painted.important = True
        plus = lab(self, "+", V3(a + 0.4, 0.75, 0.75), REDc, 48)
        minus = lab(self, "-", V3(-a - 0.4, 0.75, 0.75), BLUEc, 48)
        e1 = self.fix(E(r"\Phi=\underbrace{-E_0z}_{\text{applied field}}+\underbrace{E_0\frac{a^3}{r^2}\cos\theta}_{\text{induced charge}}", 3.5, 2.35, 34, WHITE, 6.6))
        e2 = self.fix(E(r"\text{image dipole: }D=\frac{Qa}{R}\times\frac{2a^2}{R}=4\pi\epsilon_0E_0a^3", 3.5, 1.05, 32, WHITE, 6.6))
        e3 = self.fix(E(r"\sigma=-\epsilon_0\left.\frac{\partial\Phi}{\partial r}\right|_{a}=\epsilon_0E_0(1+2)\cos\theta=3\epsilon_0E_0\cos\theta", 3.5, 0.05, 32, GRNc, 6.6))
        e4 = self.fix(E(r"\oint\sigma\,da=0:\ \ \text{grounded}=\text{insulated}", 3.5, -1.15, 32, GLD, 6.6))
        om = self.fix(Omega("curious").scale(0.45).to_corner(DR, buff=0.3))
        bub = self.fix(bubble("Grounded or insulated?", om, font_size=22))
        self.nar("The first term is simply minus E zero z, the potential of the uniform field, which we could have written down at once. The second is the potential of the induced charge, or equally of the images. The two images form a dipole. Its moment is the image charge times the separation, four pi epsilon zero E zero a cubed. Here are the field lines, computed from the potential: they bend to meet the sphere at right angles. The surface density is minus epsilon zero times the radial derivative. The one from the uniform term and the two from the dipole term add to three. Positive charge sits on the downstream side and negative on the upstream side. Does it matter whether the sphere is grounded or insulated? No. The integral of this density over the sphere vanishes, so both give the same answer.",
                 [FadeIn(h), FadeIn(e1), FadeIn(s)],
                 still(),
                 still(),
                 FadeIn(e2),
                 [cont(Create(fl, lag_ratio=0.0), 4.0)] + self.go(4.0, 66, -68),
                 FadeIn(e3),
                 [FadeOut(s), FadeIn(painted)],
                 [FadeIn(plus), FadeIn(minus)] + self.go(3.5, 72, -101),
                 [FadeIn(om), FadeIn(bub)],
                 [FadeOut(bub), om.to_pose("happy")],
                 [FadeOut(om), FadeIn(e4)])

    # ---------------------------------------------------------------- 2.6
    def sc19_green(self):
        h = ttl("The Green function for the sphere")
        O = P2(-4.5, -0.6)
        a = 1.4
        s = ball(O, a)
        X1 = O + 2.5 * P2(np.cos(1.35), np.sin(1.35))
        X2 = O + 2.9 * P2(np.cos(0.35), np.sin(0.35))
        v1, v2 = arr(O, X1, GLD, 3), arr(O, X2, EC, 3)
        l1 = lbl(r"\mathbf{x}'\ \text{(unit source)}", X1 + P2(0.2, 0.4), GLD, 30)
        l2 = lbl(r"\mathbf{x}\ \text{(field point)}", X2 + P2(-0.2, 0.45), EC, 30)
        g = Arc(radius=0.6, start_angle=0.35, angle=1.0, color=WHITE).shift(O)
        gl = lbl(r"\gamma", O + 0.85 * P2(np.cos(0.85), np.sin(0.85)))
        im = chg(O + (a * a / 2.5) * P2(np.cos(1.35), np.sin(1.35)), -1, 0.13)
        e1 = E(r"q\to4\pi\epsilon_0,\quad\mathbf{y}\to\mathbf{x}'", 2.7, 2.4, 32, WHITE, 8)
        e2 = E(r"G(\mathbf{x},\mathbf{x}')=\frac{1}{|\mathbf{x}-\mathbf{x}'|}-\frac{a}{x'\left|\mathbf{x}-\frac{a^2}{x'^2}\mathbf{x}'\right|}", 2.7, 1.0, 34, GRNc, 8)
        e3 = E(r"\begin{aligned}G&=\frac{1}{(x^2+x'^2-2xx'\cos\gamma)^{1/2}}\\&\quad-\frac{1}{\left(\frac{x^2x'^2}{a^2}+a^2-2xx'\cos\gamma\right)^{1/2}}\end{aligned}", 2.7, -0.75, 32, GRNc, 8.2)
        e4 = E(r"G(\mathbf{x},\mathbf{x}')=G(\mathbf{x}',\mathbf{x})", 2.7, -2.25, 34, WHITE, 8)
        e5 = E(r"G=0\ \text{ when }x=a\text{ or }x'=a", 2.7, -3.2, 32, GLD, 8)
        self.nar("The image solution gives more than one answer. A unit source plus its image, obeying the boundary condition, is precisely the Green function we defined in the formal solution. Let x prime be the position of the source and x the point where we evaluate. In the image result, replace q by four pi epsilon zero and y by x prime. The image then has strength a over x prime, at a squared over x prime squared times x prime. That is the Dirichlet Green function for the sphere. In spherical coordinates, with gamma the angle between x and x prime, expand both distances. Now the symmetry between x and x prime is obvious. So is the fact that G vanishes when either point is on the sphere.",
                 [FadeIn(h), FadeIn(s)],
                 still(),
                 [GrowArrow(v1), FadeIn(l1), GrowArrow(v2), FadeIn(l2)],
                 FadeIn(e1),
                 FadeIn(im),
                 FadeIn(e2),
                 [Create(g), FadeIn(gl), FadeIn(e3)],
                 FadeIn(e4),
                 FadeIn(e5))

    def sc20_solution(self):
        h = ttl("General solution for the sphere")
        e0 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_V\rho\,G\,d^3x'-\frac{1}{4\pi}\oint_S\Phi\,\frac{\partial G}{\partial n'}\,da'", 0, 2.45, 34, WHITE, 12)
        e1 = E(r"\left.\frac{\partial G}{\partial n'}\right|_{x'=a}=-\frac{x^2-a^2}{a\,(x^2+a^2-2ax\cos\gamma)^{3/2}}", 0, 0.9, 36, GLD, 12)
        e2 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi}\int\Phi(a,\theta',\phi')\,\frac{a\,(x^2-a^2)}{(x^2+a^2-2ax\cos\gamma)^{3/2}}\,d\Omega'", 0, -0.8, 36, GRNc, 12)
        e3 = E(r"\cos\gamma=\cos\theta\cos\theta'+\sin\theta\sin\theta'\cos(\phi-\phi')", 0, -2.15, 32, WHITE, 12)
        t = note("inside the sphere: replace (x² - a²) by (a² - x²). With charges present, add the volume term with the same G", 0, -3.2, GREY_B, 23, 12)
        self.nar("For the Dirichlet solution of the Poisson equation we need G and its normal derivative on the surface. The normal n prime points out of the volume of interest, which here means inward, toward the center. Differentiating the two terms of G and setting x prime equal to a gives a single compact expression. Notice that it is essentially the induced charge density we found earlier. With da prime equal to a squared d Omega prime, the solution outside a sphere with a given surface potential follows. Here gamma is the angle, seen from the center, between the field point and the surface point. For the interior problem the normal points outward, so the sign flips. And if there is charge in the volume, we add the volume integral.",
                 [FadeIn(h), FadeIn(e0)],
                 still(),
                 FadeIn(e1),
                 still(),
                 [FadeIn(e2), Create(boxed(e2))],
                 FadeIn(e3),
                 FadeIn(t),
                 still())

    # ---------------------------------------------------------------- 2.7
    def _hemi(self, O, a):
        up = Arc(radius=a, start_angle=0.03, angle=PI - 0.06, color=REDc, stroke_width=9).shift(O)
        dn = Arc(radius=a, start_angle=PI + 0.03, angle=PI - 0.06, color=BLUEc, stroke_width=9).shift(O)
        ring = DashedVMobject(Ellipse(width=2 * a, height=0.5 * a, color=GREY_B).move_to(O), num_dashes=30)
        return VGroup(up, dn, ring, lbl("+V", O + P2(-a - 0.35, a * 0.6), REDc), lbl("-V", O + P2(-a - 0.35, -a * 0.6), BLUEc))

    def sc21_hemi(self):
        cam3(self, 74, -90, -4.6, -0.25)
        h = self.fix(ttl("Two hemispheres at +V and -V"))
        a = 1.5
        top = ball3(V3(), a, col="#FF6B6B", op=0.5, th=(0.001, PI / 2 - 0.05), res=(7, 24))
        bot = ball3(V3(), a, col="#58C4DD", op=0.5, th=(PI / 2 + 0.05, PI - 0.001), res=(7, 24))
        ring = path([a * V3(np.cos(t), np.sin(t)) for t in np.linspace(0, TAU, 73)], WHITE, 3, 4)
        vp = lab(self, "+V", V3(-a - 0.45, 0, 0.85), REDc, 34)
        vm = lab(self, "-V", V3(-a - 0.45, 0, -0.85), BLUEc, 34)
        zax = VGroup(arrow(V3(0, 0, -2.3), V3(0, 0, 2.45), GREY_B, 2.5), lab(self, "z", V3(0.35, 0, 2.35), GREY_B))
        eq = surf(lambda r, t: V3(r * np.cos(t), r * np.sin(t), 0), (0.01, 2.1), (0, TAU), (4, 24), GREY_B, 0.18)
        u = V3(0.45, -0.55, -0.70)
        u /= np.linalg.norm(u)
        x = V3(0.75, -0.55, 0.65)
        x = 2.25 * x / np.linalg.norm(x)
        xv = VGroup(arrow(V3(), x, GLD, 4), lab(self, r"\mathbf{x}", x + V3(0.3, 0, 0.1), GLD))
        pair = VGroup(path([a * u, -a * u], WHITE, 3), charge(a * u, -1, 0.12), charge(-a * u, 1, 0.12))
        pair.important = True
        e1 = self.fix(E(r"\Phi=\frac{V}{4\pi}\int_0^{2\pi}d\phi'\left\{\int_0^1-\int_{-1}^0\right\}d(\cos\theta')\,\frac{a(x^2-a^2)}{(a^2+x^2-2ax\cos\gamma)^{3/2}}", 2.6, 2.0, 30, WHITE, 8.4))
        e2 = self.fix(E(r"\theta'\to\pi-\theta',\quad\phi'\to\phi'+\pi\quad\Rightarrow\quad\cos\gamma\to-\cos\gamma", 2.6, 0.5, 30, GLD, 8.4))
        e3 = self.fix(E(r"\Phi=\frac{Va(x^2-a^2)}{4\pi}\int_0^{2\pi}d\phi'\int_0^1d(\cos\theta')\left[(a^2+x^2-2ax\cos\gamma)^{-3/2}\right.", 2.6, -1.0, 30, GRNc, 8.4))
        e4 = self.fix(E(r"\left.-\,(a^2+x^2+2ax\cos\gamma)^{-3/2}\right]", 2.6, -2.1, 30, GRNc, 8.4))
        t = self.fix(note("cos γ depends on all four angles: no closed form in general", 2.6, -3.25, GREY_B, 23, 8.0))
        self.nar("As an example of the general solution, take a conducting sphere made of two hemispherical shells, separated by a thin insulating ring. The upper one is held at plus V and the lower one at minus V. Unequal potentials of any other values follow by adding a sphere at one fixed potential. The ring lies in the plane z equals zero. Now insert these surface values into the solution. The upper hemisphere contributes with a plus sign and the lower with a minus sign. In the lower integral, change theta prime to pi minus theta prime and shift phi prime by pi. This sends each point to the opposite one, so cosine gamma changes sign. Both integrals now run over the upper hemisphere, and combine into one. Because cosine gamma depends on all the angles, this cannot be done in closed form in general.",
                 [FadeIn(h), FadeIn(top), FadeIn(bot), FadeIn(ring)],
                 [FadeIn(vp), FadeIn(vm)],
                 self.go(3.0, 74, -60),
                 [FadeIn(zax), FadeIn(eq)] + self.go(3.0, 60, -75),
                 [FadeOut(eq), FadeIn(e1)],
                 self.go(3.0, 78, -90),
                 [FadeIn(e2), FadeIn(xv)],
                 [FadeIn(pair)] + self.go(3.5, 68, -55),
                 [FadeIn(e3), FadeIn(e4)],
                 [FadeIn(t)] + self.go(3.0, 74, -85))

    def sc22_axis(self):
        h = ttl("Exactly on the axis")
        e0 = E(r"\theta=0:\ \cos\gamma=\cos\theta'=\mu", -3.4, 2.4, 32, GLD, 6.4)
        e1 = E(r"\Phi(z)=\frac{Va(z^2-a^2)}{2}\int_0^1\left[(a^2+z^2-2az\mu)^{-3/2}-(a^2+z^2+2az\mu)^{-3/2}\right]d\mu", 0, 1.2, 32, WHITE, 12.6)
        e2 = E(r"\int_0^1[\ldots]\,d\mu=\frac{1}{az}\left[\frac{1}{z-a}+\frac{1}{z+a}-\frac{2}{\sqrt{z^2+a^2}}\right]", -3.4, -0.2, 30, WHITE, 6.6)
        e3 = E(r"\Phi(z)=V\left[1-\frac{z^2-a^2}{z\sqrt{z^2+a^2}}\right]", -3.4, -1.7, 34, GRNc, 6.4)
        e4 = E(r"z=a:\ \Phi=V\qquad z\gg a:\ \Phi\simeq\frac{3Va^2}{2z^2}", -3.4, -3.1, 30, WHITE, 6.4)
        g, c2p = plot(1.2, -3.2, 5.0, 3.0, (1, 5), (0, 1.1), xt=[(2, "2"), (3, "3"), (4, "4"), (5, "5")], yt=[(0.5, "0.5"), (1, "1")], xlab="z/a", ylab=r"\Phi/V")
        ex = curve(c2p, lambda s: 1 - (s * s - 1) / (s * np.sqrt(s * s + 1)), 1, 5, GRNc, 5)
        asy = DashedVMobject(curve(c2p, lambda s: 1.5 / s ** 2, 1.2, 5, GLD, 3, clip=(0, 1.1)), num_dashes=30)
        al = lbl(r"3a^2/2z^2", c2p(2.4, 0.55), GLD, 28)
        self.nar("One place is easy: the positive z axis. There theta is zero, so cosine gamma is just cosine theta prime, which we call mu. The azimuthal integral gives two pi, and what is left is an elementary integral in mu. Each power of minus three halves integrates to one over a z times the inverse square root. Collecting the limits and simplifying gives a closed formula. At z equals a it reduces to V, as it must. Far away it falls like one over z squared, as for a dipole. The plot shows the exact curve and the far field form closing in on it.",
                 [FadeIn(h)],
                 FadeIn(e0),
                 FadeIn(e1),
                 FadeIn(e2),
                 [FadeIn(e3), Create(boxed(e3))],
                 [FadeIn(e4), FadeIn(g), Create(ex)],
                 still(),
                 [Create(asy), FadeIn(al)])

    def sc23_series(self):
        h = ttl("Off the axis: expand and integrate")
        e1 = E(r"\Phi=\frac{Va(x^2-a^2)}{4\pi(x^2+a^2)^{3/2}}\int d\phi'\int_0^1 d(\cos\theta')\left[(1-2\alpha\cos\gamma)^{-3/2}-(1+2\alpha\cos\gamma)^{-3/2}\right]", 0, 2.45, 30, WHITE, 12.8)
        e2 = E(r"\alpha=\frac{ax}{a^2+x^2}\,,\qquad[\ldots]=6\alpha\cos\gamma+35\alpha^3\cos^3\gamma+\cdots", 0, 1.1, 32, GLD, 12.4)
        e3 = E(r"\int_0^{2\pi}\!d\phi'\int_0^1\! d(\cos\theta')\cos\gamma=\pi\cos\theta", 0, -0.2, 32, WHITE, 12)
        e4 = E(r"\int_0^{2\pi}\!d\phi'\int_0^1\! d(\cos\theta')\cos^3\gamma=\frac{\pi}{4}\cos\theta\,(3-\cos^2\theta)", 0, -1.45, 32, WHITE, 12)
        e5 = E(r"\Phi=\frac{3Va^2}{2x^2}\left[\frac{x^3(x^2-a^2)}{(x^2+a^2)^{5/2}}\right]\cos\theta\left[1+\frac{35}{24}\frac{a^2x^2}{(a^2+x^2)^2}(3-\cos^2\theta)+\cdots\right]", 0, -2.95, 32, GRNc, 12.8)
        self.nar("Off the axis we use a power series. Factor a squared plus x squared out of each denominator. What remains depends on the single combination alpha times cosine gamma. In the binomial expansion, the two brackets differ only in the sign of alpha. So only odd powers of alpha cosine gamma survive. We then need the integrals of cosine gamma and its cube over the upper hemisphere. The first is pi times cosine theta. The second is pi over four, times cosine theta times three minus cosine squared theta. Inserting these gives the potential as a series with a common factor of cosine theta.",
                 [FadeIn(h)],
                 FadeIn(e1),
                 FadeIn(e2),
                 still(),
                 still(),
                 still(),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(e5), Create(boxed(e5))])

    def sc24_legendre(self):
        cam3(self, 0, -90, -3.9, -0.6)
        h = self.fix(ttl("The same series, reorganised"))
        e1 = self.fix(E(r"\Phi=\frac{3Va^2}{2x^2}\left[\cos\theta-\frac{7a^2}{12x^2}\left(\frac52\cos^3\theta-\frac32\cos\theta\right)+\cdots\right]", 2.3, 2.45, 34, GRNc, 9.2))
        e2 = self.fix(E(r"\text{angle factors: }P_1(\cos\theta),\ P_3(\cos\theta)", 3.3, 1.1, 30, GLD, 6.4))
        e3 = self.fix(E(r"x/a=5,\ \theta=0:\ \text{second term}\approx 2\%\ \text{of the first}", 3.3, 0.0, 30, WHITE, 6.4))
        e4 = self.fix(E(r"\cos\theta=1:\ \frac{3Va^2}{2z^2}\left(1-\frac{7a^2}{12z^2}\right)", 3.3, -1.2, 30, WHITE, 6.4))
        e5 = self.fix(E(r"\text{matches the expansion of the axis formula}", 3.3, -2.3, 28, GRNc, 6.4))
        a, H_ = 0.76, 1.15
        nodes, wts = np.polynomial.legendre.leggauss(200)
        mu = 0.5 * (nodes + 1)
        ls = range(1, 140, 2)
        coef = np.zeros(140)
        for l in ls:
            c = np.zeros(l + 1)
            c[l] = 1
            coef[l] = (2 * l + 1) * np.sum(0.5 * wts * np.polynomial.legendre.legval(mu, c))

        def phi(r, ct):
            return float(np.polynomial.legendre.legval(ct, coef * r ** (-(np.arange(140) + 1.0))))

        def sheet(s_, ang):
            r = 1.035 + 2.1 * s_ * s_
            return V3(a * r * np.sin(ang), a * r * np.cos(ang), H_ * phi(r, np.cos(ang)))

        def hcol(p):
            v = p[2] / H_
            return mix("#2a3142", "#FF6B6B" if v > 0 else "#58C4DD", abs(v) ** 0.6 * 1.1), 0.9

        top = surf(sheet, (0, 1), (0, TAU), (10, 48), colfn=hcol)
        top.important = True
        caps = VGroup()
        for sgn, col, az in ((1, "#FF6B6B", (-PI / 2, PI / 2)), (-1, "#58C4DD", (PI / 2, 3 * PI / 2))):
            caps.add(surf(lambda r, t, s=sgn: V3(a * 1.035 * r * np.sin(t), a * 1.035 * r * np.cos(t), s * H_), (0.02, 1), az, (3, 16), col, 0.85))
        for sgn, col, az in ((1, "#b94f55", (-PI / 2, PI / 2)), (-1, "#3f93ab", (PI / 2, 3 * PI / 2))):
            caps.add(surf(lambda t, s, g=sgn: V3(a * 1.035 * np.sin(t), a * 1.035 * np.cos(t), (1 - s) * g * H_ + s * H_ * phi(1.035, np.cos(t))), az, (0, 1), (16, 2), col, 0.8))
        caps.add(surf(lambda x, z: V3(x, 0, z), (-a * 1.035, a * 1.035), (-H_, H_), (6, 4), "#55607a", 0.6))
        vp = lab(self, "+V", V3(0, a * 0.5, H_ + 0.45), REDc)
        vm = lab(self, "-V", V3(0, -a * 0.55, -H_ + 0.35), BLUEc)
        t = self.fix(note("height = potential, in a plane through the axis", -3.9, -3.45, GREY_B, 20, 7.0))
        self.nar("Only odd powers of cosine theta appear, as the antisymmetry between the hemispheres requires. If we expand in a squared over x squared instead of alpha squared, the series takes a neater form. The angle factors are not random: they are the Legendre polynomials of order one and three. So the potential is an expansion in odd Legendre polynomials, which a later topic will derive systematically. It converges quickly far away: on the axis, at five radii, the second term is only about two percent. There it agrees with the expansion of the exact formula. Here is the full exterior solution in a plane through the axis, drawn with height equal to potential. It climbs to plus V on one side of the ring and drops to minus V on the other.",
                 [FadeIn(h), FadeIn(top), FadeIn(caps), FadeIn(t)] + self.go(5.0, 62, -50),
                 FadeIn(e1),
                 FadeIn(e2),
                 still(),
                 FadeIn(e3),
                 [FadeIn(e4), FadeIn(e5)],
                 self.go(4.0, 66, -70),
                 [FadeIn(vp), FadeIn(vm)] + self.go(4.0, 72, -20))

    def sc25_recap(self):
        h = ttl("What we built")
        rows = VGroup(
            pill("images outside the region imitate the boundary", EC, 9.6),
            pill("grounded sphere: q' = -aq/y at a²/y", GLD, 9.6),
            pill("charged or fixed-V sphere: add a central charge", GRNc, 9.6),
            pill("uniform field: surface charge 3ε₀E₀ cos θ", REDc, 9.6),
            pill("unit source plus image is the Green function", PUR, 9.6),
            pill("hemispheres: integral, axis formula, Legendre series", EC, 9.6),
        ).arrange(DOWN, buff=0.22).move_to(P2(0, -0.4))
        rows = with_icons(rows, ["mirror", "sphere", "charge", "polar", "swap", "legendre"])
        self.nar("Let us collect the chain. Images outside the region imitate the boundary condition. For a grounded sphere one image of strength minus a q over y does it. Charged and fixed potential spheres just add a charge at the center. Charges at infinity give the sphere in a uniform field. A unit source with its image is the Green function, which solves any potential on the sphere. And the two hemispheres showed that the answer is naturally a series of Legendre polynomials.",
                 FadeIn(h), FadeIn(rows[0]), FadeIn(rows[1]), FadeIn(rows[2]), FadeIn(rows[3]), FadeIn(rows[4]), FadeIn(rows[5]))

    def sc26_end(self):
        self.end_card("Topic 5, part 1", "Laplace equation: orthogonal functions and rectangular coordinates")
