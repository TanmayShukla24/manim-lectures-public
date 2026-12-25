"""SMQ01: practice questions 1 to 11, probability theory."""
from math import comb, factorial
from smqhelp_A import *


def dawson(x, n=400):
    t = np.linspace(0, x, n)
    y = np.exp(t * t - x * x)
    return float(np.sum((y[1:] + y[:-1]) / 2) * (t[1] - t[0]))


class SMQ01(PH):
    def sc00_title(self):
        self.title_card("SMQ01", "Practice problems: probability theory", course=COURSE)

    # ================================================================ Q1
    def sc01a_s(self):
        h = head(1, "A diode driven by a noisy voltage")
        lead = VGroup(Line(P2(-6.2, 0.8), P2(-4.4, 0.8)), Line(P2(-3.4, 0.8), P2(-1.6, 0.8))).set_stroke(WHITE, 4)
        tri = Polygon(P2(-4.4, 1.35), P2(-4.4, 0.25), P2(-3.5, 0.8), color=EC, stroke_width=4).set_fill(EC, 0.3)
        bar = Line(P2(-3.4, 1.35), P2(-3.4, 0.25), color=EC, stroke_width=6)
        rng = np.random.RandomState(4)
        noise = path([P2(-6.2 + 0.05 * i, -1.4 + 0.35 * v) for i, v in enumerate(rng.normal(0, 1, 93))], GLD, 2.5)
        nl = N("the voltage V jitters around zero", (-3.9, -2.6), GLD, 22, 6.4)
        st = col([r"I=I_0\left(e^{eV/kT}-1\right)",
                  r"V:\ \text{Gaussian, mean }0,\ \text{variance }\sigma^2",
                  ("Find the probability density of the current I.", GLD),
                  ("Find its most probable value and its mean.", GLD),
                  r"s=e\sigma/kT:\ \text{how does the shape change?}"], gap=0.5)
        self.nar("A diode passes a current that depends exponentially on the voltage across it. Here I zero is a constant current, e is the electron charge, k is Boltzmann's constant and T the temperature. The voltage is random. It is Gaussian, with mean zero and variance sigma squared. We want the probability density of the current, meaning the probability per unit current. We also want its most probable value and its average. Finally we ask how the shape changes with the single number s, which measures the voltage noise in thermal units.",
                 [FadeIn(h), FadeIn(lead), FadeIn(tri), FadeIn(bar), FadeIn(st[0])],
                 still(),
                 [Create(noise), FadeIn(nl)],
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 FadeIn(st[4]))

    def sc01b_s(self):
        h = head(1, "Change of variable")
        ax = Ax(-6.2, -2.4, 4.8, 4.4, (-2, 2), (-1, 3), "u", "x", xt=(-1, 1), yt=(0, 1, 2))
        ax.g.add(DashedLine(ax.pt(-2, 0), ax.pt(2, 0), color=GREY_D, stroke_width=2))
        cur = ax.curve(lambda u: np.expm1(u), EC, b=np.log(4))
        du = Line(ax.pt(0.6, -1), ax.pt(0.9, -1), color=GLD, stroke_width=12)
        dx = Line(ax.pt(0, np.expm1(0.6)), ax.pt(0, np.expm1(0.9)), color=GF, stroke_width=12)
        g1 = DashedLine(ax.pt(0.6, -1), ax.pt(0.6, np.expm1(0.6)), color=GREY_B)
        g2 = DashedLine(ax.pt(0.9, -1), ax.pt(0.9, np.expm1(0.9)), color=GREY_B)
        eq = col([r"x=I/I_0=e^{u}-1,\quad u=eV/kT",
                  r"u:\ \text{Gaussian of width }s=e\sigma/kT",
                  r"p(x)\,|dx|=p_u(u)\,|du|",
                  r"u=\ln(1+x),\quad \frac{du}{dx}=\frac{1}{1+x}",
                  r"p(I)=\frac{\exp\!\left[-\ln^2(1+I/I_0)/2s^2\right]}{\sqrt{2\pi}\,s\,(I+I_0)}",
                  r"I>-I_0,\ \text{and zero otherwise}"], gap=0.36)
        self.nar("Work with dimensionless variables. Call x the current divided by I zero, and u the voltage in units of k T over e. Since u is just V rescaled, it is Gaussian with width s. The map from u to x always increases, so each x comes from exactly one u. Probability is conserved. The chance to be in a small interval of u equals the chance to be in its image in x. The curve is steeper on the right, so the same interval of u is stretched into a longer interval of x. Inverting the map gives u as a logarithm, with derivative one over one plus x. Substituting into the Gaussian gives the density of the current. It holds only above minus I zero, because the current can never fall below that.",
                 [FadeIn(h), Create(ax.g), Create(cur), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 [Create(du), Create(g1), Create(g2)],
                 Create(dx),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])],
                 FadeIn(eq[5]))

    def sc01c_s(self):
        h = head(1, "Mode, mean and shape")
        ax = Ax(-6.2, -2.4, 5.0, 4.4, (-1.2, 3), (0, 2.2), "I/I_0", "p", xt=(-1, 1, 2))

        def pdf(s):
            return lambda x: (np.exp(-np.log1p(x) ** 2 / 2 / s / s) / (np.sqrt(TAU) * s * (1 + x))) if x > -0.9999 else 0.0

        c1 = ax.curve(pdf(0.2), EC, a=-0.999, n=600)
        c2 = ax.curve(pdf(0.7), GF, a=-0.999, n=600)
        c3 = ax.curve(pdf(1.8), BC, a=-0.999, n=900)
        lg = VGroup(E("s=0.2", (-2.3, 2.0), 28, EC, 2), E("s=0.7", (-2.3, 1.4), 28, GF, 2), E("s=1.8", (-2.3, 0.8), 28, BC, 2))
        eq = col([r"\frac{d}{du}\left[-\frac{u^2}{2s^2}-u\right]=0\ \Rightarrow\ u^*=-s^2",
                  r"I_{\rm mode}=I_0\left(e^{-s^2}-1\right)<0",
                  r"\langle e^{u}\rangle=e^{s^2/2}",
                  r"\langle I\rangle=I_0\left(e^{s^2/2}-1\right)>0",
                  ("Check, s = 0.7: a simulation gives 0.278, the formula 0.278 (in units of I0).", GREY_B),
                  ("Zero average voltage, positive average current: rectification.", GF)], gap=0.36)
        self.nar("For the most probable current, maximise the density. In terms of u, the exponent is minus u squared over two s squared, minus u from the prefactor. Its maximum is at u equal to minus s squared. So the most probable current is negative. For the mean, we need the average of e to the u over a Gaussian. Completing the square gives e to the s squared over two. So the mean current is positive. For s equal to nought point two the curve is almost a Gaussian of width s. For nought point seven it is visibly skewed, with a long tail forward. For one point eight it piles up against minus I zero, the reverse saturation current. A simulation with millions of random voltages reproduces the mean. The voltage averages to zero but the current does not. That is how a diode rectifies noise.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(eq[0]),
                 still(),
                 [FadeIn(eq[1]), box(eq[1])],
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3]), box(eq[3])],
                 [Create(c1), FadeIn(lg[0])],
                 [Create(c2), FadeIn(lg[1])],
                 [Create(c3), FadeIn(lg[2])],
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 still())

    # ================================================================ Q2
    def sc02a_s(self):
        h = head(2, "Five densities, five characteristic functions")
        names = ["uniform", "Laplace", "Cauchy", "Rayleigh", "Maxwell"]
        a = 1.0
        fs = [lambda x: 0.5 if abs(x) < 1 else 0.0, lambda x: np.exp(-abs(x)) / 2, lambda x: 1 / PI / (x * x + 1),
              lambda x: x * np.exp(-x * x / 2) if x > 0 else 0.0, lambda x: np.sqrt(2 / PI) * x * x * np.exp(-x * x / 2) if x > 0 else 0.0]
        cols = [EC, GF, BC, GLD, PUR]
        pics = VGroup()
        for i in range(5):
            ax = Ax(-6.3, 1.85 - 1.3 * i, 3.6, 0.85, (-4, 4), (0, 0.75))
            pics.add(VGroup(ax.g, ax.curve(fs[i], cols[i], n=400), N(names[i], (-1.4, 2.2 - 1.3 * i), cols[i], 20, 2)))
        st = col([r"\tilde p(k)=\langle e^{-ikx}\rangle=\int p(x)\,e^{-ikx}\,dx",
                  ("Find it for each density, with the mean and the variance.", GLD),
                  ("For Cauchy: what does its shape near k = 0 say about the moments?", GLD),
                  ("For Laplace: also find the fourth cumulant.", GLD)], gap=0.55)
        self.nar("The characteristic function of a random variable is the average of e to the minus i k x. It is the Fourier transform of the density. It is useful because its expansion in powers of k generates all the moments. A moment is the average of a power of x. We have five densities, each with a scale a. They are the uniform, the Laplace, the Cauchy, the Rayleigh and the Maxwell densities. For each we want the characteristic function, the mean and the variance. The Cauchy case raises a question about which moments exist at all. For the Laplace case we also want the fourth cumulant, which we will define when we get there.",
                 [FadeIn(h), FadeIn(st[0])],
                 still(),
                 still(),
                 still(),
                 FadeIn(pics),
                 still(),
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc02b_s(self):
        h = head(2, "The three symmetric densities")
        ax = Ax(-6.2, -2.0, 4.8, 3.8, (-8, 8), (-0.3, 1.05), "ka", r"\tilde p", xt=(-4, 4), yt=(0, 1))
        ax.g.add(DashedLine(ax.pt(-8, 0), ax.pt(8, 0), color=GREY_D, stroke_width=2))
        cu = ax.curve(lambda k: np.sinc(k / PI), EC)
        cl = ax.curve(lambda k: 1 / (1 + k * k), GF)
        cc = ax.curve(lambda k: np.exp(-abs(k)), BC, n=401)
        lg = VGroup(N("uniform", (-5.0, -2.9), EC, 22, 2), N("Laplace", (-3.5, -2.9), GF, 22, 2), N("Cauchy", (-2.0, -2.9), BC, 22, 2))
        eq = col([r"\text{uniform:}\ \frac{1}{2a}\int_{-a}^{a}e^{-ikx}dx=\frac{\sin ka}{ka}",
                  r"\text{mean }0,\qquad \text{variance }a^2/3",
                  r"\text{Laplace:}\ \int_0^\infty\frac{e^{-x/a}}{a}\cos kx\,dx=\frac{1}{1+k^2a^2}",
                  r"\text{mean }0,\qquad \text{variance }2a^2",
                  r"\text{Cauchy:}\ \tilde p(k)=e^{-a|k|}"], gap=0.45)
        self.nar("Start with the uniform density, a constant one over two a between minus a and a. Integrating the exponential over that window gives sine of k a over k a. By symmetry the mean is zero, and the average of x squared is a squared over three. Next, the Laplace density decays exponentially on both sides. The sine part cancels by symmetry, leaving a cosine integral over positive x. It equals one over one plus k squared a squared. Its mean is zero and its variance is two a squared. For the Cauchy density, close the contour in the complex plane around the single pole. The result is e to the minus a times the absolute value of k.",
                 [FadeIn(h), Create(ax.g)],
                 [FadeIn(eq[0]), Create(cu), FadeIn(lg[0])],
                 FadeIn(eq[1]),
                 still(),
                 still(),
                 [FadeIn(eq[2]), Create(cl), FadeIn(lg[1])],
                 FadeIn(eq[3]),
                 still(),
                 [FadeIn(eq[4]), Create(cc), FadeIn(lg[2]), box(eq[4])])

    def sc02c_s(self):
        h = head(2, "What the kink means, and a cumulant")
        ax = Ax(-6.2, -0.4, 4.8, 2.6, (-2, 2), (0, 1.05), "ka", r"\tilde p", yt=(1,))
        cc = ax.curve(lambda k: np.exp(-abs(k)), BC, n=401)
        dot = Dot(ax.pt(0, 1), color=GLD, radius=0.11)
        kl = N("kink: two different slopes at k = 0", (-3.8, -1.1), GLD, 22, 6.6)
        dv = E(r"\int\frac{|x|\,a\,dx}{\pi(x^2+a^2)}=\infty", (-3.8, -2.3), 32, BC, 5.6)
        eq = col([r"\tilde p(k)=\sum_n\frac{(-ik)^n}{n!}\langle x^n\rangle\quad\text{if moments exist}",
                  ("Cauchy: no Taylor series at 0, so the variance does not exist.", BC),
                  r"\ln\tilde p(k)=\sum_n\frac{(-ik)^n}{n!}\,\kappa_n\quad(\kappa_n:\ \text{cumulants})",
                  r"\ln\tilde p=-\ln(1+k^2a^2)=-k^2a^2+\frac{k^4a^4}{2}-\dots",
                  r"\kappa_2=2a^2,\qquad \kappa_4=4!\,\frac{a^4}{2}=12a^4",
                  r"\kappa_4/\kappa_2^2=3"], gap=0.36)
        self.nar("If all moments exist, the characteristic function has a smooth power series whose coefficients are those moments. The Cauchy result has a sharp corner at k equals zero. So it has no Taylor series there, and the variance and all higher moments do not exist. Even the mean is not properly defined, because the integral of absolute x times the density diverges logarithmically. Zero is only the symmetric principal value. Now cumulants. They are the coefficients of the same series, but for the logarithm of the characteristic function. The second cumulant is the variance. For Laplace, expand minus the logarithm of one plus k squared a squared. Matching the k squared and k to the fourth terms gives the two cumulants. The fourth is twelve a to the fourth. Divided by the variance squared it is three, so the Laplace tails are much heavier than Gaussian, where it is zero.",
                 [FadeIn(h), FadeIn(eq[0])],
                 [Create(ax.g), Create(cc), FadeIn(dot), FadeIn(kl)],
                 [FadeIn(eq[1])],
                 FadeIn(dv),
                 still(),
                 FadeIn(eq[2]),
                 still(),
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[4])],
                 still())

    def sc02d_s(self):
        h = head(2, "Rayleigh and Maxwell")
        ax = Ax(-6.2, -2.0, 4.8, 3.8, (0, 8), (-1, 1.05), "ka", "", xt=(2, 4, 6), yt=(0, 1))

        def ray(z):
            return (1 - np.sqrt(2) * z * dawson(z / np.sqrt(2)), -z * np.sqrt(PI / 2) * np.exp(-z * z / 2))

        ax.g.add(DashedLine(ax.pt(0, 0), ax.pt(8, 0), color=GREY_D, stroke_width=2))
        cr = ax.curve(lambda z: ray(z)[0], GLD, n=120)
        ci = ax.curve(lambda z: ray(z)[1], PUR, n=120)
        lg = VGroup(N("Rayleigh: real part", (-4.0, -2.6), GLD, 22, 4), N("imaginary part", (-4.0, -3.1), PUR, 22, 4))
        eq = col([r"D(y)=e^{-y^2}\!\int_0^y e^{t^2}dt\quad(\text{Dawson function}),\quad z=ka",
                  r"\tilde p_R=1-\sqrt2\,z\,D(z/\sqrt2)-iz\sqrt{\pi/2}\;e^{-z^2/2}",
                  r"\langle x\rangle=a\sqrt{\pi/2},\quad \text{var}=(2-\pi/2)\,a^2",
                  r"\tilde p_M=(1-z^2)e^{-z^2/2}-i\sqrt{2/\pi}\left[z+\sqrt2\,(1-z^2)D(z/\sqrt2)\right]",
                  r"\langle x\rangle=2a\sqrt{2/\pi},\quad \text{var}=(3-8/\pi)\,a^2",
                  ("Takeaway: a kink or non analytic point at k = 0 signals a fat tail.", GF)], gap=0.4)
        self.nar("These two densities live only on positive x, so their characteristic functions are complex. The integrals do not reduce to elementary functions. One special function is needed, the Dawson function, defined here. Writing z for k a, the Rayleigh result splits into a real part and an imaginary part. The plot shows both, computed from the formula. Differentiating at k equals zero, or integrating directly, gives the Rayleigh mean and variance. The Maxwell case follows the same route, with one more power of x. Its mean and variance are these. All four formulas for these two were checked against direct numerical integration.",
                 FadeIn(h),
                 still(),
                 FadeIn(eq[0]),
                 [FadeIn(eq[1]), box(eq[1])],
                 [Create(ax.g), Create(cr), Create(ci), FadeIn(lg)],
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[3])])

    # ================================================================ Q3
    def film(self, n=14, seed=8, mean=2.2):
        rng = np.random.RandomState(seed)
        h = rng.poisson(mean, n)
        glass = Rectangle(width=5.6, height=0.35, color=GREY_B).set_fill(GREY_D, 0.7).move_to(P2(-3.6, -2.4))
        atoms = VGroup()
        for i, m in enumerate(h):
            for j in range(m):
                atoms.add(Dot(P2(-6.2 + 0.4 * i, -2.04 + 0.34 * j), radius=0.16, color=GLD))
        return glass, atoms

    def sc03a_s(self):
        h = head(3, "Atoms landing on glass")
        glass, atoms = self.film()
        gl = N("glass", (-3.6, -3.0), GREY_B, 20, 2)
        st = col([r"d:\ \text{mean number of layers per second}",
                  ("Each column grows independently.", WHITE),
                  ("(a) Probability of m atoms in a column after time t. Bare fraction?", GLD),
                  ("(b) Mean and variance of the thickness.", GLD),
                  ("(c) All cumulants. When is the skewness below 0.1?", GLD),
                  r"\lambda\equiv d\,t\quad(\text{rate times time})"], gap=0.42)
        self.nar("Gold atoms are deposited onto glass. On average d layers arrive every second. Think of the surface as many narrow columns, each collecting atoms on its own. We want the probability that a column holds m atoms after a time t, and the fraction of glass still bare. Then we want the mean and spread of the thickness. Last, we want all the cumulants, and the growth needed to make the distribution nearly symmetric. To keep notation clean, call lambda the rate d times the time t. It is the mean number of layers.",
                 [FadeIn(h), FadeIn(glass), FadeIn(gl), FadeIn(st[0])],
                 cont(FadeIn(atoms, lag_ratio=0.05), 3.0),
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 FadeIn(st[4]),
                 FadeIn(st[5]),
                 still())

    def sc03b_s(self):
        h = head(3, "(a) From binomial to Poisson")
        ax = Ax(-6.3, -2.4, 5.0, 4.2, (-0.5, 9), (0, 0.3), "m", "P", xt=(0, 2, 4, 6, 8))
        lam = 2.2
        xs = range(10)

        def bino(M):
            return [comb(M, m) * (lam / M) ** m * (1 - lam / M) ** (M - m) if m <= M else 0 for m in xs]

        b1 = ax.bars(xs, bino(4), EC)
        b2 = ax.bars(xs, bino(12), EC)
        b3 = ax.bars(xs, [np.exp(-lam) * lam ** m / factorial(m) for m in xs], GF)
        l1 = E(r"M=4", (-3.0, 2.4), 30, EC, 3)
        l2 = E(r"M=12", (-3.0, 2.4), 30, EC, 3)
        l3 = E(r"\text{Poisson, }\lambda=2.2", (-3.0, 2.4), 30, GF, 4)
        eq = col([r"t\ \text{cut into }M\ \text{steps},\quad q=\lambda/M",
                  r"P(m)=\binom{M}{m}q^m(1-q)^{M-m}",
                  r"\binom{M}{m}q^m\to\frac{\lambda^m}{m!}",
                  r"(1-q)^{M-m}\to e^{-\lambda}",
                  r"P(m)=\frac{\lambda^m e^{-\lambda}}{m!}",
                  r"\text{bare fraction }P(0)=e^{-\lambda}"], gap=0.34)
        self.nar("Cut the time t into M short steps. In each step a column receives one atom with a small probability q, or nothing. The mean number after M steps is M q, and this must equal lambda. The number of atoms is then binomial: choose which m of the M steps delivered an atom. Here are the bars for only four steps. With twelve steps they already change shape. Now take M to infinity with M q fixed. The binomial coefficient times q to the m tends to lambda to the m over m factorial. The remaining factor, one minus q raised to a huge power, tends to e to the minus lambda. The result is the Poisson distribution. The bare fraction is the chance of no atom at all, e to the minus lambda.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 still(),
                 FadeIn(eq[1]),
                 [Create(ax.g), FadeIn(b1), FadeIn(l1)],
                 [ReplacementTransform(b1, b2), ReplacementTransform(l1, l2)],
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [ReplacementTransform(b2, b3), ReplacementTransform(l2, l3), FadeIn(eq[4]), box(eq[4])],
                 [FadeIn(eq[5])])

    def sc03c_s(self):
        h = head(3, "(b), (c) Cumulants and skewness")
        ax = Ax(-6.3, -2.4, 5.0, 4.2, (-4, 4), (0, 0.45), r"z", "", xt=(-2, 0, 2))

        def bars(lam):
            sd = np.sqrt(lam)
            ms = [m for m in range(int(lam + 5 * sd) + 2) if abs((m - lam) / sd) < 4]
            hs = [np.exp(-lam + m * np.log(lam) - math_lgamma(m + 1)) * sd for m in ms]
            return ax.bars([(m - lam) / sd for m in ms], hs, EC, bw=0.85 / sd)

        from math import lgamma as math_lgamma
        g = ax.curve(lambda z: np.exp(-z * z / 2) / np.sqrt(TAU), GLD)
        b1, b2, b3 = bars(2), bars(10), bars(100)
        l1 = E(r"\lambda=2", (-2.2, 2.0), 30, EC, 2.5)
        l2 = E(r"\lambda=10", (-2.2, 2.0), 30, EC, 2.5)
        l3 = E(r"\lambda=100", (-2.2, 2.0), 30, EC, 2.5)
        zl = E(r"z=(m-\lambda)/\sqrt\lambda", (-3.8, -3.3), 30, GREY_B, 5)
        eq = col([r"\ln\langle e^{-ikm}\rangle=\ln\sum_m e^{-ikm}\frac{\lambda^me^{-\lambda}}{m!}",
                  r"=\lambda\left(e^{-ik}-1\right)=\lambda\sum_{n\ge1}\frac{(-ik)^n}{n!}",
                  r"\kappa_n=\lambda\quad\text{for every }n",
                  r"\text{mean}=\text{variance}=\lambda=d\,t",
                  r"\gamma_1=\frac{\kappa_3}{\kappa_2^{3/2}}=\frac{1}{\sqrt\lambda}",
                  r"\gamma_1<0.1\ \Rightarrow\ \lambda=d\,t>100\ \text{layers}"], gap=0.36)
        self.nar("For the cumulants, take the logarithm of the characteristic function. Summing the series over m gives an exponential, and its logarithm is lambda times e to the minus i k, minus one. Expand in k. Every cumulant, at every order, equals lambda. So the mean thickness and its variance are both lambda, in units of layers. The skewness measures lopsidedness. It is the third cumulant divided by the variance to the power three halves, which is one over root lambda. Plot the distribution in standardised units against a Gaussian. At lambda equal to two it leans clearly. At ten it is better. At one hundred the bars hug the bell curve. So the skewness falls below one tenth only after more than one hundred layers.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 [FadeIn(eq[2]), box(eq[2])],
                 FadeIn(eq[3]),
                 still(),
                 FadeIn(eq[4]),
                 [Create(ax.g), Create(g), FadeIn(zl)],
                 [FadeIn(b1), FadeIn(l1)],
                 [ReplacementTransform(b1, b2), ReplacementTransform(l1, l2)],
                 [ReplacementTransform(b2, b3), ReplacementTransform(l2, l3)],
                 [FadeIn(eq[5]), box(eq[5])])

    # ================================================================ Q4
    def sc04a_s(self):
        h = head(4, "A biased walk in three dimensions")
        rng = np.random.RandomState(5)
        p = np.zeros(2)
        pts = [P2(-4.0, -2.6)]
        for _ in range(22):
            while True:
                th = rng.uniform(0, PI)
                if rng.uniform() < np.cos(th / 2) ** 2:
                    break
            ph = rng.uniform(0, TAU)
            p = p + np.array([np.sin(th) * np.cos(ph), np.cos(th)])
            pts.append(P2(-4.0 + 0.34 * p[0], -2.6 + 0.34 * p[1]))
        walk = path(pts, EC, 3)
        zax = arr(P2(-6.0, -2.9), P2(-6.0, 1.8), GREY_B, 3, 0.18)
        zl = E("z", (-6.0, 2.15), 32, GREY_B, 1)
        st = col([r"N\ \text{independent steps of length }a",
                  r"p(\theta)=\frac{2}{\pi}\cos^2\frac{\theta}{2},\quad 0<\theta<\pi",
                  r"\phi\ \text{uniform on }(0,2\pi)",
                  ("(a) Means of x, y, z and of their squares, and the covariances.", GLD),
                  ("(b) Density of the end point for large N. Are x and y of one step independent? Uncorrelated?", GLD)], gap=0.45)
        self.nar("A walker takes N steps in space, each of the same length a, each independent of the others. A step's direction is given by the polar angle theta from the z axis, and the azimuth phi around it. Theta has this density, which favours small angles, so steps tend to point upward. The factor for solid angle is already included. Phi is uniform. We want the averages and covariances of the end point. A covariance is the average of a product minus the product of the averages. Then we want the density of the end point, and the difference between independent and uncorrelated.",
                 [FadeIn(h), Create(zax), FadeIn(zl), FadeIn(st[0])],
                 cont(Create(walk), 3.0),
                 FadeIn(st[1]),
                 still(),
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 still(),
                 FadeIn(st[4]))

    def sc04b_s(self):
        h = head(4, "(a) One step, then N steps")
        ax = Ax(-6.2, -2.2, 4.8, 3.8, (0, 3.14159), (0, 0.7), r"\theta", r"p(\theta)")
        c = ax.curve(lambda t: 2 / PI * np.cos(t / 2) ** 2, GLD)
        ar = ax.area(lambda t: 2 / PI * np.cos(t / 2) ** 2, 0, PI / 2, GLD)
        al = N("mostly forward", (-4.6, -2.9), GLD, 22, 3.5)
        eq = col([r"\langle\cos\theta\rangle=\tfrac12,\quad\langle\cos^2\theta\rangle=\tfrac12",
                  r"\langle\sin^2\theta\rangle=\tfrac12,\quad\langle\cos^2\phi\rangle=\tfrac12,\quad\langle\cos\phi\rangle=0",
                  r"\langle x\rangle=\langle y\rangle=0,\quad\langle z\rangle=Na/2",
                  r"\text{var}(x)=\text{var}(y)=Na^2/4",
                  r"\text{var}(z)=N a^2\left(\tfrac12-\tfrac14\right)=Na^2/4",
                  r"\langle x^2\rangle=\langle y^2\rangle=\frac{Na^2}{4},\ \ \langle z^2\rangle=\frac{Na^2}{4}+\frac{N^2a^2}{4}",
                  r"\text{cov}(x,y)=\text{cov}(y,z)=\text{cov}(z,x)=0"], gap=0.3)
        self.nar("First treat a single step. Averaging cosine theta with the given density gives one half, and so does cosine squared. So sine squared also averages to one half. Phi averages: cosine gives zero, and cosine squared gives one half. A step has x equal to a sine theta cosine phi. So its x and y components average to zero, while z averages to a over two. Independent steps add their means and their variances. For x, one step has variance a squared over four. For z, subtract the squared mean from the mean square, and again get a squared over four. Adding the squared mean back gives the mean squares. Every covariance contains an average of cosine phi, sine phi or their product, so all vanish.",
                 [FadeIn(h), Create(ax.g), Create(c)],
                 [FadeIn(eq[0]), FadeIn(ar), FadeIn(al)],
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 [FadeIn(eq[6])])

    def sc04c_s(self):
        h = head(4, "(b) The end point, and a subtlety")
        rng = np.random.RandomState(7)
        dots = VGroup()
        for _ in range(220):
            x, z = rng.normal(0, np.sqrt(60) / 2), rng.normal(30, np.sqrt(60) / 2)
            dots.add(Dot(P2(-3.8 + 0.1 * x, -2.8 + 0.1 * z), radius=0.035, color=EC))
        st = Dot(P2(-3.8, -2.8), color=GLD, radius=0.1)
        sl = N("start", (-2.9, -2.8), GLD, 20, 2)
        cen = E(r"\text{centre }Na/2", (-3.8, 1.9), 30, GLD, 4)
        circ = Circle(radius=1.3, color=GF, stroke_width=3).move_to(P2(-4.2, -0.4))
        ring = Dot(P2(-4.2 + 1.3, -0.4), color=BC, radius=0.13)
        rl = E(r"x^2+y^2=a^2\sin^2\theta", (-4.2, -2.4), 32, GF, 5)
        eq = col([r"\text{sum of many independent steps: Gaussian}",
                  r"p(x,y,z)=\left(\frac{2}{\pi Na^2}\right)^{3/2}",
                  r"\times\exp\!\left\{-\frac{2\left[x^2+y^2+(z-Na/2)^2\right]}{Na^2}\right\}",
                  r"\text{one step: cov}(x,y)=0:\ \text{uncorrelated}",
                  r"|x|=a\ \Rightarrow\ y=0:\ \text{not independent}",
                  ("Takeaway: independent implies uncorrelated, never the reverse.", GF)], gap=0.42)
        self.nar("For large N, the central limit theorem applies: a sum of many independent steps is Gaussian. All three variances are N a squared over four, with no covariances. So the density is a product of three Gaussians, centred at height N a over two. The dots are simulated end points for sixty steps: a round cloud far above the start. Now look at one step. Its x and y have zero covariance, so they are uncorrelated. Are they independent? Independence means knowing x tells nothing about y. But x squared plus y squared equals a squared sine squared theta. If the size of x equals a, then y is forced to be zero. So they are not independent.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 [FadeIn(eq[1]), FadeIn(eq[2]), box(eq[2])],
                 [FadeIn(dots), FadeIn(st), FadeIn(sl), FadeIn(cen)],
                 [FadeOut(dots, st, sl, cen), Create(circ)],
                 FadeIn(eq[3]),
                 still(),
                 still(),
                 FadeIn(rl),
                 [FadeIn(ring), FadeIn(eq[4])],
                 FadeIn(eq[5]))

    # ================================================================ Q5
    def matrix(self, n=8, seed=2):
        rng = np.random.RandomState(seed)
        M = rng.uniform(-1, 1, (n, n))
        M = np.triu(M) + np.triu(M, 1).T
        sq = VGroup()
        diag = VGroup()
        for i in range(n):
            for j in range(n):
                v = M[i, j]
                c = REDc if v > 0 else BLUEc
                s = Square(side_length=0.46, color=GREY_D, stroke_width=1).set_fill(c, 0.15 + 0.8 * abs(v)).move_to(P2(-5.6 + 0.48 * j, 1.9 - 0.48 * i))
                sq.add(s)
                if i == j:
                    diag.add(SurroundingRectangle(s, color=GLD, buff=0.0, stroke_width=5))
        return sq, diag

    def sc05a_s(self):
        h = head(5, "A large random symmetric matrix")
        sq, diag = self.matrix()
        ml = E(r"M_{ij}=M_{ji}", (-3.9, -2.4), 34, WHITE, 4)
        st = col([r"M_{ij},\ i\le j:\ \text{independent, uniform on }(-a,a)",
                  r"\text{tr}\,M=\sum_i M_{ii}",
                  ("(a) Characteristic function of the trace.", GLD),
                  r"\text{(b) density of }t=\text{tr}\,M/\sqrt N,\ N\to\infty",
                  r"\text{(c) }p(\lambda)=\frac{2}{\pi\lambda_0}\sqrt{1-\lambda^2/\lambda_0^2}",
                  r"\text{find var}(\lambda),\ \text{show }\lambda_0=2a\sqrt{N/3}"], gap=0.42)
        self.nar("Take an N by N symmetric matrix with random entries. Each entry on or above the diagonal is drawn independently and uniformly between minus a and a. The entries below are mirror copies. The trace is the sum of the diagonal entries, outlined here. First we want its characteristic function. Then the density of the trace divided by root N, when N is large. Last, we are told that for large N the eigenvalues follow a semicircle shaped density. We must find its variance, and pin down its radius lambda zero.",
                 [FadeIn(h), FadeIn(sq), FadeIn(st[0])],
                 still(),
                 FadeIn(ml),
                 [Create(diag), FadeIn(st[1])],
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 FadeIn(st[4]),
                 FadeIn(st[5]))

    def sc05b_s(self):
        h = head(5, "(a), (b) The trace")
        ax = Ax(-6.2, -2.2, 4.8, 3.8, (-3, 3), (0, 0.75), "t", "p", xt=(-2, 0, 2))
        rng = np.random.RandomState(9)

        def hist(n):
            t = rng.uniform(-1, 1, (60000, n)).sum(1) / np.sqrt(n)
            hs, ed = np.histogram(t, bins=30, range=(-3, 3), density=True)
            return ax.bars((ed[1:] + ed[:-1]) / 2, hs, EC, bw=0.2)

        h1, h2, h3 = hist(1), hist(2), hist(12)
        g = ax.curve(lambda t: np.sqrt(1.5 / PI) * np.exp(-1.5 * t * t), GLD)
        l1 = E("N=1", (-2.2, 1.6), 30, EC, 2)
        l2 = E("N=2", (-2.2, 1.6), 30, EC, 2)
        l3 = E("N=12", (-2.2, 1.6), 30, EC, 2)
        al = E(r"a=1", (-4.0, -3.0), 28, GREY_B, 2)
        eq = col([r"\text{one entry: }\langle e^{-ikM_{ii}}\rangle=\frac{\sin ka}{ka}",
                  r"\text{independent: the averages multiply}",
                  r"\langle e^{-ik\,\text{tr}M}\rangle=\left(\frac{\sin ka}{ka}\right)^{N}",
                  r"\text{var}(M_{ii})=a^2/3\ \Rightarrow\ \text{var}(t)=a^2/3",
                  r"p(t)=\sqrt{\frac{3}{2\pi a^2}}\;e^{-3t^2/2a^2}"], gap=0.5)
        self.nar("A single diagonal entry is uniform, so its characteristic function is sine of k a over k a. The entries are independent, so the average of a product of exponentials factorises. The characteristic function of the trace is that result raised to the power N. Each entry has mean zero and variance a squared over three. The trace has N times that variance, and dividing by root N brings it back to a squared over three. The central limit theorem then says t is Gaussian with that variance. Watch simulated histograms for a equal to one. One entry gives a flat box. Two give a triangle. Twelve are already indistinguishable from the Gaussian curve.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), box(eq[2])],
                 still(),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])],
                 [Create(ax.g), FadeIn(al)],
                 [FadeIn(h1), FadeIn(l1)],
                 [ReplacementTransform(h1, h2), ReplacementTransform(l1, l2)],
                 [ReplacementTransform(h2, h3), ReplacementTransform(l2, l3), Create(g)])

    def sc05c_s(self):
        h = head(5, "(c) The radius of the semicircle")
        N0, a = 400, 1.0
        rng = np.random.RandomState(1)
        M = rng.uniform(-a, a, (N0, N0))
        M = np.triu(M) + np.triu(M, 1).T
        ev = np.linalg.eigvalsh(M)
        l0 = 2 * a * np.sqrt(N0 / 3)
        ax = Ax(-6.3, -2.0, 5.2, 3.6, (-1.25, 1.25), (0, 0.75), r"\lambda/\lambda_0", "", xt=(-1, 0, 1))
        hs, ed = np.histogram(ev / l0, bins=30, range=(-1.2, 1.2), density=True)
        bars = ax.bars((ed[1:] + ed[:-1]) / 2, hs, EC, bw=0.08)
        semi = ax.curve(lambda x: 2 / PI * np.sqrt(max(1 - x * x, 0)), GLD, a=-1, b=1, n=400)
        sl = N("400 by 400 matrix, simulated", (-3.7, -2.9), GREY_B, 20, 4.6)
        eq = col([r"\lambda=\lambda_0\sin u:\quad\langle\lambda^2\rangle=\frac{\lambda_0^2}{4}",
                  r"\text{tr}\,M^2=\sum_\alpha\lambda_\alpha^2=\sum_{i,j}M_{ij}M_{ji}=\sum_{i,j}M_{ij}^2",
                  r"\langle M_{ij}^2\rangle=a^2/3,\quad N^2\ \text{entries}",
                  r"\langle\lambda^2\rangle=\frac1N\,\langle\text{tr}\,M^2\rangle=\frac{Na^2}{3}",
                  r"\frac{\lambda_0^2}{4}=\frac{Na^2}{3}\ \Rightarrow\ \lambda_0=2a\sqrt{N/3}",
                  ("Takeaway: traces turn hard eigenvalue questions into easy sums.", GF)], gap=0.34)
        self.nar("The semicircle density is symmetric, so its mean is zero. Substituting lambda equal to lambda zero sine u gives a variance of lambda zero squared over four. To find lambda zero we use a trace. The trace of M squared is the sum of the squared eigenvalues. It is also the sum of the squares of all matrix entries, because M is symmetric. There are N squared entries, each with mean square a squared over three. Dividing by the N eigenvalues gives the mean square eigenvalue, N a squared over three. Equate the two expressions. The radius grows as root N. Here is a simulated matrix with four hundred rows. Its eigenvalues fill the predicted semicircle.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(eq[0]),
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 box(eq[4]),
                 [FadeIn(bars), FadeIn(sl)],
                 [Create(semi), FadeIn(eq[5])])

    # ================================================================ Q6
    def sc06a_s(self):
        h = head(6, "Chebyshev's inequality")
        ax = Ax(-6.3, -1.8, 5.4, 3.2, (-4, 4), (0, 0.55), "x", "p")

        def f(x):
            return 0.62 * np.exp(-(x + 0.8) ** 2 / 1.2) * 0.8 + 0.12 * np.exp(-(x - 1.8) ** 2 / 0.9)

        c = ax.curve(f, EC)
        tails = VGroup(ax.area(f, -4, -2.4, BC, 0.7), ax.area(f, 2.4, 4, BC, 0.7))
        mu = DashedLine(ax.pt(0, 0), ax.pt(0, 0.5), color=GLD)
        ml = E(r"\mu", (-3.6, -2.2), 30, GLD, 1)
        tl = E(r"|x-\mu|\ge n\sigma", (-3.6, -3.0), 32, BC, 4)
        st = col([r"\text{any density with mean }\mu,\ \text{variance }\sigma^2",
                  r"\text{prove }P(|x-\mu|\ge n\sigma)\le 1/n^2",
                  ("Deduce the weak law of large numbers.", GLD),
                  ("Find a density that reaches the bound.", GLD),
                  ("Why does the law fail for Cauchy variables?", GLD)], gap=0.5)
        self.nar("Here we prove something about every distribution with a finite variance, whatever its shape. Mu is the mean, sigma squared the variance, and n any positive number. The claim is that the chance of being more than n standard deviations away is at most one over n squared. The red tails are that chance. We then deduce the weak law of large numbers, which says averages of many samples settle onto the mean. We find a case where the bound is exactly reached. And we explain why the Cauchy distribution escapes the law.",
                 [FadeIn(h), Create(ax.g), Create(c)],
                 [Create(mu), FadeIn(ml), FadeIn(st[0])],
                 FadeIn(st[1]),
                 [FadeIn(tails), FadeIn(tl)],
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 FadeIn(st[4]))

    def sc06b_s(self):
        h = head(6, "The proof and the law of large numbers")
        ax = Ax(-6.3, -1.8, 5.4, 3.6, (-4, 4), (0, 16), "x-\\mu", "")
        par = ax.curve(lambda x: x * x, EC)
        ns = 2.4
        step = path([ax.pt(-4, ns * ns), ax.pt(-ns, ns * ns), ax.pt(-ns, 0), ax.pt(ns, 0), ax.pt(ns, ns * ns), ax.pt(4, ns * ns)], BC, 4)
        l1 = E(r"(x-\mu)^2", (-4.9, 2.3), 30, EC, 3)
        l2 = E(r"n^2\sigma^2\ \text{step}", (-3.6, -2.7), 30, BC, 4)
        eq = col([r"\sigma^2=\int(x-\mu)^2p(x)\,dx",
                  r"\ge\int_{|x-\mu|\ge n\sigma}(x-\mu)^2p\,dx",
                  r"\ge n^2\sigma^2\,P(|x-\mu|\ge n\sigma)",
                  r"P(|x-\mu|\ge n\sigma)\le\frac{1}{n^2}",
                  r"\bar x_M=\frac1M\sum_{i=1}^Mx_i,\quad\text{var}(\bar x_M)=\frac{\sigma^2}{M}",
                  r"P(|\bar x_M-\mu|\ge\varepsilon)\le\frac{\sigma^2}{M\varepsilon^2}\ \to 0"], gap=0.34)
        self.nar("Start from the definition of the variance, the average squared distance from the mean. Keep only the region far from the mean. Dropping a positive part can only lower the integral. In that region the squared distance is at least n squared sigma squared. The picture shows it: the step function lies everywhere below the parabola. What remains under the integral is the probability of the far region. Cancel sigma squared, and the bound is proved. Now average M independent samples of the same variable. The variance of the average is sigma squared over M. Apply the inequality to the average, with a fixed tolerance epsilon. The bound shrinks like one over M, so large deviations become ever less likely. That is the weak law.",
                 [FadeIn(h), Create(ax.g), Create(par), FadeIn(l1), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 still(),
                 [Create(step), FadeIn(l2)],
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), box(eq[3])],
                 FadeIn(eq[4]),
                 still(),
                 still(),
                 [FadeIn(eq[5]), box(eq[5])],
                 still())

    def sc06c_s(self):
        h = head(6, "A tight case, and the Cauchy exception")
        ax = Ax(-6.3, 0.0, 5.4, 2.2, (-3, 3), (0, 1), "x", "", xt=(-2, 0, 2))
        spikes = ax.bars([-2, 0, 2], [0.125, 0.75, 0.125], GF, bw=0.18)
        sl = E(r"n=2:\ \tfrac18,\ \tfrac34,\ \tfrac18", (-3.6, -0.8), 32, GF, 5)
        rng = np.random.RandomState(12)
        ax2 = Ax(-6.3, -3.4, 5.4, 1.8, (0, 3000), (-6, 6), "M", "")
        cau = np.cumsum(rng.standard_cauchy(3000)) / np.arange(1, 3001)
        gau = np.cumsum(rng.standard_normal(3000)) / np.arange(1, 3001)
        cc = path([ax2.pt(i + 1, max(-6, min(6, cau[i]))) for i in range(0, 3000, 8)], BC, 3)
        cg = path([ax2.pt(i + 1, gau[i]) for i in range(0, 3000, 8)], EC, 3)
        lc = N("running average: Cauchy (red), Gaussian (blue)", (-3.6, -3.72), GREY_B, 20, 7.0)
        eq = col([r"x=0:\ 1-\frac1{n^2};\qquad x=\pm n:\ \frac{1}{2n^2}\ \text{each}",
                  r"\text{var}=1,\qquad P(|x|\ge n)=\frac1{n^2}",
                  ("So the bound cannot be improved.", GF),
                  r"\text{Cauchy: }\langle e^{-ik\bar x_M}\rangle=\left(e^{-a|k|/M}\right)^M=e^{-a|k|}",
                  ("The average of M Cauchy variables has the same Cauchy density.", BC),
                  ("Takeaway: averaging helps only when the variance is finite.", GF)], gap=0.4)
        self.nar("Can the bound ever be reached? Put most of the weight at zero, and a little at plus and minus n. The variance works out to exactly one. The chance of being at distance n is exactly one over n squared. So no sharper general bound exists. For Cauchy variables, the characteristic function of each scaled sample is e to the minus a k over M. Multiplying M of them returns the original function. So the average is distributed exactly like a single sample. Compare running averages in a simulation. The Gaussian one settles to zero. The Cauchy one keeps jumping, because one huge sample can move it.",
                 [FadeIn(h), Create(ax.g)],
                 [FadeIn(spikes), FadeIn(sl), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[3])],
                 still(),
                 [Create(ax2.g), FadeIn(lc)],
                 cont(Create(cg), 2.5),
                 [cont(Create(cc), 3.0), FadeIn(eq[5])])

    # ================================================================ Q7
    def sc07a_s(self):
        h = head(7, "Stirling's formula from a contour integral")
        circ = Circle(radius=1.8, color=EC, stroke_width=4).move_to(P2(-3.8, -0.2))
        ax = VGroup(arr(P2(-6.5, -0.2), P2(-1.0, -0.2), GREY_B, 2.5, 0.15), arr(P2(-3.8, -2.7), P2(-3.8, 2.4), GREY_B, 2.5, 0.15))
        sad = Dot(P2(-2.0, -0.2), color=GLD, radius=0.12)
        sl = E("z=n", (-1.45, -0.65), 30, GLD, 1.4)
        pl = E(r"\text{complex }z\ \text{plane}", (-5.3, 2.4), 28, GREY_B, 3)
        st = col([r"e^z=\sum_n\frac{z^n}{n!}",
                  r"\frac1{n!}=\frac{1}{2\pi i}\oint\frac{e^z}{z^{n}}\frac{dz}{z}",
                  ("Evaluate it by the saddle point method.", GLD),
                  ("Compare with Stirling's formula, and give the relative error at n = 10.", GLD)], gap=0.6)
        self.nar("The number one over n factorial is the coefficient of z to the n in the series of e to the z. Complex analysis extracts any coefficient with a loop integral around the origin. Divide by z to the n plus one, and only the wanted term survives. The saddle point method approximates such integrals when n is large. Choose the loop to pass through the point where the integrand is stationary. Along the loop the integrand then has a sharp peak there, and only its neighbourhood matters. We then compare with Stirling's formula, and check how good it is at n equals ten.",
                 [FadeIn(h), FadeIn(st[0])],
                 [Create(ax), FadeIn(pl)],
                 [Create(circ), FadeIn(st[1])],
                 [FadeIn(st[2])],
                 [FadeIn(sad), FadeIn(sl)],
                 still(),
                 FadeIn(st[3]))

    def sc07b_s(self):
        h = head(7, "The saddle and the Gaussian integral")
        n = 10
        ax = Ax(-6.3, -2.2, 5.4, 3.9, (-3.14159, 3.14159), (0, 1.1), r"\theta", "")
        exact = ax.curve(lambda t: np.exp(n * (np.cos(t) - 1)), EC, n=300)
        gauss = ax.curve(lambda t: np.exp(-n * t * t / 2), GLD, n=300)
        l1 = E(r"e^{10(\cos\theta-1)}", (-5.2, 2.3), 28, EC, 3)
        l2 = E(r"e^{-10\theta^2/2}", (-2.2, 2.3), 28, GLD, 3)
        cap = N("size of the integrand around the circle, n = 10", (-3.6, -2.9), GREY_B, 20, 6)
        eq = col([r"f(z)=z-n\ln z,\quad f'(z)=1-\frac nz=0\Rightarrow z=n",
                  r"z=ne^{i\theta},\quad dz/z=i\,d\theta",
                  r"\frac1{n!}=\frac{n^{-n}}{2\pi}\int_{-\pi}^{\pi}e^{n(e^{i\theta}-i\theta)}d\theta",
                  r"e^{i\theta}-i\theta\approx 1-\theta^2/2",
                  r"\frac1{n!}\approx\frac{n^{-n}e^{n}}{2\pi}\int e^{-n\theta^2/2}d\theta",
                  r"=\frac{(e/n)^n}{\sqrt{2\pi n}}"], gap=0.3)
        self.nar("Write the integrand as e to the f, with the factor d z over z kept separate. Here f is z minus n log z. It is stationary at z equal to n, the saddle point. So take the loop to be the circle of radius n, parametrised by an angle theta. The integral becomes an ordinary integral over theta. Along the circle the size of the integrand is e to the n cosine theta. It is sharply peaked at theta zero. Expanding to second order, the linear terms cancel, leaving one minus theta squared over two. The peak is then a Gaussian, shown in gold against the true curve in blue. Extending the limits to infinity costs only an exponentially small amount. The Gaussian integral is root two pi over n, which gives the result.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [Create(ax.g), Create(exact), FadeIn(l1), FadeIn(cap)],
                 still(),
                 FadeIn(eq[3]),
                 [Create(gauss), FadeIn(l2)],
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])])

    def sc07c_s(self):
        h = head(7, "How good is it?")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 20), (0, 9), "n", r"\%", xt=(5, 10, 15), yt=(2, 4, 6, 8))

        def err(n):
            k = int(round(n))
            return 100 * (factorial(k) / (np.sqrt(TAU * k) * (k / np.e) ** k) - 1)

        pts = VGroup(*[Dot(ax.pt(k, err(k)), radius=0.06, color=EC) for k in range(1, 21)])
        ten = Circle(radius=0.2, color=GLD, stroke_width=4).move_to(ax.pt(10, err(10)))
        eq = col([r"n!\approx\sqrt{2\pi n}\,(n/e)^n\quad\text{(Stirling)}",
                  r"n=10:\ n!=3628800,\quad\text{Stirling}\approx3598696",
                  r"\text{relative error}\approx 0.84\%",
                  r"n!\approx\sqrt{2\pi n}\,(n/e)^n\left(1+\frac{1}{12n}\right)",
                  r"\text{error at }n=10:\ 0.0032\%",
                  ("Takeaway: a sharp peak turns a hard integral into a Gaussian one.", GF)], gap=0.45)
        self.nar("Turning our result upside down gives Stirling's formula exactly. So the saddle point method derives it. At n equals ten the true factorial is three million six hundred and twenty eight thousand eight hundred. Stirling gives about three million five hundred and ninety nine thousand. The formula falls short by nought point eight four percent. The dots show the error shrinking roughly like one over twelve n. Keeping that next correction, the error at ten drops to about three thousandths of a percent.",
                 [FadeIn(h), FadeIn(eq[0])],
                 [box(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 [FadeIn(eq[2]), box(eq[2])],
                 [Create(ax.g), FadeIn(pts), Create(ten)],
                 [FadeIn(eq[3]), FadeIn(eq[4]), FadeIn(eq[5])])

    # ================================================================ Q8
    def sc08a_s(self):
        h = head(8, "The largest of n random numbers")
        ln = Line(P2(-6.3, 0.0), P2(-1.0, 0.0), color=GREY_B, stroke_width=4)
        l0 = E("0", (-6.3, -0.4), 30, GREY_B, 1)
        l1 = E("1", (-1.0, -0.4), 30, GREY_B, 1)
        rng = np.random.RandomState(21)
        v = rng.rand(10)
        dots = VGroup(*[Dot(P2(-6.3 + 5.3 * u, 0.0), radius=0.1, color=EC) for u in v])
        mx = Dot(P2(-6.3 + 5.3 * v.max(), 0.0), radius=0.16, color=GLD)
        ml = E(r"x=\max", (-6.3 + 5.3 * v.max(), 0.6), 30, GLD, 2)
        st = col([r"r_1,\dots,r_n\ \text{independent, density }p(r)\ \text{on }(0,1)",
                  r"x=\max(r_1,\dots,r_n)",
                  ("Find the density of x.", GLD),
                  ("For uniform p find its mean and variance.", GLD),
                  ("Compare the shrinking of its width with the law for an average.", GLD)], gap=0.55)
        self.nar("Draw n independent numbers between zero and one, all from the same density p. Keep only the largest, and call it x. Here are ten draws, with the largest in gold. We want the probability density of x. For uniform draws we also want its mean and variance. Then we compare how fast its spread shrinks with the familiar one over root n law for an average.",
                 [FadeIn(h), Create(ln), FadeIn(l0), FadeIn(l1), FadeIn(st[0])],
                 [FadeIn(dots), FadeIn(st[1])],
                 [FadeIn(mx), FadeIn(ml)],
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 FadeIn(st[4]))

    def sc08b_s(self):
        h = head(8, "Cumulative probability does the work")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 1), (0, 10), "x", "p_n", xt=(0.5, 1), yt=(5, 10))
        cs = [ax.curve(lambda x, k=k: k * x ** (k - 1), c) for k, c in [(1, EC), (3, GF), (10, BC)]]
        lg = VGroup(E("n=1", (-5.0, 1.8), 28, EC, 2), E("n=3", (-5.0, 1.2), 28, GF, 2), E("n=10", (-5.0, 0.6), 28, BC, 2))
        eq = col([r"C(x)=\int_0^x p(r)\,dr",
                  r"P(\max\le x)=P(\text{all }r_i\le x)=C(x)^n",
                  r"p_n(x)=\frac{d}{dx}C^n=n\,p(x)\,C(x)^{n-1}",
                  r"\text{uniform: }p_n(x)=n\,x^{n-1}",
                  r"\langle x\rangle=\frac{n}{n+1},\quad\langle x^2\rangle=\frac{n}{n+2}",
                  r"\text{var}=\frac{n}{(n+1)^2(n+2)}\approx\frac1{n^2}",
                  ("Width about 1/n, not 1/sqrt(n): the max is pressed against the edge.", GF)], gap=0.34)
        self.nar("The trick is to use the cumulative probability, the chance that a draw is at most x. The largest number is at most x exactly when every draw is at most x. The draws are independent, so these chances multiply. Differentiating gives the density. For uniform draws, C is just x, so the density is n x to the n minus one. The curves show it for one, three and ten draws. The weight crowds toward one. Integrating x and x squared against it gives these averages. The variance is their difference, and for large n it behaves as one over n squared. So the width shrinks like one over n. An average shrinks only like one over root n. The maximum is pinned against a hard upper edge, which is why it sharpens faster.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 [FadeIn(eq[2]), box(eq[2])],
                 FadeIn(eq[3]),
                 [Create(ax.g), Create(cs[0]), FadeIn(lg[0])],
                 [Create(cs[1]), Create(cs[2]), FadeIn(lg[1]), FadeIn(lg[2])],
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 still(),
                 still(),
                 FadeIn(eq[6]))

    # ================================================================ Q9
    def sc09a_s(self):
        h = head(9, "The least biased speed distribution")
        box_ = Line(P2(-6.3, -0.2), P2(-1.0, -0.2), color=GREY_B, stroke_width=4)
        part = Dot(P2(-4.6, -0.2), radius=0.18, color=EC)
        va = arr(P2(-4.4, -0.2), P2(-2.9, -0.2), GLD, 6, 0.25)
        vl = E("v=?", (-3.4, 0.4), 34, GLD, 2)
        st = col([r"S[p]=-\int p(v)\ln p(v)\,dv",
                  ("Least biased: the largest S allowed by what we know.", WHITE),
                  r"\text{(a) only }\langle|v|\rangle=c\ \text{is known}",
                  r"\text{(b) only }\langle v^2\rangle=c^2\ \text{is known}",
                  ("(c) Which statement carries more information, and how many bits?", GLD)], gap=0.55)
        self.nar("A gas particle moves along a line, and we do not know the distribution of its velocity v. The entropy of a density, minus the integral of p log p, measures how much we do not know. The least biased guess is the density with the largest entropy among those that agree with our data. In the first case the data is the average of the absolute velocity. In the second case it is the average of the squared velocity. Then we compare how much each statement tells us, measured in bits.",
                 [FadeIn(h), Create(box_), FadeIn(part), GrowArrow(va), FadeIn(vl)],
                 FadeIn(st[0]),
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 FadeIn(st[4]))

    def sc09b_s(self):
        h = head(9, "Lagrange multipliers")
        ax = Ax(-6.3, -2.0, 5.4, 3.6, (-4, 4), (0, 0.55), "v/c", "p")
        p1 = ax.curve(lambda v: np.exp(-abs(v)) / 2, EC, n=401)
        p2 = ax.curve(lambda v: np.exp(-v * v / 2) / np.sqrt(TAU), GF)
        l1 = N("p1: exponential, peaked", (-3.6, -2.7), EC, 22, 5)
        l2 = N("p2: Gaussian", (-3.6, -3.2), GF, 22, 5)
        eq = col([r"\text{maximise }S-\alpha\!\left(\int p-1\right)-\gamma\!\left(\int|v|\,p-c\right)",
                  r"\frac{\delta}{\delta p}:\ -\ln p-1-\alpha-\gamma|v|=0",
                  r"p_1\propto e^{-\gamma|v|}",
                  r"\int p_1=1,\ \langle|v|\rangle=c:\quad p_1=\frac{e^{-|v|/c}}{2c}",
                  r"\langle v^2\rangle\ \text{constraint}:\quad p\propto e^{-\gamma v^2}",
                  r"p_2=\frac{e^{-v^2/2c^2}}{\sqrt{2\pi c^2}}"], gap=0.36)
        self.nar("To maximise with constraints, subtract each constraint times an unknown multiplier. Then vary the value of p at each velocity and set the result to zero. This forces the logarithm of p to be linear in the constrained quantity. With the absolute velocity, p is an exponential in the size of v. Normalising it, and demanding the average equals c, fixes both constants. With the squared velocity instead, the same steps give an exponential of v squared. Normalising gives the Gaussian, which is the Maxwell velocity distribution in one dimension. Plotted together, the exponential has a sharper peak and longer tails.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 [FadeIn(eq[2]), Create(ax.g)],
                 [FadeIn(eq[3]), box(eq[3]), Create(p1), FadeIn(l1)],
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5]), Create(p2), FadeIn(l2)],
                 still())

    def sc09c_s(self):
        h = head(9, "(c) Counting the information")
        bars = VGroup()
        for x, v, c, s in [(-5.0, 1.0 + np.log(2), EC, "S1"), (-2.6, 0.5 * np.log(TAU * np.e), GF, "S2")]:
            r = Rectangle(width=1.2, height=2.2 * v, color=c).set_fill(c, 0.5).move_to(P2(x, -2.0 + 1.1 * v))
            bars.add(VGroup(r, E(s[0] + "_" + s[1], (x, -2.5), 32, c, 1), E("%.3f" % v, (x, -2.0 + 2.2 * v + 0.35), 30, c, 2)))
        cl = N("entropies in nats, for c = 1", (-3.8, -3.2), GREY_B, 20, 5)
        eq = col([r"S_1=1+\ln 2c",
                  r"S_2=\tfrac12\ln(2\pi e\,c^2)",
                  r"\text{information}=-\text{entropy}",
                  r"I_2-I_1=\frac{S_1-S_2}{\ln2}\approx0.396\ \text{bits}",
                  ("The mean square statement restricts more.", WHITE),
                  r"\text{note: }p_1\ \text{has}\ \langle v^2\rangle=2c^2",
                  ("Takeaway: each constraint fixes the form of the exponent.", GF)], gap=0.36)
        self.nar("Now evaluate the two entropies. For the exponential it is one plus log two c. For the Gaussian it is one half log of two pi e c squared. A nat is entropy measured with natural logarithms. Information is what reduces entropy, so the difference in information is the difference in entropy with the sign reversed. Dividing by log two converts to bits. The Gaussian has less entropy, so knowing the mean square tells us about four tenths of a bit more. Note that the two statements use the same number c but mean different things. The exponential's mean square is two c squared, larger than c squared, so it is more spread out.",
                 [FadeIn(h), FadeIn(eq[0]), FadeIn(bars[0]), FadeIn(cl)],
                 [FadeIn(eq[1]), FadeIn(bars[1])],
                 still(),
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3]), box(eq[3])],
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 FadeIn(eq[6]))

    # ================================================================ Q10
    def sc10a_s(self):
        h = head(10, "A loaded die")
        fair = VGroup()
        ax = Ax(-6.3, -2.2, 5.2, 3.6, (0.4, 6.6), (0, 0.25), "", "p", xt=(1, 2, 3, 4, 5, 6))
        fair = ax.bars(range(1, 7), [1 / 6] * 6, EC, bw=0.7)
        p = 1 / (3 + 2 ** (8 / 3))
        vals = [p, (1 - 3 * p) / 4, (1 - 3 * p) / 4, (1 - 3 * p) / 4, (1 - 3 * p) / 4, 2 * p]
        load = ax.bars(range(1, 7), vals, GLD, bw=0.7)
        st = col([r"p_6=2\,p_1\quad\text{and nothing else is known}",
                  ("Find the least biased probabilities of the six faces.", GLD),
                  ("How many bits does the statement carry, compared with a fair die?", GLD),
                  r"S=-\sum_{i=1}^{6}p_i\ln p_i"], gap=0.6)
        self.nar("A die is loaded so that six comes up twice as often as one. That is all we are told. We want the least biased probabilities for all six faces, meaning the ones with the largest entropy consistent with the statement. Then we ask how many bits of information the statement carries, relative to a fair die. Here is the fair die for comparison.",
                 [FadeIn(h), FadeIn(st[0])],
                 still(),
                 [FadeIn(st[1]), FadeIn(st[3])],
                 FadeIn(st[2]),
                 [Create(ax.g), FadeIn(fair)])

    def sc10b_s(self):
        h = head(10, "Maximising the entropy")
        ax = Ax(-6.3, -2.2, 5.2, 3.6, (0.4, 6.6), (0, 0.25), "", "p", xt=(1, 2, 3, 4, 5, 6))
        fair = ax.bars(range(1, 7), [1 / 6] * 6, EC, bw=0.7)
        p = 1 / (3 + 2 ** (8 / 3))
        vals = [p, (1 - 3 * p) / 4, (1 - 3 * p) / 4, (1 - 3 * p) / 4, (1 - 3 * p) / 4, 2 * p]
        load = ax.bars(range(1, 7), vals, GLD, bw=0.7)
        labs = VGroup(*[Text("%.3f" % v, font_size=20).move_to(ax.pt(i + 1, v) + UP * 0.25) for i, v in enumerate(vals)])
        eq = col([r"p_1=p,\ p_6=2p,\ \text{others }r=\frac{1-3p}{4}",
                  r"S=-p\ln p-2p\ln 2p-4r\ln r",
                  r"\frac{dS}{dp}=-\ln p-2\ln 2p+3\ln r=0",
                  r"r^3=4p^3\ \Rightarrow\ r=2^{2/3}p",
                  r"p=\frac{1}{3+2^{8/3}}\approx0.107",
                  r"\log_2 6+\sum p_i\log_2 p_i\approx 0.027\ \text{bits}",
                  ("Takeaway: spread evenly over whatever the data does not pin down.", GF)], gap=0.3)
        self.nar("The four faces two to five are not mentioned, and entropy is concave, so they share equally. Call face one p, so face six is two p, and each of the others is r. Normalisation fixes r in terms of p. Now the entropy depends on one variable only. Setting its derivative to zero, the constant terms cancel and the logarithms remain. Exponentiating gives r cubed equal to four p cubed. So each middle face is about one point six times face one. Normalisation then gives p. The gold bars are the answer: face one low, face six high, the other four slightly above one sixth. The information is the drop in entropy from a fair die, only about three hundredths of a bit. A numerical optimiser over all six probabilities finds the same answer.",
                 [FadeIn(h), Create(ax.g), FadeIn(fair), FadeIn(eq[0])],
                 still(),
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 still(),
                 [FadeIn(eq[4]), box(eq[4])],
                 [ReplacementTransform(fair, load), FadeIn(labs)],
                 [FadeIn(eq[5]), box(eq[5])],
                 FadeIn(eq[6]))

    # ================================================================ Q11
    def joint(self, c, center, n=350, col_=EC, seed=6):
        rng = np.random.RandomState(seed)
        cov = np.linalg.inv(np.array([[1.0, c], [c, 1.0]]))
        pts = rng.multivariate_normal([0, 0], cov, n)
        g = VGroup()
        for x, y in pts:
            if abs(x) < 3.6 and abs(y) < 3.6:
                g.add(Dot(P2(center[0] + 0.6 * x, center[1] + 0.6 * y), radius=0.035, color=col_))
        return g

    def sc11a_s(self):
        h = head(11, "Mutual information")
        d0 = self.joint(0.0, (-3.8, -0.4))
        axes = VGroup(arr(P2(-6.3, -0.4), P2(-1.1, -0.4), GREY_B, 2.5, 0.15), arr(P2(-3.8, -3.0), P2(-3.8, 2.4), GREY_B, 2.5, 0.15))
        st = col([r"M=\sum_{x,y}p(x,y)\ln\frac{p(x,y)}{p_x(x)\,p_y(y)}",
                  r"p_x(x)=\sum_y p(x,y)\quad\text{(marginal)}",
                  r"\text{(a) write }M\ \text{with entropies; prove }M\ge0",
                  r"\text{(b) }p\propto\exp\!\left(-\tfrac{a}{2}x^2-\tfrac{b}{2}y^2-cxy\right)",
                  ("Condition on a, b, c, and M in terms of the correlation.", GLD)], gap=0.55)
        self.nar("How much does knowing one variable tell us about another? The mutual information M answers this. It compares the joint probability with the product of the two separate ones, called marginals. A marginal is obtained by summing over the other variable. If the two variables are independent, the ratio is one and M vanishes. We first express M through entropies and prove it is never negative. Then we evaluate it for a two variable Gaussian, stating when that density makes sense.",
                 [FadeIn(h), FadeIn(st[0])],
                 ApplyMethod(st[0].set_color, GLD),
                 [FadeIn(st[1]), Create(axes)],
                 still(),
                 FadeIn(d0),
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(st[4])])

    def sc11b_s(self):
        h = head(11, "(a) Entropies, and positivity")
        ax = Ax(-6.3, -2.4, 5.0, 4.2, (0, 3.5), (-2, 2.5), "u", "", xt=(1, 2, 3))
        c1 = ax.curve(lambda u: np.log(u) if u > 0.02 else -2, EC, a=0.13, n=300)
        c2 = ax.curve(lambda u: u - 1, GLD)
        l1 = E(r"\ln u", (-1.6, -0.3), 30, EC, 2)
        l2 = E(r"u-1", (-3.4, 1.9), 30, GLD, 2)
        eq = col([r"\ln\frac{p}{p_xp_y}=\ln p-\ln p_x-\ln p_y",
                  r"M=S(x)+S(y)-S(x,y)",
                  r"\ln u\le u-1\quad(\text{equality only at }u=1)",
                  r"-M=\sum p\,\ln\frac{p_xp_y}{p}\le\sum p\left(\frac{p_xp_y}{p}-1\right)",
                  r"=\sum p_xp_y-\sum p=1-1=0",
                  r"M\ge0,\quad M=0\iff p(x,y)=p_x(x)\,p_y(y)"], gap=0.4)
        self.nar("Split the logarithm into three pieces. Summing the joint probability over y turns the second piece into the entropy of x, and likewise for y. So M is the sum of the two separate entropies minus the joint entropy. To prove positivity, use one geometric fact. The logarithm lies below its tangent line u minus one, and touches it only at u equals one. Apply it to minus M, with u the ratio of the product of marginals to the joint probability. The right side collapses to the difference of two normalisations, which is zero. So M is never negative. It vanishes only when the ratio is one everywhere, that is, when the variables are independent.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 [FadeIn(eq[1]), box(eq[1])],
                 [FadeIn(eq[2]), Create(ax.g)],
                 [Create(c2), Create(c1), FadeIn(l1), FadeIn(l2)],
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 still())

    def sc11c_s(self):
        h = head(11, "(b) The Gaussian pair")
        axes = VGroup(arr(P2(-6.3, -0.4), P2(-1.1, -0.4), GREY_B, 2.5, 0.15), arr(P2(-3.8, -3.0), P2(-3.8, 2.4), GREY_B, 2.5, 0.15))
        d0 = self.joint(0.0, (-3.8, -0.4))
        d1 = self.joint(-0.6, (-3.8, -0.4))
        d2 = self.joint(-0.93, (-3.8, -0.4))
        l0 = E(r"\rho=0,\ M=0", (-5.0, 2.7), 28, EC, 3)
        l1 = E(r"\rho=0.6,\ M=0.22", (-5.0, 2.7), 28, EC, 3)
        l2 = E(r"\rho=0.93,\ M=1.00", (-5.0, 2.7), 28, EC, 3)
        eq = col([r"\text{normalisable}:\ a>0,\ b>0,\ ab>c^2",
                  r"\text{covariance}=\begin{pmatrix}a&c\\c&b\end{pmatrix}^{-1}",
                  r"\rho=\frac{\langle xy\rangle}{\sqrt{\langle x^2\rangle\langle y^2\rangle}}=-\frac{c}{\sqrt{ab}}",
                  r"S=\tfrac12\ln\!\left[(2\pi e)^d\det C\right]",
                  r"M=-\tfrac12\ln\!\left(1-\frac{c^2}{ab}\right)=-\tfrac12\ln(1-\rho^2)",
                  ("Takeaway: M counts all dependence; it is zero only for independence.", GF)], gap=0.34)
        self.nar("The exponent is a quadratic form. It must grow in every direction, so that the density can be normalised. That requires a and b positive, and a b larger than c squared. For a Gaussian, the covariance matrix is the inverse of the matrix of the quadratic form. Its off diagonal element divided by the two standard deviations is the correlation coefficient rho. A d dimensional Gaussian has entropy one half log of two pi e to the d times the determinant of its covariance. Subtracting the joint entropy from the two marginal ones, almost everything cancels. The samples here have a equal to b equal to one. With c zero the cloud is round and M vanishes. As c grows in size the cloud tilts and narrows. Near perfect correlation M grows without bound.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])],
                 [Create(axes)],
                 [FadeIn(d0), FadeIn(l0)],
                 [FadeOut(d0, l0), FadeIn(d1), FadeIn(l1)],
                 [FadeOut(d1, l1), FadeIn(d2), FadeIn(l2), FadeIn(eq[5])])

    def sc99_end(self):
        self.end_card("SMQ02", "Practice problems: basic principles and the microcanonical ensemble", course=COURSE)
