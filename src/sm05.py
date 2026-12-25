"""SM05: Random walks, Brownian motion, diffusion, Langevin and Fokker-Planck."""
from math import comb
from smhelp_K import *


class SM05(PH):
    def sc00_title(self):
        self.title_card("SM05", "Random walks, diffusion, Langevin and Fokker-Planck", course=COURSE)

    def sc01_plan(self):
        h = sec("Motion driven by chance")
        rng = np.random.RandomState(8)
        walk = np.cumsum(rng.randn(900, 2), axis=0)
        p = path(fit(walk, (-3.6, -0.1), 5.4, 4.8), EC, 2)
        start = Dot(p.get_start(), radius=0.1, color=GLD)
        rows = VGroup(*[pill(s, c, 5.8, 0.62, 21) for s, c in [
            ("random walks and universality", EC), ("the diffusion equation", GF), ("currents, drift, equilibrium", PHI),
            ("solving diffusion", RHO), ("equilibrium fluctuations", BC), ("Brownian motion and Langevin", EC),
            ("the Fokker-Planck equation", GF)]])
        for i, r in enumerate(rows):
            r.move_to(P2(3.4, 2.3 - 0.76 * i))
        self.nar("So far we have studied systems that sit in equilibrium. In this lecture things move. A grain of dust in water jitters without rest, and a drop of ink slowly spreads. Each individual step of such motion is unpredictable. Yet the collective behaviour obeys simple and exact laws. We begin with random walks, and discover that they look alike whatever their microscopic rules. From them we derive the diffusion equation, add external forces, and learn how to solve it. Finally we follow a single Brownian particle with the Langevin equation, and its probability distribution with the Fokker-Planck equation.",
                 FadeIn(h),
                 FadeIn(start),
                 cont(Create(p), 4.0),
                 still(),
                 FadeIn(rows[0]),
                 [FadeIn(rows[1]), FadeIn(rows[2]), FadeIn(rows[3])],
                 FadeIn(rows[4]),
                 [FadeIn(rows[5]), FadeIn(rows[6])])

    def sc10_coin(self):
        h = sec("The simplest walk: coin flips")
        rng = np.random.RandomState(5)
        ax = Ax(-6.4, -2.6, 5.6, 4.8, (0, 200), (-35, 35), "N", r"s_N", xt=(100, 200), yt=(-20, 20))
        walks = [np.concatenate([[0], np.cumsum(rng.choice([-1, 1], 200))]) for _ in range(5)]
        cols = [EC, GF, PHI, RHO, BC]
        w = [ax.line(range(201), v, c, 2.5) for v, c in zip(walks, cols)]
        up = ax.curve(lambda n: np.sqrt(n), WHITE, sw=3)
        dn = ax.curve(lambda n: -np.sqrt(n), WHITE, sw=3)
        a1 = R(r"s_N=\sum_{i=1}^{N}\ell_i,\qquad \ell_i=\pm1", 2.5)
        a2 = R(r"\langle s_N\rangle=0", 1.6)
        a3 = R(r"\langle s_N^2\rangle=\langle (s_{N-1}+\ell_N)^2\rangle", 0.6)
        a4 = R(r"=\langle s_{N-1}^2\rangle+2\langle s_{N-1}\ell_N\rangle+\langle\ell_N^2\rangle", -0.25)
        a5 = R(r"=\langle s_{N-1}^2\rangle+0+1", -1.1)
        a6 = R(r"\langle s_N^2\rangle=N\quad\Rightarrow\quad s_{\rm rms}=\sqrt N", -2.2, GLD, 36)
        lab = N("five simulated walks; white curves are plus and minus root N", (-3.6, -3.35), GREY_B, 20)
        self.nar("Flip a fair coin again and again. Score plus one for heads and minus one for tails, and call each score a step. The running total after N flips is the number of heads minus the number of tails. Plotted against N, the total wanders up and down like a path. Here are five such histories, simulated on a computer. Heads and tails are equally likely, so the average of the total is zero. But no single walk stays at zero. A better measure of distance is the average of the square. Write the new total as the old total plus the last step, and square it. The last step is independent of the history, so the cross term averages to zero. The square of the last step is always one. So the mean square grows by one with every flip, and after N flips it equals N. The typical distance is therefore the square root of N, shown by the white curves.",
                 FadeIn(h),
                 still(),
                 FadeIn(a1),
                 Create(ax.g),
                 [cont(LaggedStart(*[Create(x) for x in w], lag_ratio=0.15), 4.0), FadeIn(lab)],
                 FadeIn(a2),
                 still(),
                 still(),
                 [FadeIn(a3), FadeIn(a4)],
                 still(),
                 FadeIn(a5),
                 FadeIn(a6),
                 [Create(up), Create(dn)])

    def sc11_mean(self):
        h = sec("Root N: why averaging works")
        a1 = R(r"\ell_i:\ \ \text{mean }\bar\ell,\ \ \text{variance }\sigma^2", 2.5)
        a2 = R(r"\langle s_N\rangle=N\bar\ell", 1.6)
        a3 = R(r"\langle (s_N-N\bar\ell)^2\rangle=N\sigma^2", 0.7)
        a4 = R(r"\text{spread of the sum}=\sigma\sqrt N", -0.3, GLD)
        a5 = R(r"\text{spread of the average}=\frac{\sigma}{\sqrt N}", -1.4, GF)
        t = T("independent steps with the same distribution", -2.6)
        ax = Ax(-6.3, -2.4, 5.4, 4.4, (0, 100), (0, 100), "N", "", xt=(50, 100))
        mean = ax.curve(lambda n: n, EC)
        spread = ax.curve(lambda n: 5 * np.sqrt(n), GLD)
        l1 = N("mean grows like N", (-2.4, 2.45), EC, 21, 3.2)
        l2 = N("spread grows like root N", (-3.0, -1.7), GLD, 21, 3.4)
        ratio = N("ratio spread / mean falls like 1 over root N", (-3.6, -3.3), GREY_B, 20)
        self.nar("The same argument works for any independent steps. Let each step have the same mean and the same variance, sigma squared. The mean of the sum is then N times the mean step. Subtract that mean, and repeat the induction on what is left. The variance of the sum is N times sigma squared. So the spread of the sum grows like the square root of N. The mean grows much faster, in direct proportion to N. Divide the sum by N, and the spread of this average is sigma over the square root of N. This is why repeating a measurement a hundred times reduces its random error tenfold.",
                 [FadeIn(h), FadeIn(t)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(ax.g), Create(mean), FadeIn(l1)],
                 still(),
                 FadeIn(a3),
                 [FadeIn(a4), Create(spread), FadeIn(l2)],
                 ApplyMethod(mean.set_stroke, EC, 8),
                 [FadeIn(a5), FadeIn(ratio)],
                 Create(rect(t, GF)))

    def sc12_drunk(self):
        h = sec("The drunkard's walk in space")
        rng = np.random.RandomState(12)
        th = rng.uniform(0, TAU, 14)
        pts = np.vstack([[0, 0], np.cumsum(np.c_[np.cos(th), np.sin(th)], axis=0)])
        q = fit(pts, (-3.6, -0.2), 5.0, 4.4)
        steps = VGroup(*[arr(P2(*q[i]), P2(*q[i + 1]), EC, 4, 0.16) for i in range(14)])
        lamp = Dot(P2(*q[0]), radius=0.13, color=GLD)
        lt = N("lamp post", (q[0][0], q[0][1] - 0.4), GLD, 20, 2.0)
        end = Line(P2(*q[0]), P2(*q[-1]), color=BC, stroke_width=5)
        a1 = R(r"\mathbf{r}_N=\sum_{i=1}^{N}\boldsymbol\ell_i,\qquad |\boldsymbol\ell_i|=L", 2.5)
        a2 = R(r"\langle\boldsymbol\ell_i\cdot\boldsymbol\ell_j\rangle=0\quad (i\neq j)", 1.5)
        a3 = R(r"\langle r_N^2\rangle=\sum_i\sum_j\langle\boldsymbol\ell_i\cdot\boldsymbol\ell_j\rangle=NL^2", 0.4, GLD)
        a4 = R(r"r_{\rm rms}=L\sqrt N", -0.6, GLD, 38)
        a5 = R(r"\text{unequal steps: } \langle r_N^2\rangle=N\langle\ell^2\rangle", -1.7, GF)
        t = T("example: step 1 cm, 10 000 steps: path 100 m, but only 1 m away (typical)", -2.9)
        self.nar("Now let the steps point in space. A drunkard starts at a lamp post and takes steps of length L. Each step points in a completely random direction, forgetting all the earlier ones. Here are fourteen steps of one such walk. The position after N steps is the vector sum of the steps. Two different steps are uncorrelated, so the average of their dot product is zero. Now square the position. It is a double sum over pairs of steps. Only the N pairs of a step with itself survive, each giving L squared. So the root mean square distance is L times the square root of N. The same result holds in one, two or three dimensions. Steps of varying length are just as easy, provided they stay independent with no preferred direction. Simply replace L squared by the mean square length of a step. For example, ten thousand steps of one centimetre cover a hundred metres of path. Yet the walker typically ends only about one metre from the start.",
                 FadeIn(h),
                 [FadeIn(lamp), FadeIn(lt)],
                 still(),
                 cont(LaggedStart(*[Create(s) for s in steps], lag_ratio=0.3), 4.0),
                 [FadeIn(a1), Create(end)],
                 FadeIn(a2),
                 FadeIn(a3[0]),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 still(),
                 still(),
                 FadeIn(a5),
                 FadeIn(t),
                 ApplyMethod(end.set_stroke, GLD, 8))

    def sc13_scale(self):
        h = sec("Scale invariance")
        rng = np.random.RandomState(4)
        full = np.cumsum(rng.randn(16000, 2), axis=0)
        ps, boxes, labs = [], [], []
        for i, n in enumerate((16000, 4000, 1000)):
            cx = -4.5 + 4.5 * i
            ps.append(path(fit(full[:n], (cx, 0.5), 3.6, 3.4), (EC, GF, PHI)[i], 1.6))
            boxes.append(Square(side_length=4.0, color=GREY_D).move_to(P2(cx, 0.5)))
            labs.append(N("%d steps" % n, (cx, -1.85), GREY_B, 22, 3))
        t1 = N("each walk is the first quarter of the one to its left, enlarged", (0, -2.55), GREY_B, 22, 11)
        a1 = E(r"r_{\rm rms}\propto N^{1/2}:\qquad N\to N/4\ \ \Rightarrow\ \ r\to r/2", (0, -3.35), 34, GLD, 10)
        self.nar("Random walks have a striking property. Here is a long walk in the plane, sixteen thousand steps. Next to it is its first quarter, four thousand steps, enlarged to fill the same frame. And here is the first quarter of that, only a thousand steps, enlarged again. You could not tell which is the longest. Each is a different walk, but statistically they look the same. This is called scale invariance. The square root law tells us the enlargement factor. A quarter of the steps spans half the distance, so we magnify by two.",
                 FadeIn(h),
                 [FadeIn(boxes[0]), cont(Create(ps[0]), 4.0), FadeIn(labs[0])],
                 [FadeIn(boxes[1]), Create(ps[1]), FadeIn(labs[1]), FadeIn(t1)],
                 [FadeIn(boxes[2]), Create(ps[2]), FadeIn(labs[2])],
                 still(),
                 still(),
                 still(),
                 FadeIn(a1),
                 Create(rect(a1)))

    def sc14_universal(self):
        h = sec("Universality")
        rng = np.random.RandomState(9)
        M, n = 40000, 36
        s1 = rng.choice([-1.0, 1.0], (M, n)).sum(1) / np.sqrt(n)
        s2 = rng.uniform(-np.sqrt(3), np.sqrt(3), (M, n)).sum(1) / np.sqrt(n)
        s3 = (rng.exponential(1.0, (M, n)) - 1).sum(1) / np.sqrt(n)
        gs = VGroup()
        axs = []
        for i, (s, name, col) in enumerate([(s1, "coin: plus or minus 1", EC), (s2, "uniform step", GF), (s3, "lopsided step", PHI)]):
            ax = Ax(-6.6 + 4.55 * i, -1.6, 3.8, 3.2, (-3.6, 3.6), (0, 0.5), xt=(-2, 0, 2))
            if i == 0:
                edges = np.arange(-21, 22, 2) / 6.0
            else:
                edges = np.linspace(-3.6, 3.6, 25)
            hist, ed = np.histogram(s, bins=edges, density=True)
            mid = (ed[1:] + ed[:-1]) / 2
            keep = np.abs(mid) < 3.5
            bars = ax.bars(mid[keep], hist[keep], col, bw=0.9 * (ed[1] - ed[0]))
            g = ax.curve(lambda x: np.exp(-x * x / 2) / np.sqrt(2 * PI), WHITE, sw=3)
            lab = N(name, (-4.7 + 4.55 * i, 2.2), col, 22, 3.8)
            axs.append((ax, bars, g, lab))
        t = N("40 000 simulated walks of 36 steps, divided by root N times the step spread", (0, -2.55), GREY_B, 20, 13)
        a1 = E(r"P(s)\to\frac{1}{\sqrt{2\pi N\sigma^2}}\exp\left[-\frac{(s-N\bar\ell)^2}{2N\sigma^2}\right]", (0, -3.3), 34, GLD, 10)
        self.nar("The likeness goes further. Walks with completely different rules also end up looking alike. Here are three kinds of step. One is a coin, one is a number drawn evenly from an interval. The third is very lopsided, with many small steps back and a few long steps forward. We simulate forty thousand walks of each kind, thirty six steps long. In each case we subtract the mean, divide by the spread, and draw a histogram of end points. All three histograms sit close to the same bell curve, drawn in white. This is the central limit theorem from our first lecture. Only two numbers survive from the microscopic rule, the mean step and its variance. Physicists call this universality: large scale behaviour forgets the small scale details.",
                 FadeIn(h),
                 still(),
                 [Create(a[0].g) for a in axs],
                 [FadeIn(a[3]) for a in axs],
                 still(),
                 [FadeIn(t)] + [FadeIn(a[1]) for a in axs],
                 [Create(a[2]) for a in axs],
                 ApplyMethod(axs[2][1].set_color, BC),
                 FadeIn(a1),
                 Create(rect(a1)),
                 still())

    def sc15_polymer(self):
        h = sec("Polymers as random walks")
        rng = np.random.RandomState(21)
        th = np.cumsum(rng.randn(600) * 0.25)
        pts = np.vstack([[0, 0], np.cumsum(np.c_[np.cos(th), np.sin(th)], axis=0)])
        q = fit(pts, (-3.6, 0.1), 5.2, 4.2)
        chain = path(q, EC, 3)
        seg = path(q[::20], GLD, 3)
        ee = DashedLine(P2(*q[0]), P2(*q[-1]), color=BC, stroke_width=4)
        a1 = R(r"L_c=\text{contour length (along the chain)}", 2.5, fs=30)
        a2 = R(r"b=\text{length over which direction is forgotten}", 1.6, fs=30)
        a3 = R(r"N=L_c/b\ \ \text{independent segments}", 0.7)
        a4 = R(r"R_{\rm rms}=b\sqrt N=\sqrt{L_c\,b}", -0.4, GLD, 38)
        a5 = R(r"L_c=10\ \mu\mathrm{m},\ b=0.1\ \mu\mathrm{m}:\ N=100,\ R_{\rm rms}=1\ \mu\mathrm{m}", -1.6, GF, 30)
        t = T("illustrative numbers", -2.4)
        self.nar("A polymer is a long chain molecule, such as a plastic, a protein or DNA. In warm water the chain bends at random. Over a short distance it keeps its direction, like a stiff wire. Over a long distance it forgets where it was heading. So we cut the chain into segments of length b, each pointing independently. The contour length, measured along the chain, then contains L c over b segments. The chain is now a random walk, with steps along the molecule instead of steps in time. The distance between the two ends grows like the square root of the length. Take a chain ten micrometres long, with b equal to a tenth of a micrometre. It has a hundred segments, and its ends are typically just one micrometre apart.",
                 [FadeIn(h), Create(chain)],
                 still(),
                 still(),
                 still(),
                 [Create(seg), FadeIn(a2)],
                 [FadeIn(a1), FadeIn(a3)],
                 still(),
                 [Create(ee), FadeIn(a4)],
                 [FadeIn(a5), FadeIn(t)],
                 Create(rect(a4)))

    def sc16_saw(self):
        h = sec("Self-avoidance changes the exponent")

        def saw(n, seed):
            r = np.random.RandomState(seed)
            while True:
                p = [(0, 0)]
                seen = {(0, 0)}
                for _ in range(n):
                    x, y = p[-1]
                    opts = [c for c in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if c not in seen]
                    if not opts:
                        break
                    c = opts[r.randint(len(opts))]
                    p.append(c)
                    seen.add(c)
                if len(p) == n + 1:
                    return np.array(p, dtype=float)

        r = np.random.RandomState(2)
        mv = np.array([(1, 0), (-1, 0), (0, 1), (0, -1)])
        rw = np.vstack([[0, 0], np.cumsum(mv[r.randint(0, 4, 120)], axis=0)])
        p1 = path(fit(rw, (-4.6, 0.4), 3.6, 3.4), BC, 2.5)
        p2 = path(fit(saw(120, 3), (-0.4, 0.4), 3.6, 3.4), GF, 2.5)
        l1 = N("plain walk: crosses and retraces", (-4.6, -1.75), BC, 21, 3.8)
        l2 = N("growing walk that never revisits a site", (-0.4, -1.85), GF, 21, 3.6)
        a1 = E(r"R\propto N^{\nu}", (4.3, 2.1), 40, GLD, 4.6)
        a2 = E(r"\text{ideal walk: }\nu=\tfrac12", (4.3, 1.0), 32, BC, 4.6)
        a3 = E(r"\text{self-avoiding, 2D: }\nu=\tfrac34", (4.3, 0.0), 32, GF, 4.6)
        a4 = E(r"\text{self-avoiding, 3D: }\nu\approx0.588", (4.3, -1.0), 32, GF, 4.6)
        a5 = E(r"\text{above 4D: }\nu=\tfrac12", (4.3, -2.0), 32, WHITE, 4.6)
        t = N("pictures are for illustration; exponents are established results for self-avoiding chains", (0, -3.1), GREY_B, 20, 11)
        self.nar("A real chain has one more rule. Two pieces of the molecule cannot occupy the same place. A plain random walk crosses itself again and again, as on the left. A polymer must be a self-avoiding walk, like the one on the right. You might think this is a small local detail that universality would erase. It is not. Far separated parts of a long chain keep running into each other, so the constraint acts on every length scale. It pushes the chain outward and changes the power law. We write the size as N to the power nu. For the ideal walk nu is one half. In two dimensions self-avoidance raises it to three quarters, and in three dimensions to about zero point five eight eight. In more than four dimensions paths rarely meet, and one half returns. Such powers, shared by many different systems, are called critical exponents, and we will meet them again.",
                 [FadeIn(h), FadeIn(t)],
                 still(),
                 [cont(Create(p1), 3.5), FadeIn(l1)],
                 [cont(Create(p2), 3.5), FadeIn(l2)],
                 still(),
                 still(),
                 still(),
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(a4)],
                 FadeIn(a5),
                 Create(rect(a1)))

    def sc20_derive(self):
        h = sec("From many walks to one smooth equation")
        ax = Ax(-6.4, -2.2, 5.8, 4.0, (-4, 4), (0, 1.0), "x", r"\rho")
        rho = lambda x: 0.8 * np.exp(-x * x / 2.5)
        c = ax.curve(rho, EC)
        xp, x0 = -1.2, 0.6
        d1 = ax.dot(xp, rho(xp), GLD)
        d2 = ax.dot(x0, 0, BC)
        jump = CurvedArrow(ax.pt(xp, rho(xp)) + UP * 0.15, ax.pt(x0, rho(xp)) + UP * 0.15, angle=-1.4, color=GLD, stroke_width=4)
        jl = N("one step z", (-4.9, 1.75), GLD, 21, 2.6)
        a1 = R(r"x(t+\Delta t)=x(t)+\ell(t)", 2.6)
        a2 = R(r"\int\chi(z)\,dz=1,\ \ \int z\chi\,dz=0,\ \ \int z^2\chi\,dz=a^2", 1.75, fs=30)
        a3 = R(r"\rho(x,t+\Delta t)=\int\rho(x-z,t)\,\chi(z)\,dz", 0.8)
        a4 = R(r"\rho(x-z)\simeq\rho-z\,\partial_x\rho+\tfrac12z^2\,\partial_x^2\rho", -0.15)
        a5 = R(r"\rho(x,t+\Delta t)-\rho(x,t)\simeq\tfrac12a^2\,\partial_x^2\rho", -1.1)
        a6 = R(r"\frac{\partial\rho}{\partial t}=D\frac{\partial^2\rho}{\partial x^2},\qquad D=\frac{a^2}{2\,\Delta t}", -2.4, GLD, 38)
        self.nar("Since long walks forget their details, there should be one equation for all of them. Take a walker on a line. In each time step delta t it moves by a random amount l. Let chi of z be the probability density of a step of size z. It is normalized. Its mean is zero, and its variance is a squared. Let rho of x and t be the probability density of finding the walker at x. It also describes the density of many independent walkers. To be at x after the next step, the walker must have been at x minus z, and then stepped by z. We integrate over all step sizes. Now comes the key assumption: steps are small compared with the distances over which rho changes. So we expand rho in a Taylor series around x. Integrate term by term against chi. The first term gives rho back, the linear term vanishes, and the quadratic term gives half a squared times the curvature. Assume also that rho changes little in one step, so the left side is delta t times the time derivative. The result is the diffusion equation. The diffusion constant D is a squared over twice delta t, and has units of metre squared per second.",
                 FadeIn(h),
                 [Create(ax.g), Create(c)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 still(),
                 still(),
                 still(),
                 still(),
                 [FadeIn(d1), FadeIn(d2), Create(jump), FadeIn(jl), FadeIn(a3)],
                 still(),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 still(),
                 FadeIn(a6),
                 Create(rect(a6)))

    def sc21_meaning(self):
        h = sec("Curvature drives the change")
        ax = Ax(-6.4, -2.0, 6.0, 4.0, (-5, 5), (0, 1.0), "x", r"\rho")

        def bumps(t):
            def f(x):
                s1, s2 = 0.35 + 2 * t, 0.5 + 2 * t
                return 1.3 * (0.55 * np.exp(-(x + 1.8) ** 2 / (2 * s1)) / np.sqrt(s1) * np.sqrt(0.35) + 0.45 * np.exp(-(x - 1.7) ** 2 / (2 * s2)) / np.sqrt(s2) * np.sqrt(0.5))
            return f

        tr = ValueTracker(0.0)
        cur = always_redraw(lambda: ax.curve(bumps(tr.get_value()), EC))
        a1 = R(r"\partial_t\rho=D\,\partial_x^2\rho", 2.5, GLD, 38)
        a2 = R(r"\text{peak: }\partial_x^2\rho<0\ \Rightarrow\ \rho\ \text{falls}", 1.5, BC)
        a3 = R(r"\text{valley: }\partial_x^2\rho>0\ \Rightarrow\ \rho\ \text{rises}", 0.6, GF)
        a4 = R(r"\mathbf{r}\in d\ \text{dimensions:}\quad\partial_t\rho=D\nabla^2\rho", -0.5)
        a5 = R(r"D=\frac{a^2}{2d\,\Delta t}\quad (a^2=\text{mean square step length})", -1.6, fs=30)
        t = T("assumes uncorrelated steps with zero mean and finite variance", -2.8)
        self.nar("Read the diffusion equation in words. The rate of change of the density equals D times its curvature. At a peak the curve bends downward, so the curvature is negative and the density falls. In a valley the curvature is positive and the density rises. Watch two lumps of walkers evolve under this rule. The peaks sink, the sharp features disappear first, and the profile spreads out. In higher dimensions the second derivative becomes the Laplacian. Then a squared is the mean square length of the whole step. It is shared among d directions, so D is a squared over two d delta t. The assumptions were modest: independent steps, no preferred direction, and a finite variance. So perfume in still air, dye in a gel and electrons scattering in a metal can all obey this equation.",
                 [FadeIn(h), Create(ax.g), FadeIn(cur)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 cont(ApplyMethod(tr.set_value, 1.2), 5.0),
                 FadeIn(a4),
                 FadeIn(a5),
                 Create(rect(a5)),
                 FadeIn(t),
                 still())
        cur.clear_updaters()

    def sc22_moments(self):
        h = sec("Spreading, straight from the equation")
        a1 = E(r"\langle x^n\rangle=\int x^n\rho\,dx", (-3.4, 2.5), 34)
        a2 = E(r"\frac{d\langle x\rangle}{dt}=D\int x\,\rho''\,dx=-D\int\rho'\,dx=0", (-3.4, 1.3), 34)
        a3 = E(r"\frac{d\langle x^2\rangle}{dt}=D\int x^2\rho''\,dx", (-3.4, -0.1), 34)
        a4 = E(r"=-2D\int x\,\rho'\,dx=2D\int\rho\,dx=2D", (-3.4, -1.3), 34)
        a5 = E(r"\mathrm{Var}\,x(t)=\mathrm{Var}\,x(0)+2Dt", (-3.4, -2.7), 38, GLD)
        t1 = T("integrate by parts; the density and its slope vanish far away", 2.4)
        b1 = R(r"\langle x^2\rangle=2Dt\qquad(\text{start at }0,\ d=1)", 1.2)
        b2 = R(r"\langle r^2\rangle=2d\,Dt\qquad(d\ \text{dimensions})", 0.2, GF)
        b3 = R(r"\text{time to spread a distance }R:\ \ t\sim\frac{R^2}{2d\,D}", -1.0, GLD)
        b4 = T("twice as far takes four times as long", -2.4, WHITE, 24)
        self.nar("We can find how fast a cloud spreads without ever solving the equation. An average of x to the n is the integral of x to the n times rho. Differentiate the mean position in time, and use the diffusion equation. One integration by parts, with rho vanishing far away, shows that the mean does not move. Now do the same for x squared. Integrate by parts twice. What remains is twice D times the total probability, which is one. So the variance grows at the constant rate two D, whatever the starting shape. A cloud released at a point has mean square distance two D t. To travel a distance R therefore takes a time of order R squared over D. Going twice as far takes four times as long, so diffusion is fast over short distances and hopeless over long ones.",
                 [FadeIn(h), FadeIn(t1)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(b1),
                 FadeIn(b2),
                 FadeIn(b3),
                 FadeIn(b4))

    def sc23_heat(self):
        h = sec("The same equation carries heat")
        a1 = R(r"\mathbf{J}_q=-k_t\nabla T", 2.5)
        a2 = R(r"\rho_m c_p\,\partial_t T=-\nabla\cdot\mathbf{J}_q", 1.6)
        a3 = R(r"\partial_t T=D_{th}\nabla^2T,\qquad D_{th}=\frac{k_t}{\rho_m c_p}", 0.4, GLD)
        a4 = R(r"\text{copper: }D_{th}\approx1.2\times10^{-4}\ \mathrm{m^2/s}", -0.8, GF, 30)
        a5 = R(r"\text{water: }D_{th}\approx1.4\times10^{-7}\ \mathrm{m^2/s}", -1.6, EC, 30)
        t = T("symbols: thermal conductivity, mass density, heat capacity per kilogram", -2.8, GREY_B, 20)
        ax = Ax(-6.4, -0.3, 5.6, 2.2, (0, 1), (-1, 1))
        base = Line(ax.pt(0, 0), ax.pt(1, 0), color=GREY_D)
        tr = ValueTracker(0.0)
        cur = always_redraw(lambda: ax.curve(lambda x: 0.9 * np.sin(2 * PI * x) * np.exp(-tr.get_value()), BC))
        lab = N("a ripple of temperature keeps its shape and shrinks", (-3.6, -1.9), GREY_B, 20)
        b1 = E(r"T=T_0+A\sin qx\;e^{-D_{th}q^2t},\qquad q=2\pi/\lambda", (-3.6, -2.8), 30, WHITE, 6.2)
        self.nar("Diffusion is not only about particles. Heat flows from hot to cold at a rate proportional to the temperature gradient. The constant is the thermal conductivity k t. Energy is conserved, so the temperature of a small volume changes only when more heat enters than leaves. The energy needed per degree per unit volume is the mass density times the specific heat. Combine the two statements, and temperature obeys the diffusion equation. Its diffusivity is the conductivity divided by that heat capacity per volume. Copper is roughly eight hundred times quicker than water. A sinusoidal ripple of temperature is especially simple. Its curvature is minus q squared times itself, so it keeps its shape and decays exponentially. Halve the wavelength and the ripple dies four times faster.",
                 FadeIn(h),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 [FadeIn(t)],
                 FadeIn(a3),
                 Create(rect(a3)),
                 [FadeIn(a4), FadeIn(a5)],
                 [Create(base), FadeIn(cur), FadeIn(lab)],
                 [cont(ApplyMethod(tr.set_value, 2.0), 4.0), FadeIn(b1)],
                 still())
        cur.clear_updaters()

    def sc30_current(self):
        h = sec("Conservation and currents")
        cells = VGroup(*[Rectangle(width=1.5, height=2.8, color=GREY_B, stroke_width=2).move_to(P2(-5.4 + 1.5 * i, 0.0)) for i in range(3)])
        rng = np.random.RandomState(6)
        counts = (26, 14, 5)
        dots = VGroup(*[Dot(P2(-5.4 + 1.5 * i + rng.uniform(-0.62, 0.62), rng.uniform(-1.25, 1.25)), radius=0.055, color=EC) for i, c in enumerate(counts) for _ in range(c)])
        j1 = arr(P2(-5.15, 1.75), P2(-4.15, 1.75), GLD, 6)
        j2 = arr(P2(-3.65, 1.75), P2(-2.65, 1.75), GLD, 6)
        jl1 = N("J(x)", (-4.65, 2.15), GLD, 22, 2)
        jl2 = N("J(x + Δx)", (-3.15, 2.15), GLD, 22, 2)
        xl = N("x to x + Δx", (-3.9, -1.8), GREY_B, 20, 3)
        a1 = R(r"\frac{\partial}{\partial t}(\rho\,\Delta x)=J(x)-J(x+\Delta x)", 2.4)
        a2 = R(r"\frac{\partial\rho}{\partial t}=-\frac{\partial J}{\partial x}", 1.2, GLD, 38)
        a3 = R(r"J_{\rm diff}=-D\,\frac{\partial\rho}{\partial x}\quad(\text{Fick's law})", -0.1, GF)
        a4 = R(r"\partial_t\rho=-\partial_x(-D\,\partial_x\rho)=D\,\partial_x^2\rho", -1.4)
        t = T("J: amount crossing a point to the right per unit time", -2.7)
        self.nar("Walkers are never created or destroyed, and that alone says a lot. Look at a small slice of the line, between x and x plus delta x. The current J is the number crossing a point to the right per unit time. The content of the slice changes only by what flows in on the left minus what flows out on the right. Divide by the width, and take it to zero. The time derivative of the density is minus the space derivative of the current. This is the continuity equation, and it holds for any conserved quantity. Compare it with the diffusion equation. The diffusion current must be minus D times the density gradient, which is called Fick's law. It points from crowded regions toward empty ones. There are simply more walkers on the crowded side to wander across.",
                 [FadeIn(h), FadeIn(cells), FadeIn(dots)],
                 [ApplyMethod(cells[1].set_stroke, WHITE, 5), FadeIn(xl)],
                 [Create(j1), FadeIn(jl1), Create(j2), FadeIn(jl2), FadeIn(t)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 Create(rect(a2)),
                 still(),
                 [FadeIn(a3), FadeIn(a4)],
                 ApplyMethod(j1.set_color, GF),
                 still())

    def sc31_drift(self):
        h = sec("Adding an external force")
        ax = Ax(-6.4, -2.2, 6.0, 4.0, (-3, 9), (0, 1.0), "x", r"\rho")
        tr = ValueTracker(0.3)

        def g(t):
            return lambda x: np.exp(-(x - 1.3 * (t - 0.3)) ** 2 / (2 * t)) / np.sqrt(2 * PI * t) * 1.3

        cur = always_redraw(lambda: ax.curve(g(tr.get_value()), EC))
        a1 = R(r"x(t+\Delta t)=x(t)+F\gamma\,\Delta t+\ell(t)", 2.5)
        a2 = R(r"\gamma=\text{mobility}=\text{drift velocity per unit force}", 1.65, GREY_B, 28)
        a3 = R(r"J=\gamma F\rho-D\,\partial_x\rho", 0.65, GLD, 38)
        a4 = R(r"\partial_t\rho=-\gamma F\,\partial_x\rho+D\,\partial_x^2\rho", -0.35)
        a5 = R(r"\text{non-uniform force: }\partial_t\rho=-\partial_x(\gamma F\rho)+D\,\partial_x^2\rho", -1.35, WHITE, 30)
        a6 = R(r"\langle x\rangle=\gamma F t,\qquad \mathrm{Var}\,x=2Dt", -2.4, GF)
        self.nar("Now let an external force act, such as gravity or an electric field. Each step then carries a small systematic shift, on top of the random part. In a viscous medium a steady force gives a steady velocity. The ratio of velocity to force is the mobility gamma. So the current has two parts. The first is the drift, velocity times density. The second is the diffusion current we already know. Put this current into the continuity equation. For a uniform force we get a drift term and a diffusion term. If the force varies with position, keep it inside the derivative. Writing the current first guarantees that probability is conserved. Watch a pulse under a constant force. Its centre moves steadily, while its width grows just as before. The mean grows like t, and the spread like the square root of t.",
                 [FadeIn(h), Create(ax.g), FadeIn(cur)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 still(),
                 still(),
                 cont(ApplyMethod(tr.set_value, 4.5), 5.0),
                 still(),
                 FadeIn(a6))
        cur.clear_updaters()

    def sc32_einstein(self):
        h = sec("Equilibrium and the Einstein relation")
        rng = np.random.RandomState(14)
        boxm = Rectangle(width=3.0, height=4.6, color=GREY_B).move_to(P2(-5.0, -0.2))
        dots = VGroup(*[Dot(P2(-5.0 + rng.uniform(-1.4, 1.4), -2.45 - np.log(1 - rng.uniform() * (1 - np.exp(-4.4)))), radius=0.05, color=EC) for _ in range(220)])
        ax = Ax(-2.8, -2.4, 2.2, 4.0, (0, 1.1), (0, 4), r"\rho", "x")
        cur = VMobject(color=GLD, stroke_width=4).set_points_as_corners([ax.pt(np.exp(-z), z) for z in np.linspace(0, 4, 80)])
        a1 = R(r"\text{gravity: }F=-mg,\qquad\text{equilibrium: }J=0", 2.55, fs=30)
        a2 = R(r"0=-\gamma mg\,\rho-D\,\frac{d\rho}{dx}", 1.6)
        a3 = R(r"\rho(x)=\rho_0\,e^{-\gamma mg\,x/D}", 0.65)
        a4 = R(r"\text{canonical ensemble: }\rho(x)\propto e^{-mgx/kT}", -0.35, GF)
        a5 = R(r"D=\gamma\,kT", -1.45, GLD, 44)
        a6 = R(r"H=\frac{kT}{mg}\approx8.5\ \mathrm{km}\quad(\text{air, }290\ \mathrm{K})", -2.75, EC, 30)
        t = N("isothermal illustration", (-4.4, -3.2), GREY_B, 20, 3)
        self.nar("What happens to walkers in a box under gravity? They fall, and diffusion carries them back up. Eventually a steady equilibrium forms, with no current anywhere, because the floor blocks any flow. Set the current to zero. The downward drift then exactly balances the upward diffusion. This first order equation has an exponential solution. Now recall the canonical ensemble. The probability of being at height x is proportional to the Boltzmann factor of the potential energy. The two exponentials must be the same. Therefore D equals the mobility times k T. This is the Einstein relation. It links how a particle jiggles to how it responds to a push, because the same molecular collisions cause both. For air molecules the density falls by a factor e in about eight and a half kilometres.",
                 [FadeIn(h), Create(boxm), FadeIn(dots)],
                 still(),
                 [Create(ax.g), Create(cur), FadeIn(t)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 Create(rect(a5)),
                 still(),
                 FadeIn(a6))

    def sc33_balance(self):
        h = sec("Detailed balance and steady currents")
        sites = VGroup(*[Line(P2(-6.4 + 1.5 * i, 1.0 - 0.45 * i), P2(-5.6 + 1.5 * i, 1.0 - 0.45 * i), color=GREY_B, stroke_width=6) for i in range(4)])
        ball = Dot(P2(-4.5, 0.83), radius=0.17, color=GLD)
        f = CurvedArrow(P2(-4.35, 1.05), P2(-3.0, 0.6), angle=-1.6, color=GF, stroke_width=4)
        b = CurvedArrow(P2(-4.7, 0.95), P2(-5.95, 1.35), angle=1.6, color=BC, stroke_width=4)
        kf = E(r"k_+", (-3.0, 1.5), 32, GF, 1)
        kb = E(r"k_-", (-5.6, 2.1), 32, BC, 1)
        ring = Circle(radius=1.05, color=GREY_B, stroke_width=3).move_to(P2(-3.8, -2.15))
        arcs = VGroup(*[Arc(radius=1.3, start_angle=a, angle=-1.1, color=GLD, stroke_width=4, arc_center=P2(-3.8, -2.15)).add_tip(tip_length=0.16) for a in (2.4, 0.3, -1.8)])
        rl = N("ring", (-3.8, -2.15), GREY_B, 20, 1.5)
        a1 = R(r"\text{equilibrium: }P_i\,k_+=P_{i+1}\,k_-", 2.5)
        a2 = R(r"P_{i+1}/P_i=e^{-\Delta U/kT},\qquad \Delta U=-Fa", 1.55, fs=30)
        a3 = R(r"\frac{k_+}{k_-}=e^{Fa/kT}", 0.45, GLD, 40)
        a4 = R(r"\text{work }Fa=kT:\ \ k_+/k_-=e\approx2.7", -0.6, GF, 30)
        a5 = R(r"\text{ring, uniform }F:\ \rho=\text{const},\ \ J=\gamma F\rho\neq0", -1.7, fs=30)
        a6 = T("a potential U = -Fx is not single valued on a ring, so no Boltzmann equilibrium exists there", -2.85, GREY_B, 20)
        self.nar("The same physics appears for a particle hopping between discrete sites. Let it hop forward at rate k plus and backward at rate k minus. In equilibrium the forward and backward flows across every link cancel exactly. This condition is called detailed balance. The equilibrium probabilities are Boltzmann factors. A force F lowers the energy by F times a from each site to the next. So the two rates cannot be equal. Their ratio is the exponential of the work F a over k T. For example, if the work done in one hop equals k T, forward hops are about two point seven times more frequent. Molecular motors in our cells live by this rule, driven by a chemical fuel. Now bend the track into a ring, with the force pointing the same way all around. By symmetry the steady density is uniform, yet a current flows forever. There is no equilibrium state, only a steady state, and keeping it going costs energy.",
                 [FadeIn(h), FadeIn(sites), FadeIn(ball)],
                 [Create(f), Create(b), FadeIn(kf), FadeIn(kb)],
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 ApplyMethod(ball.shift, RIGHT * 1.5 + DOWN * 0.45),
                 [Create(ring), FadeIn(rl)],
                 [Create(arcs), FadeIn(a5)],
                 FadeIn(a6))

    def sc40_fourier(self):
        h = sec("Solving diffusion, way one: Fourier modes")
        L = 1.0
        ax = Ax(-6.4, -1.6, 5.8, 3.4, (0, 1), (-0.35, 1.45), "x", r"\rho")

        def f(t):
            def g(x):
                s = 0.5
                for n in range(1, 60, 2):
                    s = s + 2 / (PI * n) * np.sin(2 * PI * n * x) * np.exp(-(2 * PI * n) ** 2 * t)
                return s
            return g

        tr = ValueTracker(0.0001)
        cur = always_redraw(lambda: ax.curve(f(tr.get_value()), EC, n=300))
        a1 = R(r"\rho=\tilde\rho_k(t)\,e^{ikx}", 2.5)
        a2 = R(r"\frac{d\tilde\rho_k}{dt}=-Dk^2\tilde\rho_k", 1.5)
        a3 = R(r"\tilde\rho_k(t)=\tilde\rho_k(0)\,e^{-Dk^2t}", 0.45, GLD)
        a4 = R(r"\rho(x,t)=\frac1{2\pi}\int\tilde\rho_k(0)\,e^{ikx-Dk^2t}\,dk", -0.75)
        a5 = R(r"\tilde\rho_k(0)=\int\rho(x,0)\,e^{-ikx}\,dx", -1.95)
        t = T("short wavelengths (large k) die first", -2.95, WHITE)
        lab = N("square step profile under diffusion, computed from its Fourier series", (-3.5, -2.6), GREY_B, 20)
        self.nar("The diffusion equation is linear, so we can add solutions together. It also looks the same at every position. That makes plane waves the natural building blocks. Try a density equal to an amplitude times e to the i k x. Each space derivative brings down a factor i k. So the amplitude obeys a simple ordinary equation. It decays exponentially, at a rate D k squared. Any starting profile is a sum of such waves, found by a Fourier transform. Each wave then decays on its own, and at any later time we add them up again. Watch a sharp step evolve. The corners are made of short waves, so they vanish almost at once. The long wavelength part survives much longer, and the profile ends as a single gentle wave before flattening.",
                 [FadeIn(h), Create(ax.g), FadeIn(cur)],
                 still(),
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(a5)],
                 FadeIn(a4),
                 [FadeIn(lab), cont(ApplyMethod(tr.set_value, 0.002), 4.0)],
                 [FadeIn(t)],
                 cont(ApplyMethod(tr.set_value, 0.035), 5.0))
        cur.clear_updaters()

    def sc41_ring(self):
        h = sec("A periodic system and its time scale")
        ax = Ax(-6.4, -1.9, 5.8, 3.8, (-1, 1), (0, 5.0), "x/L", "", xt=(-1, -0.5, 0.5, 1))

        def f(t):
            def g(x):
                s = 1.0
                for n in range(1, 40):
                    s = s + 2 * np.cos(2 * PI * n * x) * np.exp(-4 * PI ** 2 * n * n * t)
                return s
            return g

        tr = ValueTracker(0.004)
        cur = always_redraw(lambda: ax.curve(f(tr.get_value()), EC, n=400))
        a1 = R(r"\rho(x+L)=\rho(x)\ \Rightarrow\ k_m=\frac{2\pi m}{L}", 2.5)
        a2 = R(r"\rho=\sum_m c_m\,e^{ik_mx}\,e^{-Dk_m^2t}", 1.35)
        a3 = R(r"c_m=\frac1L\int_0^L\rho(x,0)\,e^{-ik_mx}\,dx", 0.15)
        a4 = R(r"m=0:\ \ \text{uniform, never decays}", -0.95, GF, 30)
        a5 = R(r"\tau_{\rm slow}=\frac{1}{Dk_1^2}=\frac{L^2}{4\pi^2D}", -2.15, GLD, 38)
        lab = N("walkers released at x = 0, repeating with period L", (-3.5, -2.75), GREY_B, 20)
        self.nar("Suppose the system repeats with period L, like walkers on a ring. Then only waves that fit are allowed. Their wave numbers are two pi m over L, with m any integer. The integral becomes a sum, a Fourier series. Each coefficient is an average of the starting profile against that wave. The m equals zero term is the average density, and it never changes. Every other term decays, and the slowest is the longest wave, m equals one. Its lifetime, L squared over four pi squared D, sets the time to reach equilibrium. Watch walkers released at one point of the ring. At first each copy of the peak spreads as if it were alone. Then the copies overlap, and soon only the average and one gentle cosine remain.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 Create(rect(a4, GF)),
                 FadeIn(a5),
                 [FadeIn(cur), FadeIn(lab)],
                 cont(ApplyMethod(tr.set_value, 0.015), 4.0),
                 cont(ApplyMethod(tr.set_value, 0.07), 5.0))
        cur.clear_updaters()

    def sc42_green(self):
        h = sec("Solving diffusion, way two: the Green function")
        ax = Ax(-6.4, -2.0, 5.8, 4.0, (-6, 6), (0, 0.85), "x", "G")

        def G(t):
            return lambda x: np.exp(-x * x / (4 * t)) / np.sqrt(4 * PI * t)

        c = [ax.curve(G(t), col) for t, col in [(0.25, GLD), (1.0, GF), (4.0, EC)]]
        labs = VGroup(*[N(s, (-5.3, y), col, 21, 2.2) for s, col, y in [("Dt = 0.25", GLD, 1.8), ("Dt = 1", GF, 1.3), ("Dt = 4", EC, 0.8)]])
        a1 = R(r"\rho(x,0)=\delta(x)\ \Rightarrow\ \tilde\rho_k(0)=1", 2.55)
        a2 = R(r"G(x,t)=\frac1{2\pi}\int e^{ikx-Dk^2t}\,dk", 1.55)
        a3 = R(r"ikx-Dtk^2=-Dt\left(k-\frac{ix}{2Dt}\right)^{2}-\frac{x^2}{4Dt}", 0.4, fs=30)
        a4 = R(r"\int e^{-Dtq^2}\,dq=\sqrt{\pi/Dt}", -0.6)
        a5 = R(r"G(x,t)=\frac{1}{\sqrt{4\pi Dt}}\,e^{-x^2/4Dt}", -1.75, GLD, 38)
        a6 = R(r"\text{Gaussian, width }\sigma=\sqrt{2Dt}", -2.9, GF)
        self.nar("The second method starts all the walkers at one point. The initial density is then a Dirac delta function. Its Fourier transform equals one for every k. So every wave is present with equal weight, and each decays at its own rate. The solution is an integral over k. To do it, complete the square in the exponent. The shift of the variable leaves a plain Gaussian integral. Its value is the square root of pi over D t. Putting the pieces together gives a Gaussian in x. This special solution is called the Green function of the diffusion equation. Its standard deviation is the square root of two D t. That matches the random walk, since two D t equals N a squared after N steps.",
                 [FadeIn(h), Create(ax.g)],
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 [Create(c[0]), FadeIn(labs[0])],
                 [Create(c[1]), FadeIn(labs[1]), Create(c[2]), FadeIn(labs[2])],
                 FadeIn(a6),
                 Create(rect(a6, GF)))

    def sc43_general(self):
        h = sec("Any initial condition, and walls")
        ax = Ax(-6.4, 0.2, 5.8, 1.8, (-5, 5), (0, 1.0), "x", "")
        ys = [-2.0, -1.2, -0.4, 0.6]
        ws = [0.35, 0.8, 0.95, 0.5]
        spikes = VGroup(*[Line(ax.pt(y, 0), ax.pt(y, w), color=GLD, stroke_width=5) for y, w in zip(ys, ws)])
        G = lambda x, t: np.exp(-x * x / (4 * t)) / np.sqrt(4 * PI * t)
        parts = VGroup(*[ax.curve(lambda x, y=y, w=w: 0.8 * w * G(x - y, 0.4), GREY_B, sw=2) for y, w in zip(ys, ws)])
        tot = ax.curve(lambda x: 0.8 * sum(w * G(x - y, 0.4) for y, w in zip(ys, ws)), EC)
        ax2 = Ax(-6.4, -2.9, 5.8, 1.9, (-3, 5), (0, 1.0), "x", "")
        wall = Line(ax2.pt(0, 0), ax2.pt(0, 1.05), color=WHITE, stroke_width=8)
        real = ax2.curve(lambda x: 1.3 * (G(x - 1.2, 0.5) + G(x + 1.2, 0.5)), EC, a=0)
        ghost = DashedVMobject(ax2.curve(lambda x: 1.3 * G(x + 1.2, 0.5), BC, a=-3, b=0), num_dashes=30)
        a1 = R(r"\rho(x,0)=\int\rho(y,0)\,\delta(x-y)\,dy", 2.5)
        a2 = R(r"\rho(x,t)=\int\rho(y,0)\,G(x-y,t)\,dy", 1.4, GLD)
        a3 = R(r"\text{reflecting wall at }0:\ \ \partial_x\rho=0", 0.1)
        a4 = R(r"\rho=G(x-y,t)+G(x+y,t),\qquad x>0", -1.0, GF)
        a5 = R(r"\text{period }L:\ \ \rho=\sum_n G(x-nL,t)", -2.2, fs=32)
        t = T("image sources: a mirror for a wall, copies for a ring", -3.2, GREY_B, 20)
        self.nar("Any starting density can be viewed as many point sources side by side. Each source spreads into its own Gaussian, without noticing the others. Because the equation is linear, we simply add these Gaussians. So the density later is the starting density blurred by the Green function. The blurring width is the square root of two D t. Boundaries are handled by a neat trick. A reflecting wall lets no current through, so the slope of the density must vanish there. Place an identical imaginary source at the mirror point behind the wall. By symmetry the sum has zero slope at the wall, and it solves the equation in the real region. On a ring we likewise add a copy of the source in every period. This sum converges quickly at short times, while the Fourier series converges quickly at long times.",
                 [FadeIn(h), Create(ax.g), Create(spikes), FadeIn(a1)],
                 Create(parts),
                 Create(tot),
                 FadeIn(a2),
                 Create(rect(a2)),
                 [Create(ax2.g), Create(wall), FadeIn(t)],
                 FadeIn(a3),
                 Create(ghost),
                 [Create(real), FadeIn(a4)],
                 FadeIn(a5),
                 still())

    def sc50_fluct(self):
        h = sec("How large are equilibrium fluctuations?")
        outer = Rectangle(width=5.6, height=4.2, color=GREY_B).move_to(P2(-3.8, -0.1))
        inner = RoundedRectangle(width=2.0, height=1.6, corner_radius=0.3, color=GLD, stroke_width=4).set_fill(GLD, 0.1).move_to(P2(-3.8, -0.2))
        l1 = N("reservoir at T and P", (-3.8, 1.55), GREY_B, 22, 4)
        l2 = N("small part", (-3.8, -0.2), GLD, 22, 1.8)
        ar = VGroup(arr(P2(-5.6, -0.2), P2(-4.7, -0.2), BC, 5), arr(P2(-2.9, -0.2), P2(-2.0, -0.2), BC, 5))
        al = N("energy and volume are exchanged", (-3.8, -1.7), BC, 20, 5)
        a1 = R(r"p\propto\Omega_{\rm total}=e^{S_{\rm total}/k}\ \Rightarrow\ p\propto e^{\Delta S_{\rm total}/k}", 2.55, fs=30)
        a2 = R(r"\Delta S_{\rm total}=\Delta S-\frac{\Delta E+P\,\Delta V}{T}", 1.5)
        a3 = R(r"p\propto\exp\left[-\frac{\Delta E-T\Delta S+P\Delta V}{kT}\right]", 0.35, GLD)
        a4 = R(r"W_{\min}=\Delta E-T\Delta S+P\,\Delta V", -0.75, GF)
        a5 = R(r"p\propto e^{-W_{\min}/kT}", -1.75, GLD, 40)
        a6 = T("Delta: change of the small part from its equilibrium value", -2.8)
        self.nar("A small part of a large system keeps exchanging energy and volume with its surroundings. How likely is a given departure from the average? In an isolated system every microstate is equally likely. So the probability of a fluctuation is proportional to the number of microstates that show it. By Boltzmann's formula, that is the exponential of the total entropy change over k. The total change has two parts, the small part and the reservoir. The reservoir is so large that its temperature and pressure stay fixed. It loses the energy and volume that the small part gains. So its entropy change is minus delta E plus P delta V, all over T. The result involves only properties of the small part. The combination in the numerator has a simple meaning. It is the minimum work needed to produce that fluctuation by slow, reversible means.",
                 [FadeIn(h), Create(outer), FadeIn(l1)],
                 [Create(inner), FadeIn(l2), Create(ar), FadeIn(al)],
                 still(),
                 still(),
                 FadeIn(a1),
                 FadeIn(a6),
                 still(),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(a4)],
                 [FadeIn(a5), Create(rect(a5))])

    def sc51_gauss(self):
        h = sec("Small fluctuations are Gaussian")
        ax = Ax(-6.2, -2.0, 5.2, 3.8, (-3, 3), (0, 4.5), "x", "")
        W = ax.curve(lambda x: 0.5 * x * x, GF, a=-3, b=3)
        P = ax.curve(lambda x: 3.0 * np.exp(-x * x / 2), GLD)
        lw = N("minimum work W(x)", (-5.1, 2.35), GF, 21, 3)
        lp = N("probability p(x)", (-2.2, 2.35), GLD, 21, 3)
        a1 = R(r"W_{\min}(x)\simeq\tfrac12\kappa\,x^2", 2.5)
        a2 = R(r"p(x)\propto e^{-\kappa x^2/2kT}", 1.55)
        a3 = R(r"\langle x^2\rangle=\frac{kT}{\kappa}", 0.45, GLD, 40)
        a4 = R(r"p\propto\exp\left[-\frac{\Delta T\,\Delta S-\Delta P\,\Delta V}{2kT}\right]", -0.8)
        a5 = R(r"=\exp\left[-\frac{C_V(\Delta T)^2}{2kT^2}-\frac{(\Delta V)^2}{2kT\,V\kappa_T}\right]", -2.1, fs=32)
        t = T("heat capacity at constant volume; compressibility = -(1/V) dV/dP at fixed T", -3.15, GREY_B, 20)
        self.nar("Call the fluctuating quantity x, measured from its equilibrium value. The work needed is smallest at equilibrium, where x is zero. So it starts quadratically, with some stiffness kappa. The probability is then a Gaussian. Its variance is k T divided by the stiffness. A soft direction fluctuates a lot, and a stiff one very little. Now apply this to a fluid. Expand the energy to second order in the changes of entropy and volume. The linear terms cancel against T delta S and P delta V. What is left is a compact form, delta T delta S minus delta P delta V, over two k T. Choose temperature and volume as independent variables. The cross terms cancel, and the exponent splits into two separate squares. Here C V is the heat capacity, and kappa T is the isothermal compressibility. So temperature and volume fluctuate as independent Gaussian variables.",
                 [FadeIn(h), Create(ax.g)],
                 [Create(W), FadeIn(lw)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(P), FadeIn(lp)],
                 FadeIn(a3),
                 Create(rect(a3)),
                 still(),
                 still(),
                 still(),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 FadeIn(t),
                 still())

    def sc52_numbers(self):
        h = sec("The size of thermodynamic fluctuations")
        a1 = R(r"\langle(\Delta T)^2\rangle=\frac{kT^2}{C_V}", 2.4, GLD)
        a2 = R(r"\langle(\Delta V)^2\rangle=kT\,V\kappa_T", 1.2, GLD)
        a3 = R(r"\frac{\langle(\Delta N)^2\rangle}{N^2}=\frac{kT\,\kappa_T}{V}", 0.0, GF)
        a4 = R(r"\text{ideal gas: }\kappa_T=1/P\ \Rightarrow\ \frac{\Delta N_{\rm rms}}{N}=\frac1{\sqrt N}", -1.3, fs=30)
        t = T("relative fluctuations shrink as 1 over root of system size", -2.5, WHITE)
        sq = VGroup(Square(1.6, color=EC).set_fill(EC, 0.15).move_to(P2(-4.8, 1.2)))
        b0 = N("a cube of side 1 micrometre at 300 K", (-3.6, 2.6), GREY_B, 21)
        b1 = N("air: 24 million molecules, density wobbles by 0.02 percent", (-3.6, -0.6), EC, 22)
        b2 = N("water: temperature wobbles by about 0.5 millikelvin", (-3.6, -1.8), BC, 22)
        b3 = N("near a critical point the compressibility diverges, and fluctuations become huge", (-3.6, -3.1), GLD, 21)
        rng = np.random.RandomState(1)
        dots = VGroup(*[Dot(P2(-4.8 + rng.uniform(-0.75, 0.75), 1.2 + rng.uniform(-0.75, 0.75)), radius=0.04, color=WHITE) for _ in range(60)])
        self.nar("Reading off the variances gives two key results. The mean square temperature fluctuation is k T squared over the heat capacity. The mean square volume fluctuation is k T times V times the compressibility. For a fixed volume, the same physics gives the fluctuation of the number of particles. For an ideal gas the relative fluctuation is one over the square root of N. Picture a cube one micrometre on a side. In air it holds about twenty four million molecules, and their number wobbles by about two parts in ten thousand. In water, its temperature wobbles by about half a millikelvin. Near a critical point the compressibility diverges, and these estimates break into large visible fluctuations.",
                 [FadeIn(h), FadeIn(b0), FadeIn(sq), FadeIn(dots)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(b1),
                 FadeIn(b2),
                 FadeIn(t),
                 FadeIn(b3))

    def sc53_bridge(self):
        h = sec("A walk pinned at both ends")
        rng = np.random.RandomState(17)
        l, n = 1.0, 200
        ax = Ax(-6.4, -2.0, 5.8, 3.8, (0, 1), (-1.3, 1.3), "x/l", "")
        base = Line(ax.pt(0, 0), ax.pt(1, 0), color=GREY_D, stroke_width=3)
        xs = np.linspace(0, 1, n + 1)
        br = []
        for i in range(6):
            w = np.concatenate([[0], np.cumsum(rng.randn(n))]) / np.sqrt(n)
            br.append(ax.line(xs, w - xs * w[-1], (EC, GF, PHI, RHO, BC, WHITE)[i], 2.2))
            if i == 0:
                free = ax.line(xs, w, EC, 2.2)
                chord = DashedLine(ax.pt(0, 0), ax.pt(1, w[-1]), color=WHITE, stroke_width=3)
        up = ax.curve(lambda x: np.sqrt(max(x * (1 - x), 0)), GLD, sw=5)
        dn = ax.curve(lambda x: -np.sqrt(max(x * (1 - x), 0)), GLD, sw=5)
        pins = VGroup(ax.dot(0, 0, GLD, 0.12), ax.dot(1, 0, GLD, 0.12))
        a1 = R(r"\text{free walk: }\mathrm{Var}\,y(x)=c\,x", 2.4)
        a2 = R(r"\text{condition on }y(l)=0", 1.4)
        a3 = R(r"b(x)=y(x)-\frac{x}{l}\,y(l)", 0.4)
        a4 = R(r"\mathrm{Var}\,b=cx-2\frac{x}{l}cx+\frac{x^2}{l^2}cl", -0.7)
        a5 = R(r"\mathrm{Var}\,b(x)=c\,\frac{x\,(l-x)}{l}", -1.9, GLD, 38)
        t = T("largest in the middle, zero at the ends", -3.0)
        self.nar("Here is a useful variant of the random walk. Read x as position along a line, and y as a sideways displacement. A free walk starting at zero has a variance proportional to x, with some constant c. Now pin it at both ends, so that y is also zero at x equals l. For Gaussian steps there is a neat construction. Take a free walk and subtract a straight line that brings its end back to zero. The result is statistically independent of where the free walk ended. So it has exactly the statistics of the pinned walk. Its variance follows from the three terms of the square. It simplifies to c times x times l minus x over l. The gold curves show the root of this, widest at the middle and vanishing at both ends.",
                 [FadeIn(h), Create(ax.g), Create(base)],
                 still(),
                 [FadeIn(a1), Create(free)],
                 [FadeIn(a2), FadeIn(pins)],
                 Create(chord),
                 [FadeIn(a3), Transform(free, br[0]), FadeOut(chord)],
                 still(),
                 cont(LaggedStart(*[Create(b) for b in br[1:]], lag_ratio=0.2), 4.0),
                 FadeIn(a4),
                 FadeIn(a5),
                 [Create(up), Create(dn), FadeIn(t)])

    def sc60_brown(self):
        h = sec("Brownian motion: Einstein and Smoluchowski")
        rng = np.random.RandomState(31)
        w = np.cumsum(rng.randn(60, 2), axis=0)
        q = fit(w, (-3.6, -0.1), 5.0, 4.4)
        p = path(q, EC, 2.5)
        dots = VGroup(*[Dot(P2(*v), radius=0.05, color=WHITE) for v in q])
        grain = Dot(P2(*q[0]), radius=0.2, color=GLD)
        a1 = R(r"\text{jumps of }\pm l\ \text{every }\tau^*,\qquad n=t/\tau^*", 2.5, fs=32)
        a2 = R(r"x=ml,\quad m=\text{right jumps}-\text{left jumps}", 1.6, fs=32)
        a3 = R(r"p_n(m)=\frac{n!}{\left(\frac{n+m}{2}\right)!\left(\frac{n-m}{2}\right)!}\,\frac1{2^n}", 0.35)
        a4 = R(r"p_n(m)=\tfrac12p_{n-1}(m-1)+\tfrac12p_{n-1}(m+1)", -0.9, GF, 32)
        a5 = R(r"\langle m\rangle=0,\qquad\langle m^2\rangle=n", -1.9)
        a6 = R(r"\langle x^2\rangle=\frac{l^2}{\tau^*}\,t", -2.9, GLD, 36)
        self.nar("In the eighteen twenties the botanist Robert Brown saw tiny particles from pollen grains dancing in water. The motion never stopped, and it was not caused by currents or by life. It comes from the ceaseless, uneven bombardment by water molecules. In nineteen oh five Einstein treated it as a random walk, and Smoluchowski reached the same results soon after. Here is a simulated path, sampled at equal time intervals. Model it in one dimension by jumps of length l to the right or left, one every time tau star. If the particle has made m more jumps to the right than to the left, it sits at m l. The number of such histories is a binomial coefficient, out of two to the n equally likely ones. Smoluchowski instead built the probability step by step. To arrive at m, the particle was at m minus one or m plus one a step earlier. Its mean is zero, and its mean square is n. So the mean square displacement grows linearly with time.",
                 FadeIn(h),
                 FadeIn(grain),
                 still(),
                 still(),
                 [FadeOut(grain), FadeIn(dots), cont(Create(p), 4.0)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 [FadeIn(a6), Create(rect(a6))])

    def sc61_gauss(self):
        h = sec("The continuum limit and a measurable D")
        ax = Ax(-6.4, -2.2, 5.8, 4.0, (-21, 21), (0, 0.085), "m", "p")
        n = 100
        ms = np.arange(-20, 21, 2)
        bars = ax.bars(ms, [comb(n, (n + m) // 2) / 2 ** n for m in ms], EC, bw=1.6)
        g = ax.curve(lambda m: 2 * np.exp(-m * m / (2 * n)) / np.sqrt(2 * PI * n), GLD)
        lab = N("n = 100: binomial bars and Gaussian curve", (-3.5, -3.0), GREY_B, 20)
        a1 = R(r"p_n(m)\simeq\frac{2}{\sqrt{2\pi n}}\,e^{-m^2/2n}\quad(m\ll n)", 2.5, fs=32)
        a2 = R(r"p(x,t)=\frac{1}{\sqrt{4\pi Dt}}\,e^{-x^2/4Dt},\qquad D=\frac{l^2}{2\tau^*}", 1.3, GLD, 32)
        a3 = R(r"\partial_t n=D\nabla^2n\quad(\text{many particles})", 0.15)
        a4 = R(r"3\text{D, released at a point: }n=\frac{N\,e^{-r^2/4Dt}}{(4\pi Dt)^{3/2}}", -1.1, fs=30)
        a5 = R(r"\langle r^2\rangle=6Dt", -2.3, GF, 40)
        t = T("measure the mean square displacement, divide by 6t, get D", -3.2)
        self.nar("For many jumps we can use Stirling's formula on the factorials. The binomial becomes a Gaussian in m. The factor of two appears because m changes in steps of two. Here the bars are the exact result for a hundred jumps, and the curve is the Gaussian. In terms of x and t this is exactly the Green function of diffusion. Its diffusion constant is l squared over two tau star. For a cloud of many particles, the same Gaussian is a number density. It obeys the diffusion equation, which also follows from Fick's law and continuity. In three dimensions each coordinate diffuses independently, and the product is a spherical Gaussian. The mean square distance from the start is six D t. This gives an experiment: track a grain, average its squared displacement, and read off D.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(a1),
                 still(),
                 [FadeIn(bars), Create(g), FadeIn(lab)],
                 FadeIn(a2),
                 still(),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(t))

    def sc62_langevin(self):
        h = sec("Langevin: Newton's law with a random force")
        rng = np.random.RandomState(2)
        big = Circle(radius=0.75, color=GLD, stroke_width=4).set_fill(GLD, 0.25).move_to(P2(-3.8, 0.3))
        mol, kicks = VGroup(), VGroup()
        for i in range(70):
            while True:
                p = P2(-3.8 + rng.uniform(-2.6, 2.6), 0.3 + rng.uniform(-2.1, 2.1))
                if np.linalg.norm(p - big.get_center()) > 1.0 and not (abs(p[1] - 0.3) < 0.35 and abs(abs(p[0] + 3.8) - 2.1) < 0.75):
                    break
            mol.add(Dot(p, radius=0.06, color=EC))
        for a in (0.2, 1.3, 2.9, 3.8, 5.3):
            u = np.array([np.cos(a), np.sin(a), 0])
            kicks.add(arr(big.get_center() + u * 1.45, big.get_center() + u * 0.82, BC, 5, 0.16))
        vel = arr(big.get_center(), big.get_center() + RIGHT * 1.5, GF, 7)
        drag = arr(big.get_center(), big.get_center() + LEFT * 1.5, PHI, 7)
        vl = N("velocity", (-1.65, 0.3), GF, 21, 1.8)
        dl = N("drag", (-5.8, 0.3), PHI, 21, 1.4)
        a1 = R(r"M\frac{d\mathbf{v}}{dt}=\mathbf{F}_{\rm total}", 2.5)
        a2 = R(r"M\frac{d\mathbf{v}}{dt}=-\frac{\mathbf{v}}{B}+\mathbf{F}(t),\qquad\langle\mathbf{F}\rangle=0", 1.4, GLD, 32)
        a3 = R(r"B=\text{mobility};\ \text{sphere, radius }a:\ B=\frac{1}{6\pi\eta a}", 0.3, fs=30)
        a4 = R(r"\langle\mathbf{v}(t)\rangle=\mathbf{v}(0)\,e^{-t/\tau},\qquad\tau=MB", -0.8)
        a5 = R(r"a=0.5\ \mu\mathrm{m\ in\ water:}\ \ \tau\approx6.5\times10^{-8}\ \mathrm{s}", -1.9, GF, 30)
        t = T("sphere of density 1000 kg per cubic metre in water, viscosity 0.85 mPa s, T = 300 K", -2.9, GREY_B, 20)
        self.nar("Langevin proposed a more direct description, following one particle with Newton's law. The force comes from the surrounding molecules. He split it into two parts. The first is the average part, a viscous drag opposing the velocity. We write it as minus v over B, where B is the mobility. For a sphere Stokes' law gives B as one over six pi times viscosity times radius. The second part is a rapidly fluctuating force F of t, which averages to zero. Average the equation over many identical particles. The random force drops out. The mean velocity then decays exponentially, with relaxation time tau equal to mass times mobility. For a sphere of half a micrometre radius in water, tau is only sixty five nanoseconds. So any initial push is forgotten almost instantly on the scale of a microscope observation.",
                 [FadeIn(h), Create(big), FadeIn(mol), FadeIn(a1)],
                 Create(kicks),
                 [Create(drag), Create(vel), FadeIn(dl), FadeIn(vl)],
                 FadeIn(a2),
                 FadeIn(a3),
                 ApplyMethod(kicks.set_color, GLD),
                 still(),
                 still(),
                 still(),
                 FadeIn(a4),
                 [FadeIn(a5), FadeIn(t)],
                 [FadeOut(vel), FadeOut(drag), FadeOut(vl), FadeOut(dl)])

    def sc63_msd(self):
        h = sec("Mean square displacement")
        a1 = R(r"\mathbf{r}\cdot\dot{\mathbf{v}}=-\frac{\mathbf{r}\cdot\mathbf{v}}{\tau}+\mathbf{r}\cdot\mathbf{A},\qquad\mathbf{A}=\mathbf{F}/M", 2.55, fs=30)
        a2 = R(r"\mathbf{r}\cdot\mathbf{v}=\tfrac12\frac{d r^2}{dt},\ \ \mathbf{r}\cdot\dot{\mathbf{v}}=\tfrac12\frac{d^2r^2}{dt^2}-v^2", 1.5, fs=30)
        a3 = R(r"\frac{d^2\langle r^2\rangle}{dt^2}+\frac1\tau\frac{d\langle r^2\rangle}{dt}=2\langle v^2\rangle=\frac{6kT}{M}", 0.3, fs=32)
        a4 = R(r"\langle r^2\rangle=\frac{6kT\tau^2}{M}\left[\frac t\tau-\left(1-e^{-t/\tau}\right)\right]", -1.0, GLD)
        a5 = R(r"t\ll\tau:\ \frac{3kT}{M}t^2\qquad t\gg\tau:\ 6BkT\,t", -2.15, GF)
        a6 = R(r"D=BkT", -3.1, GLD, 38)
        ax = Ax(-6.2, -2.4, 4.6, 4.2, (-1.5, 2), (-3.5, 2.2), r"\lg(t/\tau)", "")
        f = lambda u: np.log10(10 ** u - (1 - np.exp(-10 ** u))) if u > -1.2 else np.log10((10 ** u) ** 2 / 2)
        c = ax.curve(f, EC)
        l1 = DashedVMobject(ax.curve(lambda u: 2 * u - np.log10(2), BC, a=-1.5, b=0.6), num_dashes=24)
        l2 = DashedVMobject(ax.curve(lambda u: u, GF, a=-0.4, b=2), num_dashes=24)
        s1 = N("slope 2: ballistic", (-2.6, -1.3), BC, 20, 2.8)
        s2 = N("slope 1: diffusive", (-5.5, 1.0), GF, 20, 2.8)
        yl = N("log-log plot of the mean square displacement", (-3.6, -3.3), GREY_B, 20)
        self.nar("How far does the particle wander? Take the dot product of Langevin's equation with the position, and average. The random force at time t has not yet had time to move the particle. So the average of position dotted with force is zero. Rewrite the other two terms as derivatives of r squared. We obtain an equation for the mean square displacement alone, sourced by the mean square speed. The particle is in thermal equilibrium with the fluid. Equipartition therefore gives a mean square speed of three k T over M. Solve with r squared and its rate both zero at the start. At times much shorter than tau, the particle moves freely, and distance grows like t. Its square grows like t squared, shown by slope two on this log plot. At long times the square grows like t, the diffusive slope one. Comparing with six D t gives D equals B k T. That is the Einstein relation again, now derived from dynamics.",
                 FadeIn(h),
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 still(),
                 [FadeIn(a4), Create(ax.g), Create(c), FadeIn(yl)],
                 still(),
                 [Create(l1), FadeIn(s1), FadeIn(a5)],
                 [Create(l2), FadeIn(s2)],
                 [FadeIn(a6), Create(rect(a6))],
                 still())

    def sc64_boltz(self):
        h = sec("Worked example: counting molecules with a microscope")
        rng = np.random.RandomState(23)
        sig = np.sqrt(2 * 0.517)
        dx = rng.randn(400) * sig
        edges = np.arange(-4.5, 4.6, 0.75)
        hist, ed = np.histogram(dx, edges, density=True)
        ax = Ax(-6.4, -2.2, 5.8, 3.8, (-4.5, 4.5), (0, 0.5), r"\Delta x", "", xt=(-2, 0, 2))
        bars = ax.bars((ed[1:] + ed[:-1]) / 2, hist, EC, bw=0.68)
        g = ax.curve(lambda x: np.exp(-x * x / (2 * sig ** 2)) / np.sqrt(2 * PI) / sig, GLD)
        lab = N("400 simulated displacements in micrometres, one per second", (-3.5, -3.2), GREY_B, 20)
        a1 = R(r"\langle\Delta x^2\rangle=2Dt=2BkT\,t", 2.4)
        a2 = R(r"k=\frac{3\pi\eta a\,\langle\Delta x^2\rangle}{T\,t}", 1.2, GLD, 40)
        a3 = R(r"\eta=0.85\ \mathrm{mPa\,s},\ a=0.5\ \mu\mathrm{m},\ T=300\ \mathrm{K},\ t=1\ \mathrm{s}", -0.1, fs=28)
        a4 = R(r"\langle\Delta x^2\rangle\approx1.03\ \mu\mathrm{m^2}\ \Rightarrow\ k\approx1.38\times10^{-23}\ \mathrm{J/K}", -1.2, GF, 30)
        a5 = R(r"N_A=R_{\rm gas}/k", -2.3)
        t = T("illustrative: the data here are simulated", -3.2)
        self.nar("This relation had a historic use. Watch a small sphere, record its sideways displacement every second, and make a histogram. Here the displacements are simulated, and they follow a Gaussian. Its variance is two D t, and D is k T times the mobility. Stokes' law gives the mobility from the viscosity and the radius, both measurable. Solve for Boltzmann's constant. For a sphere of half a micrometre radius in water at room temperature, the mean square step in one second is about one square micrometre. Inserting the numbers returns k close to one point three eight times ten to the minus twenty three joules per kelvin. Dividing the gas constant by k then gives Avogadro's number. So watching a jiggling grain counts the molecules in a mole.",
                 [FadeIn(h), Create(ax.g)],
                 [FadeIn(bars), FadeIn(lab), FadeIn(t)],
                 Create(g),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 Create(rect(a2)))

    def sc65_noise(self):
        h = sec("How strong is the random force?")
        a1 = R(r"\mathbf{v}(t)=\mathbf{v}(0)e^{-t/\tau}+\int_0^t e^{-(t-u)/\tau}\mathbf{A}(u)\,du", 2.55, fs=30)
        a2 = R(r"\langle\mathbf{A}(u_1)\cdot\mathbf{A}(u_2)\rangle=C\,\delta(u_1-u_2)", 1.55, GLD)
        a3 = R(r"\langle v^2\rangle=v^2(0)e^{-2t/\tau}+C\int_0^t e^{-2(t-u)/\tau}du", 0.45, fs=30)
        a4 = R(r"=v^2(0)e^{-2t/\tau}+\frac{C\tau}{2}\left(1-e^{-2t/\tau}\right)", -0.55, fs=30)
        a5 = R(r"\frac{C\tau}{2}=\frac{3kT}{M}\ \Rightarrow\ C=\frac{6kT}{M\tau}", -1.65, GLD)
        a6 = R(r"\text{each component: }\langle F_i(t)F_j(t')\rangle=\frac{2MkT}{\tau}\delta_{ij}\,\delta(t-t')", -2.85, GF, 30)
        ax = Ax(-6.3, -2.0, 5.2, 3.8, (0, 3), (0, 6.5), r"t/\tau", "", xt=(1, 2, 3), yt=(3, 6))
        cs = [ax.curve(lambda t, v0=v0: v0 * np.exp(-2 * t) + 3 * (1 - np.exp(-2 * t)), c) for v0, c in [(6, BC), (3, GLD), (0, EC)]]
        yl = N("mean square speed in units of kT/M", (-3.6, -2.9), GREY_B, 20)
        self.nar("We used equipartition as an input. But the random force itself must maintain it against drag. Solve Langevin's equation for the velocity. It is the decaying initial value plus every past kick, each damped by its age. Molecular impacts lose all memory in a time far shorter than tau. So we model the correlation of the kicks as a delta function, with strength C. This is called white noise. Square the velocity and average. The cross term vanishes, because the kicks average to zero. The delta function collapses the double integral into a single one. Doing it gives a transient, plus a part that saturates at C tau over two. The saturation value must be the equipartition value. That fixes C. The noise strength is proportional to temperature and to the friction. The same molecules that cause drag also supply the kicks. This link is an example of the fluctuation dissipation theorem.",
                 [FadeIn(h)],
                 still(),
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 still(),
                 still(),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 FadeIn(a6),
                 still(),
                 [Create(ax.g), FadeIn(yl)] + [Create(c) for c in cs])

    def sc66_corr(self):
        h = sec("Correlations of velocity, position and force")
        a1 = R(r"\text{free particle, one component}", 2.6, GREY_B, 28)
        a2 = R(r"\langle v(t)\,v(t')\rangle=\frac{kT}{M}\,e^{-|t-t'|/\tau}", 1.7, GLD)
        a3 = R(r"D=\int_0^\infty\langle v(0)v(t)\rangle\,dt=\frac{kT}{M}\tau=BkT", 0.6, GF, 32)
        a4 = R(r"\langle v(t)F(t)\rangle=\int_0^t e^{-(t-u)/\tau}\,\frac{2kT}{\tau}\,\delta(t-u)\,du", -0.55, fs=30)
        a5 = R(r"=\tfrac12\cdot\frac{2kT}{\tau}=\frac{kT}{\tau}\quad(\text{per component})", -1.65, fs=30)
        a6 = R(r"\langle x(t)F(t)\rangle=0", -2.6, BC)
        ax = Ax(-6.3, -1.2, 5.2, 2.8, (-4, 4), (0, 1.15), r"(t-t')/\tau", "", xt=(-2, 0, 2))
        c = ax.curve(lambda s: np.exp(-abs(s)), GLD)
        b1 = N("half of a symmetric spike lies before time t", (-3.6, -2.05), GREY_B, 20)
        b2 = N("power of the kicks = power lost to drag, so the thermal speed stays steady", (-3.6, -3.05), WHITE, 21)
        self.nar("Three correlations are worth knowing. First, the velocity with itself at two times. In equilibrium it decays exponentially with the time difference, on the scale tau. Integrating this memory over all positive times gives the diffusion constant. Second, the velocity with the force at the same instant. Insert the formal solution for the velocity. The delta function sits exactly at the end of the integration range. A real correlation is a narrow symmetric spike, so only half of it falls inside. That gives k T over tau for each component of motion. Physically this is the average power fed in by the kicks, and drag removes it at the same rate. Third, the position with the force at the same instant. It is zero, because position responds only after the velocity has had time to act. Some books define the velocity just before the kick, and then the average of velocity with force is zero too. Physical noise with a short memory gives the symmetric value.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 [FadeIn(a2), Create(ax.g), Create(c)],
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 still(),
                 FadeIn(b1),
                 FadeIn(a5),
                 FadeIn(b2),
                 FadeIn(a6),
                 still(),
                 still(),
                 still())

    def sc67_osc(self):
        h = sec("A Brownian harmonic oscillator")
        x0 = -5.9
        wall = Line(P2(x0, 1.0), P2(x0, 2.2), color=WHITE, stroke_width=6)
        tr = ValueTracker(0.0)

        def spring():
            xe = -3.0 + 0.7 * np.sin(tr.get_value())
            pts = [P2(x0, 1.6)] + [P2(x0 + (xe - x0) * (i + 0.5) / 12, 1.6 + 0.22 * (-1) ** i) for i in range(12)] + [P2(xe, 1.6)]
            return VGroup(path(pts, EC, 3), Circle(radius=0.3, color=GLD).set_fill(GLD, 0.5).move_to(P2(xe + 0.3, 1.6)))

        s = always_redraw(spring)
        tau, w0 = 1.0, 4.0
        w1 = np.sqrt(w0 ** 2 - 0.25)
        ax = Ax(-6.3, -2.4, 5.2, 2.4, (0, 8), (-1, 1.1), r"s/\tau", "G")
        zero = Line(ax.pt(0, 0), ax.pt(8, 0), color=GREY_D)
        ax.yl = (-1, 1.1)
        c = ax.curve(lambda u: np.exp(-u / 2) * np.sin(w1 * u) / w1 * 3.6, EC, n=400)
        a1 = R(r"\ddot x+\frac1\tau\dot x+\omega_0^2x=\frac{F(t)}{M}", 2.55, GLD)
        a2 = R(r"x(t)=x_{\rm free}(t)+\frac1M\int_0^t G(t-u)F(u)\,du", 1.45, fs=30)
        a3 = R(r"G(s)=e^{-s/2\tau}\,\frac{\sin\omega_1s}{\omega_1},\quad\omega_1^2=\omega_0^2-\frac1{4\tau^2}", 0.3, fs=30)
        a4 = R(r"\mathrm{Var}\,x(t)=\frac{2kT}{M\tau}\int_0^tG^2(s)\,ds", -0.85, GF)
        a5 = R(r"t\to\infty:\ \ \langle x^2\rangle=\frac{kT}{M\omega_0^2},\ \ \langle v^2\rangle=\frac{kT}{M}", -2.0, GLD, 32)
        a6 = T("overdamped case: the frequency turns imaginary and the sine becomes a sinh", -3.0, GREY_B, 20)
        self.nar("Now tie the Brownian particle to a spring of natural frequency omega zero. A particle in an optical trap behaves like this. Newton's law gains a restoring term. The equation is linear, so the solution splits into two parts. One is the free damped motion set by the initial position and velocity. Its average is all that survives averaging over the noise. The other is the response to every past kick, weighted by a function G. G is the motion that follows a single unit impulse. For weak damping it is a decaying oscillation, at a slightly lowered frequency. Since the kicks are uncorrelated, their contributions to the variance simply add. So the variance is the noise strength times the integral of G squared. Starting from a known state, it grows from zero and saturates. At long times it reaches the equipartition values, the same as in equilibrium statistical mechanics. The velocity follows the same way, using the time derivative of G.",
                 [FadeIn(h), Create(wall), FadeIn(s)],
                 cont(ApplyMethod(tr.set_value, 4 * PI), 4.0),
                 FadeIn(a1),
                 still(),
                 still(),
                 still(),
                 FadeIn(a2),
                 [Create(ax.g), Create(zero), Create(c)],
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 FadeIn(a6))
        s.clear_updaters()

    def sc70_master(self):
        h = sec("Following the whole distribution")
        ax = Ax(-6.4, -1.8, 5.8, 3.4, (-4, 4), (0, 1.0), "x", "f")
        f = lambda x: 0.75 * np.exp(-(x + 0.5) ** 2 / 2.4)
        c = ax.curve(f, EC)
        xc = 0.6
        d = ax.dot(xc, f(xc), GLD, 0.11)
        out = VGroup(*[CurvedArrow(ax.pt(xc, f(xc)) + UP * 0.1, ax.pt(xc + s, f(xc + s)) + UP * 0.1, angle=(-1.4 if s > 0 else 1.4), color=BC, stroke_width=3, tip_length=0.15) for s in (-2.0, 2.0)])
        inn = VGroup(*[CurvedArrow(ax.pt(xc + s, 0.02), ax.pt(xc, 0.02), angle=(1.2 if s > 0 else -1.2), color=GF, stroke_width=3, tip_length=0.15) for s in (-2.6, 2.6)])
        a1 = R(r"f(x,t)\,dx=\text{probability near }x,\qquad\int f\,dx=1", 2.5, fs=30)
        a2 = R(r"W(x,x')\,dx'\,\delta t=\text{chance to jump }x\to x'", 1.55, fs=30)
        a3 = R(r"\frac{\partial f}{\partial t}=\int\left[-f(x)\,W(x,x')+f(x')\,W(x',x)\right]dx'", 0.35, GLD, 32)
        a4 = R(r"\text{red: loss from }x\qquad\text{green: gain into }x", -0.8, fs=28)
        a5 = R(r"\text{Markov: the jump rate depends only on where you are now}", -1.8, fs=26)
        a6 = R(r"\text{simplest model: }\partial_tf=-(f-f_0)/\tau_r", -2.8, GREY_B, 28)
        lab = N("particles hopping between positions", (-3.5, -2.6), GREY_B, 20)
        self.nar("The Langevin equation follows one noisy trajectory. We can instead follow the probability distribution of the variable. Let f of x and t times dx be the chance to find the particle near x. Let W of x and x prime be the rate of jumps from x to x prime. We assume the rate depends only on the present position, not on the past. That is called a Markov process. The density at x changes for two reasons. Particles leave x for other places, which is a loss. Others arrive at x from elsewhere, which is a gain. The balance of gain and loss is called the master equation. A crude model just relaxes f to its equilibrium value f zero over a time tau r, but tiny Brownian jumps allow much better.",
                 [FadeIn(h), Create(ax.g), FadeIn(lab)],
                 still(),
                 [Create(c), FadeIn(a1)],
                 [FadeIn(d), FadeIn(a2)],
                 FadeIn(a5),
                 still(),
                 still(),
                 [Create(out), FadeIn(a4)],
                 Create(inn),
                 FadeIn(a3),
                 FadeIn(a6))

    def sc71_fp(self):
        h = sec("From master equation to Fokker-Planck")
        a1 = R(r"\xi=x'-x,\qquad W(x,x')=W(x;\xi)", 2.55, fs=30)
        a2 = R(r"\partial_tf=\int\left[f(x-\xi)W(x-\xi;\xi)-f(x)W(x;\xi)\right]d\xi", 1.55, fs=30)
        a3 = R(r"g(x-\xi)\simeq g-\xi\,\partial_xg+\tfrac12\xi^2\,\partial_x^2g,\quad g=fW", 0.5, fs=30)
        a4 = R(r"\frac{\partial f}{\partial t}=-\frac{\partial}{\partial x}\left[\mu_1 f\right]+\frac12\frac{\partial^2}{\partial x^2}\left[\mu_2 f\right]", -0.75, GLD, 36)
        a5 = R(r"\mu_1(x)=\frac{\langle\delta x\rangle}{\delta t},\qquad\mu_2(x)=\frac{\langle(\delta x)^2\rangle}{\delta t}", -2.1, GF, 32)
        t = T("first moment: drift, the mean rate of change. Second: rate at which the square spreads.", -3.1, GREY_B, 20)
        r1 = VGroup(*[pill(s, c, 5.0, 0.8, 21) for s, c in [("change in a short time", EC), ("average it: drift", GF), ("average its square: noise", PHI), ("insert in the equation", GLD)]])
        for i, r in enumerate(r1):
            r.move_to(P2(-3.8, 1.8 - 1.2 * i))
        ars = VGroup(*[arr(P2(-3.8, 1.38 - 1.2 * i), P2(-3.8, 1.02 - 1.2 * i), GREY_B, 3, 0.12) for i in range(3)])
        self.nar("Write the jump as xi, the new position minus the old one. Then the gain term involves f and W evaluated at the starting point x minus xi. The rate W is sharply peaked at small jumps. So expand the product f times W about x, to second order in xi. The zeroth order term cancels the loss term exactly. What remains are two terms, built from the first and second moments of the jump. This is the Fokker-Planck equation. The coefficient mu one is the mean displacement per unit time, the drift. The coefficient mu two is the mean square displacement per unit time. So there is a recipe for any noisy variable. Write its change over a short time. Average the change to get the drift. Average its square, keeping only terms of first order in time, to get mu two. Then substitute both into the equation.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 Create(rect(a4)),
                 [FadeIn(a5), FadeIn(t)],
                 ApplyMethod(a5.set_color, WHITE),
                 still(),
                 FadeIn(r1[0]),
                 [Create(ars[0]), FadeIn(r1[1])],
                 [Create(ars[1]), FadeIn(r1[2])],
                 [Create(ars[2]), FadeIn(r1[3])])

    def sc72_oscfp(self):
        h = sec("A particle on a spring, overdamped")
        ax = Ax(-6.3, -2.2, 5.4, 4.0, (-3, 4), (0, 1.1), "x", "f")
        lam, x0 = 1.0, 2.5
        tr = ValueTracker(0.08)

        def g(t):
            m = x0 * np.exp(-t)
            v = 1 - np.exp(-2 * t)
            return lambda x: np.exp(-(x - m) ** 2 / (2 * v)) / np.sqrt(2 * PI * v)

        cur = always_redraw(lambda: ax.curve(g(tr.get_value()), EC, n=300))
        eq = DashedVMobject(ax.curve(g(20), GLD), num_dashes=40)
        a1 = R(r"\text{spring }F=-\lambda x,\ \text{inertia neglected (}t\gg\tau)", 2.6, fs=28)
        a2 = R(r"\dot x=BF+\text{noise}\ \Rightarrow\ \mu_1=-B\lambda x", 1.7, fs=32)
        a3 = R(r"\mu_2=2D=2BkT", 0.85, fs=32)
        a4 = R(r"\partial_tf=B\lambda\,\partial_x(xf)+BkT\,\partial_x^2f", -0.1, GLD, 34)
        a5 = R(r"\partial_tf=0:\ \ f_{eq}=\sqrt{\frac{\lambda}{2\pi kT}}\,e^{-\lambda x^2/2kT}", -1.25, GF, 32)
        a6 = R(r"\lambda=0:\ \text{pure diffusion, }D=BkT", -2.4, fs=30)
        lab = N("start concentrated near x0; dashed curve is equilibrium", (-3.6, -3.0), GREY_B, 20)
        self.nar("Take a Brownian particle held by a spring of constant lambda, with inertia neglected. That is safe for times much longer than tau. The drag then balances the spring force at every moment. So the drift is minus B lambda x, pulling toward the centre. The noise is the same as for a free particle, so mu two is twice B k T. Insert both into the Fokker-Planck equation. To find equilibrium, set the time derivative to zero. The probability current, drift minus diffusion, must then vanish. The solution is a Gaussian, exactly the Boltzmann distribution of the spring energy. So the dynamics leads to the ensemble we know. Without the spring we recover plain diffusion. Now watch the full time evolution, starting concentrated near x naught. The peak slides toward the centre while it widens, and settles onto the dashed equilibrium curve.",
                 [FadeIn(h), FadeIn(a1), Create(ax.g)],
                 still(),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 still(),
                 [FadeIn(a5), Create(eq)],
                 Create(rect(a5, GF)),
                 FadeIn(a6),
                 [FadeIn(cur), FadeIn(lab)],
                 cont(ApplyMethod(tr.set_value, 4.0), 5.0))
        cur.clear_updaters()

    def sc73_moments(self):
        h = sec("Solving through the moments")
        a1 = R(r"\frac{d\langle x\rangle}{dt}=\int x\,\partial_tf\,dx=-B\lambda\langle x\rangle", 2.5, fs=32)
        a2 = R(r"\frac{d\,\mathrm{Var}}{dt}=-2B\lambda\,\mathrm{Var}+2BkT", 1.4, fs=32)
        a3 = R(r"\langle x\rangle=x_0\,e^{-B\lambda t}", 0.35, GF)
        a4 = R(r"\mathrm{Var}=\frac{kT}{\lambda}\left(1-e^{-2B\lambda t}\right)", -0.65, GF)
        a5 = R(r"f=\frac{1}{\sqrt{2\pi\,\mathrm{Var}}}\exp\left[-\frac{(x-\langle x\rangle)^2}{2\,\mathrm{Var}}\right]", -1.85, GLD, 32)
        a6 = R(r"t\ll(B\lambda)^{-1}:\ \ \mathrm{Var}\simeq2Dt", -3.0, fs=30)
        ax = Ax(-6.3, -2.0, 5.2, 3.8, (0, 4), (0, 2.8), r"B\lambda t", "", xt=(1, 2, 3, 4), yt=(1, 2))
        m = ax.curve(lambda t: 2.5 * np.exp(-t), EC)
        v = ax.curve(lambda t: 1 - np.exp(-2 * t), GLD)
        e = DashedLine(ax.pt(0, 1), ax.pt(4, 1), color=GREY_B)
        l1 = N("mean", (-4.6, 0.9), EC, 21, 2)
        l2 = N("variance, units of kT/λ", (-3.0, 0.5), GLD, 20, 4)
        self.nar("We need not solve the partial differential equation head on. Multiply it by x and integrate over all x. Integrating by parts, the mean obeys a simple decay law. Doing the same with x squared gives an equation for the variance. It shrinks at twice the rate, and is fed by the noise. Both are first order equations. The mean decays exponentially from x naught. The variance starts at zero and saturates at k T over lambda. This linear equation preserves Gaussian shapes, so these two numbers give the whole solution. At early times the variance is two D t, pure diffusion, because the spring has not yet been felt. The same method applies to the velocity of a free particle. There drag plays the role of the spring, and the stationary result is Maxwell's distribution.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 still(),
                 still(),
                 [FadeIn(a3), Create(ax.g), Create(m), FadeIn(l1)],
                 [FadeIn(a4), Create(e), Create(v), FadeIn(l2)],
                 FadeIn(a5),
                 FadeIn(a6),
                 still(),
                 still())

    def sc74_example(self):
        h = sec("Worked examples: traps and mirrors")
        a1 = R(r"\text{optical trap: }\lambda=10^{-6}\ \mathrm{N/m},\ T=300\ \mathrm{K}", 2.55, fs=28)
        a2 = R(r"x_{\rm rms}=\sqrt{kT/\lambda}\approx64\ \mathrm{nm}", 1.6, GLD)
        a3 = R(r"\text{same }0.5\ \mu\mathrm{m\ sphere:}\ \ (B\lambda)^{-1}\approx8\ \mathrm{ms}", 0.65, fs=30)
        a4 = R(r"\text{Kappler's mirror: }\tfrac12c\,\langle\theta^2\rangle=\tfrac12kT", -0.6, fs=30)
        a5 = R(r"c=9.44\times10^{-16}\ \mathrm{J/rad^2},\ T=287\ \mathrm{K},\ \langle\theta^2\rangle=4.18\times10^{-6}", -1.6, fs=26)
        a6 = R(r"k=c\,\langle\theta^2\rangle/T\approx1.37\times10^{-23}\ \mathrm{J/K}", -2.6, GF)
        rng = np.random.RandomState(8)
        x, xs = 0.0, []
        for i in range(400):
            x = 0.9 * x + np.sqrt(1 - 0.81) * rng.randn()
            xs.append(x)
        ax = Ax(-6.4, 0.2, 5.6, 2.0, (0, 400), (-3.5, 3.5))
        tra = ax.line(range(400), xs, EC, 2)
        tl = N("simulated trapped particle: position against time", (-3.6, -0.2), GREY_B, 20)
        fib = Line(P2(-3.6, -0.6), P2(-3.6, -1.7), color=GREY_B, stroke_width=3)
        mir = Rectangle(width=1.6, height=0.6, color=GLD).set_fill(GLD, 0.3).move_to(P2(-3.6, -2.0))
        ml = N("tiny mirror on a fine fibre, hit by air molecules", (-3.6, -3.0), GREY_B, 20)
        self.nar("Two examples show these results at work. Light can hold a micrometre sphere with a very soft spring. Take a stiffness of a millionth of a newton per metre. Equipartition gives a root mean square position of about sixty four nanometres. Its memory time is one over B lambda, about eight milliseconds. In nineteen thirty one Kappler watched a tiny mirror hanging from a fine fibre. Air molecules twisted it at random, and the fibre pulled it back. Equipartition applies to the twist angle. From the measured mean square angle he obtained Boltzmann's constant. Pumping out the air changes how fast the mirror jitters. It does not change the mean square angle, which depends only on temperature.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 [cont(Create(tra), 3.5), FadeIn(tl)],
                 [Create(fib), FadeIn(mir), FadeIn(ml)],
                 Rotate(mir, 0.3),
                 FadeIn(a4),
                 [FadeIn(a5), FadeIn(a6)],
                 Rotate(mir, -0.6),
                 still())

    def sc80_summary(self):
        h = sec("What to remember")
        rows = [
            (r"\langle r^2\rangle=N L^2=2d\,Dt", "walks spread as root t", EC),
            (r"\partial_t\rho=-\partial_xJ,\quad J=\gamma F\rho-D\,\partial_x\rho", "conservation, drift, diffusion", GF),
            (r"G=e^{-x^2/4Dt}/\sqrt{4\pi Dt}", "Fourier and Green solutions", PHI),
            (r"D=\gamma kT", "Einstein relation", GLD),
            (r"p\propto e^{-W_{\min}/kT}", "equilibrium fluctuations", BC),
            (r"M\dot v=-v/B+F(t)", "Langevin: drag plus noise", EC),
            (r"\partial_tf=-\partial_x(\mu_1f)+\tfrac12\partial_x^2(\mu_2f)", "Fokker-Planck", GF),
        ]
        eqs = [E(a, (-2.8, 2.45 - 0.85 * i), 32, c, 7.0) for i, (a, b, c) in enumerate(rows)]
        notes = [N(b, (4.0, 2.45 - 0.85 * i), GREY_B, 21, 5.0) for i, (a, b, c) in enumerate(rows)]
        self.nar("Let us collect the results. A random walk spreads in proportion to the square root of time, whatever its microscopic rules. Its density obeys conservation, with a drift current and a diffusion current. Diffusion is solved by decaying Fourier modes, or by spreading Gaussians. Equilibrium forces the Einstein relation between diffusion and mobility. The chance of an equilibrium fluctuation is set by the minimum work it needs. Langevin's equation adds drag and random kicks to Newton's law. The Fokker-Planck equation carries the whole probability distribution forward in time. In the next lecture particles stop moving and start interacting. We will study magnets, and watch order appear out of interaction.",
                 FadeIn(h),
                 [FadeIn(eqs[0]), FadeIn(notes[0])],
                 [FadeIn(eqs[1]), FadeIn(notes[1])],
                 [FadeIn(eqs[2]), FadeIn(notes[2])],
                 [FadeIn(eqs[3]), FadeIn(notes[3])],
                 [FadeIn(eqs[4]), FadeIn(notes[4])],
                 [FadeIn(eqs[5]), FadeIn(notes[5])],
                 [FadeIn(eqs[6]), FadeIn(notes[6])],
                 still(),
                 still())

    def sc90_end(self):
        self.end_card("SM06", "Ising model, transfer matrix and mean field theory", course=COURSE)
