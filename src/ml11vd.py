from ml11v import *

F = FadeIn
SV = [3.0, 2.0, 1.0, 0.5, 0.2, 0.1]


class Dd:
    def sc11_ridgesvd(self):
        self.H("Ridge through the SVD: smooth shrinkage")
        e1 = EQ(r"X^{\top}X+\lambda I=V(\Sigma^2+\lambda I)V^{\top}", 2.0, 38)
        e1b = EQ(r"\hat\theta_{\text{ridge}}=V(\Sigma^2+\lambda I)^{-1}\Sigma\,U^{\top}y", 0.5, 40)
        a = TT("\u03bb is added to each squared singular value", 0, -0.7, GLD, 24)
        b = TT("inverse of a diagonal matrix = reciprocals", 0, -1.8, WHITE, 24)
        self.say_n("11_1", F(TT("where we diagnosed the disease", 0, 2.75, GREY_B, 20)), F(e1), F(a), [F(b), F(e1b)])
        self.clear()
        self.H("Ridge through the SVD: smooth shrinkage")
        e2a = EQ(r"\hat\theta_{\text{OLS}}=\sum_i\frac{1}{s_i}\,(u_i^{\top}y)\,v_i", 1.5, 40)
        e2b = EQ(r"\hat\theta_{\text{ridge}}=\sum_i\frac{s_i}{s_i^2+\lambda}\,(u_i^{\top}y)\,v_i", -0.2, 40)
        self.say_n("11_2", F(e2a), F(e2b), F(TT("large s\u1d62: nearly identical", 0, -1.7, GRNc, 26)), F(TT("small s\u1d62: completely different", 0, -2.6, REDc, 26)))
        self.clear()
        self.H("The gain each method applies")
        ax = axes([0, 3, 1], [0, 4, 1], 7.4, 4.4, LEFT * 2.2 + DOWN * 0.5)
        lam = ValueTracker(0.5)
        olsc = ax.plot(lambda s: 1 / s, x_range=[0.26, 3], color=REDc, stroke_width=5)
        gain = lambda s: s / (s ** 2 + lam.get_value())
        rc = always_redraw(lambda: ax.plot(gain, x_range=[0.001, 3], color=GRNc, stroke_width=5))
        xl = Tx("singular value  s", 20).next_to(ax, DOWN, buff=0.1)
        yl = Tx("gain", 20).rotate(PI / 2).next_to(ax, LEFT, buff=0.15)
        k1 = TT("OLS: 1/s, unbounded", 4.4, 1.9, REDc, 22, 4.6)
        k2 = TT("ridge: s/(s\u00b2+\u03bb), bounded", 4.4, 1.2, GRNc, 22, 4.6)
        self.say_n("11_3", [F(ax), F(xl), F(yl)], [Create(olsc), F(k1)], [Create(rc), F(k2)], F(TT("barely supported directions\nare silenced", 4.4, 0.1, WHITE, 22, 4.6)))
        pk = EQ(r"\max_s\frac{s}{s^2+\lambda}=\frac{1}{2\sqrt\lambda}", -1.4, 36, 4.4, 4.6)
        dot = always_redraw(lambda: Dot(ax.c2p(np.sqrt(lam.get_value()), 0.5 / np.sqrt(lam.get_value())), radius=0.1, color=GLD))
        self.say_n("11_4", [F(pk), F(dot)], F(TT("a hard cap on noise amplification", 4.4, -2.4, GLD, 20, 4.6)), self.tv(lam, 1.6, 3.5),
                   F(TT("bigger penalty = more cautious filter", 4.4, -3.1, WHITE, 20, 4.6)))
        rc.clear_updaters()
        dot.clear_updaters()
        self.clear()
        self.H("Filter factors and effective degrees of freedom")
        lam = ValueTracker(0.0005)
        ax = axes([0, 6, 1], [0, 1.1, 0.5], 6.6, 3.6, LEFT * 2.7 + DOWN * 0.6)

        def bars():
            g = VGroup()
            for i, s in enumerate(SV):
                f = s ** 2 / (s ** 2 + lam.get_value())
                g.add(Rectangle(width=0.6, height=max(3.6 / 1.1 * f, 0.02), color=BLUEc, fill_opacity=0.8, stroke_width=0).move_to(ax.c2p(i + 0.5, 0), aligned_edge=DOWN))
            return g
        bg = always_redraw(bars)
        names = VGroup(*[Tx("s=%g" % s, 20).move_to(ax.c2p(i + 0.5, 0) + DOWN * 0.3) for i, s in enumerate(SV)])
        e = EQ(r"f_i=\frac{s_i^2}{s_i^2+\lambda}", 2.0, 40, 3.8, 5)
        e2 = EQ(r"\hat\theta_{\text{ridge}}=\sum_i f_i\,\frac{u_i^{\top}y}{s_i}\,v_i", 0.8, 32, 3.8, 5.6)
        self.say_n("11_5", [F(e), F(e2)], F(TT("between 0 and 1: the fraction that survives", 3.8, -0.1, GLD, 20, 5.6)), [F(ax), F(names), F(bg)])
        df = Tx("df = \u03a3 f\u1d62 =", 30, GLD).move_to(RIGHT * 3.2 + DOWN * 1.2)
        num = DecimalNumber(6, num_decimal_places=2, font_size=44, color=GLD).next_to(df, RIGHT, buff=0.25)
        num.add_updater(lambda m: m.set_value(sum(s ** 2 / (s ** 2 + lam.get_value()) for s in SV)))
        self.say_n("11_6", [self.tv(lam, 0.05, 2.5), F(df), F(num)], F(TT("large s: barely change", -4.4, 2.3, GRNc, 22, 4.4)),
                   [self.tv(lam, 1.5, 4.0), F(TT("small s: collapse first", -0.4, 2.3, REDc, 22, 4))], F(TT("a graded, smooth truncated SVD", 3.8, -2.2, WHITE, 22, 5.6)))
        t = TT("sum of filter factors = effective number of parameters, between 0 and d", 0, -3.4, GRNc, 24)
        self.say_n("11_7", F(t), self.tv(lam, 0.0001, 2.0), self.tv(lam, 3.0, 4.0), F(TT("ten features, maybe three effective parameters", 3.8, -2.75, WHITE, 20, 5.8)))
        bg.clear_updaters()
        num.clear_updaters()

    def sc12_ridgegeo(self):
        self.H("Ridge geometry: contours meet a circle")
        c0 = P2(-3.4, -0.5)
        k = 1.25
        g = theta_axes(c0, k)
        mu = 1.2
        tr = ridge2(mu)
        cq = Q2(tr)
        e0 = VGroup(*[contour2(c, c0, k, BLUEc, 2) for c in (0.35 * cq, 0.7 * cq)])
        et = contour2(cq, c0, k, GLD, 4)
        ols_d = VGroup(Dot(pp(c0, k, TO), radius=0.08, color=REDc), Tx("OLS", 20, REDc).next_to(pp(c0, k, TO), UP, buff=0.1))
        e = EQ(r"\min_\theta\ \|y-X\theta\|^2\quad\text{s.t.}\quad\|\theta\|^2\le t", 2.2, 32, 3.6, 6)
        self.say_n("12_1", F(TT("a second way to read ridge", 3.6, 1.2, GREY_B, 22, 6)), F(e), F(TT("\u03bb and t: two views of one dial", 3.6, 0.3, WHITE, 22, 6)),
                   F(TT("large \u03bb = small budget", 3.6, -0.5, GLD, 24, 6)))
        circ = Circle(radius=k * np.linalg.norm(tr), color=GRNc, stroke_width=4).move_to(c0).set_fill(GRNc, opacity=0.1)
        # the squared error seen as a bowl, in three dimensions
        keep = [m for m in self.mobjects]
        self.play(FadeOut(*keep), run_time=0.5)
        h = self.H("The squared error is a bowl")
        f = lambda a, b: 0.15 * Q2((a, b))
        bowl = surf(lambda a, b: np.array([a, b, f(a, b)]), BLUEc, (-0.2, 4.2), (-1.8, 2.6), (18, 18), 0.4)
        rings = VGroup(*[ParametricFunction(lambda t, c=c: np.array([*(TO + np.sqrt(c) * np.linalg.eigh(H2)[1] @ (np.array([np.cos(t), np.sin(t)]) / np.sqrt(np.linalg.eigh(H2)[0]))), 0.15 * c]),
                                            t_range=[0, TAU], color=GLD, stroke_width=4) for c in (0.5, 1.6, 3.2)])
        bot = Dot3D([TO[0], TO[1], 0], radius=0.12, color=REDc)
        disc = Circle(radius=np.linalg.norm(tr), color=GRNc, stroke_width=5).set_fill(GRNc, opacity=0.3)
        ax3 = axes3(2.6, GREY_D)
        k1 = self.fix(TT("red: least squares, the bottom of the bowl", -3.6, 2.5, REDc, 22, 6))
        k2 = self.fix(TT("gold: level sets are ellipses", 3.6, 2.5, GLD, 22, 5.6))
        k3 = self.fix(TT("green disc: the budget", -3.6, -3.4, GRNc, 24, 5))
        for m_ in (ax3, bowl, rings, bot, disc):
            m_.shift(np.array([-1.0, -0.3, -0.9]))
        self.view(62, -70, 0.85)
        self.say_n("12_2", [F(ax3), F(bot), F(k1)], [F(bowl), F(rings), F(k2)] + self.go(4.0, 55, -40, 0.85), [F(disc), F(k3)],
                   self.go(5.0, 0, -90, 0.85))
        self.clear()
        self.H("Ridge geometry: contours meet a circle")
        self.add(g, ols_d, e0, circ, e)
        sd = Dot(pp(c0, k, tr), radius=0.1, color=GLD)
        self.say_n("12_3", [Create(et), F(sd)], F(TT("they share a tangent line:\nthe gradient condition", 3.6, 0.6, WHITE, 22, 6)),
                   F(TT("a compromise: pulled to OLS,\nheld back by the circle", 3.6, -0.8, GLD, 22, 6)))
        path = VMobject(color=PUR, stroke_width=6)
        path.set_points_smoothly([pp(c0, k, ridge2(m)) for m in np.r_[np.logspace(-3, 0, 25), np.logspace(0, 2.2, 25)[1:]]] + [c0])
        self.play(FadeOut(*[m for m in self.mobjects if isinstance(m, Text) and m.get_center()[0] > 0.5 and m.get_center()[1] < 1.5]), run_time=0.4)
        md = Dot(pp(c0, k, ridge2(0.001)), radius=0.09, color=PUR)
        self.say_n("12_4", [Create(path), F(TT("purple: the ridge path as \u03bb grows", 3.6, 1.0, PUR, 22, 6)), cont(MoveAlongPath(md, path), 4.0)],
                   F(TT("it bends toward the origin", 3.6, 0.2, WHITE, 22, 6)), F(TT("flat axis: the error barely changes", 3.6, -0.6, GRNc, 22, 6)),
                   F(TT("flat = small singular value\n= poorly determined", 3.6, -1.7, GRNc, 22, 6)))
        self.say_n("12_5", F(TT("shrinks hardest where data says least", -3.3, -3.4, GLD, 22, 6)), Flash(circ.get_top(), color=WHITE) if False else F(TT("a circle has no corners", 3.6, -2.5, WHITE, 22, 6)),
                   cont(Rotate(circ, PI, about_point=c0), 2.0), F(TT("no weight is ever exactly zero", -3.4, 2.4, REDc, 24, 6)),
                   F(TT("to select features:\na different shape, a different prior", 3.9, -3.4, GLD, 22, 5)))

    def sc13_ridgebv(self):
        self.H("Why shrinking helps: the bias-variance trade-off")
        om = self.om("doubtful")
        say = self.say_om("How can adding bias help?", om)
        e1 = EQ(r"\hat\alpha_i^{\text{ridge}}=\frac{s_i}{s_i^2+\lambda}\,(u_i^{\top}y)=f_i\Big(\alpha_i^\star+\frac{u_i^{\top}\varepsilon}{s_i}\Big),\qquad \alpha_i=v_i^{\top}\theta", 0.8, 34)
        self.say_n("13_1", [F(om), F(say)], [F(TT("work along the singular vectors v\u1d62", 0, 2.2, BLUEc, 24)), FadeOut(say)],
                   F(e1), F(TT("filter factor \u00d7 (true component + projected noise / s\u1d62)", 0, -0.6, GLD, 24)))
        self.clear()
        self.H("Bias and variance, one direction at a time")
        b = EQ(r"\text{bias}_i=-(1-f_i)\,\alpha_i^\star=-\frac{\lambda\,\alpha_i^\star}{s_i^2+\lambda}", 1.5, 38)
        v = EQ(r"\mathrm{Var}_i=f_i^2\,\frac{\sigma^2}{s_i^2}=\frac{\sigma^2 s_i^2}{(s_i^2+\lambda)^2}", -0.4, 38)
        self.say_n("13_2", F(TT("read them off", 0, 2.4, GREY_B, 22)), F(b), F(v), F(TT("\u03bb = 0: no bias, full OLS variance", 0, -2.0, GRNc, 26)))
        self.clear()
        self.H("Total expected error")
        e3 = EQ(r"\mathrm{MSE}(\lambda)=\sum_i\Big[\frac{\lambda^2\alpha_i^{\star2}}{(s_i^2+\lambda)^2}+\frac{\sigma^2s_i^2}{(s_i^2+\lambda)^2}\Big]", 1.3, 38)
        self.say_n("13_3", F(e3), F(TT("an explicit function of \u03bb", 0, -0.4, GLD, 26)), F(TT("example:  s = 3, 1, 0.2     \u03b1* = 1, 1, 1     \u03c3 = 1", 0, -1.8, WHITE, 26)))
        self.clear()
        self.H("Total expected error")
        sv = np.array([3, 1, 0.2])
        bi = lambda l: float(np.sum(l ** 2 / (sv ** 2 + l) ** 2))
        va = lambda l: float(np.sum(sv ** 2 / (sv ** 2 + l) ** 2))
        ax = axes([0, 4, 1], [0, 4, 1], 7.6, 4.6, LEFT * 2.2 + DOWN * 0.5)
        ls = np.linspace(0.02, 4, 800)
        x0 = float(ls[np.argmax(np.array([bi(q) + va(q) for q in ls]) <= 4)])
        cb = ax.plot(bi, x_range=[0, 4, 0.01], use_smoothing=False, color=REDc, stroke_width=5)
        cv = ax.plot(lambda l: min(va(l), 4), x_range=[x0, 4, 0.01], use_smoothing=False, color=BLUEc, stroke_width=5)
        ct = ax.plot(lambda l: min(bi(l) + va(l), 4), x_range=[x0, 4, 0.01], use_smoothing=False, color=GLD, stroke_width=6)
        tot = [bi(l) + va(l) for l in ls]
        im = int(np.argmin(tot))
        mk = Dot(ax.c2p(ls[im], tot[im]), radius=0.1, color=GRNc)
        k1 = TT("bias\u00b2", 4.2, 2.0, REDc, 24, 3)
        k2 = TT("variance", 4.2, 1.4, BLUEc, 24, 3)
        k3 = TT("total error", 4.2, 0.8, GLD, 24, 3)
        xl = Tx("\u03bb", 24).next_to(ax, RIGHT, buff=0.15).shift(DOWN * 2.2)
        self.say_n("13_4", [F(ax), F(xl)], [Create(cb), F(k1)], [Create(cv), F(k2)], [Create(ct), F(k3)], cont(ShowPassingFlash(ct.copy().set_color(WHITE), time_width=0.4), 3.0))
        self.say_n("13_5", F(TT("OLS (\u03bb = 0): %.1f" % va(0), 4.4, -0.2, REDc, 24, 4.4)), [F(mk), F(TT("best ridge (\u03bb \u2248 %.1f): %.2f" % (ls[im], tot[im]), 4.4, -0.9, GRNc, 24, 4.4))],
                   F(TT("more than 10 times lower", 4.4, -1.8, GLD, 24, 4.4)), F(TT("variance was the real enemy", 4.4, -2.5, BLUEc, 24, 4.4)))
        self.clear()
        self.H("Not a lucky example")
        t = EQ(r"\frac{d}{d\lambda}\mathrm{MSE}\Big|_{\lambda=0}=-\sum_i\frac{2\sigma^2}{s_i^2}<0", 0.9, 40)
        om = self.om("happy", DL)
        self.say_n("13_6", F(TT("is this a lucky example?", 0, 2.4, GREY_B, 26)), F(om), F(t), F(TT("bias\u00b2 is quadratic in \u03bb: slope zero at 0", 0, -0.6, REDc, 24)),
                   F(TT("variance has a strictly negative slope", 0, -1.3, BLUEc, 24)), F(TT("so a small enough \u03bb always lowers the total error", 0, -2.1, GLD, 26)),
                   F(TT("some ridge estimator always beats least squares", 0, -2.8, GRNc, 26)), F(TT("how large? cross-validation", 1.5, -3.5, WHITE, 24, 6)))
