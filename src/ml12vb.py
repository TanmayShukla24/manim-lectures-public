from ml12v import *

F = FadeIn


class B:
    def sc05_noise(self):
        self.H("A single split is a noisy judge")
        R = np.random.RandomState(40)
        n = 40
        x = R.uniform(0, 1, n)
        y = np.sin(2 * np.pi * x) + R.normal(0, .3, n)
        degs = list(range(1, 10))

        def err(tr, va, d):
            return np.mean((Poly.fit(x[tr], y[tr], d)(x[va]) - y[va]) ** 2)

        def sel_hold():
            idx = R.permutation(n)
            return 1 + int(np.argmin([err(idx[:30], idx[30:], d) for d in degs]))

        def sel_cv():
            f = np.array_split(R.permutation(n), 5)
            e = [sum(err(np.concatenate([f[i] for i in range(5) if i != j]), f[j], d) for j in range(5)) for d in degs]
            return 1 + int(np.argmin(e))
        N_ = 300
        hh = np.bincount([sel_hold() for _ in range(N_)], minlength=10)[1:]
        cc = np.bincount([sel_cv() for _ in range(N_)], minlength=10)[1:]
        dots = VGroup(*[Dot(P2(-5.4 + 0.27 * i, 0.4), radius=0.1, color=BLUEc) for i in range(n)])
        cut = Line(P2(-5.4 + 0.27 * 29.5, 1.0), P2(-5.4 + 0.27 * 29.5, -0.2), color=GLD, stroke_width=5)
        tv = [TT("train: 30", -1.5, -0.6, BLUEc, 22, 4), TT("validate: 10", 3.9, -0.6, GLD, 22, 4)]
        shuffled = np.random.RandomState(1).choice(n, 10, replace=False)
        self.say_n("05_1", F(TT("which points land in validation?", 0, 2.2, WHITE, 26)), F(dots),
                   [Create(cut), F(tv[0]), F(tv[1])] + [d.animate.set_color(GLD) for d in dots[30:]],
                   F(TT("repeat 300 times: which degree wins?", 0, -2.0, GLD, 26)))
        self.clear()
        self.H("A single split is a noisy judge")
        ax1 = axes([0.5, 9.5, 1], [0, 1, 0.5], 5.6, 3.4, LEFT * 3.4 + DOWN * 0.2)
        ax2 = axes([0.5, 9.5, 1], [0, 1, 0.5], 5.6, 3.4, RIGHT * 3.4 + DOWN * 0.2)
        top = max(hh.max(), cc.max())

        def hist(ax, cnt, c):
            return VGroup(*[Rectangle(width=0.42, height=max(3.2 * v / top, 0.02), color=c, fill_opacity=0.85, stroke_width=0).move_to(ax.c2p(d, 0), aligned_edge=DOWN) for d, v in zip(degs, cnt)])

        def nums(ax):
            return VGroup(*[Tx(str(d), 20).move_to(ax.c2p(d, 0) + DOWN * 0.25) for d in degs])
        h1, h2 = hist(ax1, hh, REDc), hist(ax2, cc, GRNc)
        t1 = Tx("one 30/10 split", 22, REDc).next_to(ax1, UP, buff=0.2)
        t2 = Tx("5-fold cross-validation", 22, GRNc).next_to(ax2, UP, buff=0.2)
        l1 = Tx("degree chosen (300 repeats)", 20).next_to(ax1, DOWN, buff=0.5)
        self.say_n("05_2", [F(ax1), F(nums(ax1)), F(t1), F(l1), LaggedStart(*[GrowFromEdge(r, DOWN) for r in h1], lag_ratio=0.1)],
                   F(TT("same data, different answers", -3.4, -3.4, WHITE, 22, 6)), F(TT("a lottery", -3.4, 2.7, REDc, 24, 5)), F(TT("variance of the validation estimate", 2.8, 0.4, GLD, 22, 6.4)))
        self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, Text) and m.get_center()[0] > 0.3 and m.get_center()[1] < 1], run_time=0.4)
        l2 = Tx("degree chosen (300 repeats)", 20).next_to(ax2, DOWN, buff=0.5)
        self.say_n("05_3", [F(ax2), F(nums(ax2)), F(t2), F(l2)], LaggedStart(*[GrowFromEdge(r, DOWN) for r in h2], lag_ratio=0.15),
                   F(TT("every point is validated once: far steadier", 3.4, 2.7, GRNc, 22, 6)))
        self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, Text) and m.get_center()[1] < -2.9], run_time=0.4)
        self.say_n("05_4", F(TT("cross-validation: reuse the data to reduce the luck of the split", 0, -3.4, GRNc, 24)),
                   F(TT("cost: several fits instead of one", 0, -2.95, GREY_B, 20)))

    def sc06_kfold(self):
        self.H("k-fold cross-validation")
        k, W = 5, 10.0
        fw, x0 = W / 5, -5.0
        cell = lambda i, yy, c, o, h=0.55: Rectangle(width=fw * 0.97, height=h, color=c, fill_opacity=o, stroke_width=2).move_to(P2(x0 + fw * (i + 0.5), yy))
        folds = VGroup(*[cell(i, 2.25, GREY_B, 0.15, 0.7) for i in range(k)])
        fl = VGroup(*[Tx("fold %d" % (i + 1), 20).move_to(folds[i]) for i in range(k)])
        sc = [13.1, 12.4, 14.0, 12.9, 13.6]
        rows = []
        for j in range(k):
            yy = 1.25 - 0.7 * j
            rows.append(VGroup(VGroup(*[cell(i, yy, GLD if i == j else BLUEc, 0.5 if i == j else 0.2) for i in range(k)]),
                               Tx("round %d" % (j + 1), 20).move_to(P2(-5.95, yy)), Tx("error %.1f" % sc[j], 20, GLD).move_to(P2(6.0, yy))))
        whole = Rectangle(width=W, height=0.7, color=GREY_B, stroke_width=3).move_to(P2(0, 2.25))
        self.say_n("06_1", Create(whole), [FadeOut(whole), F(folds), F(fl)], F(TT("k = 5", 6.0, 2.25, WHITE, 26, 2)), [F(rows[0][0]), F(rows[0][1])],
                   F(rows[0][2]), F(TT("each fold is validation exactly once", 0, -2.4, GRNc, 24)))
        self.say_n("06_2", Indicate(rows[0][0][0], color=GLD, scale_factor=1.15), [F(rows[1]), F(rows[2])], [F(rows[3]), F(rows[4])],
                   F(TT("every example: validated once, trained on in four rounds", 0, -3.0, WHITE, 24)))
        self.play(*[FadeOut(m) for m in self.mobjects if m.get_center()[1] < -2.1], run_time=0.4)
        e = EQ(r"\mathrm{CV}_k=\frac1k\sum_{j=1}^{k}\ \frac{1}{|F_j|}\sum_{i\in F_j}\big(y_i-x_i^{\top}\hat\theta^{(-F_j)}\big)^2", -2.65, 28)
        self.say_n("06_3", F(e), Create(SurroundingRectangle(e, color=GLD, buff=0.12)), F(TT("compute for every \u03bb; take the lowest", 3.2, -3.6, GRNc, 20, 5)),
                   F(TT("then refit on all the data", -3.2, -3.6, WHITE, 20, 5)))
        self.clear()
        self.H("How many folds?")
        rows_ = [("k = 2", REDc, "trains on half the data:\nthe estimate is pessimistic"), ("k = 5 or 10", GRNc, "the usual choice: little bias,\nmoderate variance, few fits"),
                 ("k = n (leave-one-out)", GLD, "almost no bias; the n models are nearly\nidentical, so their errors are correlated")]
        g = VGroup()
        for t, c, d in rows_:
            ca = card(t, c, w=3.8, h=1.0, fs=22)
            td = fitw(Tx(d, 22, WHITE), 8.0).next_to(ca, RIGHT, buff=0.35)
            g.add(VGroup(ca, td))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(DOWN * 0.1)
        self.say_n("06_4", F(TT("a trade-off", 0, 2.4, GREY_B, 24)), F(g[0]), F(g[2]), Indicate(g[2][1], color=REDc, scale_factor=1.05), F(TT("we will measure this", 0, -2.8, GLD, 24)))
        self.play(*[FadeOut(m) for m in self.mobjects[1:]], run_time=0.5)
        t = col(Tx("shuffle before splitting, unless the order matters", 24, WHITE), Tx("classification: stratify, keep class proportions in every fold", 24, GLD),
                Tx("small data: repeat with several splits and look at the spread", 24, GRNc), buff=0.5).move_to(DOWN * 0.3)
        self.say_n("06_5", F(TT("default: k = 5 or 10", 0, 2.0, WHITE, 30)), F(TT("a few habits help", 0, 1.2, GREY_B, 24)), F(t[0]), F(t[1]), F(t[2]))

    def sc06b_ksim(self):
        self.H("Measuring the bias and noise of CV itself")
        tr, res = ksim()
        ks = (2, 5, 10, 40)
        bias = [float((res[k] - tr).mean()) for k in ks]
        sd = [float(res[k].std()) for k in ks]
        steps = [card(t, c, w=3.0, h=1.2, fs=20) for t, c in (("40 examples,\n15 features, ridge", BLUEc), ("250 independent\ndatasets", GRNc), ("CV estimate for\neach k", GLD), ("true error on\n4000 fresh points", REDc))]
        VGroup(*steps).arrange(RIGHT, buff=0.3).move_to(UP * 0.4)
        self.say_n("06b_1", F(TT("is few folds really pessimistic?", 0, 2.2, WHITE, 26)), F(steps[0]), F(steps[1]), F(steps[2]), F(steps[3]),
                   F(TT("then compare", 0, -1.4, GLD, 28)))
        self.clear()
        self.H("Measuring the bias and noise of CV itself")
        names = ["k = 2", "k = 5", "k = 10", "k = 40"]
        cols_ = [REDc, GLD, GRNc, BLUEc]
        top = max(max(abs(v) for v in bias), max(sd))
        scale = 2.8 / top
        g1 = bars(bias, cols_, names, -3.4, -1.4, scale, 1.45, "%.2f", 0.9)
        g2 = bars(sd, cols_, names, 3.4, -1.4, scale, 1.45, "%.2f", 0.9)
        t1 = TT("average bias\n(CV minus true error)", -3.4, 2.35, WHITE, 22, 6)
        t2 = TT("spread across datasets\n(standard deviation)", 3.4, 2.35, WHITE, 22, 6)
        self.say_n("06b_2", [F(t1), F(g1[0])], F(g1[1]), [F(g1[2]), F(g1[3]), F(g1[4])], F(TT("why 10 is preferred to 2", -3.4, -3.2, GRNc, 22, 6)))
        self.say_n("06b_3", [F(t2), F(g2[0]), F(*g2[1:])], Indicate(g2[-1], color=BLUEc, scale_factor=1.08), F(TT("stable learner: no variance penalty", 3.4, -2.75, GRNc, 20, 6)),
                   F(TT("unstable learners (kNN, deep trees): beware", 3.4, -3.35, REDc, 20, 6.4)))
        self.play(*[FadeOut(m) for m in self.mobjects if m.get_center()[1] < -2.4], run_time=0.4)
        self.say_n("06b_4", F(TT("5 or 10 folds: a safe default", 0, -2.65, GLD, 24)), F(TT("leave-one-out when it is free and the learner is stable", 0, -3.1, WHITE, 22)),
                   F(TT("habits matter more: shuffle, stratify, learn inside the loop", 0, -3.55, GRNc, 22)))

    def sc06c_whatcv(self):
        self.H("What number does cross-validation estimate?")
        tr, res = ksim()
        cv = res[10]
        cc = float(np.corrcoef(tr, cv)[0, 1])
        ax = axes([0.8, 3.2, 0.4], [0, 3.5, 0.5], 5.6, 4.0, LEFT * 3.2 + DOWN * 0.1)
        dots = VGroup(*[Dot(ax.c2p(float(np.clip(a, 0.81, 3.19)), float(np.clip(b, 0.05, 3.45))), radius=0.045, color=BLUEc) for a, b in zip(tr, cv)])
        ref = DashedLine(ax.c2p(0.8, 0.8), ax.c2p(3.2, 3.2), color=GREY_B, stroke_width=3)
        xl = Tx("true error of the fitted model", 20).next_to(ax, DOWN, buff=0.15)
        yl = Tx("10-fold CV estimate", 20).rotate(PI / 2).next_to(ax, LEFT, buff=0.12)
        self.say_n("06c_1", F(TT("a subtle point from recent research", 3.6, 2.3, GREY_B, 22, 6)), [F(ax), F(dots)], [F(xl), F(yl)], Create(ref))
        t = col(Tx("average CV estimate: %.2f" % cv.mean(), 22, GLD), Tx("average true error: %.2f" % tr.mean(), 22, GRNc), Tx("correlation between them: %.2f" % cc, 22, REDc), buff=0.35).move_to(RIGHT * 3.6 + UP * 0.6)
        om = self.om("surprised", DR, 0.5)
        self.say_n("06c_2", F(om), [F(t[0]), F(t[1])], F(t[2]), F(TT("unlucky model and unlucky folds\ngo together", 3.5, -1.2, WHITE, 22, 5)))
        self.clear()
        self.H("What number does cross-validation estimate?")
        a = card("the error of the training procedure,\naveraged over fresh datasets of this size", GRNc, w=9.0, h=1.4, fs=24).move_to(UP * 1.2)
        b = card("not the error of the one model you fitted", REDc, w=9.0, h=1.0, fs=24).move_to(DOWN * 0.5)
        self.say_n("06c_3", F(TT("the right reading", 0, 2.5, GREY_B, 24)), [F(a), F(b)], F(TT("excellent for comparing and tuning", 0, -1.8, GLD, 26)),
                   F(TT("as a certificate for one model: noisier than it looks", 0, -2.8, WHITE, 24)))
