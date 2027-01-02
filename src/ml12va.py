from ml12v import *

F = FadeIn


def noisy_sine(seed=1, n=20):
    R = np.random.RandomState(seed)
    x = R.uniform(0, 1, n)
    y = np.sin(2 * np.pi * x) + R.normal(0, .3, n)
    xt = R.uniform(0, 1, 4000)
    yt = np.sin(2 * np.pi * xt) + R.normal(0, .3, 4000)
    return x, y, xt, yt


class A:
    def sc00_title(self):
        self.hush(5)
        a = Text("Machine Learning from the Ground Up", font_size=44, color=WHITE).shift(UP * 1.6)
        b = TT("Unit 1, video 2: cross-validation and model selection", 0, 0.6, GLD, 30)
        om = Omega("happy").scale(0.8).shift(DOWN * 1.6)
        self.play(F(a), F(b), F(om), run_time=1.5)
        self.wait(1.5)
        self.play(om.to_pose("curious"))
        self.wait(1)

    def sc01_open(self):
        self.H("The knob we never set")
        algs = cardsrow([("ridge", BLUEc), ("lasso", GLD), ("elastic net", PUR)], w=2.8).move_to(UP * 1.7)
        knob = Circle(radius=0.75, color=GREY_B, stroke_width=5).move_to(DOWN * 0.2)
        hand = Line(knob.get_center(), knob.get_center() + UP * 0.7, color=GLD, stroke_width=7)
        lam = M(r"\lambda", 56).next_to(knob, RIGHT, buff=0.4)
        q = TT("chosen on held out data. but how?", 0, -1.6, REDc, 26)
        goals = VGroup(*[card(t, c, w=3.0, h=0.9, fs=20) for t, c in (("why training\nerror lies", REDc), ("how to measure\nhonestly", BLUEc), ("the ridge\nshortcut", GRNc), ("the traps", GLD))]).arrange(RIGHT, buff=0.2).move_to(DOWN * 3.0)
        self.say_n("01_1", F(algs), [Create(knob), Create(hand), F(lam)], [F(q), cont(Rotate(hand, -2.2, about_point=knob.get_center()), 2.0)],
                   F(TT("that is today", 0, -2.1, WHITE, 22)), LaggedStart(*[F(g) for g in goals], lag_ratio=0.3))
        self.clear()
        self.H("Today's map")
        c = [card(t, col_, w=4.2, h=1.3, fs=22) for t, col_ in (("1. The lie of\ntraining error", REDc), ("2. Hold-out and\nk-fold CV", BLUEc), ("3. Leave-one-out\nand its shortcut", GRNc), ("4. Leaks and\nnested CV", GLD), ("5. Learning curves\nand debugging", PUR))]
        VGroup(*c[:3]).arrange(RIGHT, buff=0.2).move_to(UP * 0.9)
        VGroup(*c[3:]).arrange(RIGHT, buff=0.2).move_to(DOWN * 0.8)
        self.say_n("01_2", F(TT("the plan", 0, 2.3, GREY_B, 24)), F(c[0]), F(c[1]), F(c[2]), F(c[3]), F(c[4]))

    def sc02_lie(self):
        self.H("The training error always flatters the model")
        x, y, xt, yt = noisy_sine()

        def panel(deg, cx, colour):
            ax = axes([0, 1, 0.5], [-1.8, 1.8, 1], 3.8, 3.2, P2(cx, 0.4))
            p, tr, _ = fit_err(x, y, xt, yt, deg)
            cv = ax.plot(lambda t: float(np.clip(p(t), -1.7, 1.7)), x_range=[0, 1, 0.005], color=colour, stroke_width=5, use_smoothing=False)
            dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.05, color=BLUEc) for a, b in zip(x, y)])
            lab = Tx("degree %d\ntraining error %.3f" % (deg, tr), 22, colour).next_to(ax, DOWN, buff=0.2)
            return ax, dots, cv, lab
        ps = [panel(1, -4.3, REDc), panel(3, 0, GRNc), panel(11, 4.3, GLD)]
        self.say_n("02_1", [F(p[0]) for p in ps] + [F(p[1]) for p in ps], [Create(ps[0][2]), F(ps[0][3])],
                   [Create(ps[1][2]), F(ps[1][3])], cont(Create(ps[2][2]), 2.5), F(ps[2][3]))
        self.play(*[FadeOut(*p) for p in ps], run_time=0.6)
        degs = list(range(1, 10))
        trn, tst = zip(*[fit_err(x, y, xt, yt, d)[1:] for d in degs])
        ax = axes([0.5, 9.5, 1], [0, 0.8, 0.2], 7.4, 4.2, LEFT * 2.2 + DOWN * 0.4)
        cT = ax.plot_line_graph(degs, trn, line_color=BLUEc, vertex_dot_radius=0.07, stroke_width=5)
        cE = ax.plot_line_graph(degs, [min(v, 0.78) for v in tst], line_color=REDc, vertex_dot_radius=0.07, stroke_width=5)
        xl = Tx("polynomial degree (1 to 9)", 20).next_to(ax, DOWN, buff=0.12)
        yl = Tx("mean squared error (clipped at 0.8)", 20).rotate(PI / 2).next_to(ax, LEFT, buff=0.12)
        k1 = TT("training error:\nonly goes down", 4.6, 1.6, BLUEc, 22, 4.4)
        k2 = TT("error on fresh data:\ndown, then up", 4.6, 0.4, REDc, 22, 4.4)
        self.say_n("02_2", [F(ax), F(xl), F(yl)], [Create(cT["line_graph"]), F(cT["vertex_dots"]), F(k1)],
                   [F(cE["vertex_dots"][0]), F(k2)], cont(AnimationGroup(Create(cE["line_graph"]), F(cE["vertex_dots"][1:])), 3.0))
        worst = Circle(radius=0.22, color=GLD, stroke_width=5).move_to(cT["vertex_dots"][-1])
        self.say_n("02_3", Create(worst), F(TT("smallest training error\n= the worst model", 4.6, -0.9, GLD, 22, 4.4)),
                   F(DashedLine(cT["vertex_dots"][-1].get_center(), cE["vertex_dots"][-1].get_center(), color=GLD)), F(TT("we need data not used for fitting", 4.6, -2.2, WHITE, 22, 4.4)))

    def sc03_optimism(self):
        self.H("How big is the lie?")
        e0 = EQ(r"y=X\theta^\star+\varepsilon,\qquad \hat y=Hy,\qquad H=X(X^{\top}X)^{-1}X^{\top},\qquad \mathrm{tr}\,H=d", 0.8, 34)
        self.say_n("03_1", F(TT("linear least squares: we can compute it exactly", 0, 2.2, GLD, 24)), F(e0),
                   F(TT("compare two errors at the same n inputs", 0, -0.9, WHITE, 24)))
        self.clear()
        # the noise split by the projection, in three dimensions
        self.H("Where the noise goes")
        a1, a2 = np.array([2.4, 0.2, 0.0]), np.array([0.4, 2.2, 0.0])
        off = np.array([0.6, -0.5, -0.8])
        plane = surf(lambda u, v: off + u * a1 + v * a2, BLUEc, (-0.6, 1.1), (-0.6, 1.1), (8, 8), 0.25)
        eps = np.array([1.5, 1.2, 2.0])
        flat = np.array([eps[0], eps[1], 0])
        arrow = lambda a, b, c: Arrow3D(a + off, b + off, color=c, thickness=0.025, height=0.25, base_radius=0.09)
        A = arrow(ORIGIN, eps, GLD)
        B_ = arrow(ORIGIN, flat, REDc)
        res = Line(off + flat, off + eps, color=GRNc, stroke_width=7)
        k = lambda s, c, yy: self.fix(TT(s, -4.4, yy, c, 22, 4.6))
        k1 = k("blue: column space\n(d directions)", BLUEc, 2.1)
        k2 = k("gold: the noise \u03b5", GLD, 1.1)
        k3 = k("green: (I \u2212 H)\u03b5, the residual\n(n \u2212 d directions)", GRNc, 0.0)
        k4 = k("red: H\u03b5, absorbed\nby the fit", REDc, -1.2)
        e1 = self.fix(EQ(r"\mathbb{E}\|y-\hat y\|^2=\sigma^2\,(n-d)", -3.2, 38))
        self.view(68, -62)
        self.say_n("03_2", [F(plane), F(k1), F(A), F(k2)], [Create(res), F(k3)] + self.go(3.0, 72, -45), [F(B_), F(k4)] + self.go(3.0, 65, -70),
                   [F(e1)] + self.go(3.0, 70, -55), self.go(4.0, 60, -40))
        self.clear()
        self.H("Training error versus fresh error")
        e1 = EQ(r"\mathbb{E}\,\|y-\hat y\|^2=\sigma^2\,(n-d)", 2.1, 36)
        t1 = TT("training", -5.0, 2.1, BLUEc, 24, 2.6)
        e2 = EQ(r"\mathbb{E}\,\|y^{\ast}-\hat y\|^2=\mathbb{E}\,\|\varepsilon^{\ast}\|^2+\mathbb{E}\,\|H\varepsilon\|^2", 0.5, 36)
        e3 = EQ(r"=n\sigma^2+d\sigma^2=\sigma^2\,(n+d)", -0.6, 36)
        self.add(e1, t1)
        self.say_n("03_3", F(TT("fresh labels, same inputs", 0, 1.3, REDc, 24)), F(e2), [F(TT("absorbed noise: d\u03c3\u00b2", 4.2, -0.6, REDc, 22, 4))], F(e3),
                   F(TT("the two differ by 2d\u03c3\u00b2", 0, -1.9, GLD, 28)))
        self.clear()
        self.H("How big is the lie? Exactly 2\u03c3\u00b2d/n")
        e3 = EQ(r"\underbrace{\mathbb{E}\,[\text{test MSE}]}_{\sigma^2(1+d/n)}-\underbrace{\mathbb{E}\,[\text{train MSE}]}_{\sigma^2(1-d/n)}=\frac{2\sigma^2 d}{n}", 0.6, 44)
        self.say_n("03_4", [F(e3), Create(SurroundingRectangle(e3, color=GLD, buff=0.2))], F(TT("grows with d, shrinks with n", 0, -1.4, GRNc, 28)),
                   F(TT("each fitted parameter costs two units of noise in the gap", 0, -2.5, WHITE, 24)))
        self.clear()
        self.H("Checking the formula by simulation")
        R = np.random.RandomState(7)
        n, d = 30, 5
        X = R.normal(size=(n, d))
        th = R.normal(size=d)
        tr, te = [], []
        for _ in range(4000):
            yy = X @ th + R.normal(size=n)
            ys = X @ th + R.normal(size=n)
            b = ols(X, yy)
            tr.append(np.mean((yy - X @ b) ** 2))
            te.append(np.mean((ys - X @ b) ** 2))
        vals = [np.mean(tr), np.mean(te)]
        pred = [(n - d) / n, (n + d) / n]
        g = bars(vals, [BLUEc, REDc], ["training", "fresh"], -3.4, -1.9, 2.8, 2.6, "%.3f", 1.4)
        lines = [DashedLine(P2(x - 1.0, -1.9 + 2.8 * p), P2(x + 1.0, -1.9 + 2.8 * p), color=GLD, stroke_width=4) for x, p in zip((-4.7, -2.1), pred)]
        t = col(Tx("n = 30, d = 5, \u03c3\u00b2 = 1", 22, WHITE), Tx("4000 repetitions", 22, GREY_B), Tx("gold dashed lines: theory", 22, GLD),
                Tx("train:  1 \u2212 d/n = %.3f" % pred[0], 22, BLUEc), Tx("fresh:  1 + d/n = %.3f" % pred[1], 22, REDc), buff=0.3).move_to(RIGHT * 3.3 + UP * 0.2)
        self.say_n("03_5", [F(t[0]), F(t[1]), F(g[0])], [F(g[1]), Create(lines[0]), F(t[2]), F(t[3])], [F(g[2]), Create(lines[1]), F(t[4])],
                   F(TT("exact, not a rough guide", 3.3, -2.2, GRNc, 26, 6)))
        self.clear()
        self.H("The same idea for ridge: Mallows Cp")
        e = EQ(r"d\ \to\ \mathrm{df}(\lambda)=\sum_i\frac{s_i^2}{s_i^2+\lambda}", 1.4, 40)
        e2 = EQ(r"C_p=\text{train MSE}+\frac{2\hat\sigma^2\,\mathrm{df}(\lambda)}{n}", -0.5, 42)
        self.say_n("03_6", F(e), [F(e2), F(TT("the ancestor of AIC", 0, -1.8, GLD, 24))], F(TT("valid for: linear model, Gaussian noise", 0, -2.5, GREY_B, 24)),
                   F(TT("otherwise: a method with no such assumptions", 0, -3.3, GRNc, 26)))

    def sc04_holdout(self):
        self.H("Hold out data the model never sees")
        W, x0 = 11.0, -5.5
        bs = []
        for t, f, c in (("training  60%", 0.6, BLUEc), ("validation  20%", 0.2, GLD), ("test  20%", 0.2, REDc)):
            r = Rectangle(width=W * f, height=0.9, color=c, fill_opacity=0.25, stroke_width=3).move_to(P2(x0 + W * f / 2, 1.8))
            x0 += W * f
            bs.append(VGroup(r, Tx(t, 22, c).move_to(r)))
        whole = Rectangle(width=W, height=0.9, color=GREY_B, stroke_width=3).move_to(P2(0, 1.8))
        self.say_n("04_1", Create(whole), [FadeOut(whole), F(bs[0])], F(bs[1]), [F(bs[2]), F(TT("locked away until the very end", 3.3, 0.9, REDc, 20, 4.6))])
        roles = col(Tx("training set: fit the weights", 24, BLUEc), Tx("validation set: choose the degree, \u03bb, the features", 24, GLD),
                    Tx("test set: report the final number, once", 24, REDc), buff=0.35).move_to(DOWN * 0.7)
        self.say_n("04_2", F(TT("one job each", -3.0, 0.75, WHITE, 24, 4)), F(roles[0]), F(roles[1]), F(roles[2]),
                   F(TT("peek, change, peek again: the test number is no longer honest", 0, -2.8, REDc, 24)))
        self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, (Text, VGroup)) and m.get_center()[1] < 1.2], run_time=0.5)
        grid = ["0.01", "0.1", "1", "10", "100"]
        err = [0.9, 0.7, 0.45, 0.6, 0.85]
        g = bars(err, [GREY_B, GREY_B, GRNc, GREY_B, GREY_B], ["\u03bb = " + s for s in grid], -2.5, -2.3, 2.4, 1.7, "%.2f", 0.9)
        note = TT("illustrative numbers", 3.9, -2.9, GREY_B, 20, 3.4)
        self.say_n("04_3", F(g[0]), [F(*g[1:]), F(note)], [g[3][0].animate.set_fill(GLD), F(TT("best \u03bb: lowest validation error", 3.9, -0.4, GRNc, 22, 4.8))],
                   F(TT("refit on train + validation,\nthen touch the test set once", 3.9, -1.7, WHITE, 22, 4.8)))
        self.play(*[FadeOut(m) for m in self.mobjects if m.get_center()[1] < 1.2], run_time=0.5)
        om = self.om("doubtful")
        say = self.say_om("Is the winning score honest?", om)
        self.say_n("04_4", [F(om), F(say)], F(TT("the winner's validation error is itself optimistic", 0, 0.4, REDc, 26)),
                   [FadeOut(say), F(TT("best of many noisy numbers: better than typical by luck", 0, -0.7, GLD, 24))],
                   F(TT("so the test set stays separate: it joined no competition", -0.8, -1.8, GRNc, 24, 10)))
