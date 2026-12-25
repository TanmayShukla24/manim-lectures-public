"""SM01: Probability theory for statistical mechanics."""
from math import comb, factorial, lgamma
from smhelp_H import *


class SM01(PH):
    def sc00_title(self):
        self.title_card("SM01", "Probability: the language of statistical mechanics", course=COURSE)

    def sc01_plan(self):
        h = sec("Why probability?")
        rng = np.random.RandomState(3)
        boxm = Rectangle(width=4.6, height=3.6, color=GREY_B).move_to(P2(-3.8, 0.2))
        pts = [P2(-3.8 + rng.uniform(-2.1, 2.1), 0.2 + rng.uniform(-1.6, 1.6)) for _ in range(90)]
        dots = VGroup(*[Dot(p, radius=0.05, color=EC) for p in pts])
        vel = VGroup(*[arr(p, p + rng.uniform(-0.3, 0.3, 3) * [1, 1, 0], GREY_B, 2, 0.08) for p in pts[::3]])
        cnt = E(r"\sim 10^{22}\ \text{molecules}", (-3.8, -2.2), 36, GLD)
        rows = VGroup(*[pill(s, c, 5.6, 0.62, 21) for s, c in [
            ("one random variable", EC), ("moments and cumulants", GF), ("Gaussian, binomial, Poisson", PHI),
            ("many variables", RHO), ("sums and the central limit theorem", BC), ("large numbers", EC),
            ("entropy and information", GF)]])
        for i, r in enumerate(rows):
            r.move_to(P2(3.2, 2.4 - 0.76 * i))
        self.nar("A litre of air holds more than ten to the twenty two molecules. Nobody can follow all their positions and velocities, and nobody needs to. What we measure, such as pressure or temperature, is a property of the whole crowd. So statistical mechanics trades certainty about each molecule for precise statements about probabilities. This first lecture builds that language from the ground up. We start with a single random variable. Then come moments and cumulants, and three distributions that appear everywhere. After that we treat many variables, and then sums of them, which leads to the central limit theorem. We finish with the mathematics of very large numbers, and with entropy as a measure of missing information.",
                 [FadeIn(h), Create(boxm), FadeIn(dots)],
                 [FadeIn(vel), FadeIn(cnt)],
                 ApplyMethod(dots.set_color, RHO),
                 still(),
                 still(),
                 FadeIn(rows[0]),
                 [FadeIn(rows[1]), FadeIn(rows[2])],
                 [FadeIn(rows[3]), FadeIn(rows[4])],
                 [FadeIn(rows[5]), FadeIn(rows[6])])

    def sc02_axioms(self):
        h = sec("Random variables, outcomes and events")
        dice = VGroup(*[die((-5.9 + 1.05 * i, 2.0), i + 1) for i in range(6)])
        s1 = E(r"S=\{1,2,3,4,5,6\}", (-3.3, 0.8), 36)
        even = VGroup(*[SurroundingRectangle(dice[i], color=GLD, buff=0.08) for i in (1, 3, 5)])
        s2 = E(r"\text{event }A=\{2,4,6\}", (-3.3, -0.1), 36, GLD)
        a1 = E(r"1.\quad p(A)\ge 0", (3.3, 2.3), 36)
        a2 = E(r"2.\quad p(A\ \text{or}\ B)=p(A)+p(B)", (3.3, 1.2), 34)
        a2b = N("when A and B share no outcome", (3.3, 0.5), GREY_B, 20)
        a3 = E(r"3.\quad p(S)=1", (3.3, -0.4), 36)
        ex = E(r"p(\text{even})=\tfrac16+\tfrac16+\tfrac16=\tfrac12", (-3.3, -1.4), 34)
        ex2 = E(r"p(\text{not }A)=1-p(A)", (3.3, -1.6), 36, GF)
        bars = VGroup(*[Rectangle(width=0.8, height=0.6, color=EC).set_fill(EC, 0.5).move_to(P2(-5.9 + 1.05 * i, -2.8)) for i in range(6)])
        labs = VGroup(*[Text("1/6", font_size=20).move_to(bars[i]) for i in range(6)])
        self.nar("A random variable is a quantity whose value we cannot predict in a single trial. Call it x. The set of all values it can take is called the sample space, written S. For a die, S contains the six faces. An event is any subset of the sample space. For example, the event even contains the faces two, four and six. A probability assigns a number to every event, and it must obey three rules. The first rule is positivity, so no probability is negative. The second rule is additivity. If two events cannot happen together, the probability that one of them happens is the sum of their probabilities. The third rule is normalization, so something in the sample space certainly happens. For a fair die each face carries one sixth. Additivity then gives one half for the event even. The rules also imply that the probability of not A is one minus the probability of A.",
                 [FadeIn(h), FadeIn(dice)],
                 still(),
                 FadeIn(s1[0]),
                 ApplyMethod(dice.set_color, EC),
                 FadeIn(s2),
                 Create(even),
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a2b),
                 FadeIn(a3),
                 [FadeIn(bars), FadeIn(labs)],
                 [FadeIn(ex), ApplyMethod(VGroup(bars[1], bars[3], bars[5]).set_color, GLD)],
                 FadeIn(ex2))

    def sc03_meaning(self):
        h = sec("What does a probability mean?")
        rng = np.random.RandomState(11)
        flips = rng.rand(2000) < 0.5
        frac = np.cumsum(flips) / np.arange(1, 2001)
        ax = Ax(-6.3, -2.4, 6.0, 4.4, (0, 3.35), (0, 1), "N", r"N_A/N", yt=(0.5, 1))
        ticks = VGroup(*[Text(s, font_size=20, color=GREY_B).move_to(ax.pt(v, 0) + DOWN * 0.3) for v, s in [(0, "1"), (1, "10"), (2, "100"), (3, "1000")]])
        n = np.unique(np.round(np.logspace(0, 3.3, 400)).astype(int))
        cur = VMobject(color=EC, stroke_width=3).set_points_as_corners([ax.pt(np.log10(k), frac[k - 1]) for k in n])
        half = DashedLine(ax.pt(0, 0.5), ax.pt(3.35, 0.5), color=GLD)
        f1 = E(r"p(A)=\lim_{N\to\infty}\frac{N_A}{N}", (3.6, 2.0), 40)
        t1 = N("objective: count how often A occurs", (3.6, 0.9), EC, 22)
        t2 = N("subjective: a measured degree of uncertainty", (3.6, -0.4), GF, 22)
        t3 = N("statistical mechanics assigns probabilities from what is known, then tests them by experiment", (3.6, -2.0), GREY_B, 22)
        lab = N("one simulated run of 2000 fair coin flips", (-3.3, -3.3), GREY_B, 20)
        self.nar("The rules say how probabilities combine, but not how to choose them. There are two common viewpoints. The objective one repeats an experiment N times and counts how often the event occurs. The probability is the limit of that fraction for very large N. Here is a simulated coin, flipped two thousand times. Early on the fraction of heads jumps around wildly. Later it settles close to one half. The subjective viewpoint treats probability as a degree of uncertainty before any repetition. For an unknown die, nothing favours one face, so we give each face the same weight. Statistical mechanics mostly works this second way. We assign probabilities from the little we know, and experiments test the predictions. Neither viewpoint changes the rules of calculation. They differ only in where the numbers come from.",
                 FadeIn(h),
                 still(),
                 FadeIn(t1),
                 FadeIn(f1),
                 [Create(ax.g), FadeIn(ticks), FadeIn(lab)],
                 cont(Create(cur), 3.5),
                 Create(half),
                 FadeIn(t2),
                 still(),
                 FadeIn(t3),
                 still(),
                 still(),
                 still())

    def sc04_continuous(self):
        h = sec("Continuous variables: CDF and PDF")
        lam = 1.0
        pdf = lambda x: lam * np.exp(-lam * x) if x >= 0 else 0.0
        cdf = lambda x: 1 - np.exp(-lam * x) if x >= 0 else 0.0
        a1 = Ax(-6.2, 0.45, 4.8, 1.9, (-1, 5), (0, 1.1), "x", "P(x)", xt=(1, 2, 3, 4), yt=(1,))
        a2 = Ax(-6.2, -3.0, 4.8, 2.2, (-1, 5), (0, 1.1), "x", "p(x)", xt=(1, 2, 3, 4), yt=(1,))
        c1 = a1.curve(cdf, GF)
        c2 = a2.curve(pdf, EC, 0, 5)
        strip = a2.area(pdf, 1.0, 1.4, GLD, 0.8)
        f1 = E(r"P(x)=\text{prob}(X\le x)", (3.3, 2.5), 36, GF)
        f2 = E(r"P(-\infty)=0,\qquad P(\infty)=1", (3.3, 1.7), 34)
        f3 = E(r"p(x)=\frac{dP}{dx}\ge 0", (3.3, 0.7), 38, EC)
        f4 = E(r"p(x)\,dx=\text{prob}(x<X<x+dx)", (3.3, -0.4), 34, GLD)
        f5 = E(r"\int_{-\infty}^{\infty}p(x)\,dx=1", (3.3, -1.4), 36)
        f6 = N("example: waiting time x, in units of the mean wait", (3.3, -2.3), GREY_B, 20)
        f7 = E(r"p=e^{-x},\quad \text{prob}(1<x<2)=e^{-1}-e^{-2}\approx0.233", (3.3, -3.2), 30, GF)
        self.nar("Many physical quantities, such as a position or a velocity, vary continuously. Then the chance of any exact value is zero, and we speak about intervals. The cumulative distribution function, capital P of x, is the probability that the outcome is at most x. It starts at zero far to the left and ends at one far to the right. It never decreases, because a larger x can only include more outcomes. Its slope is the probability density, small p of x. The density times a small width d x is the probability of landing in that sliver. The density is never negative, and its total area is one. A density has units of one over x, so it can exceed one. Take a waiting time with the density e to the minus x, measured in units of the mean wait. The probability of waiting between one and two units is the area between those points, about point two three.",
                 [FadeIn(h), FadeIn(f6)],
                 still(),
                 [Create(a1.g), FadeIn(f1), Create(c1)],
                 FadeIn(f2),
                 still(),
                 [Create(a2.g), Create(c2), FadeIn(f3)],
                 [FadeIn(strip), FadeIn(f4)],
                 FadeIn(f5),
                 still(),
                 still(),
                 [FadeOut(strip), FadeIn(a2.area(pdf, 1, 2, GF, 0.7)), FadeIn(f7)])

    def sc05_expect(self):
        h = sec("Expectation values and change of variables")
        e1 = E(r"\langle F(x)\rangle=\int dx\,p(x)\,F(x)", (0, 2.5), 40, GLD)
        ax = Ax(-6.3, -1.2, 4.6, 2.5, (-4, 4), (0, 0.55), "x", "p(x)", xt=(-2, 2))
        p = lambda x: 0.5 * np.exp(-abs(x))
        c = ax.curve(p, EC)
        fpar = ax.curve(lambda x: 0.05 * x * x, GF, -3.3, 3.3)
        fl = E(r"F=x^2\ (\text{rescaled})", (-1.9, 1.0), 26, GF)
        b1 = ax.area(p, 1.0, 1.35, GLD, 0.8)
        b2 = ax.area(p, -1.35, -1.0, GLD, 0.8)
        f1 = E(r"p_F(f)\,df=\text{prob}(f<F<f+df)", (3.4, 1.4), 34)
        f2 = E(r"p_F(f)=\sum_i\frac{p(x_i)}{\left|F'(x_i)\right|}", (3.4, 0.2), 38)
        f3 = N("sum over every x_i with F(x_i) = f", (3.4, -0.9), GREY_B, 20)
        f4 = E(r"p(x)=\tfrac12 e^{-|x|},\quad F=x^2,\quad x_{1,2}=\pm\sqrt f", (-3.4, -2.3), 32)
        f5 = E(r"p_F(f)=\frac{e^{-\sqrt f}}{2\sqrt f},\qquad f>0", (3.4, -2.3), 36, GF)
        f6 = E(r"\langle x^2\rangle=\int_0^\infty f\,p_F(f)\,df=\int_{-\infty}^{\infty} x^2\,p(x)\,dx=2", (0, -3.35), 32, w=9)
        self.nar("The expectation value of a function F of x is its average, weighted by the probability density. We write it with angle brackets. F is itself a random variable, so it has a density of its own. To find it, ask how much probability lands between f and f plus d f. Several values of x may give the same value of F. Each contributes its probability, divided by the steepness of F there. A steep function spreads a sliver of x over a wide range of f, which lowers the density. Take a two sided exponential for x, and square it. Two points, plus and minus the square root of f, map to the same value f. Adding both, and dividing by the slope two square root of f, gives this result. The new density blows up at zero, yet its total area is still one. Averages can be computed with either density, and here both give two.",
                 [FadeIn(h), FadeIn(e1)],
                 [Create(ax.g), Create(c)],
                 [Create(fpar), FadeIn(fl)],
                 FadeIn(f1),
                 [FadeIn(b1), FadeIn(b2), FadeIn(f3)],
                 FadeIn(f2),
                 hl(f2, GF),
                 FadeIn(f4[0]),
                 still(),
                 FadeIn(f5),
                 still(),
                 FadeIn(f6))

    def sc06_moments(self):
        h = sec("Moments and the characteristic function")
        m = E(r"m_n=\langle x^n\rangle=\int dx\,p(x)\,x^n", (-3.4, 2.4), 38, GLD)
        ax = Ax(-6.2, -1.4, 5.4, 2.7, (-5, 9), (0, 0.45), "x", "p(x)", xt=(0, 5))
        g = lambda x, m, s: np.exp(-(x - m) ** 2 / 2 / s ** 2) / np.sqrt(2 * PI) / s
        c1 = ax.curve(lambda x: g(x, 1, 1), EC)
        c2 = ax.curve(lambda x: g(x, 4, 1), EC)
        c3 = ax.curve(lambda x: g(x, 4, 2), GF)
        v1 = ax.vline(1, GLD, 0.42)
        v2 = ax.vline(4, GLD, 0.42)
        t1 = E(r"\text{mean}=\langle x\rangle", (-3.4, -2.3), 34)
        t2 = E(r"\text{variance}=\langle (x-\langle x\rangle)^2\rangle=\langle x^2\rangle-\langle x\rangle^2", (-3.4, -3.1), 30)
        f1 = E(r"\tilde p(k)=\langle e^{-ikx}\rangle=\int dx\,p(x)\,e^{-ikx}", (3.6, 2.4), 34, EC)
        f2 = E(r"p(x)=\int\frac{dk}{2\pi}\,\tilde p(k)\,e^{ikx}", (3.6, 1.1), 36)
        f3 = E(r"\tilde p(k)=\sum_{n=0}^{\infty}\frac{(-ik)^n}{n!}\,\langle x^n\rangle", (3.6, -0.4), 36, GF)
        f4 = E(r"\tilde p(0)=1", (3.6, -1.8), 36)
        f5 = N("one function that stores every moment", (3.6, -2.8), GREY_B, 22)
        self.nar("The most useful expectation values are the moments, the averages of powers of x. The first moment is the mean, the balance point of the density. Shifting the density moves the mean with it. The variance is the average squared distance from the mean. It measures the width, and its square root is the standard deviation. Expanding the square shows that the variance is the second moment minus the mean squared. All the moments can be packed into one function. It is the average of e to the minus i k x, called the characteristic function. It is simply the Fourier transform of the density. So the density can be recovered by the inverse transform, and no information is lost. Now expand the exponential in powers of k. The coefficient of each power is a moment, divided by a factorial. At k equal to zero the function equals one, which is just normalization. So one derivative after another at the origin produces every moment. Not every density has moments. For a density with very long tails, the integrals can diverge, and then the expansion fails.",
                 [FadeIn(h), FadeIn(m)],
                 [Create(ax.g), Create(c1), Create(v1), FadeIn(t1)],
                 [Transform(c1, c2), Transform(v1, v2)],
                 FadeIn(t2[0]),
                 Transform(c1, c3),
                 hl(t2, GF),
                 still(),
                 FadeIn(f1),
                 still(),
                 FadeIn(f2),
                 still(),
                 FadeIn(f3),
                 FadeIn(f4),
                 FadeIn(f5),
                 still(),
                 still())

    def sc07_cumulants(self):
        h = sec("Cumulants")
        d = E(r"\ln\tilde p(k)=\sum_{n=1}^{\infty}\frac{(-ik)^n}{n!}\,\langle x^n\rangle_c", (0, 2.5), 40, GLD, 9)
        t = E(r"\ln(1+\epsilon)=\epsilon-\frac{\epsilon^2}{2}+\frac{\epsilon^3}{3}-\frac{\epsilon^4}{4}+\dots", (0, 1.3), 34, GREY_B, 9)
        r1 = E(r"\langle x\rangle_c=\langle x\rangle", (-3.5, 0.2), 34)
        r2 = E(r"\langle x^2\rangle_c=\langle x^2\rangle-\langle x\rangle^2", (-3.5, -0.8), 34)
        r3 = E(r"\langle x^3\rangle_c=\langle x^3\rangle-3\langle x^2\rangle\langle x\rangle+2\langle x\rangle^3", (-3.4, -1.8), 32)
        r4 = E(r"\langle x^4\rangle_c=m_4-4m_3m_1-3m_2^2+12m_2m_1^2-6m_1^4", (-3.4, -2.9), 32)
        names = VGroup(N("mean: position", (3.8, 0.2), GF, 22), N("variance: width", (3.8, -0.8), GF, 22),
                       N("skewness: asymmetry", (3.8, -1.8), GF, 22), N("kurtosis: weight of tails", (3.8, -2.9), GF, 22))
        self.nar("Now take the logarithm of the characteristic function and expand that in powers of k. The new coefficients are called cumulants, marked here by a subscript c. To relate them to moments, write the characteristic function as one plus epsilon. Epsilon collects all the terms that contain k. Then use the series for the logarithm, and collect equal powers of k. At first order only epsilon contributes, so the first cumulant is the mean. At second order, the square of epsilon subtracts the mean squared, leaving the variance. The third cumulant combines three moments, and it vanishes for any symmetric density. So it measures asymmetry, called skewness. The fourth cumulant is longer. It tells how heavy the tails are compared with a bell curve, and is called kurtosis. Cumulants are often the natural description, because each adds a genuinely new feature.",
                 [FadeIn(h), FadeIn(d)],
                 still(),
                 FadeIn(t),
                 still(),
                 hl(t, GREY_B),
                 [FadeIn(r1), FadeIn(names[0])],
                 [FadeIn(r2), FadeIn(names[1])],
                 FadeIn(r3),
                 FadeIn(names[2]),
                 FadeIn(r4),
                 FadeIn(names[3]),
                 still())

    def sc08_graphs(self):
        h = sec("A picture rule: moments from connected clusters")
        rule = N("moment n: draw n points and split them into groups in every possible way; each group of size m gives the cumulant of order m", (0, 2.6), GLD, 22, 12.5)
        g1 = cluster([[0]], (-5.8, 1.5))
        e1 = E(r"\langle x\rangle=\langle x\rangle_c", (1.5, 1.5), 34)
        g2 = VGroup(cluster([[0, 1]], (-5.8, 0.6)), cluster([[0], [1]], (-4.4, 0.6)))
        e2 = E(r"\langle x^2\rangle=\langle x^2\rangle_c+\langle x\rangle_c^2", (1.5, 0.6), 34)
        g3 = VGroup(cluster([[0, 1, 2]], (-5.8, -0.5)), cluster([[0, 1], [2]], (-4.2, -0.5)), cluster([[0], [1], [2]], (-2.6, -0.5)))
        m3 = E(r"\times3", (-3.6, -0.95), 28, GREY_B)
        e3 = E(r"\langle x^3\rangle=c_3+3c_2c_1+c_1^3", (2.6, -0.5), 34)
        g4 = VGroup(cluster([[0, 1, 2, 3]], (-6.2, -1.9)), cluster([[0, 1, 2], [3]], (-4.4, -1.9)), cluster([[0, 1], [2, 3]], (-2.4, -1.9)),
                    cluster([[0, 1], [2], [3]], (-5.4, -2.8)), cluster([[0], [1], [2], [3]], (-2.9, -2.8)))
        m4 = VGroup(*[E(s, (x, y), 26, GREY_B) for s, x, y in [(r"\times1", -5.7, -2.3), (r"\times4", -3.9, -2.3), (r"\times3", -1.9, -2.3), (r"\times6", -4.6, -3.25), (r"\times1", -2.2, -3.25)]])
        e4 = E(r"\langle x^4\rangle=c_4+4c_3c_1+3c_2^2+6c_2c_1^2+c_1^4", (3.3, -2.3), 32, w=6.2)
        self.nar("There is a neat picture that avoids the algebra. To build the n th moment, draw n points. Split them into groups in every possible way. Each group of m points stands for the m th cumulant. Multiply the cumulants of the groups, and add over all the splittings. One point can only form one group. Two points are either together or apart, giving the variance plus the mean squared. For three points they can all be together. Or two are together with one alone, which happens in three ways. Or all three are separate. This gives c three, plus three c two c one, plus c one cubed. For four points there are fifteen splittings in all. They fall into five shapes, with counts one, four, three, six and one. Reading the shapes gives the fourth moment at once. The rule works because taking the exponential of the logarithm generates exactly these groupings.",
                 [FadeIn(h), FadeIn(rule)],
                 still(),
                 still(),
                 still(),
                 still(),
                 [FadeIn(g1), FadeIn(e1)],
                 [FadeIn(g2), FadeIn(e2)],
                 FadeIn(g3[0]),
                 [FadeIn(g3[1]), FadeIn(m3)],
                 FadeIn(g3[2]),
                 FadeIn(e3),
                 still(),
                 [FadeIn(g4), FadeIn(m4)],
                 FadeIn(e4),
                 still())

    def sc09_die(self):
        h = sec("Worked example: the cumulants of a die")
        ax = Ax(-6.2, -0.6, 4.8, 2.4, (0, 7), (0, 0.25), "x", "p", xt=(1, 2, 3, 4, 5, 6))
        bars = ax.bars(range(1, 7), [1 / 6] * 6, EC, 0.6)
        mv = ax.vline(3.5, GLD, 0.23)
        sd = DoubleArrow(ax.pt(3.5 - 1.708, 0.21), ax.pt(3.5 + 1.708, 0.21), buff=0, color=GF, stroke_width=4, tip_length=0.18)
        f1 = E(r"m_1=\tfrac{21}{6}=3.5", (3.2, 2.4), 36)
        f2 = E(r"m_2=\tfrac{91}{6}\approx15.17", (3.2, 1.4), 36)
        f3 = E(r"c_2=m_2-m_1^2=\tfrac{35}{12}\approx2.92", (3.2, 0.4), 36, GF)
        f4 = E(r"\sigma=\sqrt{c_2}\approx1.71", (3.2, -0.6), 36, GF)
        f5 = E(r"c_3=0\quad(\text{symmetric about }3.5)", (3.2, -1.6), 34)
        f6 = E(r"c_4=-\tfrac{259}{24}\approx-10.8", (3.2, -2.6), 36, BC)
        f7 = N("negative: lighter tails than a bell curve of equal variance", (-3.6, -2.0), GREY_B, 22)
        self.nar("Let us put numbers to these ideas with a fair die. The density is six equal spikes, drawn here as bars. The mean is twenty one over six, which is three point five. No face shows three point five, so the mean need not be a possible outcome. The second moment is ninety one over six. Subtracting the square of the mean gives the variance, thirty five over twelve. Its square root, about one point seven, is the typical distance from the mean. The distribution is symmetric, so the third cumulant vanishes. The fourth cumulant comes out negative, about minus ten point eight. A negative value means lighter tails than a bell curve with the same variance. Each of these numbers summarizes the bars in its own way. Together, all the cumulants would reconstruct the whole distribution.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(bars),
                 [FadeIn(f1), Create(mv)],
                 still(),
                 FadeIn(f2),
                 FadeIn(f3),
                 [FadeIn(f4), GrowFromCenter(sd)],
                 FadeIn(f5),
                 FadeIn(f6),
                 FadeIn(f7),
                 still(),
                 still())

    def sc10_gauss(self):
        h = sec("The Gaussian (normal) distribution")
        g = lambda x, m, s: np.exp(-(x - m) ** 2 / 2 / s ** 2) / np.sqrt(2 * PI) / s
        f0 = E(r"p(x)=\frac{1}{\sqrt{2\pi\sigma^2}}\,e^{-(x-\lambda)^2/2\sigma^2}", (3.3, 2.3), 36, GLD)
        ax = Ax(-6.2, -1.3, 5.6, 3.5, (-5, 5), (0, 0.85), r"x-\lambda", "p", xt=(-2, 2))
        c = ax.curve(lambda x: g(x, 0, 1), EC)
        c_n = ax.curve(lambda x: g(x, 0, 0.5), GF)
        c_w = ax.curve(lambda x: g(x, 0, 2), PHI)
        core = ax.area(lambda x: g(x, 0, 1), -1, 1, EC, 0.35)
        two = ax.area(lambda x: g(x, 0, 1), -2, 2, EC, 0.18)
        t1 = N("within 1 σ: 68.3%   within 2 σ: 95.4%", (-3.3, -2.2), WHITE, 22)
        f1 = E(r"\tilde p(k)=\int dx\,p(x)\,e^{-ikx}=e^{-ik\lambda-k^2\sigma^2/2}", (3.3, 0.9), 34)
        f2 = E(r"\ln\tilde p(k)=-ik\lambda-\frac{k^2\sigma^2}{2}", (3.3, -0.3), 36, GF)
        f3 = E(r"c_1=\lambda,\quad c_2=\sigma^2,\quad c_{n\ge3}=0", (3.3, -1.4), 36)
        f4 = E(r"\lambda=0:\quad\langle x^4\rangle=3\sigma^4", (3.3, -2.5), 36)
        g22 = VGroup(cluster([[0, 1], [2, 3]], (1.5, -3.35)), cluster([[0, 2], [1, 3]], (3.4, -3.35)), cluster([[0, 3], [1, 2]], (5.3, -3.35)))
        self.nar("The first important distribution is the Gaussian, or bell curve. It has two parameters, the centre lambda and the width sigma. A small sigma gives a tall narrow peak. A large sigma gives a low broad one, with the same total area. About sixty eight percent of the probability lies within one sigma of the centre. About ninety five percent lies within two sigma. Now compute its characteristic function. Combine the two exponents and complete the square. What remains is a shifted Gaussian integral, which equals one, times a simple factor. Its logarithm is a polynomial of degree two in k. So the first cumulant is lambda and the second is sigma squared. Every higher cumulant is exactly zero, and that is what makes the Gaussian special. With zero mean, the only allowed groups in the picture rule are pairs. Four points can be paired in three ways, so the fourth moment is three sigma to the fourth.",
                 [FadeIn(h), FadeIn(f0)],
                 [Create(ax.g), Create(c)],
                 Transform(c, c_n),
                 Transform(c, c_w),
                 [Transform(c, ax.curve(lambda x: g(x, 0, 1), EC)), FadeIn(core), FadeIn(t1)],
                 FadeIn(two),
                 FadeIn(f1[0][:14]),
                 still(),
                 FadeIn(f1[0][14:]),
                 FadeIn(f2),
                 FadeIn(f3),
                 hl(f3, BC),
                 FadeIn(f4),
                 FadeIn(g22))

    def sc10b_velocity(self):
        h = sec("Worked example: the velocity of a gas molecule")
        g = lambda x: np.exp(-x * x / 2) / np.sqrt(2 * PI)
        ax = Ax(-6.2, -0.4, 5.4, 2.6, (-4, 4), (0, 0.45), r"v_x/\sigma", "p", xt=(-2, 0, 2))
        c = ax.curve(g, EC)
        t0 = N("a Gaussian with zero mean; the value of its variance is derived later in the course", (-3.4, -1.6), GREY_B, 21, 6.2)
        f1 = E(r"\langle v_x\rangle=0,\qquad\langle v_x^2\rangle=\sigma^2=\frac{k_BT}{m}", (3.4, 2.4), 36, GLD)
        f2 = E(r"\text{argon, }300\,\text{K:}\quad\sigma\approx250\ \text{m/s}", (3.4, 1.2), 34)
        f3 = E(r"\langle v^2\rangle=\langle v_x^2+v_y^2+v_z^2\rangle=3\sigma^2", (3.4, 0.0), 34)
        f4 = E(r"v_{\rm rms}=\sqrt3\,\sigma\approx433\ \text{m/s}", (3.4, -1.1), 36, GF)
        f5 = E(r"\langle v_x^4\rangle=3\sigma^4\ \Rightarrow\ \text{var}(v_x^2)=3\sigma^4-\sigma^4=2\sigma^4", (-3.0, -2.6), 34, w=7)
        f6 = E(r"\epsilon=\tfrac12mv^2:\quad\langle\epsilon\rangle=\tfrac32k_BT,\quad\text{var}(\epsilon)=\tfrac32(k_BT)^2", (0, -3.4), 34, BC, 11)
        self.nar("Here is the Gaussian in physics. One velocity component of a molecule in a gas at temperature T is Gaussian with zero mean. Its variance is Boltzmann's constant times T, divided by the molecular mass. We borrow this fact now, and derive it later in the course. For argon at room temperature, sigma is about two hundred and fifty metres per second. The three components are independent, so the mean squared speed is the sum of three equal terms. The root mean square speed is therefore about four hundred and thirty three metres per second. Now ask how much the kinetic energy fluctuates. We need the average of v x to the fourth, which the pairing rule gives as three sigma to the fourth. Subtracting the square of the mean leaves a variance of two sigma to the fourth. Add the three independent directions, and multiply by the mass factors. The mean energy is three halves k T, and its variance is three halves of k T squared. So a single molecule's energy fluctuates about as much as its average value.",
                 [FadeIn(h), Create(ax.g)],
                 Create(c),
                 FadeIn(f1),
                 FadeIn(t0),
                 FadeIn(f2),
                 FadeIn(f3),
                 FadeIn(f4),
                 still(),
                 FadeIn(f5[0][:6]),
                 FadeIn(f5[0][6:]),
                 still(),
                 FadeIn(f6),
                 hl(f6, BC))

    def sc11_binom(self):
        h = sec("The binomial distribution")
        t = N("N independent trials; success with probability p, failure with q = 1 - p", (0, 2.6), WHITE, 23, 12.5)
        coins = VGroup()
        rng = np.random.RandomState(5)
        seq = [1 if r < 0.3 else 0 for r in rng.rand(10)]
        seq = [0, 1, 0, 0, 1, 0, 0, 0, 1, 0]
        for i, s in enumerate(seq):
            c = Circle(radius=0.23, color=GLD if s else GREY_B).set_fill(GLD if s else GREY_D, 0.6).move_to(P2(-6.1 + 0.56 * i, 1.6))
            coins.add(c)
        f1 = E(r"p^{n}q^{N-n}\ \text{for one order}", (-3.5, 0.7), 34)
        f2 = E(r"p_N(n)=\binom{N}{n}p^nq^{N-n}", (-3.5, -0.3), 40, GLD)
        ax = Ax(0.6, -0.5, 5.4, 2.4, (-0.6, 10.6), (0, 0.3), "n", r"p_{10}", xt=(0, 3, 6, 10), yt=(0.2,))
        bars = ax.bars(range(11), [comb(10, n) * 0.3 ** n * 0.7 ** (10 - n) for n in range(11)], EC)
        ex = E(r"N=10,\ p=0.3:\quad p_{10}(3)=120\,(0.3)^3(0.7)^7\approx0.267", (-3.4, -1.3), 30, GF)
        f3 = E(r"\tilde p_N(k)=\left(pe^{-ik}+q\right)^N", (3.3, -1.5), 36)
        f4 = E(r"\ln\tilde p_N=N\ln\tilde p_1", (3.3, -2.5), 36, GF)
        f5 = E(r"c_1=Np,\qquad c_2=Npq", (-3.4, -2.3), 36, BC)
        f6 = E(r"\text{more outcomes: }\frac{N!}{n_A!\,n_B!\cdots}\,p_A^{n_A}p_B^{n_B}\cdots", (0, -3.35), 32, PHI, 10)
        self.nar("The second distribution counts successes. Take N independent trials, each succeeding with probability p and failing with probability q. Ten biased coins with p equal to point three make a good picture. Independence means the probability of one particular sequence is a product. It has a factor p for every success and q for every failure. But many different orders give the same number n of successes. The number of orders is N choose n. Multiplying gives the binomial distribution. For ten trials with p equal to point three, the most likely count is three. Its probability is one hundred and twenty orders times those powers, about point two seven. The characteristic function is easy, because the binomial theorem sums it. It is the single trial result raised to the power N. So its logarithm is N times that of one trial. Therefore every cumulant is N times the single trial cumulant. The mean is N p, and the variance is N p q. With more than two outcomes per trial, the same counting gives the multinomial distribution. For the binomial count, the standard deviation divided by the mean falls as the number of trials grows. We will meet the same behaviour for molecules in two halves of a box. There each molecule is a trial, with probability one half of being on the left.",
                 FadeIn(h),
                 FadeIn(t),
                 FadeIn(coins),
                 still(),
                 FadeIn(f1),
                 Rotate(coins, PI, axis=UP),
                 still(),
                 still(),
                 FadeIn(f2),
                 [Create(ax.g), FadeIn(bars)],
                 [FadeIn(ex), ApplyMethod(bars[3].set_color, GF)],
                 FadeIn(f3),
                 FadeIn(f4),
                 still(),
                 [FadeIn(f5), Create(ax.vline(3, BC, 0.29))],
                 FadeIn(f6),
                 still(),
                 still(),
                 still())

    def sc12_poisson(self):
        h = sec("The Poisson distribution")
        line = Line(P2(-6.4, 1.9), P2(0.0, 1.9), color=GREY_B)
        rng = np.random.RandomState(8)
        ev = VGroup(*[Line(P2(x, 1.6), P2(x, 2.2), color=GLD, stroke_width=4) for x in [-5.7, -4.1, -3.7, -1.9, -0.6]])
        slots = VGroup(*[Line(P2(x, 1.82), P2(x, 1.98), color=GREY_B, stroke_width=2) for x in np.linspace(-6.4, 0, 65)])
        lt = E(r"\text{time }T\text{ cut into }N=T/dt\text{ slots},\quad p=\alpha\,dt", (-3.2, 1.0), 30)
        f1 = E(r"\tilde p(k)=\left[1+\alpha\,dt\,(e^{-ik}-1)\right]^{T/dt}", (3.6, 2.2), 34)
        f2 = E(r"\xrightarrow{dt\to0}\ \exp\left[\alpha T\,(e^{-ik}-1)\right]", (3.6, 1.0), 34, GF)
        f3 = E(r"c_n=\alpha T\quad\text{for every }n", (3.6, -0.1), 36, BC)
        f4 = E(r"p(M)=e^{-\alpha T}\,\frac{(\alpha T)^M}{M!}", (3.6, -1.3), 40, GLD)
        ax = Ax(-5.9, -2.9, 4.6, 2.6, (-0.6, 9.6), (0, 0.26), "M", "p", xt=(0, 3, 6, 9), yt=(0.2,))
        bars = ax.bars(range(10), [np.exp(-3) * 3 ** m / factorial(m) for m in range(10)], EC)
        ex = E(r"\alpha=2/\text{s},\ T=1.5\ \text{s}:\ p(0)=e^{-3}\approx0.050,\ p(3)\approx0.224", (2.9, -2.5), 30, w=6.6)
        ex2 = N("illustrative source", (3.6, -3.3), GREY_B, 20)
        self.nar("The third distribution describes rare events that happen at random times. Think of clicks from a weak radioactive source. Events occur at a constant average rate alpha, independently of one another. Cut a time T into many tiny slots of length d t. Each slot holds one event with probability alpha d t, and usually none. That is a binomial problem with very many trials and a tiny success probability. Its characteristic function is the single slot factor raised to the number of slots. As the slots shrink, this becomes an exponential. Its logarithm is alpha T times the quantity e to the minus i k, minus one. Expanding that exponential shows that every cumulant equals alpha T. So the mean and the variance of the count are equal. Writing out the exponential in powers of e to the minus i k gives the probability of M events. Here is the case of three expected events. The chance of hearing no click at all is about five percent. The chance of exactly three is about twenty two percent.",
                 [FadeIn(h), Create(line)],
                 FadeIn(ev),
                 still(),
                 FadeIn(slots),
                 FadeIn(lt),
                 still(),
                 FadeIn(f1),
                 FadeIn(f2),
                 still(),
                 FadeIn(f3),
                 hl(f3, BC),
                 FadeIn(f4),
                 [Create(ax.g), FadeIn(bars)],
                 [FadeIn(ex), FadeIn(ex2), ApplyMethod(bars[0].set_color, BC)],
                 ApplyMethod(bars[3].set_color, GF))

    def sc13_joint(self):
        h = sec("Several random variables: joint, marginal, conditional")
        rng = np.random.RandomState(4)
        xy = rng.multivariate_normal([0, 0], [[1, 0.8], [0.8, 1]], 500)
        ax = Ax(-6.2, -2.3, 4.2, 4.2, (-3.5, 3.5), (-3.5, 3.5), "x_1", "x_2")
        cloud = VGroup(*[Dot(ax.pt(a, b), radius=0.03, color=EC) for a, b in xy if abs(a) < 3.4 and abs(b) < 3.4])
        strip = Rectangle(width=4.2 * 0.5 / 7, height=4.2, stroke_width=0).set_fill(GLD, 0.3).move_to(ax.pt(1.25, 0))
        sl = VGroup(*[Dot(ax.pt(a, b), radius=0.045, color=GLD) for a, b in xy if 1.0 < a < 1.5])
        f1 = E(r"p(x_1,x_2)\,dx_1dx_2", (3.1, 2.5), 36, GLD)
        f2 = E(r"\int p(x_1,x_2)\,dx_1dx_2=1", (3.1, 1.6), 34)
        f3 = E(r"p(x_1)=\int p(x_1,x_2)\,dx_2", (3.1, 0.5), 34, EC)
        f4 = E(r"p(x_2\,|\,x_1)=\frac{p(x_1,x_2)}{p(x_1)}", (3.1, -0.8), 38, GF)
        f5 = E(r"\text{independent: }p(x_1,x_2)=p(x_1)\,p(x_2)", (3.1, -2.0), 34)
        f6 = E(r"\text{then }p(x_2|x_1)=p(x_2)", (3.1, -2.9), 34, GREY_B)
        lab = N("500 simulated pairs", (-4.1, -3.2), GREY_B, 20)
        self.nar("Physics usually involves many random variables at once, such as the three components of a velocity. They are described by a joint density. It gives the probability of finding every variable in its own small interval together. It is normalized over all the variables. Here are five hundred simulated pairs. The cloud is tilted, so large x one tends to come with large x two. Sometimes we care about only one variable. Integrate the joint density over the other, and what remains is the unconditional, or marginal, density. Sometimes we know one value and ask about the other. Then keep only the points in a thin slice. Inside that slice, the values of x two cluster higher than usual. This is the conditional density. It equals the joint density divided by the marginal density of what we know. The division simply renormalizes the slice to one. Two variables are independent if the joint density factorizes. Then knowing x one tells us nothing about x two.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(f1),
                 still(),
                 FadeIn(f2),
                 [FadeIn(cloud), FadeIn(lab)],
                 still(),
                 still(),
                 FadeIn(f3),
                 still(),
                 [FadeIn(strip), FadeIn(sl), ApplyMethod(cloud.set_opacity, 0.3)],
                 still(),
                 FadeIn(f4),
                 hl(f4, GF),
                 still(),
                 FadeIn(f5),
                 FadeIn(f6))

    def sc13b_bayes(self):
        h = sec("Worked example: conditional probability the right way round")
        rng = np.random.RandomState(7)
        ill = [REDc] * 20
        well = [GLD] * 99 + [GREY_D] * 1881
        rng.shuffle(well)
        cells = VGroup()
        flagged = VGroup()
        for k, col in enumerate(ill + list(well)):
            sq = Square(0.066, stroke_width=0).set_fill(col, 1).move_to(P2(-6.35 + 0.122 * (k % 50), 2.55 - 0.088 * (k // 50)))
            cells.add(sq)
            if col is GLD:
                flagged.add(sq)
        t = N("2000 people: red are ill, gold are healthy but test positive", (-3.3, -1.4), GREY_B, 20, 6.4)
        f0 = E(r"p(\text{ill})=0.01", (3.3, 2.4), 36, BC)
        f1 = E(r"p(+\,|\,\text{ill})=0.99,\qquad p(+\,|\,\text{healthy})=0.05", (3.3, 1.4), 32)
        f2 = E(r"p(\text{ill}|+)=\frac{p(+|\text{ill})\,p(\text{ill})}{p(+)}", (3.3, 0.0), 36, GLD)
        f3 = E(r"p(+)=0.99(0.01)+0.05(0.99)=0.0594", (3.3, -1.3), 32)
        f4 = E(r"p(\text{ill}|+)=\frac{0.0099}{0.0594}\approx0.17", (3.3, -2.4), 38, GF)
        f5 = N("numbers are illustrative", (-3.3, -2.2), GREY_B, 20)
        self.nar("Conditional probabilities are easy to read the wrong way round, so here is a worked case. Suppose one person in a hundred has a certain illness. A test detects it in ninety nine percent of ill people. It also wrongly flags five percent of healthy people. A person tests positive. How likely is it that they are ill? The joint probability can be factorized in either order. Equating the two orders gives Bayes' theorem. The denominator is the total probability of a positive result, from the ill and from the healthy. It comes to about six percent. So the answer is only about one in six. The picture shows why. The healthy group is so large that its few false alarms outnumber the true detections.",
                 [FadeIn(h), FadeIn(cells), FadeIn(t), FadeIn(f5)],
                 FadeIn(f0),
                 FadeIn(f1[0][:11]),
                 FadeIn(f1[0][11:]),
                 still(),
                 still(),
                 still(),
                 FadeIn(f2),
                 FadeIn(f3),
                 hl(f3, GLD),
                 FadeIn(f4),
                 still(),
                 Indicate(flagged, color=GLD, scale_factor=1.08))

    def sc14_cov(self):
        h = sec("Joint cumulants and covariance")
        f1 = E(r"\tilde p(k_1,k_2)=\left\langle e^{-i(k_1x_1+k_2x_2)}\right\rangle", (0, 2.6), 36, GLD, 9)
        f2 = E(r"\langle x_1^{n_1}x_2^{n_2}\rangle_c:\ \text{coefficients in }\ln\tilde p", (0, 1.7), 34, w=9)
        d1 = cluster([[0, 1]], (-5.4, 0.6))
        d2 = cluster([[0], [1]], (-3.9, 0.6))
        l1 = VGroup(*[E(s, (x, 0.1), 28, GREY_B) for s, x in [("1", -5.4), ("2", -5.06), ("1", -3.9), ("2", -3.38)]])
        f3 = E(r"\langle x_1x_2\rangle_c=\langle x_1x_2\rangle-\langle x_1\rangle\langle x_2\rangle", (1.8, 0.5), 36, GF)
        f4 = N("this is the covariance: zero for independent variables", (0, -0.5), WHITE, 23, 11)
        ax = Ax(-5.8, -3.3, 3.6, 2.1, (-1.2, 1.2), (0, 1.2), "x", "y")
        par = ax.curve(lambda x: x * x, EC, -1, 1)
        f5 = E(r"x\ \text{uniform on }(-1,1),\quad y=x^2", (2.0, -1.5), 34)
        f6 = E(r"\langle xy\rangle-\langle x\rangle\langle y\rangle=\langle x^3\rangle-0=0", (2.0, -2.4), 34)
        f7 = N("zero covariance, yet y is fixed by x", (2.0, -3.3), BC, 23, 8)
        self.nar("Moments and cumulants carry over to many variables. The joint characteristic function uses one wave number for each variable. Its expansion gives joint moments, and the expansion of its logarithm gives joint cumulants. The picture rule still works, but now the points carry labels. A product of x one and x two is one group of two, or two groups of one. So the joint second cumulant is the average of the product, minus the product of the averages. This is called the covariance. If the variables are independent, the logarithm splits into separate pieces. Then every mixed cumulant vanishes. The converse is false, and the difference matters. Let x be uniform between minus one and one, and let y be its square. The covariance is the average of x cubed, which is zero by symmetry. Yet y is completely determined by x. Zero covariance only rules out a linear trend.",
                 [FadeIn(h)],
                 FadeIn(f1),
                 FadeIn(f2),
                 [FadeIn(d1), FadeIn(d2), FadeIn(l1)],
                 still(),
                 FadeIn(f3),
                 FadeIn(f4),
                 still(),
                 still(),
                 still(),
                 [Create(ax.g), Create(par), FadeIn(f5)],
                 FadeIn(f6),
                 FadeIn(f7),
                 still())

    def sc15_wick(self):
        h = sec("The multivariate Gaussian and Wick's theorem")
        f0 = E(r"p(\mathbf{x})=\frac{1}{\sqrt{(2\pi)^N\det C}}\exp\left[-\tfrac12\sum_{m,n}(C^{-1})_{mn}(x_m-\lambda_m)(x_n-\lambda_n)\right]", (0, 2.5), 34, GLD, 12)
        f1 = E(r"\tilde p(\mathbf{k})=\exp\left[-i\sum_m k_m\lambda_m-\tfrac12\sum_{m,n}C_{mn}k_mk_n\right]", (0, 1.2), 34, w=12)
        f2 = E(r"\langle x_m\rangle_c=\lambda_m,\quad\langle x_mx_n\rangle_c=C_{mn},\quad\text{all higher}=0", (0, 0.1), 34, GF, 12)
        ax = Ax(-6.0, -3.4, 2.6, 2.6, (-3, 3), (-3, 3))
        ell = VGroup()
        for c, r in [(0.0, 1), (0.0, 2), (0.8, 1), (0.8, 2)]:
            w, v = np.linalg.eigh(np.array([[1, c], [c, 1]]))
            ell.add(VMobject(color=EC if r == 1 else PHI).set_points_as_corners([ax.pt(*(r * v @ (np.sqrt(w) * [np.cos(t), np.sin(t)]))) for t in np.linspace(0, TAU, 120)]))
        lab0 = E(r"C_{12}=0", (-2.3, -2.0), 30)
        lab1 = E(r"C_{12}=0.8", (-2.3, -2.0), 30)
        f3 = E(r"\text{zero means: }\langle x_1x_2x_3x_4\rangle=", (2.4, -1.2), 34)
        f4 = E(r"C_{12}C_{34}+C_{13}C_{24}+C_{14}C_{23}", (2.4, -2.1), 36, RHO)
        pr = VGroup(cluster([[0, 1], [2, 3]], (0.0, -3.1)), cluster([[0, 2], [1, 3]], (2.1, -3.1)), cluster([[0, 3], [1, 2]], (4.2, -3.1)))
        self.nar("The Gaussian also has a many variable form. The exponent is a quadratic form, built from a symmetric matrix C. Its inverse appears in the density, and the determinant of C fixes the normalization. Its characteristic function is again the exponential of a polynomial of degree two. Reading off the logarithm, the lambdas are the means and C is the matrix of covariances. All higher cumulants vanish. With no covariance, the contours of equal density are circles here. A positive covariance stretches them into tilted ellipses. For a Gaussian, zero covariance really does imply independence, because the density then factorizes. Now set all the means to zero. In the picture rule only pairs survive. So the average of an odd number of factors is zero. An average of four factors is the sum over the three ways of pairing them. This is Wick's theorem, and it is used all over physics.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(f0),
                 FadeIn(f1),
                 FadeIn(f2),
                 hl(f2, GF),
                 [Create(ax.g), Create(ell[0]), Create(ell[1]), FadeIn(lab0)],
                 [Transform(ell[0], ell[2]), Transform(ell[1], ell[3]), ReplacementTransform(lab0, lab1)],
                 still(),
                 FadeIn(f3),
                 FadeIn(pr),
                 still(),
                 FadeIn(f4),
                 still())

    def sc15b_speed(self):
        h = sec("Worked example: the distribution of molecular speeds")
        ax = Ax(-6.2, -2.4, 5.4, 3.8, (0, 4.5), (0, 0.65), r"v/\sigma", "p(v)", xt=(1, 2, 3, 4), yt=(0.3, 0.6))
        f = lambda v: np.sqrt(2 / PI) * v * v * np.exp(-v * v / 2)
        c = ax.curve(f, EC, sw=4)
        par = ax.curve(lambda v: np.sqrt(2 / PI) * v * v, GF, 0, 0.9)
        ex = ax.curve(lambda v: 0.6 * np.exp(-v * v / 2), BC)
        strip = ax.area(f, 2.0, 2.25, GLD, 0.8)
        v1 = ax.vline(np.sqrt(2), GLD, 0.6)
        f1 = E(r"p(\mathbf v)=\frac{1}{(2\pi\sigma^2)^{3/2}}\,e^{-v^2/2\sigma^2}", (3.4, 2.4), 36, BC)
        f2 = E(r"v=|\mathbf v|:\quad\text{collect the shell }4\pi v^2\,dv", (3.4, 1.2), 34)
        f3 = E(r"p(v)=\frac{4\pi v^2}{(2\pi\sigma^2)^{3/2}}\,e^{-v^2/2\sigma^2}", (3.4, 0.0), 36, EC)
        f4 = E(r"v_{\rm most\ probable}=\sqrt2\,\sigma", (3.4, -1.3), 34, GLD)
        f5 = E(r"\langle v\rangle=\sqrt{8/\pi}\,\sigma,\qquad v_{\rm rms}=\sqrt3\,\sigma", (3.4, -2.3), 34, GF)
        f6 = E(r"\text{argon, 300 K: }353,\ 399,\ 433\ \text{m/s}", (3.4, -3.3), 32)
        jl = N("joint density (rescaled)", (-2.9, 0.6), BC, 20, 4)
        self.nar("We can now combine three tools, joint densities, independence and change of variables. The three velocity components are independent Gaussians of equal width. So their joint density is the product, which depends only on the speed. It is largest at zero velocity. What is the density of the speed itself? All velocities with speed between v and v plus d v fill a thin spherical shell. The volume of that shell is four pi v squared d v. Multiply the joint density by it, and we have the distribution of speeds. Near zero it rises like v squared, because there is hardly any room there. At large speed the exponential wins. The peak is at square root two sigma. The mean speed is a little higher, and the root mean square speed higher still. For argon at room temperature these are about three hundred and fifty, four hundred, and four hundred and thirty metres per second.",
                 [FadeIn(h), Create(ax.g)],
                 still(),
                 FadeIn(f1),
                 [Create(ex), FadeIn(jl)],
                 FadeIn(f2[0][:4]),
                 [FadeIn(strip), FadeIn(f2[0][4:])],
                 still(),
                 [FadeIn(f3), FadeOut(ex), FadeOut(jl), Create(c)],
                 [FadeOut(strip), Create(par)],
                 still(),
                 [FadeOut(par), Create(v1), FadeIn(f4)],
                 FadeIn(f5),
                 FadeIn(f6))

    def sc16_sums(self):
        h = sec("Sums of random variables")
        f0 = E(r"X=x_1+x_2+\dots+x_N", (0, 2.6), 40, GLD)
        f1 = E(r"\tilde p_X(k)=\left\langle e^{-ik\sum x_i}\right\rangle=\tilde p(k_1=k,\dots,k_N=k)", (0, 1.6), 34, w=11)
        f2 = E(r"\langle X\rangle_c=\sum_i\langle x_i\rangle_c", (-3.4, 0.4), 36)
        f3 = E(r"\langle X^2\rangle_c=\sum_{i,j}\langle x_ix_j\rangle_c", (3.4, 0.4), 36, GF)
        cells = VGroup()
        for i in range(5):
            for j in range(5):
                col = GF if i == j else GREY_D
                cells.add(Square(0.4, color=GREY_B, stroke_width=1.5).set_fill(col, 0.7 if i == j else 0.2).move_to(P2(2.6 + 0.42 * j, -0.8 - 0.42 * i)))
        t = N("independent: only the diagonal survives", (-2.6, -1.0), WHITE, 23)
        f4 = E(r"\text{independent, identical:}\quad\langle X^n\rangle_c=N\,\langle x^n\rangle_c", (-2.6, -1.9), 34, BC)
        f5 = E(r"\text{mean}\propto N,\qquad\text{spread}\propto\sqrt N", (-2.6, -2.9), 36)
        self.nar("Much of statistical mechanics adds up enormous numbers of contributions, such as the energies of many molecules. So consider a sum X of N random variables. Its characteristic function is the joint one with all the wave numbers set equal. Taking the logarithm and matching powers of k gives the cumulants of the sum. The mean of the sum is the sum of the means, always. The variance of the sum is the sum of all entries of the covariance matrix. Think of it as a table with N rows and N columns. If the variables are independent, every entry off the diagonal is zero. If they also share one distribution, each cumulant of the sum is N times that of one variable. So the mean grows like N. The standard deviation grows only like the square root of N. Relative to the mean, the fluctuations therefore shrink as one over the square root of N.",
                 [FadeIn(h)],
                 FadeIn(f0),
                 FadeIn(f1),
                 still(),
                 FadeIn(f2),
                 FadeIn(f3),
                 FadeIn(cells),
                 [FadeIn(t), ApplyMethod(VGroup(*[q for k, q in enumerate(cells) if k % 6]).set_opacity, 0.08)],
                 FadeIn(f4),
                 FadeIn(f5[0][:6]),
                 FadeIn(f5[0][6:]),
                 hl(f5, BC))

    def sc16b_dice(self):
        h = sec("Worked example: the sum of two dice")
        dd = VGroup(die((-5.2, 2.2), 3, 0.9, EC), die((-3.8, 2.2), 5, 0.9, GF))
        ax = Ax(-6.2, -1.8, 5.6, 2.9, (1, 13), (0, 0.2), "X", "p", xt=(2, 4, 7, 10, 12), yt=(0.1,))
        ways = [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
        bars = ax.bars(range(2, 13), [w / 36 for w in ways], EC, 0.7)
        f1 = E(r"p(X)=\sum_{x}p(x)\,p(X-x)", (3.3, 2.3), 38, GLD)
        f2 = E(r"p(7)=\tfrac{6}{36},\qquad p(2)=\tfrac1{36}", (3.3, 1.1), 36)
        f3 = E(r"\langle X\rangle=3.5+3.5=7", (3.3, -0.1), 36, GF)
        f4 = E(r"\text{var}(X)=\tfrac{35}{12}+\tfrac{35}{12}=\tfrac{35}{6}\approx5.83", (3.3, -1.2), 36, GF)
        f5 = E(r"\tilde p_X(k)=\tilde p_1(k)^2", (3.3, -2.4), 38, BC)
        t = N("flat plus flat gives a triangle: already more peaked in the middle", (-3.4, -3.0), WHITE, 22, 6.4)
        self.nar("A small case shows how a sum behaves. Roll two dice and add them. To get a total X, the first die shows x and the second must supply the rest. Summing over x gives a convolution of the two distributions. A total of seven can happen in six ways, and a total of two in only one. The bars form a triangle. Two flat distributions have already produced a peak in the middle. The mean of the total is seven, the sum of the two means. The variance is thirty five over six, the sum of the two variances. In Fourier space the convolution becomes a simple product, so the logarithms add. That is the reason cumulants add.",
                 [FadeIn(h), FadeIn(dd)],
                 still(),
                 still(),
                 FadeIn(f1),
                 FadeIn(f2),
                 [Create(ax.g), FadeIn(bars)],
                 FadeIn(t),
                 FadeIn(f3),
                 FadeIn(f4),
                 FadeIn(f5),
                 hl(f5, BC))

    def sc17_clt(self):
        h = sec("The central limit theorem")
        f0 = E(r"y=\frac{X-N c_1}{\sqrt N}", (3.4, 2.4), 40, GLD)
        f1 = E(r"\langle y\rangle_c=0,\quad\langle y^2\rangle_c=c_2", (3.4, 1.2), 34)
        f2 = E(r"\langle y^n\rangle_c=\frac{N\,c_n}{N^{n/2}}=c_n\,N^{1-n/2}\to0\quad(n\ge3)", (3.4, 0.0), 34, GF)
        f3 = E(r"p(y)\to\frac{1}{\sqrt{2\pi c_2}}\,e^{-y^2/2c_2}", (3.4, -1.3), 38, BC)

        def pdf(n):
            def f(y):
                x = n + np.sqrt(n) * y
                return 0.0 if x <= 0 else np.exp(0.5 * np.log(n) + (n - 1) * np.log(x) - x - lgamma(n))
            return f
        ax = Ax(-6.2, -1.9, 5.6, 4.0, (-3.5, 4.5), (0, 1.05), "y", "p(y)", xt=(-2, 0, 2, 4), yt=(0.5, 1))
        c = ax.curve(pdf(1), EC)
        gauss = DashedVMobject(ax.curve(lambda y: np.exp(-y * y / 2) / np.sqrt(2 * PI), BC), num_dashes=50)
        labs = [E(r"N=%d" % n, (-2.0, 1.4), 34, EC) for n in (1, 2, 5, 30)]
        t = N("sum of N exponential variables (exact densities), shifted and rescaled", (-3.4, -2.8), GREY_B, 20)
        f4 = N("assumed here: finite cumulants, and independence or only weak correlations", (2.8, -3.0), WHITE, 22, 6.8)
        self.nar("Now comes the central result. Subtract the mean from the sum, and divide by the square root of N. The new variable y has zero mean. Its variance equals that of a single term, whatever N is. Its higher cumulants are the single ones times N, divided by N to the power n over two. For n of three or more that power of N is negative. So all higher cumulants die away as N grows. Only the Gaussian has nothing beyond its second cumulant. So the density of y approaches a Gaussian, whatever the original distribution was. Watch it happen with a very lopsided starting point, the exponential density. One term is nothing like a bell. Two terms already develop a peak. Five terms look roughly bell shaped, with a visible lean. By thirty terms the curve nearly sits on the dashed Gaussian. This simple argument assumes that all the cumulants are finite. It also needs terms that are independent, or at most weakly correlated.",
                 [FadeIn(h)],
                 FadeIn(f0),
                 FadeIn(f1[0][:5]),
                 FadeIn(f1[0][5:]),
                 FadeIn(f2),
                 hl(f2, GF),
                 still(),
                 still(),
                 FadeIn(f3),
                 [Create(ax.g), FadeIn(t)],
                 [Create(c), FadeIn(labs[0])],
                 [Transform(c, ax.curve(pdf(2), EC)), ReplacementTransform(labs[0], labs[1])],
                 [Transform(c, ax.curve(pdf(5), EC)), ReplacementTransform(labs[1], labs[2])],
                 [Transform(c, ax.curve(pdf(30), EC)), ReplacementTransform(labs[2], labs[3]), Create(gauss)],
                 FadeIn(f4),
                 still())

    def sc18_walk(self):
        h = sec("Worked example: ten thousand coin tosses")
        rng = np.random.RandomState(3)
        ax = Ax(-6.2, -2.6, 5.6, 4.6, (0, 10000), (-250, 250), "N", "X", xt=(5000, 10000), yt=(-200, -100, 100, 200))
        zero = Line(ax.pt(0, 0), ax.pt(10000, 0), color=GREY_D)
        walks = VGroup()
        for col in (EC, GF, PHI, RHO, BC):
            s = np.cumsum(rng.choice([-1, 1], 10000))
            walks.add(VMobject(color=col, stroke_width=2).set_points_as_corners([ax.pt(i, s[i]) for i in range(0, 10000, 40)]))
        env = VGroup(ax.curve(lambda n: 2 * np.sqrt(n), WHITE, sw=3), ax.curve(lambda n: -2 * np.sqrt(n), WHITE, sw=3))
        f1 = E(r"x_i=\pm1,\quad c_1=0,\quad c_2=1", (3.5, 2.4), 36)
        f2 = E(r"\langle X\rangle=0,\qquad\sigma_X=\sqrt N=100", (3.5, 1.3), 36, GF)
        f3 = E(r"\text{prob}(|X|>200)\approx\text{prob}(|z|>2)\approx0.046", (3.5, 0.1), 32)
        f4 = E(r"\frac{\sigma_X}{N}=\frac{1}{\sqrt N}=0.01", (3.5, -1.3), 38, BC)
        f5 = E(r"N=10^{22}:\quad\frac{1}{\sqrt N}=10^{-11}", (3.5, -2.7), 36, GLD)
        t = N("white: plus and minus two standard deviations", (-3.4, -3.3), GREY_B, 20)
        self.nar("Here is the theorem at work. Toss a fair coin ten thousand times, adding one for heads and subtracting one for tails. Each term has zero mean and unit variance. So the total has zero mean, and a standard deviation equal to the square root of ten thousand, which is one hundred. These are five simulated histories of the running total. They wander, but mostly stay inside the white curves at two standard deviations. The chance of ending more than two hundred away from zero is about five percent. The largest possible total is ten thousand, yet we rarely see even three percent of it. Relative to the number of tosses, the typical deviation is only one percent. For ten to the twenty two molecules, the same ratio is one part in a hundred billion. That is why thermodynamic quantities look perfectly steady.",
                 [FadeIn(h), Create(ax.g), Create(zero)],
                 still(),
                 FadeIn(f1),
                 FadeIn(f2),
                 cont(LaggedStart(*[Create(w) for w in walks], lag_ratio=0.15), 4.5),
                 [Create(env), FadeIn(t)],
                 FadeIn(f3),
                 still(),
                 FadeIn(f4),
                 FadeIn(f5),
                 still())

    def sc18b_cheb(self):
        h = sec("A bound that holds for every distribution")
        f0 = E(r"\sigma^2=\int(x-\mu)^2p\,dx\ \ge\int_{|x-\mu|>n\sigma}(x-\mu)^2p\,dx", (0, 2.5), 34, w=12)
        f1 = E(r"\sigma^2\ge n^2\sigma^2\,\text{prob}(|x-\mu|>n\sigma)", (0, 1.3), 36)
        f2 = E(r"\text{prob}(|x-\mu|>n\sigma)\le\frac1{n^2}", (0, 0.1), 40, GLD)
        g = lambda x: np.exp(-x * x / 2) / np.sqrt(2 * PI)
        ax = Ax(-6.3, -3.0, 4.4, 2.0, (-4, 4), (0, 0.45), "", "", xt=(-2, 0, 2))
        c = ax.curve(g, EC)
        tails = VGroup(ax.area(g, -4, -2, BC, 0.9), ax.area(g, 2, 4, BC, 0.9))
        f3 = E(r"n=2:\ \text{bound }0.25,\quad\text{Gaussian }0.046", (3.2, -1.3), 34)
        f4 = E(r"\text{sample mean }\bar x:\ \ \text{prob}(|\bar x-\mu|>\delta)\le\frac{\sigma^2}{N\delta^2}\to0", (3.1, -2.7), 32, GF, 6.6)
        self.nar("The central limit theorem describes the shape, but a simpler bound needs almost no assumptions. Start from the variance, the average squared distance from the mean mu. Keep only the outcomes farther than n standard deviations, which can only lower the integral. In that region the squared distance is at least n squared sigma squared. Cancelling sigma squared gives Chebyshev's inequality. The chance of being more than n standard deviations away is at most one over n squared. It is often generous. For two standard deviations it allows a quarter, while a Gaussian gives under five percent. But it holds for every distribution with a finite variance. Apply it to the average of N independent measurements, whose variance is sigma squared over N. The chance of missing the true mean by more than any fixed amount goes to zero. This is the law of large numbers. It is why repeating a measurement, or averaging over many molecules, works.",
                 FadeIn(h),
                 FadeIn(f0[0][:10]),
                 FadeIn(f0[0][10:]),
                 FadeIn(f1),
                 still(),
                 FadeIn(f2),
                 hl(f2, GLD),
                 [Create(ax.g), Create(c), FadeIn(tails), FadeIn(f3)],
                 still(),
                 FadeIn(f4),
                 still(),
                 hl(f4, GF),
                 still())

    def sc19_large(self):
        h = sec("Rules for large numbers")
        r1 = E(r"\text{intensive: }\mathcal O(N^0)\quad (T,\ P)", (-3.3, 2.5), 34, EC)
        r2 = E(r"\text{extensive: }\mathcal O(N)\quad (E,\ S,\ V)", (-3.3, 1.7), 34, GF)
        r3 = E(r"\text{exponential: }\mathcal O(e^{N\phi})\quad(\text{counts of states})", (-3.3, 0.9), 34, BC)
        f1 = E(r"\mathcal S=\sum_{i=1}^{M}\mathcal E_i,\qquad\mathcal E_i\sim e^{N\phi_i},\qquad M\sim N^{p}", (0, -0.3), 36, GLD, 11)
        f2 = E(r"\mathcal E_{\max}\le\mathcal S\le M\,\mathcal E_{\max}", (0, -1.3), 36)
        f3 = E(r"\phi_{\max}\le\frac{\ln\mathcal S}{N}\le\phi_{\max}+\frac{p\ln N}{N}", (0, -2.4), 36)
        f4 = E(r"\ln\mathcal S\simeq N\phi_{\max}", (0, -3.35), 38, GF)
        ax = Ax(1.2, 0.8, 4.6, 1.8, (0, 6), (0, 1.05), "i", r"\mathcal E_i/\mathcal E_{max}")
        phi = [0.6, 0.7, 1.0, 0.9, 0.5]
        b20 = ax.bars(range(1, 6), [np.exp(20 * (p - 1)) for p in phi], EC, 0.6)
        b200 = ax.bars(range(1, 6), [np.exp(200 * (p - 1)) for p in phi], EC, 0.6)
        b1 = ax.bars(range(1, 6), [np.exp(2 * (p - 1)) for p in phi], EC, 0.6)
        lab = [E(r"N=%d" % n, (4.9, 2.4), 30) for n in (2, 20, 200)]
        self.nar("When N is as large as in a gas, mathematics simplifies in a remarkable way. Quantities come in three sizes. Intensive ones, like temperature and pressure, do not grow with N. Extensive ones, like energy and volume, grow in proportion to N. Counts of possibilities grow exponentially with N. Now add up a modest number M of exponentially large positive terms, with different rates. M grows only like a power of N. The sum is at least as large as its largest term. It is at most M times that term. Take the logarithm and divide by N. The correction, from the number of terms, behaves like the logarithm of N over N, which goes to zero. So the logarithm of the sum is fixed by the largest term alone. The bars show it, with each term divided by the largest. At small N all the terms matter. At N of twenty, one term already stands out. At N of two hundred, the others are invisible.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(r1),
                 FadeIn(r2),
                 FadeIn(r3),
                 FadeIn(f1),
                 hl(f1[0][-4:], GLD),
                 FadeIn(f2[0][:8]),
                 FadeIn(f2[0][8:]),
                 FadeIn(f3),
                 still(),
                 FadeIn(f4),
                 [Create(ax.g), FadeIn(b1), FadeIn(lab[0])],
                 still(),
                 [Transform(b1, b20), ReplacementTransform(lab[0], lab[1])],
                 [Transform(b1, b200), ReplacementTransform(lab[1], lab[2])])

    def sc20_saddle(self):
        h = sec("Saddle point integration and Stirling's formula")
        f1 = E(r"\mathcal I=\int dx\,e^{N\phi(x)}", (3.4, 2.5), 38, GLD)
        f2 = E(r"\phi(x)\approx\phi(x_m)-\tfrac12|\phi''(x_m)|\,(x-x_m)^2", (3.4, 1.4), 32)
        f3 = E(r"\mathcal I\approx e^{N\phi(x_m)}\sqrt{\frac{2\pi}{N|\phi''(x_m)|}}", (3.4, 0.2), 36, GF)
        f4 = E(r"N!=\int_0^\infty dx\,x^N e^{-x}", (3.4, -1.1), 36)
        f5 = E(r"x_m=N,\qquad\text{width}\sim\sqrt N", (3.4, -2.0), 34)
        f6 = E(r"\ln N!\approx N\ln N-N+\tfrac12\ln(2\pi N)", (3.4, -3.0), 36, BC)
        ax = Ax(-6.2, -0.3, 5.2, 2.2, (0, 2.5), (0, 1.1), r"x/N", "", xt=(1, 2))
        f = lambda n: (lambda t: 0.0 if t <= 0 else np.exp(n * (np.log(t) - t + 1)))
        c = ax.curve(f(5), EC)
        lab = [E(r"N=%d" % n, (-1.8, 1.5), 30, EC) for n in (5, 50, 500)]
        yl = N("integrand, scaled to peak 1", (-4.4, 2.5), GREY_B, 20, 4.5)
        t1 = E(r"N=10:\ \ \ln 10!\approx15.104", (-3.4, -1.3), 32)
        t2 = E(r"N\ln N-N\approx13.026", (-3.4, -2.1), 32, GREY_B)
        t3 = E(r"\text{with the last term: }15.096", (-3.4, -2.9), 32, GF)
        self.nar("The same idea works for integrals of exponentials. The integrand is sharply peaked at the point x m where phi is largest. Near a maximum the slope vanishes, so phi is a downward parabola. Keep that parabola, and what remains is a Gaussian integral. The result is the peak value times a modest width factor. This is called the saddle point method. Its most famous use gives the factorial of a large number. N factorial can be written as this integral of x to the N times e to the minus x. The integrand peaks at x equals N. Measured in units of N, the peak becomes ever narrower as N grows. Applying the method gives Stirling's formula. The first two terms grow with N, and they are usually all we keep. Check it at only N equals ten. The exact logarithm is fifteen point one zero four. The two leading terms give only thirteen point zero three. Adding the width term brings it to fifteen point zero nine six.",
                 [FadeIn(h), FadeIn(f1)],
                 still(),
                 FadeIn(f2),
                 still(),
                 FadeIn(f3),
                 hl(f3, GF),
                 still(),
                 FadeIn(f4),
                 [Create(ax.g), Create(c), FadeIn(lab[0]), FadeIn(f5), FadeIn(yl)],
                 [Transform(c, ax.curve(f(500), EC)), ReplacementTransform(lab[0], lab[2])],
                 FadeIn(f6),
                 still(),
                 FadeIn(t1),
                 still(),
                 FadeIn(t2),
                 FadeIn(t3))

    def sc21_messages(self):
        h = sec("Information: how long must a message be?")
        msg = VGroup(*[pill(ch, c, 0.6, 0.6, 24) for ch, c in zip("AABACADABAAB", [EC, EC, GF, EC, PHI, EC, RHO, EC, GF, EC, EC, GF])])
        msg.arrange(RIGHT, buff=0.12).move_to(P2(0, 2.4))
        f1 = E(r"N\ \text{characters from an alphabet of }M", (-3.3, 1.3), 32)
        f2 = E(r"M^N\ \text{messages}\ \Rightarrow\ N\log_2 M\ \text{bits}", (-3.3, 0.4), 34, GF)
        f3 = E(r"\text{if letter }i\text{ appears }N_i=p_iN\text{ times}", (-3.3, -0.8), 32)
        f4 = E(r"g=\frac{N!}{\prod_i N_i!}", (-3.3, -1.9), 40, GLD)
        f5 = E(r"\ln g\approx-N\sum_ip_i\ln p_i", (3.4, 1.3), 38, BC)
        f6 = E(r"\text{bits per character}=-\sum_ip_i\log_2p_i", (3.4, 0.2), 34)
        t = E(r"p=\left(\tfrac12,\tfrac14,\tfrac18,\tfrac18\right):\quad 1.75\ \text{bits}<2\ \text{bits}", (3.4, -1.0), 32, GF)
        codes = VGroup(*[pill(s, c, 2.0, 0.55, 22) for s, c in [("A  →  0", EC), ("B  →  10", GF), ("C  →  110", PHI), ("D  →  111", RHO)]])
        for i, c in enumerate(codes):
            c.move_to(P2(2.3 + 2.2 * (i % 2), -2.2 - 0.75 * (i // 2)))
        self.nar("The counting we just did has a second meaning, in terms of information. Suppose we send a message of N characters, drawn from an alphabet of M letters. There are M to the N possible messages. To label all of them in binary takes N times the base two logarithm of M bits. But suppose we know how often each letter occurs. Then only messages with those frequencies need labels. Their number is a multinomial coefficient, which is smaller than M to the N. Apply Stirling's formula to every factorial. The terms linear in N cancel, leaving minus N times the sum of p log p. So each character now needs only minus the sum of p log two p bits. Take four letters with probabilities one half, one quarter, one eighth and one eighth. They need one point seven five bits each, instead of two. A code with short words for common letters actually achieves this.",
                 [FadeIn(h), FadeIn(msg)],
                 FadeIn(f1),
                 FadeIn(f2[0][:10]),
                 FadeIn(f2[0][10:]),
                 FadeIn(f3),
                 still(),
                 FadeIn(f4),
                 still(),
                 FadeIn(f5),
                 FadeIn(f6),
                 FadeIn(t[0][:12]),
                 FadeIn(t[0][12:]),
                 FadeIn(codes))

    def sc22_entropy(self):
        h = sec("Entropy of a probability distribution")
        f1 = E(r"S=-\sum_{i=1}^{M}p_i\ln p_i=-\langle\ln p_i\rangle", (0, 2.5), 40, GLD, 9)
        axes = [Ax(x, -1.0, 3.2, 2.2, (0, 7), (0, 1.05)) for x in (-6.2, -1.7, 2.8)]
        dists = [[1, 0, 0, 0, 0, 0], [1 / 6] * 6, [0.5, 0.25, 0.1, 0.07, 0.05, 0.03]]
        dists[0] = [0, 0, 1, 0, 0, 0]
        bars = [a.bars(range(1, 7), d, c, 0.7) for a, d, c in zip(axes, dists, [BC, GF, EC])]
        S3 = -sum(p * np.log(p) for p in dists[2])
        labs = [E(s, (x, -1.6), 34) for s, x in [(r"S=0", -4.6), (r"S=\ln 6\approx1.79", -0.1), (r"S\approx%.2f" % S3, 4.4)]]
        names = [N(s, (x, 1.45), c, 21, 4) for s, x, c in [("certain", -4.6, BC), ("no preference", -0.1, GF), ("in between", 4.4, EC)]]
        f2 = E(r"0\le S\le\ln M", (-3.4, -2.6), 38)
        f3 = E(r"\text{continuous: }S=-\int dx\,p(x)\ln p(x)", (3.2, -2.6), 34)
        f4 = N("for continuous x the value shifts if the variable is changed", (3.2, -3.35), GREY_B, 20, 6.8)
        self.nar("This motivates a definition that will run through the whole course. The entropy of a distribution is minus the average of the logarithm of the probability. It measures how much we do not know before the outcome is revealed. If one outcome is certain, the entropy is zero. If all six outcomes are equally likely, it is the logarithm of six, its largest possible value. Any other distribution over six outcomes lies in between. So the entropy always lies between zero and the logarithm of M. Measured in bits, the gap below that maximum is what knowing the frequencies saves per character. For a continuous variable the sum becomes an integral. That version changes when the variable is changed, so its absolute value has no meaning by itself. In physics, the outcomes will be the microstates of a system. The entropy of thermodynamics will turn out to be this quantity, multiplied by Boltzmann's constant.",
                 [FadeIn(h)],
                 FadeIn(f1),
                 [Create(a.g) for a in axes],
                 [FadeIn(bars[0]), FadeIn(labs[0]), FadeIn(names[0])],
                 [FadeIn(bars[1]), FadeIn(labs[1]), FadeIn(names[1])],
                 [FadeIn(bars[2]), FadeIn(labs[2]), FadeIn(names[2])],
                 FadeIn(f2),
                 hl(f2, GLD),
                 FadeIn(f3),
                 FadeIn(f4),
                 still(),
                 still())

    def sc23_maxent(self):
        h = sec("Unbiased estimation: maximum entropy")
        t = N("given only some averages, choose the distribution with the largest entropy", (0, 2.65), GLD, 23, 12.5)
        f1 = E(r"\text{constraints: }\sum_ip_i=1,\qquad\sum_ip_i\,F(i)=f", (-3.3, 1.7), 32)
        f2 = E(r"\mathcal L=-\sum p_i\ln p_i-\alpha\Big(\sum p_i-1\Big)-\beta\Big(\sum p_iF(i)-f\Big)", (0, 0.7), 32, w=12)
        f3 = E(r"\frac{\partial\mathcal L}{\partial p_i}=-\ln p_i-1-\alpha-\beta F(i)=0", (-3.3, -0.5), 32)
        f4 = E(r"p_i=\frac{e^{-\beta F(i)}}{Z},\qquad Z=\sum_ie^{-\beta F(i)}", (3.4, -0.5), 34, GF)
        r1 = E(r"\text{nothing given: uniform}", (-3.6, -1.7), 32)
        r2 = E(r"\text{mean of }x\ge0:\ p\propto e^{-\beta x}", (-3.6, -2.5), 32)
        r3 = E(r"\text{mean and variance: Gaussian}", (-3.6, -3.3), 32)
        w = np.exp(0.371049 * np.arange(1, 7))
        w /= w.sum()
        ax = Ax(1.6, -3.2, 4.2, 1.7, (0.3, 6.7), (0, 0.4), "i", "p_i", xt=(1, 2, 3, 4, 5, 6), yt=(0.3,))
        ub = ax.bars(range(1, 7), [1 / 6] * 6, EC, 0.6)
        lb = ax.bars(range(1, 7), w, GF, 0.6)
        ex = N("die with average 4.5", (5.4, -1.5), GREY_B, 20, 3)
        self.nar("Entropy also tells us how to guess a distribution from incomplete knowledge. Among all distributions consistent with what we know, take the one with the largest entropy. Any other choice would quietly assume information we do not have. The knowledge takes the form of normalization and some measured average. To maximize with constraints, add each constraint to the entropy with a Lagrange multiplier. Then set the derivative with respect to every probability to zero. Solving gives an exponential in the constrained quantity, divided by a normalizing sum Z. With no average given, the result is uniform. For a positive variable with a known mean, it is a decaying exponential. With mean and variance both known, it is a Gaussian. Here is a die that is known to average four point five, instead of three point five. The fair guess has to tilt. The multiplier comes out as minus point three seven, and the probabilities rise steadily toward six. In the next lecture this same reasoning starts to build statistical mechanics.",
                 [FadeIn(h), FadeIn(t)],
                 still(),
                 still(),
                 FadeIn(f1),
                 FadeIn(f2),
                 FadeIn(f3),
                 FadeIn(f4),
                 FadeIn(r1),
                 FadeIn(r2),
                 FadeIn(r3),
                 [Create(ax.g), FadeIn(ub), FadeIn(ex)],
                 still(),
                 Transform(ub, lb),
                 hl(f4, BC))

    def sc24_recap(self):
        h = sec("Recap")
        rows = VGroup(*[pill(s, c, 11.5, 0.66, 22) for s, c in [
            ("a density obeys positivity and normalization; averages are integrals over it", EC),
            ("logarithm of the characteristic function gives cumulants: mean, variance, ...", GF),
            ("Gaussian: only two cumulants; binomial: N times one trial; Poisson: all equal", PHI),
            ("joint, marginal, conditional; independence kills mixed cumulants", RHO),
            ("sums: relative fluctuations fall as one over root N; the limit is Gaussian", BC),
            ("large N: the largest term wins; Stirling", EC),
            ("entropy measures missing information; maximize it under what is known", GF)]])
        for i, r in enumerate(rows):
            r.move_to(P2(0, 2.4 - 0.85 * i))
        self.nar("Let us collect the tools. A probability density is positive and normalized, and every average is an integral over it. The logarithm of its Fourier transform generates the cumulants. The Gaussian, binomial and Poisson distributions each have a simple cumulant pattern. Many variables are described by joint densities, and independence removes every mixed cumulant. Sums of many terms become Gaussian, with small relative fluctuations. For huge numbers the largest term dominates. Entropy measures what we do not know. Each of these will return. Averages over an ensemble are expectation values, and fluctuations are second cumulants. The logarithm of a partition function will generate cumulants in the same way as here. The central limit theorem explains why those fluctuations are tiny. The method of the largest term is why different ensembles agree. And maximum entropy is one route to the probabilities themselves. Next we apply all of this to the molecules of a gas.",
                 FadeIn(h),
                 FadeIn(rows[0]),
                 FadeIn(rows[1]),
                 FadeIn(rows[2]),
                 FadeIn(rows[3]),
                 FadeIn(rows[4]),
                 FadeIn(rows[5]),
                 FadeIn(rows[6]),
                 still(),
                 ApplyMethod(rows[0].set_color, GLD),
                 ApplyMethod(rows[1].set_color, GLD),
                 ApplyMethod(rows[4].set_color, GLD),
                 ApplyMethod(rows[5].set_color, GLD),
                 ApplyMethod(rows[6].set_color, GLD),
                 still())

    def sc25_end(self):
        self.end_card("SM02", "Basic principles and the microcanonical ensemble", course=COURSE)
