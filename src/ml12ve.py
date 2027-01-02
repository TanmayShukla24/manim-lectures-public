from ml12v import *

F = FadeIn


class E:
    def sc11_curves(self):
        self.H("Learning curves: more data, or another model?")
        L = lc_data()

        def panel(deg, cx, title, c):
            ns, T, V = L[deg]
            lx = np.log10(ns)
            ax = axes([1, 2.4, 0.5], [0, 0.8, 0.2], 5.6, 3.6, P2(cx, -0.1))
            cT = ax.plot_line_graph(lx, [min(v, 0.78) for v in T], line_color=BLUEc, vertex_dot_radius=0.05, stroke_width=4)
            cV = ax.plot_line_graph(lx, [min(v, 0.78) for v in V], line_color=REDc, vertex_dot_radius=0.05, stroke_width=4)
            nf = DashedLine(ax.c2p(1, 0.09), ax.c2p(2.4, 0.09), color=GRNc, stroke_width=3)
            return ax, cT, cV, nf, Tx(title, 22, c).next_to(ax, UP, buff=0.2), Tx("training size n: 12 to 200 (log)", 20).next_to(ax, DOWN, buff=0.12)
        pl, pr = panel(1, -3.5, "degree 1: too simple", REDc), panel(9, 3.5, "degree 9: too flexible", GLD)
        key = VGroup(Tx("blue: training error", 22, BLUEc), Tx("red: validation error", 22, REDc), Tx("green: noise floor", 22, GRNc)).arrange(RIGHT, buff=0.7).move_to(DOWN * 2.85)
        self.say_n("11_1", [F(pl[0]), F(pr[0]), F(pl[5]), F(pr[5])], F(TT("what kind of problem do you have?", 0, 2.65, WHITE, 22)), [F(pl[4]), F(pr[4])], F(key), [Create(pl[3]), Create(pr[3])])
        self.say_n("11_2", Indicate(pl[4]), [Create(pl[1]["line_graph"]), F(pl[1]["vertex_dots"]), Create(pl[2]["line_graph"]), F(pl[2]["vertex_dots"])],
                   F(TT("both high, and close", -3.4, 0.6, WHITE, 22, 5)), F(TT("HIGH BIAS", -3.4, -3.4, REDc, 30, 5)), F(TT("more data will not help", -3.4, 1.15, GREY_B, 20, 5)), F(TT("richer model or features", -3.4, 0.15, GRNc, 20, 5)))
        self.say_n("11_3", [Create(pr[1]["line_graph"]), F(pr[1]["vertex_dots"])], [Create(pr[2]["line_graph"]), F(pr[2]["vertex_dots"])], F(TT("HIGH VARIANCE", 3.4, -3.4, GLD, 30, 5)),
                   F(TT("more data, simpler model,\nor regularize", 4.5, 0.8, WHITE, 20, 3.4)), F(TT("both problems are possible", 0, -3.7, GREY_B, 20)))
        self.clear()
        self.H("The diagnosis rule")
        a = card("both errors high, curves meet\nhigh bias \u2192 richer model, more features, weaker \u03bb", REDc, w=11.0, h=1.5, fs=24).move_to(UP * 0.9)
        b = card("large gap between the curves\nhigh variance \u2192 more data, simpler model, stronger \u03bb", GLD, w=11.0, h=1.5, fs=24).move_to(DOWN * 1.1)
        self.say_n("11_4", F(TT("short enough to memorise", 0, 2.3, GREY_B, 24)), F(a), F(b))

    def sc12_debug(self):
        self.H("A debugging checklist")
        rows = [("training error high", "underfitting, or a bug", REDc), ("train low, validation high", "overfitting", GLD), ("validation fine, test much worse", "tuned too long, or shifted data", BLUEc),
                ("CV great, real world poor", "leakage, or the world changed", PUR), ("scores jump between splits", "a high variance estimate", GRNc)]
        g = VGroup()
        for i, (s, c_, col_) in enumerate(rows):
            a = card(s, col_, w=5.4, h=0.72, fs=22)
            b = card(c_, col_, w=5.4, h=0.72, fs=22)
            g.add(VGroup(a, Tx("\u2192", 26, col_), b).arrange(RIGHT, buff=0.3))
        g.arrange(DOWN, buff=0.2).move_to(UP * 0.4)
        test = TT("tiny-subset test: can it memorise 10 examples?", 0, -2.6, WHITE, 26)
        self.say_n("12_1", F(g[0]), F(test), F(TT("a correct, flexible model: almost zero error", 0, -3.2, GRNc, 24)), F(TT("cannot? hunt the bug", -3.4, -3.65, REDc, 20, 5)),
                   F(TT("before touching hyperparameters", 3.4, -3.65, GREY_B, 20, 5)))
        self.play(*[FadeOut(m) for m in self.mobjects if m.get_center()[1] < -2.4], run_time=0.4)
        self.say_n("12_2", F(g[1]), F(g[2]), F(g[3]), F(g[4]))
        self.say_n("12_3", F(TT("two habits keep debugging sane", 0, -2.5, GREY_B, 22)), F(TT("change one thing at a time", 0, -2.95, GLD, 26)),
                   F(TT("always compare with a trivial baseline: predict the mean", 0, -3.4, WHITE, 24)), F(TT("cannot beat it? learn that early", 4.6, -3.75, REDc, 20, 4)))

    def sc13_paired(self):
        self.H("Is model A really better than model B?")
        X, y, _, _ = cvdata()
        f = kfold_idx(len(y), 10, 0)
        da, db = [], []
        for j in range(10):
            va = f[j]
            tr = np.concatenate([f[i] for i in range(10) if i != j])
            da.append(np.mean((y[va] - X[va] @ ols(X[tr], y[tr])) ** 2))
            db.append(np.mean((y[va] - X[va] @ ridge(X[tr], y[tr], 20.0)) ** 2))
        df = np.array(da) - np.array(db)
        mu, se = df.mean(), df.std(ddof=1) / np.sqrt(10)
        ca = card("least squares\n%.1f" % np.mean(da), REDc, w=3.6, h=1.3, fs=26).move_to(LEFT * 2.4 + UP * 0.8)
        cb = card("ridge\n%.1f" % np.mean(db), GRNc, w=3.6, h=1.3, fs=26).move_to(RIGHT * 2.4 + UP * 0.8)
        self.say_n("13_1", F(TT("the last practical question", 0, 2.4, GREY_B, 24)), F(ca, cb), F(TT("is the gap real, or noise?", 0, -0.8, GLD, 28)),
                   F(TT("same folds for both models", 0, -1.7, WHITE, 24)), F(TT("look at the paired per-fold difference", 0, -2.6, GRNc, 26)))
        self.clear()
        self.H("Per-fold differences")
        lo, hi = min(0, df.min()) * 1.15, max(0, df.max()) * 1.15
        step = max(1, round((hi - lo) / 5))
        ax = axes([0, 11, 1], [lo, hi, step], 7.4, 4.2, LEFT * 2.2 + DOWN * 0.3)
        bs = VGroup(*[Rectangle(width=0.4, height=max(abs(ax.c2p(0, d)[1] - ax.c2p(0, 0)[1]), 0.02), color=GRNc if d > 0 else REDc, fill_opacity=0.8, stroke_width=0).move_to(ax.c2p(i + 1, 0), aligned_edge=DOWN if d > 0 else UP) for i, d in enumerate(df)])
        ml = DashedLine(ax.c2p(0, mu), ax.c2p(11, mu), color=GLD, stroke_width=4)
        xl = Tx("fold 1 to 10", 20).next_to(ax, DOWN, buff=0.15)
        yl = Tx("error(OLS) \u2212 error(ridge)", 20).rotate(PI / 2).next_to(ax, LEFT, buff=0.1)
        self.say_n("13_2", [F(ax), F(xl), F(yl), LaggedStart(*[F(b) for b in bs], lag_ratio=0.15)], F(TT("green: ridge better\nred: OLS better", 4.7, 1.6, WHITE, 22, 4.2)),
                   [Create(ml), F(TT("ridge wins %d of 10\nmean difference %.2f" % ((df > 0).sum(), mu), 4.7, 0.3, GLD, 22, 4.2))], F(TT("standard error %.2f\nfolds disagree a lot" % se, 4.7, -1.2, REDc, 22, 4.2)))
        self.clear()
        self.H("A z score for the difference")
        e = EQ(r"z=\frac{\bar d}{\mathrm{SE}},\qquad \mathrm{SE}=\frac{s_d}{\sqrt{k}}", 1.4, 48)
        self.say_n("13_3", F(e), F(TT("here z = %.1f: a difference this size could easily be luck" % (mu / se), 0, -0.2, GLD, 26)),
                   F(TT("folds share training data: this SE is, if anything, too small", 0, -1.4, REDc, 24)), F(TT("several SEs: convincing.  one SE: not", 0, -2.4, WHITE, 24)),
                   F(TT("then prefer the simpler model", 0, -3.2, GRNc, 26)))

    def sc14_summary(self):
        self.H("What to remember")
        pts = ["training error is optimistic by 2\u03c3\u00b2d/n", "hold-out is simple but noisy; k-fold is steadier", "5 or 10 folds; read the standard error; one-SE rule",
               "ridge: leave-one-out is free via the leverage", "learn only inside the loop; nested CV after tuning", "learning curves and paired differences"]
        g = VGroup(*[Tx("%d.  %s" % (i + 1, p), 26, WHITE) for i, p in enumerate(pts)]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to(UP * 0.1)
        self.say_n("14_1", F(TT("the main points", 0, 2.75, GREY_B, 22)), F(g[0]), F(g[1]), F(g[2]), F(g[3]))
        self.say_n("14_2", F(g[4]), Indicate(g[5][:1], color=GLD), F(g[5]))
        self.play(FadeOut(*self.mobjects), run_time=0.5)
        self.H("Next: logistic regression")
        ax = axes([-6, 6, 2], [0, 1, 0.5], 7.0, 2.8, DOWN * 0.4)
        s = ax.plot(lambda v: 1 / (1 + np.exp(-v)), color=GLD, stroke_width=6)
        om = self.om("curious")
        self.say_n("14_3", [F(ax), F(om), F(TT("from real-valued targets to categories", 0, 2.2, WHITE, 26))], [Create(s), F(TT("squared error \u2192 Bernoulli likelihood", 0, 1.4, BLUEc, 24))],
                   F(TT("regularization and cross-validation carry over", 0, -2.8, GRNc, 24)))

    def sc15_end(self):
        self.hush(9)
        a = Text("Next video", font_size=30, color=GREY_B).shift(UP * 2.4)
        b = Text("Logistic regression", font_size=40, color=GLD).shift(UP * 1.4)
        om = Omega("happy").scale(0.8).shift(DOWN * 1.4)
        self.play(F(a), F(b), F(om), run_time=1.5)
        self.wait(6)
        self.play(FadeOut(a, b, om), run_time=1)
