from ml11v import *

F = FadeIn


class C:
    def sc08_sampling(self):
        self.H("How uncertain is least squares? The SVD answers")
        e1 = EQ(r"\hat\theta=(X^{\top}X)^{-1}X^{\top}y=(X^{\top}X)^{-1}X^{\top}(X\theta^\star+\varepsilon)=\theta^\star+(X^{\top}X)^{-1}X^{\top}\varepsilon", 2.3, 32)
        a = TT("assume: y = X\u03b8* + Gaussian noise", 0, 1.35, GLD, 22)
        cut = TT("signal part: cancels to \u03b8*", -3.0, 0.65, GRNc, 20)
        rest = TT("the rest: a fixed matrix times noise", 3.0, 0.65, REDc, 20)
        self.say_n("08_1", F(a), F(e1), F(cut), F(rest))
        e2 = EQ(r"\mathbb{E}[\hat\theta]=\theta^\star\qquad \mathrm{Cov}(\hat\theta)=\sigma^2(X^{\top}X)^{-1}", -0.4, 38)
        self.say_n("08_2", [F(e2[0][:8]), F(TT("unbiased", -3.2, -1.2, GRNc, 22))], F(e2[0][8:]), F(TT("the exact spread of the red cloud", 0, -2.0, REDc, 22)))
        e3 = EQ(r"\mathrm{Cov}(\hat\theta)=\sigma^2\,V\,\Sigma^{-2}\,V^{\top}=\sum_i\frac{\sigma^2}{s_i^{2}}\,v_iv_i^{\top}", 2.3, 34)
        self.clear()
        self.H("How uncertain is least squares? The SVD answers")
        svd = EQ(r"X^{\top}X=V\Sigma^2V^{\top}", 0.9, 44)
        var = TT("variance along v\u1d62  =  \u03c3\u00b2 / s\u1d62\u00b2", 0, -0.7, GLD, 30)
        big = TT("tiny singular value  \u2192  enormous variance", 0, -1.9, REDc, 28)
        self.say_n("08_3", F(svd), F(e3), F(var), F(big))
        self.play(FadeOut(svd, var, big), run_time=0.5)
        D = preview_data()
        U, Sv, Vt = np.linalg.svd(D['X'], full_matrices=False)
        ax = axes([-4, 6, 2], [-4, 6, 2], 4.6, 4.6, LEFT * 3.6 + DOWN * 0.9)
        pts = VGroup(*[Dot(ax.c2p(*p), radius=0.04, color=REDc) for p in D['bo']])
        E = [ax.c2p(*(2 * D['sg'] * (np.cos(t) / Sv[0] * Vt[0] + np.sin(t) / Sv[1] * Vt[1]) + 1)) for t in np.linspace(0, TAU, 100)]
        ell = VMobject(color=GLD, stroke_width=4)
        ell.set_points_smoothly(E + [E[0]])
        d1 = arr(ax.c2p(1, 1), ax.c2p(*(1 + 2 * D['sg'] / Sv[1] * Vt[1])), GLD, w=4)
        d2 = arr(ax.c2p(1, 1), ax.c2p(*(1 + 2 * D['sg'] / Sv[0] * Vt[0])), GRNc, w=6)
        l1 = TT("long axis: tiny s\u2082, length 2\u03c3/s\u2082", 3.4, 0.4, GLD, 22, 6.2)
        l2 = TT("short axis: big s\u2081, length 2\u03c3/s\u2081", 3.4, -0.4, GRNc, 22, 6.2)
        flat = TT("almost a line segment", 3.4, -1.8, WHITE, 22, 6)
        self.say_n("08_4", [F(ax), F(pts), Create(ell)], [F(d1), F(d2)], F(l2), [F(l1), cont(ShowPassingFlash(d1.copy().set_color(WHITE), time_width=0.6), 2.0)], F(flat))
        self.play(FadeOut(l1, l2, flat), run_time=0.4)
        e4 = EQ(r"\mathbb{E}\|\hat\theta-\theta^\star\|^2=\sigma^2\sum_{i=1}^{d}\frac{1}{s_i^{2}}", 0.5, 36, 3.4, 6.4)
        self.say_n("08_5", F(e4), F(TT("one tiny s\u1d62 dominates the sum", 3.4, -0.9, REDc, 22, 6)),
                   F(TT("already the best unbiased estimator", 3.4, -1.7, WHITE, 22, 6)), F(TT("to do better: accept a little bias", 3.4, -2.6, GRNc, 24, 6)))

    def sc09_prior(self):
        self.H("Part 2: adding a prior belief")
        e1 = EQ(r"p(\theta\,|\,\mathcal{D})=\frac{p(\mathcal{D}\,|\,\theta)\ p(\theta)}{p(\mathcal{D})}\ \propto\ p(\mathcal{D}\,|\,\theta)\ p(\theta)", 1.0, 40)
        ml = TT("maximum likelihood: listens only to the data", 0, 2.3, REDc, 22)
        pr = TT("prior p(\u03b8): what we find plausible before seeing data", 0, -0.4, BLUEc, 24)
        po = TT("posterior \u221d likelihood \u00d7 prior", 0, -1.4, GRNc, 28)
        dn = TT("p(D) has no \u03b8: ignore it when maximizing", 0, -2.5, GREY_B, 22)
        self.say_n("09_1", F(ml), F(pr), F(e1), F(po), F(dn))
        self.play(FadeOut(ml, pr, po, dn), run_time=0.5)
        e2 = EQ(r"\hat\theta_{\text{MAP}}=\arg\max_\theta\ \Big[\log p(\mathcal{D}\,|\,\theta)+\log p(\theta)\Big]", -0.8, 38)
        bx = SurroundingRectangle(e2, color=GLD, buff=0.15)
        n1 = TT("minus squared error", -0.5, -1.9, REDc, 22)
        n2 = TT("the extra term: a regularizer", 3.6, -1.9, BLUEc, 22, 5)
        self.say_n("09_2", [F(e2), Create(bx)], [F(n1), F(TT("most probable weights after seeing the data", 0, -2.8, GRNc, 24))],
                   F(n2), F(TT("prior \u2192 penalty", 0, -3.5, GLD, 26)))
        self.clear()
        self.H("One weight: belief meets evidence")
        ax = axes([-3, 5, 1], [0, 1.15, 1], 8.6, 3.6, LEFT * 1.6 + DOWN * 0.8)
        tau = ValueTracker(2.0)
        mu_l, s_l = 2.5, 0.9
        g = lambda x, m, s: np.exp(-(x - m) ** 2 / (2 * s ** 2))

        def post():
            p = 1 / tau.get_value() ** 2 + 1 / s_l ** 2
            return ax.plot(lambda x: g(x, (mu_l / s_l ** 2) / p, p ** -0.5), x_range=[-3, 5], color=GRNc, stroke_width=6)
        prior = always_redraw(lambda: ax.plot(lambda x: g(x, 0, tau.get_value()), x_range=[-3, 5], color=BLUEc, stroke_width=4))
        like = ax.plot(lambda x: g(x, mu_l, s_l), x_range=[-3, 5], color=REDc, stroke_width=4)
        pt = always_redraw(post)
        k1 = TT("likelihood: data says \u03b8 \u2248 2.5", 4.7, 0.9, REDc, 20, 3.8)
        k2 = TT("prior: N(0, \u03c4\u00b2)", 4.7, 0.2, BLUEc, 20, 3.8)
        k3 = TT("posterior", 4.7, -0.5, GRNc, 20, 3.8)
        self.say_n("09_3", [F(ax), Create(like), F(k1)], [F(prior), F(k2)], [F(pt), F(k3)], F(TT("closer to the narrower curve", 0, 2.2, WHITE, 22)))
        self.say_n("09_4", self.tv(tau, 1.0, 3.0), self.tv(tau, 0.45, 3.0), F(TT("vague prior: barely matters", 4.7, -1.4, GREY_B, 20, 3.8)),
                   F(TT("sharp prior: dominates", 4.7, -2.1, BLUEc, 20, 3.8)), F(TT("shrinkage = the arithmetic of belief and evidence", 0, -3.4, GLD, 24)))
        prior.clear_updaters()
        pt.clear_updaters()

    def sc10_ridge(self):
        self.H("A Gaussian prior gives ridge regression")
        e1 = EQ(r"\theta\sim\mathcal{N}(0,\tau^2I)\ \Longrightarrow\ \log p(\theta)=-\frac{1}{2\tau^2}\|\theta\|^2+\text{const}", 2.2, 34)
        om = self.om("curious")
        say = self.say_om("So which prior?", om)
        self.say_n("10_1", [F(om), F(say)], [F(TT("each weight is probably small", 0, 1.2, BLUEc, 24)), FadeOut(say)], F(e1[0][:12]), F(e1[0][12:]))
        e2 = EQ(r"\log p(\theta\,|\,\mathcal{D})=-\frac{1}{2\sigma^2}\|y-X\theta\|^2-\frac{1}{2\tau^2}\|\theta\|^2+\text{const}", 0.2, 34)
        self.say_n("10_2", F(TT("add the log likelihood", 0, -0.7, GREY_B, 20)), F(e2), F(TT("both pieces are quadratic in \u03b8", -0.6, -1.4, GRNc, 22)))
        self.clear()
        self.H("A Gaussian prior gives ridge regression")
        e3 = EQ(r"\hat\theta_{\text{MAP}}=\arg\min_\theta\ \|y-X\theta\|^2+\lambda\|\theta\|^2,\qquad \lambda=\frac{\sigma^2}{\tau^2}", 1.8, 38)
        bx = SurroundingRectangle(e3, color=GLD, buff=0.18)
        self.say_n("10_3", F(TT("maximize = minimize the negative, times 2\u03c3\u00b2", 0, 0.7, GREY_B, 22)), F(e3),
                   [Create(bx), F(TT("ridge regression (Tikhonov regularization)", 0, 0.0, GRNc, 26))], F(TT("it is exactly the MAP estimate under a Gaussian prior", 0, -0.7, WHITE, 22)))
        t = col(Tx("noisy data (large \u03c3)  \u2192  large \u03bb  \u2192  lean on the prior", 22, BLUEc), Tx("confident prior (small \u03c4)  \u2192  large \u03bb  \u2192  pulled to zero", 22, GRNc),
                Tx("lots of clean data  \u2192  small \u03bb  \u2192  the data wins", 22, GLD), buff=0.25).move_to(DOWN * 2.1)
        self.say_n("10_4", F(TT("\u03bb = how much to trust data versus prior", 0, -3.4, WHITE, 24)), F(t[0]), F(t[1]), F(t[2]),
                   F(SurroundingRectangle(e3[0][-6:], color=REDc, buff=0.08)))
        self.clear()
        self.H("Solving ridge: the closed form")
        s1 = EQ(r"\nabla_\theta\Big[\|y-X\theta\|^2+\lambda\|\theta\|^2\Big]=-2X^{\top}(y-X\theta)+2\lambda\theta=0", 2.25, 34)
        self.say_n("10_5", F(s1[0][:16]), F(s1[0][16:-2]), F(s1[0][-2:]))
        s2 = EQ(r"\big(X^{\top}X+\lambda I\big)\,\theta=X^{\top}y\quad\Longrightarrow\quad\hat\theta_{\text{ridge}}=\big(X^{\top}X+\lambda I\big)^{-1}X^{\top}y", 0.9, 36)
        b2 = SurroundingRectangle(s2, color=GLD, buff=0.15)
        self.say_n("10_6", F(TT("collect the terms in \u03b8", 0, 1.6, GREY_B, 20)), F(TT("one extra term: \u03bbI", 0, 0.0, GLD, 24)), [F(s2), Create(b2)],
                   F(TT("the whole behaviour changes", 0, -0.55, GREY_B, 20)))
        s3 = EQ(r"X^{\top}X\succeq0\ \text{and}\ \lambda>0\ \Longrightarrow\ X^{\top}X+\lambda I\succ0", -1.4, 34)
        self.say_n("10_7", F(TT("first benefit: the solution always exists", 0, -2.15, GRNc, 24)), F(TT("eigenvalues of X\u1d40X are at least 0", -3.0, -2.8, WHITE, 20)),
                   [F(TT("add \u03bb: all at least \u03bb > 0", 3.0, -2.8, WHITE, 20)), F(s3)], F(TT("even with duplicate features, or more features than examples", 0, -3.45, GLD, 20)))
        self.clear()
        self.H("Ridge as extra, imaginary data")
        X = Matrix([["X"], [r"\sqrt{\lambda}\,I"]], v_buff=1.0).scale(1.0).move_to(LEFT * 2.6 + UP * 0.4)
        y = Matrix([["y"], ["0"]], v_buff=1.0).move_to(RIGHT * 0.4 + UP * 0.4)
        lx = Tx("data matrix", 20, BLUEc).next_to(X, UP, buff=0.2)
        ly = Tx("labels", 20, BLUEc).next_to(y, UP, buff=0.2)
        s4 = EQ(r"\|\tilde y-\tilde X\theta\|^2=\|y-X\theta\|^2+\lambda\|\theta\|^2", -1.7, 38)
        fake = TT("d imaginary examples,\neach saying \u201cthis weight is zero\u201d", 4.3, -0.1, GLD, 22, 4.6)
        self.say_n("10_8", F(TT("a lovely interpretation", 0, 2.4, GREY_B, 22)), [F(X), F(y), F(lx), F(ly)], F(s4), F(fake),
                   F(TT("the prior acts like extra data", 0, -2.9, GRNc, 26)))
