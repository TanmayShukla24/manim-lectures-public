from jhelp_b import *
from three_d import ThreeD
from up3d_G import Up3G, V3, surf, recolour, path3, quad


def U(n, s):
    """orthonormal sines on (0, 1)"""
    return np.sqrt(2) * np.sin(n * PI * s)


def slab_exact(x, y):
    return (2 / PI) * np.arctan2(np.sin(PI * x), np.sinh(PI * y))


class J05A(Up3G, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Topic 5, part 1", "Laplace equation: orthogonal functions, rectangular coordinates, corners and edges")

    # ---------------------------------------------------------------- orthogonal functions
    def sc01_orth(self):
        h = ttl("Orthogonal functions")
        g1, c1 = plot(-6.3, 0.2, 5.4, 2.2, (0, 1), (-1.6, 1.6), xlab=r"\xi")
        g2, c2 = plot(-6.3, -3.3, 5.4, 2.4, (0, 1), (-2.1, 2.1), xlab=r"\xi")
        u1 = curve(c1, lambda s: U(1, s), 0, 1, EC)
        u2 = curve(c1, lambda s: U(2, s), 0, 1, GLD)
        l1 = lbl("U_1", c1(0.5, 1.95), EC)
        l2 = lbl("U_2", c1(0.88, -1.5), GLD)
        ab = VGroup(lbl("a", c1(0.0, 0) + P2(-0.25, -0.1), GREY_B), lbl("b", c1(1.0, 0) + P2(0.0, -0.35), GREY_B))
        prod = curve(c2, lambda s: U(1, s) * U(2, s), 0, 1, WHITE)

        def area(f, col):
            pts = [c2(s, f(s)) for s in np.linspace(0, 1, 120)]
            return Polygon(c2(0, 0), *pts, c2(1, 0), stroke_width=0).set_fill(col, 0.4)

        a12 = VGroup(*[Polygon(c2(lo, 0), *[c2(s, U(1, s) * U(2, s)) for s in np.linspace(lo, hi, 60)], c2(hi, 0), stroke_width=0).set_fill(col, 0.45) for lo, hi, col in [(0, 0.5, GRNc), (0.5, 1, REDc)]])
        sq = curve(c2, lambda s: U(1, s) ** 2, 0, 1, EC)
        asq = area(lambda s: U(1, s) ** 2, EC)
        pl = lbl("U_1U_2", c2(0.22, -1.6), WHITE)
        pl2 = lbl("U_1^2", c2(0.85, 1.6), EC)
        e1 = E(r"\int_a^b U_n^*(\xi)\,U_m(\xi)\,d\xi=0\,,\quad m\neq n", 3.2, 1.8, 32)
        e2 = E(r"\int_a^b U_n^*(\xi)\,U_m(\xi)\,d\xi=\delta_{nm}", 3.2, 0.2, 34, GRNc)
        t = note("the set chosen depends on the symmetry of the problem", 3.2, -1.4, GLD, 24, 6.4)
        t2 = note("orthogonal and normalised: orthonormal", 3.2, -2.6, GREY_B, 24, 6.4)
        self.nar("Images solve only special geometries. A far more general tool is to expand the solution in orthogonal functions, chosen to suit the symmetry of the problem. So first we recall their general properties. Take an interval from a to b in a variable xi, and a set of real or complex functions U n. They are orthogonal if the integral of U n star times U m vanishes whenever m differs from n. Here are the first two for a sine family. Their product is positive on one half and negative on the other, so the areas cancel. When n equals m the integrand is a square, so the area cannot vanish. We scale each function so that this area is one, and call the set orthonormal.",
                 [FadeIn(h), FadeIn(t)],
                 still(),
                 still(),
                 [FadeIn(g1), FadeIn(ab)],
                 FadeIn(e1),
                 [Create(u1), Create(u2), FadeIn(l1), FadeIn(l2)],
                 [FadeIn(g2), Create(prod), FadeIn(a12), FadeIn(pl)],
                 [FadeOut(prod), FadeOut(a12), FadeOut(pl), Create(sq), FadeIn(asq), FadeIn(pl2)],
                 [FadeIn(e2), FadeIn(t2)])

    def sc02_best(self):
        h = ttl("The best coefficients")
        e1 = E(r"f(\xi)\leftrightarrow\sum_{n=1}^{N}a_nU_n(\xi)", 0, 2.45, 36, WHITE, 12)
        e2 = E(r"M_N=\int_a^b\Big|f(\xi)-\sum_{n=1}^{N}a_nU_n(\xi)\Big|^2d\xi", 0, 1.3, 32, GLD, 12)
        e3 = E(r"\text{define }\ c_n=\int_a^bU_n^*(\xi)\,f(\xi)\,d\xi", 0, 0.15, 30, WHITE, 12)
        e4 = E(r"M_N=\int|f|^2d\xi-\sum_n\left(a_n^*c_n+a_nc_n^*\right)+\sum_n|a_n|^2", 0, -0.95, 30, WHITE, 12)
        e5 = E(r"M_N=\int|f|^2d\xi-\sum_n|c_n|^2+\sum_n|a_n-c_n|^2", 0, -2.05, 32, WHITE, 12)
        e6 = E(r"\text{smallest when }\ a_n=c_n=\int_a^bU_n^*(\xi)\,f(\xi)\,d\xi", 0, -3.2, 32, GRNc, 12)
        self.nar("Now take any square integrable function f, and try to build it from a finite number N of these functions. What coefficients give the best imitation? Define best as the smallest mean square error, the integral of the squared modulus of the difference. Call c n the overlap of f with U n. Expand the square and use orthonormality, which kills all the cross terms between different functions. Then complete the square for each coefficient. Only the last sum involves our choice, and it can never be negative. So the error is smallest when each a n equals c n. This is the standard rule for expansion coefficients.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 FadeIn(e5),
                 still(),
                 [FadeIn(e6), Create(boxed(e6))],
                 still())

    def sc03_complete(self):
        h = ttl("Completeness")
        g, c = plot(-6.4, -2.0, 5.8, 4.2, (0, 1), (-10, 62), xlab=r"\xi'")
        x0 = 0.35
        curves = [curve(c, lambda s, N=N: sum(U(n, x0) * U(n, s) for n in range(1, N + 1)), 0, 1, col, 3, 500) for N, col in [(5, EC), (15, GLD), (30, GRNc)]]
        labs = [lbl("N=%d" % N, c(0.75, 48), col, 32) for N, col in [(5, EC), (15, GLD), (30, GRNc)]]
        mark = VGroup(DashedLine(c(x0, -8), c(x0, 56), color=GREY_B), lbl(r"\xi", c(x0, -8) + DOWN * 0.25, GREY_B, 30))
        e1 = E(r"\sum_{n=1}^{\infty}a_nU_n(\xi)=f(\xi)", 3.3, 2.35, 34)
        t1 = note("complete set: the mean square error can be made as small as we like", 3.3, 1.15, GLD, 23, 6.2)
        e2 = E(r"f(\xi)=\int_a^b\Big\{\sum_{n=1}^{\infty}U_n^*(\xi')U_n(\xi)\Big\}f(\xi')\,d\xi'", 3.3, -0.3, 32, WHITE, 6.6)
        e3 = E(r"\sum_{n=1}^{\infty}U_n^*(\xi')\,U_n(\xi)=\delta(\xi'-\xi)", 3.3, -1.8, 34, GRNc, 6.6)
        t2 = note("completeness, or closure, relation: the roles of n and ξ are swapped compared with orthonormality", 3.3, -3.0, GREY_B, 22, 6.2)
        om, bub = self.asker("Smooth waves making a spike?")
        self.nar("Adding more terms should make the representation better and better. That is true if the set is complete: the mean square error can be made smaller than any positive number. Then the infinite series is said to converge in the mean to f. Physicists usually leave proofs of completeness to the mathematicians, and the common sets of mathematical physics are all known to be complete. Now put the formula for the coefficients back into the series. It reproduces any function f, so the sum in braces can only be alive near xi prime equal to xi. In fact it must be a delta function. But can smooth waves really pile up into a spike? Watch partial sums of it for the sines, with xi fixed at the dashed line. With more terms the peak grows taller and narrower. It is like orthonormality with the integration variable and the index trading places.",
                 [FadeIn(h)],
                 FadeIn(t1),
                 FadeIn(e1),
                 still(),
                 FadeIn(e2),
                 still(),
                 FadeIn(e3),
                 [FadeIn(om), FadeIn(bub)],
                 [FadeOut(om), FadeOut(bub), FadeIn(g), FadeIn(mark), Create(curves[0]), FadeIn(labs[0])],
                 [ReplacementTransform(curves[0], curves[1]), ReplacementTransform(labs[0], labs[1])],
                 [ReplacementTransform(curves[1], curves[2]), ReplacementTransform(labs[1], labs[2]), FadeIn(t2)])

    def sc04_fourier(self):
        h = ttl("Fourier series")
        e1 = E(r"x\in(-a/2,\,a/2):\quad\sqrt{\frac{2}{a}}\sin\frac{2\pi mx}{a}\,,\quad\sqrt{\frac{2}{a}}\cos\frac{2\pi mx}{a}\,,\quad\left(m=0:\ \frac{1}{\sqrt a}\right)", 0, 2.45, 30, WHITE, 12.5)
        e2 = E(r"f(x)=\tfrac12A_0+\sum_{m=1}^{\infty}\left[A_m\cos\frac{2\pi mx}{a}+B_m\sin\frac{2\pi mx}{a}\right]", 0, 1.3, 32, GRNc, 12)
        e3 = E(r"A_m=\frac{2}{a}\int_{-a/2}^{a/2}f(x)\cos\frac{2\pi mx}{a}\,dx", -3.4, 0.1, 32, WHITE, 6.4)
        e4 = E(r"B_m=\frac{2}{a}\int_{-a/2}^{a/2}f(x)\sin\frac{2\pi mx}{a}\,dx", 3.4, 0.1, 32, WHITE, 6.4)
        g, c = plot(-4.5, -3.6, 9.0, 3.0, (-0.5, 0.5), (-1.4, 1.4), xlab="x/a")

        def part(M):
            return curve(c, lambda s: sum(4 / (PI * m) * np.sin(TAU * m * s) for m in range(1, M + 1, 2)), -0.5, 0.5, GLD, 3, 500)

        step = VGroup(Line(c(-0.5, -1), c(0, -1), color=GREY_B), Line(c(0, 1), c(0.5, 1), color=GREY_B))
        cur = part(1)
        self.nar("The most famous orthogonal functions are the sines and cosines of Fourier series. On the interval from minus a over two to a over two, the orthonormal set is this one. The series is usually written with coefficients A m and B m, and half of A zero as the constant. The coefficients are overlaps of f with the cosines and sines, the rule we just proved. Take a step as a test. It is odd, so only sines survive. One term is a crude fit. Three terms are closer. With fifteen terms the step is nearly there, except for the ripple at the jump.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 FadeIn(e2),
                 [FadeIn(e3), FadeIn(e4)],
                 [FadeIn(g), Create(step)],
                 still(),
                 Create(cur),
                 Transform(cur, part(5)),
                 Transform(cur, part(29)))

    def sc05_2d(self):
        h = ttl("More than one dimension")
        at = (-3.6, -0.7)
        self.look(55, -72, at)
        e1 = E(r"f(\xi,\eta)=\sum_n\sum_m a_{nm}\,U_n(\xi)\,V_m(\eta)", 3.0, 1.6, 34, GRNc, 7.0)
        e2 = E(r"a_{nm}=\int_a^bd\xi\int_c^dd\eta\;U_n^*(\xi)\,V_m^*(\eta)\,f(\xi,\eta)", 3.0, -0.2, 32, WHITE, 7.0)
        t = note("one orthonormal set in each variable; multiply them", 3.0, -1.8, GLD, 24, 7.0)
        t2 = note("height and colour: red positive, blue negative", 3.0, -2.9, GREY_B, 22, 7.0)
        self.hud(h, e1, e2, t, t2)
        grids, tags = VGroup(), VGroup()
        res, L = (12, 12), 2.1
        for (n, m), (cx, cy) in zip([(1, 1), (2, 1), (1, 2), (3, 2)], [(-1.4, 1.9), (1.4, 1.9), (-1.4, -1.5), (1.4, -1.5)]):
            f = lambda u, v, n=n, m=m: np.sin(n * PI * u) * np.sin(m * PI * v)
            s = surf(lambda u, v, f=f, cx=cx, cy=cy: (cx + (u - 0.5) * L, cy + (v - 0.5) * L, 0.75 * f(u, v)), (0, 1), (0, 1), res=res)
            recolour(s, f, (0, 1), (0, 1), res, lambda val: REDc if val >= 0 else BLUEc, 0.75)
            grids.add(s)
            tags.add(self.lab3("U_%dV_%d" % (n, m), (cx, cy - 1.45, 0), WHITE, 26))
        self.nar("The same ideas carry over to several dimensions. Suppose xi runs from a to b, and eta runs from c to d. Choose an orthonormal set in each variable. A function of both is a double series over their products. Each coefficient is a double overlap integral. Here are a few of the products for sines, drawn as surfaces over a square. Just as in one dimension, each pattern is orthogonal to all the others.",
                 FadeIn(h),
                 still(),
                 FadeIn(t),
                 FadeIn(e1),
                 FadeIn(e2),
                 [LaggedStart(*[FadeIn(g) for g in grids], lag_ratio=0.3), FadeIn(tags), FadeIn(t2)],
                 self.go(3.0, 12, -90))

    def sc06_to_integral(self):
        h = ttl("Towards the Fourier integral")
        e1 = E(r"U_m(x)=\frac{1}{\sqrt a}\,e^{i2\pi mx/a},\quad m=0,\pm1,\pm2,\ldots", -3.2, 2.45, 30, WHITE, 6.8)
        e2 = E(r"f(x)=\frac{1}{\sqrt a}\sum_{m=-\infty}^{\infty}A_m\,e^{i2\pi mx/a}", 3.5, 2.45, 30, WHITE, 6.4)
        e3 = E(r"A_m=\frac{1}{\sqrt a}\int_{-a/2}^{a/2}e^{-i2\pi mx'/a}f(x')\,dx'", 0, 1.2, 32, WHITE, 12)
        e4 = E(r"\frac{2\pi m}{a}\to k,\qquad\sum_m\to\int_{-\infty}^{\infty}dm=\frac{a}{2\pi}\int_{-\infty}^{\infty}dk,\qquad A_m\to\sqrt{\frac{2\pi}{a}}\,A(k)", 0, -0.1, 32, GLD, 12.6)
        g, c = plot(-5.5, -3.4, 11.0, 2.4, (-12, 12), (0, 1.15), xlab="k")

        def comb(a):
            v = VGroup()
            for m in range(-60, 61):
                k = TAU * m / a
                if abs(k) <= 12:
                    v.add(Line(c(k, 0), c(k, np.exp(-k * k / 18)), color=EC, stroke_width=3))
            return v

        def al(a):
            return note("interval length a = %d\n(example weights)" % a, 4.9, -1.4, WHITE, 22)

        k0, l0 = comb(2), al(2)
        k1, l1 = comb(6), al(6)
        k2, l2 = comb(20), al(20)
        self.nar("What if the interval becomes infinite? Then the discrete set turns into a continuum. Start with complex exponentials on a finite interval, with any integer m. The function is a sum over them. Each coefficient is the overlap with the complex conjugate. The allowed wave numbers are spaced by two pi over a. Here they are for a small interval, each with its weight. Make the interval longer, and they crowd together. Longer still, and they fill the axis. So replace two pi m over a by k, the sum by an integral, and rescale the coefficient into a function A of k.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(g)],
                 [FadeIn(k0), FadeIn(l0)],
                 [ReplacementTransform(k0, k1), ReplacementTransform(l0, l1)],
                 [ReplacementTransform(k1, k2), ReplacementTransform(l1, l2)],
                 FadeIn(e4))

    def sc07_integral(self):
        h = ttl("The Fourier integral")
        e1 = E(r"f(x)=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}A(k)\,e^{ikx}\,dk", 0, 2.3, 38, GRNc, 12)
        e2 = E(r"A(k)=\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}e^{-ikx}f(x)\,dx", 0, 0.8, 38, GRNc, 12)
        e3 = E(r"\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{i(k-k')x}\,dx=\delta(k-k')", 0, -0.8, 36, WHITE, 12)
        e4 = E(r"\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{ik(x-x')}\,dk=\delta(x-x')", 0, -2.3, 36, WHITE, 12)
        t = note("orthogonality and completeness: x and k play fully equivalent roles", 0, -3.4, GLD, 24, 12)
        self.nar("The result is the Fourier integral. The function is a continuous superposition of waves. The amplitude of each wave is found from the function by the mirror image formula. Orthogonality now produces a delta function in k, in place of the Kronecker delta. Completeness produces a delta function in x. These two integrals are very handy representations of the delta function. Notice that x and k now stand on a completely equal footing.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 still(),
                 FadeIn(t))

    # ----------------------------------------------------------------
    def sc08_separate(self):
        h = ttl("Separation of variables")
        e1 = E(r"\frac{\partial^2\Phi}{\partial x^2}+\frac{\partial^2\Phi}{\partial y^2}+\frac{\partial^2\Phi}{\partial z^2}=0", 0, 2.4, 36, WHITE, 12)
        e2 = E(r"\Phi(x,y,z)=X(x)\,Y(y)\,Z(z)", 0, 1.15, 36, GLD, 12)
        e3 = E(r"\frac{1}{X}\frac{d^2X}{dx^2}+\frac{1}{Y}\frac{d^2Y}{dy^2}+\frac{1}{Z}\frac{d^2Z}{dz^2}=0", 0, -0.2, 36, WHITE, 12)
        e4 = E(r"\frac{X''}{X}=-\alpha^2,\qquad\frac{Y''}{Y}=-\beta^2,\qquad\frac{Z''}{Z}=\gamma^2", 0, -1.75, 36, WHITE, 12)
        e5 = E(r"\alpha^2+\beta^2=\gamma^2", 0, -3.0, 40, GRNc, 12)
        tags = VGroup(note("only x", -3.0, -0.95, EC), note("only y", -0.9, -0.95, GLD), note("only z", 1.2, -0.95, BC))
        om, bub = self.asker("Can all three oscillate?")
        self.nar("Now we use such functions. Separation of variables is a standard way to solve the partial differential equations of physics. The Laplacian separates in eleven coordinate systems, and three of them matter here: rectangular, spherical and cylindrical. Begin with the simplest. Assume the solution is a product of three functions, one of each coordinate. Substitute, and divide by the product. Each term now depends on a single variable. Their sum can vanish for all x, y and z only if every term is a constant. Could all three be negative, so that everything oscillates? No, because then they could not add to zero. Choose the first two negative and the third positive. The three constants must then satisfy alpha squared plus beta squared equals gamma squared.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 still(),
                 still(),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(tags),
                 still(),
                 [FadeIn(om), FadeIn(bub)],
                 still(),
                 [FadeOut(om), FadeOut(bub), FadeOut(tags), FadeIn(e4)],
                 [FadeIn(e5), Create(boxed(e5))])

    def sc09_products(self):
        h = ttl("The building blocks")
        at = (0.0, -1.75)
        self.look(64, -55, at)
        e1 = E(r"e^{\pm i\alpha x},\qquad e^{\pm i\beta y},\qquad e^{\pm\sqrt{\alpha^2+\beta^2}\,z}", 0, 2.3, 40, WHITE, 12)
        e2 = E(r"\Phi=e^{\pm i\alpha x}\,e^{\pm i\beta y}\,e^{\pm\sqrt{\alpha^2+\beta^2}\,z}", 0, 1.15, 40, GRNc, 12)
        t1 = note("oscillates along x (and y)", -4.9, -3.45, GREY_B)
        t2 = note("grows or decays along z", 4.9, -3.45, GREY_B)
        res = (24, 10)

        def sheet(n):
            f = lambda u, w: np.sin(n * PI * u) * np.sinh(n * PI * w) / np.sinh(n * PI)
            s = surf(lambda u, w: (5.0 * (u - 0.5), 3.0 * (w - 0.5), 1.4 * f(u, w)), (0, 1), (0, 1), res=res)
            return recolour(s, f, (0, 1), (0, 1), res, lambda v: REDc if v >= 0 else BLUEc, 0.7)

        def name(n):
            m = MathTex(r"\sin(%s\pi x)\,\sinh(%s\pi z)" % (("", "") if n == 1 else (n, n)), font_size=28, color=GLD).move_to(P2(5.0, -0.6))
            self.fix(m)
            return m

        base = quad((-2.5, -1.5, 0), (2.5, -1.5, 0), (2.5, 1.5, 0), (-2.5, 1.5, 0), GREY_B, 0.08)
        labs = VGroup(self.lab3("x", (2.9, -1.5, 0)), self.lab3("z", (-2.7, 1.9, 0)))
        s1, s2, s3, n1, n2, n3 = sheet(1), sheet(2), sheet(3), name(1), name(2), name(3)
        key_ = note("each scaled to 1 at the far edge", -4.9, -0.6, GREY_B, 20, 4.0)
        self.hud(h, e1, e2, t1, t2, key_)
        self.nar("Each ordinary equation is easily solved. Along x and y the solutions are complex exponentials, which means they oscillate. Along z they are real exponentials, which grow or decay. Any product is a solution of the Laplace equation. Faster wiggling across the plane forces steeper growth along z. At this stage alpha and beta are completely arbitrary. So by superposition these products represent a very large class of solutions. Boundary conditions will pick the ones we need.",
                 [FadeIn(h), FadeIn(e1)],
                 [FadeIn(base), FadeIn(labs), FadeIn(s1), FadeIn(n1), FadeIn(t1), FadeIn(key_)],
                 [FadeIn(t2)] + self.go(3.0, 82, -8),
                 [FadeIn(e2)] + self.go(2.5, 64, -55),
                 [ReplacementTransform(s1, s2), ReplacementTransform(n1, n2)],
                 [ReplacementTransform(s2, s3), ReplacementTransform(n2, n3)],
                 self.go(3.0, 70, -35),
                 still())



    def sc10_box(self):
        h = ttl("A rectangular box")
        self.look(70, 22, (-4.1, -0.65))
        a, b, c = 2.0, 3.0, 2.2

        def p(x, y, z):
            return V3(x - a / 2, y - b / 2, z - c / 2)

        edges = VGroup()
        for i in (0, 1):
            for j in (0, 1):
                edges.add(Line(p(0, i * b, j * c), p(a, i * b, j * c), color=GREY_B, stroke_width=3),
                          Line(p(i * a, 0, j * c), p(i * a, b, j * c), color=GREY_B, stroke_width=3),
                          Line(p(i * a, j * b, 0), p(i * a, j * b, c), color=GREY_B, stroke_width=3))
        top = quad(p(0, 0, c), p(a, 0, c), p(a, b, c), p(0, b, c), GLD, 0.4)
        faces = VGroup(quad(p(0, 0, 0), p(a, 0, 0), p(a, b, 0), p(0, b, 0), BLUEc, 0.18, 0),
                       quad(p(0, 0, 0), p(0, b, 0), p(0, b, c), p(0, 0, c), BLUEc, 0.12, 0))
        tags = VGroup(self.lab3("a", p(a / 2, b + 0.35, 0), GLD), self.lab3("b", p(a + 0.35, b / 2, -0.15), GLD),
                      self.lab3("c", p(a + 0.15, -0.3, c / 2), GLD))
        vs = surf(lambda u, v: p(a * u, b * v, c + 0.45 + 0.7 * np.sin(PI * u) * np.sin(PI * v) * (1 + 0.5 * np.sin(PI * v) * np.cos(2 * PI * v))),
                  (0, 1), (0, 1), GLD, 0.45, (10, 10))
        tl = MathTex(r"\Phi=V(x,y)\ \text{(example shape)}", font_size=26, color=GLD).move_to(P2(-4.1, 2.35))
        zl = note("other five faces: Φ = 0", -4.1, -3.4, EC, 24)

        def modes(n, m):
            gx = path3([p(a * u, b, c * 0 + 0.5 * np.sin(n * PI * u)) for u in np.linspace(0, 1, 60)], EC, 5)
            gy = path3([p(a, b * v, 0.5 * np.sin(m * PI * v)) for v in np.linspace(0, 1, 60)], GRNc, 5)
            gz = path3([p(a + 0.6 * np.sinh(3 * w) / np.sinh(3), 0, c * w) for w in np.linspace(0, 1, 40)], BC, 5)
            return VGroup(gx, gy, gz)

        m1, m2 = modes(1, 1), modes(2, 3)
        e1 = E(r"X=\sin\alpha x,\quad Y=\sin\beta y,\quad Z=\sinh\!\left(\sqrt{\alpha^2+\beta^2}\,z\right)", 2.9, 2.3, 30, WHITE, 7.4)
        e2 = E(r"\alpha a=n\pi,\qquad\beta b=m\pi", 2.9, 1.0, 34, GLD, 7)
        e3 = E(r"\alpha_n=\frac{n\pi}{a},\quad\beta_m=\frac{m\pi}{b}", 2.9, -0.4, 34, WHITE, 7)
        e4 = E(r"\gamma_{nm}=\pi\sqrt{\frac{n^2}{a^2}+\frac{m^2}{b^2}}", 2.9, -2.0, 34, GRNc, 7)
        self.hud(h, tl, zl, e1, e2, e3, e4)
        self.nar("Here is a definite problem: a hollow rectangular box with sides a, b and c. Every face is held at zero potential except the top, at z equals c. The top carries a given potential V of x and y. We want the potential everywhere inside. The faces at x, y and z equal to zero require sines in x and y, and a hyperbolic sine in z. The faces at x equals a and y equals b require a whole number of half waves. That quantizes alpha and beta, and with them gamma.",
                 [FadeIn(h), FadeIn(edges), FadeIn(tags)],
                 [FadeIn(zl), FadeIn(faces)],
                 [FadeIn(top), FadeIn(vs), FadeIn(tl)] + self.go(2.0, 70, 35),
                 self.go(2.5, 66, 20),
                 [FadeOut(vs), FadeOut(tl), FadeIn(e1), Create(m1)],
                 [FadeIn(e2), ReplacementTransform(m1, m2)],
                 [FadeIn(e3), FadeIn(e4)])

    def sc11_coeff(self):
        h = ttl("Fitting the last face")
        e1 = E(r"\Phi_{nm}=\sin(\alpha_nx)\,\sin(\beta_my)\,\sinh(\gamma_{nm}z)", 0, 2.45, 34, WHITE, 12)
        e2 = E(r"\Phi(x,y,z)=\sum_{n,m=1}^{\infty}A_{nm}\sin(\alpha_nx)\sin(\beta_my)\sinh(\gamma_{nm}z)", 0, 1.3, 34, GRNc, 12)
        e3 = E(r"V(x,y)=\sum_{n,m=1}^{\infty}A_{nm}\sinh(\gamma_{nm}c)\,\sin(\alpha_nx)\sin(\beta_my)", 0, 0.05, 34, GLD, 12)
        e4 = E(r"\int_0^a\sin\frac{n\pi x}{a}\sin\frac{n'\pi x}{a}\,dx=\frac{a}{2}\,\delta_{nn'}", 0, -1.3, 34, WHITE, 12)
        e5 = E(r"A_{nm}=\frac{4}{ab\,\sinh(\gamma_{nm}c)}\int_0^adx\int_0^bdy\;V(x,y)\sin(\alpha_nx)\sin(\beta_my)", 0, -2.75, 34, GRNc, 12.4)
        self.nar("Each product now satisfies every boundary condition except one. So we superpose them, with coefficients still free. The only condition left is at the top face, where z equals c. Look at what it says: V is a double Fourier sine series. The coefficient of each mode is the constant A times the hyperbolic sine at c. So multiply by one sine in x and one in y, and integrate over the face. Orthogonality picks out a single term, with a factor a over two and another b over two. Solving for the coefficient finishes the problem.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 FadeIn(e3),
                 still(),
                 still(),
                 FadeIn(e4),
                 still(),
                 [FadeIn(e5), Create(boxed(e5))])

    def sc12_box_plot(self):
        h = ttl("What the answer looks like")
        t = note("example: square cross-section, top face at V, height c = a; slice y = b/2", 0, 2.7, GLD, 20, 16)
        self.look(90, -90, (-3.8, -0.65))
        S = 3.8

        def phi(u, w):
            tot = 0
            w = np.clip(w, 0, 1)
            for n in range(1, 32, 2):
                for m in range(1, 32, 2):
                    g = PI * np.sqrt(n * n + m * m)
                    ratio = np.exp(g * (w - 1)) * (1 - np.exp(-2 * g * w)) / (1 - np.exp(-2 * g))
                    tot = tot + 16 / (PI ** 2 * n * m) * np.sin(n * PI * u) * np.sin(m * PI / 2) * ratio
            return tot

        def shown(u, w):
            if u <= 1e-6 or u >= 1 - 1e-6:
                return 0.0
            return 1.0 if w >= 1 - 1e-6 else float(phi(u, w))

        def pos(u, w, lift=0.0):
            return V3(S * (u - 0.5), -2.2 * lift, S * (w - 0.5))

        # the cube
        corners = [(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
        cube = VGroup(*[Line(V3(*p) * S / 2, V3(*q) * S / 2, color=GREY_D, stroke_width=2)
                        for i, p in enumerate(corners) for q in corners[i + 1:] if sum(x != y for x, y in zip(p, q)) == 1])
        frame = quad(pos(0, 0), pos(1, 0), pos(1, 1), pos(0, 1), GREY_B, 0.06)
        lv = [0.02, 0.05, 0.1, 0.2, 0.35, 0.55, 0.8]
        flat = contours(phi, lv, (0.0, 1.0), (0.0, 0.995), n=110)
        eq = VGroup()
        for line in flat:
            eq.add(path3([pos(q[0], q[1]) for q in line.get_anchors()], PHI, 2.5))
        res = (18, 18)
        hs = surf(lambda u, w: pos(u, w, shown(u, w)), (0, 1), (0, 1), res=res)
        recolour(hs, shown, (0, 1), (0, 1), res, lambda v: interpolate_color(ManimColor(BLUEc), ManimColor(GLD), float(np.clip(v * 1.6, 0, 1))), 0.6)
        topl = MathTex(r"\Phi=V\ \text{(top)}", font_size=28, color=GLD).move_to(P2(-3.8, 1.9))
        hl = note("height of the surface: Φ on the slice", -3.8, -3.7, GREY_B, 20, 6.0)
        s1 = note("six faces with potentials: add six such solutions, one per face", 3.2, 1.4, WHITE, 24, 6.4)
        s2 = note("charge inside the box: needs the Green function for the box, taken up later", 3.2, -0.2, WHITE, 24, 6.4)
        s3 = note("this series is the surface integral term of the Green function solution", 3.2, -1.9, GRNc, 24, 6.4)
        self.hud(h, t, topl, hl, s1, s2, s3)
        self.nar("To see it, take a square box of height a, with the top at potential V, and slice through the middle. These equipotentials are computed from the series. They crowd near the top edges, where the potential jumps from V to zero. Deeper down, the fine detail has died away. If all six faces carry potentials, solve six problems like this one and add them. If there is also charge inside, we need the Green function for the box, which comes after the other coordinate systems. Meanwhile, note that our series is exactly the surface integral term of the Green function solution.",
                 [FadeIn(h), FadeIn(t), FadeIn(frame), FadeIn(cube), FadeIn(topl)],
                 cont(Create(eq), 3.0),
                 [FadeOut(topl)] + self.go(2.5, 72, -68),
                 [FadeIn(hs), FadeIn(hl)] + self.go(3.0, 66, -55),
                 FadeIn(s1),
                 FadeIn(s2),
                 FadeIn(s3))

    # ----------------------------------------------------------------


    def sc13_twod(self):
        h = ttl("A two-dimensional problem")
        self.look(72, -55, (-3.9, -0.4))
        W, Hh, Dp = 3.0, 4.4, 2.0

        def p(x, y, z=0.0):
            """x across the slot (0 to 1), y up the slot (0 to 1), z along the invariant direction"""
            return V3(W * (x - 0.5), Dp * z, Hh * (y - 0.5))

        walls = VGroup(*[quad(p(x, 0, -1), p(x, 0, 1), p(x, 1, 1), p(x, 1, -1), GREY_B, 0.3) for x in (0, 1)])
        bottom = quad(p(0, 0, -1), p(1, 0, -1), p(1, 0, 1), p(0, 0, 1), GLD, 0.6)
        labs = VGroup(self.lab3(r"\Phi=V", p(0.5, -0.1, -1), GLD), self.lab3(r"\Phi=0", p(-0.25, 0.55, -1), WHITE, 24),
                      self.lab3(r"\Phi=0", p(1.25, 0.55, -1), WHITE, 24), self.lab3(r"\Phi\to0", p(0.5, 1.08, -1), WHITE, 26),
                      self.lab3("0", p(0, -0.1, -1), GREY_B, 26), self.lab3("a", p(1, -0.1, -1), GREY_B, 26))
        zlab = self.lab3("z", p(1.15, 0, 1), GREY_B, 28)
        zax = Line(p(1.08, 0, -1), p(1.08, 0, 1), color=GREY_B, stroke_width=3)
        prof = VGroup(*[path3([p(x, y + 0.2 * np.sin(PI * x) * np.exp(-PI * y * Hh / W), -1) for x in np.linspace(0, 1, 40)], PHI, 4)
                        for y in (0.0, 0.18, 0.36, 0.54)])
        e1 = E(r"e^{\pm i\alpha x}\,e^{\pm\alpha y}", 2.8, 2.3, 40, WHITE, 7)
        e2 = E(r"\sin(\alpha x)\,e^{-\alpha y},\qquad\alpha=\frac{n\pi}{a}", 2.8, 0.9, 36, GLD, 7)
        e3 = E(r"\Phi(x,y)=\sum_{n=1}^{\infty}A_n\,e^{-n\pi y/a}\sin(n\pi x/a)", 2.8, -0.7, 34, GRNc, 7.4)
        e4 = E(r"A_n=\frac{2}{a}\int_0^a\Phi(x,0)\sin(n\pi x/a)\,dx", 2.8, -2.4, 34, WHITE, 7.4)
        ill = note("first mode at several heights", -3.9, -3.65, PHI, 20)
        self.hud(h, e1, e2, e3, e4, ill)
        self.nar("Next, a two-dimensional problem, where nothing depends on z. That is often only an approximation, but a very good one for something like a long uniform transmission line. The basic solutions reduce to a product of an oscillating and an exponential factor. Here is the problem: a long slot with side walls at zero potential, and a bottom held at V. Far up the slot the potential must vanish. Zero potential at x equals zero selects a sine, and at x equals a it fixes alpha to n pi over a. Vanishing for large y keeps only the decaying exponential. That satisfies three of the four boundaries, and leaves coefficients A n. The bottom face sets them, by the Fourier rule.",
                 FadeIn(h),
                 [FadeIn(walls), FadeIn(bottom), FadeIn(zax), FadeIn(zlab)] + self.go(2.5, 66, -40),
                 FadeIn(e1),
                 [FadeOut(zax), FadeOut(zlab)] + self.go(3.0, 90, -90),
                 FadeIn(labs),
                 FadeIn(e2),
                 [Create(prof), FadeIn(ill)],
                 FadeIn(e3),
                 FadeIn(e4))

    def sc14_coeffs(self):
        h = ttl("The coefficients")
        e1 = E(r"A_n=\frac{2V}{a}\int_0^a\sin\frac{n\pi x}{a}\,dx=\frac{2V}{n\pi}\,(1-\cos n\pi)", 0, 2.2, 38, WHITE, 12)
        e2 = E(r"A_n=\frac{4V}{\pi n}\ \ (n\ \text{odd}),\qquad A_n=0\ \ (n\ \text{even})", 0, 0.7, 38, GLD, 12)
        e3 = E(r"\Phi(x,y)=\frac{4V}{\pi}\sum_{n\ \text{odd}}\frac1n\,e^{-n\pi y/a}\sin(n\pi x/a)", 0, -0.9, 40, GRNc, 12)
        g, c = plot(-5.0, -3.6, 10.0, 1.7, (1, 11), (0, 1.35), xt=[(1, "1"), (3, "3"), (5, "5"), (7, "7"), (9, "9")], xlab="n")
        bars0 = VGroup(*[Line(c(n, 0), c(n, 4 / (PI * n)), color=EC, stroke_width=10) for n in (1, 3, 5, 7, 9)])
        bars1 = VGroup(*[Line(c(n, 0), c(n, 4 / (PI * n) * np.exp(-n * PI * 0.3)), color=GLD, stroke_width=10) for n in (1, 3, 5, 7, 9)])
        yl = note("weights at y = 0", 4.0, -2.0, EC)
        yl2 = note("weights at y = 0.3a", 4.0, -2.0, GLD)
        self.nar("For a constant potential V on the bottom, the integral is elementary. It vanishes for even n, and gives four V over pi n for odd n. So the potential is a sum over odd modes only. At the bottom the weights fall slowly, like one over n, so many terms are needed there. Move up to y equals three tenths of a, and each mode is cut by its own exponential. Only the first one still matters much.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 [FadeIn(e3), Create(boxed(e3))],
                 [FadeIn(g), FadeIn(bars0), FadeIn(yl)],
                 [ReplacementTransform(bars0, bars1), ReplacementTransform(yl, yl2)],
                 still())

    def sc15_asymptotic(self):
        h = ttl("The first term takes over")
        g, c = plot(-6.2, -3.0, 6.6, 5.0, (0, 1), (0, 1.05), xt=[(0.5, "0.5"), (1, "1")], yt=[(0.2, "0.2"), (0.4, "0.4"), (0.6, "0.6"), (0.8, "0.8"), (1, "1")], xlab="x/a", ylab=r"\Phi/V")

        def first(x, y):
            return 4 / PI * np.exp(-PI * y) * np.sin(PI * x)

        ex1 = curve(c, lambda s: slab_exact(s, 0.1), 0, 1, EC, 5)
        fa1 = DashedVMobject(curve(c, lambda s: first(s, 0.1), 0, 1, GLD, 3), num_dashes=40)
        ex5 = curve(c, lambda s: slab_exact(s, 0.5), 0, 1, EC, 5)
        fa5 = DashedVMobject(curve(c, lambda s: first(s, 0.5), 0, 1, GLD, 3), num_dashes=40)
        l1 = lbl("y/a=0.1", c(0.5, 0.72), WHITE, 28)
        l5 = lbl("y/a=0.5", c(0.5, 0.36), WHITE, 28)
        e1 = E(r"\Phi\to\frac{4V}{\pi}\,e^{-\pi y/a}\sin\frac{\pi x}{a}", 3.8, 1.8, 34, GRNc, 5.8)
        t1 = note("solid: exact. dashed: first term only", 3.8, 0.4, GREY_B, 24, 5.6)
        t2 = note("x dependence far from the boundary is the same for any potential on the bottom, provided the first coefficient is not zero", 3.8, -1.5, GLD, 24, 5.6)
        self.nar("For y larger than about a over pi, the series is dominated by its first term. Here is the exact potential across the slot, at a height of one tenth of a. The dashed curve is the first term alone. So close to the bottom they differ noticeably. At half of a, the two curves almost coincide. This behaviour is general. Whatever potential sits on the bottom, the first coefficient changes, but the smooth sine shape emerges beyond a height of order a.",
                 [FadeIn(h), FadeIn(e1), FadeIn(g)],
                 [cont(Create(ex1), 3.0), FadeIn(l1)],
                 [Create(fa1), FadeIn(t1)],
                 still(),
                 [Create(ex5), Create(fa5), FadeIn(l5)],
                 still(),
                 FadeIn(t2))

    def sc16_sum(self):
        h = ttl("Summing the series")
        e1 = E(r"\sin\theta={\rm Im}\,e^{i\theta}:\qquad\Phi=\frac{4V}{\pi}\,{\rm Im}\sum_{n\ \text{odd}}\frac1n\,e^{(in\pi/a)(x+iy)}", 0, 2.4, 34, WHITE, 12)
        e2 = E(r"Z=e^{(i\pi/a)(x+iy)},\qquad\Phi=\frac{4V}{\pi}\,{\rm Im}\sum_{n\ \text{odd}}\frac{Z^n}{n}", 0, 0.95, 34, GLD, 12)
        e3 = E(r"\ln(1+Z)=Z-\tfrac12Z^2+\tfrac13Z^3-\tfrac14Z^4+\cdots", -0.0, -0.4, 34, WHITE, 12)
        e4 = E(r"\sum_{n\ \text{odd}}\frac{Z^n}{n}=\frac12\ln\frac{1+Z}{1-Z}", 0, -1.8, 36, WHITE, 12)
        e5 = E(r"\Phi(x,y)=\frac{2V}{\pi}\,{\rm Im}\left[\ln\frac{1+Z}{1-Z}\right]", 0, -3.2, 38, GRNc, 12)
        self.nar("This particular series can be summed exactly. Write each sine as the imaginary part of a complex exponential. The two exponentials then combine into a single power of one complex number, Z. So we need the sum of Z to the n over n, over odd n. Recall the series for the logarithm of one plus Z. Subtract the same series for minus Z, and the even powers cancel. Half the difference is exactly our sum. So the potential is the imaginary part of a single logarithm.",
                 [FadeIn(h)],
                 FadeIn(e1),
                 FadeIn(e2),
                 still(),
                 FadeIn(e3),
                 still(),
                 FadeIn(e4),
                 [FadeIn(e5), Create(boxed(e5))])

    def sc17_closed(self):
        h = ttl("The closed form")
        self.look(60, -65, (-4.4, -1.8), 1.2)
        e1 = E(r"\frac{1+Z}{1-Z}=\frac{(1+Z)(1-Z^*)}{|1-Z|^2}=\frac{1-|Z|^2+2i\,{\rm Im}\,Z}{|1-Z|^2}", 0, 2.4, 34, WHITE, 12)
        e2 = E(r"{\rm Im}\ln(\ldots)=\text{phase}=\tan^{-1}\frac{2\,{\rm Im}\,Z}{1-|Z|^2}", 0, 1.15, 34, GLD, 12)
        e3 = E(r"\Phi(x,y)=\frac{2V}{\pi}\tan^{-1}\left(\frac{\sin(\pi x/a)}{\sinh(\pi y/a)}\right)", 2.3, -0.35, 36, GRNc, 8.4)
        W, L, Z = 2.6, 3.2, 1.7

        def val(u, w):
            if u <= 1e-6 or u >= 1 - 1e-6:
                return 0.0
            return float(slab_exact(u, max(w, 1e-5)))

        def p(u, w, v=0.0):
            """u = x/a, w = y/a, height = potential"""
            return V3(W * (u - 0.5), L * (w / 1.1 - 0.5), Z * v)

        res = (16, 18)
        hs = surf(lambda u, w: p(u, w, val(u, w)), (0, 1), (0, 1.1), res=res)
        recolour(hs, val, (0, 1), (0, 1.1), res, lambda v: interpolate_color(ManimColor(BLUEc), ManimColor(GLD), float(np.clip(v * 1.4, 0, 1))), 0.55)
        base = VGroup(Line(p(0, 0), p(0, 1.1), color=GREY_B, stroke_width=6), Line(p(1, 0), p(1, 1.1), color=GREY_B, stroke_width=6),
                      Line(p(0, 0), p(1, 0), color=GLD, stroke_width=6))
        labs = VGroup(self.lab3("x", p(1.22, 0), GREY_B), self.lab3("y", p(-0.2, 1.05), GREY_B))
        eq = VGroup()
        for lv in (0.1, 0.2, 0.35, 0.5, 0.65, 0.8, 0.9):
            # on sin(pi x) = tan(pi V/2) sinh(pi y) the potential equals lv
            us = np.linspace(0, 1, 90)
            eq.add(path3([p(u, np.arcsinh(np.sin(PI * u) / np.tan(PI * lv / 2)) / PI, lv) for u in us
                          if np.arcsinh(np.sin(PI * u) / np.tan(PI * lv / 2)) / PI <= 1.1], WHITE, 2.5))
        c1 = E(r"x=0,a:\ \sin=0\Rightarrow\Phi=0", 2.3, -1.65, 30, WHITE, 8)
        c2 = E(r"y\to0:\ \tan^{-1}\infty=\pi/2\Rightarrow\Phi=V", 2.3, -2.5, 30, WHITE, 8)
        c3 = E(r"y\ \text{large}:\ \Phi\simeq\frac{4V}{\pi}e^{-\pi y/a}\sin\frac{\pi x}{a}", 2.3, -3.4, 30, WHITE, 8)
        t = note("height = Φ; analytic functions solve the 2D Laplace equation", -5.0, 0.3, GREY_B, 20, 3.6)
        self.hud(h, e1, e2, e3, c1, c2, c3, t)
        self.nar("To find the imaginary part of a logarithm, we need the phase of its argument. Multiply top and bottom by the conjugate of the denominator. The denominator is then real, so the phase comes from the numerator alone. Put back the form of Z, and take the angle between zero and pi over two. The infinite series has become one arctangent. Check the walls: the sine vanishes, so the potential is zero. On the bottom the argument is infinite, so the potential is V. And far up, it reduces to the first term. It is no accident that complex variables appeared: analytic functions automatically solve the two-dimensional Laplace equation.",
                 FadeIn(h),
                 FadeIn(e1),
                 still(),
                 FadeIn(e2),
                 [FadeIn(e3), FadeIn(base), FadeIn(labs), FadeIn(hs), Create(eq)],
                 [FadeIn(c1)] + self.go(2.5, 72, -30, 1.2),
                 [FadeIn(c2)] + self.go(2.5, 75, -80, 1.2),
                 [FadeIn(c3)] + self.go(2.5, 80, -8, 1.2),
                 [FadeIn(t)] + self.go(3.0, 60, -65, 1.2))

    # ----------------------------------------------------------------
    def _wedge(self, O, beta, R, lab=True):
        l1 = Line(O, O + R * P2(1, 0), color=GREY_B, stroke_width=7)
        l2 = Line(O, O + R * P2(np.cos(beta), np.sin(beta)), color=GREY_B, stroke_width=7)
        return VGroup(l1, l2)

    def sc18_corner(self):
        h = ttl("Corners and edges")
        self.look(66, -70, (-4.9, -1.5))
        beta = 1.15
        R, D_ = 3.0, 1.5

        def q(r, ang, z=0.0):
            return V3(r * np.cos(ang), r * np.sin(ang), z)

        planes = VGroup(*[quad(q(0, ang, -D_), q(R, ang, -D_), q(R, ang, D_), q(0, ang, D_), GREY_B, 0.3) for ang in (0, beta)])
        corner = Line(q(0, 0, -D_), q(0, 0, D_), color=GLD, stroke_width=7)
        P = q(2.4, 0.5)
        r = Line(q(0, 0), P, color=EC, stroke_width=4)
        dot = Dot(P, radius=0.08, color=EC)
        a1 = path3([q(1.0, t) for t in np.linspace(0, 0.5, 20)], WHITE, 4)
        a2 = path3([q(0.65, t) for t in np.linspace(0, beta, 30)], GLD, 4)
        rl = self.lab3(r"\rho", q(1.8, 0.66), EC)
        al = self.lab3(r"\phi", q(1.3, 0.22))
        bl = self.lab3(r"\beta", q(0.75, 0.9), GLD)
        vl = self.lab3(r"\Phi=V", q(2.0, -0.2), GLD, 30)
        vl2 = self.lab3(r"\Phi=V", q(R + 0.35, beta + 0.08), GLD, 30)
        e1 = E(r"\frac1\rho\frac{\partial}{\partial\rho}\left(\rho\frac{\partial\Phi}{\partial\rho}\right)+\frac{1}{\rho^2}\frac{\partial^2\Phi}{\partial\phi^2}=0", 2.8, 2.1, 32, WHITE, 7.4)
        e2 = E(r"\Phi(\rho,\phi)=R(\rho)\,\Psi(\phi)", 2.8, 0.7, 34, GLD, 7)
        e3 = E(r"\frac{\rho}{R}\frac{d}{d\rho}\left(\rho\frac{dR}{d\rho}\right)+\frac1\Psi\frac{d^2\Psi}{d\phi^2}=0", 2.8, -0.8, 32, WHITE, 7.4)
        e4 = E(r"\frac{\rho}{R}\frac{d}{d\rho}\left(\rho\frac{dR}{d\rho}\right)=\nu^2,\quad\frac1\Psi\frac{d^2\Psi}{d\phi^2}=-\nu^2", 2.8, -2.4, 32, GRNc, 7.4)
        self.hud(h, e1, e2, e3, e4)
        self.nar("Conductors often meet in sharp corners or edges, like the edges of our box, or the corners of our slot. Very close to such a line, how do the field and the charge behave? Model it by two conducting planes meeting at an angle beta, both at potential V. What happens far away is left open, since we only want the behaviour near the corner. The geometry calls for polar coordinates rho and phi. Here is the Laplace equation in those coordinates. Look for a product of a radial and an angular function. Multiply by rho squared, divide by that product, and the variables separate. Each part must be a constant, which we call nu squared, with opposite signs.",
                 FadeIn(h),
                 self.go(2.5, 66, -45),
                 [FadeIn(planes), FadeIn(corner), FadeIn(vl), FadeIn(vl2)],
                 self.go(2.5, 60, -80),
                 [Create(r), FadeIn(dot), FadeIn(rl), Create(a1), FadeIn(al), Create(a2), FadeIn(bl)] + self.go(2.5, 0, -90),
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4))

    def sc19_solutions(self):
        h = ttl("Radial and angular solutions")
        e1 = E(r"R=a\rho^{\nu}+b\rho^{-\nu},\qquad\Psi=A\cos\nu\phi+B\sin\nu\phi", 0, 2.45, 34, GRNc, 12)
        e2 = E(r"\nu=0:\qquad R=a_0+b_0\ln\rho,\qquad\Psi=A_0+B_0\phi", 0, 1.25, 34, WHITE, 12)
        t = note("full angle 0 to 2π, e.g. between two cylinders: single valued needs integer ν, and B₀ = 0", 0, 0.2, GLD, 23, 12)
        e3 = E(r"\Phi=a_0+b_0\ln\rho+\sum_{n=1}^{\infty}a_n\rho^n\sin(n\phi+\alpha_n)+\sum_{n=1}^{\infty}b_n\rho^{-n}\sin(n\phi+\beta_n)", 0, -1.0, 32, WHITE, 12.6)
        e4 = E(r"\text{origin inside, no charge: all }b_n=0,\ b_0=0", 0, -2.3, 34, EC, 12)
        e5 = E(r"\text{origin excluded: }\ b_0\ln\rho\ \leftrightarrow\ \text{line charge }\ \lambda=-2\pi\epsilon_0b_0", 0, -3.35, 34, BC, 12)
        self.nar("The radial solutions are powers of rho, and the angular ones are sines and cosines. When nu is zero we get a constant, a logarithm, and a term linear in phi. Take a small detour for the case where phi covers the whole circle. Then the potential must return to itself, so nu is a whole number, and the linear term is absent. This gives the general two-dimensional solution. If the region includes the origin and it holds no charge, only positive powers and a constant survive. If the origin is excluded, the other terms may appear. The logarithm is then the potential of a line charge on the axis.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 FadeIn(t),
                 still(),
                 FadeIn(e3),
                 FadeIn(e4),
                 still(),
                 FadeIn(e5))

    def sc20_wedge_series(self):
        h = ttl("Fitting the corner")
        e1 = E(r"0\le\phi\le\beta,\qquad\Phi=V\ \text{at}\ \phi=0\ \text{and}\ \phi=\beta", 0, 2.45, 34, WHITE, 12)
        e2 = E(r"b_0=B_0=0,\quad b=0\ \ (\text{finite at }\rho=0),\quad A=0\ \ (\Phi=V\text{ on }\phi=0)", 0, 1.3, 32, WHITE, 12)
        e3 = E(r"\sin\nu\beta=0\ \Rightarrow\ \nu=\frac{m\pi}{\beta},\quad m=1,2,\ldots", 0, 0.05, 36, GLD, 12)
        e4 = E(r"\Phi(\rho,\phi)=V+\sum_{m=1}^{\infty}a_m\,\rho^{m\pi/\beta}\sin(m\pi\phi/\beta)", 0, -1.3, 38, GRNc, 12)
        e5 = E(r"\rho\to0:\qquad\Phi\simeq V+a_1\,\rho^{\pi/\beta}\sin(\pi\phi/\beta)", 0, -2.65, 38, GRNc, 12)
        t = note("assumes the far-away conditions make a₁ nonzero; special symmetries are treated separately", 0, -3.45, GREY_B, 20, 16)
        self.nar("Back to the corner, where phi runs only from zero to beta. Both faces are at potential V for every rho. That removes the logarithm and the linear term, the negative powers, and the cosine. The sine must vanish again at phi equals beta, so nu is m pi over beta. The general solution is V plus a series of positive powers of rho. The coefficients depend on what is happening far away. But near the corner, the smallest power wins, so only the first term matters. We assume the far conditions do not happen to make its coefficient zero.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 still(),
                 [FadeIn(e5), Create(boxed(e5))],
                 FadeIn(t))

    def sc21_fields(self):
        h = ttl("Field and charge near the corner")
        e1 = E(r"E_\rho=-\frac{\partial\Phi}{\partial\rho}\simeq-\frac{\pi a_1}{\beta}\,\rho^{(\pi/\beta)-1}\sin(\pi\phi/\beta)", 0, 2.2, 38, WHITE, 12)
        e2 = E(r"E_\phi=-\frac1\rho\frac{\partial\Phi}{\partial\phi}\simeq-\frac{\pi a_1}{\beta}\,\rho^{(\pi/\beta)-1}\cos(\pi\phi/\beta)", 0, 0.7, 38, WHITE, 12)
        e3 = E(r"\sigma(\rho)=\epsilon_0E_\phi(\rho,0)\simeq-\frac{\epsilon_0\pi a_1}{\beta}\,\rho^{(\pi/\beta)-1}", 0, -1.0, 40, GRNc, 12)
        e4 = E(r"\text{same on }\phi=0\text{ and }\phi=\beta", 0, -2.3, 34, GLD, 12)
        e5 = E(r"\text{everything scales as }\ \rho^{(\pi/\beta)-1}", 0, -3.3, 38, WHITE, 12)
        self.nar("Differentiate to get the field. The radial component carries a sine, and the angular component a cosine. Both vary with the same power of rho. The surface charge density is epsilon zero times the normal field at a face. It is the same on both faces. So everything near the corner is governed by one exponent, pi over beta minus one.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 still(),
                 [FadeIn(e3), Create(boxed(e3))],
                 FadeIn(e4),
                 FadeIn(e5))

    def sc22_cases(self):
        h = ttl("Five openings")
        cases = [(PI / 4, r"\beta=\pi/4", r"\sigma\sim\rho^{3}"), (PI / 2, r"\beta=\pi/2", r"\sigma\sim\rho"), (PI, r"\beta=\pi", r"\sigma\sim\text{const}"),
                 (3 * PI / 2, r"\beta=3\pi/2", r"\sigma\sim\rho^{-1/3}"), (TAU, r"\beta=2\pi", r"\sigma\sim\rho^{-1/2}")]
        pics = []
        for i, (beta, bl, sl) in enumerate(cases):
            C = P2(-5.6 + 2.8 * i, 0.5)
            R = 1.25
            lines = VGroup()
            nu = PI / beta
            for lev in (0.08, 0.22, 0.42, 0.66):
                pts = []
                for t in np.linspace(0.012, 0.988, 160) * beta:
                    rr = (lev / np.sin(nu * t)) ** (1 / nu)
                    if rr <= 1.0:
                        pts.append(C + R * rr * P2(np.cos(t), np.sin(t)))
                if len(pts) > 2:
                    m = VMobject(color=PHI, stroke_width=2.5)
                    m.set_points_as_corners(pts)
                    lines.add(m)
            walls = self._wedge(C, beta if beta < TAU else 0.0, R)
            pics.append(VGroup(walls, lines, lbl(bl, P2(C[0], -1.45), GLD, 30), lbl(sl, P2(C[0], -2.3), WHITE, 34)))
        t = note("equipotentials of the leading term near the corner; the space between the planes is the angle β, measured anticlockwise", 0, 2.55, GREY_B, 21, 12)
        note2 = note("no charge in a deep corner; singular but integrable at a sharp edge", 0, -3.2, GRNc, 24, 11)
        om, bub = self.asker("Infinite charge density?", pose="surprised")
        self.nar("Here are five cases, with equipotentials of the leading term. A narrow opening of forty five degrees gives the third power of rho. A very deep corner collects essentially no charge. A right angle gives a charge density that rises linearly from zero. A flat surface gives a constant density, as it obviously should. Beyond that the corner becomes an edge. At three pi over two the density diverges as rho to the minus one third. For the edge of a thin sheet, beta is two pi, and it diverges like one over the square root of rho. Is an infinite density even allowed? It is, because this singularity is still integrable, so the charge near the edge is finite, although the field there is very strong.",
                 [FadeIn(h), FadeIn(t)],
                 FadeIn(pics[0]),
                 still(),
                 FadeIn(pics[1]),
                 FadeIn(pics[2]),
                 still(),
                 FadeIn(pics[3]),
                 FadeIn(pics[4]),
                 [FadeIn(om), FadeIn(bub)],
                 [FadeOut(om), FadeOut(bub), FadeIn(note2)])

    def sc23_edges(self):
        h = ttl("Why it matters")
        self.look(75, -60, (-4.6, 0.0))
        cc, s = V3(0, 0, 1.25), 0.8
        corners = [(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
        cube = VGroup(*[Line(cc + s * V3(*p), cc + s * V3(*q), color=GREY_B, stroke_width=3)
                        for i, p in enumerate(corners) for q in corners[i + 1:] if sum(x != y for x, y in zip(p, q)) == 1])
        faces = VGroup(*[quad(*[cc + s * V3(*p) for p in f], GREY_B, 0.18, 0) for f in (
            [(1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1)], [(-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1)],
            [(-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)])])
        ex, ey = s, -s
        edge = Line(cc + V3(ex, ey, -s), cc + V3(ex, ey, s), color=GLD, stroke_width=9)
        # leading-term equipotentials around the edge (opening 3 pi / 2 outside the cube)
        rings = VGroup()
        for lev in (0.35, 0.6):
            pts = []
            for t in np.linspace(0.04, 0.96, 70) * 1.5 * PI:
                rr = (lev / np.sin(t / 1.5)) ** 1.5
                if rr <= 1.0:
                    ang = PI + t        # measured from the face that runs from the edge towards -x
                    pts.append(cc + V3(ex + 0.9 * rr * np.cos(ang), ey + 0.9 * rr * np.sin(ang), 0))
            rings.add(path3(pts, PHI, 3))
        ground = quad((-1.3, -1.3, -3.0), (1.3, -1.3, -3.0), (1.3, 1.3, -3.0), (-1.3, 1.3, -3.0), GREY_B, 0.25)
        rod = VGroup(Line(V3(0, 0, -3.0), V3(0, 0, -1.85), color=GREY_B, stroke_width=8), Dot(V3(0, 0, -1.85), radius=0.06, color=GLD))
        cloud = VGroup(*[surf(lambda u, v, x=x, r=r: (x + r * np.sin(u) * np.cos(v), r * np.sin(u) * np.sin(v), -0.55 + 0.6 * r * np.cos(u)),
                              (0.001, PI - 0.001), (0, TAU), GREY_B, 0.45, (6, 10), 0.3) for x, r in [(-0.65, 0.45), (0.0, 0.6), (0.65, 0.45)]])
        bolt = path3([(0.05, 0, -0.95), (0.3, 0, -1.25), (-0.15, 0, -1.5), (0, 0, -1.85)], GLD, 6)
        t1 = note("3D: close to a sharp edge, away from corners, variation along the edge can be ignored", 2.2, 2.1, WHITE, 23, 8.0)
        t2 = note("time-varying fields too, at distances small compared with the wavelength", 2.2, 0.85, WHITE, 23, 8.0)
        t3 = E(r"\text{hole in a thin conducting sheet, microwaves: fields }\sim\rho^{-1/2}", 2.2, -0.3, 30, GLD, 8.4)
        t4 = E(r"\text{thin sheet, thickness }d,\ \text{rounded edge: }E\propto d^{-1/2}", 2.2, -1.4, 30, WHITE, 8.4)
        t5 = E(r"\text{air at NTP breaks down above about }2.5\times10^6\ \text{V/m}", 2.2, -2.3, 30, BC, 8.4)
        t6 = note("some electrodes and surroundings need fields up to 4 times larger before breakdown", 2.2, -3.25, GREY_B, 22, 8.0)
        self.hud(h, t1, t2, t3, t4, t5, t6)
        self.nar("These two-dimensional results apply to many three-dimensional situations. Close to a sharp edge, say of a cube away from its corners, the variation along the edge can be ignored. The coefficient may change along the edge, but the power of rho does not. The same is true for fields that change in time, as long as we stay within a small fraction of a wavelength. Microwaves passing through a hole in a thin sheet have fields that diverge at the rim, and exact solutions must respect this. The strong fields at sharp edges are why lightning rods work. A thin sheet of thickness d with a rounded edge has a field growing like one over the square root of d. In vacuum such enormous fields can exist, but air breaks down at a few million volts per metre. In a thunderstorm a grounded sharp edge, or better a point, breaks down first and starts the path of the discharge.",
                 [FadeIn(h), FadeIn(faces), FadeIn(cube)] + self.go(3.0, 70, -40),
                 [FadeIn(edge), Create(rings), FadeIn(t1)],
                 self.go(3.0, 35, -50),
                 [FadeIn(t2)] + self.go(2.5, 75, -60),
                 FadeIn(t3),
                 [FadeIn(ground), FadeIn(rod), FadeIn(cloud)],
                 FadeIn(t4),
                 [FadeIn(t5), FadeIn(t6)] + self.go(3.0, 72, -25),
                 Create(bolt))

    def sc24_recap(self):
        h = ttl("Part 1 in one screen")
        rows = VGroup(
            pill("orthonormal sets, coefficients, completeness, Fourier", EC, 10.0),
            pill("separate in x, y, z; a box is a double sine series", GLD, 10.0),
            pill("slot: first mode wins; the series sums to an arctangent", GRNc, 10.0),
            pill("near a corner the density goes as a power of ρ", REDc, 10.0),
        ).arrange(DOWN, buff=0.35).move_to(P2(0, -0.3))
        rows = with_icons(rows, ["sine", "eqs", "falloff", "spike"])
        self.nar("To recap: orthonormal and complete sets let us expand any reasonable function. Separating the Laplace equation in rectangular coordinates gives sines and hyperbolic sines. In a slot the first mode soon dominates, and here the whole series could be summed. Near corners and edges, polar coordinates give a simple power law. Next we separate in spherical coordinates, and meet the Legendre polynomials.",
                 FadeIn(h), FadeIn(rows[0]), FadeIn(rows[1]), FadeIn(rows[2]), FadeIn(rows[3]), still())

    def sc25_end(self):
        self.end_card("Topic 5, part 2", "Laplace equation in spherical coordinates")
