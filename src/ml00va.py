from ml00v import *

RNG = np.random.RandomState(7)


def row(items, w=2.5, h=1.1, fs=20, buff=0.25):
    return VGroup(*[card(t, c, w=w, h=h, fs=fs) for t, c in items]).arrange(RIGHT, buff=buff)


class A:
    def sc00_title(self):
        self.view(0, -90)
        self.hush(5)
        a = Text("Machine Learning from the Ground Up", font_size=44, color=WHITE).shift(UP * 1.6)
        b = Text("Unit 0: the map, the SVD, and matrix calculus", font_size=30, color=GLD).next_to(a, DOWN, buff=0.4)
        om = Omega("happy").scale(0.8).shift(DOWN * 1.6)
        self.play(F(a), F(b), F(om), run_time=1.5)
        self.wait(1.5)
        self.play(om.to_pose("curious"))
        self.wait(1)

    def sc01_title(self):
        a = Text("Machine Learning from the Ground Up", font_size=40, color=WHITE).shift(UP * 2.3)
        long = Line(LEFT * 5.5, RIGHT * 5.5, color=GREY_D)
        stops = VGroup()
        for x, t, c in ((-5.5, "first principles", BLUEc), (-1.8, "classic models", GRNc), (1.8, "deep networks", GLD), (5.5, "language and\nimage systems", REDc)):
            stops.add(VGroup(Dot([x, 0, 0], radius=0.12, color=c), Text(t, font_size=20, color=c).next_to([x, 0, 0], DOWN, buff=0.3)))
        blend = row([("StatQuest\nintuition", GRNc), ("CS229\nmathematics", BLUEc), ("CS771\ndepth", GLD)], w=2.8).shift(UP * 1.0)
        d = M(r"\text{idea}\;\rightarrow\;\text{derivation}\;\rightarrow\;\text{picture}", 40).shift(DOWN * 2.2)
        self.say_n("01_1", F(a), [Create(long), LaggedStart(*[F(s) for s in stops], lag_ratio=0.3)],
                   LaggedStart(*[F(c) for c in blend], lag_ratio=0.4), F(d))

    def sc02_roadmap(self):
        self.H("Where this series is going")
        units = [("U1", "Linear and\nprobabilistic models", BLUEc), ("U2", "Generative\nclassifiers", GRNc), ("U3", "Local methods,\ntrees, boosting", GLD), ("U4", "Margins and\nkernels", REDc), ("U5", "Unsupervised\nlearning", PUR),
                 ("U6", "Optimization", BLUEc), ("U7", "Deep learning\nand transformers", GRNc), ("U8", "Generative\nmodels", GLD), ("U9", "Reinforcement\nlearning", REDc), ("U10", "Theory, Bayes,\nand practice", PUR)]
        cs = []
        for u, t, c in units:
            r = RoundedRectangle(corner_radius=0.15, width=2.5, height=1.5, color=c, stroke_width=3).set_fill(c, opacity=0.12)
            ut = Text(u, font_size=24, color=c).move_to(r.get_top() + DOWN * 0.3)
            tt = Text(t, font_size=20, color=WHITE).move_to(r.get_center() + DOWN * 0.2)
            fitw(tt, 2.38)
            cs.append(VGroup(r, ut, tt))
        VGroup(*cs[:5]).arrange(RIGHT, buff=0.12).move_to(UP * 1.2)
        VGroup(*cs[5:]).arrange(RIGHT, buff=0.12).move_to(DOWN * 1.0)
        today = Tx("Unit 0, today: the shared toolkit", 24, GLD).move_to(DOWN * 2.7)
        frames = VGroup(*[DashedVMobject(c[0].copy().set_fill(opacity=0).set_stroke(GREY_D, 2)) for c in cs])
        lab = lambda t, i, col: Tx(t, 20, col).next_to(cs[i], DOWN, buff=0.15)
        l1, l2 = Tx("regularization, logistic regression, information theory", 20, BLUEc).move_to(UP * 2.35), Tx("model how the data is produced", 20, GRNc).move_to(UP * 2.35)
        self.say_n("02_1", F(today), LaggedStart(*[Create(f) for f in frames], lag_ratio=0.1),
                   [F(cs[0]), F(l1)], [F(cs[1]), ReplacementTransform(l1, l2)])
        self.say_n("02_2", [F(cs[2]), FadeOut(l2)], F(cs[3]), F(cs[4]))
        self.say_n("02_3", F(cs[5]), F(cs[6]), F(cs[7]))
        why = Tx("each unit opens with a preview: why this topic exists", 22, GLD).move_to(UP * 2.35)
        self.say_n("02_4", F(cs[8]), F(cs[9]), F(why))

    def sc03_whatis(self):
        self.H("What does it mean for a machine to learn?")
        ax = Axes(x_range=[0, 6, 1], y_range=[-1.5, 1.5, 1], x_length=5.2, y_length=3.0, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to(LEFT * 3.4 + DOWN * 0.3)
        xs = np.sort(RNG.uniform(0.2, 5.8, 18))
        ys = np.sin(xs) + RNG.normal(0, 0.18, 18)
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.06, color=BLUEc) for x, y in zip(xs, ys)])
        inp = Tx("input", 20, GREY_B).next_to(ax, DOWN, buff=0.15)
        out = Tx("output", 20, GREY_B).next_to(ax, UP, buff=0.15)
        q = M(r"y = f(x)\,?", 40).move_to(LEFT * 3.4 + DOWN * 2.8)
        new = DashedLine(ax.c2p(4.2, -1.5), ax.c2p(4.2, 1.5), color=GLD)
        self.say_n("03_1", Create(ax), [LaggedStart(*[F(d) for d in dots], lag_ratio=0.08), F(inp), F(out)], F(q), Create(new))
        curve = ax.plot(lambda x: np.sin(x), x_range=[0, 6], color=GLD, stroke_width=5)
        pred = Dot(ax.c2p(4.2, np.sin(4.2)), radius=0.12, color=REDc)
        om = self.om("doubtful")
        ask = self.say_om("Why not just memorise the points?", om)
        self.say_n("03_2", cont(Create(curve), 2.5), F(pred), [F(om), F(ask)])
        t1 = card("Supervised\ninputs and labels", BLUEc, w=3.0, h=1.1, fs=20)
        t2 = card("Unsupervised\ninputs only", GRNc, w=3.0, h=1.1, fs=20)
        t3 = card("Reinforcement\nactions and rewards", REDc, w=3.0, h=1.1, fs=20)
        VGroup(t1, t2, t3).arrange(DOWN, buff=0.25).move_to(RIGHT * 3.9 + UP * 0.2)
        self.remove(ask)
        self.say_n("03_3", [FadeOut(om), FadeOut(new), FadeOut(pred), FadeOut(q)], F(t1), F(t2), F(t3))
        self.clear()
        self.H("The recipe behind almost every algorithm")
        e = M(r"\theta^\star=\arg\min_{\theta}\ \frac1n\sum_{i=1}^{n}\ell\big(f_\theta(x_i),\,y_i\big)+\lambda\,R(\theta)", 42).move_to(UP * 1.6)
        fitw(e, 12)
        tags = [Tx(t, 22, c).move_to(P2(x, 0.35)) for t, c, x in (("model f", BLUEc, -3.6), ("loss", REDc, -1.4), ("average over data", WHITE, 1.2), ("penalty", GLD, 3.9))]
        self.say_n("03_4", F(e), F(tags[0]), F(tags[1]), F(tags[2]), F(tags[3]))
        cs = row([("Model\nf of x, theta", BLUEc), ("Loss\nhow wrong", REDc), ("Regularizer\nhow complex", GLD), ("Optimizer\nhow to search", GRNc)], w=2.9, h=1.2, fs=20).move_to(DOWN * 0.9)
        names = Tx("linear regression   |   support vector machine   |   transformer", 22, WHITE).move_to(DOWN * 2.4)
        self.say_n("03_5", [FadeOut(*tags)], F(cs[0]), F(cs[1]), F(cs[2]), F(cs[3]), F(names))
        t = Tx("different loss + model + regularizer = a differently named algorithm", 22, GRNc).move_to(DOWN * 3.2)
        marks = VGroup(*[Text("?", font_size=40, color=GLD).next_to(c, UP, buff=0.1) for c in cs])
        self.say_n("03_6", F(t), LaggedStart(*[F(m) for m in marks], lag_ratio=0.3))

    def sc03b_data(self):
        self.H("Data hygiene: splits, leakage, and feature scaling")
        bar = VGroup(*[Rectangle(width=w, height=0.9, color=c, fill_opacity=0.35, stroke_width=3) for w, c in ((7.2, BLUEc), (2.0, GLD), (2.0, REDc))]).arrange(RIGHT, buff=0).move_to(UP * 1.9)
        lb = [Tx("train 60%: fit the parameters", 20, BLUEc).move_to(bar[0]), Tx("val 20%", 20, GLD).move_to(bar[1]), Tx("test 20%", 20, REDc).move_to(bar[2])]
        all_data = Rectangle(width=11.2, height=0.9, color=WHITE, fill_opacity=0.2).move_to(UP * 1.9)
        lock = VGroup(Arc(radius=0.22, start_angle=0, angle=PI, color=REDc, stroke_width=6).shift(UP * 0.2), Square(0.55, color=REDc, fill_opacity=0.8).shift(DOWN * 0.07)).next_to(bar[2], DOWN, buff=0.3)
        self.say_n("03b_1", F(all_data), [FadeOut(all_data), F(bar)], F(lb[0]), F(lb[1]), [F(lb[2]), F(lock)])
        r = VGroup(Tx("\u2022  the test set must never influence any decision, even indirectly", 22, REDc),
                   Tx("\u2022  never scale with statistics of the whole dataset", 22, WHITE),
                   Tx("\u2022  forecasting: split by time, so the future stays unseen", 22, GLD),
                   Tx("\u2022  grouped records (one patient, many scans): split by group", 22, GRNc)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 1.0)
        leak = CurvedArrow(bar[2].get_top() + UP * 0.05, bar[0].get_top() + UP * 0.05, color=REDc, angle=PI / 4)
        self.say_n("03b_2", [FadeOut(lock), Create(leak)], F(r[0]), F(r[1]), F(r[2]), F(r[3]))
        self.clear()
        self.H("Why feature scaling matters")
        z = M(r"z_{ij}=\frac{x_{ij}-\mu_j}{s_j}\qquad\mu_j,\ s_j\ \text{from the training set only}", 36).move_to(UP * 2.4)
        fitw(z, 12.4)
        m1 = VGroup(NumberLine(x_range=[0, 2, 1], length=1.2, include_numbers=True), Tx("feature in metres", 20, BLUEc)).arrange(DOWN).move_to(LEFT * 4 + UP * 0.3)
        m2 = VGroup(NumberLine(x_range=[0, 2000, 500], length=6, include_numbers=True), Tx("feature in millimetres", 20, REDc)).arrange(DOWN).move_to(RIGHT * 1.6 + UP * 0.3)
        om = self.om("curious", DL)
        ask = self.say_om("Why bother?", om, side=RIGHT)
        self.say_n("03b_3", F(m1[1], m2[1]), F(z), [F(om), F(ask)], Create(m1[0]) if False else [Create(m1[0]), Create(m2[0])])
        cA, cB = P2(-2.6, -1.0), P2(3.4, -1.0)
        Hb, Ha = np.diag([0.1, 2.0]), np.diag([1.0, 1.0])
        ca = VGroup(*[ell(cA, Hb, l, 0.55, REDc, 3) for l in (0.3, 0.9, 1.8)])
        cb = VGroup(*[ell(cB, Ha, l, 0.9, GRNc, 3) for l in (0.3, 0.9, 1.8)])
        ta = Tx("raw: a long, narrow valley", 20, REDc).next_to(ca, DOWN, buff=0.25)
        tb = Tx("standardized: a round bowl", 20, GRNc).next_to(cb, DOWN, buff=0.25)
        pen = Tx("also matters for ridge, lasso and nearest neighbours", 22, GLD).move_to(UP * 1.2)
        self.remove(ask)
        self.say_n("03b_4", [FadeOut(om), FadeOut(m1), FadeOut(m2), Create(ca), F(ta)], [Create(cb), F(tb)], F(pen))

    def sc04_notation(self):
        self.H("Notation used throughout")
        rows = [(r"x_i\in\mathbb{R}^d", "one example with d features (a column vector)"), (r"y_i", "its label: a real number, or a class"), (r"X\in\mathbb{R}^{n\times d}", "data matrix, one example per row"), (r"\mathbf{y}\in\mathbb{R}^{n}", "all labels stacked"), (r"\theta\ \text{or}\ w", "model parameters (weights)"), (r"\hat y=f_\theta(x)", "prediction; the hat always means estimated"), (r"\nabla_\theta L", "gradient of the loss with respect to parameters")]
        g = VGroup()
        for i, (m, d) in enumerate(rows):
            a = M(m, 32).move_to(P2(-3.6, 2.3 - 0.82 * i))
            b = Tx(d, 22, GREY_B).next_to(a, RIGHT, buff=0.6).align_to(P2(-0.5, 0), LEFT)
            g.add(VGroup(a, b))
        head = Tx("symbol", 20, GLD).move_to(P2(-6.0, 2.3))
        self.say_n("04_1", F(head), F(g[0]), F(g[1]), [F(g[2]), F(g[3])])
        self.say_n("04_2", [F(g[4]), F(g[5])], F(g[6]))
