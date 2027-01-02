from ml11v import *

F = FadeIn


class Ff:
    def sc17_paths(self):
        self.H("Regularization paths: ridge versus lasso")
        R = np.random.RandomState(3)
        n, d = 80, 8
        C = np.array([[0.5 ** abs(i - j) for j in range(d)] for i in range(d)])
        X = R.multivariate_normal(np.zeros(d), C, n)
        X = (X - X.mean(0)) / X.std(0)
        th = np.array([3, -2, 0, 0, 1.5, 0, 0, 0.])
        y = X @ th + 2 * R.normal(size=n)
        y = y - y.mean()
        lmax = 2 * np.abs(X.T @ y).max()
        lr = np.logspace(-0.5, 4.2, 60)
        ll = np.logspace(np.log10(lmax) - 3.3, np.log10(lmax) + 0.05, 60)
        PR = np.array([ridge(X, y, l) for l in lr])
        PL, t0 = [], None
        for l in ll[::-1]:
            t0 = lasso_cd(X, y, l, iters=200, th0=t0)
            PL.append(t0.copy())
        PL = np.array(PL[::-1])
        cols = [BLUEc, REDc, GREY_C, GREY_C, GRNc, GREY_C, GREY_C, GREY_C]
        axR = axes([-0.5, 4.2, 1], [-3, 3.2, 1], 5.6, 3.8, LEFT * 3.4 + DOWN * 0.3)
        axL = axes([np.log10(ll[0]), np.log10(ll[-1]), 1], [-3, 3.2, 1], 5.6, 3.8, RIGHT * 3.4 + DOWN * 0.3)

        def paths(a, lams, P):
            return VGroup(*[a.plot_line_graph(np.log10(lams), P[:, j], line_color=cols[j], add_vertex_dots=False, stroke_width=4 if th[j] else 2.5)["line_graph"] for j in range(d)])
        pR, pL = paths(axR, lr, PR), paths(axL, ll, PL)
        tR = Tx("ridge: weights vs log \u03bb", 22, WHITE).next_to(axR, UP, buff=0.15)
        tL = Tx("lasso: weights vs log \u03bb", 22, WHITE).next_to(axL, UP, buff=0.15)
        key = TT("8 correlated features    coloured: truly matter (3)    grey: pure noise (5)", 0, -2.75, WHITE, 20)
        dR = VGroup(*[Dot(axR.c2p(np.log10(lr[0]), v), radius=0.07, color=c) for v, c in zip(PR[0], cols)])
        dL = VGroup(*[Dot(axL.c2p(np.log10(ll[0]), v), radius=0.07, color=c) for v, c in zip(PL[0], cols)])
        grows = TT("\u03bb grows to the right", 0, -3.3, GLD, 22)
        self.say_n("17_1", [F(axR), F(axL), F(tR), F(tL), F(key)], F(grows), [F(dR), F(dL)])
        self.play(FadeOut(grows), run_time=0.3)
        self.say_n("17_2", cont(Create(pR), 4.0), F(TT("noise features stay small but nonzero", -3.4, -3.3, GREY_B, 20, 5.4)), F(TT("nothing is dropped", -3.4, -3.75, REDc, 20, 4)))
        self.say_n("17_3", cont(Create(pL), 4.0), F(TT("noise features reach zero early", 3.4, -3.3, GREY_B, 20, 5.4)), F(TT("far right: all zero", 3.4, -3.75, REDc, 20, 4)),
                   cont(ShowPassingFlash(pL[0].copy().reverse_points().set_color(WHITE), time_width=0.4), 3.0))
        self.play(FadeOut(*[m for m in self.mobjects if isinstance(m, Text) and m.get_center()[1] < -2.4]), run_time=0.4)
        e = EQ(r"\lambda_{\max}=2\,\|X^{\top}y\|_\infty", -3.2, 36)
        edge = DashedLine(axL.c2p(np.log10(lmax), -3), axL.c2p(np.log10(lmax), 3), color=GLD)
        self.say_n("17_4", Create(edge), F(TT("at \u03b8 = 0: every correlation must be at most \u03bb/2", 0, -2.6, WHITE, 22)), F(e), F(TT("software starts the path here", 4.7, -3.2, GLD, 20, 4)))

    def sc18_enet(self):
        self.H("Part 4: the elastic net")
        e = EQ(r"\min_\theta\ \|y-X\theta\|^2+\lambda_1\|\theta\|_1+\lambda_2\|\theta\|_2^2", -0.9, 40)
        w1 = card("Weakness 1\ncorrelated features: picks one, ignores the rest", REDc, w=6.2, h=1.2, fs=20).move_to(UP * 1.6 + LEFT * 3.3)
        w2 = card("Weakness 2\nd > n: selects at most n features", REDc, w=6.2, h=1.2, fs=20).move_to(UP * 1.6 + RIGHT * 3.3)
        self.say_n("18_1", F(TT("the lasso has two weaknesses", 0, 2.7, GREY_B, 22)), F(w1), F(w2), F(e), F(TT("prior: a blend of Laplace and Gaussian", 0, -2.4, PUR, 26)))
        self.clear()
        self.H("The shape of the elastic net")
        al = 0.65

        def ren(t):
            c = abs(np.cos(t)) + abs(np.sin(t))
            a, b = 1 - al, al * c
            return (-b + np.sqrt(b * b + 4 * a)) / (2 * a)
        c0, k = P2(-2.2, -0.35), 2.2
        pts = [c0 + k * ren(t) * np.array([np.cos(t), np.sin(t), 0]) for t in np.linspace(0, TAU, 200)]
        en = VMobject(color=PUR, stroke_width=6).set_fill(PUR, opacity=0.12)
        en.set_points_smoothly(pts + [pts[0]])
        dia = Polygon(c0 + k * RIGHT, c0 + k * UP, c0 + k * LEFT, c0 + k * DOWN, color=GLD, stroke_width=3)
        cir = Circle(radius=k, color=BLUEc, stroke_width=3).move_to(c0)
        ax = VGroup(Line(c0 + P2(-2.6, 0), c0 + P2(2.6, 0), color=GREY_B, stroke_width=2), Line(c0 + P2(0, -2.6), c0 + P2(0, 2.6), color=GREY_B, stroke_width=2))
        self.say_n("18_2", [F(ax), Create(dia), Create(cir), Create(en), F(TT("lasso diamond", 3.6, 1.6, GLD, 24, 5)), F(TT("ridge circle", 3.6, 0.9, BLUEc, 24, 5)), F(TT("elastic net", 3.6, 0.2, PUR, 24, 5))],
                   [F(VGroup(*[Dot(c0 + k * p, radius=0.11, color=WHITE) for p in (RIGHT, UP, LEFT, DOWN)])), F(TT("corners kept: exact zeros", 3.6, -1.0, WHITE, 24, 5.4))],
                   F(TT("curved edges: fixes tie breaking", 3.6, -1.8, GRNc, 24, 5.4)))
        self.clear()
        self.H("Two identical copies of one feature")
        D = np.random.RandomState(4)
        xs = D.normal(size=60)
        Xd = np.c_[xs, xs]
        yd = 3 * xs + D.normal(0, 1, 60)
        thr, thl = ridge(Xd, yd, 12.0), lasso_cd(Xd, yd, 40.0)
        the = lasso_cd(Xd, yd, 30.0, iters=400, l2=12.0)

        def bars(th, cx, c, lab):
            g = VGroup()
            base = DOWN * 1.6 + RIGHT * cx
            for i, v in enumerate(th):
                r = Rectangle(width=0.8, height=max(1.1 * abs(v), 0.02), color=c, fill_opacity=0.85, stroke_width=0).move_to(base + RIGHT * (0.95 * (i - 0.5)), aligned_edge=DOWN)
                g.add(r, Tx("%.2f" % v, 20, WHITE).next_to(r, UP, buff=0.08))
            g.add(Tx(lab, 22, c).move_to(base + DOWN * 0.4))
            return g
        self.say_n("18_3", F(TT("true total effect of the two copies: 3", 0, 2.4, WHITE, 24)), F(bars(thr, -4.2, BLUEc, "ridge: equal shares")), F(bars(thl, 0, GLD, "lasso: one takes all")),
                   F(TT("which one is an accident of the algorithm", 0, -2.75, GLD, 22)), F(bars(the, 4.2, PUR, "elastic net: split and shrink")))
        self.clear()
        self.H("Why ridge splits and the lasso ties")
        ax = axes([-0.5, 3.5, 1], [-0.5, 3.5, 1], 4.4, 4.4, LEFT * 3.6 + DOWN * 0.5)
        line = ax.plot(lambda a: 3 - a, x_range=[0, 3], color=GLD, stroke_width=6)
        al_ = Tx("weight a", 20).next_to(ax, DOWN, buff=0.1)
        bl_ = Tx("weight b", 20).rotate(PI / 2).next_to(ax, LEFT, buff=0.1)
        circ = Circle(radius=np.linalg.norm(ax.c2p(1.5, 1.5) - ax.c2p(0, 0)), color=BLUEc, stroke_width=4).move_to(ax.c2p(0, 0))
        circ = Arc(radius=circ.radius, start_angle=0, angle=PI / 2, arc_center=ax.c2p(0, 0), color=BLUEc, stroke_width=4)
        mid = Dot(ax.c2p(1.5, 1.5), radius=0.12, color=GRNc)
        self.say_n("18_4", [F(ax), F(al_), F(bl_)], [Create(line), F(TT("only a + b = c matters for the fit", 2.8, 1.8, GLD, 24, 7))],
                   [Create(circ), F(mid), F(TT("a\u00b2 + b\u00b2 is smallest at a = b", 2.8, 0.7, BLUEc, 24, 7))],
                   [F(TT("|a| + |b| = c for every split: all tie", 2.8, -0.4, REDc, 24, 7)), cont(ShowPassingFlash(line.copy().set_color(WHITE), time_width=0.5), 3.0)],
                   F(TT("a strictly convex term picks the even split", 2.8, -1.5, PUR, 24, 7)))
        self.say_n("18_5", F(TT("the grouping effect: correlated features share credit", 2.8, -2.6, GRNc, 24, 7)), F(TT("libraries: overall strength + L1/L2 mix, tune both by CV", 0, -3.5, WHITE, 22)))

    def sc19_family(self):
        self.H("A family of penalties and the priors behind them")

        def shape(q, c, colour):
            pts = []
            for t in np.linspace(0, TAU, 300):
                co, si = np.cos(t), np.sin(t)
                if q == np.inf:
                    m = max(abs(co), abs(si))
                    pts.append(c + 1.4 * np.array([co / m, si / m, 0]))
                else:
                    pts.append(c + 1.4 * np.array([np.sign(co) * abs(co) ** (2 / q), np.sign(si) * abs(si) ** (2 / q), 0]))
            m = VMobject(color=colour, stroke_width=5).set_fill(colour, opacity=0.12)
            m.set_points_as_corners(pts + [pts[0]])
            return m
        xs, cols_ = [-5.1, -1.7, 1.7, 5.1], [REDc, GLD, BLUEc, PUR]
        sh = [shape(q, P2(x, 0.4), c) for x, q, c in zip(xs, [0.5, 1, 2, np.inf], cols_)]
        tt = [TT(s, x, 2.4, c, 20, 3.2) for x, s, c in zip(xs, ["q = 1/2: spiky", "q = 1: diamond (lasso)", "q = 2: disc (ridge)", "q = \u221e: square"], cols_)]
        eq = EQ(r"\sum_j|\theta_j|^q\le t", -2.4, 44)
        self.say_n("19_1", F(eq), [F(sh[2]), F(tt[2]), F(sh[1]), F(tt[1])], [F(sh[0]), F(tt[0])], [F(sh[3]), F(tt[3])], F(TT("infinity limits the single largest weight", 0, -3.4, PUR, 22)))
        self.clear()
        # the same unit balls in three dimensions
        self.H("The same family in three dimensions")

        def ball(q, x, c):
            cen = np.array([x, 0, 0])
            if q == np.inf:
                return Cube(side_length=2.0, fill_color=c, fill_opacity=0.5, stroke_color=c, stroke_width=2).move_to(cen)
            p = 2 / q
            pw = lambda a: np.sign(a) * np.abs(a) ** p

            def f(u, v):
                return cen + 1.3 * np.array([pw(np.cos(u) * np.cos(v)), pw(np.sin(u) * np.cos(v)), pw(np.sin(v))])
            return surf(f, c, (0, TAU), (-PI / 2, PI / 2), (24, 16), 0.65, 0 if q < 1 else 0.5)
        balls = [ball(q, x, c) for x, q, c in zip(xs, [0.5, 1, 2, np.inf], cols_)]
        labs = [self.fix(TT(s, x, -2.6, c, 22, 3)) for x, s, c in zip(xs, ["q = 1/2", "q = 1", "q = 2", "q = \u221e"], cols_)]
        self.view(68, -80, 0.92)
        t1 = self.fix(TT("q \u2192 0: counts nonzero weights = best subset selection (combinatorial)", 0, 2.4, REDc, 22))
        t2 = self.fix(TT("q = 1: the nearest convex penalty, so efficient to solve", 0, 1.8, GLD, 22))
        t3 = self.fix(TT("q < 1: sparser still, but not convex", 0, -3.4, GREY_B, 22))
        self.say_n("19_2", [F(balls[0]), F(labs[0]), F(t1)] + self.go(3.0, 70, -65, 0.92), [F(balls[1]), F(balls[2]), F(balls[3]), F(labs[1]), F(labs[2]), F(labs[3])] + self.go(3.0, 62, -100, 0.92),
                   [F(t2)] + self.go(3.0, 70, -75, 0.92), [F(t3)] + self.go(3.0, 60, -90, 0.92))

    def sc20_practice(self):
        self.H("Practical rules for regularized regression")
        c1 = card("1. Standardize the features", BLUEc, w=5.4, h=0.9, fs=24).move_to(UP * 2.0)
        e1 = EQ(r"x_j\to c\,x_j\ \Rightarrow\ \theta_j\to\theta_j/c\ \Rightarrow\ \lambda\theta_j^2\to\lambda\theta_j^2/c^2", 0.5, 36)
        self.say_n("20_1", F(c1), F(TT("rescale a feature by c", 0, -0.6, WHITE, 24)), F(e1), F(TT("the penalty depends on units: cm and m give different models", 0, -1.7, REDc, 24)),
                   F(TT("so: subtract the mean, divide by the standard deviation", 0, -2.7, GRNc, 26)))
        self.clear()
        self.H("Practical rules for regularized regression")
        c2 = card("2. Do not penalize the intercept", GRNc, w=5.8, h=0.9, fs=24).move_to(UP * 2.0)
        e2 = EQ(r"\hat\theta_0=\bar y-\bar x^{\top}\hat\theta", -1.4, 44)
        self.say_n("20_2", F(c2), F(TT("it only sets the overall level; shrinking it depends on where labels are centred", 0, 0.5, WHITE, 22)),
                   [F(TT("centre y and X, fit with the penalty, then recover:", 0, -0.4, GRNc, 24)), F(e2)])
        self.clear()
        self.H("Practical rules for regularized regression")
        c3 = card("3. Choose \u03bb by validation", GLD, w=5.4, h=0.9, fs=24).move_to(UP * 2.0)
        line = NumberLine(x_range=[-3, 3, 1], length=10, color=GREY_B).move_to(DOWN * 0.6)
        labs = VGroup(*[Tx(s, 20).next_to(line.n2p(i - 3), DOWN, buff=0.2) for i, s in enumerate(["0.001", "0.01", "0.1", "1", "10", "100", "1000"])])
        dots = VGroup(*[Dot(line.n2p(i), radius=0.1, color=GLD) for i in range(-3, 4)])
        self.say_n("20_3", [F(c3), F(TT("never by training error: it always prefers \u03bb = 0", 0, 0.8, REDc, 24))], [F(line), F(labs), LaggedStart(*[F(d) for d in dots], lag_ratio=0.2)],
                   F(TT("\u03bb \u2192 0: least squares (high variance)", -3.5, -2.0, REDc, 22, 6)), F(TT("\u03bb \u2192 \u221e: predict the average (high bias)", 3.5, -2.0, BLUEc, 22, 6)),
                   F(TT("next video: making this choice honestly", 0, -3.0, GRNc, 26)))

    def sc21_summary(self):
        self.H("What to remember")
        rows = [("Gaussian noise", "squared error", "least squares is maximum likelihood", BLUEc), ("+ Gaussian prior", "ridge", "closed form, smooth shrinkage,\nfilter s\u00b2/(s\u00b2+\u03bb)", GRNc),
                ("+ Laplace prior", "lasso", "soft thresholding, exact zeros,\nfeature selection", GLD), ("+ both priors", "elastic net", "sparse, and shares credit\namong correlated features", PUR)]
        g = VGroup()
        for a, b, c, col_ in rows:
            r = VGroup(card(a, col_, w=2.9, h=0.8, fs=20), Tx("\u2192", 24, col_), card(b, col_, w=2.2, h=0.8, fs=22), fitw(Tx(c, 20, WHITE), 6.3)).arrange(RIGHT, buff=0.25)
            g.add(r)
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(UP * 0.2)
        fitw(g, 13.2)
        self.say_n("21_1", F(TT("collecting what we learned", 0, 2.7, GREY_B, 22)), F(g[0]), F(g[1]))
        self.say_n("21_2", F(g[2]), F(g[3]))
        z = col(Tx("a loss is a noise model;  a regularizer is a prior;  \u03bb = \u03c3\u00b2 / \u03c4\u00b2", 24, GRNc), Tx("penalized fits trade a little bias for a large drop in variance", 24, GLD)).move_to(DOWN * 2.85)
        self.say_n("21_3", Create(SurroundingRectangle(g, color=GREY_D, buff=0.15)), F(z[0]), F(z[1]))
        self.clear()
        self.H("Next: how do we choose \u03bb honestly?")
        c = cardsrow([("k-fold\ncross-validation", BLUEc), ("leave one out,\nand the shortcut", GRNc), ("nested CV and\nmodel selection", GLD), ("learning curves,\ndebugging", REDc)], w=3.05, h=1.5, fs=20).move_to(UP * 0.9)
        self.say_n("21_4", F(TT("we said: held out data. but how?", 0, 2.5, GREY_B, 24)), LaggedStart(*[F(x) for x in c], lag_ratio=0.5))
        om = self.om("curious", DR, 0.7)
        self.say_n("21_5", [F(om), F(TT("why can training error never pick \u03bb?", 0, -1.3, GLD, 28))], F(TT("and how large is the lie?", 0, -2.3, REDc, 26)))

    def sc22_end(self):
        self.hush(9)
        a = Text("Next video", font_size=30, color=GREY_B).shift(UP * 2.4)
        b = Text("Cross-validation and model selection", font_size=40, color=GLD).shift(UP * 1.4)
        om = Omega("happy").scale(0.8).shift(DOWN * 1.4)
        self.play(F(a), F(b), F(om), run_time=1.5)
        self.wait(6)
        self.play(FadeOut(a, b, om), run_time=1)
