"""SMQ03: practice questions 27 to 37, the canonical ensemble."""
from math import comb, factorial, lgamma
from smqhelp_B import *


class SMQ03(PH):
    def sc00_title(self):
        self.title_card("SMQ03", "Practice problems: the canonical ensemble", course=COURSE)

    # ================================================================ Q27
    def sc27a_s(self):
        h = head(27, "A small part of a large system")
        cells = VGroup(*[Square(side_length=0.75, color=GREY_B, stroke_width=2).move_to(P2(-5.9 + 0.82 * (i % 6), 1.5 - 0.82 * (i // 6))) for i in range(18)])
        rng = np.random.RandomState(3)
        owner = rng.randint(0, 18, 30)
        q = VGroup()
        for i in range(18):
            for j in range(int((owner == i).sum())):
                q.add(Dot(cells[i].get_center() + P2(-0.2 + 0.2 * (j % 3), -0.2 + 0.2 * (j // 3)), radius=0.07, color=GLD))
        mark = SurroundingRectangle(cells[8], color=GF, buff=0.0, stroke_width=7)
        cl = N("18 oscillators, 30 quanta (dots)", (-3.9, -1.6), GREY_B, 20, 5)
        st = col([r"N\ \text{oscillators},\ R\ \text{quanta, each worth }\hbar\omega",
                  ("Isolated system: every sharing of the quanta is equally likely.", WHITE),
                  ("(a) Exact probability that one oscillator holds n quanta. Then large N.", GLD),
                  ("(b) Ideal gas of N atoms, total energy E: distribution of one atom's energy.", GLD),
                  ("Key idea: fix the small part, then count what the rest can do.", GF)], gap=0.45)
        self.nar("An isolated system holds N identical quantum oscillators and R energy quanta between them. A quantum is one packet of energy, h bar omega. Because the system is isolated, every way of sharing the quanta is equally likely. First, we want the exact probability that one chosen oscillator holds n quanta. Second, we take an ideal gas of N atoms with total energy E, and ask about one atom. The key idea is the same in both. Fix the state of the small part, then count the states left for the rest.",
                 [FadeIn(h), FadeIn(cells), FadeIn(cl)],
                 FadeIn(q),
                 [FadeIn(st[0]), FadeIn(st[1])],
                 [Create(mark), FadeIn(st[2])],
                 FadeIn(st[3]),
                 FadeIn(st[4]),
                 still())

    def sc27b_s(self):
        h = head(27, "(a) Counting the rest")
        stars = VGroup()
        pat = "**|***||*|**"
        for i, c in enumerate(pat):
            x = -6.2 + 0.42 * i
            if c == "*":
                stars.add(Dot(P2(x, 1.9), radius=0.12, color=GLD))
            else:
                stars.add(Line(P2(x, 1.5), P2(x, 2.3), color=EC, stroke_width=5))
        sl = N("5 oscillators, 8 quanta: stars and bars", (-3.8, 0.9), GREY_B, 20, 5)
        ax = Ax(-6.2, -3.0, 4.8, 2.8, (-0.5, 9), (0, 0.45), "n", "p_n", xt=(0, 2, 4, 6, 8))

        def ex(M):
            R = 2 * M
            return ax.bars(range(9), [comb(R - n + M - 2, R - n) / comb(R + M - 1, R) if n <= R else 0 for n in range(9)], EC)

        b1, b2 = ex(3), ex(12)
        lim = VGroup(*[ax.dot(n, 2.0 ** n / 3.0 ** (n + 1), GLD) for n in range(9)])
        l1 = E(r"N=3,\ R=6", (-2.3, -0.7), 28, EC, 3)
        l2 = E(r"N=12,\ R=24", (-2.3, -0.7), 28, EC, 3)
        eq = col([r"\Omega(N,R)=\binom{R+N-1}{R}",
                  r"p_n=\frac{\Omega(N-1,R-n)}{\Omega(N,R)}",
                  r"p_0=\frac{N-1}{R+N-1}\to\frac{1}{\bar n+1},\quad\bar n=R/N",
                  r"\frac{p_{n+1}}{p_n}=\frac{R-n}{R-n+N-2}\to\frac{\bar n}{\bar n+1}",
                  r"p_n\to\frac{\bar n^{\,n}}{(\bar n+1)^{n+1}}",
                  r"=\text{canonical with }e^{-\beta\hbar\omega}=\frac{\bar n}{\bar n+1}"], gap=0.3)
        self.nar("How many ways can R quanta be shared among N oscillators? Write the quanta as stars and separate the oscillators with N minus one bars. Each arrangement of stars and bars is one state, so the count is this binomial coefficient. If one oscillator holds exactly n quanta, the others share R minus n. The probability is their count divided by the total count. This is exact. Now let N be large and R much larger than n. The chance of no quanta becomes one over n bar plus one, where n bar is R divided by N. Going from n to n plus one multiplies the probability by a fixed ratio. So the distribution is a geometric one. That is a Boltzmann factor for each quantum, with a temperature set by n bar. The blue bars are exact. They move towards the gold limit as the system grows.",
                 [FadeIn(h)],
                 [FadeIn(stars), FadeIn(sl)],
                 FadeIn(eq[0]),
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])],
                 FadeIn(eq[5]),
                 [Create(ax.g), FadeIn(b1), FadeIn(l1)],
                 [ReplacementTransform(b1, b2), ReplacementTransform(l1, l2), FadeIn(lim)])

    def sc27c_s(self):
        h = head(27, "(b) One atom of an ideal gas")
        ax = Ax(-6.2, -2.4, 5.0, 4.2, (0, 5), (0, 0.65), r"\varepsilon\beta", "p")

        def f(M):
            Et = 1.5 * M
            xs = np.linspace(0, min(5, Et), 500)
            full = np.linspace(0, Et, 4000)
            g = lambda e: np.sqrt(e) * np.clip(1 - e / Et, 0, None) ** ((3 * M - 5) / 2)
            v = g(full)
            Z = np.sum((v[1:] + v[:-1]) / 2) * (full[1] - full[0])
            return ax.curve(lambda e: float(g(e) / Z) if e < Et else 0.0, EC, n=300)

        c1, c2, c3 = f(3), f(6), f(40)
        lim = DashedVMobject(ax.curve(lambda e: 2 / np.sqrt(PI) * np.sqrt(e) * np.exp(-e), GLD), num_dashes=50)
        l1 = E("N=3", (-2.4, 1.7), 30, EC, 2)
        l2 = E("N=6", (-2.4, 1.7), 30, EC, 2)
        l3 = E("N=40", (-2.4, 1.7), 30, EC, 2)
        eq = col([r"\Omega_{\rm gas}(M,E')\propto E'^{\,3M/2-1}",
                  r"p(\varepsilon)\,d\varepsilon\propto\sqrt\varepsilon\,d\varepsilon\;(E-\varepsilon)^{(3N-5)/2}",
                  r"\left(1-\frac{\varepsilon}{E}\right)^{(3N-5)/2}\approx e^{-3N\varepsilon/2E}",
                  r"p(\varepsilon)\propto\sqrt\varepsilon\,e^{-\beta\varepsilon},\quad\beta=\frac{3N}{2E}",
                  ("Check: the mean energy per atom is E/N = 3/(2 beta), as equipartition requires.", GREY_B),
                  ("Takeaway: the Boltzmann factor is the shrinking count of states left for the rest.", GF)], gap=0.36)
        self.nar("For a monatomic ideal gas of M atoms with energy E prime, count the states. Their number grows as E prime to the power three M over two, minus one. Give one atom the energy epsilon. The other N minus one atoms share what is left. The square root of epsilon counts the states of the single atom itself. Write the rest as a power of one minus epsilon over E. For large N and small epsilon, its logarithm is about minus three N epsilon over two E. So a Boltzmann factor appears, with beta equal to three N over two E. The curves show the exact distribution for three, six and forty atoms, approaching the dashed Maxwell result. The mean energy of one atom comes out as E over N, as it must.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 still(),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), box(eq[3])],
                 [Create(ax.g), Create(c1), FadeIn(l1), Create(lim)],
                 [FadeIn(eq[4])],
                 [FadeIn(eq[5])])
        self.nar("Watch the curve sharpen onto the limit as atoms are added.",
                 [ReplacementTransform(c1, c2), ReplacementTransform(l1, l2)])
        self.play(ReplacementTransform(c2, c3), ReplacementTransform(l2, l3))
        self.wait(1.5)

    # ================================================================ Q28
    def bars3(self, ax, P, c=EC):
        return ax.bars(range(1, len(P) + 1), P, c)

    def sc28a_s(self):
        h = head(28, "Entropy is largest for which probabilities?")
        ax = Ax(-6.2, -2.2, 5.0, 3.8, (0.3, 6.7), (0, 0.65), "r", "P_r", xt=(1, 2, 3, 4, 5, 6))
        P = np.array([0.6, 0.15, 0.1, 0.07, 0.05, 0.03])
        b1 = self.bars3(ax, P)
        b2 = self.bars3(ax, np.ones(6) / 6, GF)

        def S(p):
            return -np.sum(p * np.log(p))

        l1 = E(r"S/k=%.2f" % S(P), (-2.6, 2.1), 32, EC, 3)
        l2 = E(r"S/k=%.2f=\ln 6" % np.log(6), (-2.6, 2.1), 32, GF, 3.5)
        st = col([r"S=-k\sum_rP_r\ln P_r",
                  ("Show S is largest:", GLD),
                  ("(a) for equal probabilities, if only the set of states is known;", WHITE),
                  ("(b) for canonical probabilities, if the mean energy is fixed;", WHITE),
                  ("(c) for grand canonical ones, if mean energy and mean number are fixed.", WHITE),
                  ("And show these are true maxima, not just stationary points.", GLD)], gap=0.4)
        self.nar("A system can be in states labelled r, with probability P r. The Gibbs entropy is minus k times the sum of P ln P. Here k is Boltzmann's constant. We must show which probabilities make it largest. Under three kinds of knowledge there are three answers. A lopsided distribution has a small entropy. Spreading the probability evenly raises it. The key idea is one inequality, that a logarithm never lies above its tangent line.",
                 [FadeIn(h), FadeIn(st[0])],
                 still(),
                 FadeIn(st[1]),
                 still(),
                 [FadeIn(st[2]), FadeIn(st[3]), FadeIn(st[4]), FadeIn(st[5])],
                 [Create(ax.g), FadeIn(b1), FadeIn(l1)],
                 [ReplacementTransform(b1, b2), ReplacementTransform(l1, l2)],
                 still())

    def sc28b_s(self):
        h = head(28, "The one inequality we need")
        ax = Ax(-6.2, -2.4, 5.0, 4.4, (0, 3), (-2, 2), "x", "")
        lc = ax.curve(lambda x: np.log(max(x, 1e-6)), EC, a=0.14, n=300)
        tl = ax.curve(lambda x: x - 1, GLD)
        d = ax.dot(1, 0, WHITE, 0.09)
        l1 = E(r"\ln x", (-1.6, -0.1), 30, EC, 1.5)
        l2 = E(r"x-1", (-2.2, 1.7), 30, GLD, 1.5)
        eq = col([r"\ln x\le x-1,\quad\text{equal only at }x=1",
                  r"\sum P\ln\frac{Q}{P}\le\sum P\left(\frac{Q}{P}-1\right)=1-1=0",
                  r"\Rightarrow\ -\sum P\ln P\le-\sum P\ln Q",
                  ("Gibbs inequality, for any two distributions P and Q.", GLD),
                  r"\text{(a) }Q_r=1/W:\ \ -\sum P\ln P\le\ln W",
                  r"S\le k\ln W,\ \text{equal only if }P_r=1/W"], gap=0.4)
        self.nar("The curve of the natural logarithm bends downward. So it lies below its tangent at x equals one, which is the line x minus one. They touch only at that point. Take any two distributions, P and Q, and put x equal to Q over P. Average the inequality with weights P. The right side is the total of Q minus the total of P, which is zero. Rearranged, the entropy of P is at most the average of minus ln Q, taken with P. This is the Gibbs inequality. For part a, choose Q uniform over the W allowed states. The right side is then ln W. So no distribution beats equal probabilities, and only equal probabilities reach the bound.",
                 [FadeIn(h), Create(ax.g), Create(lc), FadeIn(l1)],
                 [Create(tl), FadeIn(l2)],
                 [FadeIn(d), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 still(),
                 [FadeIn(eq[5]), box(eq[5])])

    def sc28c_s(self):
        h = head(28, "(b), (c) With averages held fixed")
        Es = np.arange(5.0)
        beta = 0.6
        Qc = np.exp(-beta * Es)
        Qc /= Qc.sum()
        d = np.array([1.0, -2.0, 1.0, 0.0, 0.0]) * 0.11
        ax = Ax(-6.2, 0.55, 4.6, 1.9, (-0.6, 4.6), (0, 0.55), r"E_r", "P", xt=(0, 1, 2, 3, 4))
        t0 = max(-Qc[i] / d[i] for i in (0, 2)) * 0.95
        t1 = Qc[1] / 0.22 * 0.95
        bq = ax.bars(Es, Qc, GF)
        bp = ax.bars(Es, Qc + t1 * d, EC)
        bm = ax.bars(Es, Qc + t0 * d, BC)
        ax2 = Ax(-6.2, -3.4, 4.6, 1.9, (t0 - 0.1, t1 + 0.1), (1.0, 1.7), "t", "S/k")

        def S(t):
            p = Qc + t * d
            return -np.sum(p * np.log(np.clip(p, 1e-12, None)))

        cs = ax2.curve(S, GLD, a=t0, b=t1)
        dot = ax2.dot(0, S(0), GF, 0.1)
        tl = N("every t keeps the same mean energy", (-3.6, -0.25), GREY_B, 20, 5.4)
        eq = col([r"Q_r=\frac{e^{-\beta E_r}}{Z},\qquad-\ln Q_r=\beta E_r+\ln Z",
                  r"\text{choose }\beta\text{ so that }\langle E\rangle_Q=\langle E\rangle_P=U",
                  r"S_P\le k\sum P_r(\beta E_r+\ln Z)",
                  r"=k(\beta U+\ln Z)=S_Q",
                  r"\text{(c) }Q_{r,s}=\frac{e^{-\alpha N_r-\beta E_s}}{\mathcal Q}",
                  r"S_P\le k\left(\alpha\langle N\rangle+\beta U+\ln\mathcal Q\right)=S_Q",
                  ("Equality only if P = Q: a unique, global maximum.", GF)], gap=0.3)
        self.nar("For part b, take Q to be the canonical distribution. Its minus logarithm is beta times the energy plus ln Z, where Z normalises it. Choose beta so that Q has the required mean energy. Now apply the Gibbs inequality to any P with that same mean. The right side depends on P only through its mean energy. So it equals the entropy of Q itself. The canonical distribution wins. For part c, the same steps work with the grand canonical weights, using the fixed mean number and mean energy. Equality needs P equal to Q. So this is a single global maximum, stronger than a zero derivative. Here is a numerical picture: five levels, and a shift of probability that keeps the mean energy. The entropy along this shift peaks exactly at the canonical point.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 box(eq[3]),
                 [FadeIn(eq[4]), FadeIn(eq[5]), box(eq[5])],
                 FadeIn(eq[6]),
                 still(),
                 [Create(ax.g), FadeIn(bq), FadeIn(tl)],
                 [FadeIn(ax2.g), Create(cs), FadeIn(dot)])
        self.play(ReplacementTransform(bq, bp))
        self.play(ReplacementTransform(bp, bm))
        self.wait(1.5)

    # ================================================================ Q29
    def sc29a_s(self):
        h = head(29, "The difference of the two heat capacities")
        ax = Ax(-6.2, -2.4, 4.8, 4.2, (0.5, 3), (0, 4), "V", "P")
        i1 = ax.curve(lambda v: 2.0 / v, EC, a=0.75)
        i2 = ax.curve(lambda v: 3.0 / v, BC, a=0.75)
        a = ax.dot(1.2, 2 / 1.2, WHITE, 0.09)
        up = arr(ax.pt(1.2, 2 / 1.2), ax.pt(1.2, 3 / 1.2), GF, 5, 0.18)
        right = arr(ax.pt(1.2, 2 / 1.2), ax.pt(1.8, 2 / 1.2), GLD, 5, 0.18)
        l1 = N("fixed V", (-5.4, 1.1), GF, 20, 2)
        l2 = N("fixed P", (-3.5, -1.1), GLD, 20, 2)
        il = N("two isotherms: T and T + dT", (-3.8, -3.3), GREY_B, 20, 5)
        st = col([r"Q(N,V,T)=\text{canonical partition function}",
                  r"A=-kT\ln Q\quad(\text{Helmholtz free energy})",
                  r"P=kT\left(\frac{\partial\ln Q}{\partial V}\right)_T",
                  r"C_P-C_V=-k\frac{\left[\partial_T\!\left(T\,\partial_V\ln Q\right)\right]^2}{\partial_V^2\ln Q}>0",
                  ("Show this, and check that an ideal gas gives Nk.", GLD),
                  ("Key idea: a thermodynamic identity, then put ln Q into it.", GF)], gap=0.34)
        self.nar("The canonical partition function Q is the sum of Boltzmann factors over all states. From it comes the Helmholtz free energy, A equals minus k T ln Q. Minus the volume derivative of A is the pressure. We must express the difference of the heat capacities through Q. C V is the heat per degree at fixed volume. C P is the heat per degree at fixed pressure, where the gas also expands and does work. The key idea is a thermodynamic identity for that difference.",
                 [FadeIn(h), FadeIn(st[0])],
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(st[4])],
                 [Create(ax.g), Create(i1), Create(i2), FadeIn(il), FadeIn(a), Create(up), FadeIn(l1)],
                 [Create(right), FadeIn(l2)],
                 FadeIn(st[5]))

    def sc29b_s(self):
        h = head(29, "The identity, then ln Q")
        eq1 = col([r"S=S\big(T,V(T,P)\big)",
                   r"C_P=C_V+T\left(\frac{\partial S}{\partial V}\right)_T\left(\frac{\partial V}{\partial T}\right)_P",
                   r"\left(\frac{\partial S}{\partial V}\right)_T=\left(\frac{\partial P}{\partial T}\right)_V\quad(\text{Maxwell relation})",
                   r"\left(\frac{\partial V}{\partial T}\right)_P=-\frac{(\partial P/\partial T)_V}{(\partial P/\partial V)_T}",
                   r"C_P-C_V=-T\,\frac{(\partial P/\partial T)_V^2}{(\partial P/\partial V)_T}"], x=-3.45, gap=0.36)
        eq2 = col([r"\left(\frac{\partial P}{\partial T}\right)_V=k\,\partial_T\!\left(T\,\partial_V\ln Q\right)",
                   r"\left(\frac{\partial P}{\partial V}\right)_T=kT\,\partial_V^2\ln Q",
                   r"C_P-C_V=-k\frac{\left[\partial_T(T\,\partial_V\ln Q)\right]^2}{\partial_V^2\ln Q}",
                   ("Stability: squeezing must raise the pressure, so the denominator is negative.", GREY_B),
                   r"\text{Ideal gas: }\ln Q=N\ln V+\dots",
                   r"T\,\partial_V\ln Q=NT/V,\quad\partial_V^2\ln Q=-N/V^2",
                   r"C_P-C_V=-k\,\frac{(N/V)^2}{-N/V^2}=Nk"], gap=0.2)
        self.nar("Write the entropy as a function of temperature and volume, with the volume itself set by temperature and pressure. Differentiating at fixed pressure gives two terms. The first is C V, and the second comes from the expansion. A Maxwell relation swaps the entropy derivative for a pressure derivative. It follows from the two mixed second derivatives of A being equal. The expansion at fixed pressure follows from holding d P equal to zero. So the difference is minus T times one derivative squared over the other. Now insert the pressure, k T times the volume derivative of ln Q. Differentiating in temperature and in volume gives these two forms. Substituting them, one factor of T cancels, and we have the stated result. Mechanical stability makes the denominator negative, so the difference is positive. For the ideal gas, ln Q contains N ln V. The two derivatives are simple, and the ratio gives N k, the familiar result.",
                 [FadeIn(h), FadeIn(eq1[0])],
                 FadeIn(eq1[1]),
                 still(),
                 FadeIn(eq1[2]),
                 still(),
                 FadeIn(eq1[3]),
                 FadeIn(eq1[4]),
                 FadeIn(eq2[0]),
                 FadeIn(eq2[1]),
                 [FadeIn(eq2[2]), box(eq2[2])],
                 FadeIn(eq2[3]),
                 FadeIn(eq2[4]),
                 [FadeIn(eq2[5]), FadeIn(eq2[6]), box(eq2[6])])
        self.nar("Takeaway: once you have Q, every response of the system is a derivative of its logarithm.", still())

    # ================================================================ Q30
    def sc30a_s(self):
        h = head(30, "The relativistic gas")
        ax = Ax(-6.2, -2.4, 4.8, 3.8, (0, 10), (0, 0.6), r"pc/kT", "")
        f = lambda p: p * p * np.exp(-p) / 1.0
        c = ax.curve(f, EC)
        ar = ax.area(f, 0, 10, EC, 0.3)
        fl = E(r"x^2e^{-x},\ \ \int=2", (-2.7, 1.3), 30, EC, 3.5)
        st = col([r"N\ \text{indistinguishable particles},\ \varepsilon=pc",
                  r"\text{(a) show }Q_N=\frac{1}{N!}\left[8\pi V\left(\frac{kT}{hc}\right)^3\right]^N",
                  r"\text{(b) find }U,\ P,\ PV/U,\ \gamma=C_P/C_V",
                  r"Q(\beta)=\int_0^\infty g(E)\,e^{-\beta E}dE,\quad\beta=1/kT",
                  r"\text{(c) find the density of states }g(E)",
                  ("Key idea: the particles are independent, so one integral does everything.", GF)], gap=0.4)
        self.nar("These particles move so fast that the energy is the momentum times the speed of light c. There are N of them in a volume V, and they are identical. We want the partition function, then the energy, pressure and ratio of heat capacities. Then the density of states g of E, the number of states per unit energy. The partition function is its Laplace transform, so we must invert that. Because the particles do not interact, one single particle integral does all the work.",
                 [FadeIn(h), FadeIn(st[0])],
                 [FadeIn(st[1]), FadeIn(st[2])],
                 [FadeIn(st[3]), FadeIn(st[4])],
                 still(),
                 [Create(ax.g), Create(c), FadeIn(ar), FadeIn(fl)],
                 FadeIn(st[5]))

    def sc30b_s(self):
        h = head(30, "(a), (b) Partition function and thermodynamics")
        o = P2(-3.8, -0.4)
        shells = VGroup(*[Circle(radius=r, color=EC, stroke_width=2).move_to(o) for r in (0.6, 1.2)])
        shell = Annulus(inner_radius=1.6, outer_radius=1.95, color=GLD, fill_opacity=0.4, stroke_width=0).move_to(o)
        sl = E(r"4\pi p^2\,dp", (-3.8, -2.9), 34, GLD, 4)
        pl = N("momentum space: shells of fixed energy", (-3.8, 2.2), GREY_B, 20, 5)
        eq = col([r"Q_1=\frac{V}{h^3}\int_0^\infty 4\pi p^2e^{-pc/kT}dp",
                  r"=8\pi V\left(\frac{kT}{hc}\right)^3",
                  r"Q_N=Q_1^N/N!",
                  r"U=kT^2\,\partial_T\ln Q_N=3NkT",
                  r"P=kT\,\partial_V\ln Q_N=NkT/V,\quad PV=U/3",
                  r"C_V=3Nk,\ \ C_P=C_V+Nk=4Nk",
                  r"\gamma=4/3"], gap=0.28)
        self.nar("For one particle, integrate the Boltzmann factor over all positions and momenta, and divide by h cubed. The positions give V. In momentum space the states of equal energy form spherical shells of area four pi p squared. Substituting x equal to p c over k T, the integral is two times the cube of k T over c. That gives the single particle result. For N identical particles raise it to the power N and divide by N factorial. Now differentiate. The mean energy is three N k T, twice the value for slow particles. The pressure is N k T over V, the same ideal gas law. So pressure times volume is one third of the energy, as for radiation. C V is three N k, and C P exceeds it by N k. Their ratio is four thirds.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(pl),
                 [Create(shells), FadeIn(shell), FadeIn(sl)],
                 FadeIn(eq[1]),
                 [box(eq[1])],
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 still(),
                 FadeIn(eq[5]),
                 [FadeIn(eq[6]), box(eq[6])])

    def sc30c_s(self):
        h = head(30, "(c) Inverting the Laplace transform")
        M = 5
        ax = Ax(-6.2, -2.4, 4.8, 4.0, (0, 40), (0, 0.12), r"E/kT", "")
        f = lambda e: np.exp((3 * M - 1) * np.log(max(e, 1e-9)) - e - lgamma(3 * M))
        c = ax.curve(f, GLD)
        cl = N("g(E) times the Boltzmann factor, N = 5", (-3.8, -3.2), GREY_B, 20, 5)
        mk = ax.vline(15, EC, 0.11)
        ml = E(r"3N=15", (-3.0, 2.0), 30, EC, 3)
        eq = col([r"Q_N=\frac{1}{N!}\left(\frac{8\pi V}{h^3c^3}\right)^N\beta^{-3N}",
                  r"\int_0^\infty E^{3N-1}e^{-\beta E}dE=\frac{(3N-1)!}{\beta^{3N}}",
                  r"g(E)=\left(\frac{8\pi V}{h^3c^3}\right)^N\frac{E^{3N-1}}{N!\,(3N-1)!}",
                  ("Check: the integrand peaks near E = 3NkT, the mean energy found above.", GREY_B),
                  ("Takeaway: a power of beta in Q means a power of E in g.", GF)], gap=0.5)
        self.nar("Write Q as a function of beta. All the beta dependence is beta to the minus three N. We need a function of E whose Laplace transform is that power. The factorial integral supplies it. A power E to the three N minus one gives three N minus one factorial over beta to the three N. So g is that power, with the constants carried along. As a check, multiply g by the Boltzmann factor. The product peaks next to three N k T, which is exactly the mean energy. So a pure power in Q always means a pure power in the density of states.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 [FadeIn(eq[2]), box(eq[2])],
                 [Create(ax.g), Create(c), FadeIn(cl)],
                 [Create(mk), FadeIn(ml), FadeIn(eq[3])],
                 FadeIn(eq[4]))

    # ================================================================ Q31
    def cloud(self, a, c, R=1.7, n=350, seed=4):
        rng = np.random.RandomState(seed)
        u = rng.uniform(0, 1, n)
        cth = np.log(np.exp(-a) + u * (np.exp(a) - np.exp(-a))) / a
        ph = rng.uniform(0, TAU, n)
        dots = VGroup()
        for ct, p in zip(cth, ph):
            s = np.sqrt(max(1 - ct * ct, 0))
            v = np.array([s * np.cos(p), -ct, s * np.sin(p)])
            dots.add(Dot(prj(v, 0.3, 0.35, c, R), radius=0.035, color=EC if v[2] > -0.1 else BLUE_E))
        return dots

    def sc31a_s(self):
        h = head(31, "The spherical pendulum")
        c = P2(-3.8, -0.3)
        sph = Circle(radius=1.75, color=GREY_D, stroke_width=2).move_to(c)
        bob = prj(np.array([0.75, -0.66, 0.0]), 0.3, 0.35, c, 1.7)
        rod = Line(c, bob, color=WHITE, stroke_width=4)
        bd = Dot(bob, radius=0.16, color=GLD)
        dn = DashedLine(c, c + DOWN * 1.9, color=GREY_B)
        th = E(r"\theta", (-3.5, -1.35), 32, WHITE, 1)
        g = arr(P2(-6.0, 1.4), P2(-6.0, 0.3), BC, 4, 0.2)
        gl = E("g", (-6.3, 0.9), 32, BC, 1)
        st = col([r"\mathcal L=\tfrac12mL^2(\dot\theta^2+\sin^2\theta\,\dot\phi^2)+mgL\cos\theta",
                  r"\theta:\ \text{angle from the downward vertical},\ \phi:\ \text{azimuth}",
                  ("(a) Find H, the classical partition function, U(T) and C(T).", GLD),
                  ("(b) Plot C/k and explain both limits.", GLD),
                  r"H=\frac{p_\theta^2}{2mL^2}+\frac{p_\phi^2}{2mL^2\sin^2\theta}-mgL\cos\theta",
                  r"p_\theta=mL^2\dot\theta,\quad p_\phi=mL^2\sin^2\theta\,\dot\phi"], gap=0.38)
        self.nar("A mass m hangs on a rigid rod of length L and can swing in any direction. Gravity g points down. It is kept at temperature T. Theta is the angle from the downward vertical, and phi turns around it. The Lagrangian is kinetic energy minus potential energy. We want the partition function, the energy and the heat capacity. First we need the Hamiltonian, written with momenta. Each momentum is the derivative of the Lagrangian with respect to a velocity. Then H is kinetic plus potential energy, expressed in those momenta.",
                 [FadeIn(h), Create(sph), Create(rod), FadeIn(bd)],
                 [Create(g), FadeIn(gl)],
                 still(),
                 [Create(dn), FadeIn(th), FadeIn(st[1])],
                 FadeIn(st[0]),
                 [FadeIn(st[2]), FadeIn(st[3])],
                 still(),
                 FadeIn(st[5]),
                 [FadeIn(st[4]), box(st[4])])

    def sc31b_s(self):
        h = head(31, "(a) The integrals")
        c = P2(-3.8, -0.4)
        sph = Circle(radius=1.75, color=GREY_D, stroke_width=2).move_to(c)
        d0, d1, d2 = self.cloud(0.05, c), self.cloud(2.0, c), self.cloud(10.0, c)
        l0 = E(r"mgL/kT=0.05", (-3.8, 2.2), 30, GLD, 4)
        l1 = E(r"mgL/kT=2", (-3.8, 2.2), 30, GLD, 4)
        l2 = E(r"mgL/kT=10", (-3.8, 2.2), 30, GLD, 4)
        cl = N("sampled positions of the bob", (-3.8, -2.9), GREY_B, 20, 4)
        eq = col([r"Z=\frac{1}{h^2}\int d\theta\,d\phi\,dp_\theta\,dp_\phi\,e^{-\beta H}",
                  r"\int dp_\theta\,dp_\phi\ \to\ 2\pi mL^2kT\,\sin\theta",
                  r"a=mgL/kT",
                  r"\int_0^\pi\sin\theta\,e^{a\cos\theta}d\theta=\frac{2\sinh a}{a}",
                  r"Z=\frac{8\pi^2mL^2kT}{h^2}\,\frac{\sinh a}{a}",
                  r"U=-\partial_\beta\ln Z=2kT-mgL\coth a",
                  r"C/k=2-\frac{a^2}{\sinh^2a}"], gap=0.27)
        self.nar("The partition function integrates over two angles and two momenta, divided by h squared. Both momentum integrals are Gaussians. The second one has width proportional to sine theta, so a factor sine theta appears. That is exactly the area element on the sphere. Define a as m g L over k T, the gravity energy in thermal units. The azimuth integral gives two pi, and the theta integral is elementary. Multiplying, we have the partition function. The dots show where the bob is found. When a is small it covers the sphere almost uniformly. As a grows it crowds toward the bottom. The mean energy is minus the beta derivative of ln Z. One more temperature derivative gives the heat capacity.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])],
                 [Create(sph), FadeIn(cl)],
                 [FadeIn(d0), FadeIn(l0)],
                 [FadeOut(d0, l0), FadeIn(d1), FadeIn(l1)],
                 [FadeOut(d1, l1), FadeIn(d2), FadeIn(l2), FadeIn(eq[5])],
                 [FadeIn(eq[6]), box(eq[6])])

    def sc31c_s(self):
        h = head(31, "(b) Both limits")
        ax = Ax(-6.0, -2.4, 4.8, 4.2, (0, 4), (0, 2.3), r"kT/mgL", "C/k", xt=(1, 2, 3), yt=(1, 2))
        f = lambda t: 2 - ((1 / max(t, 0.03)) / np.sinh(1 / max(t, 0.03))) ** 2
        c = ax.curve(f, GLD)
        l2 = DashedLine(ax.pt(0, 2), ax.pt(4, 2), color=EC)
        l1 = DashedLine(ax.pt(0, 1), ax.pt(4, 1), color=GF)
        d = ax.dot(1, f(1), WHITE, 0.1)
        dl = E(r"1.28", (0, 0), 28, WHITE, 1).move_to(d.get_center() + P2(0.45, 0.3))
        eq = col([r"kT\ll mgL:\ \ C\to 2k",
                  ("Small swings about the bottom: two momenta and two displacements, four squared terms.", EC),
                  r"kT\gg mgL:\ \ C\to k",
                  ("Fast rotation: only the two momenta count. The potential is bounded and stops absorbing heat.", GF),
                  r"\text{each squared term gives }k/2\ \ (\text{equipartition})",
                  ("Checked by direct numerical integration of Z.", GREY_B),
                  ("Takeaway: count quadratic terms, but only while the energy stays quadratic.", GF)], gap=0.3)
        self.nar("Plot the heat capacity against temperature. It falls steadily from two k to one k, passing about one point two eight at k T equal to m g L. At low temperature the bob makes small swings near the bottom. There the potential is a squared displacement in two directions. With two momentum terms that makes four squared terms. Equipartition gives each squared term half of k, so the total is two k. At high temperature the bob whirls all over the sphere. The potential energy cannot vary by more than two m g L, so it stops taking up heat. Only the two momentum terms remain, giving k. A direct numerical integration of the partition function reproduces this curve.",
                 [FadeIn(h), Create(ax.g), Create(c)],
                 [FadeIn(d), FadeIn(dl)],
                 [Create(l2), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[4]),
                 [Create(l1), FadeIn(eq[2])],
                 FadeIn(eq[3]),
                 still(),
                 [FadeIn(eq[5]), FadeIn(eq[6])])

    # ================================================================ Q32
    def gam(self, ax, M, c=EC):
        k = 1.5 * M
        f = lambda x: np.exp((k - 1) * np.log(max(x * k, 1e-9)) - x * k - lgamma(k) + np.log(k))
        return ax.curve(f, c, n=400)

    def sc32a_s(self):
        h = head(32, "The third moment of the energy")
        ax = Ax(-6.2, -2.4, 4.8, 4.0, (0, 2.5), (0, 3.6), r"E/U", "", xt=(1, 2))
        c1, c2, c3 = self.gam(ax, 3), self.gam(ax, 15), self.gam(ax, 50)
        l1 = E("N=3", (-2.3, 1.4), 30, EC, 2)
        l2 = E("N=15", (-2.3, 1.4), 30, EC, 2)
        l3 = E("N=50", (-2.3, 1.4), 30, EC, 2)
        mk = ax.vline(1, GLD)
        cl = N("exact energy distribution of the ideal gas", (-3.8, -3.2), GREY_B, 20, 5)
        st = col([r"\Delta E=E-U,\quad U=\langle E\rangle",
                  r"\text{show }\langle(\Delta E)^3\rangle=k^2\left[T^4\,\partial_TC_V+2T^3C_V\right]",
                  r"\text{ideal gas: }\langle(\Delta E/U)^2\rangle=\frac{2}{3N}",
                  r"\langle(\Delta E/U)^3\rangle=\frac{8}{9N^2}",
                  ("Key idea: each derivative of ln Z in beta pulls down one more power of energy.", GF)], gap=0.5)
        self.nar("In the canonical ensemble the energy is not fixed, it fluctuates about its mean U. The mean square deviation measures the width of its distribution. The mean cubed deviation measures its lopsidedness. We must express the cube through the heat capacity, and evaluate both for a monatomic ideal gas. The curves show the gas energy distribution for three, fifteen and fifty atoms. It narrows and becomes symmetric. The key idea is that differentiating ln Z in beta produces these moments one after another.",
                 [FadeIn(h), FadeIn(st[0])],
                 still(),
                 still(),
                 [FadeIn(st[1]), FadeIn(st[2]), FadeIn(st[3])],
                 [Create(ax.g), Create(c1), FadeIn(l1), FadeIn(cl), Create(mk)],
                 [ReplacementTransform(c1, c2), ReplacementTransform(l1, l2)],
                 [ReplacementTransform(c2, c3), ReplacementTransform(l2, l3), FadeIn(st[4])])

    def sc32b_s(self):
        h = head(32, "Differentiate, then evaluate")
        eq1 = col([r"Z=\sum_r e^{-\beta E_r},\quad\beta=1/kT",
                   r"-\partial_\beta\ln Z=U",
                   r"\partial_\beta^2\ln Z=\langle(\Delta E)^2\rangle=-\partial_\beta U",
                   r"-\partial_\beta^3\ln Z=\langle(\Delta E)^3\rangle=\partial_\beta^2U",
                   r"\partial_\beta=-kT^2\,\partial_T",
                   r"\langle(\Delta E)^2\rangle=kT^2C_V"], x=-3.45, gap=0.36)
        eq2 = col([r"\langle(\Delta E)^3\rangle=-\partial_\beta\left(kT^2C_V\right)",
                   r"=kT^2\,\partial_T\left(kT^2C_V\right)",
                   r"=k^2\left[T^4\,\partial_TC_V+2T^3C_V\right]",
                   r"\text{gas: }U=\tfrac32NkT,\quad C_V=\tfrac32Nk",
                   r"\frac{kT^2C_V}{U^2}=\frac{2}{3N}",
                   r"\frac{2k^2T^3C_V}{U^3}=\frac{8}{9N^2}",
                   ("Checked: integrating the exact distribution for N = 20 gives the same.", GREY_B)], gap=0.3)
        self.nar("Start from the partition function, a sum over states. One derivative of ln Z gives minus the mean energy. A second derivative gives the mean square deviation. A third gives minus the mean cubed deviation, so it is the second derivative of U. Now change variable from beta to temperature, using this rule. The mean square deviation becomes k T squared times C V. The cube is one more beta derivative of that, with a minus sign. In temperature this becomes k T squared times the temperature derivative. The product rule gives the two terms we had to show. For a monatomic gas, U and C V are three halves N k T and three halves N k. Its heat capacity is constant, so only the second term survives. Dividing by powers of U gives two over three N, and eight over nine N squared. So both the width and the skew shrink as N grows.",
                 [FadeIn(h), FadeIn(eq1[0])],
                 FadeIn(eq1[1]),
                 FadeIn(eq1[2]),
                 FadeIn(eq1[3]),
                 FadeIn(eq1[4]),
                 FadeIn(eq1[5]),
                 FadeIn(eq2[0]),
                 FadeIn(eq2[1]),
                 [FadeIn(eq2[2]), box(eq2[2])],
                 FadeIn(eq2[3]),
                 still(),
                 [FadeIn(eq2[4]), FadeIn(eq2[5]), box(eq2[5])],
                 FadeIn(eq2[6]))
        self.nar("Takeaway: fluctuations of every order are derivatives of one function, ln Z.", still())

    # ================================================================ Q33
    def sc33a_s(self):
        h = head(33, "An anharmonic oscillator")
        ax = Ax(-6.2, -1.9, 4.8, 3.6, (-6, 6), (-6, 22), "q", "V")
        V = lambda x: x * x - 0.15 * x ** 3 - 0.02 * x ** 4
        vc = ax.curve(V, EC, a=-4.1, b=4.95, n=400)
        har = DashedVMobject(ax.curve(lambda x: x * x, GREY_B, a=-4.6, b=4.6), num_dashes=40)
        vl = N("solid: full V. dashed: harmonic part", (-3.8, -2.7), GREY_B, 20, 5)
        st = col([r"V(q)=cq^2-gq^3-fq^4,\quad g,f>0\ \text{small}",
                  r"\text{(a) show the correction to }C\ \text{is }\tfrac32k^2\left(\frac{f}{c^2}+\frac{5g^2}{4c^3}\right)T",
                  r"\text{(b) show }\langle q\rangle=\frac{3gkT}{4c^2}",
                  ("(c) The integral over all q diverges. What does the answer mean?", GLD),
                  ("Key idea: keep the harmonic weight and expand the rest of the exponential.", GF)], gap=0.5)
        self.nar("A particle sits in a potential that is mainly a parabola, c q squared. There are two small extra terms, one cubic and one quartic, with coefficients g and f. It is classical and at temperature T. We want the first correction to the heat capacity, and the mean position. Then we face an awkward fact: far from the origin the potential falls without limit. The plot uses exaggerated coefficients so the shape is visible. The key idea is to keep the parabola in the Boltzmann factor, and expand the small terms.",
                 [FadeIn(h), FadeIn(st[0])],
                 still(),
                 still(),
                 [FadeIn(st[1]), FadeIn(st[2])],
                 FadeIn(st[3]),
                 [Create(ax.g), Create(vc), Create(har), FadeIn(vl)],
                 FadeIn(st[4]))

    def sc33b_s(self):
        h = head(33, "(a) The expansion")
        ax = Ax(-6.2, -2.2, 4.8, 3.6, (-1.2, 1.2), (0, 1.2), "q", "")
        V = lambda x: x * x - 0.3 * x ** 3 - 0.05 * x ** 4
        b0 = DashedVMobject(ax.curve(lambda x: np.exp(-x * x / 0.25), GREY_B), num_dashes=45)
        b1 = ax.curve(lambda x: np.exp(-V(x) / 0.25), EC)
        bl = N("Boltzmann factor: skewed to positive q", (-3.8, -3.0), GREY_B, 20, 5)
        eq = col([r"e^{-\beta V}\approx e^{-\beta cq^2}\Big[1+\beta gq^3+\beta fq^4+\tfrac12\beta^2g^2q^6\Big]",
                  r"\sigma^2=\frac{1}{2\beta c}:\quad\langle q^4\rangle=3\sigma^4,\quad\langle q^6\rangle=15\sigma^6",
                  r"\langle q^4\rangle=\frac{3}{4\beta^2c^2},\quad\langle q^6\rangle=\frac{15}{8\beta^3c^3}",
                  r"\ln Z=\text{const}-\ln\beta+\frac{1}{\beta}\left(\frac{3f}{4c^2}+\frac{15g^2}{16c^3}\right)",
                  r"U=kT+(kT)^2\left(\frac{3f}{4c^2}+\frac{15g^2}{16c^3}\right)",
                  r"C=k+\tfrac32k^2\left(\frac{f}{c^2}+\frac{5g^2}{4c^3}\right)T"], gap=0.3)
        self.nar("Expand the exponential of the small terms. The cubic term must be kept to second order, because at first order it averages to zero by symmetry. Its square is then the same size as the quartic term. The leftover weight is a Gaussian with variance one over two beta c. Its fourth and sixth moments follow from the standard Gaussian rule. The Gaussian integral gives a factor one over root beta, and the momentum integral gives another. To first order, the logarithm of one plus small terms is just the small terms. The g squared term collects fifteen over sixteen. Differentiating in beta gives the energy: k T from the harmonic part, plus a term in k T squared. One more temperature derivative gives the heat capacity, with the stated correction.",
                 [FadeIn(h), FadeIn(eq[0]), Create(ax.g), Create(b0), Create(b1), FadeIn(bl)],
                 still(),
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 still(),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])])

    def sc33c_s(self):
        h = head(33, "(b), (c) Mean position and the fine print")
        c, g, f = 1.0, 0.05, 0.02
        ax = Ax(-6.2, -2.0, 4.6, 3.4, (0, 0.05), (1.0, 1.002), "kT/c", "C/k", yt=())
        Vn = lambda x: c * x * x - g * x ** 3 - f * x ** 4
        xs = np.linspace(-2.5, 2.5, 20001)

        def Cnum(T):
            w = np.exp(-Vn(xs) / T)
            E0 = np.sum(w * Vn(xs)) / w.sum()
            E2 = np.sum(w * Vn(xs) ** 2) / w.sum()
            return 0.5 + (E2 - E0 ** 2) / T ** 2

        line = ax.curve(lambda t: 1 + 1.5 * (f + 5 * g * g / 4) * t, GLD)
        dots = VGroup(*[ax.dot(t, Cnum(t), EC, 0.09) for t in (0.01, 0.02, 0.03, 0.04, 0.048)])
        nl = N("dots: numerical integration. line: formula. c = 1, g = 0.05, f = 0.02", (-3.8, -2.9), GREY_B, 20, 5.4)
        v1 = E("1.002", (-6.6, 1.4), 26, GREY_B, 1.2)
        v0 = E("1", (-6.5, -2.0), 26, GREY_B, 0.6)
        eq = col([r"\langle q\rangle=\frac{\int q\,(\beta gq^3)\,e^{-\beta cq^2}dq}{\int e^{-\beta cq^2}dq}=\beta g\,\langle q^4\rangle",
                  r"\langle q\rangle=\frac{3gkT}{4c^2}",
                  ("(c) Because of the quartic term, V goes to minus infinity, and the integral over all q diverges.", BC),
                  ("Meaning: an asymptotic expansion for the well. Keep q inside the barriers.", WHITE),
                  r"\text{escape effects}\sim e^{-V_{\rm barrier}/kT}",
                  ("Takeaway: asymmetry shifts the mean position. That is thermal expansion.", GF)], gap=0.36)
        self.nar("For the mean position, only the cubic term survives, since it makes q times the correction even. The result is beta g times the fourth moment. So the particle drifts toward the softer side, in proportion to temperature. This is the origin of thermal expansion in solids. Now the fine print. The quartic term drives the potential to minus infinity, so the exact integral over all q diverges. The expansion still has meaning: it describes a particle confined to the well around the origin. Its corrections from climbing the barrier are exponentially small when k T is far below the barrier height. Numerical integration over the well agrees with the formula at low temperature.",
                 [FadeIn(h), FadeIn(eq[0])],
                 [FadeIn(eq[1]), box(eq[1])],
                 still(),
                 FadeIn(eq[5]),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [Create(ax.g), Create(line), FadeIn(dots), FadeIn(nl), FadeIn(v1), FadeIn(v0)])

    # ================================================================ Q34
    def sc34a_s(self):
        h = head(34, "The virial theorem")
        b, d = gasbox((-3.8, -0.3), 4.0, 3.4, 26, 6)
        wall = VGroup(*[arr(P2(-1.8, y), P2(-2.5, y), BC, 4, 0.18) for y in (-1.3, -0.3, 0.7)],
                      *[arr(P2(-5.8, y), P2(-5.1, y), BC, 4, 0.18) for y in (-1.3, -0.3, 0.7)],
                      *[arr(P2(x, 1.4), P2(x, 0.7), BC, 4, 0.18) for x in (-4.8, -3.8, -2.8)],
                      *[arr(P2(x, -2.0), P2(x, -1.3), BC, 4, 0.18) for x in (-4.8, -3.8, -2.8)])
        wl = N("walls push inward with pressure P", (-3.8, -2.7), BC, 20, 5)
        st = col([r"U:\ \text{interaction energy, homogeneous of degree }n",
                  r"U(\lambda q)=\lambda^nU(q)",
                  r"\mathcal V=\Big\langle\sum_i\mathbf q_i\cdot\dot{\mathbf p}_i\Big\rangle\quad(\text{the virial})",
                  r"\text{show }\mathcal V=-3PV-nU",
                  r"K=-\mathcal V/2=\frac{3PV+nU}{2}=\frac{3PV+nE}{n+2}",
                  ("K: kinetic energy. E = K + U. Then apply it to three systems.", GLD)], gap=0.36)
        self.nar("Particles in a box of volume V interact through a potential energy U. Homogeneous of degree n means that scaling all positions by lambda multiplies U by lambda to the n. The virial is the average of position times force, summed over particles. We must evaluate it, and then get the kinetic energy K. Two kinds of force act: those between particles, and the push of the walls. The key idea is to treat the two separately.",
                 [FadeIn(h), Create(b), FadeIn(d), FadeIn(st[0])],
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(st[4]), FadeIn(st[5])],
                 [FadeIn(wall), FadeIn(wl)],
                 still())

    def sc34b_s(self):
        h = head(34, "Proof")
        b, d = gasbox((-3.8, -0.3), 4.0, 3.4, 26, 6)
        r = arr(P2(-3.8, -0.3), P2(-1.8, 0.6), GF, 4, 0.18)
        f = arr(P2(-1.8, 0.6), P2(-2.7, 0.6), BC, 5, 0.2)
        rl = E(r"\mathbf r", (-3.1, 0.35), 32, GF, 1)
        fl = E(r"-P\,d\mathbf S", (-2.6, 1.05), 30, BC, 2)
        eq = col([r"\text{interactions: }\sum_i\mathbf q_i\cdot(-\nabla_iU)=-nU\quad(\text{Euler})",
                  r"\text{walls: }\oint\mathbf r\cdot(-P\,d\mathbf S)=-P\int\nabla\cdot\mathbf r\,dV=-3PV",
                  r"\mathcal V=-3PV-nU",
                  r"\frac{d}{dt}\sum_i\mathbf q_i\cdot\mathbf p_i=\sum_i\mathbf p_i^2/m+\sum_i\mathbf q_i\cdot\dot{\mathbf p}_i",
                  r"\text{bounded motion: the time average is }0=2K+\mathcal V",
                  r"K=\frac{3PV+nU}{2}",
                  r"U=E-K\ \Rightarrow\ K=\frac{3PV+nE}{n+2}"], gap=0.27)
        self.nar("First the interaction forces, minus the gradient of U. For a homogeneous function, Euler's theorem says position dotted with its gradient equals n times the function. So this part is minus n U. Next the walls. On each surface element the force on the gas is minus P d S, pointing inward. Add position dotted with force over the whole surface. The divergence theorem turns it into a volume integral, and the divergence of r is three. So the walls give minus three P V, and we have the virial. Now differentiate the sum of q dot p in time. One term is twice the kinetic energy, the other is the virial. For motion that stays bounded, the long time average of a total derivative vanishes. So K equals minus half the virial. Finally replace U by E minus K, and solve for K.",
                 [FadeIn(h), Create(b), FadeIn(d), FadeIn(eq[0])],
                 still(),
                 still(),
                 [Create(r), FadeIn(rl)],
                 [Create(f), FadeIn(fl)],
                 FadeIn(eq[1]),
                 still(),
                 [FadeIn(eq[2]), box(eq[2])],
                 FadeIn(eq[3]),
                 still(),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 FadeIn(eq[6]))

    def sc34c_s(self):
        h = head(34, "Three applications")
        rng = np.random.RandomState(8)
        c = P2(-3.8, -0.4)
        base = [(rng.normal(0, 0.8), rng.normal(0, 0.8)) for _ in range(70)]
        s1 = VGroup(*[Dot(c + P2(x, y), radius=0.055, color=EC) for x, y in base])
        s2 = VGroup(*[Dot(c + P2(0.5 * x, 0.5 * y), radius=0.055, color=BC) for x, y in base])
        l1 = N("a self gravitating cluster", (-3.8, 2.1), EC, 22, 5)
        l2 = N("it loses energy, shrinks and gets hotter", (-3.8, -2.9), BC, 22, 5.6)
        eq = col([r"\text{ideal gas }(U=0):\ 2K=3PV\ \Rightarrow\ PV=NkT",
                  r"\text{oscillator }(n=2,\ \text{no walls}):\ K=U",
                  r"\text{gravity }(n=-1,\ \text{no walls}):\ 2K=-U",
                  r"E=K+U=-K",
                  r"K=\tfrac32NkT\ \Rightarrow\ E=-\tfrac32NkT",
                  r"C=\frac{dE}{dT}=-\tfrac32Nk<0",
                  r"\text{but canonical: }C=\langle(\Delta E)^2\rangle/kT^2\ge0"], gap=0.3)
        self.nar("For an ideal gas U vanishes, so twice K equals three P V. With K equal to three halves N k T, this is the ideal gas law. For an oscillator, n is two and there are no walls. The average kinetic energy equals the average potential energy. For gravity, n is minus one. Twice the kinetic energy equals minus the potential energy. So the total energy is minus the kinetic energy. With kinetic energy proportional to temperature, the energy falls as the temperature rises. The heat capacity is negative. When such a cluster radiates energy away, it contracts and heats up. The canonical ensemble cannot describe this, because there the heat capacity is a mean square and cannot be negative. An isolated cluster, at fixed energy, can have it.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 [FadeIn(eq[2]), FadeIn(s1), FadeIn(l1)],
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 [Transform(s1, s2), FadeIn(l2)],
                 FadeIn(eq[6]),
                 still())

    # ================================================================ Q35
    def levels(self, x, M=8):
        g = VGroup()
        for n in range(M):
            e = (n + 0.5) - x * (n + 0.5) ** 2
            g.add(Line(P2(-5.0, -2.8 + 0.6 * e), P2(-2.6, -2.8 + 0.6 * e), color=EC, stroke_width=4))
        return g

    def sc35a_s(self):
        h = head(35, "A slightly anharmonic quantum oscillator")
        l0, l1 = self.levels(0.0), self.levels(0.04)
        t0 = N("harmonic: equal spacing", (-3.8, 2.3), GREY_B, 22, 5)
        t1 = N("x = 0.04: spacing shrinks upward", (-3.8, 2.3), GLD, 22, 5)
        st = col([r"\varepsilon_n=\left[(n+\tfrac12)-x(n+\tfrac12)^2\right]\hbar\omega,\quad x\ll1",
                  r"u=\hbar\omega/kT",
                  r"\frac{C}{Nk}=1-\frac{u^2}{12}+\frac{u^4}{240}+4x\left(\frac1u+\frac{u^3}{80}\right)+\dots",
                  ("Show this to first order in x, for N independent oscillators.", GLD),
                  ("Key idea: perturb ln z, then expand for small u (high temperature).", GF),
                  ("The sum over all n is meant term by term in x: real levels stop rising for large n.", GREY_B)], gap=0.45)
        self.nar("A quantum oscillator has energy levels labelled n, starting from zero. Ordinary levels are equally spaced. Here a small correction, x times a square, pulls them down, so the spacing shrinks as we go up. Define u as h bar omega over k T, small at high temperature. We must find the heat capacity per oscillator to first order in x. The idea is to perturb the logarithm of the partition function z of one oscillator. At very large n this formula would turn downward, so we expand in x first and then sum.",
                 [FadeIn(h), FadeIn(l0), FadeIn(t0), FadeIn(st[0])],
                 still(),
                 [ReplacementTransform(l0, l1), ReplacementTransform(t0, t1)],
                 FadeIn(st[1]),
                 [FadeIn(st[2]), FadeIn(st[3])],
                 FadeIn(st[4]),
                 FadeIn(st[5]))

    def sc35b_s(self):
        h = head(35, "The perturbation and the expansion")
        eq1 = col([r"z=\sum_n e^{-u(n+1/2)+xu(n+1/2)^2}",
                   r"\ln z\approx\ln z_0+xu\,\langle(n+\tfrac12)^2\rangle_0",
                   r"s=\frac{1}{e^u-1}=\langle n\rangle_0",
                   r"\langle n^2\rangle_0=2s^2+s",
                   r"\langle(n+\tfrac12)^2\rangle_0=2s^2+2s+\tfrac14",
                   r"=\tfrac14+\frac{1}{2\sinh^2(u/2)}"], x=-3.45, gap=0.4)
        eq2 = col([r"\frac{1}{2\sinh^2(u/2)}=\frac{2}{u^2}-\frac16+\frac{u^2}{120}-\dots",
                   r"\delta\ln z=x\left[\frac{2}{u}+\frac{u}{12}+\frac{u^3}{120}\right]",
                   r"C/k=u^2\,\partial_u^2\ln z",
                   r"\text{harmonic part: }\frac{u^2e^u}{(e^u-1)^2}=1-\frac{u^2}{12}+\frac{u^4}{240}",
                   r"\text{correction: }x\left[\frac4u+\frac{u^3}{20}\right]",
                   r"\frac{C}{k}=1-\frac{u^2}{12}+\frac{u^4}{240}+4x\left(\frac1u+\frac{u^3}{80}\right)"], gap=0.34)
        self.nar("Write the partition function with the small term in the exponent. Expanding it to first order, the change in ln z is x u times an average. That average is of n plus one half, squared, in the unperturbed oscillator. There the level probabilities form a geometric series with mean occupation s. The same series gives the mean square. Adding the pieces gives this expression. It can be written compactly with a hyperbolic sine. Now expand for small u. Multiplying by x u gives the change in ln z. The quarter combines with minus one sixth to give u over twelve. The heat capacity is u squared times the second u derivative of ln z. The harmonic part has the known expansion. The correction gives four over u plus u cubed over twenty. Adding them gives the result we had to show.",
                 [FadeIn(h), FadeIn(eq1[0])],
                 FadeIn(eq1[1]),
                 still(),
                 FadeIn(eq1[2]),
                 FadeIn(eq1[3]),
                 FadeIn(eq1[4]),
                 [FadeIn(eq1[5]), box(eq1[5])],
                 FadeIn(eq2[0]),
                 FadeIn(eq2[1]),
                 still(),
                 FadeIn(eq2[2]),
                 FadeIn(eq2[3]),
                 FadeIn(eq2[4]),
                 [FadeIn(eq2[5]), box(eq2[5])])

    def sc35c_s(self):
        h = head(35, "Check against the direct sum")
        x = 0.005
        ax = Ax(-6.0, -2.4, 4.8, 4.0, (0.3, 2.5), (0.6, 1.2), r"u", "C/k", xt=(1, 2), yt=(0.8, 1))

        def lnz(u):
            n = np.arange(0, 90)
            e = (n + 0.5) - x * (n + 0.5) ** 2
            return np.log(np.exp(-u * e).sum())

        def exact(u):
            d = 1e-3
            return u * u * (lnz(u + d) - 2 * lnz(u) + lnz(u - d)) / d ** 2

        c0 = DashedVMobject(ax.curve(lambda u: u * u * np.exp(u) / np.expm1(u) ** 2, GREY_B), num_dashes=45)
        c1 = ax.curve(lambda u: 1 - u * u / 12 + u ** 4 / 240 + 4 * x * (1 / u + u ** 3 / 80), GLD)
        dots = VGroup(*[ax.dot(u, exact(u), EC, 0.08) for u in (0.6, 0.8, 1.0, 1.3, 1.6, 2.0)])
        nl = N("x = 0.005. dashed: harmonic. gold: formula. dots: summing the levels", (-3.8, -3.3), GREY_B, 20, 5.6)
        eq = col([r"\text{the heat capacity rises above }k\ \text{at high }T",
                  r"C/k\approx 1+4x\,kT/\hbar\omega",
                  ("The levels get closer upward, so more of them open up as T rises.", WHITE),
                  ("A numerical derivative in x agrees with 4(1/u + u^3/80) at u = 0.5.", GREY_B),
                  ("Takeaway: softer springs store extra heat.", GF)], gap=0.55)
        self.nar("Compare with a direct numerical sum over the levels, using x equal to nought point nought nought five. The dashed curve is the harmonic oscillator, which never exceeds k. The anharmonic formula rises above it at small u, that is at high temperature. The dots from the direct sum sit on the gold curve. The leading extra term grows in proportion to temperature. The reason is that the higher levels are closer together, so more of them become available. A softer spring stores extra heat.",
                 [FadeIn(h), Create(ax.g), FadeIn(nl)],
                 Create(c0),
                 Create(c1),
                 [FadeIn(dots), FadeIn(eq[3])],
                 [FadeIn(eq[0]), FadeIn(eq[1]), box(eq[1])],
                 FadeIn(eq[2]),
                 FadeIn(eq[4]))

    # ================================================================ Q36
    def dipoles(self, a, seed=12):
        rng = np.random.RandomState(seed)
        g = VGroup()
        for i in range(5):
            for j in range(5):
                u = rng.uniform()
                if a < 1e-3:
                    c = 2 * u - 1
                else:
                    c = np.log(np.exp(-a) + u * (np.exp(a) - np.exp(-a))) / a
                s = np.sqrt(max(1 - c * c, 0)) * rng.choice([-1, 1])
                p = P2(-5.6 + 0.9 * i, 1.5 - 0.85 * j)
                d = np.array([c, s, 0.0]) * 0.3
                g.add(arr(p - d, p + d, GLD, 4, 0.14))
        return g

    def sc36a_s(self):
        h = head(36, "Polar molecules in a field")
        d0, d1 = self.dipoles(0.0), self.dipoles(3.0)
        l0 = N("no field: directions random", (-3.8, 2.3), GREY_B, 22, 5)
        l1 = N("field to the right: partly aligned", (-3.8, 2.3), GLD, 22, 5)
        fa = arr(P2(-5.6, -2.7), P2(-2.0, -2.7), BC, 5, 0.22)
        fl = E(r"\mathcal E", (-3.8, -3.1), 32, BC, 1)
        st = col([r"\text{dipole moment }\mu,\ \text{field }\mathcal E,\ n\ \text{molecules per volume}",
                  r"\varepsilon(\theta)=-\mu\mathcal E\cos\theta",
                  ("(a) Polarisation for any field strength. Dielectric constant for weak fields.", GLD),
                  ("(b) Estimate it for steam at 100 C and 1 atm, with 1.85 debye.", GLD),
                  ("Key idea: a Boltzmann weighted average over directions.", GF),
                  ("The molecules do not influence each other (dilute gas).", GREY_B)], gap=0.45)
        self.nar("Each molecule carries a fixed electric dipole moment mu, like a small arrow. An applied field, written script E, pulls the arrows along it, while collisions scramble them. The energy of a dipole at angle theta to the field is minus mu E cosine theta. The polarisation P is the dipole moment per unit volume. We want P for any field, and the dielectric constant for weak fields. We assume a dilute gas, so each molecule feels only the applied field.",
                 [FadeIn(h), FadeIn(d0), FadeIn(l0), FadeIn(st[0])],
                 [Create(fa), FadeIn(fl), ReplacementTransform(d0, d1), ReplacementTransform(l0, l1)],
                 FadeIn(st[1]),
                 still(),
                 [FadeIn(st[2]), FadeIn(st[3])],
                 [FadeIn(st[4]), FadeIn(st[5])])

    def sc36b_s(self):
        h = head(36, "The Langevin function")
        ax = Ax(-6.2, -2.2, 4.8, 3.8, (0, 8), (0, 1.05), "a", r"\langle\cos\theta\rangle", xt=(2, 4, 6), yt=(1,))
        L = lambda a: a / 3 if a < 0.05 else 1 / np.tanh(a) - 1 / a
        c = ax.curve(L, GLD)
        lin = DashedVMobject(ax.curve(lambda a: a / 3, EC, b=3.1), num_dashes=20)
        ll = E(r"a/3", (-3.9, 1.3), 28, EC, 1)
        eq = col([r"a=\mu\mathcal E/kT",
                  r"\langle\cos\theta\rangle=\frac{\int_0^\pi\cos\theta\,e^{a\cos\theta}\sin\theta\,d\theta}{\int_0^\pi e^{a\cos\theta}\sin\theta\,d\theta}",
                  r"=\coth a-\frac1a",
                  r"P=n\mu\left(\coth a-\frac1a\right)",
                  r"a\ll1:\ P\approx\frac{n\mu^2\mathcal E}{3kT}",
                  r"P=(\epsilon_r-1)\,\epsilon_0\,\mathcal E",
                  r"\epsilon_r-1=\frac{n\mu^2}{3\epsilon_0kT}"], gap=0.27)
        self.nar("The kinetic energy of rotation does not depend on the field, so it cancels from the average. What remains is an average over orientations, weighted by the Boltzmann factor. The solid angle brings the factor sine theta. With the substitution x equals cosine theta, both integrals are elementary. The result is coth a minus one over a. So the polarisation is n mu times this function. Weak fields give a straight line with slope one third. Strong fields saturate, with every dipole aligned. The dielectric constant epsilon r is defined through P in a linear medium. Matching the two gives the weak field result, which falls as one over temperature.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 [FadeIn(eq[2]), Create(ax.g), Create(c)],
                 box(eq[2]),
                 FadeIn(eq[3]),
                 [Create(lin), FadeIn(ll), FadeIn(eq[4])],
                 still(),
                 FadeIn(eq[5]),
                 [FadeIn(eq[6]), box(eq[6])])

    def sc36c_s(self):
        h = head(36, "(b) Steam")
        pic = self.dipoles(0.3, 5)
        pl = N("steam: alignment is tiny", (-3.8, 2.3), GREY_B, 22, 5)
        eq = col([r"n=\frac{p}{kT}=\frac{101325}{1.381\times10^{-23}\times373.15}=1.97\times10^{25}\,{\rm m}^{-3}",
                  r"\mu=1.85\times3.336\times10^{-30}=6.17\times10^{-30}\,{\rm C\,m}",
                  r"\epsilon_r-1=\frac{n\mu^2}{3\epsilon_0kT}\approx5.5\times10^{-3}",
                  r"\mathcal E=10^6\,{\rm V/m}:\ a=\mu\mathcal E/kT\approx1.2\times10^{-3}",
                  ("So the linear formula is excellent at any ordinary field.", WHITE),
                  ("This counts only the turning of molecules, not the stretching of their charge.", GREY_B),
                  ("Takeaway: a permanent dipole gives a susceptibility proportional to 1/T.", GF)], gap=0.24)
        self.nar("For numbers, take steam as an ideal gas. The density of molecules is pressure over k T. A debye is three point three three six times ten to the minus thirty coulomb metres. Inserting everything gives epsilon r minus one of about five and a half thousandths. Even a field of a million volts per metre gives a of only about one thousandth. So we are deep in the linear region. This estimate includes only the turning of molecules, not the stretching of their electron clouds. The mark of permanent dipoles is a susceptibility that varies as one over temperature.",
                 [FadeIn(h), FadeIn(pic), FadeIn(pl)],
                 FadeIn(eq[0]),
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), box(eq[2])],
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 FadeIn(eq[6]))

    # ================================================================ Q37
    def spins(self, nup, seed=2):
        rng = np.random.RandomState(seed)
        up = set(rng.permutation(20)[:nup])
        g = VGroup()
        for i in range(20):
            p = P2(-5.8 + 0.95 * (i % 5), 1.6 - 0.9 * (i // 5))
            if i in up:
                g.add(arr(p + DOWN * 0.3, p + UP * 0.3, BC, 5, 0.18))
            else:
                g.add(arr(p + UP * 0.3, p + DOWN * 0.3, EC, 5, 0.18))
        return g

    def sc37a_s(self):
        h = head(37, "Spins and negative temperature")
        s0, s1, s2 = self.spins(2), self.spins(10), self.spins(17)
        l0 = E(r"E<0", (-3.9, -2.4), 34, EC, 3)
        l1 = E(r"E=0", (-3.9, -2.4), 34, WHITE, 3)
        l2 = E(r"E>0", (-3.9, -2.4), 34, BC, 3)
        st = col([r"N\ \text{spins, energy }\pm\mu_BB\ \text{each},\ E\ \text{fixed}",
                  r"\text{up: }+\mu_BB,\qquad\text{down: }-\mu_BB",
                  ("Count the states, find S(E) and T(E), show T < 0 when E > 0.", GLD),
                  r"\text{then join: }\beta_1<0<\beta_2,\ \ \beta_1+\beta_2>0",
                  r"\text{find the final }\beta_f",
                  ("Key idea: temperature is the slope of entropy against energy, and it can slope down.", GF)], gap=0.45)
        self.nar("We have N spins, each with magnetic moment mu B, the Bohr magneton, in a field B. Each spin has two energies, plus or minus mu B times B. Call the high energy ones up. The total energy E is fixed. We want the entropy and temperature as functions of E. Watch the energy climb as more spins point up. Then we put two such systems in contact, one of them at negative temperature.",
                 [FadeIn(h), FadeIn(s0), FadeIn(st[0])],
                 still(),
                 FadeIn(st[1]),
                 [FadeIn(l0)],
                 FadeIn(st[2]),
                 [ReplacementTransform(s0, s1), ReplacementTransform(l0, l1)],
                 [ReplacementTransform(s1, s2), ReplacementTransform(l1, l2), FadeIn(st[3]), FadeIn(st[4]), FadeIn(st[5])])

    def sc37b_s(self):
        h = head(37, "Count, then differentiate")
        ax = Ax(-6.2, -1.9, 4.8, 3.6, (-1, 1), (0, 0.8), r"x", "S/Nk", xt=(-1, 1))

        def S(x):
            p, m = (1 + x) / 2, (1 - x) / 2
            return -(p * np.log(max(p, 1e-12)) + m * np.log(max(m, 1e-12)))

        c = ax.curve(S, GLD, n=300)

        def tan(x0):
            k = 0.5 * np.log((1 - x0) / (1 + x0))
            return Line(ax.pt(x0 - 0.3, S(x0) - 0.3 * k), ax.pt(x0 + 0.3, S(x0) + 0.3 * k), color=WHITE, stroke_width=5)

        t1, t2, t3 = tan(-0.6), tan(0.0), tan(0.6)
        a = E(r"T>0", (-5.2, -2.9), 30, EC, 2)
        b = E(r"T=\pm\infty", (-3.8, -2.9), 30, WHITE, 2)
        d = E(r"T<0", (-2.3, -2.9), 30, BC, 2)
        eq = col([r"n_\uparrow=n:\quad E=\mu_BB\,(2n-N),\quad\Omega=\binom{N}{n}",
                  r"x=\frac{E}{N\mu_BB}=\frac{2n}{N}-1",
                  r"\frac{S}{Nk}=-\frac{1+x}{2}\ln\frac{1+x}{2}-\frac{1-x}{2}\ln\frac{1-x}{2}",
                  r"\frac1T=\frac{\partial S}{\partial E}=\frac{k}{2\mu_BB}\ln\frac{1-x}{1+x}",
                  r"E>0\ \Rightarrow\ x>0\ \Rightarrow\ T<0",
                  r"x=-\tanh(\beta\mu_BB),\quad\beta=1/kT"], gap=0.32)
        self.nar("If n spins are up, the energy is fixed by n, and the number of states is N choose n. Use x, the energy as a fraction of its largest value. Stirling's formula turns the logarithm of the count into this entropy. It is zero when all spins agree, and largest when they are half and half. The temperature follows from the slope. One over T is the energy derivative of S. On the left the slope is positive, so T is positive. At the top the slope vanishes, and the temperature is infinite. On the right the entropy falls as energy rises, so T is negative. Solving for x gives a hyperbolic tangent, which holds for either sign of beta.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [Create(ax.g), Create(c)],
                 FadeIn(eq[3]),
                 still(),
                 [Create(t1), FadeIn(a)],
                 [ReplacementTransform(t1, t2), FadeIn(b)],
                 [ReplacementTransform(t2, t3), FadeIn(d), FadeIn(eq[4]), box(eq[4])],
                 FadeIn(eq[5]))

    def sc37c_s(self):
        h = head(37, "Two systems in contact")
        ax = Ax(-6.0, -2.4, 4.8, 4.2, (-2, 2), (-1.1, 1.1), r"\beta\mu_BB", "x", xt=(-1, 1), yt=(-1, 1))
        c = ax.curve(lambda b: -np.tanh(b), GLD)
        b1, b2 = -0.5, 1.5
        xf = -(np.tanh(b1) + np.tanh(b2)) / 2
        bf = np.arctanh(-xf)
        d1 = ax.dot(b1, -np.tanh(b1), BC, 0.11)
        d2 = ax.dot(b2, -np.tanh(b2), EC, 0.11)
        df = ax.dot(bf, xf, GF, 0.13)
        g1 = DashedLine(ax.pt(b1, -np.tanh(b1)), ax.pt(bf, xf), color=GF)
        g2 = DashedLine(ax.pt(b2, -np.tanh(b2)), ax.pt(bf, xf), color=GF)
        ex = E(r"\text{here: }-0.5,\ 1.5\to\beta_f\mu_BB=0.23", (-3.7, -3.3), 30, GF, 5.6)
        eq = col([r"E_f=\tfrac12(E_1+E_2)\quad(\text{identical systems})",
                  r"\tanh(\beta_f\mu_BB)=\frac{\tanh(\beta_1\mu_BB)+\tanh(\beta_2\mu_BB)}{2}",
                  r"\beta_1+\beta_2>0\ \Rightarrow\ \text{right side}>0\ \Rightarrow\ \beta_f>0",
                  r"\beta_1<\beta_f<\beta_2",
                  ("Energy flows out of the negative temperature system: it is hotter than any positive one.", WHITE),
                  ("Takeaway: order temperatures by beta, not by T.", GF)], gap=0.5)
        self.nar("Two identical systems exchange energy until they are alike. Each then holds half of the total energy. Using the tangent relation for each, the final value of tanh is the average of the two initial values. Since beta one plus beta two is positive, that average is positive. So the final temperature is positive. It also lies between the two starting values of beta. On the curve, the red point moves down and the blue one moves up, meeting at the green point. Energy left the negative temperature system, so it counts as hotter than any positive temperature. The natural ordering of temperatures is by beta.",
                 [FadeIn(h), Create(ax.g), Create(c)],
                 FadeIn(eq[0]),
                 [FadeIn(eq[1]), box(eq[1])],
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 [FadeIn(d1), FadeIn(d2), Create(g1), Create(g2), FadeIn(df), FadeIn(ex)],
                 FadeIn(eq[4]),
                 FadeIn(eq[5]))

    def sc99_end(self):
        self.end_card("SMQ04", "Practice problems: the grand canonical ensemble", course=COURSE)
