from ml11v import *

F = FadeIn


class A:
    def sc00_title(self):
        self.hush(5)
        a = Text("Machine Learning from the Ground Up", font_size=44, color=WHITE).shift(UP * 1.6)
        b = TT("Unit 1, video 1: least squares as probability, and regularization", 0, 0.6, GLD, 30)
        om = Omega("happy").scale(0.8).shift(DOWN * 1.6)
        self.play(F(a), F(b), F(om), run_time=1.5)
        self.wait(1.5)
        self.play(om.to_pose("curious"))
        self.wait(1)

    def sc01_open(self):
        self.H("Unit 1: one idea behind three algorithms")
        tool = cardsrow([("model, loss,\nregularizer, optimizer", BLUEc), ("singular value\ndecomposition", GRNc), ("calculus of\nvectors", GLD)], w=3.7).move_to(UP * 1.7)
        unit = TT("Unit 1: linear and probabilistic models", 0, 0.35, WHITE, 28)
        alg = cardsrow([("ridge\nregression", BLUEc), ("the lasso", GLD), ("elastic net", PUR)], w=3.0).move_to(DOWN * 0.8)
        one = TT("one idea", 0, -2.9, GRNc, 30)
        ls = VGroup(*[Line(c.get_bottom(), one.get_top(), color=GREY_D) for c in alg])
        self.say_n("01_1", LaggedStart(*[F(c) for c in tool], lag_ratio=0.3), F(unit),
                   LaggedStart(*[F(c) for c in alg], lag_ratio=0.3), [F(one), Create(ls)])

    def sc02_problem(self):
        self.H("A fit that cannot be trusted")
        D = preview_data()
        X = D['X']
        ax = axes([-3, 3, 1], [-3, 3, 1], 4.2, 4.2, LEFT * 3.4 + DOWN * 0.3)
        xl = Tx("feature 1", 20).next_to(ax, DOWN, buff=0.15)
        yl = Tx("feature 2", 20).rotate(PI / 2).next_to(ax, LEFT, buff=0.15)
        dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.05, color=BLUEc) for a, b in X])
        diag = DashedLine(ax.c2p(-2.6, -2.6), ax.c2p(2.6, 2.6), color=GLD)
        ex = TT("like height in centimetres\nand height in inches", 3.3, 0.3, WHITE, 24)
        self.say_n("02_1", [Create(ax), F(xl), F(yl)], LaggedStart(*[F(d) for d in dots], lag_ratio=0.05),
                   Create(diag), F(ex))
        t = col(Tx("n = 40 examples, two features", 22, WHITE), Tx("y = 1\u00b7x\u2081 + 1\u00b7x\u2082 + noise", 24, GLD),
                Tx("true weights: exactly (1, 1)", 22, GRNc), Tx("can least squares recover them?", 22, REDc), buff=0.35).move_to(RIGHT * 3.3)
        self.say_n("02_2", [FadeOut(ex), F(t[0]), F(t[1])], F(t[2]), F(t[3]))
        self.play(FadeOut(ax, xl, yl, dots, diag, t), run_time=0.6)
        axL = axes([-4, 6, 2], [-4, 6, 2], 4.4, 4.4, LEFT * 3.4 + DOWN * 0.2)
        axR = axes([-4, 6, 2], [-4, 6, 2], 4.4, 4.4, RIGHT * 3.4 + DOWN * 0.2)

        def lab(a, s):
            return VGroup(Tx("weight 1", 20).next_to(a, DOWN, buff=0.1), Tx("weight 2", 20).rotate(PI / 2).next_to(a, LEFT, buff=0.1), Tx(s, 22, WHITE).next_to(a, UP, buff=0.2))

        def star(a):
            return VGroup(Dot(a.c2p(1, 1), radius=0.09, color=GLD), Circle(radius=0.17, color=GLD, stroke_width=3).move_to(a.c2p(1, 1)))
        lL, lR = lab(axL, "ordinary least squares"), lab(axR, "with a small penalty")
        sL, sR = star(axL), star(axR)
        tl = Tx("truth", 20, GLD).next_to(sL, UR, buff=0.05)
        do = VGroup(*[Dot(axL.c2p(*p), radius=0.045, color=REDc) for p in D['bo']])
        streak = Arrow(axL.c2p(-2.6, 4.6), axL.c2p(4.6, -2.6), color=GREY_B, buff=0, stroke_width=2)
        odd = TT("one run: (large, negative)\nthe next: the opposite", 3.4, 0.2, REDc, 22)
        om = self.om("surprised")
        say = self.say_om("The model is exactly right!", om)
        self.say_n("02_3", [Create(axL), F(lL)], cont(LaggedStart(*[F(d) for d in do], lag_ratio=0.05), 3.0),
                   [F(sL), F(tl)], Create(streak), F(odd), [F(om), F(say)])
        self.remove(say)
        dr = VGroup(*[Dot(axR.c2p(*p), radius=0.045, color=GRNc) for p in D['br']])
        eq = EQ(r"\min_\theta\ \|y-X\theta\|^2+\lambda\|\theta\|^2", -3.35, 30, 0)
        self.say_n("02_4", [F(eq), FadeOut(odd, streak, om)], [Create(axR), F(lR), F(sR)],
                   cont(LaggedStart(*[F(d) for d in dr], lag_ratio=0.05), 3.0),
                   F(Arrow(axR.c2p(3.6, 3.6), axR.c2p(1.35, 1.35), color=GLD, buff=0)))
        z = TT("a little bias buys a lot of stability", 0, -3.35, GRNc, 26)
        q = col(Tx("why does it work?", 20, WHITE), Tx("how strong?", 20, WHITE), Tx("what shape?", 20, WHITE)).move_to(UP * 0.4)
        self.say_n("02_5", [FadeOut(eq), F(z)], F(q[0]), [F(q[1]), F(q[2])])

    def sc03_unitmap(self):
        self.H("Unit 1: linear and probabilistic models")
        rec = col(Tx("where we are", 24, GLD), Tx("normal equations:  X\u1d40X \u03b8 = X\u1d40y", 22, WHITE),
                  Tx("each SVD direction is divided by its singular value", 22, WHITE), Tx("tiny singular value = amplified noise", 22, REDc),
                  Tx("the cure we promised: a penalty", 22, GRNc), buff=0.3).move_to(UP * 0.2)
        self.say_n("03_1", F(rec[0]), [F(rec[1]), F(rec[2])], F(rec[3]), F(rec[4]))
        self.play(FadeOut(rec), run_time=0.5)
        c = cardsrow([("1.1  Least squares\nas probability,\nregularization", BLUEc), ("1.2  Cross-validation\nand model selection", GRNc),
                      ("1.3  Logistic\nregression", GLD), ("1.4  Evaluation and\ninformation theory", REDc)], w=3.05, h=1.7, fs=20).move_to(UP * 1.4)
        here = Tx("today", 22, GLD).next_to(c[0], UP, buff=0.15)
        self.say_n("03_2", F(VGroup(*[x[0].copy().set_stroke(GREY_D, 2).set_fill(opacity=0) for x in c])),
                   [F(c[0]), F(here)], F(c[1]), F(c[2]), F(c[3]))
        p = VGroup(card("Part 1\nnoise model \u2192 squared error", BLUEc, w=5.4, h=1.1, fs=21), card("Part 2\nGaussian prior \u2192 ridge", GRNc, w=5.4, h=1.1, fs=21),
                   card("Part 3\nLaplace prior \u2192 lasso", GLD, w=5.4, h=1.1, fs=21), card("Part 4\nelastic net and practice", PUR, w=5.4, h=1.1, fs=21)).arrange_in_grid(2, 2, buff=0.25).move_to(DOWN * 1.7)
        self.say_n("03_3", F(TT("four parts", 0, 0.1, WHITE, 22)), F(p[0]), F(p[1]), F(p[2]), F(p[3]))

    def sc04_noise(self):
        self.H("Part 1: least squares is a model of noise")
        e1 = EQ(r"y_i=\theta^{\top}x_i+\varepsilon_i", 2.3, 46)
        parts = TT("\u03b5: measurement noise, missing features, plain luck", 0, 0.9, REDc, 24)
        self.say_n("04_1", F(TT("the linear model, in the language of probability", 0, 1.4, GREY_B, 22)), F(e1), F(parts))
        e2 = EQ(r"\varepsilon_i\sim\mathcal{N}(0,\sigma^2)\ \Longrightarrow\ y_i\,|\,x_i,\theta\ \sim\ \mathcal{N}(\theta^{\top}x_i,\ \sigma^2)", -0.6, 34)
        g = axes([-3, 3, 1], [0, 1, 1], 5.0, 1.6, DOWN * 2.4)
        bell = g.plot(lambda x: 0.95 * np.exp(-x * x), color=GRNc, stroke_width=5)
        self.say_n("04_2", F(TT("one assumption about the error", 0, 0.25, GLD, 22)), [F(g), Create(bell)], F(e2))
        self.clear()
        # the same picture in three dimensions: probability as height
        h = self.H("Part 1: least squares is a model of noise")
        line = lambda x: 0.45 * x
        floor = axes3(3.0, GREY_D)[:2]
        ml = Line([-3, line(-3), 0], [3, line(3), 0], color=GLD, stroke_width=6)
        dens = lambda x, y: 1.6 * np.exp(-(y - line(x)) ** 2 / (2 * 0.55 ** 2))

        def bellat(x0):
            m = VMobject(color=GRNc, stroke_width=5).set_fill(GRNc, opacity=0.35)
            ys = np.linspace(line(x0) - 1.7, line(x0) + 1.7, 50)
            m.set_points_as_corners([[x0, y, dens(x0, y)] for y in ys] + [[x0, ys[-1], 0], [x0, ys[0], 0], [x0, ys[0], dens(x0, ys[0])]])
            return m
        bells = VGroup(*[bellat(x) for x in (-2.2, 0.0, 2.2)])
        R = np.random.RandomState(5)
        dots = VGroup(*[Dot3D([x, line(x) + R.normal(0, 0.55), 0.03], radius=0.07, color=BLUEc) for x in R.uniform(-2.8, 2.8, 26)])
        k1 = self.fix(TT("gold: the mean prediction", -4.4, 2.5, GLD, 22, 4.5))
        k2 = self.fix(TT("green: probability of a label (height)", 3.6, 2.5, GRNc, 22, 5.6))
        k3 = self.fix(TT("the same width everywhere", 3.9, -3.3, WHITE, 22, 5.0))
        self.view(0, -90, 1.0)
        self.say_n("04_3", [Create(floor), F(k1)] + [Create(ml)], [F(k2), LaggedStart(*[F(b) for b in bells], lag_ratio=0.4)] + self.go(4.0, 62, -55, 1.05),
                   [F(k3)] + self.go(3.0, 65, -30, 1.05), [LaggedStart(*[F(d) for d in dots], lag_ratio=0.08)] + self.go(3.0, 55, -75, 1.05))
        self.clear()
        self.H("The likelihood")
        e3 = EQ(r"\mathcal{L}(\theta)=\prod_{i=1}^{n}p(y_i\,|\,x_i,\theta)", 1.5, 48)
        t3 = TT("data held fixed, \u03b8 varies", 0, -0.2, WHITE, 24)
        q = TT("for which \u03b8 would the observed data be least surprising?", 0, -1.4, GLD, 26)
        self.say_n("04_4", F(e3), [F(t3), F(TT("the likelihood", 0, -0.8, BLUEc, 28))], F(q))
        t = TT("maximum likelihood: pick the \u03b8 that makes the data most probable", 0, -2.7, GRNc, 24)
        self.say_n("04_5", F(Arrow(P2(-2, -2.0), P2(2, -2.0), color=GRNc, buff=0)), F(t), F(TT("next: the algebra", 0, -3.4, GREY_B, 22)))
