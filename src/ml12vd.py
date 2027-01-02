from ml12v import *

F = FadeIn


class Dd:
    def sc09_leak(self):
        self.H("Data leakage: when a good score is meaningless")
        items = [("Preprocessing before splitting", "scaling, imputing or selecting on all the data", REDc), ("Selecting features on all the data", "the most dangerous: uses held-out labels", REDc),
                 ("Duplicates and near duplicates", "the same patient or image on both sides", GLD), ("Time ordering", "training on the future to predict the past", GLD), ("Groups", "one source spread across folds", BLUEc)]
        g = VGroup()
        for t, d, c in items:
            ca = card(t, c, w=5.8, h=0.75, fs=22)
            g.add(VGroup(ca, fitw(Tx(d, 22, GREY_B), 6.6).next_to(ca, RIGHT, buff=0.3)))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(DOWN * 0.5)
        fitw(g, 13.2)
        self.say_n("09_1", F(TT("each fold must be treated as unseen data", 0, 2.6, WHITE, 24)), F(TT("anything that touches validation labels early is a leak", 0, 2.1, REDc, 22)),
                   F(*[x[0][0].copy().set_stroke(GREY_D, 1).set_fill(opacity=0) for x in g]), F(g[0]), F(g[1]), F(g[2]), F(g[3]), F(g[4]))
        self.clear()
        self.H("An experiment on pure noise")
        r_out, r_in = leak_expt(False), leak_expt(True)
        t = col(Tx("50 examples, 1000 features: every number is random noise", 24, WHITE), Tx("no model can truly predict the labels", 24, REDc),
                Tx("keep the 10 features most correlated with y, fit, 5-fold CV", 24, GLD), buff=0.5).move_to(UP * 0.4)
        self.say_n("09_2", F(t[0]), F(t[1]), F(t[2]))
        self.play(FadeOut(t), run_time=0.5)
        g = bars([r_out, r_in], [REDc, GRNc], ["selection OUTSIDE the folds", "selection INSIDE each fold"], 0.0, -0.6, 2.2, 5.6, "R\u00b2 = %.2f", 1.7, 24)
        self.say_n("09_3", [F(g[0]), F(g[1]), F(TT("the pipeline seems to have found signal", 0, 2.7, REDc, 24))], F(TT("but selection already saw every held-out label", 0, 2.1, GLD, 24)),
                   [F(g[2]), F(TT("redone inside the folds: the truth", 0, -3.4, GRNc, 24))])
        self.play(FadeOut(*self.mobjects[1:]), run_time=0.5)
        steps = [card(t, c, w=2.9, h=1.1, fs=22) for t, c in (("scaling", BLUEc), ("imputation", GRNc), ("feature\nselection", REDc), ("dimension\nreduction", PUR))]
        VGroup(*steps).arrange(RIGHT, buff=0.25).move_to(UP * 0.5)
        box = SurroundingRectangle(VGroup(*steps), color=GLD, buff=0.35)
        self.say_n("09_4", F(TT("every step that learns from data is part of the model", 0, 2.1, GLD, 26)), [F(*steps), Create(box), F(TT("fit inside the loop, on training folds only", 0, -1.5, WHITE, 26))])

    def sc09b_splits(self):
        self.H("Make the split mimic real use")
        a = card("tomorrow's data comes later\n\u2192 validate after training", BLUEc, w=5.8, h=1.5, fs=24).move_to(LEFT * 3.2 + DOWN * 0.4)
        b = card("new data, new sources\n\u2192 validate on unseen sources", GRNc, w=5.8, h=1.5, fs=24).move_to(RIGHT * 3.2 + DOWN * 0.4)
        self.say_n("09b_1", F(TT("two cases deserve pictures: time and groups", 0, 2.4, GREY_B, 24)), F(TT("mimic how the model meets new data", 0, 1.4, GLD, 28)), F(a), F(b))
        self.clear()
        self.H("Time series: forward chaining")
        bw = 0.9
        rows = []
        for j in range(5):
            yy = 1.3 - 0.65 * j
            r = VGroup()
            for i in range(10):
                tr, va = i < 4 + j, i == 4 + j
                r.add(Rectangle(width=bw * 0.96, height=0.5, color=BLUEc if tr else (GLD if va else GREY_B), fill_opacity=0.55 if (tr or va) else 0.08, stroke_width=2).move_to(P2(-4.05 + bw * i, yy)))
            rows.append(VGroup(r, Tx("split %d" % (j + 1), 20).move_to(P2(-5.6, yy))))
        tl = Arrow(P2(-4.5, 2.1), P2(4.5, 2.1), color=GREY_B, buff=0)
        lab = Tx("time", 20).next_to(tl, RIGHT, buff=0.15)
        lg = VGroup(Tx("train", 22, BLUEc), Tx("validate", 22, GLD), Tx("future, unused", 22, GREY_B)).arrange(RIGHT, buff=0.7).move_to(DOWN * 2.0)
        self.say_n("09b_2", F(TT("for time series", 0, 2.6, WHITE, 22)), [Create(tl), F(lab)], [F(rows[0]), F(lg)], [F(rows[1]), F(rows[2])], [F(rows[3]), F(rows[4])],
                   F(TT("random k-fold would leak the future: optimistic score", 0, -2.9, REDc, 24)))
        self.clear()
        self.H("Grouped data: keep each source together")
        gc = [BLUEc, GLD, GRNc, PUR]
        groups = [i // 5 for i in range(20)]
        rand_fold = np.random.RandomState(2).permutation([1, 2, 3, 4] * 5)

        def srow(yy, folds):
            g = VGroup()
            for i in range(20):
                r = Rectangle(width=0.55, height=0.55, color=gc[groups[i]], fill_opacity=0.5, stroke_width=2).move_to(P2(-5.5 + 0.58 * i, yy))
                g.add(VGroup(r, Tx(str(folds[i]), 20, WHITE).next_to(r, DOWN, buff=0.08)))
            return g
        t1 = TT("random folds: 5 scans of one patient land in different folds", 0, 2.2, REDc, 24)
        t2 = TT("group folds: all scans of a patient stay together", 0, -0.1, GRNc, 24)
        r1, r2 = srow(1.4, rand_fold), srow(-0.9, [g + 1 for g in groups])
        self.say_n("09b_3", [F(r1[:]), F(TT("colour = patient, digit = fold", 0, -2.4, GREY_B, 20))], F(t1), [F(t2), F(r2), F(TT("validation patients are genuinely new", 0, -3.2, GRNc, 24))])
        self.clear()
        self.H("Three more variants")
        t = col(Tx("stratified folds: keep the class ratio in every fold", 26, BLUEc), Tx("repeated CV: several random splits, when n is small", 26, GRNc),
                Tx("blocked or spatial splits: neighbours are not independent", 26, GLD), buff=0.6).move_to(UP * 0.1)
        self.say_n("09b_4", F(TT("same principle", 0, 2.3, GREY_B, 24)), F(t[0]), F(t[1]), F(t[2]), F(TT("split the way the world will split", 0, -2.8, WHITE, 30)))

    def sc10_nested(self):
        self.H("Nested cross-validation: honest scores after tuning")
        om = self.om("thinking")
        say = self.say_om("I tried 100 settings. Report the best?", om)
        self.say_n("10_1", [F(om), F(say)], [FadeOut(say), F(TT("the best of many noisy scores is biased upward", 0, 0.8, REDc, 28))],
                   F(TT("so score the whole tuning procedure on untouched data", -0.8, -0.6, GRNc, 26, 10)))
        self.clear()
        self.H("Two loops, one inside the other")
        fw = 2.0
        cell = lambda i, yy, c, o: Rectangle(width=fw * 0.97, height=0.6, color=c, fill_opacity=o, stroke_width=2).move_to(P2(-4 + fw * i, yy))
        outer = VGroup(*[cell(i, 1.9, REDc if i == 4 else GREY_B, 0.4 if i == 4 else 0.15) for i in range(5)])
        inner = VGroup(*[cell(i, 0.3, GLD if i == 1 else BLUEc, 0.5 if i == 1 else 0.2) for i in range(4)])
        ol = TT("outer loop: one fold held out as the test part", 0, 2.6, REDc, 22)
        il = TT("inner loop: cross-validation on the other four, to choose \u03bb", -1.0, 1.05, BLUEc, 22, 9)
        st = col(Tx("refit with that \u03bb on all four folds", 24, WHITE), Tx("score once on the outer held-out fold", 24, REDc), Tx("average the five outer scores", 24, GRNc), buff=0.35).move_to(DOWN * 1.8)
        self.say_n("10_2", [F(outer), F(ol)], [F(inner), F(il)], F(TT("the choice of \u03bb happens only inside", 0, -0.45, GLD, 22)), F(st[0]), F(st[1]), F(st[2]))
        self.clear()
        self.H("Nested CV removes the winner's curse")
        R = np.random.RandomState(5)
        n, d = 40, 100
        best, nest, fresh = [], [], []
        for _ in range(12):
            X = R.normal(size=(n, d))
            y = R.normal(size=n)
            Xt = R.normal(size=(2000, d))
            yt = R.normal(size=2000)

            def cvj(Xa, ya, j, kf=5):
                f = kfold_idx(len(ya), kf, 0)
                s = 0
                for q in range(kf):
                    va = f[q]
                    tr = np.concatenate([f[i] for i in range(kf) if i != q])
                    b = ols(np.c_[np.ones(len(tr)), Xa[tr][:, j]], ya[tr])
                    s += np.sum((ya[va] - np.c_[np.ones(len(va)), Xa[va][:, j]] @ b) ** 2)
                return s
            sc_ = [cvj(X, y, j) for j in range(d)]
            jb = int(np.argmin(sc_))
            best.append(1 - sc_[jb] / np.sum((y - y.mean()) ** 2))
            f = kfold_idx(n, 5, 1)
            ss = 0
            for q in range(5):
                va = f[q]
                tr = np.concatenate([f[i] for i in range(5) if i != q])
                j2 = int(np.argmin([cvj(X[tr], y[tr], j) for j in range(d)]))
                b = ols(np.c_[np.ones(len(tr)), X[tr][:, j2]], y[tr])
                ss += np.sum((y[va] - np.c_[np.ones(len(va)), X[va][:, j2]] @ b) ** 2)
            nest.append(1 - ss / np.sum((y - y.mean()) ** 2))
            bb = ols(np.c_[np.ones(n), X[:, jb]], y)
            fresh.append(1 - np.mean((yt - np.c_[np.ones(2000), Xt[:, jb]] @ bb) ** 2) / np.var(yt))
        vals = [float(np.mean(best)), float(np.mean(nest)), float(np.mean(fresh))]
        g = bars(vals, [REDc, GRNc, BLUEc], ["best-of-100 score", "nested CV score", "truth: fresh data"], 0.0, 0.1, 4.0, 4.4, "R\u00b2 = %.2f", 1.6, 22)
        self.say_n("10_3", F(g[0], TT("labels are noise; pick the best of 100 features; 12 repeats", 0, 2.7, GREY_B, 22)), F(TT("40 examples, 100 candidates", 0, 2.15, WHITE, 22)),
                   F(g[1]), Indicate(g[1][1], color=REDc), F(g[3]), F(g[2]))
        self.play(FadeOut(*self.mobjects[1:]), run_time=0.5)
        e = EQ(r"\text{cost}=k_{\text{outer}}\times k_{\text{inner}}\times|\text{grid}|\ \text{fits}", 1.2, 44)
        self.say_n("10_4", F(e), F(TT("use it to report a number, or compare tuning strategies", 0, -0.6, GLD, 26)), F(TT("everyday tuning: plain CV + one untouched test set", 0, -1.9, GRNc, 26)))

    def sc10b_search(self):
        self.H("Searching over hyperparameters")
        R = np.random.RandomState(4)
        gx = [0.17, 0.5, 0.83]
        gp = [(a, b) for a in gx for b in gx]
        rp = [(R.uniform(0.05, 0.95), R.uniform(0.05, 0.95)) for _ in range(9)]
        at = lambda cx, a, b: P2(cx - 2.4 + 4.8 * a, -1.6 + 3.4 * b)

        def frame(cx, title, c):
            f = Rectangle(width=4.8, height=3.4, color=GREY_B, stroke_width=2).move_to(P2(cx, 0.1))
            return VGroup(f, Tx(title, 24, c).next_to(f, UP, buff=0.2), Tx("important one", 20).next_to(f, DOWN, buff=0.12), Tx("unimportant one", 20).rotate(PI / 2).next_to(f, LEFT, buff=0.1))
        fL, fR = frame(-3.4, "grid search: 9 trials", BLUEc), frame(3.4, "random search: 9 trials", GRNc)
        dL = VGroup(*[Dot(at(-3.4, a, b), radius=0.1, color=BLUEc) for a, b in gp])
        dR = VGroup(*[Dot(at(3.4, a, b), radius=0.1, color=GRNc) for a, b in rp])
        self.say_n("10b_1", F(TT("several hyperparameters to search", 0, 2.65, GREY_B, 22)), [F(fL), F(dL)], F(TT("every combination", -3.4, -2.6, BLUEc, 22, 5)),
                   [F(fR), F(dR)], F(TT("which is better?", 0, -3.2, GLD, 26)), F(TT("often only one or two really matter", 0, -3.6, WHITE, 20)))
        self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, Text) and m.get_center()[1] < -2.4], run_time=0.4)
        drop = lambda P, cx, c: VGroup(*[Line(at(cx, a, b), P2(cx - 2.4 + 4.8 * a, -1.6), color=c, stroke_width=2) for a, b in P])
        tick = lambda P, cx, c: VGroup(*[Line(P2(cx - 2.4 + 4.8 * a, -2.25), P2(cx - 2.4 + 4.8 * a, -2.65), color=c, stroke_width=6) for a, b in P])
        self.say_n("10b_2", [Create(drop(gp, -3.4, BLUEc)), Create(drop(rp, 3.4, GRNc))], [F(tick(gp, -3.4, BLUEc)), F(TT("only 3 distinct values", -3.4, -3.15, BLUEc, 22, 5))],
                   [F(tick(rp, 3.4, GRNc)), F(TT("9 distinct values", 3.4, -3.15, GRNc, 22, 5))], F(TT("Bergstra and Bengio: random search is the default", 0, -3.65, GLD, 22)))
        self.clear()
        self.H("Practical rules for tuning")
        rules = [("log scale", "\u03bb from 10\u207b\u2074 to 10\u00b3, learning rates", BLUEc), ("coarse to fine", "a wide cheap sweep, then zoom in", GRNc), ("edge check", "best value at the edge? extend the range", GLD),
                 ("budget", "successive halving: keep the best half", PUR), ("finish", "refit on all training data; test once", REDc)]
        g = VGroup()
        for t, d, c in rules:
            a = card(t, c, w=3.2, h=0.75, fs=22)
            g.add(VGroup(a, fitw(Tx(d, 24, WHITE), 8.4).next_to(a, RIGHT, buff=0.35)))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 0.3)
        self.say_n("10b_3", F(g[0]), F(g[1]), F(g[2]), F(g[3]), F(g[4]), F(TT("touch the test set exactly once", 0, -3.5, REDc, 24)))
