from ml00v import *


class B:
    def sc04b_linalg(self):
        self.H("Linear algebra we will lean on: norms")
        c0, s = P2(-3.6, -0.2), 1.5
        pl = VGroup(Line(c0 + P2(-2.4, 0), c0 + P2(2.4, 0), color=GREY_D, stroke_width=2), Line(c0 + P2(0, -2.2), c0 + P2(0, 2.2), color=GREY_D, stroke_width=2))
        d1 = Polygon(c0 + P2(s, 0), c0 + P2(0, s), c0 + P2(-s, 0), c0 + P2(0, -s), color=GRNc, stroke_width=5)
        d2 = Circle(radius=s, color=BLUEc, stroke_width=5).move_to(c0)
        d3 = Square(side_length=2 * s, color=REDc, stroke_width=5).move_to(c0)
        f = VGroup(M(r"\|x\|_1=\sum_i|x_i|", 34, col=GRNc), M(r"\|x\|_2=\sqrt{\textstyle\sum_i x_i^2}", 34, col=BLUEc), M(r"\|x\|_\infty=\max_i|x_i|", 34, col=REDc), M(r"\|A\|_F=\sqrt{\textstyle\sum_{ij}A_{ij}^2}", 34, col=WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(RIGHT * 3.4 + UP * 0.4)
        ruler = arr(c0, c0 + P2(1.1, 0.8), GLD, w=5)
        dist = Tx("distance 1 from the origin", 20, GLD).move_to(c0 + P2(0, -2.6))
        self.say_n("04b_1", Create(pl), F(ruler), [FadeOut(ruler), F(dist)], [Create(d1), F(f[0])], [Create(d2), F(f[1])], [Create(d3), F(f[2])])
        corners = VGroup(*[Dot(c0 + s * v, radius=0.12, color=GLD) for v in (RIGHT, UP, LEFT, DOWN)])
        t = Tx("corners on the axes:\nremember for the lasso", 22, GLD).move_to(RIGHT * 3.4 + DOWN * 2.4)
        self.say_n("04b_2", F(f[3]), LaggedStart(*[F(c) for c in corners], lag_ratio=0.3), F(t))
        # the same three unit balls in 3D
        self.play(FadeOut(pl, d1, d2, d3, f, corners, t, dist), run_time=0.8)
        r = 1.1
        def faces(pts, idx, col):
            return VGroup(*[Polygon(*[pts[i] for i in ff], color=col, stroke_width=2).set_fill(col, 0.25) for ff in idx])
        ax6 = [np.array(v, float) * r for v in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        octa = faces(ax6, [(i, (i + 1) % 4, 4) for i in range(4)] + [(i, (i + 1) % 4, 5) for i in range(4)], GRNc).shift(LEFT * 3.5)
        ball = Surface(lambda u, v: r * np.array([np.cos(u) * np.cos(v), np.sin(u) * np.cos(v), np.sin(v)]), u_range=[0, TAU], v_range=[-PI / 2, PI / 2], resolution=(20, 12), checkerboard_colors=False, fill_color=BLUEc, fill_opacity=0.35, stroke_color=BLUEc, stroke_width=0.6)
        cube = Cube(side_length=2 * r, fill_color=REDc, fill_opacity=0.2, stroke_color=REDc, stroke_width=2).shift(RIGHT * 3.5)
        self.view(70, -70, 0.9)
        self.nar("In three dimensions, the diamond becomes an octahedron, the circle a sphere, and the square a cube. Turn around them, and the corners of the octahedron still sit exactly on the axes.",
                 [F(octa), F(ball), F(cube)], self.go(4.0, 60, -20, 0.9))
        self.clear()
        self.H("Symmetric matrices and quadratic forms")
        Am = np.array([[3.0, 1.0], [1.0, 2.0]])
        ev, Q = np.linalg.eigh(Am)
        c0 = P2(-3.4, -0.3)
        cts = VGroup(*[ell(c0, Am, l, 1.0, BLUEc, 3) for l in (0.8, 1.6, 2.8)])
        a1 = arr(c0, c0 + 1.9 * np.array([Q[0, 0], Q[1, 0], 0]), GLD, w=5)
        a2 = arr(c0, c0 + 1.9 * np.array([Q[0, 1], Q[1, 1], 0]), REDc, w=5)
        e = VGroup(M(r"A=Q\Lambda Q^{\top},\quad Q^{\top}Q=I", 36), M(r"x^{\top}Ax=\sum_i\lambda_i\,(q_i^{\top}x)^2", 36), M(r"A\succeq0\iff\lambda_i\ge0\ \ \forall i", 36)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 3.3 + UP * 1.0)
        for x in e:
            self.fix(x)
        self.say_n("04b_3", Create(cts), [F(a1), F(a2)], F(e[0]), F(e[1]))
        bowl = Surface(lambda u, v: c0 + np.array([u, v, 0.15 * (np.array([u, v]) @ Am @ np.array([u, v]))]), u_range=[-1.3, 1.3], v_range=[-1.3, 1.3], resolution=(14, 14), checkerboard_colors=False, fill_color=PUR, fill_opacity=0.4, stroke_color=PUR, stroke_width=0.6)
        t = self.fix(Tx("large \u03bb: steep, short axis\nsmall \u03bb: shallow, long axis", 22, GREY_B).move_to(RIGHT * 3.3 + DOWN * 1.2))
        z = self.fix(Tx("all \u03bb > 0: positive definite      all \u03bb \u2265 0: semidefinite", 22, GRNc).move_to(DOWN * 3.3))
        self.say_n("04b_4", F(t), [F(a1.copy())], [F(e[2]), Create(bowl)] + self.go(3.0, 65, -65), F(z), self.go(3.0, 70, -30))

    def sc05_svd_why(self):
        self.H("Singular value decomposition: why we need it")
        t = Tx("eigendecomposition  A = Q \u039b Q\u207b\u00b9  needs a square matrix", 24, WHITE).move_to(UP * 2.4)
        sq = Rectangle(width=1.8, height=1.8, color=GLD, fill_opacity=0.25).move_to(LEFT * 3 + DOWN * 0.2)
        rect = Rectangle(width=1.4, height=3.0, color=BLUEc, fill_opacity=0.25).move_to(RIGHT * 0.2 + DOWN * 0.2)
        a = Tx("square", 22, GLD).next_to(sq, DOWN)
        b = Tx("data: n examples by d features", 22, BLUEc).next_to(rect, DOWN)
        om = self.om("curious")
        ask = self.say_om("What if it is not square?", om)
        self.say_n("05_1", F(t), [F(sq), F(a)], [F(rect), F(b), F(om), F(ask)], om.to_pose("thinking"))
        e = M(r"A=U\,\Sigma\,V^{\top}", 70).move_to(UP * 0.9)
        bx = SurroundingRectangle(e, color=GLD, buff=0.2)
        self.remove(ask)
        self.say_n("05_2", [FadeOut(om, sq, rect, a, b), F(e)], Create(bx))
        A = Rectangle(width=1.6, height=2.0, color=BLUEc, fill_opacity=0.25).move_to(LEFT * 5.0)
        eq = M(r"=", 40).next_to(A, RIGHT, buff=0.25)
        U = Rectangle(width=2.0, height=2.0, color=GRNc, fill_opacity=0.25).next_to(eq, RIGHT, buff=0.25)
        S = Rectangle(width=1.6, height=2.0, color=GLD, fill_opacity=0.25).next_to(U, RIGHT, buff=0.2)
        V = Rectangle(width=1.6, height=1.6, color=REDc, fill_opacity=0.25).next_to(S, RIGHT, buff=0.2)
        VGroup(A, eq, U, S, V).move_to(DOWN * 1.3)
        labs = [Tx(s, 20).move_to(m) for s, m in (("A\nm \u00d7 n", A), ("U\nm \u00d7 m\northogonal", U), ("\u03a3\nm \u00d7 n\ndiagonal", S), ("V\u1d40\nn \u00d7 n\northogonal", V))]
        diag = VGroup(*[Dot(S.get_corner(UL) + P2(0.22 + 0.33 * i, -0.22 - 0.4 * i) + P2(0, 0), radius=0.06, color=GLD) for i in range(4)])
        order = M(r"\sigma_1\ge\sigma_2\ge\dots\ge0", 34).move_to(DOWN * 3.1)
        self.say_n("05_3", [F(A), F(labs[0])], [F(eq), F(U), F(labs[1])], [F(V), F(labs[3])], [F(S), F(labs[2])], [F(order), F(diag.shift(UP * 0.0))])
        z = Tx("rotate  \u2192  stretch along axes  \u2192  rotate", 28, GRNc).move_to(DOWN * 3.1)
        self.say_n("05_4", FadeOut(order, diag), F(z), Indicate(e, color=GRNc) if False else [F(Arrow(P2(2.6, 0.9), P2(4.4, 0.9), color=GRNc))])

    def sc06_svd_geo(self):
        self.H("The geometry: a circle becomes an ellipse")
        A = np.array([[2.0, 1.0], [0.4, 1.6]])
        U, S, Vt = np.linalg.svd(A)
        if np.linalg.det(U) < 0:  # det A > 0: flip one pair so both factors are pure rotations
            U[:, 1] *= -1
            Vt[1] *= -1
        c0, sc = P2(-3.2, -0.2), 0.9
        grid = VGroup()
        for k in range(-3, 4):
            grid.add(Line(c0 + P2(-3 * sc, k * sc), c0 + P2(3 * sc, k * sc), color=GREY_D, stroke_width=1), Line(c0 + P2(k * sc, -3 * sc), c0 + P2(k * sc, 3 * sc), color=GREY_D, stroke_width=1))
        circ = Circle(radius=sc, color=BLUEc, stroke_width=5).move_to(c0)
        V = Vt.T
        v1 = arr(c0, c0 + sc * np.array([V[0, 0], V[1, 0], 0]), GLD, w=5)
        v2 = arr(c0, c0 + sc * np.array([V[0, 1], V[1, 1], 0]), REDc, w=5)
        gg = VGroup(circ, v1, v2)
        l1 = Tx("v\u2081", 22, GLD).move_to(c0 + 1.35 * sc * np.array([V[0, 0], V[1, 0], 0]))
        l2 = Tx("v\u2082", 22, REDc).move_to(c0 + 1.35 * sc * np.array([V[0, 1], V[1, 1], 0]))
        stages = VGroup(Tx("1. rotate", 22, GLD), Tx("2. stretch", 22, GLD), Tx("3. rotate", 22, GLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 3.4 + DOWN * 0.5)
        self.say_n("06_1", [F(grid), Create(circ)], [F(v1), F(v2), F(l1), F(l2)], F(stages.copy().set_opacity(0.25)) if False else Wait(run_time=0.05))
        ex = VGroup(M(r"A=U\Sigma V^{\top}", 34), M(r"\sigma_1=%.2f,\ \ \sigma_2=%.2f" % (S[0], S[1]), 30)).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.4 + UP * 1.8)
        s = [Tx("1. V\u1d40: turn v\u2081, v\u2082 onto the axes", 22, GLD), Tx("2. \u03a3: stretch by \u03c3\u2081 and \u03c3\u2082", 22, GLD), Tx("3. U: rotate the ellipse into place", 22, GLD)]
        for i, m in enumerate(s):
            m.move_to(RIGHT * 3.4 + UP * (0.4 - 0.65 * i))
        self.say_n("06_2", [FadeOut(l1, l2), F(ex), cont(Rotate(gg, np.arctan2(Vt[1, 0], Vt[0, 0]), about_point=c0), 3.0)], F(s[0]), Wait(run_time=0.05))
        g2 = gg.copy().apply_matrix(Vt, about_point=c0).apply_matrix(np.diag(S), about_point=c0)
        self.say_n("06_3", F(s[1]), cont(Transform(gg, g2), 3.0), Wait(run_time=0.05))
        g3 = g2.copy().apply_matrix(U, about_point=c0)
        turn = Rotate(gg, np.arctan2(U[1, 0], U[0, 0]), about_point=c0) if np.linalg.det(U) > 0 else Transform(gg, g3)
        self.say_n("06_4", [F(s[2]), cont(turn, 3.0)], Wait(run_time=0.05))
        rel = M(r"A\,v_i=\sigma_i\,u_i", 52, col=GRNc).move_to(DOWN * 3.2 + RIGHT * 3.4)
        u1 = Tx("\u03c3\u2081u\u2081", 24, GLD).move_to(g3[1].get_end() + 0.4 * (g3[1].get_end() - c0) / np.linalg.norm(g3[1].get_end() - c0))
        u2 = Tx("\u03c3\u2082u\u2082", 24, REDc).move_to(g3[2].get_end() + 0.4 * (g3[2].get_end() - c0) / np.linalg.norm(g3[2].get_end() - c0))
        self.say_n("06_5", F(rel), [F(u1), F(u2)], Wait(run_time=0.05), F(Tx("\u03c3 = how much A stretches that direction", 22, GRNc).move_to(DOWN * 3.4 + LEFT * 2.8)), Wait(run_time=0.05))
        # the same three moves in 3D
        self.play(*[FadeOut(m) for m in list(self.mobjects)[1:]], run_time=0.8)
        def surf(Mx):
            return Surface(lambda a, b: Mx @ np.array([np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)]) * 1.25, u_range=[0, TAU], v_range=[-PI / 2, PI / 2], resolution=(20, 12), checkerboard_colors=[BLUEc, "#2a6f85"], fill_opacity=0.5, stroke_color=WHITE, stroke_width=0.4)
        def rz(t):
            return np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]])
        def ry(t):
            return np.array([[np.cos(t), 0, np.sin(t)], [0, 1, 0], [-np.sin(t), 0, np.cos(t)]])
        R1, D, R2 = rz(0.9), np.diag([2.2, 1.2, 0.6]), ry(-0.6) @ rz(0.5)
        axes = ThreeDAxes(x_range=[-3, 3], y_range=[-3, 3], z_range=[-2, 2], x_length=6, y_length=6, z_length=4)
        ball = surf(np.eye(3))
        self.view(70, -60)
        cap = self.fix(Tx("the same in three dimensions: rotate, stretch, rotate", 24, GRNc).to_edge(DOWN, buff=0.4))
        self.nar("The same three moves work in three dimensions. A sphere is first rotated, which leaves it a sphere. Then it is stretched by three singular values into an ellipsoid. A final rotation puts the ellipsoid in place.",
                 [F(axes), F(ball), F(cap)], cont(Rotate(ball, 0.9, axis=OUT, about_point=ORIGIN), 2.5), [cont(Transform(ball, surf(D @ R1)), 3.0)] + self.go(3.0, 65, -40), cont(Succession(Rotate(ball, 0.5, axis=OUT, about_point=ORIGIN, run_time=1.4), Rotate(ball, -0.6, axis=UP, about_point=ORIGIN, run_time=1.6)), 3.0))

    def sc07_svd_derive(self):
        self.H("Where V, U and the singular values come from")
        e1 = M(r"A^{\top}A=(U\Sigma V^{\top})^{\top}(U\Sigma V^{\top})", 36).move_to(UP * 2.4)
        e1b = M(r"=V\,\Sigma^{\top}U^{\top}U\,\Sigma\,V^{\top}", 36).move_to(UP * 1.6)
        e1c = M(r"=V\,(\Sigma^{\top}\Sigma)\,V^{\top}", 36).move_to(UP * 0.8)
        q = M(r"A=U\Sigma V^{\top}:\ \ U,\ \Sigma,\ V\ =\ ?", 40).move_to(DOWN * 1.0)
        self.say_n("07_1", F(q), [FadeOut(q), F(e1)], F(e1b), F(e1c))
        e2 = M(r"A^{\top}A\,v_i=\sigma_i^{2}\,v_i", 44).move_to(DOWN * 0.5)
        bx = SurroundingRectangle(e2, color=GLD, buff=0.15)
        t2 = Tx("a symmetric eigenproblem: V = eigenvectors, \u03c3\u1d62\u00b2 = eigenvalues", 22, GRNc).next_to(bx, DOWN, buff=0.35)
        self.say_n("07_2", F(e2), [Create(bx), F(t2)], F(Tx("symmetric \u21d2 orthonormal eigenvectors exist", 22, GLD).move_to(DOWN * 2.4)))
        self.play(*[FadeOut(m) for m in list(self.mobjects)[1:]], run_time=0.8)
        e3 = M(r"u_i=\frac{1}{\sigma_i}\,A\,v_i\qquad(\sigma_i>0)", 42).move_to(UP * 1.9)
        c1 = M(r"u_i^{\top}u_j=\frac{v_i^{\top}A^{\top}A\,v_j}{\sigma_i\,\sigma_j}", 38).move_to(UP * 0.3)
        c2 = M(r"=\frac{\sigma_j}{\sigma_i}\,v_i^{\top}v_j=\delta_{ij}", 38).move_to(DOWN * 1.2)
        self.say_n("07_3", Wait(run_time=0.05), F(e3), F(c1), F(c2))
        z = Tx("libraries never form A\u1d40A to compute the SVD", 24, GLD).move_to(DOWN * 2.4)
        cond = M(r"\kappa(A^{\top}A)=\kappa(A)^{2}", 38, col=REDc).move_to(DOWN * 3.2)
        self.say_n("07_4", Wait(run_time=0.05), F(z), F(cond))

    def sc08_lowrank(self):
        self.H("Low rank approximation: the SVD as compression")
        e = M(r"A=\sum_{i=1}^{r}\sigma_i\,u_i\,v_i^{\top}", 52).move_to(UP * 2.0)
        pieces = VGroup()
        for i, c in enumerate((GLD, GRNc, BLUEc)):
            g = VGroup(Rectangle(width=0.3, height=1.4, color=c, fill_opacity=0.6), Rectangle(width=1.4, height=0.3, color=c, fill_opacity=0.6).shift(RIGHT * 1.05 + UP * 0.55))
            w = Tx("\u03c3%d" % (i + 1), 26, c).next_to(g, LEFT, buff=0.2)
            pieces.add(VGroup(w, g))
        pieces.arrange(RIGHT, buff=0.9).move_to(DOWN * 0.8)
        self.say_n("08_1", F(e), LaggedStart(*[F(p) for p in pieces], lag_ratio=0.4), pieces[0].animate.scale(1.25))
        e2 = M(r"A_k=\sum_{i=1}^{k}\sigma_i\,u_i\,v_i^{\top}", 44).move_to(UP * 0.4)
        e3 = M(r"\min_{\operatorname{rank}(B)\le k}\|A-B\|_F=\|A-A_k\|_F", 38).move_to(DOWN * 1.1)
        e4 = M(r"=\sqrt{\sigma_{k+1}^2+\dots+\sigma_r^2}", 38).move_to(DOWN * 2.3)
        self.say_n("08_2", [FadeOut(pieces), F(e2)], F(e3), F(e4))
        self.play(FadeOut(e, e2, e3, e4), run_time=0.6)
        n = 64
        yy, xx = np.mgrid[0:n, 0:n]
        img = np.zeros((n, n))
        img += 0.35 * (xx / n) + 0.25 * np.sin(yy / 9.0)
        img += 0.9 * (((xx - 24) ** 2 + (yy - 26) ** 2) < 150) + 0.6 * (((xx - 45) ** 2 + (yy - 40) ** 2) < 110)
        img += 0.5 * ((np.abs(xx - yy) < 3))
        img = (img - img.min()) / (img.max() - img.min())
        Uu, Ss, Vv = np.linalg.svd(img)
        def pic(m):
            im = ImageMobject((np.clip(m, 0, 1) * 255).astype(np.uint8))
            im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
            return im.set_height(2.3)
        ims = [pic((Uu[:, :k] * Ss[:k]) @ Vv[:k]) for k in (1, 3, 8)] + [pic(img)]
        Group(*ims).arrange(RIGHT, buff=0.45).move_to(UP * 1.35)
        labs = [Tx(t, 20, GLD).next_to(im, DOWN, buff=0.15) for t, im in zip(("rank 1", "rank 3", "rank 8", "original, rank %d" % n), ims)]
        self.say_n("08_3", F(ims[3], labs[3]), F(ims[0], labs[0]), F(ims[1], labs[1]), F(ims[2], labs[2]))
        ax = Axes(x_range=[0, 20, 5], y_range=[0, 1, 0.5], x_length=6.0, y_length=1.9, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to(LEFT * 3.0 + DOWN * 2.2)
        sv = Ss[:20] / Ss[0]
        bars = VGroup(*[Rectangle(width=0.22, height=max(1.9 * v, 0.02), color=BLUEc, fill_opacity=0.8, stroke_width=0).move_to(ax.c2p(i + 0.5, 0), aligned_edge=DOWN) for i, v in enumerate(sv)])
        om = self.om("curious", DR, 0.42)
        ask = self.say_om("Why does so little keep so much?", om)
        cost = M(r"k\,(m+n+1)\ \ll\ m\,n", 40).move_to(RIGHT * 2.8 + DOWN * 1.7)
        low = Tx("real data: low rank + noise", 24, GRNc).move_to(RIGHT * 2.8 + DOWN * 2.8)
        self.say_n("08_4", [F(om), F(ask)], [Create(ax), FadeOut(ask, om), F(bars)], VGroup(*bars[:5]).animate.set_color(GLD), F(cost), F(low))
