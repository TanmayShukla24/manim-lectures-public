"""SMQ02: practice questions 12 to 26, basic principles and the microcanonical ensemble."""
from math import comb, lgamma
from smqhelp_A import *


def axes2(cx, cy, hx, hy, xl, yl):
    g = VGroup(arr(P2(cx - hx, cy), P2(cx + hx, cy), GREY_B, 2.5, 0.14), arr(P2(cx, cy - hy), P2(cx, cy + hy), GREY_B, 2.5, 0.14))
    g.add(MathTex(xl, font_size=28, color=GREY_B).move_to(P2(cx + hx + 0.25, cy)))
    g.add(MathTex(yl, font_size=28, color=GREY_B).move_to(P2(cx + 0.45, cy + hy)))
    return g


class SMQ02(PH):
    def sc00_title(self):
        self.title_card("SMQ02", "Practice problems: basic principles and the microcanonical ensemble", course=COURSE)

    # ================================================================ Q12
    def lattice(self, stand, seed=3, n=6):
        rng = np.random.RandomState(seed)
        order = rng.permutation(n * n)
        g = VGroup()
        for i in range(n * n):
            c = P2(-5.6 + 0.72 * (i % n), 1.7 - 0.72 * (i // n))
            site = Square(side_length=0.68, color=GREY_D, stroke_width=1).move_to(c)
            if list(order).index(i) < stand:
                m = VGroup(Circle(radius=0.2, color=BC, stroke_width=4), Dot(radius=0.07, color=BC)).move_to(c)
            else:
                u = RIGHT if rng.rand() < 0.5 else UP
                m = VGroup(Line(c - u * 0.22, c + u * 0.22, color=EC, stroke_width=6), Dot(c - u * 0.22, radius=0.07, color=EC), Dot(c + u * 0.22, radius=0.07, color=EC))
            g.add(VGroup(site, m))
        return g

    def sc12a_s(self):
        h = head(12, "Molecules that lie flat or stand up")
        lat = self.lattice(9)
        k1 = N("bar: flat along x or y, energy 0", (-3.8, -2.7), EC, 22, 6)
        k2 = N("ring: standing along z, energy eps", (-3.8, -3.2), BC, 22, 6)
        st = col([r"N\ \text{sites, one molecule each}",
                  ("(a) Count the states of lowest and highest energy.", GLD),
                  ("(b) Find the number of states and the entropy at energy E.", GLD),
                  ("(c) Find E(T) and the heat capacity.", GLD),
                  ("(d) Probability that a molecule stands. Largest energy at positive temperature?", GLD)], gap=0.55)
        self.nar("Each of N diatomic molecules sits on its own site of a square surface. A molecule may lie flat, pointing along x or along y, and then it costs no energy. Or it may stand upright along z, which costs an energy epsilon. We want to count the extreme states, then count the states at any energy. The entropy gives the temperature, and from it the energy and heat capacity. Last, we ask how likely one molecule is to stand, and how much energy a positive temperature can ever supply.",
                 [FadeIn(h), FadeIn(st[0]), FadeIn(lat)],
                 [FadeIn(k1)],
                 [FadeIn(k2), FadeIn(st[1])],
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 FadeIn(st[4]))

    def sc12b_s(self):
        h = head(12, "(a), (b) Counting")
        flat = self.lattice(0, 5)
        up = self.lattice(36, 5)
        mix = self.lattice(9, 5)
        eq = col([r"E=0:\ \text{all flat, 2 choices each},\ \Omega=2^N",
                  r"E=N\varepsilon:\ \text{all standing},\ \Omega=1",
                  r"E=n\varepsilon:\ n\ \text{molecules stand}",
                  r"\Omega(E,N)=\binom{N}{n}\,2^{N-n}",
                  r"S=k\ln\Omega,\quad x=n/N",
                  r"\frac{S}{Nk}\approx-x\ln x-(1-x)\ln(1-x)+(1-x)\ln2"], gap=0.36)
        self.nar("A microstate is one complete choice of orientation for every molecule. Omega counts the microstates that have a given energy. At zero energy every molecule is flat, and each has two directions, giving two to the N. At the largest energy every molecule stands, and there is only one way. At energy n epsilon, exactly n molecules stand. Choose which n, then give each of the others its two flat directions. The entropy is Boltzmann's constant times the logarithm of Omega. Write x for the fraction standing. Stirling's approximation, log of a factorial equal to m log m minus m, gives the entropy per molecule.",
                 [FadeIn(h), FadeIn(flat)],
                 still(),
                 FadeIn(eq[0]),
                 [ReplacementTransform(flat, up), FadeIn(eq[1])],
                 [ReplacementTransform(up, mix), FadeIn(eq[2])],
                 [FadeIn(eq[3]), box(eq[3])],
                 FadeIn(eq[4]),
                 still(),
                 [FadeIn(eq[5]), box(eq[5])])

    def sc12c_s(self):
        h = head(12, "(c) Temperature, energy and heat capacity")
        ax = Ax(-6.3, -2.3, 5.2, 4.2, (0, 3), (0, 0.4), r"kT/\varepsilon", "", xt=(0.5, 1, 2, 3), yt=(0.1, 0.2, 0.3))

        def xf(t):
            return 1 / (2 * np.exp(1 / t) + 1) if t > 0.02 else 0.0

        def cf(t):
            if t < 0.03:
                return 0.0
            e = np.exp(1 / t)
            return 2 * e / t ** 2 / (2 * e + 1) ** 2

        cx = ax.curve(xf, EC, n=300)
        cc = ax.curve(cf, GLD, n=300)
        lx = E(r"x=E/N\varepsilon", (-2.0, 1.55), 28, EC, 3)
        lc = E(r"C/Nk", (-4.7, 1.0), 28, GLD, 2)
        pk = Dot(ax.pt(0.449, cf(0.449)), color=BC, radius=0.09)
        eq = col([r"\frac1T=\frac{\partial S}{\partial E}=\frac{k}{\varepsilon}\ln\frac{1-x}{2x}",
                  r"x=\frac{1}{2e^{\varepsilon/kT}+1}",
                  r"E=N\varepsilon\,x=\frac{N\varepsilon}{2e^{\beta\varepsilon}+1},\quad\beta=1/kT",
                  r"C=\frac{dE}{dT}=Nk\,\frac{2(\beta\varepsilon)^2e^{\beta\varepsilon}}{(2e^{\beta\varepsilon}+1)^2}",
                  r"T\to0:\ C\to0\ \text{exponentially}",
                  r"T\to\infty:\ C\propto 1/T^2"], gap=0.36)
        self.nar("Temperature is defined by the slope of entropy against energy. Differentiating the entropy gives a logarithm of one minus x over two x. Solving for x, the standing fraction is one over two e to the epsilon over k T, plus one. The energy is N epsilon times that fraction. The heat capacity is the rate of change of the energy with temperature. The plot shows both. At low temperature almost nothing stands, and heating costs exponentially little. At high temperature the fraction saturates, so the heat capacity dies as one over T squared. In between there is a single peak, near k T equal to nought point four five epsilon. This is called a Schottky anomaly: a finite set of levels can absorb only so much energy.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), box(eq[3])],
                 [Create(ax.g), Create(cx), Create(cc), FadeIn(lx), FadeIn(lc)],
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 [FadeIn(pk)],
                 still())

    def sc12d_s(self):
        h = head(12, "(d) One molecule, and a ceiling")
        lv = VGroup(Line(P2(-5.6, -1.6), P2(-4.4, -1.6), color=EC, stroke_width=6), Line(P2(-3.6, -1.6), P2(-2.4, -1.6), color=EC, stroke_width=6),
                    Line(P2(-4.6, 0.8), P2(-3.4, 0.8), color=BC, stroke_width=6))
        ll = VGroup(N("flat x", (-5.0, -2.0), EC, 22, 2), N("flat y", (-3.0, -2.0), EC, 22, 2), N("standing", (-4.0, 1.2), BC, 22, 3))
        eq = col([r"p_{\rm stand}=\frac{e^{-\beta\varepsilon}}{2+e^{-\beta\varepsilon}}",
                  r"=\frac{1}{2e^{\beta\varepsilon}+1}=x\quad(\text{agrees with counting})",
                  r"T\to\infty:\ x\to\tfrac13",
                  r"E_{\max}(T>0)=N\varepsilon/3",
                  r"x>\tfrac13\ \Rightarrow\ 1/T<0",
                  ("Takeaway: count states, take the logarithm, differentiate.", GF)], gap=0.45)
        self.nar("One molecule has three states: two flat ones at zero energy, and one standing at epsilon. Weighting each state by its Boltzmann factor gives the probability of standing. It matches the fraction found by counting, which is our sanity check. As the temperature goes to infinity, all three states become equally likely. So at most one third of the molecules stand, and the energy cannot exceed N epsilon over three. Larger energies exist, but their entropy falls with energy, which means negative temperature. The recipe is to count states, take the logarithm and differentiate.",
                 [FadeIn(h), Create(lv), FadeIn(ll)],
                 [FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), box(eq[3])],
                 FadeIn(eq[4]),
                 FadeIn(eq[5]))

    # ================================================================ Q13
    def sc13a_s(self):
        h = head(13, "How sharply is the energy shared?")
        b1 = Rectangle(width=2.3, height=2.4, color=EC).set_fill(EC, 0.2).move_to(P2(-5.0, 0.4))
        b2 = Rectangle(width=2.3, height=2.4, color=GF).set_fill(GF, 0.2).move_to(P2(-2.6, 0.4))
        l1 = E(r"1:\ E_1", (-5.0, 0.4), 34, WHITE, 2)
        l2 = E(r"2:\ E_0-E_1", (-2.6, 0.4), 30, WHITE, 2.1)
        ex = arr(P2(-4.3, -1.3), P2(-3.3, -1.3), GLD, 5, 0.2)
        ex2 = arr(P2(-3.3, -1.7), P2(-4.3, -1.7), GLD, 5, 0.2)
        fx = E(r"E_0=E_1+E_2\ \text{fixed}", (-3.8, -2.5), 32, GLD, 5)
        st = col([r"\Omega_0(E_1)=\Omega_1(E_1)\,\Omega_2(E_0-E_1)",
                  ("(a) Show it is sharply peaked and nearly Gaussian in E1, and find the root mean square deviation using heat capacities.", GLD),
                  ("(b) Evaluate for two ideal gases, with 10^22 atoms each.", GLD),
                  r"C_i=\partial E_i/\partial T\quad(\text{heat capacity})"], gap=0.6)
        self.nar("Two large systems can exchange energy, but their total is fixed. The number of microstates with energy E one in the first system is a product of the two separate counts. In equilibrium every microstate of the whole is equally likely. So the probability of E one is proportional to this product. We want its shape near the peak, and its width in terms of the heat capacities. Then we evaluate it for two ideal gases.",
                 [FadeIn(h), FadeIn(b1), FadeIn(b2), FadeIn(l1), FadeIn(l2)],
                 [GrowArrow(ex), GrowArrow(ex2), FadeIn(fx), FadeIn(st[0])],
                 still(),
                 still(),
                 [FadeIn(st[1]), FadeIn(st[3])],
                 FadeIn(st[2]))

    def sc13b_s(self):
        h = head(13, "(a) Expanding the logarithm")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0.2, 0.8), (0, 1.1), r"E_1/E_0", "", xt=(0.4, 0.6))

        def w(n):
            return lambda x: np.exp((1.5 * n - 1) * (np.log(x) + np.log(1 - x) - 2 * np.log(0.5)))

        c1 = ax.curve(w(10), EC, n=300)
        c2 = ax.curve(w(100), GF, n=300)
        c3 = ax.curve(w(1000), BC, n=600)
        lg = VGroup(E("N=10", (-2.0, 1.9), 28, EC, 2), E("N=100", (-2.0, 1.35), 28, GF, 2), E("N=1000", (-2.0, 0.8), 28, BC, 2))
        cap = N("ideal gases, N atoms each, peak scaled to 1", (-3.7, -3.25), GREY_B, 20, 6)
        eq = col([r"\ln\Omega_0=\ln\Omega_1(E_1)+\ln\Omega_2(E_0-E_1)",
                  r"\beta_i=\partial\ln\Omega_i/\partial E_i=1/kT_i",
                  r"\text{peak: }\beta_1=\beta_2\ \ (\text{equal temperatures})",
                  r"\frac{d^2\ln\Omega_0}{dE_1^2}=-\frac{1}{kT^2}\left(\frac1{C_1}+\frac1{C_2}\right)",
                  r"\Omega_0\propto\exp\!\left[-\frac{(E_1-\bar E_1)^2}{2\sigma^2}\right]",
                  r"\sigma^2=kT^2\,\frac{C_1C_2}{C_1+C_2}"], gap=0.3)
        self.nar("Products of huge numbers are awkward, so work with the logarithm. Its derivative in each system defines an inverse temperature, beta. Setting the first derivative to zero, the two betas must be equal: the peak is at thermal equilibrium. Now take a second derivative. Because beta equals one over k T, its derivative with energy is minus one over k T squared C. The two systems contribute together. Keeping terms up to second order, the logarithm is a downward parabola, so Omega is a Gaussian. Reading off the variance gives sigma squared. Higher terms are smaller by powers of one over root N. The curves show the peak for ideal gases with ten, a hundred and a thousand atoms. It narrows dramatically.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3])],
                 still(),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 still(),
                 [Create(ax.g), Create(c1), FadeIn(lg[0]), FadeIn(cap)],
                 [Create(c2), Create(c3), FadeIn(lg[1]), FadeIn(lg[2])])

    def sc13c_s(self):
        h = head(13, "(b) Two ideal gases")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 24), (0, 24), r"\log_{10}N", "", xt=(8, 16, 22), yt=(6, 12, 18))
        ln = ax.curve(lambda x: x / 2 + np.log10(np.sqrt(3)), GLD)
        lt = E(r"\log_{10}(1/\text{relative width})", (-3.8, 1.5), 28, GLD, 5)
        pt = Dot(ax.pt(22, 11 + np.log10(np.sqrt(3))), color=BC, radius=0.1)
        eq = col([r"C_i=\tfrac32N_ik,\quad\bar E_1=\tfrac32N_1kT",
                  r"\sigma=kT\sqrt{\frac{3N_1N_2}{2(N_1+N_2)}}",
                  r"\frac{\sigma}{\bar E_1}=\sqrt{\frac{2N_2}{3N_1(N_1+N_2)}}",
                  r"N_1=N_2=N:\ \frac{\sigma}{\bar E_1}=\frac{1}{\sqrt{3N}}",
                  r"N=10^{22}:\quad 5.8\times10^{-12}",
                  ("Takeaway: the most probable split is effectively the only split.", GF)], gap=0.34)
        self.nar("A monatomic ideal gas has mean energy three halves N k T, and heat capacity three halves N k. Put these into the variance to get sigma. Dividing by the mean energy of the first gas gives the relative width. For equal numbers it is one over root three N. With ten to the twenty two atoms in each, the width is about six parts in a million million. The plot shows how the sharpness grows with N, on logarithmic scales. The energy of one half is, for all practical purposes, fixed.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), box(eq[3])],
                 [FadeIn(eq[4]), box(eq[4])],
                 [Create(ax.g), Create(ln), FadeIn(lt), FadeIn(pt)],
                 FadeIn(eq[5]))

    # ================================================================ Q14
    def sc14a_s(self):
        h = head(14, "Why must entropy be a logarithm?")
        a = pill("system 1: Omega1 states", EC, 4.6, 0.8, 22).move_to(P2(-3.8, 1.8))
        b = pill("system 2: Omega2 states", GF, 4.6, 0.8, 22).move_to(P2(-3.8, 0.5))
        c = pill("together: Omega1 x Omega2", GLD, 4.6, 0.8, 22).move_to(P2(-3.8, -1.0))
        st = col([r"\text{suppose only }S=f(\Omega),\ f\ \text{differentiable}",
                  r"S\ \text{adds:}\quad S=S_1+S_2",
                  r"\Omega\ \text{multiplies:}\quad\Omega=\Omega_1\Omega_2",
                  ("Show that f = k ln Omega, with no added constant.", GLD)], gap=0.7)
        self.nar("Suppose we knew only that entropy is some smooth function f of the number of microstates. Put two independent systems side by side. Each state of one pairs with each state of the other, so the numbers multiply. But entropy, being extensive, should add. We must show that these two facts force f to be a logarithm.",
                 [FadeIn(h), FadeIn(st[0])],
                 [FadeIn(a), FadeIn(b)],
                 [FadeIn(c), FadeIn(st[2])],
                 FadeIn(st[1]),
                 FadeIn(st[3]))

    def sc14b_s(self):
        h = head(14, "Solving the functional equation")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 10), (-1, 3), r"\Omega", "f/k", xt=(1, 5), yt=(1, 2))
        ln = ax.curve(lambda x: np.log(max(x, 0.37)), GLD, a=0.37, n=300)
        d = VGroup(*[Dot(ax.pt(x, np.log(x)), color=c, radius=0.09) for x, c in [(2, EC), (3, GF), (6, BC)]])
        dt = E(r"\ln6=\ln2+\ln3", (-3.4, -2.9), 32, WHITE, 5)
        eq = col([r"f(\Omega_1\Omega_2)=f(\Omega_1)+f(\Omega_2)",
                  r"\partial/\partial\Omega_1:\quad\Omega_2\,f'(\Omega_1\Omega_2)=f'(\Omega_1)",
                  r"\Omega_1=1:\quad f'(\Omega_2)=f'(1)/\Omega_2",
                  r"f(\Omega)=k\ln\Omega+c,\quad k=f'(1)",
                  r"\Omega_1=\Omega_2=1:\ f(1)=2f(1)\ \Rightarrow\ f(1)=0",
                  r"S=k\ln\Omega"], gap=0.4)
        self.nar("The two requirements say that f of a product equals the sum of f of the factors. Differentiate both sides with respect to Omega one, holding Omega two fixed. By the chain rule the left side gains a factor Omega two. Now set Omega one equal to one. The derivative of f is a constant divided by its argument. Integrating gives k times a logarithm, plus a constant. To fix the constant, put both Omegas equal to one. Then f of one is twice f of one, so it is zero. So the entropy is k log Omega, where the constant k sets the units. On the curve, two times three gives six, and the logarithms add.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 still(),
                 [FadeIn(eq[5]), box(eq[5])],
                 [Create(ax.g), Create(ln), FadeIn(d), FadeIn(dt)])

    # ================================================================ Q15
    def boxes15(self):
        b1 = Rectangle(width=2.4, height=2.6, color=EC).set_fill(EC, 0.2).move_to(P2(-5.1, 0.2))
        b2 = Rectangle(width=2.4, height=2.6, color=BC).set_fill(BC, 0.2).move_to(P2(-2.6, 0.2))
        l1 = VGroup(E(r"A", (-5.1, 1.1), 36, EC, 1), E(r"T_A,\ \mu_A", (-5.1, 0.2), 32, WHITE, 2.2))
        l2 = VGroup(E(r"B", (-2.6, 1.1), 36, BC, 1), E(r"T_B,\ \mu_B", (-2.6, 0.2), 32, WHITE, 2.2))
        ar = arr(P2(-3.3, -0.7), P2(-4.4, -0.7), GLD, 6, 0.22)
        al = E(r"dE_A,\ dN_A", (-3.85, -1.5), 30, GLD, 3)
        return VGroup(b1, b2, l1, l2), VGroup(ar, al)

    def sc15a_s(self):
        h = head(15, "Energy carried by moving particles")
        bx, fl = self.boxes15()
        st = col([r"T_B>T_A,\ \text{fixed volumes}",
                  ("Both samples are the same substance and may exchange energy and particles.", WHITE),
                  r"\frac{dE_A}{dN_A}\ge\frac{\mu_AT_B-\mu_BT_A}{T_B-T_A}\quad(dN_A>0)",
                  ("What happens if the particles flow out of A?", GLD),
                  r"\mu:\ \text{chemical potential}"], gap=0.6)
        self.nar("Two samples of the same substance can trade energy and particles, with their volumes held fixed. Sample B is hotter. Mu is the chemical potential. It measures how the entropy changes when a particle is added. We must show that when particles move into A, the energy each one brings has a lower limit, given here. We also ask what happens to the limit when particles move the other way.",
                 [FadeIn(h), FadeIn(bx), FadeIn(st[0]), FadeIn(st[1])],
                 still(),
                 [FadeIn(st[4])],
                 still(),
                 [FadeIn(fl), FadeIn(st[2])],
                 FadeIn(st[3]))

    def sc15b_s(self):
        h = head(15, "The second law does it")
        bx, fl = self.boxes15()
        eq = col([r"dS=\frac{dE}{T}-\frac{\mu}{T}\,dN\quad(\text{each sample, fixed }V)",
                  r"dE_B=-dE_A,\qquad dN_B=-dN_A",
                  r"dS_{\rm tot}=\left(\frac1{T_A}-\frac1{T_B}\right)dE_A-\left(\frac{\mu_A}{T_A}-\frac{\mu_B}{T_B}\right)dN_A\ge0",
                  r"(T_B-T_A)\,dE_A\ge(\mu_AT_B-\mu_BT_A)\,dN_A",
                  r"dN_A>0:\ \frac{dE_A}{dN_A}\ge\frac{\mu_AT_B-\mu_BT_A}{T_B-T_A}",
                  r"dN_A<0:\ \frac{dE_A}{dN_A}\le\frac{\mu_AT_B-\mu_BT_A}{T_B-T_A}"], gap=0.3)
        self.nar("For each sample at fixed volume, the change in entropy is the energy change over T, minus mu over T times the particle change. Whatever A gains, B loses, because the total is conserved. Add the two entropy changes. The second law says this total cannot be negative. Multiply through by T A times T B, which is positive. Because B is hotter, the coefficient of d E A is positive. Dividing by a positive d N A keeps the direction of the inequality, giving the bound. Dividing by a negative d N A reverses it. So the same expression is then a maximum on the energy carried per particle, not a minimum.",
                 [FadeIn(h), FadeIn(bx), FadeIn(eq[0])],
                 [FadeIn(fl), FadeIn(eq[1])],
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 still(),
                 [FadeIn(eq[4]), box(eq[4])],
                 [FadeIn(eq[5]), ApplyMethod(fl[0].rotate, PI)],
                 [box(eq[5], BC)])

    def sc15c_s(self):
        h = head(15, "Sanity check")
        bx, fl = self.boxes15()
        eq = col([r"\text{reversible limit: }dS_{\rm tot}=0",
                  r"\mu_A=\mu_B=\mu:",
                  r"\frac{\mu T_B-\mu T_A}{T_B-T_A}=\mu",
                  r"dE_A/dN_A\ge\mu",
                  ("Takeaway: the second law bounds the energy that particles can carry.", GF)], gap=0.55)
        self.nar("The equality holds only for a reversible transfer, where the total entropy does not change. As a check, suppose the two chemical potentials are equal. Then the bound reduces to mu itself. So each particle entering the cold side must bring at least an energy mu with it. The second law alone fixes how much energy a particle stream carries at the very least.",
                 [FadeIn(h), FadeIn(bx), FadeIn(fl), FadeIn(eq[0])],
                 [FadeIn(eq[1]), FadeIn(eq[2])],
                 [FadeIn(eq[3]), box(eq[3])],
                 still(),
                 FadeIn(eq[4]))

    # ================================================================ Q16
    def sc16a_s(self):
        h = head(16, "What extensivity alone implies")
        b1 = Square(side_length=1.6, color=EC).set_fill(EC, 0.25).move_to(P2(-5.0, 0.2))
        b2 = VGroup(*[Square(side_length=1.6, color=EC).set_fill(EC, 0.25).move_to(P2(-3.0 + 1.6 * i, 0.2)) for i in range(2)])
        l1 = E(r"N,V,E\to S", (-5.0, -1.2), 30, WHITE, 2.6)
        l2 = E(r"2N,2V,2E\to 2S", (-2.2, -1.2), 30, GLD, 3.4)
        st = col([r"S(\lambda N,\lambda V,\lambda E)=\lambda\,S(N,V,E)",
                  r"\text{show }N\frac{\partial S}{\partial N}+V\frac{\partial S}{\partial V}+E\frac{\partial S}{\partial E}=S",
                  r"\text{deduce }\mu N=E+PV-TS",
                  ("Then derive the Gibbs-Duhem relation.", GLD)], gap=0.7)
        self.nar("Entropy is extensive. Double the particle number, volume and energy of a system, and the entropy doubles. In general, scaling all three by a factor lambda scales S by lambda. Using only this property we must prove this identity between S and its derivatives. From it follows a relation for the chemical potential, and then the Gibbs Duhem relation, which ties changes of temperature, pressure and chemical potential.",
                 [FadeIn(h), FadeIn(b1), FadeIn(l1)],
                 [FadeIn(b2), FadeIn(l2)],
                 FadeIn(st[0]),
                 FadeIn(st[1]),
                 [FadeIn(st[2]), FadeIn(st[3])])

    def sc16b_s(self):
        h = head(16, "Differentiate with respect to the scale")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 2.2), (0, 2.2), r"\lambda", "S(\\lambda)/S", xt=(1, 2), yt=(1, 2))
        ln = ax.curve(lambda x: x, GLD)
        d = Dot(ax.pt(1, 1), color=BC, radius=0.1)
        dl = E(r"\text{slope at }\lambda=1\ \text{is }S", (-3.4, -2.9), 30, BC, 5)
        eq = col([r"\left.\frac{d}{d\lambda}S(\lambda N,\lambda V,\lambda E)\right|_{\lambda=1}=S",
                  r"N\,\partial_NS+V\,\partial_VS+E\,\partial_ES=S",
                  r"dS=\frac{dE}{T}+\frac{P}{T}\,dV-\frac{\mu}{T}\,dN",
                  r"\frac{E}{T}+\frac{PV}{T}-\frac{\mu N}{T}=S",
                  r"\mu N=E+PV-TS\equiv G"], gap=0.45)
        self.nar("Differentiate the scaling rule with respect to lambda, then set lambda equal to one. The right side gives S. The left side uses the chain rule, giving each argument times its partial derivative. The picture shows that S against lambda is a straight line through the origin. Now identify the derivatives from the first law of thermodynamics. Energy gives one over T, volume gives P over T, and particle number gives minus mu over T. Substituting, the identity becomes this. Multiplying by T and rearranging, mu N equals E plus P V minus T S, which is the Gibbs free energy G.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 [Create(ax.g), Create(ln), FadeIn(d), FadeIn(dl)],
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])])

    def sc16c_s(self):
        h = head(16, "Gibbs-Duhem")
        a = pill("T", BC, 1.4, 0.8).move_to(P2(-5.4, 0.4))
        b = pill("P", EC, 1.4, 0.8).move_to(P2(-3.6, 0.4))
        c = pill("mu", GF, 1.4, 0.8).move_to(P2(-1.8, 0.4))
        lk = N("only two of the three can be chosen freely", (-3.6, -1.0), GLD, 22, 6)
        eq = col([r"G=\mu N\ \Rightarrow\ dG=\mu\,dN+N\,d\mu",
                  r"dG=-S\,dT+V\,dP+\mu\,dN",
                  r"N\,d\mu=-S\,dT+V\,dP",
                  r"\text{check, ideal gas at fixed }T:\ N\,d\mu=V\,dP=NkT\,dP/P",
                  ("Takeaway: extensivity ties the intensive variables together.", GF)], gap=0.55)
        self.nar("Take the differential of G equals mu N. Compare it with the usual differential of the Gibbs free energy. The terms in mu d N cancel, leaving the Gibbs Duhem relation. As a check, hold the temperature of an ideal gas fixed. Then the relation gives d mu equals k T d P over P, so mu grows with the logarithm of pressure, as it should. Temperature, pressure and chemical potential cannot all be chosen independently.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), box(eq[2])],
                 [FadeIn(eq[3])],
                 still(),
                 [FadeIn(a), FadeIn(b), FadeIn(c), FadeIn(lk), FadeIn(eq[4])])

    # ================================================================ Q17
    def octant(self, R, center=(-5.8, -2.6), s=0.36):
        g = VGroup()
        for i in range(1, 13):
            for j in range(1, 13):
                inside = i * i + j * j <= R * R
                g.add(Dot(P2(center[0] + s * i, center[1] + s * j), radius=0.05 if inside else 0.035, color=GLD if inside else GREY_D))
        arc = Arc(radius=s * R, start_angle=0, angle=PI / 2, color=BC, stroke_width=4).shift(P2(*center))
        return g, arc

    def sc17a_s(self):
        h = head(17, "A gas of relativistic standing waves")
        g, arc = self.octant(9)
        cap = N("allowed (n_x, n_y), one slice", (-3.8, -3.2), GREY_B, 20, 5)
        st = col([r"\varepsilon=\frac{hc}{2L}\sqrt{n_x^2+n_y^2+n_z^2},\quad n_i=1,2,\dots",
                  ("N particles in a cube of side L, with total energy E.", WHITE),
                  ("Find how the number of states depends on V and E.", GLD),
                  ("Obtain E(T), PV, the ratio of heat capacities and the adiabatic law.", GLD),
                  r"h:\ \text{Planck's constant},\ c:\ \text{speed of light}"], gap=0.6)
        self.nar("Here each particle in a cube of side L has an energy proportional to the length of a vector of positive integers. h is Planck's constant and c the speed of light. Each particle is then a standing wave with three quantum numbers. The total energy of N particles is E. We count states for large quantum numbers, and then derive the thermodynamics.",
                 [FadeIn(h), FadeIn(st[0])],
                 [FadeIn(st[4])],
                 [FadeIn(g), Create(arc), FadeIn(cap)],
                 FadeIn(st[1]),
                 [FadeIn(st[2]), FadeIn(st[3])])

    def sc17b_s(self):
        h = head(17, "Scaling the count")
        g, arc = self.octant(5)
        g2, arc2 = self.octant(10)
        cap = N("doubling the radius: about 8 times more points in three dimensions", (-3.8, -3.2), GREY_B, 20, 6)
        eq = col([r"\sum_{i=1}^{N}|\mathbf{n}_i|=\frac{2LE}{hc}\propto\frac{EV^{1/3}}{hc}",
                  r"\Omega(N,V,E)=F(N,\;EV^{1/3}/hc)",
                  r"\text{points per particle}\propto|\mathbf{n}|^3",
                  r"\Omega\approx C_N\left(\frac{VE^3}{h^3c^3}\right)^{N}",
                  r"S=k\ln\Omega=Nk\ln\!\left(VE^3\right)+\text{const}(N)"], gap=0.55)
        self.nar("The energy condition involves L and E only through one combination. Add the lengths of all N integer vectors, and it must equal two L E over h c. L is the cube root of V, so V and E enter only as E times V to the one third. For large numbers, count lattice points by volume in the space of integers. The region grows as the cube of its radius for each particle. So with N particles, Omega scales as V E cubed, all raised to the power N. The factor in front depends on N only. So the entropy is N k log of V E cubed, plus something with no V or E.",
                 [FadeIn(h), FadeIn(g), Create(arc)],
                 FadeIn(eq[0]),
                 FadeIn(eq[1]),
                 still(),
                 [ReplacementTransform(g, g2), ReplacementTransform(arc, arc2), FadeIn(eq[2]), FadeIn(cap)],
                 [FadeIn(eq[3]), box(eq[3])],
                 still(),
                 FadeIn(eq[4]))

    def sc17c_s(self):
        h = head(17, "The thermodynamics")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0.5, 3), (0, 4), "V", "P", xt=(1, 2, 3), yt=(1, 2, 3))
        a1 = ax.curve(lambda v: v ** (-4 / 3), BC, a=0.355 + 0.15, n=300)
        a2 = ax.curve(lambda v: 1 / v, EC, a=0.5)
        lg = VGroup(E(r"\text{adiabat }P\propto V^{-4/3}", (-3.0, 1.6), 28, BC, 4), E(r"\text{isotherm }P\propto V^{-1}", (-3.0, 1.0), 28, EC, 4))
        eq = col([r"\frac1T=\left(\frac{\partial S}{\partial E}\right)_V=\frac{3Nk}{E}\ \Rightarrow\ E=3NkT",
                  r"P=T\left(\frac{\partial S}{\partial V}\right)_E=\frac{NkT}{V}",
                  r"PV=E/3",
                  r"C_V=3Nk,\quad C_P=C_V+Nk=4Nk,\quad\gamma=\tfrac43",
                  r"S\ \text{fixed}:\ VE^3=\text{const}\Rightarrow VT^3=\text{const}",
                  r"PV^{4/3}=\text{const}"], gap=0.34)
        self.nar("The temperature comes from the energy derivative of the entropy, giving E equals three N k T. That is twice the energy of an ordinary monatomic gas. The pressure is T times the volume derivative, giving the familiar ideal gas law. So P V is one third of the energy. C V is three N k. C P adds N k because the gas is ideal, so their ratio gamma is four thirds. On an adiabat, entropy is fixed, so V E cubed is constant, or V T cubed. Then P V to the four thirds is constant. It is steeper than the isotherm, but gentler than the five thirds of a non relativistic gas.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 still(),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])],
                 [Create(ax.g), Create(a1), Create(a2), FadeIn(lg)])

    # ================================================================ Q18
    def vessel(self, same=False):
        r = Rectangle(width=5.2, height=2.6, color=GREY_B).move_to(P2(-3.8, 0.3))
        wall = Line(P2(-4.4, -1.0), P2(-4.4, 1.6), color=WHITE, stroke_width=5)
        rng = np.random.RandomState(2)
        a = VGroup(*[Dot(P2(rng.uniform(-6.3, -4.55), rng.uniform(-0.9, 1.5)), radius=0.06, color=EC) for _ in range(22)])
        b = VGroup(*[Dot(P2(rng.uniform(-4.25, -1.3), rng.uniform(-0.9, 1.5)), radius=0.06, color=EC if same else BC) for _ in range(24)])
        return r, wall, a, b

    def sc18a_s(self):
        h = head(18, "The entropy of mixing")
        r, wall, a, b = self.vessel()
        l1 = E(r"N_1,V_1", (-5.4, -1.45), 30, EC, 2)
        l2 = E(r"N_2,V_2", (-2.8, -1.45), 30, BC, 2)
        st = col([r"\text{same temperature; remove the partition}",
                  r"(\Delta S)_{\rm d}:\ \text{different gases},\ (\Delta S)_{\rm i}:\ \text{identical}",
                  r"\text{(a) }(\Delta S)_{\rm i}\ge0,\ \text{equal iff }N_1/V_1=N_2/V_2",
                  r"\text{(b) }(\Delta S)_{\rm d}-(\Delta S)_{\rm i}\le(N_1+N_2)k\ln2",
                  ("Equality only for equal particle numbers (N1 + N2 fixed).", GLD)], gap=0.65)
        self.nar("Two ideal gases at one temperature are separated by a partition. Then it is removed. We compare two cases. The gases may be of different kinds, or they may be identical. Delta S is the entropy change in each case. We must show that the identical case never decreases the entropy, and vanishes only when the two densities were already equal. We must also bound how much more the different case gains.",
                 [FadeIn(h), Create(r), Create(wall), FadeIn(a), FadeIn(b), FadeIn(l1), FadeIn(l2), FadeIn(st[0])],
                 [FadeOut(wall)],
                 still(),
                 FadeIn(st[1]),
                 still(),
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(st[4])])

    def sc18b_s(self):
        h = head(18, "(a) Identical gases: concavity of the logarithm")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 4), (-2, 1.6), "v", "", xt=(1, 2, 3))
        cu = ax.curve(lambda v: np.log(max(v, 0.135)), GLD, a=0.135, n=300)
        v1, v2 = 0.4, 3.2
        ch = Line(ax.pt(v1, np.log(v1)), ax.pt(v2, np.log(v2)), color=EC, stroke_width=4)
        m = 0.5 * (v1 + v2)
        d1 = Dot(ax.pt(m, np.log(m)), color=GF, radius=0.09)
        d2 = Dot(ax.pt(m, 0.5 * (np.log(v1) + np.log(v2))), color=EC, radius=0.09)
        gap = Line(d2.get_center(), d1.get_center(), color=BC, stroke_width=6)
        cap = N("log of the average lies above the average of the logs", (-3.7, -3.25), GREY_B, 20, 6)
        eq = col([r"S=Nk\left[\ln(V/N)+\text{function of }T\right]",
                  r"(\Delta S)_{\rm i}=k\!\left[N\ln\frac VN-N_1\ln\frac{V_1}{N_1}-N_2\ln\frac{V_2}{N_2}\right]",
                  r"v_j=V_j/N_j,\quad\sum_j\frac{N_j}{N}v_j=\frac VN",
                  r"\sum_j\frac{N_j}{N}\ln v_j\le\ln\frac{V}{N}",
                  r"(\Delta S)_{\rm i}\ge0,\ \text{equal iff }v_1=v_2"], gap=0.5)
        self.nar("For identical particles the ideal gas entropy is N k times the log of volume per particle, plus a temperature term. The temperature does not change, so only the volume terms matter. N and V are the totals after mixing. Let v be the volume per particle on each side. The average of v, weighted by particle numbers, is the final volume per particle. The logarithm is concave: it curves downward. So the weighted average of the logs can never exceed the log of the average. The red gap in the picture is the entropy gained per particle, in units of k. It closes only when the two volumes per particle are equal, meaning equal densities.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 still(),
                 [Create(ax.g), Create(cu), FadeIn(cap), FadeIn(eq[3])],
                 [Create(ch), FadeIn(d1), FadeIn(d2), Create(gap)],
                 still(),
                 [FadeIn(eq[4]), box(eq[4])])

    def sc18c_s(self):
        h = head(18, "(b) The extra from being different")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 1), (0, 0.85), r"N_1/N", "", xt=(0.5, 1))
        c = ax.curve(lambda x: -(x * np.log(x) + (1 - x) * np.log(1 - x)) if 0 < x < 1 else 0, GLD, n=300)
        ln2 = DashedLine(ax.pt(0, np.log(2)), ax.pt(1, np.log(2)), color=BC)
        lt = E(r"\ln 2", (-2.0, 1.6), 30, BC, 2)
        eq = col([r"(\Delta S)_{\rm d}=N_1k\ln\frac{V}{V_1}+N_2k\ln\frac{V}{V_2}",
                  r"(\Delta S)_{\rm d}-(\Delta S)_{\rm i}=-Nk\left[x\ln x+(1-x)\ln(1-x)\right]",
                  r"x=N_1/N",
                  r"\text{max at }x=\tfrac12:\ Nk\ln2",
                  ("Note: with exact factorials the difference is k ln C(N, N1), strictly below N k ln 2.", GREY_B),
                  ("Takeaway: identical particles gain only from density differences.", GF)], gap=0.38)
        self.nar("For different gases, each species expands from its own volume into the whole volume V. Subtract the identical case. All the volumes cancel, leaving only the particle fractions. This is N k times a mixing function of x, the fraction of type one. It is symmetric, and largest at one half, where it equals log two. So the difference is at most N k log two, with equality for equal numbers. That is true in the Stirling approximation. With exact factorials the difference is k log of a binomial coefficient, slightly below the bound even at one half. Identical gases gain entropy only from unequal densities.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [Create(ax.g), Create(c)],
                 [FadeIn(eq[3]), Create(ln2), FadeIn(lt), box(eq[3])],
                 still(),
                 still(),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]))

    # ================================================================ Q19
    def sc19a_s(self):
        h = head(19, "Mixing gases at different temperatures")
        r, wall, a, b = self.vessel()
        a.set_color(EC)
        l1 = E(r"N_1,V_1,T_1", (-5.4, -1.45), 30, EC, 2.2)
        l2 = E(r"N_2,V_2,T_2", (-2.8, -1.45), 30, BC, 2.2)
        st = col([r"\text{remove the partition; no heat leaves}",
                  r"E\ \text{conserved}\ \Rightarrow\ \text{final }T_f",
                  ("Find the total entropy change.", GLD),
                  ("Does the temperature part depend on whether the gases are identical?", GLD)], gap=0.7)
        self.nar("The same two gases now start at different temperatures, T one and T two. The partition is removed, and no heat leaves the box. So the total energy fixes the final temperature. We want the total entropy change, and in particular whether the part caused by the temperature difference cares if the gases are identical.",
                 [FadeIn(h), Create(r), Create(wall), FadeIn(a), FadeIn(b), FadeIn(l1), FadeIn(l2)],
                 [FadeOut(wall), FadeIn(st[0])],
                 FadeIn(st[1]),
                 [FadeIn(st[2]), FadeIn(st[3])])

    def sc19b_s(self):
        h = head(19, "Split the entropy in two")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 3), (0, 3), "T_2/T_1", "", xt=(1, 2, 3), yt=(1, 2, 3))
        c = ax.curve(lambda t: 1.5 * (2 * np.log((1 + t) / 2) - np.log(max(t, 1e-3))), GLD, a=0.05, n=300)
        z = Dot(ax.pt(1, 0), color=BC, radius=0.1)
        cap = N("temperature part, in units of k, per pair of atoms (N1 = N2)", (-3.7, -3.25), GREY_B, 20, 6)
        eq = col([r"S=Nk\left[\ln(V/N)+\tfrac32\ln T+\text{const}\right]",
                  r"\tfrac32k(N_1+N_2)T_f=\tfrac32k(N_1T_1+N_2T_2)",
                  r"T_f=\frac{N_1T_1+N_2T_2}{N_1+N_2}",
                  r"\Delta S=\tfrac32k\left[N_1\ln\frac{T_f}{T_1}+N_2\ln\frac{T_f}{T_2}\right]",
                  r"\quad+\,(\Delta S)_{\rm d}\ \text{or}\ (\Delta S)_{\rm i}",
                  ("The temperature part is at least zero, zero only if T1 = T2, and is the same for both cases.", GF)], gap=0.34)
        self.nar("An ideal gas entropy splits into a volume part and a temperature part, three halves log T per atom times k. Energy conservation makes the final temperature the weighted average of the two starting ones. Each gas changes temperature from its own value to T f. That gives the first bracket. The volume part is the mixing entropy from the previous question. Concavity of the logarithm again shows the temperature part is never negative. The curve shows it: it touches zero only when the temperatures were equal. It does not depend on whether the gases are identical. It comes from the momenta, while the labels of particles matter only in the position part.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[3])],
                 still(),
                 [Create(ax.g), Create(c), FadeIn(z), FadeIn(cap)],
                 FadeIn(eq[5]),
                 still())

    # ================================================================ Q20
    def spheres(self, n=18, r=0.24, seed=4):
        rng = np.random.RandomState(seed)
        pts = []
        while len(pts) < n:
            p = np.array([rng.uniform(-6.0, -1.6), rng.uniform(-1.5, 1.7)])
            if all(np.linalg.norm(p - q) > 2 * r + 0.08 for q in pts):
                pts.append(p)
        return VGroup(Rectangle(width=5.0, height=3.8, color=GREY_B).move_to(P2(-3.8, 0.1))), VGroup(*[Circle(radius=r, color=EC, stroke_width=3).set_fill(EC, 0.35).move_to(P2(*p)) for p in pts])

    def sc20a_s(self):
        h = head(20, "Hard spheres")
        bx, sp = self.spheres()
        st = col([r"N\ \text{spheres, each excluding a volume }\omega,\quad V\gg N\omega",
                  r"\prod_{a=1}^{N}(V-a\omega)\approx(V-N\omega/2)^N",
                  ("(a) Find S(E, V, N), including 1/N!.", GLD),
                  ("(b) Equation of state; show the compressibility is positive.", GLD),
                  ("(c) What goes wrong without the 1/N!?", GLD)], gap=0.65)
        self.nar("Now the particles have size. Each of N hard spheres keeps the centres of others out of a volume omega. The box is large compared with the total excluded volume. We are allowed to approximate the product of available volumes as shown. We want the entropy, then the equation of state and the compressibility. Finally we ask why the factor one over N factorial matters.",
                 [FadeIn(h), Create(bx), FadeIn(sp)],
                 [FadeIn(st[0])],
                 still(),
                 FadeIn(st[1]),
                 [FadeIn(st[2]), FadeIn(st[3])],
                 FadeIn(st[4]))

    def sc20b_s(self):
        h = head(20, "(a) Counting positions and momenta")
        bx, sp = self.spheres()
        halo = VGroup(*[Circle(radius=0.48, color=BC, stroke_width=2).move_to(s.get_center()) for s in sp[:6]])
        eq = col([r"\Omega=\frac{1}{N!\,h^{3N}}\times(\text{positions})\times(\text{momenta})",
                  r"\text{positions: }V(V-\omega)\cdots\approx(V-N\omega/2)^N",
                  r"\text{momenta: }\textstyle\sum p^2=2mE,\ \text{a sphere in }3N\ \text{dimensions}",
                  r"S=Nk\left[\ln\frac{V-N\omega/2}{N}+\tfrac32\ln\frac{4\pi mE}{3Nh^2}+\tfrac52\right]"], gap=0.6)
        self.nar("The count of microstates is a phase space volume. Divide it by h to the three N, and by N factorial for identical particles. Place the spheres one at a time. Each new one has the whole volume, minus what the earlier ones exclude. That product becomes V minus N omega over two, to the power N. The momenta lie on a sphere of radius root two m E in three N dimensions, exactly as for point particles. Its volume grows as E to the three N over two. Taking the logarithm with Stirling's formula gives the Sackur Tetrode entropy, with a reduced volume.",
                 [FadeIn(h), Create(bx), FadeIn(sp), FadeIn(eq[0])],
                 still(),
                 [Create(halo)],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3]), box(eq[3])])

    def sc20c_s(self):
        h = head(20, "(b), (c) Pressure, compressibility, extensivity")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 5), (0, 4), "V", "P", xt=(1, 2, 3, 4), yt=(1, 2, 3))
        ideal = ax.curve(lambda v: 1 / max(v, 0.25), EC, a=0.26, n=300)
        hard = ax.curve(lambda v: 1 / max(v - 0.5, 0.25), GLD, a=0.76, n=300)
        wall = DashedLine(ax.pt(0.5, 0), ax.pt(0.5, 4), color=BC)
        lg = VGroup(E(r"\text{ideal}", (-3.5, 1.6), 28, EC, 3), E(r"\text{hard spheres, }N\omega=1", (-2.8, 1.0), 28, GLD, 4))
        eq = col([r"\frac PT=\left(\frac{\partial S}{\partial V}\right)\ \Rightarrow\ P\,(V-N\omega/2)=NkT",
                  r"E=\tfrac32NkT",
                  r"\kappa_T=-\frac1V\left(\frac{\partial V}{\partial P}\right)_T=\frac{NkT}{P^2V}>0",
                  r"\text{without }1/N!:\ \ln(V-N\omega/2)\ \text{replaces}\ \ln\frac{V-N\omega/2}{N}",
                  r"S(2E,2V,2N)-2S(E,V,N)=2Nk\ln2\neq0",
                  ("Takeaway: excluded volume raises pressure; 1/N! keeps S extensive.", GF)], gap=0.34)
        self.nar("The pressure follows from the volume derivative of the entropy. The ideal gas law holds with the volume reduced by half the total excluded volume. The energy is the same as for point particles. The compressibility is how much the volume shrinks under pressure, and it comes out positive. In the plot the hard sphere curve sits above the ideal one and rises steeply near the excluded volume. Now remove the one over N factorial. The log then lacks the division by N. Double energy, volume and number together, and the entropy gains an extra two N k log two. So it would no longer be extensive.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), box(eq[2])],
                 [Create(ax.g), Create(ideal), Create(hard), Create(wall), FadeIn(lg)],
                 FadeIn(eq[3]),
                 still(),
                 [FadeIn(eq[4]), box(eq[4])],
                 FadeIn(eq[5]))

    # ================================================================ Q21
    def sphere_pic(self):
        c = P2(-3.9, -0.4)
        s = Circle(radius=2.1, color=GREY_B, stroke_width=2).move_to(c)
        eqr = Ellipse(width=4.2, height=1.1, color=GREY_D).move_to(c)
        tip = c + P2(1.3, 1.25)
        r = arr(c, tip, GLD, 5, 0.2)
        ax = VGroup(arr(c, c + UP * 2.6, GREY_B, 2.5, 0.15))
        th = Arc(radius=0.7, start_angle=PI / 4, angle=PI / 4, color=EC, stroke_width=4, arc_center=c)
        lr = E("r", (-2.95, 0.5), 30, GLD, 1)
        lt = E(r"\theta", (-3.55, 0.55), 30, EC, 1)
        return VGroup(s, eqr, ax, r, th, lr, lt, Dot(tip, radius=0.1, color=BC))

    def sc21a_s(self):
        h = head(21, "Phase space in spherical coordinates")
        pic = self.sphere_pic()
        st = col([r"d^3x\,d^3p=dr\,d\theta\,d\phi\,dp_r\,dp_\theta\,dp_\phi",
                  ("(a) Show this for one particle.", GLD),
                  ("The factor sin(theta) of ordinary spherical volume is missing.", WHITE),
                  ("(b) After integrating over the two angular momenta, show it comes back.", GLD),
                  r"p_r,\,p_\theta,\,p_\phi:\ \text{momenta conjugate to }r,\theta,\phi"], gap=0.6)
        self.nar("A particle in three dimensions can be described by Cartesian position and momentum, or by spherical coordinates and their conjugate momenta. A momentum conjugate to a coordinate is the derivative of the Lagrangian with respect to that coordinate's rate. We must show the phase space volume element has no extra factor at all. Yet ordinary volume in spherical coordinates carries sine theta. We then show where it hides.",
                 [FadeIn(h), FadeIn(pic), FadeIn(st[0])],
                 [FadeIn(st[4])],
                 [FadeIn(st[1])],
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc21b_s(self):
        h = head(21, "(a) The two Jacobians cancel")
        pic = self.sphere_pic()
        eq = col([r"p_r=m\dot r,\quad p_\theta=mr^2\dot\theta,\quad p_\phi=mr^2\sin^2\!\theta\,\dot\phi",
                  r"p_{q_i}=\sum_j\frac{\partial x_j}{\partial q_i}\,p_j\quad(\text{point transformation})",
                  r"d^3x=J\,dr\,d\theta\,d\phi,\quad J=r^2\sin\theta",
                  r"d^3p=\frac1J\,dp_r\,dp_\theta\,dp_\phi\quad(\text{fixed position})",
                  r"d^3x\,d^3p=J\cdot\frac1J\;d^3q\,d^3p_q",
                  r"=dr\,d\theta\,d\phi\,dp_r\,dp_\theta\,dp_\phi"], gap=0.38)
        self.nar("The momenta are these. They come from writing the kinetic energy in the new coordinates. Each new momentum is a combination of the Cartesian momenta, weighted by derivatives of x with respect to the coordinate. The position volume picks up the Jacobian J, which is r squared sine theta. At a fixed position the momenta transform with the inverse of that matrix transposed, so their volume carries one over J. The momenta also depend on position, but that only adds a block below the diagonal, which does not change a triangular determinant. So the two factors cancel exactly. The phase space volume element is the plain product.",
                 [FadeIn(h), FadeIn(pic), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 still(),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])])

    def sc21c_s(self):
        h = head(21, "(b) The solid angle returns")
        ax = axes2(-3.8, -0.3, 2.6, 2.5, r"p_\theta", r"p_\phi")
        el = lambda s: Ellipse(width=3.6, height=3.6 * s, color=GLD, stroke_width=5).set_fill(GLD, 0.2).move_to(P2(-3.8, -0.3))
        e1 = el(1.0)
        e2 = el(0.5)
        l1 = E(r"\theta=90^\circ", (-5.5, 2.3), 28, GLD, 3)
        l2 = E(r"\theta=30^\circ", (-5.5, 2.3), 28, GLD, 3)
        eq = col([r"K=\frac{1}{2m}\left[p_r^2+\frac{p_\theta^2}{r^2}+\frac{p_\phi^2}{r^2\sin^2\theta}\right]",
                  r"p_\theta=r\,u,\qquad p_\phi=r\sin\theta\,w",
                  r"dp_\theta\,dp_\phi=r^2\sin\theta\;du\,dw",
                  r"K=(p_r^2+u^2+w^2)/2m",
                  r"\int f(K)\,dp_r\,dp_\theta\,dp_\phi=r^2\sin\theta\times(\text{no angles})",
                  ("Takeaway: equal solid angles carry equal weight.", GF)], gap=0.34)
        self.nar("The kinetic energy has this form. At fixed angle, the allowed angular momenta for a given energy fill an ellipse. Its second axis shrinks with sine theta. Near the pole the ellipse is thin, at the equator it is round. Rescale the momenta by r and by r sine theta. The area element gains exactly r squared sine theta. In the new variables the energy no longer knows the angle. So integrating any function of the kinetic energy returns sine theta times a factor independent of direction. Every solid angle then has the same weight, as isotropy demands.",
                 [FadeIn(h), FadeIn(eq[0])],
                 [FadeIn(ax), FadeIn(e1), FadeIn(l1)],
                 [ReplacementTransform(e1, e2), ReplacementTransform(l1, l2)],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])],
                 FadeIn(eq[5]))

    # ================================================================ Q22
    def portrait(self):
        ax = Ax(-6.4, -2.7, 5.4, 4.8, (-4.2, 4.2), (-3.2, 3.2), r"\theta", r"p_\theta")
        base = VGroup(Line(ax.pt(-4.2, 0), ax.pt(4.2, 0), color=GREY_B, stroke_width=2), Line(ax.pt(0, -3.2), ax.pt(0, 3.2), color=GREY_B, stroke_width=2),
                      E(r"\theta", (-0.75, -0.3), 30, GREY_B, 1), E(r"p_\theta", (-3.2, 2.45), 30, GREY_B, 1),
                      E(r"-\pi", tuple(ax.pt(-PI, 0)[:2] + [0, -0.35]), 26, GREY_B, 1), E(r"\pi", tuple(ax.pt(PI, 0)[:2] + [0, -0.35]), 26, GREY_B, 1))

        def closed(E_):
            th0 = np.arccos(1 - E_)
            ts = np.linspace(-th0, th0, 200)
            up = [ax.pt(t, np.sqrt(max(2 * (E_ - (1 - np.cos(t))), 0))) for t in ts]
            dn = [ax.pt(t, -np.sqrt(max(2 * (E_ - (1 - np.cos(t))), 0))) for t in ts[::-1]]
            return path(up + dn, EC, 3)

        def open_(E_, s):
            ts = np.linspace(-4.2, 4.2, 200)
            return path([ax.pt(t, s * np.sqrt(2 * (E_ - (1 - np.cos(t))))) for t in ts], GF, 3)

        osc = VGroup(*[closed(e) for e in (0.25, 0.8, 1.5)])
        rot = VGroup(*[open_(e, s) for e in (2.6, 3.7) for s in (1, -1)])
        sep = VGroup(*[path([ax.pt(t, s * 2 * np.cos(t / 2)) for t in np.linspace(-PI, PI, 200)], BC, 5) for s in (1, -1)])
        return ax, base, osc, rot, sep, closed

    def sc22a_s(self):
        h = head(22, "The pendulum in phase space")
        pivot = Dot(P2(-4.0, 1.6), color=WHITE, radius=0.1)
        rod = Line(P2(-4.0, 1.6), P2(-4.0 + 2.6 * np.sin(0.7), 1.6 - 2.6 * np.cos(0.7)), color=GREY_B, stroke_width=5)
        bob = Dot(rod.get_end(), color=GLD, radius=0.25)
        vert = DashedLine(P2(-4.0, 1.6), P2(-4.0, -1.4), color=GREY_D)
        lt = E(r"\theta", (-3.7, 0.5), 30, EC, 1)
        lm = E(r"m,\ l", (-1.45, -0.4), 30, GLD, 1.5)
        st = col([r"H=\frac{p_\theta^2}{2ml^2}+mgl(1-\cos\theta)",
                  ("Draw the trajectories: oscillation, rotation and the separatrix.", GLD),
                  r"\text{show }dA/dE=\tau\quad(A:\ \text{enclosed area},\ \tau:\ \text{period})",
                  r"\text{show }A=E\tau\ \text{only for small amplitude}",
                  r"\text{find the area inside the separatrix}"], gap=0.65)
        self.nar("A pendulum has mass m on a rod of length l in gravity g. Its energy H is kinetic plus potential, written with the angle and its momentum. In the plane of angle and momentum, each energy traces a curve. We draw these curves. Then we show the rate of change of the enclosed area with energy is the period. We test the simple formula area equals energy times period, and compute the area inside the boundary curve.",
                 [FadeIn(h), Create(vert), Create(rod), FadeIn(pivot), FadeIn(bob), FadeIn(lt), FadeIn(lm)],
                 [FadeIn(st[0])],
                 still(),
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(st[4])])

    def sc22b_s(self):
        h = head(22, "Three kinds of motion")
        ax, base, osc, rot, sep, closed = self.portrait()
        eq = col([r"p_\theta=\pm\sqrt{2ml^2\,[E-mgl(1-\cos\theta)]}",
                  r"E<2mgl:\ \text{closed loops (swinging)}",
                  r"E>2mgl:\ \text{open curves (going over the top)}",
                  r"E=2mgl:\ p_\theta=\pm2ml\sqrt{gl}\cos(\theta/2)",
                  ("The separatrix passes through the unstable top, theta = plus or minus pi.", BC),
                  ("Plotted with m = l = g = 1.", GREY_B)], gap=0.45)
        self.nar("Solve the energy for the momentum. For energy below twice m g l, the momentum vanishes at a turning angle, so the curves close. These are ordinary swings. Above twice m g l, the momentum never vanishes, and the pendulum rotates over the top. Exactly at twice m g l lies the boundary curve, the separatrix. It reaches the upside down position with zero momentum. The motion near it takes a very long time.",
                 [FadeIn(h), Create(base), FadeIn(eq[0])],
                 [Create(osc), FadeIn(eq[1])],
                 still(),
                 [Create(rot), FadeIn(eq[2])],
                 [Create(sep), FadeIn(eq[3])],
                 [FadeIn(eq[4])],
                 FadeIn(eq[5]))

    def sc22c_s(self):
        h = head(22, "Area, period and the separatrix")
        ax, base, osc, rot, sep, closed = self.portrait()
        c1 = closed(0.8).set_stroke(GLD, 5)
        c2 = closed(1.05).set_stroke(GLD, 5)
        shell = VGroup(c1.copy().set_fill(GLD, 0.25))
        eq = col([r"A(E)=\oint p_\theta\,d\theta",
                  r"\frac{dA}{dE}=\oint\frac{\partial p_\theta}{\partial E}\,d\theta=\oint\frac{d\theta}{\dot\theta}=\tau",
                  r"A=E\tau\iff\tau\ \text{independent of }E",
                  r"A/E\tau=0.999\ (E=0.1),\quad 0.914\ (E=mgl)",
                  r"A_{\rm sep}=2\int_{-\pi}^{\pi}2ml\sqrt{gl}\cos\frac\theta2\,d\theta=16\,m\sqrt{gl^3}",
                  ("Takeaway: the area grows at a rate equal to the period.", GF)], gap=0.34)
        self.nar("The area inside a closed curve is the integral of momentum around the loop. Raise the energy a little. Differentiate under the integral: the change of momentum with energy is one over the angular velocity. That is because velocity is the derivative of H with respect to momentum. Integrating d theta over angular velocity around the loop gives the time for one cycle, the period. A simple area equals E tau would need a period independent of energy. That is true only for small swings. Numerically the ratio is nearly one at small energy and nought point nine one four at energy m g l. Inside the separatrix, integrate the two branches to get sixteen m root g l cubed. The period there diverges, while the area stays finite.",
                 [FadeIn(h), FadeIn(base), Create(c1), FadeIn(eq[0])],
                 [Create(c2)],
                 FadeIn(eq[1]),
                 still(),
                 [FadeIn(shell)],
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 [Create(sep), FadeIn(eq[4]), box(eq[4])],
                 FadeIn(eq[5]))

    # ================================================================ Q23
    def stream_pts(self, t, walls=None, n=900):
        ps = np.linspace(-3, 3, n)
        out = []
        for p in ps:
            q = p * t
            pp = p
            if walls:
                Q = walls
                y = (q + Q) % (4 * Q)
                if y > 2 * Q:
                    y = 4 * Q - y
                    pp = -p
                q = y - Q
            out.append((q, pp))
        return out

    def cloud23(self, t, walls=None, cx=-3.8, cy=-0.2):
        rng = np.random.RandomState(5)
        g = VGroup()
        for p in rng.normal(0, 1, 500):
            q = p * t
            pp = p
            if walls:
                y = (q + walls) % (4 * walls)
                if y > 2 * walls:
                    y = 4 * walls - y
                    pp = -p
                q = y - walls
            if abs(q) < 2.6 and abs(pp) < 3.2:
                g.add(Dot(P2(cx + q, cy + 0.75 * pp), radius=0.03, color=GLD))
        return g

    def sc23a_s(self):
        h = head(23, "Liouville's equation on a line")
        ax = axes2(-3.8, -0.2, 2.7, 2.7, "q", "p")
        d = self.cloud23(0.0)
        st = col([r"\rho(q,p,0)=\delta(q)\,f(p),\quad f:\ \text{Maxwell at temperature }T",
                  r"\frac{\partial\rho}{\partial t}+\{\rho,H\}=0\quad(\text{Liouville's equation})",
                  ("(a) Solve it for free motion.", GLD),
                  ("(b) Find the mean square q and p against time.", GLD),
                  ("(c) Add hard walls at plus and minus Q. What happens at long times?", GLD)], gap=0.6)
        self.nar("A particle of mass m moves freely on a line. At the start it is exactly at the origin, but its momentum is spread in a Maxwell distribution. rho is the density in the plane of position q and momentum p. Liouville's theorem says this density is carried along by the motion without changing its value. We solve for it, find the mean squares, and then add walls.",
                 [FadeIn(h), FadeIn(ax), FadeIn(d)],
                 [FadeIn(st[0])],
                 still(),
                 [FadeIn(st[1])],
                 [FadeIn(st[2]), FadeIn(st[3]), FadeIn(st[4])])

    def sc23b_s(self):
        h = head(23, "(a), (b) Free flight shears the line")
        ax = axes2(-3.8, -0.2, 2.7, 2.7, "q", "p")
        d0 = self.cloud23(0.0)
        d1 = self.cloud23(0.5)
        d2 = self.cloud23(1.4)
        eq = col([r"\frac{\partial\rho}{\partial t}+\frac pm\frac{\partial\rho}{\partial q}=0",
                  r"\rho(q,p,t)=\rho(q-pt/m,\,p,\,0)",
                  r"=\delta\!\left(q-\frac{pt}{m}\right)f(p)\quad\text{line }p=mq/t",
                  r"\langle p^2\rangle=mkT\quad(\text{constant})",
                  r"\langle q^2\rangle=\frac{t^2}{m^2}\langle p^2\rangle=\frac{kT\,t^2}{m}"], gap=0.6)
        self.nar("For free motion, Liouville's equation says the density moves in q with speed p over m, and p never changes. So the value at position q now was at q minus p t over m at the start. The delta function moves with it, giving a straight line. At first the points form a vertical segment. Later, fast particles run ahead, and the line tilts. The momentum spread never changes, so the mean square momentum stays m k T. The position of each particle is p t over m, so the mean square position grows as t squared.",
                 [FadeIn(h), FadeIn(ax), FadeIn(d0), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [ReplacementTransform(d0, d1)],
                 cont(ReplacementTransform(d1, d2), 3.0),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), box(eq[4])])

    def sc23c_s(self):
        h = head(23, "(c) Walls, fine stripes and coarse graining")
        ax = axes2(-3.8, -0.2, 2.7, 2.7, "q", "p")
        w = VGroup(DashedLine(P2(-5.3, -2.7), P2(-5.3, 2.2), color=BC), DashedLine(P2(-2.3, -2.7), P2(-2.3, 2.2), color=BC))
        d1 = self.cloud23(1.0, 1.5)
        d2 = self.cloud23(5.0, 1.5)
        d3 = self.cloud23(40.0, 1.5)
        cells = VGroup(*[Square(side_length=0.75, color=GREY_B, stroke_width=1.5).move_to(P2(-4.925 + 0.75 * i, -1.325 + 0.75 * j)) for i in range(4) for j in range(4)])
        eq = col([r"\text{reflect: position folds, }p\to-p",
                  r"\text{stripes spaced }\Delta p=4Qm/t\ \text{(each family)}",
                  r"t\gg Q\sqrt{m/kT}:\ \text{finer than any cell}",
                  r"\rho_{\rm coarse}\to f(p)/2Q",
                  r"-\!\int\rho\ln\rho\ \ \text{(fine) stays constant}",
                  ("Takeaway: coarse graining, not Liouville, makes entropy rise.", GF)], gap=0.45)
        self.nar("With walls at plus and minus Q, unfold the straight line and fold it back into the box, reversing momentum at each bounce. After a short time there are a few slanted segments. Later there are many. The stripes of each family are spaced in momentum by four Q m over t. So at long times they are closer than any fixed measuring cell. Average over small cells, and the density looks uniform in q, with momentum distribution f of p. But the exact density is still a set of thin lines with the same values. Its fine grained entropy never changes. Only the coarse grained entropy rises.",
                 [FadeIn(h), FadeIn(ax), Create(w), FadeIn(d1), FadeIn(eq[0])],
                 [cont(ReplacementTransform(d1, d2), 3.0)],
                 [ReplacementTransform(d2, d3)],
                 [FadeIn(eq[1])],
                 FadeIn(eq[2]),
                 [FadeIn(cells), FadeIn(eq[3]), box(eq[3])],
                 still(),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]))

    # ================================================================ Q24
    def sc24a_s(self):
        h = head(24, "Where the factor h to the N comes from")
        lv = VGroup()
        for i in range(3):
            x = -5.6 + 1.8 * i
            for k in range(6):
                lv.add(Line(P2(x - 0.6, -2.0 + 0.6 * k), P2(x + 0.6, -2.0 + 0.6 * k), color=GREY_B, stroke_width=3))
        dots = VGroup(*[Dot(P2(-5.6 + 1.8 * i, -2.0 + 0.6 * k + 0.15), radius=0.13, color=GLD) for i, k in enumerate([2, 0, 4])])
        cap = N("N oscillators share R quanta of energy", (-3.8, -2.8), GREY_B, 20, 6)
        st = col([r"N\ \text{oscillators of frequency }\omega,\ \text{total energy }E",
                  ("Count the quantum states for large E.", GLD),
                  ("Compute the classical phase space volume of the same energy shell.", GLD),
                  r"\text{show their ratio is }h^N",
                  r"\hbar=h/2\pi"], gap=0.6)
        self.nar("Take N identical one dimensional oscillators that together hold energy E. Each quantum of size h bar omega is one step on a ladder. We count the quantum states in a thin band of energy. Then we compute the volume of the matching shell in classical phase space, which has two N dimensions. The ratio tells us how much classical volume one quantum state occupies.",
                 [FadeIn(h), Create(lv), FadeIn(dots), FadeIn(cap), FadeIn(st[0])],
                 [FadeIn(st[4])],
                 FadeIn(st[1]),
                 [FadeIn(st[2])],
                 FadeIn(st[3]))

    def sc24b_s(self):
        h = head(24, "Two counts, one ratio")
        ax = axes2(-3.8, -0.3, 2.6, 2.5, "x", "p")
        o = Circle(radius=2.0, color=GLD, stroke_width=4).move_to(P2(-3.8, -0.3))
        i = Circle(radius=1.7, color=GLD, stroke_width=4).move_to(P2(-3.8, -0.3))
        sh = Annulus(inner_radius=1.7, outer_radius=2.0, color=GLD, fill_opacity=0.3, stroke_width=0).move_to(P2(-3.8, -0.3))
        eq = col([r"E=\hbar\omega(R+N/2)",
                  r"\#=\binom{R+N-1}{N-1}\approx\frac{(E/\hbar\omega)^{N-1}}{(N-1)!}",
                  r"\text{shell }\Delta:\ \frac{(E/\hbar\omega)^{N-1}\,\Delta}{(N-1)!\,\hbar\omega}",
                  r"x=m\omega q:\ \ \textstyle\sum(p^2+x^2)\le 2mE",
                  r"\text{volume}=\frac{(2\pi E/\omega)^N}{N!}",
                  r"\text{shell: }\left(\frac{2\pi}{\omega}\right)^{N}\frac{E^{N-1}\Delta}{(N-1)!}",
                  r"\frac{\text{classical}}{\text{quantum}}=(2\pi\hbar)^N=h^N"], gap=0.22, fs=28)
        self.nar("The energy is h bar omega times the number of quanta R plus the zero point N over two. The number of ways to share R quanta is a binomial coefficient. For R much larger than N it behaves like a power of E. A shell of width delta holds delta over h bar omega energy levels, each with that many states. Now classically. Rescale position by m omega, so the energy surface is a sphere in two N dimensions. The volume of that ball is this, after undoing the rescaling. Differentiating in E gives the shell volume. Divide the classical shell by the quantum count. Everything cancels except two pi h bar to the N, which is h to the N. So each quantum state occupies a phase space volume h per degree of freedom.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 [FadeIn(ax), Create(o), Create(i), FadeIn(sh)],
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 still(),
                 [FadeIn(eq[6]), box(eq[6])],
                 still())

    # ================================================================ Q25
    def sc25a_s(self):
        h = head(25, "An extreme relativistic gas")
        ax = Ax(-6.3, -2.0, 5.2, 3.7, (0, 10), (0, 0.6), "r", "r^2e^{-r}", xt=(2, 5, 8))
        c = ax.curve(lambda r: r * r * np.exp(-r), GLD)
        ar = ax.area(lambda r: r * r * np.exp(-r), 0, 10, GLD)
        al = E(r"\text{area}=2", (-3.0, 0.8), 32, GLD, 3)
        st = col([r"\varepsilon=pc,\quad N\ \text{particles in three dimensions}",
                  r"\int_0^\infty e^{-r}r^2\,dr=2",
                  ("Show that the region with sum of r_i up to R has volume (8 pi R^3)^N / (3N)!.", GLD),
                  ("Then find S(E, V, N), the thermodynamics, and compare with state counting.", GLD),
                  r"r_i=\text{magnitude of momentum of particle }i"], gap=0.65)
        self.nar("In this gas each particle's energy is its momentum times the speed of light. So the total energy limits the sum of the momentum magnitudes, not of their squares. We are given one simple integral. With it we must find the volume of the region where the sum of N magnitudes is at most R. Then we obtain the entropy and compare with the earlier standing wave result.",
                 [FadeIn(h), FadeIn(st[0])],
                 [FadeIn(st[4])],
                 [Create(ax.g), Create(c), FadeIn(ar), FadeIn(al), FadeIn(st[1])],
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc25b_s(self):
        h = head(25, "The trick: integrate the same thing two ways")
        shells = VGroup(*[Circle(radius=0.4 * k, color=EC, stroke_width=3).set_stroke(opacity=np.exp(-0.25 * k) + 0.1).move_to(P2(-3.8, -0.3)) for k in range(1, 7)])
        cap = N("integrand falls off as the sum of magnitudes grows", (-3.8, -3.2), GREY_B, 20, 6)
        eq = col([r"V_{3N}(R)=\int_{\sum r_i\le R}\prod_i d^3p_i=C_N\,R^{3N}",
                  r"I=\int\prod_i e^{-r_i}\,d^3p_i=(4\pi\cdot2)^N=(8\pi)^N",
                  r"I=\int_0^\infty e^{-R}\,dV_{3N}(R)",
                  r"=C_N\,3N\!\int_0^\infty e^{-R}R^{3N-1}dR=C_N\,(3N)!",
                  r"C_N=\frac{(8\pi)^N}{(3N)!}",
                  r"V_{3N}=\frac{(8\pi R^3)^N}{(3N)!}"], gap=0.34)
        self.nar("Let V of R be the volume of the region. Scaling all momenta by R shows it is a constant C N times R to the three N. Now integrate the product of e to the minus r i over all momentum space. First do it particle by particle. Each gives four pi times two, so the total is eight pi to the N. Then do the same integral in shells of constant total R. The integrand is e to the minus R, and the shell volume is the derivative of V. That integral is C N times three N factorial. Equating the two ways fixes C N. So the volume is eight pi R cubed to the N, over three N factorial.",
                 [FadeIn(h), Create(shells), FadeIn(cap), FadeIn(eq[0])],
                 still(),
                 [FadeIn(eq[1])],
                 still(),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 still(),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), box(eq[5])])

    def sc25c_s(self):
        h = head(25, "Entropy and thermodynamics")
        ax = Ax(-6.3, -2.2, 5.2, 3.9, (0, 3), (0, 9), r"kT", "E/N", xt=(1, 2, 3), yt=(3, 6))
        a = ax.curve(lambda t: 3 * t, GLD)
        b = ax.curve(lambda t: 1.5 * t, EC)
        lg = VGroup(E(r"pc:\ 3kT", (-4.4, 1.2), 30, GLD, 3), E(r"p^2/2m:\ \tfrac32kT", (-2.4, -1.55), 30, EC, 3.4))
        eq = col([r"R=E/c,\ \ \Omega\approx\frac{V^N\,(8\pi E^3/c^3)^N}{(3N)!\,N!\,h^{3N}}",
                  r"S=Nk\left[\ln\frac{8\pi V\,(E/3Nhc)^3}{N}+4\right]",
                  r"E=3NkT,\qquad PV=NkT=E/3",
                  r"\mu=-kT\ln\frac{8\pi V\,(kT/hc)^3}{N}",
                  r"\gamma=4/3,\quad S\propto\ln(VE^3)\ \text{as in the standing wave count}",
                  ("Takeaway: a linear spectrum doubles the energy per particle and gives gamma = 4/3.", GF)], gap=0.34)
        self.nar("Set R equal to E over c, multiply by V to the N for the positions, and divide by h to the three N and N factorial. For large N the volume up to E and the thin shell give the same entropy. Stirling's formula yields this expression. Differentiating gives E equals three N k T, and the ideal gas law. The chemical potential follows from the derivative with respect to N. The volume and energy appear as V E cubed, exactly as with the standing waves, so gamma is again four thirds. Compared with a slow gas, each particle here holds twice the energy at the same temperature.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 [FadeIn(eq[1]), box(eq[1])],
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [Create(ax.g), Create(a), Create(b), FadeIn(lg), FadeIn(eq[5])])

    # ================================================================ Q26
    def sc26a_s(self):
        h = head(26, "A rigid rotator and the degeneracy 2j+1")
        c = P2(-3.8, 0.0)
        rod = Line(c + P2(-1.6, -1.1), c + P2(1.6, 1.1), color=GREY_B, stroke_width=7)
        ends = VGroup(Dot(rod.get_start(), radius=0.28, color=EC), Dot(rod.get_end(), radius=0.28, color=EC))
        circ = CurvedArrow(c + P2(1.9, -0.2), c + P2(0.2, 1.9), angle=PI / 2.5, color=GLD, stroke_width=4)
        st = col([r"H=\frac{1}{2I}\left(p_\theta^2+\frac{p_\phi^2}{\sin^2\theta}\right)",
                  r"M^2=p_\theta^2+p_\phi^2/\sin^2\theta\quad(\text{angular momentum}^2)",
                  ("Show the phase volume with angular momentum at most M, divided by h^2, is (M/hbar)^2.", GLD),
                  r"\text{find the number of states for }M_j^2=j(j+1)\hbar^2",
                  ("Use the shell from j hbar to (j+1) hbar, and interpret.", GLD)], gap=0.6)
        self.nar("A rigid rotator is a rod that can point in any direction. I is its moment of inertia. Its energy depends only on the square of the angular momentum M. We compute the phase space volume with angular momentum at most M, measured in units of h squared, since there are two degrees of freedom. Then we count the states near the quantum value j times j plus one, h bar squared.",
                 [FadeIn(h), Create(rod), FadeIn(ends), FadeIn(st[0])],
                 [Create(circ)],
                 [FadeIn(st[1])],
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(st[4])])

    def sc26b_s(self):
        h = head(26, "Area of an ellipse, then integrate")
        ax = axes2(-3.8, -0.3, 2.6, 2.5, r"p_\theta", r"p_\phi")
        e1 = Ellipse(width=4.0, height=4.0, color=GLD, stroke_width=5).set_fill(GLD, 0.2).move_to(P2(-3.8, -0.3))
        e2 = Ellipse(width=4.0, height=1.6, color=GLD, stroke_width=5).set_fill(GLD, 0.2).move_to(P2(-3.8, -0.3))
        eq = col([r"p_\theta^2+\frac{p_\phi^2}{\sin^2\theta}\le M^2:\ \text{an ellipse}",
                  r"\text{semi axes }M\ \text{and}\ M\sin\theta",
                  r"\text{area}=\pi M^2\sin\theta",
                  r"\int_0^{2\pi}\!d\phi\int_0^{\pi}\!d\theta\;\pi M^2\sin\theta=4\pi^2M^2",
                  r"\frac{4\pi^2M^2}{h^2}=\left(\frac{M}{\hbar}\right)^2"], gap=0.6)
        self.nar("At a fixed orientation, the momenta allowed are inside an ellipse. One semi axis is M, the other is M sine theta. Its area is pi M squared sine theta. Near the equator it is nearly round, and near a pole it is thin. Now integrate over the two angles. The integral of sine theta is two and the phi integral gives two pi, so the volume is four pi squared M squared. Divide by h squared, using h equals two pi h bar. The number of states is M over h bar, squared.",
                 [FadeIn(h), FadeIn(ax), FadeIn(e1), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [ReplacementTransform(e1, e2)],
                 [FadeIn(eq[3])],
                 still(),
                 FadeIn(eq[4]),
                 box(eq[4]))

    def sc26c_s(self):
        h = head(26, "Shells give 2j+1")
        c = P2(-3.8, -0.3)
        rings = VGroup(*[Circle(radius=0.55 * k, color=GREY_B, stroke_width=2).move_to(c) for k in range(1, 6)])
        labs = VGroup(*[Text(str(2 * j + 1), font_size=22, color=GLD).move_to(c + RIGHT * (0.55 * j + 0.275)) for j in range(1, 5)])
        lab0 = Text("1", font_size=22, color=GLD).move_to(c)
        sh = Annulus(inner_radius=1.1, outer_radius=1.65, color=GLD, fill_opacity=0.35, stroke_width=0).move_to(c)
        cap = N("rings of M/hbar from j to j+1; each holds 2j+1 states", (-3.8, -3.4), GREY_B, 20, 6)
        eq = col([r"N(M)=(M/\hbar)^2",
                  r"N((j+1)\hbar)-N(j\hbar)=(j+1)^2-j^2",
                  r"g_j=2j+1",
                  r"\sqrt{j(j+1)}\approx j+\tfrac12\quad(\text{inside the shell})",
                  r"\text{check: }j=0,1,2\ \to\ 1,3,5",
                  ("Takeaway: each quantum state takes one cell h^2 of phase space.", GF)], gap=0.42)
        self.nar("The number of states up to angular momentum M grows as M squared. Take the shell between j h bar and j plus one h bar. Subtracting the two counts gives two j plus one. That is exactly the degeneracy of angular momentum j, the number of allowed projections. The quantum value root j times j plus one lies near the middle of the shell, close to j plus one half. So semiclassical counting of phase space reproduces the quantum degeneracy.",
                 [FadeIn(h), Create(rings), FadeIn(eq[0])],
                 [FadeIn(sh), FadeIn(eq[1])],
                 [FadeIn(eq[2]), box(eq[2])],
                 [FadeIn(lab0), FadeIn(labs), FadeIn(cap)],
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), FadeIn(eq[5])])

    def sc99_end(self):
        self.end_card("SMQ03", "Practice problems: the canonical ensemble", course=COURSE)
