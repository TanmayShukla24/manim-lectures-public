from ml11v import *

F = FadeIn


class E:
    def sc14_laplace(self):
        self.H("Part 3: a Laplace prior gives the lasso")
        ax = axes([-4, 4, 1], [0, 0.8, 1], 8.4, 3.6, DOWN * 0.8)
        b = 1 / np.sqrt(2)
        gs = ax.plot(lambda x: np.exp(-x * x / 2) / np.sqrt(TAU), color=BLUEc, stroke_width=5)
        lp = ax.plot(lambda x: np.exp(-abs(x) / b) / (2 * b), x_range=[-4, 4, 0.02], use_smoothing=False, color=GLD, stroke_width=5)
        k1 = TT("Gaussian", -2.5, 2.3, BLUEc, 24)
        k2 = TT("Laplace (same variance)", 2.0, 2.3, GLD, 24)
        spike = TT("sharp spike: many weights\nare nearly nothing", 4.4, 0.7, GLD, 20, 4.2)
        tail = TT("heavier tails:\na few may be large", 4.4, -1.4, WHITE, 20, 3.6)
        self.say_n("14_1", [F(ax), Create(gs), F(k1)], F(TT("what if most weights are irrelevant?", -4.0, 0.9, REDc, 22, 5)), [Create(lp), F(k2)], [F(spike), F(tail)])
        self.clear()
        self.H("The penalty is minus the log of the prior")
        ax = axes([-4, 4, 1], [0, 5, 1], 8.4, 4.4, DOWN * 0.6)
        c1 = ax.plot(lambda x: x * x / 2, x_range=[-3.1, 3.1], color=BLUEc, stroke_width=5)
        c2 = ax.plot(lambda x: abs(x) / b, x_range=[-3.5, 3.5, 0.02], use_smoothing=False, color=GLD, stroke_width=5)
        k1 = TT("Gaussian: a parabola,\nflat near zero", -4.9, 0.2, BLUEc, 20, 3.4)
        k2 = TT("Laplace: a V, sharp\ncorner at zero", 4.9, 0.2, GLD, 20, 3.4)
        self.say_n("14_2", F(ax), [Create(c1), F(k1)], [Create(c2), F(k2)])
        self.clear()
        self.H("Part 3: a Laplace prior gives the lasso")
        p = EQ(r"p(\theta_j)=\frac{1}{2b}\,e^{-|\theta_j|/b}", 1.9, 40)
        e = EQ(r"\hat\theta_{\text{MAP}}=\arg\min_\theta\ \|y-X\theta\|^2+\lambda\|\theta\|_1,\qquad\lambda=\frac{2\sigma^2}{b}", 0.1, 38)
        bx = SurroundingRectangle(e, color=GLD, buff=0.15)
        self.say_n("14_3", F(p), F(e), [Create(bx), F(TT("the lasso: squared error + \u03bb \u00d7 L1 norm", 0, -1.3, GLD, 28))])
        self.play(FadeOut(p), run_time=0.4)
        t = TT("least absolute shrinkage and selection operator", 0, 1.9, GRNc, 28)
        t2 = TT("no closed form: |\u03b8| has no derivative at zero, so solve iteratively", 0, -2.4, GREY_B, 22)
        self.say_n("14_4", F(t), F(t2), F(TT("the corner at zero is the source of its power", 0, -3.2, WHITE, 26)))

    def sc15_soft(self):
        self.H("Why the lasso produces exact zeros: soft thresholding")
        e0 = EQ(r"\min_\theta\ \tfrac12(\theta-z)^2+\lambda|\theta|", 0.4, 46)
        self.say_n("15_1", F(TT("the simplest case: one weight", 0, 2.2, GREY_B, 26)), F(TT("z = what the data alone would choose", 0, 1.4, BLUEc, 26)),
                   F(e0), F(TT("orthonormal features: the problem splits into these", 0, -1.4, WHITE, 24)))
        self.play(FadeOut(*[m for m in self.mobjects if m is not e0 and m.get_center()[1] < 2.9]), e0.animate.scale(0.75).move_to(UP * 2.35), run_time=0.7)
        # the function being minimised, for a chosen z
        ax = axes([-3, 3, 1], [0, 5, 1], 5.4, 3.8, RIGHT * 3.7 + DOWN * 1.0)
        z = ValueTracker(2.2)
        lam = 1.0
        val = lambda t: 0.5 * (t - z.get_value()) ** 2 + lam * abs(t)

        def curve():
            ts = np.linspace(-2.9, 2.9, 581)
            ok = ts[[val(t) <= 5 for t in ts]]
            return ax.plot(val, x_range=[ok[0], ok[-1], 0.02], use_smoothing=False, color=GRNc, stroke_width=5)
        obj = always_redraw(curve)

        def low():
            zz = z.get_value()
            t = float(soft(np.array(zz), lam))
            return Dot(ax.c2p(t, 0.5 * (t - zz) ** 2 + lam * abs(t)), radius=0.11, color=GLD)
        dot = always_redraw(low)
        cap = Tx("the function being minimised (\u03bb = 1)", 20).next_to(ax, UP, buff=0.1)
        c1 = fitw(M(r"\theta>0:\ \ \theta-z+\lambda=0\ \Rightarrow\ \theta=z-\lambda", 32), 6.2).move_to(P2(-3.4, 1.0))
        c1n = TT("valid only if z > \u03bb", -3.4, 0.35, GREY_B, 20, 6)
        c2 = fitw(M(r"\theta<0:\ \ \theta=z+\lambda\quad(z<-\lambda)", 32), 6.2).move_to(P2(-3.4, -0.4))
        c3 = fitw(M(r"\theta=0:\ \ 0\in -z+\lambda[-1,1]\ \Rightarrow\ |z|\le\lambda", 32), 6.2).move_to(P2(-3.4, -1.6))
        self.say_n("15_2", [F(ax), F(obj), F(cap), F(dot)], F(c1), F(c1n), [F(c2), self.tv(z, -2.0, 3.0)], F(TT("and \u03b8 = 0?", -3.4, -1.0, GLD, 24, 5)))
        self.say_n("15_3", [self.tv(z, 0.4, 2.5), F(c3)], F(TT("zero wins if a slope in [\u22121, 1] cancels the pull of z", -3.4, -2.45, WHITE, 20, 6.4)),
                   F(TT("small estimate \u2192 exactly zero", -3.4, -3.2, GRNc, 26, 6)))
        obj.clear_updaters()
        dot.clear_updaters()
        self.clear()
        self.H("Soft thresholding")
        e1 = EQ(r"\hat\theta_{\text{lasso}}=S_\lambda(z)=\mathrm{sign}(z)\,\max\big(|z|-\lambda,\,0\big)", 2.25, 36)
        bx = SurroundingRectangle(e1, color=GLD, buff=0.12)
        ax = axes([-4, 4, 2], [-4, 4, 2], 4.8, 4.6, LEFT * 2.6 + DOWN * 1.0)
        idl = ax.plot(lambda v: v, x_range=[-3.9, 3.9], color=GREY_B, stroke_width=3)
        rr = ax.plot(lambda v: v / 2, x_range=[-3.9, 3.9], color=BLUEc, stroke_width=5)
        ls = ax.plot(lambda v: float(soft(np.array(v), 1.0)), x_range=[-3.9, 3.9], color=GLD, stroke_width=6, use_smoothing=False)
        k0 = TT("no penalty: \u03b8 = z", 3.0, 0.9, GREY_B, 22, 6)
        k1 = TT("ridge: shrink by a factor, never zero", 3.0, 0.2, BLUEc, 22, 6)
        k2 = TT("lasso: subtract \u03bb, clip at zero", 3.0, -0.5, GLD, 22, 6)
        dead = Line(ax.c2p(-1, 0), ax.c2p(1, 0), color=REDc, stroke_width=12)
        self.say_n("15_4", [F(e1), Create(bx)], [F(ax), Create(idl), F(k0)], [Create(rr), F(k1)], [Create(ls), F(k2)], [Create(dead), F(TT("dead zone", 3.0, -1.4, REDc, 26, 5))])
        self.say_n("15_5", F(TT("weak evidence: feature removed", 3.0, -2.0, REDc, 22, 6)), F(TT("survivors: shrunk by a fixed amount", 3.0, -2.6, WHITE, 22, 6)),
                   F(TT("regularization + feature selection in one step", 3.0, -3.3, GRNc, 24, 6.4)))

    def sc16_l1geo(self):
        self.H("The circle and the diamond")
        k = 0.95
        cL, cR = P2(-4.4, -0.5), P2(2.4, -0.5)
        gL, gR = theta_axes(cL, k), theta_axes(cR, k)
        lt = lasso2(2.5)
        tL = np.abs(lt).sum()
        tr = ridge2(1.2)
        rad = np.linalg.norm(tr)
        cqL, cqR = Q2(tr), Q2(lt)
        eL = [contour2(c * cqL, cL, k, BLUEc if c < 1 else GLD, 2 if c < 1 else 4) for c in (0.45, 0.8, 1.0)]
        eR = [contour2(c * cqR, cR, k, BLUEc if c < 1 else GLD, 2 if c < 1 else 4) for c in (0.45, 0.8, 1.0)]
        circ = Circle(radius=k * rad, color=GRNc, stroke_width=4).move_to(cL).set_fill(GRNc, opacity=0.12)
        dia = Polygon(pp(cR, k, (tL, 0)), pp(cR, k, (0, tL)), pp(cR, k, (-tL, 0)), pp(cR, k, (0, -tL)), color=GRNc, stroke_width=4).set_fill(GRNc, opacity=0.12)
        oL = VGroup(Dot(pp(cL, k, TO), radius=0.07, color=REDc), Tx("OLS", 20, REDc).next_to(pp(cL, k, TO), UP, buff=0.08))
        oR = VGroup(Dot(pp(cR, k, TO), radius=0.07, color=REDc), Tx("OLS", 20, REDc).next_to(pp(cR, k, TO), UP, buff=0.08))
        tl = TT("ridge: \u2016\u03b8\u2016\u2082 \u2264 t", -3.8, 2.4, GRNc, 24, 5)
        trr = TT("lasso: \u2016\u03b8\u2016\u2081 \u2264 t", 2.9, 2.4, GRNc, 24, 5)
        corners = VGroup(*[Dot(pp(cR, k, p), radius=0.1, color=WHITE) for p in ((tL, 0), (0, tL), (-tL, 0), (0, -tL))])
        self.say_n("16_1", [F(gL), F(gR), F(tl), F(trr), F(oL), F(oR)], F(circ), F(dia), LaggedStart(*[F(c) for c in corners], lag_ratio=0.3))
        sL = Dot(pp(cL, k, tr), radius=0.1, color=GLD)
        sR = Dot(pp(cR, k, lt), radius=0.1, color=GLD)
        self.say_n("16_2", [LaggedStart(*[Create(c) for c in eL], lag_ratio=0.6), LaggedStart(*[Create(c) for c in eR], lag_ratio=0.6), FadeOut(corners)], F(sL), F(sR))
        zt = TT("\u03b8\u2082 = 0 exactly", 5.4, 0.9, GLD, 26, 3)
        om = self.om("curious", DR, 0.45).move_to(P2(-0.5, -3.2))
        say = self.say_om("A corner?", om, RIGHT)
        self.say_n("16_3", [F(zt), Create(Arrow(zt.get_bottom(), sR.get_center(), color=GLD, buff=0.15)), F(om), F(say)], F(TT("the feature is removed", 2.9, -3.0, WHITE, 24, 5)),
                   [F(TT("a disc has no preferred axes", -3.9, -3.4, GRNc, 22, 5)), FadeOut(say)])
        self.clear()
        # three dimensions: the sphere and the octahedron
        self.H("In three dimensions")
        sph = surf(lambda u, v: np.array([-2.8, 0, 0]) + 1.5 * np.array([np.cos(u) * np.cos(v), np.sin(u) * np.cos(v), np.sin(v)]), BLUEc, (0, TAU), (-PI / 2, PI / 2), (22, 14), 0.5)
        cen = np.array([2.8, 0, 0])
        V = [cen + 1.8 * d for d in (RIGHT, LEFT, UP, DOWN, OUT, IN)]
        faces = VGroup(*[Polygon(V[i], V[j], V[m], color=GLD, stroke_width=3).set_fill(GLD, opacity=0.3) for i in (0, 1) for j in (2, 3) for m in (4, 5)])
        tips = VGroup(*[Dot3D(v, radius=0.11, color=WHITE) for v in V])
        edges = VGroup(*[Line(V[i], V[j], color=REDc, stroke_width=7) for i in (0, 1) for j in (2, 3)])
        l1 = self.fix(TT("ridge ball: smooth everywhere", -3.4, -3.4, BLUEc, 24, 5.6))
        l2 = self.fix(TT("lasso ball: corners, edges, faces", 3.4, -3.4, GLD, 24, 5.6))
        for m_ in (sph, faces, tips, edges):
            m_.shift(IN * 0.5)
        self.view(68, -65)
        self.say_n("16_4", [F(sph), F(faces), F(l1), F(l2)], [F(tips)] + self.go(3.0, 70, -40), [Create(edges)] + self.go(3.0, 58, -75),
                   [F(self.fix(TT("first contact is likely at a corner or edge", 0, 2.4, WHITE, 24)))] + self.go(4.0, 75, -25),
                   [F(self.fix(TT("a whole group of weights is zero together: sparsity", 0, 1.8, GRNc, 24)))] + self.go(3.0, 65, -50))
