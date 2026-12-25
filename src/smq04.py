"""SMQ04: practice questions 38 to 47, the grand canonical ensemble."""
from math import comb, factorial, lgamma
from smqhelp_B import *


class SMQ04(PH):
    def sc00_title(self):
        self.title_card("SMQ04", "Practice problems: the grand canonical ensemble", course=COURSE)

    # ================================================================ Q38
    def sc38a_s(self):
        h = head(38, "Molecules in a part of a vessel")
        b, d = gasbox((-3.8, -0.3), 4.6, 3.6, 70, 11, r=0.055)
        sub = Rectangle(width=1.6, height=1.5, color=GLD, stroke_width=4).set_fill(GLD, 0.1).move_to(P2(-4.6, 0.2))
        sl = E(r"V=pV_0", (-4.6, 1.25), 28, GLD, 2)
        vl = E(r"V_0,\ N_0\ \text{molecules}", (-3.8, -2.6), 30, GREY_B, 4)
        st = col([r"N_0\ \text{independent molecules in volume }V_0",
                  r"P(N):\ \text{probability that a part }V=pV_0\ \text{holds }N",
                  ("(a) Show the mean is N0 p and the rms spread is the square root of N0 p (1-p).", GLD),
                  ("(b) Gaussian form when both N0 p and N0 (1-p) are large.", GLD),
                  ("(c) Poisson form when p is small and N is far below N0.", GLD),
                  ("Key idea: each molecule is an independent yes or no trial.", GF)], gap=0.45)
        self.nar("A vessel of volume V zero holds N zero molecules that do not affect each other. We look at a smaller region, a fraction p of the volume, outlined in gold. The number N inside it keeps changing as molecules wander in and out. We want the probability of finding N of them there. First its mean and root mean square spread, which is the square root of the variance. Then two limiting shapes of the distribution. The key idea is that each molecule is inside or outside, independently of the others.",
                 [FadeIn(h), Create(b), FadeIn(d), FadeIn(vl)],
                 [Create(sub), FadeIn(sl), FadeIn(st[0])],
                 still(),
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(st[4])],
                 FadeIn(st[5]))

    def sc38b_s(self):
        h = head(38, "(a) The binomial distribution")
        ax = Ax(-6.2, -2.2, 4.8, 3.8, (-0.5, 16), (0, 0.22), "N", "P", xt=(0, 4, 8, 12, 16))
        xs = range(17)
        b1 = ax.bars(xs, [comb(20, n) * 0.3 ** n * 0.7 ** (20 - n) for n in xs], EC)
        nl = E(r"N_0=20,\ p=0.3", (-3.2, 1.6), 30, EC, 3)
        mk = ax.vline(6, GLD, 0.21)
        sp = Line(ax.pt(6 - 2.05, 0.11), ax.pt(6 + 2.05, 0.11), color=GF, stroke_width=6)
        eq = col([r"P(N)=\binom{N_0}{N}p^N(1-p)^{N_0-N}",
                  r"N=\sum_{j=1}^{N_0}\eta_j,\quad\eta_j=1\ (\text{inside}),\ 0\ (\text{outside})",
                  r"\langle\eta\rangle=p,\quad\langle\eta^2\rangle=p",
                  r"\text{var}(\eta)=p-p^2=p(1-p)",
                  r"\bar N=N_0p",
                  r"(\Delta N)_{\rm rms}=\sqrt{N_0p(1-p)}"], gap=0.4)
        self.nar("The chance that a particular set of N molecules is inside, and all others outside, is p to the N times one minus p to the rest. Multiply by the number of ways of choosing that set. This is the binomial distribution. For the mean and spread, give each molecule a variable eta, equal to one inside and zero outside. Its mean is p, and since one squared is one, its mean square is also p. So its variance is p times one minus p. N is the sum of all these variables. Means add, giving N zero p. Because the molecules are independent, variances add too, and the square root gives the spread.",
                 [FadeIn(h), Create(ax.g), FadeIn(b1), FadeIn(nl)],
                 FadeIn(eq[0]),
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 still(),
                 [FadeIn(eq[4]), box(eq[4]), Create(mk)],
                 [FadeIn(eq[5]), box(eq[5]), Create(sp)])

    def sc38c_s(self):
        h = head(38, "(b), (c) Two limits")
        ax = Ax(-6.2, -2.2, 4.8, 3.8, (-0.5, 16), (0, 0.3), "N", "P", xt=(0, 4, 8, 12, 16))
        xs = range(17)

        def bino(M, p):
            return ax.bars(xs, [comb(M, n) * p ** n * (1 - p) ** (M - n) if n <= M else 0 for n in xs], EC)

        b1 = bino(16, 0.5)
        g = ax.curve(lambda x: np.exp(-(x - 8) ** 2 / 8) / np.sqrt(8 * PI), GLD)
        l1 = E(r"N_0=16,\ p=\tfrac12", (-2.6, 1.8), 28, GLD, 3)
        b2 = bino(1000, 0.003)
        po = VGroup(*[ax.dot(n, np.exp(-3) * 3 ** n / factorial(n), GF, 0.08) for n in xs])
        l2 = E(r"N_0=1000,\ p=0.003", (-2.6, 1.8), 28, GF, 3)
        eq = col([r"f(N)=\ln P(N),\quad\ln n!\approx n\ln n-n",
                  r"f''(\bar N)=-\frac1{\bar N}-\frac1{N_0-\bar N}=-\frac{1}{N_0p(1-p)}",
                  r"P(N)\approx\frac{e^{-(N-\bar N)^2/2N_0p(1-p)}}{\sqrt{2\pi N_0p(1-p)}}",
                  r"\frac{N_0!}{(N_0-N)!}\approx N_0^N",
                  r"(1-p)^{N_0-N}\approx e^{-N_0p}",
                  r"P(N)\approx\frac{\bar N^Ne^{-\bar N}}{N!}",
                  ("Takeaway: in a gas, density fluctuations are of relative size one over root N.", GF)], gap=0.22)
        self.nar("For the Gaussian, expand the logarithm of P about its peak, using Stirling's formula for the factorials. The first derivative vanishes at the peak, and the second derivative is this. So near the peak the logarithm is a downward parabola, which means a Gaussian, normalised in the usual way. Even sixteen molecules, split half and half, follow it closely. For the Poisson limit, p is tiny and N is much smaller than N zero. Then the ratio of factorials is about N zero to the power N. And the last factor becomes an exponential. Together they give the Poisson distribution, with a single parameter, the mean. A thousand molecules with p equal to nought point nought nought three show it: bars and green dots agree. The relative spread is about one over root N, so macroscopic densities are very sharp.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), box(eq[2])],
                 [Create(ax.g), FadeIn(b1), Create(g), FadeIn(l1)],
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 [ReplacementTransform(b1, b2), FadeOut(g, l1), FadeIn(po), FadeIn(l2)],
                 FadeIn(eq[6]))

    # ================================================================ Q39
    def terms(self, ax, nb, col=EC):
        xs = np.linspace(0.02, 2, 400)

        def f(x):
            n = nb * x
            return np.exp(n * np.log(nb) - lgamma(n + 1) - (nb * np.log(nb) - lgamma(nb + 1)))

        return ax.curve(f, col, a=0.02, b=2, n=500)

    def sc39a_s(self):
        h = head(39, "Keeping only the largest term")
        ax = Ax(-6.2, -2.2, 4.8, 3.8, (0, 2), (0, 1.08), r"N/N^*", r"T_N/T^*", xt=(1,), yt=(1,))
        c = self.terms(ax, 10)
        l1 = E(r"N^*=10", (-2.4, 1.3), 30, EC, 2)
        st = col([r"\mathcal Q=\sum_{N}z^NQ_N(V,T),\quad z=e^{\mu/kT}",
                  r"T_N=z^NQ_N\ge0",
                  ("Show: in the thermodynamic limit, ln Q equals the log of the largest term.", GLD),
                  ("Say what this means for the two ensembles.", GLD),
                  ("Where does the argument fail?", GLD),
                  ("Key idea: the sum is squeezed between one term and that term times a count of order V.", GF)], gap=0.42)
        self.nar("The grand partition function, written as script Q, sums over all particle numbers N. Q N is the canonical partition function for N particles, and z is the fugacity, e to the mu over k T. Mu is the chemical potential. Each term is positive, and there is a largest one. We must show that its logarithm is enough when the system is large. The thermodynamic limit means volume and particle number grow together at fixed density. The curve shows the terms of an ideal gas, divided by the largest.",
                 [FadeIn(h), FadeIn(st[0])],
                 still(),
                 still(),
                 FadeIn(st[1]),
                 [FadeIn(st[2]), FadeIn(st[3]), FadeIn(st[4])],
                 FadeIn(st[5]),
                 [Create(ax.g), Create(c), FadeIn(l1)])

    def sc39b_s(self):
        h = head(39, "The squeeze")
        ax = Ax(-6.2, -2.2, 4.8, 3.8, (0, 2), (0, 1.08), r"N/N^*", r"T_N/T^*", xt=(1,), yt=(1,))
        c1, c2, c3 = self.terms(ax, 10), self.terms(ax, 100), self.terms(ax, 2000)
        l1 = E(r"N^*=10", (-2.4, 1.3), 30, EC, 2)
        l2 = E(r"N^*=100", (-2.4, 1.3), 30, EC, 2)
        l3 = E(r"N^*=2000", (-2.4, 1.3), 30, EC, 2)
        eq = col([r"T^*\le\mathcal Q\lesssim(M+1)\,T^*",
                  r"M:\ \text{number of terms that matter},\ M=O(V)",
                  r"\ln T^*\le\ln\mathcal Q\le\ln T^*+\ln(M+1)",
                  r"\ln T^*=O(V),\qquad\ln(M+1)=O(\ln V)",
                  r"\frac{\ln\mathcal Q}{V}\to\frac{\ln T^*}{V}",
                  r"\text{maximum: }\ln z=-\partial_N\ln Q_N\ \Rightarrow\ \mu=\partial_NA",
                  r"PV=kT\ln T^*=\mu N-A"], gap=0.3)
        self.nar("The sum is at least its largest term. It is also at most the number of terms that matter, times the largest one. Terms far beyond the peak fall off faster than a geometric series, so they add almost nothing. That number M grows only in proportion to the volume. Take logarithms. The largest term has a logarithm proportional to V, while the correction grows only like the logarithm of V. Divided by V, the correction disappears. The peak also sharpens relative to its position as the system grows. Where is the peak? Setting the derivative in N to zero gives mu equal to the N derivative of the free energy A. Then P V equals mu N minus A. This is the Legendre transform, so both ensembles give the same thermodynamics.",
                 [FadeIn(h), Create(ax.g), Create(c1), FadeIn(l1), FadeIn(eq[0])],
                 still(),
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])],
                 [ReplacementTransform(c1, c2), ReplacementTransform(l1, l2)],
                 still(),
                 FadeIn(eq[5]),
                 FadeIn(eq[6]),
                 [ReplacementTransform(c2, c3), ReplacementTransform(l2, l3), box(eq[6])])

    def sc39c_s(self):
        h = head(39, "Where it fails")
        ax = Ax(-6.2, -2.2, 4.8, 3.8, (0, 2), (0, 1.08), r"N/\bar N", r"T_N/T^*", xt=(1,), yt=(1,))

        def flat(x):
            return 0.5 * (np.tanh((x - 0.45) / 0.06) - np.tanh((x - 1.55) / 0.06))

        def two(x):
            return np.exp(-(x - 0.5) ** 2 / 0.008) + np.exp(-(x - 1.5) ** 2 / 0.008)

        c1 = ax.curve(flat, BC)
        c2 = ax.curve(two, PUR)
        l1 = N("schematic: coexistence, a plateau of N", (-3.8, -3.1), BC, 20, 5)
        l2 = N("schematic: two equal peaks", (-3.8, -3.1), PUR, 20, 5)
        eq = col([("The logarithm of the sum still equals the largest term per unit volume.", WHITE),
                  ("What fails is the claim that N hardly fluctuates.", GLD),
                  ("First order coexistence: many values of N are about equally likely.", BC),
                  ("Critical point: the compressibility diverges, so fluctuations become very large.", WHITE),
                  ("Ideal Bose gas below its condensation temperature: the ground state number fluctuates on the scale of N.", WHITE),
                  ("Takeaway: ensembles agree when the distribution of N has one narrow peak.", GF)], gap=0.22)
        self.nar("The squeeze itself is safe: ln of the sum still matches the largest term per unit volume. What can fail is the idea that the two ensembles describe the same fluctuations. When liquid and gas coexist, the amounts of each can vary at no cost. So in bulk terms a whole range of N is equally likely, though interface costs can leave two separate peaks. These curves are sketches, not calculations. At a critical point the compressibility diverges, and fluctuations of N become anomalously large. In the ideal Bose gas below condensation, the grand ensemble predicts huge ground state fluctuations that a fixed number system lacks. So the ensembles are interchangeable only when the distribution of N has one narrow peak.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), Create(ax.g), Create(c1), FadeIn(l1)],
                 [ReplacementTransform(c1, c2), ReplacementTransform(l1, l2)],
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]))

    # ================================================================ Q40
    def sc40a_s(self):
        h = head(40, "Two formulas for the entropy")
        b, d = gasbox((-3.8, -0.1), 2.2, 2.0, 16, 4)
        res = RoundedRectangle(corner_radius=0.2, width=5.0, height=4.4, color=BC, stroke_width=3).move_to(P2(-3.8, -0.1))
        rl = N("reservoir: fixes T and mu", (-3.8, 1.75), BC, 20, 4)
        a1 = arr(P2(-2.9, -0.1), P2(-1.7, -0.1), GLD, 4, 0.18)
        a2 = arr(P2(-5.9, -0.6), P2(-4.7, -0.6), EC, 4, 0.18)
        al = N("energy and particles pass both ways", (-3.8, -1.9), GREY_B, 20, 4.6)
        st = col([r"q=\ln\mathcal Q=\frac{PV}{kT},\quad\mathcal Q=\sum_{N,s}z^Ne^{-\beta E_s}",
                  r"S=kT\left(\frac{\partial q}{\partial T}\right)_{z,V}-Nk\ln z+kq",
                  r"\text{show }S=k\left[\frac{\partial(Tq)}{\partial T}\right]_{\mu,V}",
                  r"\text{show also }S=-k\sum_{N,s}P_{N,s}\ln P_{N,s}",
                  r"P_{N,s}=z^Ne^{-\beta E_s}/\mathcal Q",
                  ("Key idea: at fixed chemical potential, z changes when T changes.", GF)], gap=0.42)
        self.nar("The system exchanges energy and particles with a large reservoir. The reservoir fixes the temperature and the chemical potential mu. The logarithm of the grand partition function, called q, equals P V over k T. Here z is e to the mu over k T, and beta is one over k T. N denotes the mean particle number. We are given the entropy in terms of derivatives at fixed z. We must rewrite it at fixed mu, and also as a Gibbs sum over probabilities. The key idea is the chain rule, because fixing mu is not the same as fixing z.",
                 [FadeIn(h), Create(res), Create(b), FadeIn(d), FadeIn(rl)],
                 [Create(a1), Create(a2), FadeIn(al)],
                 FadeIn(st[0]),
                 still(),
                 still(),
                 FadeIn(st[1]),
                 [FadeIn(st[2]), FadeIn(st[3]), FadeIn(st[4])],
                 FadeIn(st[5]))

    def sc40b_s(self):
        h = head(40, "Chain rule, then the Gibbs sum")
        mu = -2.0
        ax = Ax(-6.2, -2.4, 4.8, 3.8, (0.2, 2), (0, 2.6), "T", "Tq", xt=(1,), yt=(1, 2))
        f = lambda T: T * np.exp(mu / T) * T ** 1.5
        c = ax.curve(f, GLD)
        T0 = 1.3
        sl = np.exp(mu / T0) * T0 ** 1.5 * (2.5 - mu / T0)
        tan = Line(ax.pt(T0 - 0.35, f(T0) - 0.35 * sl), ax.pt(T0 + 0.35, f(T0) + 0.35 * sl), color=WHITE, stroke_width=4)
        d = ax.dot(T0, f(T0), GF, 0.1)
        nl = N("illustration: ideal gas, mu = -2. slope = S/k", (-3.8, -3.3), GREY_B, 20, 5.4)
        eq = col([r"N=z\,(\partial q/\partial z)_T",
                  r"\left(\frac{\partial z}{\partial T}\right)_\mu=-\frac{z\mu}{kT^2}=-\frac{z\ln z}{T}",
                  r"\left(\frac{\partial q}{\partial T}\right)_\mu=\left(\frac{\partial q}{\partial T}\right)_z-\frac{N\ln z}{T}",
                  r"k\,\partial_T(Tq)_\mu=kq+kT(\partial_Tq)_z-Nk\ln z=S",
                  r"\ln P_{N,s}=N\ln z-\beta E_s-q",
                  r"-k\sum P\ln P=k\left[q-N\ln z+\beta U\right]",
                  r"U=kT^2(\partial_Tq)_z\ \Rightarrow\ \text{the same }S"], gap=0.3)
        self.nar("First note that the mean number is z times the z derivative of q. At fixed mu, z still depends on temperature, and differentiating the exponential gives this. The chain rule then splits the derivative of q at fixed mu into two pieces. The second piece is minus N ln z over T. Now differentiate the product T times q. You get q, plus T times that derivative, which is exactly the given expression for the entropy. On the plot, the slope of T q at fixed mu is the entropy divided by k. Now the Gibbs form. The logarithm of each probability has three terms. Averaging minus that over the distribution gives q, minus N ln z, plus beta times the mean energy U. The mean energy is k T squared times the temperature derivative of q. Substituting it gives the same expression again.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 still(),
                 [FadeIn(eq[3]), box(eq[3])],
                 [Create(ax.g), Create(c), Create(tan), FadeIn(d), FadeIn(nl)],
                 still(),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 FadeIn(eq[6]),
                 box(eq[6]))
        self.nar("Takeaway: in the grand ensemble, temperature derivatives must say what is held fixed.", still())

    # ================================================================ Q41
    def spring(self, a, b, col=GREY_B):
        a, b = np.array(a), np.array(b)
        u = (b - a) / np.linalg.norm(b - a)
        n = np.array([-u[1], u[0], 0.0])
        pts = [a] + [a + (b - a) * (i + 1) / 14 + n * (0.16 if i % 2 else -0.16) for i in range(12)] + [b]
        return path(pts, col, 3)

    def molecule(self, c, ang, r):
        c = P2(*c)
        u = np.array([np.cos(ang), np.sin(ang), 0.0])
        a, b = c - u * r / 2, c + u * r / 2
        return VGroup(self.spring(a, b), Dot(a, radius=0.2, color=EC), Dot(b, radius=0.2, color=EC), Dot(c, radius=0.07, color=GLD))

    def sc41a_s(self):
        h = head(41, "Diatomic molecules joined by a spring")
        m0 = self.molecule((-3.8, -0.3), 0.4, 2.2)
        m1 = self.molecule((-3.8, -0.3), 1.0, 3.2)
        m2 = self.molecule((-3.8, -0.3), 1.7, 1.4)
        rl = N("blue: atoms. gold: centre of mass", (-3.8, -2.8), GREY_B, 20, 5)
        st = col([r"H=\frac{\mathbf p_1^2+\mathbf p_2^2}{2m}+\tfrac12K|\mathbf r_1-\mathbf r_2|^2",
                  ("N such molecules, not interacting with one another, classical.", WHITE),
                  ("Find A, mu, P and CV, and the mean square separation.", GLD),
                  ("Check the heat capacity by equipartition.", GLD),
                  r"\mathbf R=\tfrac12(\mathbf r_1+\mathbf r_2),\quad\mathbf r=\mathbf r_1-\mathbf r_2",
                  r"H=\frac{\mathbf P^2}{4m}+\frac{\mathbf p^2}{m}+\tfrac12Kr^2"], gap=0.42)
        self.nar("Each molecule is two atoms of mass m, joined by a spring of constant K. The molecules do not interact with one another. We want the free energy, chemical potential, pressure and heat capacity, and the average square of the bond length. The key idea is to change variables. Use the centre of mass, capital R, and the separation, small r. The total mass is two m, and the reduced mass for the relative motion is m over two. The Hamiltonian then splits into free motion and an oscillator.",
                 [FadeIn(h), FadeIn(m0), FadeIn(st[0]), FadeIn(rl)],
                 [Transform(m0, m1), FadeIn(st[1])],
                 [Transform(m0, m2), FadeIn(st[2]), FadeIn(st[3])],
                 still(),
                 FadeIn(st[4]),
                 still(),
                 FadeIn(st[5]))

    def sc41b_s(self):
        h = head(41, "One molecule's partition function")
        m0 = self.molecule((-3.8, -0.3), 0.4, 2.2)
        m1 = self.molecule((-3.8, -0.3), 1.0, 3.0)
        m2 = self.molecule((-3.8, -0.3), 1.7, 1.5)
        eq = col([r"\text{centre of mass: }V\left(\frac{4\pi mkT}{h^2}\right)^{3/2}",
                  r"\text{relative momentum: }\left(\frac{\pi mkT}{h^2}\right)^{3/2}",
                  r"\text{relative position: }\int e^{-Kr^2/2kT}d^3r=\left(\frac{2\pi kT}{K}\right)^{3/2}",
                  r"Q_1=V\left(\frac{2\pi mkT}{h^2}\right)^{3}\left(\frac{2\pi kT}{K}\right)^{3/2}",
                  r"Q_1\propto V\,T^{9/2}",
                  ("Assumes the bond is much shorter than the size of the vessel.", GREY_B),
                  ("Identical atoms add a factor 1/2. It shifts only mu and the entropy.", GREY_B)], gap=0.2)
        self.nar("The centre of mass, with mass two m, gives the volume times a momentum factor. The relative momentum uses the reduced mass, m over two. The relative position is a Gaussian integral, extended to all space. That is valid because the bond is tiny compared with the vessel. Multiply the three factors. The product of the two momentum factors is a single cube. So Q one is proportional to V times T to the power nine halves. If the two atoms are identical, divide by two, which changes no energy or pressure.",
                 [FadeIn(h), FadeIn(m0), FadeIn(eq[0])],
                 [Transform(m0, m1), FadeIn(eq[1])],
                 FadeIn(eq[2]),
                 FadeIn(eq[5]),
                 FadeIn(eq[3]),
                 [box(eq[3])],
                 [Transform(m0, m2), FadeIn(eq[4])],
                 FadeIn(eq[6]))

    def sc41c_s(self):
        h = head(41, "Thermodynamics and the check")
        cells = VGroup()
        names = [r"P_x", r"P_y", r"P_z", r"p_x", r"p_y", r"p_z", r"r_x", r"r_y", r"r_z"]
        for i, n in enumerate(names):
            c = [GF, EC, BC][i // 3]
            s = Square(side_length=1.0, color=c, stroke_width=3).set_fill(c, 0.15).move_to(P2(-5.2 + 1.3 * (i % 3), 1.2 - 1.3 * (i // 3)))
            cells.add(VGroup(s, MathTex(n, font_size=34).move_to(s)))
        cl = N("nine squared terms, each worth k/2", (-3.9, -2.5), GREY_B, 20, 5)
        eq = col([r"\mathcal Q=\sum_N\frac{(zQ_1)^N}{N!}=e^{zQ_1},\quad N=zQ_1",
                  r"\mu=-kT\ln(Q_1/N)",
                  r"A=-NkT\left[\ln(Q_1/N)+1\right]",
                  r"PV=kT\ln\mathcal Q=NkT",
                  r"U=\tfrac92NkT,\qquad C_V=\tfrac92Nk",
                  r"\langle r^2\rangle=3kT/K",
                  ("Takeaway: count quadratic terms. Potential terms count too, but a free centre of mass position does not.", GF)], gap=0.3)
        self.nar("For independent identical molecules the grand partition function is an exponential, and the mean number is z Q one. Solving for z gives the chemical potential. The free energy is mu N minus P V. The logarithm of the grand partition function is just N, so we get the ideal gas law. Since Q one goes as T to the nine halves, the energy is nine halves N k T, and C V is nine halves N k. The separation has a Gaussian distribution in three components, each with variance k T over K. So its mean square is three k T over K. Equipartition agrees: six momentum terms and three spring terms, nine halves of k. The centre of mass position appears in no energy term, so it adds nothing.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])],
                 still(),
                 [FadeIn(eq[5]), box(eq[5])],
                 [FadeIn(cells), FadeIn(cl)],
                 FadeIn(eq[6]))

    # ================================================================ Q42
    def surface(self, theta, seed=9):
        rng = np.random.RandomState(seed)
        order = rng.permutation(32)
        g = VGroup()
        for k in order[:int(round(32 * theta))]:
            g.add(Dot(P2(-5.9 + 0.6 * (k % 8), -2.0 + 0.6 * (k // 8)), radius=0.21, color=GLD))
        return g

    def sites(self):
        return VGroup(*[Square(side_length=0.54, color=GREY_B, stroke_width=2).move_to(P2(-5.9 + 0.6 * (k % 8), -2.0 + 0.6 * (k // 8))) for k in range(32)])

    def sc42a_s(self):
        h = head(42, "Adsorption on a surface")
        s = self.sites()
        a0 = self.surface(0.3)
        gas = VGroup(*[Dot(P2(x, y), radius=0.12, color=EC) for x, y in [(-5.5, 1.3), (-4.6, 2.0), (-3.7, 0.9), (-2.9, 1.8), (-2.0, 1.1), (-5.0, 0.5)]])
        gl = N("ideal gas at pressure P", (-3.8, 2.6), EC, 20, 4)
        sl = N("surface with N0 sites", (-3.8, -2.8), GREY_B, 20, 4)
        st = col([r"N_0\ \text{sites, each empty or holding one molecule}",
                  r"a(T):\ \text{partition function of one adsorbed molecule}",
                  ("(includes the binding energy)", GREY_B),
                  r"\theta=\langle N\rangle/N_0\quad(\text{coverage})",
                  ("Find the Langmuir relation between P and coverage, and the variance of N.", GLD),
                  ("Key idea: the surface is a grand canonical system, and the gas sets z.", GF)], gap=0.4)
        self.nar("Gas molecules can stick to special sites on a surface, at most one per site. The quantity a of T is the partition function of one stuck molecule, including its binding energy. The gas above has pressure P. We want the fraction of occupied sites, theta, as a function of pressure. We also want how much the number of stuck molecules fluctuates. The key idea is that the surface exchanges particles with the gas, which therefore fixes its fugacity z.",
                 [FadeIn(h), Create(s), FadeIn(sl), FadeIn(st[0])],
                 [FadeIn(a0), FadeIn(st[1]), FadeIn(st[2])],
                 [FadeIn(gas), FadeIn(gl)],
                 FadeIn(st[3]),
                 FadeIn(st[4]),
                 FadeIn(st[5]))

    def sc42b_s(self):
        h = head(42, "The Langmuir isotherm")
        s = self.sites()
        a1, a2, a3 = self.surface(0.2), self.surface(0.5), self.surface(0.8)
        ax = Ax(-5.9, 0.6, 4.4, 1.9, (0, 5), (0, 1.05), r"P/P_0", r"\theta", xt=(1, 3), yt=(1,))
        c = ax.curve(lambda x: x / (1 + x), GLD)
        d1, d2, d3 = [ax.dot(x, x / (1 + x), WHITE, 0.09) for x in (0.25, 1, 4)]
        eq = col([r"\mathcal Q_{\rm surf}=(1+za)^{N_0}",
                  r"\theta=\frac1{N_0}z\,\partial_z\ln\mathcal Q=\frac{za}{1+za}",
                  r"\text{gas: }N_g=zV/\lambda^3,\ P=N_gkT/V\ \Rightarrow\ z=\frac{P\lambda^3}{kT}",
                  r"\theta=\frac{P}{P+P_0},\quad P_0=\frac{kT}{a\lambda^3}",
                  r"P=\frac{P_0\,\theta}{1-\theta}",
                  r"\text{var}(N)=z\,\partial_z\langle N\rangle=N_0\theta(1-\theta)",
                  ("Takeaway: excluded sites give saturation and reduce the fluctuations.", GF)], gap=0.28)
        self.nar("The sites are independent. Each contributes one for being empty, plus z a for being filled, so the surface partition function is a power. The mean number is z times the z derivative of its logarithm. So the coverage is z a over one plus z a. Now the gas. For an ideal gas without internal structure, z equals pressure times lambda cubed over k T. Lambda is the thermal wavelength, h over the root of two pi m k T. An internal partition function of the gas molecule would simply divide z. Insert z, and define the pressure P zero. Watch the surface fill as pressure rises along the curve. At P zero half the sites are filled. Solving for the pressure gives the Langmuir form. For the variance, differentiate the mean once more with respect to ln z. It is smaller than a Poisson value, because a filled site cannot take another molecule.",
                 [FadeIn(h), Create(s), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 still(),
                 FadeIn(eq[2]),
                 still(),
                 still(),
                 [FadeIn(eq[3]), box(eq[3]), Create(ax.g), Create(c)],
                 [FadeIn(a1), FadeIn(d1)],
                 [FadeOut(a1, d1), FadeIn(a2), FadeIn(d2)],
                 [FadeOut(a2, d2), FadeIn(a3), FadeIn(d3), FadeIn(eq[4])],
                 [FadeIn(eq[5]), box(eq[5])],
                 FadeIn(eq[6]))

    # ================================================================ Q43, Q44
    def cloud(self, ax, n=420, seed=5):
        rng = np.random.RandomState(seed)
        Nn = rng.poisson(40, n)
        Ee = rng.gamma(1.5 * Nn, 1.0)
        pts = VGroup(*[ax.dot(a, b, EC, 0.035) for a, b in zip(Nn, Ee) if ax.xl[0] < a < ax.xl[1] and ax.yl[0] < b < ax.yl[1]])
        return pts

    def nume_ax(self):
        return Ax(-6.0, -2.4, 4.6, 4.2, (20, 62), (20, 100), "N", "E/kT", xt=(30, 40, 50), yt=(40, 60, 80))

    def sc43a_s(self):
        h = head(43, "Energy and number fluctuate together")
        ax = self.nume_ax()
        pts = self.cloud(ax)
        nl = N("samples: ideal gas, mean N = 40", (-3.8, -3.3), GREY_B, 20, 5)
        line = ax.curve(lambda x: 1.5 * x, GLD, a=22, b=60)
        ll = E(r"\text{slope}=\tfrac32", (-2.2, -0.9), 28, GLD, 2)
        eq = col([r"\text{show }\langle NE\rangle-\langle N\rangle\langle E\rangle=\left(\frac{\partial U}{\partial N}\right)_{T,V}\langle(\Delta N)^2\rangle",
                  r"U=\langle E\rangle=\frac1{\mathcal Q}\sum_{N,s}E_s\,z^Ne^{-\beta E_s}",
                  r"z\,\partial_zU\big|_{\beta,V}=\langle NE\rangle-\langle N\rangle\langle E\rangle",
                  r"z\,\partial_z\langle N\rangle\big|_{\beta,V}=\langle(\Delta N)^2\rangle",
                  r"\text{divide: }\frac{(\partial U/\partial z)_\beta}{(\partial\langle N\rangle/\partial z)_\beta}=\left(\frac{\partial U}{\partial N}\right)_{T,V}",
                  r"\mathrm{Cov}(N,E)=\left(\frac{\partial U}{\partial N}\right)_{T,V}\langle(\Delta N)^2\rangle"], gap=0.3)
        self.nar("In the grand ensemble both the particle number and the energy fluctuate. The combination of averages on the left is their covariance. It says whether states with more particles tend to have more energy. We claim it equals the energy cost per particle times the variance of N. Write the mean energy as a weighted sum. Differentiating with respect to z pulls down a factor N from each term. The derivative of the denominator subtracts the product of the means. The same step on the mean number gives the variance of N. At fixed temperature and volume, dividing the two changes of z gives the derivative of U with respect to N. That proves the result. In the cloud of samples, each extra particle brings on average three halves k T.",
                 [FadeIn(h), FadeIn(eq[0])],
                 [Create(ax.g), FadeIn(pts), FadeIn(nl)],
                 still(),
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 [Create(line), FadeIn(ll)])
        self.nar("Takeaway: a ratio of two fluctuations is an ordinary thermodynamic derivative.", still())

    def sc44a_s(self):
        h = head(44, "Fluctuation of E minus mu N")
        ax = self.nume_ax()
        pts = self.cloud(ax)
        line = ax.curve(lambda x: 1.5 * x, GLD, a=22, b=60)
        spread = Line(ax.pt(40, 60 - 7.75), ax.pt(40, 60 + 7.75), color=GF, stroke_width=9)
        sl = N("green: spread of E at fixed N", (-3.8, -3.3), GF, 20, 5)
        eq = col([r"J=E-\mu N",
                  r"\text{show }\langle(\Delta J)^2\rangle=kT^2C_V+\left[\left(\tfrac{\partial U}{\partial N}\right)_{T,V}-\mu\right]^2\langle(\Delta N)^2\rangle",
                  r"\text{var}J=\text{var}E-2\mu\,\mathrm{Cov}+\mu^2\,\text{var}N",
                  r"\text{var}E=-\left(\partial U/\partial\beta\right)_{z,V}",
                  r"U(\beta,z)=U\big(T,N(\beta,z)\big)",
                  r"\left(\tfrac{\partial N}{\partial\beta}\right)_z=-\mathrm{Cov}(N,E)=-U_N\,\text{var}N",
                  r"\text{var}E=kT^2C_V+U_N^2\,\text{var}N"], gap=0.28)
        self.nar("The quantity J is the energy minus mu times the number. We want its mean square fluctuation. Expanding the square gives three pieces: the variance of E, the covariance, and the variance of N. The variance of E is minus the beta derivative of U at fixed z. Now regard U as a function of temperature and of N, with N itself depending on beta and z. The chain rule gives two terms. The first is at fixed N, and it is k T squared C V. The second needs the beta derivative of N, which is minus the covariance found before. Writing U N for the derivative of U with respect to N, the variance of E becomes this. The picture splits it: scatter of E at fixed N, plus the slope times the scatter in N.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 still(),
                 still(),
                 FadeIn(eq[5]),
                 [FadeIn(eq[6]), box(eq[6])],
                 [Create(ax.g), FadeIn(pts), Create(line), Create(spread), FadeIn(sl)])

    def sc44b_s(self):
        h = head(44, "Assemble, and check")
        eq1 = col([r"\mathrm{Cov}=U_N\,\text{var}N",
                   r"\text{var}J=kT^2C_V+\left(U_N^2-2\mu U_N+\mu^2\right)\text{var}N",
                   r"\text{var}J=kT^2C_V+(U_N-\mu)^2\,\text{var}N"], x=-3.45, gap=0.55)
        eq2 = col([("Check: classical ideal gas, where var N = N.", GLD),
                   r"C_V=\tfrac32Nk,\quad U_N=\tfrac32kT",
                   r"\text{var}E=\tfrac32N(kT)^2+\tfrac94N(kT)^2=\tfrac{15}{4}N(kT)^2",
                   r"\text{canonical part: }\tfrac32N(kT)^2",
                   ("Direct: a Poisson N, each particle with mean square energy 15/4 (kT)^2, gives the same.", GREY_B),
                   ("Takeaway: fixed number fluctuations, plus those carried in by particles.", GF)], gap=0.36)
        self.nar("Substitute the covariance and the variance of E into the expanded square. The three terms in N form a perfect square, and we have the result. The first term is the fluctuation at fixed particle number. The second comes from particles entering and leaving, each moving the value of J by U N minus mu. Test it on a classical ideal gas, where N is Poisson, so its variance equals its mean. The energy variance comes out as fifteen quarters N k T squared. A direct calculation agrees. For a Poisson number of particles, the variance of the total is the mean number times the mean square per particle.",
                 [FadeIn(h), FadeIn(eq1[0]), FadeIn(eq1[1])],
                 [FadeIn(eq1[2]), box(eq1[2])],
                 still(),
                 still(),
                 [FadeIn(eq2[0]), FadeIn(eq2[1])],
                 [FadeIn(eq2[2]), FadeIn(eq2[3]), box(eq2[2])],
                 FadeIn(eq2[4]),
                 FadeIn(eq2[5]))

    # ================================================================ Q45
    def diagram(self):
        ax = Ax(-6.1, -2.6, 4.8, 4.6, (-1, 1), (-1.3, 1.6), "T", "P")
        o = ax.pt(0, 0)

        def ray(slope, t0, t1, c, dashed=False):
            a, b = ax.pt(t0, slope * t0), ax.pt(t1, slope * t1)
            if dashed:
                return DashedLine(a, b, color=c, stroke_width=4)
            return Line(a, b, color=c, stroke_width=5)

        sg = ray(0.75, -1, 0, GF)
        sl = ray(10 / 3, 0, 0.45, EC)
        lg = ray(5 / 17, 0, 1, BC)
        esg = ray(0.75, 0, 1, GF, True)
        esl = ray(10 / 3, -0.38, 0, EC, True)
        elg = ray(5 / 17, -1, 0, BC, True)
        lab = VGroup(N("solid", (-5.2, 0.6), WHITE, 24, 2), N("liquid", (-2.15, 0.85), WHITE, 24, 2), N("gas", (-2.4, -1.7), WHITE, 24, 2))
        return ax, o, sg, sl, lg, esg, esl, elg, lab

    def sc45a_s(self):
        h = head(45, "Around the triple point")
        ax, o, sg, sl, lg, esg, esl, elg, lab = self.diagram()
        d = Dot(o, radius=0.1, color=GLD)
        nl = N("illustrative slopes", (-3.8, -3.3), GREY_B, 20, 4)
        eq = col([("Three phases s, l, g meet at the triple point. Show each coexistence line, continued past it, enters the region of the third phase.", GLD),
                  r"\text{along a line: }\mu_1(T,P)=\mu_2(T,P)",
                  r"\frac{dP}{dT}=\frac{L}{T\,\Delta v}=\frac{\Delta s}{\Delta v}\quad(\text{Clausius Clapeyron})",
                  ("s, v: entropy and volume per particle. L: latent heat per particle.", GREY_B),
                  r"\Delta s_{sg}=\Delta s_{sl}+\Delta s_{lg},\quad\Delta v_{sg}=\Delta v_{sl}+\Delta v_{lg}",
                  r"m_{sg}=\frac{\Delta v_{sl}\,m_{sl}+\Delta v_{lg}\,m_{lg}}{\Delta v_{sl}+\Delta v_{lg}}"], gap=0.36)
        self.nar("Solid, liquid and gas coexist in pairs along three lines in the pressure temperature plane. The lines meet at one point, the triple point. On each line, two phases have equal chemical potential. Its slope is the entropy change over the volume change, which is the Clausius Clapeyron equation. Entropy and volume are properties of each phase, so their jumps around the point add up. Divide one sum by the other, writing m for a slope. The solid gas slope is a weighted average of the other two slopes, with volume jumps as weights.",
                 [FadeIn(h), FadeIn(eq[0]), Create(ax.g)],
                 [Create(sg), Create(sl), Create(lg), FadeIn(d), FadeIn(lab), FadeIn(nl)],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), FadeIn(eq[3])],
                 FadeIn(eq[4]),
                 still(),
                 [FadeIn(eq[5]), box(eq[5])])

    def sc45b_s(self):
        h = head(45, "Which slope is in the middle")
        ax, o, sg, sl, lg, esg, esl, elg, lab = self.diagram()
        d = Dot(o, radius=0.1, color=GLD)
        eq = col([r"v_s<v_l<v_g:\ \text{weights positive}",
                  r"\Rightarrow\ m_{sg}\ \text{lies between }m_{sl}\ \text{and }m_{lg}",
                  r"\text{water (ice less dense): }v_l<v_s<v_g,\ \ \Delta v_{sl}<0",
                  r"m_{lg}=\frac{\Delta v_{ls}\,m_{ls}+\Delta v_{sg}\,m_{sg}}{\Delta v_{lg}}",
                  ("Now the liquid to gas slope lies between.", WHITE),
                  ("General rule: the line with the largest volume jump has the intermediate slope.", GF),
                  ("So the claim as worded, solid gas in the middle, needs solid denser than liquid.", GLD)], gap=0.2)
        self.nar("Suppose volumes increase from solid to liquid to gas. Then both weights are positive, and an average with positive weights lies between its two entries. For water this fails, since ice occupies more volume than the liquid. One weight turns negative. Rearrange so that the line with the largest volume jump stands alone. Then the liquid gas slope is the one between the other two. In general, the line across which the volume changes most has the intermediate slope. So the example in the question holds only when the solid is denser than the liquid.",
                 [FadeIn(h), Create(ax.g), Create(sg), Create(sl), Create(lg), FadeIn(d), FadeIn(lab), FadeIn(eq[0])],
                 [FadeIn(eq[1]), box(eq[1])],
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 FadeIn(eq[6]))

    def sc45c_s(self):
        h = head(45, "The extensions")
        ax, o, sg, sl, lg, esg, esl, elg, lab = self.diagram()
        d = Dot(o, radius=0.1, color=GLD)
        eq = col([r"\text{take the solid gas line, where }\mu_s=\mu_g",
                  ("On its real part the liquid is not stable:", WHITE),
                  r"\mu_l-\mu_s>0",
                  r"\text{near the triple point }\mu_l-\mu_s\ \text{is linear}",
                  ("It vanishes at the triple point, so it changes sign there.", WHITE),
                  r"\text{extension: }\mu_l<\mu_s=\mu_g",
                  ("The liquid is the stable phase there. The solid and gas pair is only metastable.", GLD),
                  ("Takeaway: every region around a triple point spans less than a half turn.", GF)], gap=0.28)
        self.nar("Now the statement about regions, which needs no assumption about volumes, only that the three slopes differ. Follow the solid gas line. Where it is a real boundary, the liquid has the higher chemical potential, so it loses. Near the triple point, that difference changes linearly with distance along the line. It is zero at the triple point. So on the other side it is negative. There the liquid has the lowest chemical potential, and the continued line lies inside the liquid region. The dashed pieces show the same for all three lines. Each continuation is metastable, and every phase region spans less than a half turn.",
                 [FadeIn(h), Create(ax.g), Create(sg), Create(sl), Create(lg), FadeIn(d), FadeIn(lab)],
                 FadeIn(eq[0]),
                 [FadeIn(eq[1]), FadeIn(eq[2])],
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5]), Create(esg)],
                 FadeIn(eq[6]),
                 [Create(esl), Create(elg)],
                 FadeIn(eq[7]))

    # ================================================================ Q46
    def vap(self, ax):
        L, M, R = 2.26e6, 18.015e-3, 8.314462
        return lambda T: np.log10(101.325 * np.exp(-L * M / R * (1 / T - 1 / 373.15)))

    def vax(self):
        ax = Ax(-6.0, -2.4, 4.8, 4.2, (260, 490), (-0.5, 3.5), "T", "", xt=(300, 400))
        labs = VGroup()
        for v, s in [(0, "1"), (1, "10"), (2, "100"), (3, "1000")]:
            labs.add(Text(s, font_size=20, color=GREY_B).move_to(ax.pt(260, v) + LEFT * 0.4))
        labs.add(Text("P (kPa), log scale", font_size=20, color=GREY_B).move_to(P2(-4.9, 2.2)))
        return ax, labs

    def sc46a_s(self):
        h = head(46, "The vapour pressure of water")
        ax, labs = self.vax()
        f = self.vap(ax)
        ref = ax.dot(373.15, np.log10(101.325), GLD, 0.11)
        rl = N("boiling point", (-2.5, -0.05), GLD, 20, 2)
        c = ax.curve(f, EC, a=265, b=480)
        eq = col([r"L=2260\ {\rm kJ/kg},\ \text{taken constant; liquid volume neglected}",
                  r"P=101.325\ {\rm kPa}\ \text{at }373.15\ {\rm K}",
                  r"\frac{dP}{dT}=\frac{L}{T\,(v_g-v_l)}\approx\frac{LMP}{RT^2}",
                  r"v_g=\frac{RT}{PM}\quad(\text{ideal vapour, per kg})",
                  r"\frac{dP}{P}=\frac{LM}{R}\,\frac{dT}{T^2}",
                  r"P=P_1\exp\!\left[-\frac{LM}{R}\left(\frac1T-\frac1{373.15}\right)\right]"], gap=0.32)
        self.nar("We integrate the Clausius Clapeyron equation for boiling water. L is the latent heat per kilogram, and v is volume per kilogram. We treat L as constant and neglect the liquid volume. The starting point is atmospheric pressure at the boiling point. Treat the vapour as an ideal gas, with molar mass M and gas constant R. Then the slope is proportional to the pressure itself. Separate the variables. Integrating from the boiling point gives an exponential in one over T. Here it is on a logarithmic pressure scale, passing through the known point.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[3]),
                 FadeIn(eq[2]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 [Create(ax.g), FadeIn(labs), Create(c), FadeIn(ref), FadeIn(rl)])

    def sc46b_s(self):
        h = head(46, "Compare, and find the culprit")
        ax, labs = self.vax()
        f = self.vap(ax)
        ref = ax.dot(373.15, np.log10(101.325), GLD, 0.11)
        c = ax.curve(f, EC, a=265, b=480)
        m1 = ax.dot(273.16, np.log10(0.611), BC, 0.11)
        m2 = ax.dot(473.15, np.log10(1555), BC, 0.11)
        ml = N("red: measured", (-2.7, -1.6), BC, 20, 2.6)
        eq = col([r"273.16\,{\rm K}:\ 0.831\ \text{kPa vs }0.611\quad(36\%\ \text{high})",
                  r"473.15\,{\rm K}:\ 1623\ \text{kPa vs }1555\quad(4\%\ \text{high})",
                  ("Cold end: the true L is about 2500 kJ/kg, so constant L is the main error.", WHITE),
                  ("Hot end: true L has fallen to about 1940 kJ/kg, which makes the estimate too steep.", WHITE),
                  ("Also at the hot end the volume jump is about 10% below the ideal value, which works the other way.", WHITE),
                  ("So at the hot end the two errors partly cancel. Constant L is the larger one.", GLD),
                  ("Takeaway: a good result can come from errors that cancel.", GF)], gap=0.18)
        self.nar("Now compare with measurement. Near the freezing point the formula predicts nought point eight three kilopascals, against a measured nought point six one. At two hundred degrees it gives about sixteen hundred and twenty, against fifteen hundred and fifty five. At the cold end the latent heat is really larger than the value we used. The vapour there is very dilute, so the ideal gas is excellent and L is the culprit. At the hot end the latent heat is much smaller, which pushes the estimate up. But the real vapour is denser than ideal, so the true volume jump is smaller. That pushes the other way. The two errors partly cancel, and the constant latent heat is the larger one at both ends.",
                 [FadeIn(h), Create(ax.g), FadeIn(labs), Create(c), FadeIn(ref)],
                 [FadeIn(m1), FadeIn(ml), FadeIn(eq[0])],
                 [FadeIn(m2), FadeIn(eq[1])],
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 still(),
                 [FadeIn(eq[5]), FadeIn(eq[6])])

    # ================================================================ Q47
    def sc47a_s(self):
        h = head(47, "The melting line of ice")
        ax = Ax(-5.9, -2.4, 4.6, 4.2, (271.8, 273.4), (0, 130), "T", "", xt=(272, 273))
        yl = VGroup(*[Text(str(v), font_size=20, color=GREY_B).move_to(ax.pt(271.8, v) + LEFT * 0.4) for v in (1, 50, 100)],
                    Text("P (atm)", font_size=20, color=GREY_B).move_to(P2(-5.6, 2.15)))
        line = ax.curve(lambda T: 1 + (273.15 - T) * 139.1, EC, a=273.15 - 99 / 139.1 - 0.12, b=273.15)
        d0 = ax.dot(273.15, 1, GLD, 0.1)
        d1 = ax.dot(273.15 - 99 / 139.1, 100, BC, 0.11)
        g1 = DashedLine(ax.pt(271.8, 100), ax.pt(273.15 - 99 / 139.1, 100), color=GREY_B)
        g2 = DashedLine(ax.pt(273.15 - 99 / 139.1, 100), ax.pt(273.15 - 99 / 139.1, 0), color=GREY_B)
        il = N("ice", (-5.0, -1.2), WHITE, 24, 1.5)
        wl = N("water", (-2.3, 1.0), WHITE, 24, 1.5)
        eq = col([r"L=80\ {\rm cal/g}=334.7\ {\rm J/g}",
                  r"\Delta v=v_{\rm water}-v_{\rm ice}=\frac1{1.00}-\frac1{0.92}=-0.0870\ {\rm cm^3/g}",
                  r"\frac{dP}{dT}=\frac{L}{T\,\Delta v}",
                  r"=-1.41\times10^7\ {\rm Pa/K}\approx-139\ {\rm atm/K}",
                  r"\Delta T=\frac{99\ {\rm atm}}{-139\ {\rm atm/K}}=-0.71\ {\rm K}",
                  r"T_m(100\,{\rm atm})\approx273.15-0.71=272.44\ {\rm K}\;(-0.71^\circ{\rm C})",
                  ("Takeaway: ice shrinks on melting, so pressure lowers its melting point.", GF)], gap=0.32)
        self.nar("Melting absorbs eighty calories per gram, near two hundred and seventy three kelvin. Water is denser than ice, so the volume change on melting is negative. Each volume per gram is one over the density. The Clausius Clapeyron equation gives the slope of the melting line. With a negative volume change, the slope is negative and very steep. About one hundred and thirty nine atmospheres lower the melting point by one kelvin. Ice melts at nought degrees Celsius at one atmosphere. Going up to one hundred atmospheres, the melting point falls by about nought point seven one kelvin. So it melts near minus nought point seven one degrees. This takes the slope as constant, which is good over such a small range.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), box(eq[3]), Create(ax.g), FadeIn(yl), Create(line), FadeIn(il), FadeIn(wl)],
                 still(),
                 [FadeIn(d0)],
                 [Create(g1), Create(g2), FadeIn(d1), FadeIn(eq[4])],
                 [FadeIn(eq[5]), box(eq[5])],
                 FadeIn(eq[6]))

    def sc99_end(self):
        self.end_card("SMQ05", "Practice problems: random walks, Brownian motion and diffusion", course=COURSE)
