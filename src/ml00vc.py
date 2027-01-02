from ml00v import *

RNG2 = np.random.RandomState(11)
W = lambda: Wait(run_time=0.05)


class C:
    def sc08b_example(self):
        self.H("A worked SVD, by hand")
        A = M(r"A=\begin{pmatrix}3&0\\4&5\end{pmatrix}", 44).move_to(LEFT * 4.2 + UP * 2.2)
        plan = Tx("find U, \u03a3 and V by hand", 24, GLD).move_to(RIGHT * 2 + UP * 2.2)
        self.say_n("08b_1", F(plan), F(A))
        lhs = M(r"A^{\top}A=\begin{pmatrix}3&4\\0&5\end{pmatrix}\begin{pmatrix}3&0\\4&5\end{pmatrix}", 36).move_to(UP * 0.8 + LEFT * 1.4)
        res = M(r"=\begin{pmatrix}25&20\\20&25\end{pmatrix}", 36).next_to(lhs, RIGHT, buff=0.2)
        self.say_n("08b_2", F(lhs), F(res))
        d1 = M(r"\det(A^{\top}A-\lambda I)=(25-\lambda)^2-400", 34).move_to(DOWN * 0.7)
        d2 = M(r"=(\lambda-45)(\lambda-5)", 34).move_to(DOWN * 1.7)
        d3 = M(r"\sigma_1=\sqrt{45}=3\sqrt5\approx6.71,\qquad\sigma_2=\sqrt5\approx2.24", 34, col=GRNc).move_to(DOWN * 2.8)
        self.say_n("08b_3", F(d1), F(d2), F(d3))
        self.play(FadeOut(plan, lhs, res, d1, d2), d3.animate.move_to(UP * 0.9), run_time=1)
        v1 = M(r"v_1=\tfrac{1}{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}", 38).move_to(LEFT * 3 + DOWN * 0.7)
        v2 = M(r"v_2=\tfrac{1}{\sqrt2}\begin{pmatrix}1\\-1\end{pmatrix}", 38).move_to(RIGHT * 3 + DOWN * 0.7)
        orth = M(r"v_1^{\top}v_2=0", 36, col=GLD).move_to(DOWN * 2.4)
        self.say_n("08b_4", W(), F(v1), F(v2), F(orth))
        self.play(FadeOut(d3, v1, v2, orth), run_time=0.8)
        u1 = M(r"u_1=\frac{Av_1}{\sigma_1}=\frac{1}{\sqrt{10}}\begin{pmatrix}1\\3\end{pmatrix}", 36).move_to(LEFT * 1.0 + UP * 0.6)
        u2 = M(r"u_2=\frac{Av_2}{\sigma_2}=\frac{1}{\sqrt{10}}\begin{pmatrix}3\\-1\end{pmatrix}", 36).move_to(LEFT * 1.0 + DOWN * 1.1)
        step = M(r"Av_1=\tfrac{1}{\sqrt2}\begin{pmatrix}3\\9\end{pmatrix}", 34).move_to(RIGHT * 4.3 + UP * 0.6)
        chk = M(r"1\cdot3+3\cdot(-1)=0", 36, col=GRNc).move_to(DOWN * 2.8)
        self.say_n("08b_5", W(), [F(step), F(u1)], F(u2), F(chk), F(Tx("orthogonal", 24, GRNc).next_to(chk, RIGHT, buff=0.4)))
        self.clear()
        self.H("Verifying the decomposition")
        e = M(r"\underbrace{\tfrac{1}{\sqrt{10}}\begin{pmatrix}1&3\\3&-1\end{pmatrix}}_{U}\ \underbrace{\begin{pmatrix}3\sqrt5&0\\0&\sqrt5\end{pmatrix}}_{\Sigma}\ \underbrace{\tfrac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}}_{V^{\top}}", 32).move_to(UP * 1.6)
        r = M(r"=\begin{pmatrix}3&0\\4&5\end{pmatrix}", 40, col=GRNc).move_to(DOWN * 0.1)
        ratio = M(r"\sigma_1/\sigma_2=3:\ \text{an elongated ellipse}", 36, col=GLD).move_to(DOWN * 1.4)
        self.say_n("08b_6", F(e), F(r), F(ratio))
        t = [Tx("\u2022  (u, v) and (\u2212u, \u2212v) are equally valid", 24, GREY_B), Tx("\u2022  repeated \u03c3: only the subspace is unique", 24, GREY_B), Tx("\u2022  always check:  A v = \u03c3 u", 24, GRNc)]
        VGroup(*t).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 2.6)
        self.say_n("08b_7", FadeOut(ratio), F(t[0]), F(t[1]), F(t[2]))

    def sc09_svd_uses(self):
        self.H("What the SVD gives you, and where it returns")
        rows = [("Rank", "number of nonzero singular values", BLUEc), ("Condition number", "\u03c3\u2081 / \u03c3_min: how fragile solving Ax = b is", REDc), ("Pseudo-inverse", "A\u207a = V \u03a3\u207a U\u1d40, invert only the nonzero \u03c3", GRNc), ("PCA", "directions of maximum variance, from centred data", GLD), ("Recommenders, LSA", "low rank structure in ratings and word counts", PUR), ("LoRA fine tuning", "a low rank update to a large model", BLUEc)]
        g = VGroup()
        for a, b, c in rows:
            ca = card(a, c, w=3.3, h=0.75, fs=20)
            tb = Tx(b, 20, WHITE).next_to(ca, RIGHT, buff=0.35)
            g.add(VGroup(ca, tb))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(DOWN * 0.4)
        knife = Tx("one decomposition, many tools", 24, GLD).move_to(UP * 2.6)
        self.say_n("09_1", F(knife), F(g[0]), F(g[1]), F(g[2]))
        self.say_n("09_2", FadeOut(knife), F(g[3]), F(g[4]), F(g[5]))

    def sc09b_pcatease(self):
        self.H("A first taste: the SVD finds the shape of a point cloud")
        n = 140
        Z = RNG2.normal(0, 1, (n, 2)) * np.array([1.9, 0.55])
        th = 0.55
        R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
        P = Z @ R.T
        P -= P.mean(0)
        U, S, Vt = np.linalg.svd(P, full_matrices=False)
        c0, sc = P2(-3.0, -0.3), 0.75
        dots = VGroup(*[Dot(c0 + sc * np.array([p[0], p[1], 0]), radius=0.05, color=BLUEc) for p in P])
        pl = VGroup(Line(c0 + P2(-3.0, 0), c0 + P2(3.0, 0), color=GREY_D, stroke_width=1), Line(c0 + P2(0, -2.4), c0 + P2(0, 2.4), color=GREY_D, stroke_width=1))
        tilt = DashedLine(c0 - 2.6 * np.array([np.cos(th), np.sin(th), 0]), c0 + 2.6 * np.array([np.cos(th), np.sin(th), 0]), color=GLD)
        om = self.om("thinking")
        ask = self.say_om("How do I put its shape in numbers?", om)
        self.say_n("09b_1", Create(pl), LaggedStart(*[F(d) for d in dots], lag_ratio=0.01), Create(tilt), [F(om), F(ask)])
        v1, v2 = Vt[0], Vt[1]
        k = np.sqrt(n)
        a1 = arr(c0, c0 + sc * 2 * S[0] / k * np.array([v1[0], v1[1], 0]), GLD, w=6)
        a2 = arr(c0, c0 + sc * 2 * S[1] / k * np.array([v2[0], v2[1], 0]), REDc, w=6)
        e = [M(r"X=U\Sigma V^{\top}", 34), M(r"\text{variance along }v_i=\sigma_i^2/n", 30), M(r"\sigma_1^2/n=%.2f,\quad\sigma_2^2/n=%.2f" % (S[0] ** 2 / n, S[1] ** 2 / n), 30)]
        VGroup(*e).arrange(DOWN, buff=0.35).move_to(RIGHT * 3.5 + UP * 1.2)
        self.remove(ask)
        self.say_n("09b_2", [FadeOut(om, tilt), F(e[0])], [F(a1), F(a2)], F(e[1]), F(e[2]))
        proj = [c0 + sc * (P[i] @ v1) * np.array([v1[0], v1[1], 0]) for i in range(n)]
        two = M(r"2\ \text{numbers}\ \rightarrow\ 1", 36, col=GRNc).move_to(RIGHT * 3.5 + DOWN * 0.8)
        pca = Tx("PCA = a rank-k SVD of centred data (Unit 5)", 22, GRNc).move_to(DOWN * 3.0 + RIGHT * 2.5)
        self.say_n("09b_3", W(), cont(AnimationGroup(*[dots[i].animate.move_to(proj[i]) for i in range(n)]), 3.5), F(two), F(pca))
        self.say_n("09b_4", F(Tx("and its probabilistic cousins", 22, GLD).move_to(RIGHT * 3.5 + DOWN * 2.0)))

    def sc09c_power(self):
        self.H("Computing singular vectors: power iteration")
        A = np.array([[2.0, 1.0], [0.4, 1.6]])
        B = A.T @ A
        ev, Q = np.linalg.eigh(B)
        v1 = Q[:, 1]
        e = M(r"x_{k+1}=\frac{B\,x_k}{\|B\,x_k\|},\qquad B=A^{\top}A", 40).move_to(UP * 2.3)
        how = M(r"A\ \rightarrow\ v_1\,?", 44).move_to(UP * 0.2)
        self.say_n("09c_1", F(how), [FadeOut(how), F(e)], F(Tx("B = A\u1d40A", 26, GLD).move_to(RIGHT * 3.3 + UP * 0.9)), F(Tx("random start \u2192 multiply \u2192 normalize \u2192 repeat", 22, GREY_B).move_to(RIGHT * 3.3 + UP * 0.2)))
        self.play(*[FadeOut(m) for m in list(self.mobjects)[2:]], run_time=0.5)
        c0, sc = P2(-3.4, -0.9), 1.3
        pl = VGroup(Line(c0 + P2(-2.4, 0), c0 + P2(2.4, 0), color=GREY_D, stroke_width=2), Line(c0 + P2(0, -2.0), c0 + P2(0, 2.0), color=GREY_D, stroke_width=2))
        circ = Circle(radius=sc, color=GREY_D, stroke_width=2).move_to(c0)
        tgt = arr(c0 - 1.2 * sc * np.array([v1[0], v1[1], 0]), c0 + 1.2 * sc * np.array([v1[0], v1[1], 0]), GLD, w=3, tl=0.2)
        x = np.array([0.2, -1.0])
        x /= np.linalg.norm(x)
        xs = [x.copy()]
        for _ in range(6):
            x = B @ x
            x /= np.linalg.norm(x)
            xs.append(x.copy())
        arrs = [arr(c0, c0 + sc * np.array([p[0], p[1], 0]), BLUEc, w=5) for p in xs]
        turn = cont(Succession(*[Transform(arrs[0], arrs[k], run_time=0.7) for k in range(1, len(arrs))]), 4.5)
        self.say_n("09c_2", [Create(pl), Create(circ), F(arrs[0])], turn, W(), F(tgt))
        ratio = ev[0] / ev[1]
        rr = M(r"\text{error after }k\text{ steps}\ \sim\ \Big(\frac{\sigma_2^2}{\sigma_1^2}\Big)^{k}=%.3f^{\,k}" % ratio, 34).move_to(RIGHT * 3.3 + UP * 0.6)
        fitw(rr, 6.4)
        t = Tx("big gap: a handful of steps\nsmall gap: slow", 24, GRNc).move_to(RIGHT * 3.3 + DOWN * 1.0)
        self.say_n("09c_3", F(Tx("on target", 22, GLD).next_to(tgt, UP, buff=0.1)), F(rr), F(t))
        g = VGroup(Tx("\u2022  next vector: subtract \u03c3\u2081u\u2081v\u2081\u1d40 (deflation), repeat", 22, WHITE), Tx("\u2022  block power, Lanczos, randomized SVD", 22, WHITE), Tx("\u2022  the same iteration computed PageRank", 22, GLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(DOWN * 3.1 + RIGHT * 2.6)
        self.say_n("09c_4", F(g[0]), F(g[1]), F(g[2]))

    def sc10_grad(self):
        self.H("Matrix calculus: derivatives of vector expressions")
        e1 = M(r"\nabla_x f(x)=\begin{pmatrix}\partial f/\partial x_1\\ \vdots\\ \partial f/\partial x_d\end{pmatrix}\in\mathbb{R}^d", 38).move_to(LEFT * 3.2 + UP * 0.8)
        t1 = Tx("same shape as x,\npoints uphill", 22, GREY_B).next_to(e1, DOWN, buff=0.4)
        new = Tx("derivatives with respect to vectors and matrices", 24, GLD).move_to(UP * 2.5)
        self.say_n("10_1", F(new), F(e1), F(t1))
        ids = VGroup(M(r"\nabla_x\,(a^{\top}x)=a", 34), M(r"\nabla_x\,(x^{\top}Ax)=(A+A^{\top})\,x", 34), M(r"\nabla_x\,\|x\|^2=2x", 34), M(r"\nabla_x\,\|Ax-b\|^2=2A^{\top}(Ax-b)", 34)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.2 + UP * 0.3)
        self.say_n("10_2", W(), F(ids[0]), F(ids[1]), F(ids[2]), F(ids[3]))
        self.play(*[FadeOut(m) for m in list(self.mobjects)[1:]], run_time=0.6)
        d1 = M(r"\frac{\partial}{\partial x_k}\,x^{\top}Ax=\frac{\partial}{\partial x_k}\sum_{i,j}A_{ij}x_ix_j", 36).move_to(UP * 1.6)
        d2 = M(r"=\sum_j A_{kj}x_j+\sum_i A_{ik}x_i", 36).move_to(DOWN * 0.1)
        d3 = M(r"=\big[(A+A^{\top})x\big]_k", 40, col=GRNc).move_to(DOWN * 1.8)
        self.say_n("10_3", F(Tx("derive once, in components", 24, GLD).move_to(UP * 2.7)), F(d1), F(d2), F(d3))

    def sc10b_trace(self):
        self.H("Trace tricks and derivatives with respect to matrices")
        e = [M(r"\operatorname{tr}(AB)=\operatorname{tr}(BA)\qquad\operatorname{tr}(ABC)=\operatorname{tr}(CAB)", 34), M(r"x^{\top}Ax=\operatorname{tr}\big(A\,xx^{\top}\big)\qquad\operatorname{tr}(A)=\textstyle\sum_i\lambda_i", 34)]
        VGroup(*e).arrange(DOWN, buff=0.7).move_to(UP * 0.6)
        self.say_n("10b_1", F(Tx("the unknown can be a whole matrix", 24, GLD).move_to(UP * 2.6)), F(e[0]), F(e[1]))
        self.play(*[FadeOut(m) for m in list(self.mobjects)[1:]], run_time=0.6)
        d = VGroup(M(r"\frac{\partial}{\partial X}\operatorname{tr}(AX)=A^{\top}", 34), M(r"\frac{\partial}{\partial X}\operatorname{tr}(X^{\top}AX)=(A+A^{\top})X", 34), M(r"\frac{\partial}{\partial X}\,a^{\top}Xb=a\,b^{\top}", 34), M(r"\frac{\partial}{\partial X}\log\det X=X^{-\top}", 34)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(DOWN * 0.3)
        self.say_n("10b_2", F(Tx("four identities we will reuse", 24, GLD).move_to(UP * 2.7)), F(d[0]), F(d[1]), F(d[2]), F(d[3]))
        self.clear()
        self.H("A preview payoff: the maximum likelihood covariance")
        l1 = M(r"\ell(\Sigma)=-\frac n2\log|\Sigma|-\frac12\sum_i(x_i-\mu)^{\top}\Sigma^{-1}(x_i-\mu)", 34).move_to(UP * 2.1)
        s = M(r"S=\frac1n\sum_i(x_i-\mu)(x_i-\mu)^{\top},\qquad\Lambda=\Sigma^{-1}", 32).move_to(UP * 0.8)
        l2 = M(r"\ell(\Lambda)=\frac n2\Big[\log|\Lambda|-\operatorname{tr}(\Lambda S)\Big]+\text{const}", 36, col=GRNc).move_to(DOWN * 0.5)
        dots = VGroup(*[Dot(P2(0.9 * a, -2.4 + 0.4 * b), radius=0.05, color=BLUEc) for a, b in RNG2.normal(0, 1, (60, 2))])
        self.say_n("10b_3", W(), LaggedStart(*[F(x) for x in dots], lag_ratio=0.02), [FadeOut(dots), F(l1)], F(s), F(l2))
        g1 = M(r"\frac{\partial\ell}{\partial\Lambda}=\frac n2\big(\Lambda^{-1}-S\big)=0", 36).move_to(DOWN * 1.8)
        g2 = M(r"\hat\Sigma=\Lambda^{-1}=S", 42, col=GLD).move_to(DOWN * 3.0)
        bx = SurroundingRectangle(g2, color=GLD, buff=0.15)
        self.say_n("10b_4", F(g1), W(), F(g2), Create(bx))
        self.say_n("10b_5", F(Tx("one line", 24, GRNc).next_to(bx, RIGHT, buff=0.4)))

    def sc11_normal(self):
        self.H("Putting it to work: least squares, three ways")
        L = M(r"L(\theta)=\|X\theta-\mathbf{y}\|^2", 44).move_to(UP * 2.3)
        g0 = M(r"\nabla_\theta L=2X^{\top}(X\theta-\mathbf{y})", 38).move_to(UP * 1.1)
        xs = np.linspace(-2.5, 2.5, 12)
        ys = 0.5 * xs + RNG2.normal(0, 0.3, 12)
        pic = VGroup(Line(P2(-2.8, -1.4 - 1.6), P2(2.8, 1.4 - 1.6), color=GLD), *[Dot(P2(a, b - 1.6), color=BLUEc, radius=0.06) for a, b in zip(xs, ys)]).shift(DOWN * 0.2)
        self.say_n("11_1", F(pic), F(L), [FadeOut(pic), F(g0)])
        n1 = M(r"X^{\top}X\,\theta=X^{\top}\mathbf{y}", 42).move_to(DOWN * 0.1)
        n2 = M(r"\theta=(X^{\top}X)^{-1}X^{\top}\mathbf{y}", 38).move_to(DOWN * 1.1)
        self.say_n("11_2", F(M(r"=0", 38).next_to(g0, RIGHT, buff=0.15)), F(n1), F(n2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)[1:]], run_time=0.6)
        a1 = M(r"X=U\Sigma V^{\top}", 40).move_to(UP * 2.3)
        a2 = M(r"X^{\top}X=V\,\Sigma^{\top}\Sigma\,V^{\top}", 40).move_to(UP * 1.2)
        s = M(r"\theta^\star=V\Sigma^{+}U^{\top}\mathbf{y}=X^{+}\mathbf{y}", 44).move_to(DOWN * 0.1)
        bx = SurroundingRectangle(s, color=GLD, buff=0.15)
        self.say_n("11_3", F(a1), F(a2), F(s), Create(bx))
        t = VGroup(Tx("\u2022  tiny \u03c3 in the denominator: noise in y is blown up", 22, REDc), Tx("\u2022  ridge regression, next video, tames exactly those", 22, GRNc), Tx("\u2022  more features than examples: the pseudo-inverse still answers", 22, BLUEc)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 2.4)
        amp = M(r"\theta^\star=\sum_i\frac{u_i^{\top}\mathbf{y}}{\sigma_i}\,v_i", 36, col=REDc).move_to(UP * 2.3)
        self.say_n("11_4", F(t[0]), [FadeOut(a1), F(amp)], F(t[1]), F(t[2]))
