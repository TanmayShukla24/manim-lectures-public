from ml12v import *

F = FadeIn


class C:
    def sc07_cvcurve(self):
        self.H("Choosing \u03bb for ridge by cross-validation")
        X, y, Xt, yt = cvdata(n=120, sg=2.0)
        lams = np.logspace(-2, 3, 30)
        cvm, cvs = map(np.array, zip(*[cv_ridge(X, y, l) for l in lams]))
        te = np.array([np.mean((yt - Xt @ ridge(X, y, l)) ** 2) for l in lams])
        ib = int(np.argmin(cvm))
        thr = cvm[ib] + cvs[ib]
        i1 = max(i for i in range(len(lams)) if cvm[i] <= thr)
        lx = np.log10(lams) + 2  # shifted so the y axis sits at the left edge
        ax = axes([0, 5, 1], [4, 12, 2], 7.4, 4.2, LEFT * 2.4 + DOWN * 0.4)
        c_cv = ax.plot_line_graph(lx, np.clip(cvm, 4, 12), line_color=GLD, vertex_dot_radius=0.05, stroke_width=5)
        eb = VGroup(*[Line(ax.c2p(a, min(m - s, 12)), ax.c2p(a, min(m + s, 12)), color=GLD, stroke_width=3) for q, (a, m, s) in enumerate(zip(lx, cvm, cvs)) if q % 3 == 0])
        c_te = ax.plot_line_graph(lx, np.clip(te, 4, 12), line_color=REDc, add_vertex_dots=False, stroke_width=4)
        xl = Tx("\u03bb from 0.01 to 1000, log scale", 20).next_to(ax, DOWN, buff=0.12)
        yl = Tx("mean squared error", 20).rotate(PI / 2).next_to(ax, LEFT, buff=0.12)
        k1 = TT("10-fold CV estimate\n(\u00b1 one standard error)", 4.5, 2.2, GLD, 22, 4.4)
        k2 = TT("true error on\n5000 fresh points", 4.5, 1.2, REDc, 22, 4.4)
        self.say_n("07_1", F(TT("120 examples, 30 correlated features, ridge", 0, 2.6, WHITE, 22)), [F(ax), F(xl), F(yl)], [Create(c_cv["line_graph"]), F(c_cv["vertex_dots"]), F(eb), F(k1)],
                   [cont(Create(c_te["line_graph"]), 2.0), F(k2)])
        mk = Dot(ax.c2p(lx[ib], cvm[ib]), radius=0.12, color=GRNc)
        mt = Tx("best \u03bb \u2248 %.0f" % lams[ib], 22, GRNc).next_to(mk, UP, buff=0.45)
        self.say_n("07_2", [F(mk), F(mt)], F(TT("CV sits a bit higher:\ntrains on 90% of the data", 4.5, 0.0, GREY_B, 20, 4.4)),
                   F(TT("the right \u03bb without\nany fresh sample", 4.5, -1.1, GRNc, 22, 4.4)))
        ln = DashedLine(ax.c2p(0, thr), ax.c2p(5, thr), color=PUR, stroke_width=3)
        ob = Dot(ax.c2p(lx[i1], cvm[i1]), radius=0.12, color=PUR)
        self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, Text) and m.get_center()[0] > 2.5 and m.get_center()[1] < 0.5], run_time=0.4)
        self.say_n("07_3", F(TT("a refinement: the minimum is flat", 4.5, 0.0, WHITE, 20, 4.4)), Create(ln), F(TT("one-standard-error rule:\nthe simplest model within 1 SE", 4.5, -0.9, PUR, 20, 4.4)),
                   [F(ob), F(TT("one-SE choice \u03bb \u2248 %.0f" % lams[i1], 4.5, -1.9, PUR, 22, 4.4))], F(TT("more regularized, more stable", 4.5, -2.6, GREY_B, 20, 4.4)))

    def sc08_loo(self):
        self.H("Leave-one-out for free: the hat matrix shortcut")
        e0 = EQ(r"\mathrm{LOO}=\frac1n\sum_{i=1}^{n}\big(y_i-x_i^{\top}\hat\theta^{(-i)}\big)^2", 0.9, 44)
        dots = VGroup(*[Dot(P2(-4.4 + 0.8 * i, -1.2), radius=0.16, color=BLUEc) for i in range(12)])
        self.say_n("08_1", [F(e0), F(dots), dots[0].animate.set_color(GLD)], [F(TT("n separate fits: expensive", 0, -2.2, REDc, 26))],
                   F(TT("linear smoothers: one fit on all the data is enough", 0, -3.0, GRNc, 24)), F(TT("let us derive it", 0, 2.3, GLD, 24)))
        self.clear()
        self.H("Removing one example is a small change")
        e1 = EQ(r"\hat\theta=A^{-1}X^{\top}y,\qquad A=X^{\top}X+\lambda I", 2.0, 36)
        e2 = EQ(r"A_{-i}=A-x_ix_i^{\top}", 0.7, 38)
        e3 = EQ(r"A_{-i}^{-1}=A^{-1}+\frac{A^{-1}x_ix_i^{\top}A^{-1}}{1-h_{ii}}", -0.8, 40)
        e4 = EQ(r"h_{ii}=x_i^{\top}A^{-1}x_i\quad\text{(leverage)}", -2.4, 34)
        self.say_n("08_2", F(e1), [F(e2), F(e3), F(e4), F(TT("Sherman\u2013Morrison", 5.0, -0.8, GLD, 22, 3))])
        self.clear()
        self.H("The shortcut")
        e = EQ(r"y_i-x_i^{\top}\hat\theta^{(-i)}=\frac{y_i-\hat y_i}{1-h_{ii}}", 1.0, 52)
        bx = SurroundingRectangle(e, color=GLD, buff=0.25)
        self.say_n("08_3", [F(e), Create(bx)], F(TT("ordinary residual \u00f7 (1 \u2212 leverage)", 0, -0.8, GRNc, 28)), F(TT("no refitting at all", 0, -1.8, WHITE, 28)),
                   F(TT("high leverage: the ordinary residual understates the miss", 0, -2.9, REDc, 24)))
        self.clear()
        self.H("Checking the shortcut numerically")
        br, sh = loo_demo()
        m = 12
        ax = axes([0, m + 1, 1], [-8, 8, 4], 8.2, 3.8, LEFT * 2.0 + DOWN * 0.2)
        db = VGroup(*[Dot(ax.c2p(i + 1, br[i]), radius=0.15, color=BLUEc).set_fill(BLUEc, 0.5) for i in range(m)])
        ds = VGroup(*[Dot(ax.c2p(i + 1, sh[i]), radius=0.06, color=GLD) for i in range(m)])
        k1 = TT("brute force:\nrefit 60 times", 4.7, 1.6, BLUEc, 22, 4)
        k2 = TT("shortcut:\none fit", 4.7, 0.5, GLD, 22, 4)
        nt = TT("largest difference\nover all 60: %.1e" % np.max(np.abs(br - sh)), 4.7, -0.8, GRNc, 22, 4)
        xl = Tx("example index (first 12 shown)", 20).next_to(ax, DOWN, buff=0.12)
        self.say_n("08_4", [F(ax), F(xl)], [F(db), F(k1)], [LaggedStart(*[F(d) for d in ds], lag_ratio=0.2), F(k2)],
                   LaggedStart(*[Flash(d, color=WHITE, line_length=0.12) for d in ds], lag_ratio=0.1), F(nt), F(TT("an identity, not an approximation", 4.7, -2.2, WHITE, 20, 4.2)))
        self.clear()
        self.H("A cousin: generalized cross-validation")
        e = EQ(r"\mathrm{GCV}(\lambda)=\frac{\frac1n\|y-\hat y_\lambda\|^2}{\big(1-\mathrm{df}(\lambda)/n\big)^2}", 0.9, 48)
        self.say_n("08_5", F(TT("replace each h\u1d62\u1d62 by the average, df / n", 0, -0.7, GLD, 26)), F(e), F(TT("cheap and smooth in \u03bb: ridge and spline software", 0, -1.8, GRNc, 24)),
                   F(TT("logistic regression, neural nets: no shortcut, refit", 0, -2.8, REDc, 24)))

    def sc08b_ic(self):
        self.H("Information criteria: AIC and BIC")
        e1 = EQ(r"\mathrm{AIC}=-2\log L(\hat\theta)+2k", 1.5, 40)
        e2 = EQ(r"\mathrm{BIC}=-2\log L(\hat\theta)+k\log n", 0.2, 40)
        g = EQ(r"\text{Gaussian noise:}\quad -2\log L\ \to\ n\log\frac{\mathrm{RSS}}{n}", -2.6, 34)
        self.say_n("08b_1", F(TT("cross-validation: brute force. an older, analytic route:", 0, 2.6, GREY_B, 22)), [F(e1), F(e2)],
                   F(TT("smallest score wins", 0, -1.0, GRNc, 24)), F(TT("fit + a penalty growing with k parameters", 0, -1.7, GLD, 22)), F(g))
        self.clear()
        self.H("Where the penalties come from")
        a = card("AIC: 2k is the optimism we derived,\ndoubled (like Mallows Cp)", BLUEc, w=10.0, h=1.4, fs=24).move_to(UP * 1.2)
        b = card("BIC: approximates the Bayesian marginal likelihood;\neach parameter pays log n", GRNc, w=10.0, h=1.4, fs=24).move_to(DOWN * 0.7)
        self.say_n("08b_2", F(a), F(TT("training likelihood overshoots the fresh one by about k", 0, -2.0, WHITE, 24)), F(b), F(TT("log n > 2 once n \u2265 8: BIC punishes harder", 0, -2.9, GLD, 24)))
        self.play(*[FadeOut(m) for m in self.mobjects[1:]], run_time=0.5)
        t = col(Tx("AIC: best predictions; may keep a few extra terms", 26, BLUEc), Tx("BIC: find the true model, if it is on the list", 26, GRNc),
                Tx("for prediction: AIC and cross-validation", 26, GLD), Tx("stricter and more parsimonious: BIC", 26, WHITE), buff=0.55).move_to(DOWN * 0.3)
        self.say_n("08b_3", F(TT("two different goals", 0, 2.3, GREY_B, 26)), F(t[0]), F(t[1]), F(t[2], t[3]))
        self.clear()
        self.H("Three selectors, one dataset")
        R = np.random.RandomState(41)
        n = 40
        x = R.uniform(0, 1, n)
        y = np.sin(2 * np.pi * x) + R.normal(0, .3, n)
        degs = list(range(1, 10))
        aic, bic, cv = [], [], []
        f = kfold_idx(n, 5, 0)
        for d in degs:
            rss = np.sum((Poly.fit(x, y, d)(x) - y) ** 2)
            aic.append(n * np.log(rss / n) + 2 * (d + 1))
            bic.append(n * np.log(rss / n) + (d + 1) * np.log(n))
            sm = sum(np.sum((Poly.fit(x[tr], y[tr], d)(x[va]) - y[va]) ** 2) for va, tr in [(f[j], np.concatenate([f[i] for i in range(5) if i != j])) for j in range(5)])
            cv.append(np.log10(sm / n))

        def pan(vals, cx, title, c):
            v = np.array(vals) - min(vals)
            ym = float(v.max()) * 1.08
            ax = axes([0.5, 9.5, 1], [0, ym, ym / 2], 3.9, 3.4, P2(cx, -0.2))
            g = ax.plot_line_graph(degs, v, line_color=c, vertex_dot_radius=0.05, stroke_width=4)
            ib = int(np.argmin(v))
            mk = Dot(ax.c2p(degs[ib], v[ib]), radius=0.13, color=WHITE)
            nums = VGroup(*[Tx(str(d), 20).move_to(ax.c2p(d, 0) + DOWN * 0.22) for d in degs])
            return VGroup(ax, g, nums, Tx(title, 24, c).next_to(ax, UP, buff=0.2), Tx("degree", 20).next_to(ax, DOWN, buff=0.35)), mk, degs[ib]
        p1, m1, b1 = pan(aic, -4.4, "AIC", BLUEc)
        p2, m2, b2 = pan(bic, 0.0, "BIC", GRNc)
        p3, m3, b3 = pan(cv, 4.4, "5-fold CV", GLD)
        self.say_n("08b_4", [F(p1), F(p2), F(p3), F(TT("40 noisy sine samples, degrees 1 to 9", 0, 2.5, WHITE, 22))], [F(m1), F(m2), F(m3), F(TT("score above the best; white dot = winner", 0, -2.8, GREY_B, 20))],
                   F(TT("AIC picks %d, BIC picks %d, CV picks %d" % (b1, b2, b3), 0, -3.4, GLD, 24)))
        self.play(*[FadeOut(m) for m in self.mobjects if m.get_center()[1] < -2.5], run_time=0.4)
        self.say_n("08b_5", F(TT("criteria: one fit per model", -3.5, -2.8, BLUEc, 22, 6)), F(TT("but assume a likelihood, enough data, a count k", -3.0, -3.4, REDc, 20, 7)),
                   F(TT("ridge and lasso need effective degrees of freedom", 3.6, -2.8, GREY_B, 20, 6)), F(TT("CV: more fits, no such assumptions", 3.6, -3.4, GRNc, 22, 6)))

    def sc08c_boot(self):
        self.H("The bootstrap: resampling with replacement")
        n = 20
        R = np.random.RandomState(3)
        draw = R.randint(0, n, n)
        cnt = np.bincount(draw, minlength=n)

        def grid(counts, y0):
            g = VGroup()
            for i in range(n):
                c = int(counts[i])
                colour = GREY_B if c == 0 else (BLUEc if c == 1 else GLD)
                r = Rectangle(width=0.8, height=0.8, color=colour, fill_opacity=0.15 if c == 0 else 0.55, stroke_width=2).move_to(P2(-4.5 + (i % 10), y0 - (i // 10) * 0.95))
                g.add(VGroup(r, Tx(str(c) if c else "", 22, WHITE).move_to(r)))
            return g
        orig = grid(np.ones(n, int), 1.9)
        bs = grid(cnt, -0.9)
        ol = Tx("original data: 20 examples, each once", 22).next_to(orig, UP, buff=0.2)
        bl = Tx("one bootstrap sample: times each was drawn", 22, BLUEc).next_to(bs, UP, buff=0.2)
        miss = int((cnt == 0).sum())
        self.say_n("08c_1", [F(orig), F(ol)], F(TT("draw n, one at a time, with replacement", 0, -0.1, GLD, 24)), F(bs), F(TT("some repeated, others missing", 0, -2.9, WHITE, 24)))
        self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, Text) and -3.2 < m.get_center()[1] < 0.3 and m.get_center()[1] != bl.get_center()[1]], run_time=0.4)
        self.say_n("08c_2", F(bl), Indicate(VGroup(*[bs[i] for i in range(n) if cnt[i] >= 2]), color=GLD, scale_factor=1.05),
                   F(TT("gold: twice or more    blue: once    grey: never", 0, -2.8, GREY_B, 22)),
                   F(TT("%d never drawn: out of bag, a free validation set" % miss, 0, -3.4, GRNc, 24)))
        self.clear()
        self.H("About 36.8 percent are left out")
        e1 = EQ(r"P(\text{missed in one draw})=1-\frac1n", 2.0, 34)
        e2 = EQ(r"P(\text{missed in all }n)=\Big(1-\frac1n\Big)^{n}\ \to\ e^{-1}\approx 0.368", 0.5, 38)
        rows = VGroup(*[Tx("n = %d:  %.4f" % (m, (1 - 1 / m) ** m), 24, WHITE) for m in (10, 100, 1000)]).arrange(RIGHT, buff=0.8).move_to(DOWN * 1.0)
        self.say_n("08c_3", F(TT("how many are out of bag?", 0, 2.8, GREY_B, 22)), F(e1), F(e2), F(rows), F(TT("a sample holds about 63% of the distinct examples", 0, -2.4, GLD, 26)))
        self.clear()
        self.H("The out-of-bag error")
        inb = Rectangle(width=6.3, height=0.8, color=BLUEc, fill_opacity=0.35).move_to(P2(-1.85, 1.6))
        oob = Rectangle(width=3.7, height=0.8, color=GLD, fill_opacity=0.35).move_to(P2(3.15, 1.6))
        t1, t2 = Tx("fit on the 63% in bag", 22, WHITE).move_to(inb), Tx("test on the 37%", 22, WHITE).move_to(oob)
        eq = EQ(r"\widehat{\mathrm{Err}}_{.632}=0.368\ \mathrm{err}_{\text{train}}+0.632\ \mathrm{err}_{\text{OOB}}", -1.8, 40)
        self.say_n("08c_4", [F(inb), F(oob), F(t1), F(t2), F(TT("average over many bootstrap samples", 0, 0.5, GRNc, 24))], F(TT("a little pessimistic, like two-fold CV", 0, -0.5, REDc, 24)), F(eq))
        self.clear()
        self.H("The bootstrap also measures uncertainty")
        R = np.random.RandomState(8)
        m = 40
        xx = R.normal(size=m)
        yy = 2 * xx + R.normal(size=m)
        A_ = np.c_[np.ones(m), xx]
        b0 = ols(A_, yy)
        r_ = yy - A_ @ b0
        se_f = np.sqrt(r_ @ r_ / (m - 2) / np.sum((xx - xx.mean()) ** 2))
        sl = []
        for _ in range(500):
            ii = R.randint(0, m, m)
            sl.append(ols(np.c_[np.ones(m), xx[ii]], yy[ii])[1])
        se_b = np.std(sl)
        ax = axes([1.2, 2.8, 0.4], [0, 1, 0.5], 7.0, 3.6, LEFT * 2.4 + DOWN * 0.3)
        hist, edges = np.histogram(sl, bins=18, range=(1.2, 2.8))
        hb = VGroup(*[Rectangle(width=7.0 / 18 - 0.03, height=max(3.4 * h / hist.max(), 0.01), color=BLUEc, fill_opacity=0.75, stroke_width=0).move_to(ax.c2p((edges[i] + edges[i + 1]) / 2, 0), aligned_edge=DOWN) for i, h in enumerate(hist)])
        xl = Tx("slope across 500 bootstrap samples", 20).next_to(ax, DOWN, buff=0.35)
        ticks = VGroup(*[Tx("%.1f" % v, 20).move_to(ax.c2p(v, 0) + DOWN * 0.22) for v in (1.2, 1.6, 2.0, 2.4, 2.8)])
        mk = Line(ax.c2p(b0[1], 0), ax.c2p(b0[1], 1), color=GLD, stroke_width=4)
        self.say_n("08c_5", F(TT("resample, refit, see the spread", 4.7, 2.0, WHITE, 22, 4.2)), [F(ax), F(xl), F(ticks), LaggedStart(*[GrowFromEdge(b, DOWN) for b in hb], lag_ratio=0.05), Create(mk)],
                   [F(TT("fitted slope %.2f" % b0[1], 4.7, 0.9, GLD, 22, 4.2)), F(TT("bootstrap SE: %.3f" % se_b, 4.7, 0.1, BLUEc, 22, 4.2))],
                   F(TT("textbook formula: %.3f" % se_f, 4.7, -0.8, GRNc, 22, 4.2)), F(TT("works for any estimator:\nlasso weight, median", 4.7, -2.0, WHITE, 20, 4.2)))
