"""SM04: the grand canonical ensemble. Flow: Pathria and Beale, chapter 4 (particle-energy reservoir, ensemble counting,
thermodynamics, examples, fluctuations, phase diagrams, Clausius-Clapeyron). Model numbers are computed, see report."""
from smhelp_I import *


class SM04(PH):
    def sc00_title(self):
        self.title_card("SM04", "The grand canonical ensemble", course=COURSE)

    def sc01_why(self):
        h = H("Letting the number of particles vary")
        whole = R(-3.8, 0.2, 5.6, 4.0, GREY_B, 0.04, 2)
        gas = cloud(-3.8, 0.2, 5.3, 3.7, 70, BLUEc, 3, 0.06)
        sub = DashedVMobject(R(-3.8, 0.2, 2.2, 1.7, GLD, 0.0, 4), num_dashes=36)
        ls = N("a small region of a gas: the system", -3.8, -2.4, GLD, 22, 6)
        mv = VGroup(V((-3.0, 0.5), (-1.7, 0.9), HOT), V((-5.4, -0.3), (-4.4, -0.2), HOT), V((-4.1, -0.4), (-4.6, -1.6), HOT))
        t1 = N("microcanonical: N, V, E fixed", 3.3, 2.2, GREY_B, 24, 6.4)
        t2 = N("canonical: N, V, T fixed, E varies", 3.3, 1.2, BLUEc, 24, 6.4)
        t3 = N("grand canonical: V, T, μ fixed, E and N vary", 3.3, 0.2, GLD, 24, 6.4)
        a1 = E(r"N\ \to\ \bar N,\qquad E\ \to\ \bar E", 3.3, -1.3, 40, 6)
        t4 = N("thermodynamic quantities are the averages", 3.3, -2.3, GRNc, 22, 6.4)
        self.nar("In the canonical ensemble the energy could vary, but the number of particles was fixed. In practice we rarely count particles directly either. Look at a small region inside a large volume of gas. Nothing stops molecules from crossing its boundary. Its particle number changes from moment to moment, and so does its energy. We went from fixed energy to fixed temperature. The natural next step is to let the number of particles fluctuate too. The fixed quantities then become volume, temperature and chemical potential. We identify the measured number and energy with the averages of these fluctuating values. This is the grand canonical ensemble. It will turn out to be essential for quantum gases, chemical reactions and phase equilibrium.",
                 [FadeIn(h), Create(whole), FadeIn(gas), FadeIn(t2)],
                 FadeIn(t1),
                 [Create(sub), FadeIn(ls)],
                 LaggedStart(*[Create(a) for a in mv], lag_ratio=0.3),
                 FadeOut(mv),
                 still(),
                 still(),
                 FadeIn(t3),
                 [FadeIn(a1), FadeIn(t4)],
                 Create(B(t3)),
                 still())

    # ------------------------------------------------------------ 4.1
    def sc02_reservoir(self):
        h = H("A particle and energy reservoir")
        pic = bath(-3.8, 0.0, 5.6, 4.4, "reservoir A'", "system A")
        p1 = cloud(-3.8, -0.2, 1.6, 1.1, 8, BLUEc, 4)
        p2 = cloud(-3.8, -1.55, 5.2, 0.9, 34, HOT, 5)
        ex1 = DoubleArrow(P2(-3.0, 0.1), P2(-1.5, 0.1), buff=0, color=GLD, stroke_width=4)
        ex2 = DoubleArrow(P2(-6.1, -0.2), P2(-4.6, -0.2), buff=0, color=GRNc, stroke_width=4)
        l1 = N("energy", -1.9, 0.55, GLD, 20, 2)
        l2 = N("particles", -5.6, 0.25, GRNc, 20, 2)
        a1 = E(r"N_r+N'=N^{(0)}", 3.2, 2.3, 38)
        a2 = E(r"E_s+E'=E^{(0)}", 3.2, 1.4, 38)
        t1 = N("state (r, s): particle number Nᵣ, energy Eₛ", 3.2, 0.55, WHITE, 22, 6.4)
        t2 = N("Nᵣ and Eₛ are tiny fractions of the totals", 3.2, -0.45, GREY_B, 22, 6.4)
        a3 = E(r"P_{r,s}\ \propto\ \Omega'\!\left(N^{(0)}-N_r,\ E^{(0)}-E_s\right)", 3.2, -1.7, 38, 7, GLD)
        t3 = N("common T and common chemical potential μ", 3.2, -2.8, GRNc, 22, 6.4)
        self.nar("Picture the system inside a very large reservoir. Now they exchange two things, energy and particles. After a while they reach equilibrium. Then they share a common temperature, and also a common chemical potential, mu. The chemical potential controls the flow of particles, just as temperature controls the flow of heat. The total number of particles is fixed. So is the total energy. Suppose the system is in a state with N r particles and energy E s. The reservoir then holds everything else. The system is small, so it has only tiny fractions of both totals. All states of the combined system are equally likely. So the probability of this system state is proportional to the number of reservoir states that remain.",
                 [FadeIn(h), FadeIn(pic), FadeIn(p1), FadeIn(p2)],
                 [Create(ex1), FadeIn(l1), Create(ex2), FadeIn(l2)],
                 still(),
                 FadeIn(t3),
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(t1),
                 still(),
                 FadeIn(t2),
                 still(),
                 [FadeIn(a3), Create(B(a3))])

    def sc02b_mu(self):
        h = H("What the chemical potential does")
        left = R(-4.9, 0.2, 2.8, 3.4, HOT, 0.06)
        right = R(-1.9, 0.2, 2.8, 3.4, BLUEc, 0.06)
        g1 = cloud(-4.9, 0.2, 2.5, 3.0, 36, HOT, 21)
        g2 = cloud(-1.9, 0.2, 2.5, 3.0, 9, BLUEc, 22)
        l1 = N("box 1: high μ", -4.9, 2.3, HOT, 24, 3)
        l2 = N("box 2: low μ", -1.9, 2.3, BLUEc, 24, 3)
        flow = V((-4.2, -1.9), (-2.4, -1.9), GLD, 6, 0.3)
        lf = N("net flow of particles", -3.4, -2.4, GLD, 22, 5)
        a1 = E(r"dS=\frac1T\,dE+\frac PT\,dV-\frac{\mu}{T}\,dN", 3.4, 2.2, 36, 6.6)
        a2 = E(r"dS_{\rm total}=\frac{\mu_1-\mu_2}{T}\,dN_{1\to2}\ \geq0", 3.4, 0.8, 36, 6.6, GLD)
        t1 = N("particles go from high μ to low μ until the two are equal", 3.4, -0.4, WHITE, 22, 6.4)
        a3 = E(r"\text{ideal gas: }\ \mu=kT\ln(n\lambda^3)", 3.4, -1.7, 38, 6.4)
        t2 = N("higher density n, higher μ;  dilute gas: μ is negative", 3.4, -2.9, GRNc, 22, 6.4)
        self.nar("Since mu is new, let us pause on its meaning. It appears in the change of entropy, as minus mu over T times the change of particle number. Put two boxes of gas in contact, at the same temperature, through a small hole. Let a few particles move from the first box to the second. The total entropy changes by mu of the first box minus mu of the second, over T, times the number moved. The second law says this cannot be negative. So particles move from high chemical potential to low. The flow stops when the two potentials are equal. For an ideal gas, mu is k T times the logarithm of the density times the thermal wavelength cubed. So a denser gas has a higher mu, and particles leave it. For an ordinary dilute gas, the argument of the logarithm is tiny, and mu is negative.",
                 [FadeIn(h), Create(left), Create(right)],
                 FadeIn(a1),
                 [FadeIn(g1), FadeIn(g2), FadeIn(l1), FadeIn(l2)],
                 [Create(flow), FadeIn(lf)],
                 FadeIn(a2),
                 still(),
                 FadeIn(t1),
                 [FadeOut(flow), FadeOut(lf)],
                 FadeIn(a3),
                 Create(B(a3, GREY_D)),
                 FadeIn(t2))

    def sc03_gibbs(self):
        h = H("The Gibbs factor")
        a1 = E(r"\ln\Omega'\simeq\ln\Omega'\!\left(N^{(0)},E^{(0)}\right)+\left(\frac{\partial\ln\Omega'}{\partial N'}\right)(-N_r)+\left(\frac{\partial\ln\Omega'}{\partial E'}\right)(-E_s)", 0, 2.35, 34, 12)
        a2 = E(r"\frac{\partial\ln\Omega'}{\partial N'}=-\frac{\mu}{kT}", -3.3, 0.9, 38, 5.5, GRNc)
        a3 = E(r"\frac{\partial\ln\Omega'}{\partial E'}=\frac{1}{kT}", 3.3, 0.9, 38, 5.5, BLUEc)
        a4 = E(r"P_{r,s}\ \propto\ e^{-\alpha N_r-\beta E_s},\qquad\alpha=-\frac{\mu}{kT},\ \ \beta=\frac1{kT}", 0, -0.55, 40, 12)
        a5 = E(r"P_{r,s}=\frac{e^{-\alpha N_r-\beta E_s}}{\sum_{r,s}e^{-\alpha N_r-\beta E_s}}", 0, -2.2, 44, 10, GLD)
        t1 = N("μ and T are the only traces of the reservoir", 0, -3.45, GREY_B, 22, 12)
        self.nar("As before, expand the logarithm of the reservoir count, now in two small quantities. The leading term is a constant. The next two terms are the slopes with respect to particle number and energy. Thermodynamics of the isolated reservoir gives both slopes. The energy slope is one over k T, as in the canonical case. The particle slope is minus mu over k T. It is convenient to name the combinations. Alpha is minus mu over k T, and beta is one over k T. The probability of a state is then an exponential in both N r and E s. Normalise it by summing over every particle number and every state. Again the result does not depend on what the reservoir is made of.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(a3),
                 FadeIn(a2),
                 still(),
                 FadeIn(a4),
                 Create(B(a4, GREY_D)),
                 [FadeIn(a5), Create(B(a5))],
                 FadeIn(t1))

    def sc04_site(self):
        h = H("Worked example: one adsorption site")
        surf = VGroup(L((-6.4, -0.9), (-1.4, -0.9), GREY_B, 6), Circle(radius=0.35, color=GLD, stroke_width=4).move_to(P2(-3.9, -0.55)))
        gas = cloud(-3.9, 1.2, 4.8, 1.7, 16, BLUEc, 7)
        mol = D(-5.2, 0.6, HOT, 0.26)
        ls = N("a site holds 0 or 1 molecule; bound energy ε", -3.9, -1.8, GREY_B, 22, 5.8)
        a1 = E(r"\text{empty: weight }1,\qquad\text{filled: weight }e^{-\beta(\varepsilon-\mu)}", 3.1, 2.3, 34, 7)
        a2 = E(r"f=\frac{e^{-\beta(\varepsilon-\mu)}}{1+e^{-\beta(\varepsilon-\mu)}}=\frac{1}{e^{\beta(\varepsilon-\mu)}+1}", 3.1, 1.0, 36, 7, GLD)
        ax = Ax(0.6, -2.9, 5.0, 2.4, (-6, 6), (0, 1.1))
        fr = ax.frame("(ε − μ) / kT", "filled fraction f")
        cu = ax.curve(lambda x: 1 / (np.exp(x) + 1), HOT)
        pts = VGroup(ax.dot(-2, 0.881, WHITE), ax.dot(0, 0.5, WHITE), ax.dot(2, 0.119, WHITE))
        labs = VGroup(ax.lab("0.88", -2, 1.03), ax.lab("0.50", 0.9, 0.62), ax.lab("0.12", 2.3, 0.27))
        t1 = N("ε − μ = −2kT, 0, +2kT", -3.9, -2.6, WHITE, 24, 5.8)
        self.nar("Here is the smallest useful example. A spot on a solid surface can hold either no molecule or one. A bound molecule has energy epsilon. The gas above supplies and removes molecules, so it acts as the reservoir. There are just two states. The empty one has weight one. The filled one has N equal to one and energy epsilon, so its weight is the exponential of minus beta times epsilon minus mu. The probability that the site is filled is that weight over the sum. Plot it against epsilon minus mu, in units of k T. When binding is two k T below mu, the site is filled eighty eight percent of the time. When they are equal, it is filled half the time. Two k T above, only twelve percent. This same form will return for fermions.",
                 [FadeIn(h), Create(surf)],
                 FadeIn(ls),
                 [FadeIn(mol), ApplyMethod(mol.move_to, P2(-3.9, -0.55))],
                 FadeIn(gas),
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 [FadeIn(fr), cont(Create(cu), 2.5)],
                 [FadeIn(pts[0]), FadeIn(labs[0]), FadeIn(t1)],
                 [FadeIn(pts[1]), FadeIn(labs[1])],
                 [FadeIn(pts[2]), FadeIn(labs[2])],
                 Create(B(a2)))

    def sc04b_langmuir(self):
        h = H("Many sites: the adsorption isotherm")
        surf = L((-6.4, -0.9), (-1.4, -0.9), GREY_B, 6)
        sites = VGroup(*[Circle(radius=0.22, color=GLD, stroke_width=3).move_to(P2(-6.0 + 0.6 * i, -0.65)) for i in range(8)])
        filled = VGroup(*[D(-6.0 + 0.6 * i, -0.65, HOT, 0.18) for i in (0, 2, 3, 6)])
        gas = cloud(-3.9, 1.1, 4.8, 1.8, 18, BLUEc, 17)
        lm = N("M independent sites; gas at pressure P above", -3.9, -1.6, GREY_B, 22, 5.6)
        a1 = E(r"\mathcal{Q}=\left(1+z\,e^{-\beta\varepsilon}\right)^{M}", 3.1, 2.4, 40, 7)
        a2 = E(r"\bar N=z\frac{\partial\ln\mathcal{Q}}{\partial z}=M\,\frac{ze^{-\beta\varepsilon}}{1+ze^{-\beta\varepsilon}}", 3.1, 1.1, 36, 7)
        a3 = E(r"z=\frac{P\lambda^3}{kT}\ \Rightarrow\ f=\frac{P}{P+P_0(T)},\quad P_0=\frac{kT}{\lambda^3}e^{\beta\varepsilon}", 3.1, -0.2, 34, 7.2, GLD)
        ax = Ax(0.6, -3.15, 5.0, 1.5, (0, 6), (0, 1.05))
        fr = ax.frame("P / P0", "coverage f")
        cu = ax.curve(lambda x: x / (1 + x), HOT)
        half = VGroup(ax.seg((1, 0), (1, 0.5)), ax.seg((0, 0.5), (1, 0.5)), ax.tick(1, "1"))
        t1 = N("Langmuir isotherm", -3.9, -2.4, GRNc, 26, 5)
        self.nar("Now give the surface many independent sites, M of them. Because the sites do not influence one another, the grand partition function is the single site result to the power M. Apply the recipe. The mean number of bound molecules is M times the filled fraction found before. The gas above is ideal, so its fugacity is pressure times lambda cubed over k T. Substitute it. The coverage becomes P over P plus P zero, where P zero depends only on temperature. Plot it against pressure. At low pressure the coverage grows in proportion to P. At P equal to P zero, half the sites are full. At high pressure it saturates. This is the Langmuir isotherm, used throughout surface chemistry.",
                 [FadeIn(h), Create(surf), Create(sites), FadeIn(gas), FadeIn(lm)],
                 [FadeIn(a1), FadeIn(filled)],
                 still(),
                 FadeIn(a2),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 [FadeIn(fr), cont(Create(cu), 2.5)],
                 still(),
                 Create(half),
                 still(),
                 FadeIn(t1),
                 still())

    # ------------------------------------------------------------ 4.2
    def sc05_copies(self):
        h = H("The ensemble of copies")
        cells = VGroup()
        nums = [(2, 1), (3, 2), (1, 0), (2, 2), (4, 3), (0, 0), (2, 1), (3, 3), (1, 1), (2, 0), (3, 1), (2, 2)]
        tags = VGroup()
        for i, (n, e) in enumerate(nums):
            x, y = -6.0 + 1.3 * (i % 4), 1.5 - 1.25 * (i // 4)
            cells.add(R(x, y, 1.15, 1.1, BLUEc, 0.07, 2))
            tags.add(words("N=%d\nE=%d" % (n, e), 22, GLD).move_to(P2(x, y)))
        lc = N("copies exchange energy and particles (illustrative)", -4.0, -1.9, GREY_B, 20, 5.4)
        a1 = E(r"\sum_{r,s}n_{r,s}=\mathcal{N}", 3.2, 2.4, 36)
        a2 = E(r"\sum_{r,s}n_{r,s}N_r=\mathcal{N}\bar N", 3.2, 1.2, 36)
        a3 = E(r"\sum_{r,s}n_{r,s}E_s=\mathcal{N}\bar E", 3.2, 0.0, 36)
        a4 = E(r"W\{n_{r,s}\}=\frac{\mathcal{N}!}{\prod_{r,s}n_{r,s}!}", 3.2, -1.5, 40, col=GLD)
        t1 = N("three constraints, one more than before", 3.2, -2.7, GRNc, 22, 6.4)
        self.nar("We can also reach this result by counting copies, as we did before. Take a large number of copies of the system, sharing particles and energy among themselves. Now each copy is labelled by two numbers, its particle number and its energy. Let n r s be the number of copies with N r particles and energy E s. These numbers add up to the number of copies. The particles add up to the number of copies times the average N bar. And the energies add up to the number of copies times the average E bar. A set of n r s can be realised in W ways, the same factorial expression as before. The only change is that there are now three constraints instead of two.",
                 [FadeIn(h)],
                 LaggedStart(*[Create(c) for c in cells], lag_ratio=0.05),
                 [LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.05), FadeIn(lc)],
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(t1))

    def sc06_mostprob(self):
        h = H("The most probable distribution again")
        a1 = E(r"\delta\Big[\ln W-\gamma\sum n_{r,s}-\alpha\sum n_{r,s}N_r-\beta\sum n_{r,s}E_s\Big]=0", 0, 2.35, 36, 12)
        a2 = E(r"-(\ln n_{r,s}+1)-\gamma-\alpha N_r-\beta E_s=0", 0, 1.1, 38, 11)
        a3 = E(r"\frac{n^*_{r,s}}{\mathcal{N}}=\frac{e^{-\alpha N_r-\beta E_s}}{\sum_{r,s}e^{-\alpha N_r-\beta E_s}}", 0, -0.35, 42, 11, GLD)
        a4 = E(r"\bar N=-\frac{\partial}{\partial\alpha}\ln\sum_{r,s}e^{-\alpha N_r-\beta E_s}", -3.3, -2.0, 36, 6.2)
        a5 = E(r"\bar E=-\frac{\partial}{\partial\beta}\ln\sum_{r,s}e^{-\alpha N_r-\beta E_s}", 3.4, -2.0, 36, 6.2)
        t1 = N("mean values (Darwin and Fowler, two variables) give the same exponential", 0, -3.25, GREY_B, 22, 12)
        self.nar("Maximise log W, with one Lagrange multiplier for each constraint. We call them gamma, alpha and beta. Setting each bracket to zero gives the logarithm of n r s as a linear function of N r and E s. Normalising removes gamma and leaves the same exponential as the reservoir argument. One could instead compute the true averages over all distributions. That now needs functions of more than one complex variable, but the answer is again identical for many copies. The two remaining parameters are fixed by the averages. The mean particle number is minus the alpha derivative of the log of the sum. The mean energy is minus the beta derivative.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 FadeIn(a2),
                 [FadeIn(a3), Create(B(a3))],
                 FadeIn(t1),
                 still(),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5))

    # ------------------------------------------------------------ 4.3
    def sc07_q(self):
        h = H("The q-potential")
        a1 = E(r"q\equiv\ln\left\{\sum_{r,s}e^{-\alpha N_r-\beta E_s}\right\}", 0, 2.35, 40, 10, GLD)
        t1 = N("q depends on α, β and on every level Eₛ (hence on V)", 0, 1.35, GREY_B, 22, 12)
        a2 = E(r"dq=-\bar N\,d\alpha-\bar E\,d\beta-\frac{\beta}{\mathcal{N}}\sum_{r,s}\langle n_{r,s}\rangle\,dE_s", 0, 0.3, 38, 11)
        a3 = E(r"d\left(q+\alpha\bar N+\beta\bar E\right)=\beta\left(\frac{\alpha}{\beta}d\bar N+d\bar E-\frac1{\mathcal{N}}\sum\langle n_{r,s}\rangle dE_s\right)", 0, -1.0, 36, 12)
        a4 = E(r"\delta Q=d\bar E+\delta W-\mu\,d\bar N\quad\text{(first law)}", 0, -2.3, 40, 11, BLUEc)
        t2 = N("δQ: heat added;  δW: work done by the system", 0, -3.3, GREY_B, 22, 12)
        self.nar("To connect with thermodynamics, define q as the logarithm of the normalising sum. It depends on alpha and beta, and on the energy levels. Take its total differential. Changing alpha brings down minus the mean particle number. Changing beta brings down minus the mean energy. Shifting the levels brings down minus beta times the average shift. Now add the differentials of alpha N and beta E to both sides. The right side becomes beta times a combination of d N, d E and the level shifts. Compare it with the first law for a system that can gain particles. Heat added equals the change of energy, plus work done, minus mu times the change of number. The two expressions have exactly the same structure.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(t1),
                 FadeIn(a2),
                 Indicate(a2, color=GLD, scale_factor=1.04),
                 still(),
                 still(),
                 FadeIn(a3),
                 still(),
                 [FadeIn(a4), FadeIn(t2)],
                 Create(B(a4, BLUEc)),
                 still())

    def sc08_identify(self):
        h = H("Identifying the parameters")
        a1 = E(r"\delta W=-\frac1{\mathcal{N}}\sum\langle n_{r,s}\rangle dE_s,\qquad\mu=-\frac{\alpha}{\beta}", 0, 2.4, 36, 11)
        a2 = E(r"d\left(q+\alpha\bar N+\beta\bar E\right)=\beta\,\delta Q", 0, 1.3, 42, 10)
        a3 = E(r"\beta=\frac1{kT},\qquad\alpha=-\frac{\mu}{kT}", 0, 0.2, 44, 9, GLD)
        a4 = E(r"q+\alpha\bar N+\beta\bar E=\frac Sk", 0, -0.9, 42, 9)
        a5 = E(r"q=\frac{TS+\mu\bar N-\bar E}{kT},\qquad\mu\bar N=G=\bar E-TS+PV", 0, -1.98, 38, 11)
        a6 = E(r"q=\frac{PV}{kT}", 0, -3.1, 46, 7, GLD)
        self.nar("Match term by term. The level shift term is the work. The ratio minus alpha over beta plays the role of the chemical potential. The left side is then beta times the heat. Heat is not a perfect differential, but the left side is. So beta is the integrating factor of heat, which means it is one over k T. Then alpha is minus mu over k T, as the reservoir gave. Since heat over temperature is the change of entropy, the bracket is the entropy over k. Solve for q. Now mu N is the Gibbs free energy G, which equals E minus T S plus P V. Almost everything cancels. We are left with q equal to P V over k T. This is the key link of the grand canonical ensemble.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 Create(B(a3, BLUEc)),
                 FadeIn(a4),
                 FadeIn(a5),
                 still(),
                 still(),
                 [FadeIn(a6), Create(B(a6))],
                 still())

    def sc09_grandQ(self):
        h = H("Fugacity and the grand partition function")
        a1 = E(r"z\equiv e^{-\alpha}=e^{\mu/kT}\quad\text{(fugacity)}", 0, 2.45, 40, 9, GLD)
        a2 = E(r"\sum_{r,s}z^{N_r}e^{-\beta E_s}=\sum_{N=0}^{\infty}z^{N}\sum_se^{-\beta E_s}", 0, 1.4, 36, 11)
        a3 = E(r"\mathcal{Q}(z,V,T)=\sum_{N=0}^{\infty}z^{N}Q_N(V,T),\qquad Q_0=1", 0, 0.0, 38, 11, GLD)
        a4 = E(r"\frac{PV}{kT}=q=\ln\mathcal{Q}(z,V,T)", 0, -1.35, 38, 9)
        bs = bars(-4.5, -3.45, [1, 2.0, 2.0, 1.33, 0.67, 0.27, 0.09], 0.62, 0.65, 0.6, BLUEc, ["N=0", "1", "2", "3", "4", "5", "6"])
        t1 = N("terms of the sum (z Q1 = 2, ideal gas, illustrative)", 4.3, -2.6, GREY_B, 20, 4.8)
        self.nar("It is convenient to use z, the exponential of mu over k T. It is called the fugacity. It measures how strongly the reservoir pushes particles into the system. Now do the double sum in two stages. First sum over all states with a fixed number N. That gives the canonical partition function Q N. Then sum over N, with each term weighted by z to the N. The result is the grand partition function, a script Q. Its logarithm is P V over k T. So the pressure follows directly from this one function. Each term of the series is proportional to the probability of holding N particles. Here is how the terms might look for a small system.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 still(),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 FadeIn(a4),
                 Create(B(a4, BLUEc)),
                 LaggedStart(*[FadeIn(b) for b in bs], lag_ratio=0.15),
                 FadeIn(t1),
                 still())

    def sc09b_pair(self):
        h = H("Worked example: two sites that interact")
        cfg = [(-5.8, "0 bound", "weight 1", []), (-3.9, "1 bound (2 ways)", "weight 2x", [0]), (-2.0, "2 bound", "weight x²y", [0, 1])]
        pics = VGroup()
        for x0, a, b, occ in cfg:
            g = VGroup(*[Circle(radius=0.3, color=GLD, stroke_width=3).move_to(P2(x0 - 0.35 + 0.7 * i, 1.2)) for i in (0, 1)],
                       *[D(x0 - 0.35 + 0.7 * i, 1.2, HOT, 0.22) for i in occ], words(a, 20, WHITE).move_to(P2(x0, 0.45)), words(b, 20, GLD).move_to(P2(x0, -0.1)))
            pics.add(g)
        a1 = E(r"\mathcal{Q}=1+2x+x^2y", 3.6, 2.3, 40, 6, GLD)
        a2 = E(r"x=ze^{-\beta\varepsilon},\qquad y=e^{-\beta u}", 3.6, 1.2, 38, 6)
        a3 = E(r"\bar N=x\,\frac{\partial\ln\mathcal{Q}}{\partial x}=\frac{2x+2x^2y}{1+2x+x^2y}", 3.6, -0.1, 36, 6.4)
        t0 = N("u: extra energy when both sites are filled", -3.9, -1.0, GREY_B, 22, 6)
        r1 = N("x = 1, no interaction (y = 1):  N̄ = 1.00", 0, -1.9, WHITE, 24, 11)
        r2 = N("repulsion (y = 0.1):  N̄ = 0.71", 0, -2.6, BLUEc, 24, 11)
        r3 = N("attraction (y = 10):  N̄ = 1.69", 0, -3.3, HOT, 24, 11)
        self.nar("The grand sum really pays off when particles interact. Take just two neighbouring sites on a surface. If both are filled, there is an extra interaction energy u. There are only three kinds of state. Empty has weight one. One molecule can sit on either site, giving twice x. Here x is the fugacity times the Boltzmann factor of the binding energy. Two molecules give x squared times y, where y is the Boltzmann factor of the interaction. So the grand partition function has three terms, and the powers of z count the particles. The mean number follows by differentiating its logarithm. Set x equal to one. Without interaction, one site of the two is filled on average. With repulsion the number drops to zero point seven one. With attraction it rises to one point six nine.",
                 [FadeIn(h)],
                 FadeIn(pics[0][:2]),
                 FadeIn(t0),
                 still(),
                 FadeIn(pics[0][2:]),
                 FadeIn(pics[1]),
                 still(),
                 [FadeIn(pics[2]), FadeIn(a2)],
                 [FadeIn(a1), Create(B(a1))],
                 FadeIn(a3),
                 still(),
                 FadeIn(r1),
                 FadeIn(r2),
                 FadeIn(r3))

    def sc10_recipe(self):
        h = H("The recipe for thermodynamics")
        t0 = N("often Q(N) is hard to compute while the grand sum is easy", 0, 2.6, GREY_B, 22, 12)
        a1 = E(r"P=\frac{kT}{V}\ln\mathcal{Q}(z,V,T)", -3.4, 1.4, 38, 6)
        a2 = E(r"\bar N=z\left(\frac{\partial q}{\partial z}\right)_{V,T}", 3.4, 1.4, 38, 6)
        a3 = E(r"U=kT^2\left(\frac{\partial q}{\partial T}\right)_{z,V}", -3.4, -0.1, 38, 6)
        a4 = E(r"A=\bar N\mu-PV=-kT\ln\frac{\mathcal{Q}}{z^{\bar N}}", 3.4, -0.1, 36, 6)
        a5 = E(r"S=\frac{U-A}{T}=kT\left(\frac{\partial q}{\partial T}\right)_{z,V}-\bar Nk\ln z+kq", 0, -1.6, 38, 11)
        t1 = N("eliminate z between P and N̄: equation of state", -3.4, -2.8, GRNc, 22, 6.4)
        t2 = N("eliminate z between N̄ and U: U(N, V, T), then Cᵥ", 3.4, -2.8, BLUEc, 22, 6.4)
        self.nar("Why bother with a new sum? Often the canonical partition function is very hard to evaluate for a fixed N, but the grand sum is easy. This happens for quantum gases, and for some models with interactions. Here is the recipe. The pressure is k T over V times log Q. The mean number is z times the z derivative of q. The energy is k T squared times the temperature derivative of q, holding z fixed. The free energy is mu N minus P V. The entropy is then energy minus free energy, divided by T. Eliminating z between pressure and number gives the equation of state. Eliminating z between number and energy gives the energy as a function of N, V and T. From that the heat capacity follows.",
                 [FadeIn(h)],
                 FadeIn(t0),
                 still(),
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(t1),
                 FadeIn(t2),
                 still())

    # ------------------------------------------------------------ 4.4
    def sc11_idealgas(self):
        h = H("Example 1: the classical ideal gas")
        a1 = E(r"Q_N=\frac{[Q_1(V,T)]^N}{N!},\qquad Q_1=Vf(T)", 0, 2.4, 40, 11)
        t1 = N("free to move anywhere, so Q1 ∝ V;  indistinguishable, so 1/N!", 0, 1.5, GREY_B, 22, 12)
        a2 = E(r"\mathcal{Q}=\sum_{N=0}^{\infty}\frac{[zVf(T)]^N}{N!}=e^{zVf(T)}", 0, 0.4, 42, 11, GLD)
        a3 = E(r"q=zVf(T)", 0, -0.7, 42, 8)
        a4 = E(r"P=zkTf,\qquad\bar N=zVf,\qquad U=zVkT^2f'", 0, -1.8, 38, 11)
        a5 = E(r"PV=\bar NkT", 0, -3.0, 50, 7, GRNc)
        self.nar("First, the classical ideal gas, which we already understand. The canonical function of N particles is the single particle function to the N, over N factorial. Each particle can be anywhere in the box, so Q one is the volume times some function f of temperature. Now form the grand sum. It is the series of the exponential function. So the grand partition function is just e to the z V f. Its logarithm, q, is therefore z V f. The recipe gives the pressure, mean number and energy in one line each. Divide pressure by number, and both z and f cancel. We get P V equals N k T, whatever the internal structure of the molecules.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(t1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 [FadeIn(a5), Create(B(a5, GRNc))],
                 still())

    def sc12_power(self):
        h = H("Ideal gas: energy, free energy, entropy")
        a1 = E(r"A=\bar NkT\ln z-zVkTf,\qquad S=-\bar Nk\ln z+zVk\,(Tf'+f)", 0, 2.4, 36, 12)
        a2 = E(r"U=\bar NkT^2\frac{f'}{f},\qquad C_V=\bar Nk\,\frac{2Tff'+T^2(ff''-f'^2)}{f^2}", 0, 1.2, 36, 12)
        a3 = E(r"f\propto T^n:\quad U=n\bar NkT,\quad C_V=n\bar Nk,\quad P=\frac{U}{nV}", 0, -0.1, 40, 12, GLD)
        t1 = N("n = 3/2: non-relativistic gas,\nP = 2U/3V", -3.2, -1.3, BLUEc, 24, 6.4)
        t2 = N("n = 3: extreme relativistic gas,\nP = U/3V", 3.3, -1.3, HOT, 24, 6.4)
        a4 = E(r"\text{argon, 300 K, 1 atm: }\ z=\bar N\lambda^3/V\approx1\times10^{-7}", 0, -2.4, 38, 11)
        a5 = E(r"\mu=kT\ln z\approx-0.42\ \text{eV}", 0, -3.3, 38, 9, GRNc)
        self.nar("Eliminating z also gives the free energy and the entropy as functions of N, V and T. The energy involves the logarithmic slope of f, and the heat capacity its second derivative. Usually f is a simple power, T to the n. Then the energy is n times N k T, and the heat capacity is n times N k. The pressure is the energy density divided by n. A slow moving gas has n equal to three halves, so the pressure is two thirds of the energy density. A gas moving near the speed of light has n equal to three, giving one third. For argon at room conditions, the fugacity is N lambda cubed over V, about ten to the minus seven. So the chemical potential is negative, about minus zero point four two electron volts.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 Create(B(a3)),
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(a4),
                 FadeIn(a5))

    def sc13_poisson(self):
        h = H("Ideal gas: how many particles are in the box?")
        a1 = E(r"P(N)=\frac{z^NQ_N}{\mathcal{Q}}=e^{-\bar N}\,\frac{\bar N^{N}}{N!}", 0, 2.35, 42, 10, GLD)
        ax = Ax(-5.6, -2.9, 6.8, 3.6, (-0.5, 22), (0, 0.14))
        fr = ax.frame("number of particles N", "probability")
        from math import factorial
        bs = VGroup()
        for n in range(23 - 1):
            p = np.exp(-10) * 10.0 ** n / factorial(n)
            a, b = ax.pt(n - 0.35, 0), ax.pt(n + 0.35, p)
            bs.add(R((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, b[0] - a[0], max(0.02, b[1] - a[1]), BLUEc, 0.65, 1))
        tk = VGroup(ax.tick(0, "0"), ax.tick(10, "10"), ax.tick(20, "20"))
        t1 = N("Poisson distribution, mean 10 (illustrative)", 4.0, 0.6, WHITE, 22, 5.4)
        a2 = E(r"\langle(\Delta N)^2\rangle=\bar N", 4.0, -0.5, 40, 5)
        a3 = E(r"\frac{\Delta N}{\bar N}=\frac{1}{\sqrt{\bar N}}", 4.0, -1.8, 40, 5, GRNc)
        self.nar("The grand sum also tells us how likely each particle number is. The probability of N particles is the N th term divided by the total. For the ideal gas this is the Poisson distribution, set only by the mean. Here it is for a region that holds ten molecules on average. Values from about seven to thirteen are common. The variance of a Poisson distribution equals its mean. So the relative spread is one over the square root of the mean number. For ten particles that is large. For a macroscopic number it is completely invisible.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 Create(B(a1)),
                 [FadeIn(fr), FadeIn(tk), LaggedStart(*[FadeIn(b) for b in bs], lag_ratio=0.05), FadeIn(t1)],
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 still())

    def sc13b_check(self):
        h = H("A check: back to the canonical result")
        a1 = E(r"A=\bar NkT\ln z-kT\ln\mathcal{Q}", 0, 2.35, 42, 9)
        a2 = E(r"\ln\mathcal{Q}=zV/\lambda^3,\qquad\bar N=zV/\lambda^3\ \Rightarrow\ z=\frac{\bar N\lambda^3}{V}", 0, 1.0, 40, 11)
        a3 = E(r"A=\bar NkT\ln\frac{\bar N\lambda^3}{V}-\bar NkT", 0, -0.45, 42, 10)
        a4 = E(r"A=\bar NkT\left[\ln\frac{\bar N\lambda^3}{V}-1\right]", 0, -1.85, 46, 10, GLD)
        t1 = N("identical to the canonical free energy, with N replaced by its average", 0, -3.1, GRNc, 24, 12)
        self.nar("Let us verify that nothing has changed physically. The free energy here is mu N minus P V. For the monatomic gas, the function f is one over lambda cubed. So log Q and the mean number are the same expression. That gives the fugacity as the density times lambda cubed. Substitute both into the free energy. The first term is N k T times log z. The second is simply N k T. The result is exactly the canonical free energy, which used Stirling's formula. Here it came out without any approximation for large N.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 Create(B(a2, GREY_D)),
                 still(),
                 FadeIn(a3),
                 still(),
                 [FadeIn(a4), Create(B(a4))],
                 FadeIn(t1))

    # ------------------------------------------------------------ extra
    def sc14_localized(self):
        h = H("Example 2: localized, independent particles")
        xs = [(-6.0 + 1.1 * i, 1.4 - 1.1 * j) for j in range(3) for i in range(5)]
        lattice = VGroup(*[D(x, y, BLUEc, 0.22) for x, y in xs])
        lc = N("each particle has its own site: distinguishable", -3.8, -1.7, GREY_B, 22, 5.6)
        a1 = E(r"Q_N=[\phi(T)]^N\quad(\text{no }N!,\ \text{no }V)", 3.1, 2.4, 36, 7)
        a2 = E(r"\mathcal{Q}=\sum_{N=0}^{\infty}[z\phi(T)]^N=\frac{1}{1-z\phi(T)}", 3.1, 1.2, 38, 7, GLD)
        t1 = N("converges only if z φ < 1", 3.1, 0.2, REDc, 22, 6)
        a3 = E(r"\frac{P}{kT}=-\frac1V\ln\left[1-z\phi\right]\ \to\ 0\quad(V\to\infty)", 3.1, -0.9, 36, 7)
        a4 = E(r"\bar N=\frac{z\phi}{1-z\phi}\ \Rightarrow\ z\phi=\frac{\bar N}{\bar N+1}\simeq1-\frac1{\bar N}", 3.1, -2.3, 36, 7)
        self.nar("The second example is a set of independent particles held at fixed places. This is a simple model of a solid. Because each one sits on its own site, they are distinguishable, and there is no N factorial. A single particle function phi depends on temperature but not on volume. The grand sum is now a geometric series. It converges only if z times phi is below one. The pressure is minus log of one minus z phi, divided by volume. As the volume becomes large with intensive z and T, the pressure vanishes. The mean number is z phi over one minus z phi. So for many particles, z phi is very close to one.",
                 [FadeIn(h), FadeIn(lattice)],
                 still(),
                 FadeIn(lc),
                 FadeIn(a1),
                 [FadeIn(a2), Create(B(a2))],
                 FadeIn(t1),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 Create(B(a4, GRNc)))

    def sc15_localized2(self):
        h = H("Localized particles: thermodynamics")
        a1 = E(r"\frac{U}{\bar N}=kT^2\frac{\phi'(T)}{\phi(T)}", 0, 2.35, 40, 9)
        a2 = E(r"\frac{A}{\bar N}=-kT\ln\phi(T)+O\!\left(\frac{\ln\bar N}{\bar N}\right)", 0, 1.1, 40, 11)
        a3 = E(r"\frac{S}{\bar Nk}=\ln\phi(T)+T\frac{\phi'(T)}{\phi(T)}+O\!\left(\frac{\ln\bar N}{\bar N}\right)", 0, -0.15, 40, 11)
        t1 = N("quantum 1D oscillators", -3.3, -1.35, BLUEc, 24, 6)
        a4 = E(r"\phi=\left[2\sinh\frac{\hbar\omega}{2kT}\right]^{-1}", -3.3, -2.45, 38, 6, BLUEc)
        t2 = N("classical 1D oscillators", 3.3, -1.35, HOT, 24, 6)
        a5 = E(r"\phi=\frac{kT}{\hbar\omega}", 3.3, -2.45, 38, 6, HOT)
        t3 = N("same results as the canonical ensemble", 0, -3.5, GRNc, 22, 12)
        self.nar("Using this value of z phi, everything follows. The energy per particle is k T squared times the log slope of phi. The free energy per particle is minus k T log phi. The corrections are of order log N over N. The entropy follows in the same way. Choose phi for a quantum oscillator, using the hyperbolic sine. Or choose k T over h bar omega for a classical one. Either way we recover exactly the canonical results for oscillators.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 [FadeIn(t1), FadeIn(a4)],
                 [FadeIn(t2), FadeIn(a5)],
                 FadeIn(t3))

    def sc16_vapour(self):
        h = H("Solid and vapour in equilibrium")
        vessel = R(-3.8, 0.0, 4.6, 4.4, GREY_B, 0.03, 4)
        solid = VGroup(*[D(-5.6 + 0.4 * i, -2.0 + 0.4 * j, BLUEc, 0.17) for j in range(3) for i in range(10)])
        vap = cloud(-3.8, 0.7, 4.2, 2.4, 9, HOT, 11, 0.12)
        hop = D(-4.2, -1.2, BLUEc, 0.17)
        lv = N("vapour (ideal gas)", -3.8, 2.55, HOT, 22, 5)
        ls = N("solid (localized atoms)", -3.8, -2.65, BLUEc, 22, 5)
        a1 = E(r"\mu_{\rm solid}=\mu_{\rm gas}\ \Rightarrow\ z_s=z_g", 3.1, 2.3, 38, 7, GLD)
        a2 = E(r"z_g=\frac{N_g}{V_gf(T)}", 3.1, 1.1, 40, 6)
        a3 = E(r"z_s\simeq\frac{1}{\phi(T)}", 3.1, -0.1, 40, 6)
        a4 = E(r"\frac{N_g}{V_g}=\frac{f(T)}{\phi(T)}", 3.1, -1.4, 44, 6)
        a5 = E(r"P_{\rm vapour}=\frac{N_g}{V_g}kT=kT\,\frac{f(T)}{\phi(T)}", 3.1, -2.8, 40, 7, GLD)
        self.nar("Now put the two examples together. A closed vessel holds a solid with its vapour above it, at temperature T. Atoms can leave the solid and return to it. In equilibrium the two phases must have the same chemical potential, and therefore the same fugacity. The vapour is an ideal gas, so its fugacity is its density divided by f. The solid is a set of localized atoms, so its fugacity is one over phi. Set them equal. The vapour density depends only on temperature, f over phi. It does not depend on the size of the vessel or the amount of solid. If the vapour is dilute, its pressure is density times k T. This is the vapour pressure of the solid.",
                 [FadeIn(h), Create(vessel), FadeIn(solid), FadeIn(vap), FadeIn(lv), FadeIn(ls)],
                 [FadeIn(hop), ApplyMethod(hop.shift, UP * 1.8)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 [ApplyMethod(solid[-1].shift, UP * 1.3)],
                 still(),
                 FadeIn(a5),
                 Create(B(a5)),
                 still())

    def sc17_argon(self):
        h = H("Vapour pressure: an Einstein model of solid argon")
        a1 = E(r"f(T)=\frac{(2\pi mkT)^{3/2}}{h^3}", -3.5, 2.3, 38, 6)
        a2 = E(r"\phi(T)=\left[2\sinh\frac{h\nu}{2kT}\right]^{-3}", 3.4, 2.3, 38, 6)
        t1 = N("Einstein model: each atom is a 3D oscillator of one frequency ν", 0, 1.25, GREY_B, 22, 12)
        a3 = E(r"P_{\rm vapour}=kT\left(\frac{2\pi mkT}{h^2}\right)^{3/2}\left[2\sinh\frac{h\nu}{2kT}\right]^{3}e^{-\varepsilon/kT}", 0, 0.1, 40, 12, GLD)
        t2 = N("ε: energy to pull an atom free, from the bottom of its well", 0, -1.05, GREY_B, 20, 13)
        t3 = N("ε from the ground state instead: bracket (1 − exp(−hν/kT))³", 0, -1.6, GREY_B, 20, 13)
        n1 = N("argon inputs: ε = 0.080 eV per atom (from the ground state), hν/k = 60 K", 0, -2.3, WHITE, 22, 12)
        n2 = N("model at 83.8 K: P ≈ 87 kPa;   measured: 69 kPa", 0, -3.0, GLD, 26, 12)
        t4 = N("right size from a one-frequency model", 0, -3.6, GRNc, 20, 12)
        self.nar("To be specific, take a monatomic vapour, so f comes from the translational motion. Model the solid as Einstein did, with every atom oscillating in three directions at one frequency nu. There is one important subtlety. An atom in the solid sits lower in energy than a free atom. So a binding energy epsilon must be included, the energy needed to pull one atom free. This puts a Boltzmann factor into the vapour pressure. The exponential dominates the temperature dependence. If we measure epsilon from the oscillator ground state instead, the zero point factor drops out of the bracket. Let us try rough numbers for argon, with epsilon measured from the ground state. The model predicts about eighty seven kilopascals at the triple point temperature. The measured value is sixty nine. For such a crude model, that is very respectable.",
                 [FadeIn(h), FadeIn(a1)],
                 [FadeIn(a2), FadeIn(t1)],
                 still(),
                 FadeIn(t2),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 still(),
                 FadeIn(t3),
                 FadeIn(n1),
                 FadeIn(n2),
                 still(),
                 FadeIn(t4))

    def sc18_condense(self):
        h = H("When does a solid appear at all?")
        a1 = E(r"\text{solid forms only if}\quad N>V\,\frac{f(T)}{\phi(T)}", 0, 2.35, 42, 11, GLD)
        a2 = E(r"\text{equivalently }T<T_c,\qquad\frac{f(T_c)}{\phi(T_c)}=\frac NV", 0, 1.1, 40, 11)
        ax = Ax(-5.2, -3.1, 6.6, 3.0, (0, 10), (0, 1.3))
        fr = ax.frame("temperature", "atoms in the vapour / total N")
        cu = ax.curve(lambda t: min(1.0, (t / 7.0) ** 1.5 * np.exp(9 / 7.0 - 9 / max(t, 0.1))), HOT, 0.05, 10)
        tc = ax.seg((7, 0), (7, 1.0))
        ltc = ax.lab("Tc", 7, 1.15, WHITE, 24)
        t1 = N("below Tc: vapour holds V f/φ atoms, the rest is solid", 3.9, -1.1, BLUEc, 22, 5.2)
        t2 = N("above Tc: everything is vapour", 3.9, -2.4, HOT, 22, 5.2)
        t3 = N("schematic", 3.9, -3.3, GREY_B, 20, 4)
        self.nar("The same relation also says when a solid can exist. The vessel holds N atoms in all. The vapour can absorb at most V f over phi of them. A solid appears only if N is larger than that. Since f over phi rises with temperature, this means T below a characteristic temperature. At that temperature the vapour can just hold every atom. Below it, the vapour takes its share and the remainder condenses. Above it, everything is gas. This sharp change from one behaviour to another is a first glimpse of a phase transition.",
                 [FadeIn(h)],
                 still(),
                 still(),
                 FadeIn(a1),
                 [FadeIn(a2)],
                 [FadeIn(fr), FadeIn(t3), cont(Create(cu), 3), Create(tc), FadeIn(ltc)],
                 FadeIn(t1),
                 FadeIn(t2),
                 still())

    # ------------------------------------------------------------ 4.5
    def sc19_dN(self):
        h = H("Fluctuations of the particle number")
        a1 = E(r"\bar N=\frac{\sum_{r,s}N_r\,e^{-\alpha N_r-\beta E_s}}{\sum_{r,s}e^{-\alpha N_r-\beta E_s}}", -3.2, 2.0, 38, 6.4)
        a2 = E(r"\left(\frac{\partial\bar N}{\partial\alpha}\right)_{\beta,E_s}=-\overline{N^2}+\bar N^2", 3.5, 2.0, 38, 6)
        a3 = E(r"\alpha=-\frac{\mu}{kT}", -4.0, 0.2, 36, 4)
        a4 = E(r"\langle(\Delta N)^2\rangle=-\frac{\partial\bar N}{\partial\alpha}=kT\left(\frac{\partial\bar N}{\partial\mu}\right)_{T,V}", 1.4, 0.2, 40, 8, GLD)
        a5 = E(r"\frac{\langle(\Delta n)^2\rangle}{n^2}=\frac{\langle(\Delta N)^2\rangle}{\bar N^2}=\frac{kT}{\bar N^2}\left(\frac{\partial\bar N}{\partial\mu}\right)_{T,V}", 0, -1.6, 40, 11)
        t1 = N("n = N/V: particle density", 0, -2.8, GREY_B, 22, 12)
        t2 = N("response of N to μ fixes the size of the spontaneous fluctuations", 0, -3.45, GRNc, 22, 12)
        self.nar("Now both N and E vary between members of the ensemble, from zero upward. Why does this ensemble still give the same thermodynamics? Again, measure the spread. Start with the mean particle number. Differentiate it with respect to alpha, keeping beta and the levels fixed. The result is minus the mean square fluctuation of N. Now alpha is minus mu over k T. So the fluctuation is k T times the rate of change of the mean number with chemical potential. Divide by N squared to get the relative fluctuation of the density. Like the energy result, it ties a fluctuation to a response.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(a4), Create(B(a4))],
                 [FadeIn(a5), FadeIn(t1)],
                 FadeIn(t2),
                 still())

    def sc20_kappa(self):
        h = H("The link with compressibility")
        a1 = E(r"v=\frac{V}{\bar N},\qquad d\mu=v\,dP-s\,dT", 0, 2.4, 40, 10)
        t1 = N("v: volume per particle;  s: entropy per particle", 0, 1.6, GREY_B, 22, 12)
        a2 = E(r"\frac{\langle(\Delta n)^2\rangle}{n^2}=\frac{kTv^2}{V^2}\left(\frac{\partial(V/v)}{\partial\mu}\right)_{T,V}=-\frac{kT}{V}\left(\frac{\partial v}{\partial\mu}\right)_T", 0, 0.45, 38, 12)
        a3 = E(r"(d\mu)_T=v\,dP\ \Rightarrow\ \frac{\langle(\Delta n)^2\rangle}{n^2}=-\frac{kT}{V}\,\frac1v\left(\frac{\partial v}{\partial P}\right)_T", 0, -0.85, 38, 12)
        a4 = E(r"\frac{\langle(\Delta n)^2\rangle}{n^2}=\frac{kT}{V}\,\kappa_T", 0, -2.2, 48, 9, GLD)
        t2 = N(r"$\kappa_T$: isothermal compressibility; ideal gas $\kappa_T=1/P$, giving $1/\bar N$", 0, -3.35, GRNc, 22, 12)
        self.nar("We can turn this into something measurable. Let v be the volume per particle. At fixed temperature, a thermodynamic identity says the change in mu is v times the change in pressure. Write N as V over v, and differentiate at fixed volume. Then replace the derivative with respect to mu by one with respect to pressure. What appears is the isothermal compressibility, the fractional shrinking per unit pressure. The relative mean square fluctuation is k T over V times kappa T. A soft substance has large density fluctuations. For an ideal gas, kappa T is one over P, and we get back one over N.",
                 [FadeIn(h), FadeIn(a1), FadeIn(t1)],
                 still(),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(a4), Create(B(a4))],
                 still(),
                 still(),
                 FadeIn(t2))

    def sc20b_numbers(self):
        h = H("Worked numbers: fluctuations in air")
        big = R(-3.8, 0.0, 4.6, 4.0, GREY_B, 0.04, 2)
        small = R(-3.8, 0.0, 1.2, 1.2, GLD, 0.05, 4)
        gas = cloud(-3.8, 0.0, 4.3, 3.7, 60, BLUEc, 31, 0.05)
        ls = N("a cube 1 micrometre on a side", -3.8, -2.5, GLD, 22, 5.4)
        a1 = E(r"\bar N=\frac{PV}{kT}\approx2.4\times10^{7}", 3.1, 2.2, 40, 6.6)
        a2 = E(r"\frac{\Delta N}{\bar N}=\frac{1}{\sqrt{\bar N}}\approx2\times10^{-4}", 3.1, 0.8, 40, 6.6, GLD)
        t1 = N("about 5000 molecules in and out of the average", 3.1, -0.3, WHITE, 22, 6.4)
        t2 = N("cube 10 nm on a side: about 24 molecules, spread about 20%", 3.1, -1.4, HOT, 22, 6.4)
        t3 = N("air at 1 atm and 300 K, treated as ideal", 3.1, -2.6, GREY_B, 20, 6.4)
        self.nar("How big is this in ordinary air? Take a cube one micrometre on a side, at room temperature and one atmosphere. On average it holds about twenty four million molecules. The relative spread is one over the square root of that, about two parts in ten thousand. So the number wanders by roughly five thousand molecules. Shrink the cube to ten nanometres on a side. Now it holds only about two dozen molecules, and the number swings by about twenty percent. Smoothness of matter is a matter of scale.",
                 [FadeIn(h), Create(big), FadeIn(gas)],
                 [Create(small), FadeIn(ls), FadeIn(t3)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(B(a2))],
                 FadeIn(t1),
                 [ApplyMethod(small.scale, 0.35), Transform(ls, N("a cube 10 nm on a side", -3.8, -2.5, GLD, 22, 5.4))],
                 FadeIn(t2),
                 still())

    def sc21_critical(self):
        h = H("The exception: near a phase transition")
        ax = Ax(-5.8, -2.6, 5.0, 4.2, (0, 4), (0, 3.4))
        fr = ax.frame("volume per particle v", "pressure P")
        def iso(tr):
            return lambda v: 1.0 + (tr - 1) * (1.6 - 0.45 * (v - 2)) - 0.16 * (v - 2) ** 3
        c1 = ax.curve(iso(2.0), HOT, 0.4, 3.8)
        c2 = ax.curve(iso(1.5), GLD, 0.4, 3.8)
        c3 = ax.curve(iso(1.0), BLUEc, 0.4, 3.8)
        cp = ax.dot(2, 1.0, WHITE, 0.1)
        lcp = ax.lab("flat: critical point", 1.1, 0.35, WHITE)
        a1 = E(r"\kappa_T=-\frac1v\left(\frac{\partial v}{\partial P}\right)_T\to\infty", 3.3, 2.2, 38, 6)
        t1 = N("schematic isotherms", -3.3, -3.45, GREY_B, 20, 4)
        a2 = E(r"\kappa_T(T_c)\sim N^{\gamma/(d\nu)}\approx N^{0.65}", 3.3, 0.9, 36, 6)
        a3 = E(r"\Delta N=\sqrt{\langle(\Delta N)^2\rangle}\sim N^{0.83}", 3.3, -0.3, 38, 6, GLD)
        t2 = N("γ, ν: critical exponents;  d = 3: dimension", 3.3, -1.3, GREY_B, 20, 6)
        t3 = N("huge density fluctuations scatter light: critical opalescence", 3.3, -2.3, GRNc, 22, 6)
        t4 = N("here the grand canonical picture is the right one", 3.8, -3.3, WHITE, 22, 6)
        self.nar("Normally kappa T is a finite number, so the relative fluctuation is of order one over root N. There is an important exception. At a phase transition the isotherms become flat, so a small pressure change moves the volume enormously. At a critical point the compressibility diverges. In a finite sample it then grows with the size of the sample. For the liquid and gas critical point, it grows roughly as N to the power zero point six five. So the fluctuation of N grows like N to the zero point eight three, much faster than root N. Density fluctuations then occur on the scale of the wavelength of light. The fluid turns milky, which is called critical opalescence. In such a region the ensembles may disagree. The grand canonical one gives the correct physical picture.",
                 [FadeIn(h)],
                 [FadeIn(fr), Create(c1), FadeIn(t1)],
                 [Create(c2), Create(c3), FadeIn(cp), FadeIn(lcp)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 [FadeIn(a3), Create(B(a3)), FadeIn(t2)],
                 still(),
                 FadeIn(t3),
                 still(),
                 FadeIn(t4))

    def sc22_dE(self):
        h = H("Energy fluctuations in the grand ensemble")
        a1 = E(r"\langle(\Delta E)^2\rangle=-\left(\frac{\partial\bar E}{\partial\beta}\right)_{z,V}=kT^2\left(\frac{\partial U}{\partial T}\right)_{z,V}", 0, 2.4, 38, 11)
        a2 = E(r"\left(\frac{\partial U}{\partial T}\right)_{z,V}=\left(\frac{\partial U}{\partial T}\right)_{N,V}+\left(\frac{\partial U}{\partial N}\right)_{T,V}\left(\frac{\partial N}{\partial T}\right)_{z,V}", 0, 1.1, 36, 12)
        a3 = E(r"\bar N=-\frac{\partial\ln\mathcal{Q}}{\partial\alpha},\ U=-\frac{\partial\ln\mathcal{Q}}{\partial\beta}\ \Rightarrow\ \left(\frac{\partial\bar N}{\partial\beta}\right)_{\alpha}=\left(\frac{\partial U}{\partial\alpha}\right)_{\beta}", 0, -0.25, 36, 12)
        a4 = E(r"\left(\frac{\partial N}{\partial T}\right)_{z,V}=\frac1T\left(\frac{\partial U}{\partial\mu}\right)_{T,V}=\frac1T\left(\frac{\partial U}{\partial N}\right)_{T,V}\left(\frac{\partial N}{\partial\mu}\right)_{T,V}", 0, -1.55, 36, 12)
        a5 = E(r"\langle(\Delta E)^2\rangle=\langle(\Delta E)^2\rangle_{\rm can}+\left[\left(\frac{\partial U}{\partial N}\right)_{T,V}\right]^2\langle(\Delta N)^2\rangle", 0, -3.0, 38, 12, GLD)
        self.nar("Now the energy. As in the canonical case, its mean square fluctuation is minus the beta derivative of the mean energy. Here z is held fixed. That is k T squared times the temperature derivative of U at fixed z. Change variables from z to N. There are then two pieces. The first is the ordinary heat capacity at fixed N. For the second, note that N and U are both first derivatives of log Q. Mixed second derivatives are equal, which links the two cross derivatives. So the T derivative of N can be rewritten through the response of N to mu. Assemble the pieces using the number fluctuation formula. The energy fluctuation is the canonical value, plus an extra term from the fluctuating particle number. Each particle that enters or leaves carries energy with it.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(a2),
                 Create(B(a2, GREY_D)),
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 still(),
                 [FadeIn(a5), Create(B(a5))],
                 still())

    def sc23_equiv(self):
        h = H("The three ensembles compared")
        rows = [("ensemble", "fixed", "central function", "potential"),
                ("microcanonical", "N, V, E", "Ω(N, V, E)", "S = k ln Ω"),
                ("canonical", "N, V, T", "Q = Σ exp(−βE)", "A = −kT ln Q"),
                ("grand canonical", "μ, V, T", "grand sum Σ zᴺ Q(N)", "PV = kT ln(sum)")]
        g = VGroup()
        for j, row in enumerate(rows):
            r = VGroup(*[words(s, 24 if j else 22, GLD if j == 0 else WHITE).move_to(P2(x, 2.1 - 1.0 * j)) for s, x in zip(row, (-5.4, -2.7, 0.7, 4.8))])
            g.add(r)
        ln = L((-6.7, 1.6), (6.7, 1.6), GREY_B, 2)
        t1 = N("relative fluctuations ~ 1/√N: about one in 10¹² for a mole", 0, -2.0, GRNc, 24, 12)
        t2 = N("so: use whichever ensemble makes the calculation easiest", 0, -2.8, GLD, 26, 12)
        t3 = N("exception: phase transitions and critical points", 0, -3.55, REDc, 22, 12)
        self.nar("Let us put the three ensembles side by side. The microcanonical ensemble fixes energy, and counts states. The canonical ensemble fixes temperature, and its partition function gives the free energy. The grand canonical ensemble also fixes the chemical potential, and gives the pressure. In each step a fixed quantity is replaced by its partner, which is then held fixed. The price is that the first quantity fluctuates. But the relative fluctuations are tiny in large systems. So all three give the same thermodynamics, and we choose the easiest. The exception is the neighbourhood of a phase transition.",
                 [FadeIn(h), FadeIn(g[0]), Create(ln)],
                 FadeIn(g[1]),
                 FadeIn(g[2]),
                 FadeIn(g[3]),
                 still(),
                 still(),
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(t3))

    # ------------------------------------------------------------ 4.6
    def sc24_phasePT(self):
        h = H("Phase diagrams: pressure and temperature")
        ax = Ax(-5.8, -2.8, 7.0, 4.6, (0, 10), (0, 10))
        fr = ax.frame("temperature T", "pressure P")
        sub = ax.curve(lambda t: 2.0 * np.exp(3.9 * (t - 4) / max(t, 0.3)), BLUEc, 0.8, 4)
        vap = ax.curve(lambda t: 2.0 * np.exp(1.3862944 * (t - 4) / (t) * 7 / 3), GLD, 4, 7)
        mel = ax.curve(lambda t: 2.0 + 13 * (t - 4), GRNc, 4, 4.6)
        tp = ax.dot(4, 2, WHITE, 0.11)
        cp = ax.dot(7, 8.0, REDc, 0.11)
        ls = ax.lab("solid", 2.0, 5.5, BLUEc, 28)
        ll = ax.lab("liquid", 6.0, 8.5, GRNc, 28)
        lv = ax.lab("vapour", 7.5, 1.8, GLD, 28)
        lsc = ax.lab("supercritical fluid", 8.8, 9.6, GREY_B, 22)
        ltp = ax.lab("triple", 4.7, 1.2, WHITE)
        lcp = ax.lab("critical", 7.8, 7.6, REDc)
        t0 = N("argon (not to scale)", 4.6, 2.3, GREY_B, 22, 4.6)
        t1 = N("triple point: 83.8 K, 68.9 kPa", 4.6, 1.15, WHITE, 22, 4.8)
        t2 = N("critical point: 150.7 K, 4.86 MPa", 4.6, 0.0, REDc, 22, 4.8)
        t3 = N("phase: thermodynamic functions are analytic", 4.6, -1.3, GREY_B, 22, 4.6)
        t4 = N("transition: points, lines or surfaces where they are not", 4.6, -2.5, GLD, 22, 4.6)
        self.nar("Statistical mechanics is used above all to understand phases of matter and the transitions between them. A phase is a region in the diagram where the thermodynamic functions vary smoothly, that is, analytically. A transition is where they stop being analytic. Argon is a good example, because many materials look similar. Plot pressure against temperature. At low temperature there is a solid. There is also a liquid and a vapour. A line separates solid from vapour. Another separates liquid from vapour. A steep one separates solid from liquid. The three lines meet at the triple point, where all three phases coexist. For argon that is at about eighty four kelvin and sixty nine kilopascals. The liquid and vapour line ends at the critical point, near one hundred and fifty one kelvin. Beyond it lies a single supercritical fluid.",
                 [FadeIn(h)],
                 FadeIn(t3),
                 FadeIn(t4),
                 FadeIn(t0),
                 FadeIn(fr),
                 FadeIn(ls),
                 [FadeIn(ll), FadeIn(lv)],
                 Create(sub),
                 Create(vap),
                 Create(mel),
                 [FadeIn(tp), FadeIn(ltp)],
                 FadeIn(t1),
                 [FadeIn(cp), FadeIn(lcp), FadeIn(t2)],
                 FadeIn(lsc))

    def sc25_phasePv(self):
        h = H("Phase diagrams: pressure and volume")
        ax = Ax(-5.8, -2.8, 7.2, 4.6, (0, 10), (0, 10))
        fr = ax.frame("volume per particle v = V/N", "pressure P")
        dome = VMobject(color=GLD, stroke_width=4).set_points_smoothly([ax.pt(*p) for p in [(2.0, 2.0), (2.3, 4.5), (2.8, 6.2), (3.8, 7.0), (5.2, 6.2), (6.8, 4.4), (8.8, 2.0)]])
        cp = ax.dot(3.8, 7.0, REDc, 0.11)
        lcp = ax.lab("critical point, vc", 4.6, 7.8, REDc)
        ties = VGroup(*[ax.seg((a, p), (b, p), GREY_B, 3, False) for a, b, p in [(2.04, 8.25, 2.55), (2.25, 7.25, 4.0), (2.55, 6.0, 5.4)]])
        tl = ax.seg((1.2, 2.0), (8.8, 2.0), WHITE, 3, False)
        ltl = ax.lab("triple point tie line", 7.0, 1.3, WHITE)
        lliq = ax.lab("liquid", 1.3, 5.6, GRNc, 24)
        lvap = ax.lab("vapour", 8.0, 5.6, BLUEc, 24)
        lco = ax.lab("coexistence", 4.2, 3.2, GLD, 24)
        t1 = N("tie line: two phases share P and T but differ in v", 4.6, 1.2, WHITE, 22, 4.6)
        t2 = N("volume, entropy and energy densities jump: first order transition", 4.6, -0.3, HOT, 22, 4.6)
        t3 = N("jump shrinks to zero at the critical point: continuous (second order) transition", 4.6, -2.0, REDc, 22, 4.6)
        t4 = N("schematic", 4.6, -3.3, GREY_B, 20, 3)
        self.nar("The same information looks different against volume per particle. Now each coexistence line opens into a region. Inside this dome, liquid and vapour exist side by side. A horizontal tie line joins the two phases that share that pressure and temperature. Their volumes per particle are very different. The lowest of these lines is the triple point line, where solid joins in. Entropy and energy per particle jump too. Such a transition is called first order. Going up in temperature, the two volumes approach each other. At the critical point they merge at a single value v c. There the densities are continuous, so it is called a continuous, or second order, transition. Yet it is still singular, since the specific heat and compressibility diverge.",
                 [FadeIn(h), FadeIn(fr), FadeIn(t4)],
                 Create(dome),
                 [FadeIn(lliq), FadeIn(lvap), FadeIn(lco)],
                 [Create(ties[0]), FadeIn(t1)],
                 still(),
                 [Create(tl), FadeIn(ltl)],
                 FadeIn(t2),
                 still(),
                 [Create(ties[1]), Create(ties[2])],
                 [FadeIn(cp), FadeIn(lcp)],
                 FadeIn(t3),
                 still())

    def sc26_phases(self):
        h = H("The three phases, and helium")
        t1 = N("vapour: low density, nearly ideal, P = nkT plus virial corrections", -0.0, 2.4, BLUEc, 24, 12.4)
        t2 = N("liquid: dense, strongly interacting, short-range order only", 0, 1.6, GRNc, 24, 12.4)
        t3 = N("solid: long-range crystal order (argon: face centred cubic)", 0, 0.8, HOT, 24, 12.4)
        t4 = N("correlation length diverges at critical points: universal behaviour", 0, 0.0, GLD, 24, 12.4)
        a1 = E(r"\lambda=\frac{h}{\sqrt{2\pi mkT}}\ \sim\ \text{spacing}\ \Rightarrow\ \text{quantum statistics matters}", 0, -0.95, 36, 12)
        c1 = N("helium-4 (bosons): liquid down to T = 0; solid only above about 25 atm; superfluid below 2.17 K", -3.4, -2.55, WHITE, 22, 6)
        c2 = N("helium-3 (fermions): solid above about 30 atm; no superfluid near 1 K, only at millikelvins", 3.4, -2.55, WHITE, 22, 6)
        self.nar("In brief, the vapour is a thin gas, well described by the ideal gas law with small corrections. The liquid is dense, and its molecules interact strongly, with order only over short distances. The solid is a crystal with order over long distances. Near a critical point the distance over which fluctuations are correlated grows without limit. Very different materials then behave in the same way. Classical mechanics explains a great deal of this. Quantum mechanics takes over when the thermal wavelength becomes comparable to the spacing of the atoms. Liquid helium is the classic case. Helium four stays liquid down to absolute zero at ordinary pressure. Below about two point one seven kelvin it becomes a superfluid, which flows without viscosity. It is made of bosons, and this is linked to Bose and Einstein condensation. Helium three is made of fermions. It has no superfluid near one kelvin, and pairs up only at a few thousandths of a kelvin.",
                 [FadeIn(h)],
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(t3),
                 FadeIn(t4),
                 still(),
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(c1),
                 still(),
                 Create(B(c1)),
                 still(),
                 FadeIn(c2),
                 still())

    # ------------------------------------------------------------ 4.7
    def sc27_gibbs(self):
        h = H("Phase equilibrium: equal chemical potentials")
        cyl = R(-4.2, -0.3, 3.6, 4.0, GREY_B, 0.03, 4)
        piston = R(-4.2, 1.8, 3.6, 0.25, GLD, 0.6)
        liq = R(-4.2, -1.55, 3.5, 1.4, BLUEc, 0.3, 1)
        vap = cloud(-4.2, 0.45, 3.2, 2.0, 14, HOT, 13, 0.09)
        la = N("vapour A", -4.2, 2.35, HOT, 22, 3)
        lb = N("liquid B", -4.2, -2.65, BLUEc, 22, 3)
        a1 = E(r"G=U-TS+PV=A+PV=N\mu(P,T)", 2.9, 2.3, 38, 7.6, GLD)
        t1 = N("fixed P and T; N = Nᴬ + Nᴮ", 2.9, 1.4, GREY_B, 22, 6.4)
        a2 = E(r"G=G_A(N_A,P,T)+G_B(N_B,P,T)", 2.9, 0.4, 36, 7)
        a3 = E(r"dG=(\mu_A-\mu_B)\,dN_A\ \leq\ 0", 2.9, -0.8, 42, 7)
        t2 = N("μᴬ > μᴮ: particles move to B", 2.9, -1.8, WHITE, 24, 7)
        a4 = E(r"\text{coexistence: }\ \mu_A=\mu_B", 2.9, -2.9, 44, 7, GRNc)
        self.nar("What decides where the boundaries lie? At fixed temperature and pressure, the relevant potential is the Gibbs free energy G. For a single substance, G is N times the chemical potential. So mu is the Gibbs free energy per molecule. Put vapour and liquid together in a cylinder under a piston, at fixed pressure and temperature. The total G is the sum of the two parts. Move a few molecules from one phase to the other. G changes by the difference of chemical potentials times the number moved into the vapour. Equilibrium means G is as small as possible. So if the vapour has the larger mu, molecules condense. If it has the smaller mu, liquid evaporates. Both phases can persist only when the two chemical potentials are equal.",
                 [FadeIn(h), Create(cyl), FadeIn(piston), FadeIn(liq), FadeIn(vap), FadeIn(la), FadeIn(lb)],
                 FadeIn(a1),
                 still(),
                 Create(B(a1)),
                 FadeIn(t1),
                 FadeIn(a2),
                 [ApplyMethod(vap[0].shift, DOWN * 1.0)],
                 FadeIn(a3),
                 still(),
                 FadeIn(t2),
                 ApplyMethod(vap[1].shift, DOWN * 0.8),
                 [FadeIn(a4), Create(B(a4, GRNc))])

    def sc28_water(self):
        h = H("Water near its boiling point")
        ax = Ax(-5.6, -2.7, 6.0, 4.2, (95, 105), (0.8, 1.2))
        fr = ax.frame("temperature (°C)", "pressure (atm)")
        cu = ax.curve(lambda t: np.exp(4890 * (1 / 373.15 - 1 / (273.15 + t))), GLD, 95, 105)
        p1 = ax.dot(100, 1.0, GRNc, 0.11)
        p2 = ax.dot(99, 0.965, HOT, 0.11)
        p3 = ax.dot(99, 1.0, REDc, 0.11)
        ll = ax.lab("liquid", 97.0, 1.1, BLUEc, 26)
        lv = ax.lab("vapour", 102.8, 0.9, HOT, 26)
        tk = VGroup(ax.tick(97, "97"), ax.tick(99, "99"), ax.tick(100, "100"), ax.tick(103, "103"))
        t1 = N("99 °C: coexistence pressure 0.965 atm", 4.0, 1.9, HOT, 22, 5.6)
        t2 = N("push to 1 atm at 99 °C: all vapour condenses", 4.0, 0.7, REDc, 22, 5.6)
        t3 = N("100 °C, 1 atm: any mixture is in equilibrium", 4.0, -0.5, GRNc, 22, 5.6)
        a1 = E(r"L_v=2260\ \text{kJ/kg}=540\ \text{cal/g}", 4.0, -1.8, 36, 5.6)
        t4 = N("latent heat: heat needed to turn liquid into vapour", 4.0, -2.8, GREY_B, 20, 5.6)
        self.nar("Water is the familiar example. Here is the liquid and vapour boundary near one hundred degrees. At ninety nine degrees, water and steam coexist at zero point nine six five atmospheres. Now hold the temperature, and raise the applied pressure to one atmosphere. The system is out of equilibrium. It shrinks as steam condenses, until only liquid remains. At one hundred degrees and one atmosphere the chemical potentials are equal. Then any proportion of liquid and steam is in equilibrium. Adding heat changes the proportion, not the temperature. The heat needed per kilogram is the latent heat of vaporization, about two thousand two hundred and sixty kilojoules.",
                 [FadeIn(h)],
                 [FadeIn(fr), FadeIn(tk), cont(Create(cu), 2), FadeIn(ll), FadeIn(lv)],
                 [FadeIn(p2), FadeIn(t1)],
                 [FadeIn(p3), FadeIn(t2)],
                 still(),
                 Indicate(p3, color=REDc),
                 [FadeIn(p1), FadeIn(t3)],
                 still(),
                 still(),
                 [FadeIn(a1), FadeIn(t4)])

    def sc29_clapeyron(self):
        h = H("The Clausius-Clapeyron equation")
        a1 = E(r"\mu_A\big(P_\sigma(T),T\big)=\mu_B\big(P_\sigma(T),T\big)", 0, 2.4, 40, 10)
        t1 = N("Pσ(T): coexistence pressure along the boundary", 0, 1.6, GREY_B, 22, 12)
        a2 = E(r"\left(\frac{\partial\mu_A}{\partial T}\right)_P+\left(\frac{\partial\mu_A}{\partial P}\right)_T\frac{dP_\sigma}{dT}=\left(\frac{\partial\mu_B}{\partial T}\right)_P+\left(\frac{\partial\mu_B}{\partial P}\right)_T\frac{dP_\sigma}{dT}", 0, 0.45, 36, 12)
        a3 = E(r"s=-\left(\frac{\partial\mu}{\partial T}\right)_P,\qquad v=\left(\frac{\partial\mu}{\partial P}\right)_T", 0, -0.8, 38, 11)
        a4 = E(r"-s_A+v_A\frac{dP_\sigma}{dT}=-s_B+v_B\frac{dP_\sigma}{dT}", 0, -1.9, 38, 11)
        a5 = E(r"\frac{dP_\sigma}{dT}=\frac{s_B-s_A}{v_B-v_A}=\frac{\Delta s}{\Delta v}=\frac{L}{T\,\Delta v}", 0, -3.15, 44, 11, GLD)
        self.nar("Equality of chemical potentials holds all along the boundary line. Call the pressure on that line P sigma of T. So the two mu values are equal as functions of temperature. Differentiate both sides along the line. Each side has a direct temperature change, and a change through the pressure. The two derivatives of mu are familiar. The temperature one is minus the entropy per particle. The pressure one is the volume per particle. Substitute them. Then solve for the slope of the line. It is the jump in entropy divided by the jump in volume. With L equal to T times the entropy jump, the latent heat per particle, we get the Clausius and Clapeyron equation. It holds for every first order transition.",
                 [FadeIn(h)],
                 FadeIn(t1),
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 Indicate(a3, color=BLUEc, scale_factor=1.04),
                 still(),
                 FadeIn(a4),
                 still(),
                 [FadeIn(a5)],
                 Create(B(a5)),
                 still())

    def sc30_boil(self):
        h = H("Worked numbers: the slope of the boundaries")
        t1 = N("boiling water at 373 K", -3.4, 2.4, HOT, 26, 6)
        a1 = E(r"\Delta v=1.673-0.001=1.672\ \text{m}^3/\text{kg}", -3.4, 1.5, 34, 6.2)
        a2 = E(r"\frac{dP}{dT}=\frac{2.26\times10^6}{373\times1.672}\approx3.6\ \text{kPa/K}", -3.4, 0.3, 34, 6.2, GLD)
        a3 = E(r"=0.036\ \text{atm/K}\ \Rightarrow\ P(99^\circ\text{C})\approx0.964\ \text{atm}", -3.4, -0.9, 34, 6.2)
        t2 = N("melting ice at 273 K", 3.4, 2.4, BLUEc, 26, 6)
        a4 = E(r"\Delta v=v_{\rm water}-v_{\rm ice}<0", 3.4, 1.5, 34, 6)
        a5 = E(r"\frac{dP}{dT}\approx-13.5\ \text{MPa/K}", 3.4, 0.3, 36, 6, BLUEc)
        t3 = N("pressure lowers the melting point, unusually", 3.4, -0.9, GREY_B, 22, 6)
        a6 = E(r"\text{ideal dilute vapour: }\ \frac{d\ln P}{dT}\simeq\frac{L}{kT^2}\ \Rightarrow\ P\propto e^{-L/kT}", 0, -2.3, 40, 12)
        t4 = N("same exponential as the solid–vapour model", 0, -3.3, GRNc, 22, 12)
        self.nar("Let us check it for boiling water. Steam at one atmosphere takes about one point six seven cubic metres per kilogram, far more than the liquid. Divide the latent heat by temperature times the volume jump. The slope is about three point six kilopascals per kelvin. That is zero point zero three six atmospheres per kelvin. So one degree lower, the coexistence pressure is about zero point nine six four, matching the measured value. For melting ice the volume jump is negative, because water is denser than ice. So the melting line slopes backwards, very steeply. Raising the pressure lowers the melting point. Finally, if the vapour is nearly ideal and much larger in volume, the equation integrates. The vapour pressure is then close to an exponential in minus L over k T. Our solid and vapour model showed exactly that factor.",
                 [FadeIn(h), FadeIn(t1)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(t2), FadeIn(a4)],
                 FadeIn(a5),
                 FadeIn(t3),
                 still(),
                 FadeIn(a6),
                 FadeIn(t4),
                 still())

    def sc30b_altitude(self):
        h = H("Using the equation: mountains and pressure cookers")
        a1 = E(r"\ln\frac{P}{P_1}=-\frac{L_m}{R}\left(\frac1T-\frac1{T_1}\right)", 0, 2.35, 42, 10, GLD)
        t1 = N("Lm: latent heat per mole;  R: gas constant;  L taken constant, vapour ideal", 0, 1.15, GREY_B, 22, 12)
        a2 = E(r"\text{water: }\ L_m/R\approx4890\ \text{K},\quad T_1=373\ \text{K},\quad P_1=1\ \text{atm}", 0, 0.35, 36, 11)
        t2 = N("about 3 km up: P ≈ 0.70 atm", -3.4, -0.9, BLUEc, 26, 6)
        a3 = E(r"T_{\rm boil}\approx363\ \text{K}=90^\circ\text{C}", -3.4, -2.0, 42, 6, BLUEc)
        t3 = N("pressure cooker: P = 2 atm", 3.4, -0.9, HOT, 26, 6)
        a4 = E(r"T_{\rm boil}\approx394\ \text{K}=121^\circ\text{C}", 3.4, -2.0, 42, 6, HOT)
        t4 = N("food cooks faster in hotter water", 0, -3.2, GRNc, 24, 12)
        self.nar("The integrated form is very practical. Take the latent heat per mole as constant, and the vapour as ideal. Then the logarithm of the pressure ratio is linear in the difference of inverse temperatures. For water, the latent heat over the gas constant is about four thousand eight hundred and ninety kelvin. The reference point is boiling at one atmosphere. About three kilometres above sea level, the air pressure is near zero point seven atmospheres. Solving for T, water there boils at about ninety degrees. Inside a pressure cooker at two atmospheres, it boils at about one hundred and twenty one degrees. That is why food cooks slowly on a mountain and quickly under pressure.",
                 [FadeIn(h)],
                 FadeIn(t1),
                 [FadeIn(a1), Create(B(a1))],
                 FadeIn(a2),
                 still(),
                 FadeIn(t2),
                 FadeIn(a3),
                 [FadeIn(t3), FadeIn(a4)],
                 FadeIn(t4))

    def sc31_triple(self):
        h = H("At a triple point")
        a1 = E(r"\mu_A=\mu_B=\mu_C", -3.3, 2.3, 46, 6, GLD)
        t1 = N("two equations for two unknowns: one point (T, P)", -3.3, 1.3, GREY_B, 22, 6.4)
        a2 = E(r"\Delta s_{AB}+\Delta s_{BC}+\Delta s_{CA}=0", -3.3, 0.0, 36, 6.4)
        a3 = E(r"\Delta v_{AB}+\Delta v_{BC}+\Delta v_{CA}=0", -3.3, -1.0, 36, 6.4)
        o = P2(3.4, -0.3)
        ls = VGroup(*[Line(o, o + 2.4 * P2(np.cos(a), np.sin(a)), color=c, stroke_width=4) for a, c in [(1.42, GRNc), (0.55, GLD), (3.95, BLUEc)]])
        ext = VGroup(*[DashedLine(o, o - 1.8 * P2(np.cos(a), np.sin(a)), color=c, stroke_width=2) for a, c in [(1.42, GRNc), (0.55, GLD), (3.95, BLUEc)]])
        d = Dot(o, radius=0.12)
        ph = VGroup(N("solid", 1.9, 1.0, BLUEc, 26, 2), N("liquid", 4.5, 1.4, GRNc, 26, 2), N("vapour", 5.0, -1.3, GLD, 26, 2))
        t2 = N("each line, extended, points into the third phase", 3.4, -3.0, WHITE, 22, 6)
        self.nar("Where three phases meet, all three chemical potentials are equal. That is two equations for the two unknowns T and P. So a pure substance has an isolated triple point. The entropy jumps around the three transitions add to zero. So do the volume jumps, since going round the loop returns us to the start. This ties the three slopes to each other. Stability adds that each coexistence line, continued past the triple point, runs into the region of the third phase.",
                 [FadeIn(h), Create(ls), FadeIn(d), FadeIn(ph), FadeIn(a1)],
                 FadeIn(t1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 [Create(ext), FadeIn(t2)])

    def sc32_recap(self):
        h = H("Summary of the grand canonical ensemble")
        rows = VGroup(
            E(r"P_{r,s}\propto e^{(\mu N_r-E_s)/kT},\qquad z=e^{\mu/kT}", 0, 2.4, 36, 11),
            E(r"\mathcal{Q}=\sum_Nz^NQ_N,\qquad PV=kT\ln\mathcal{Q},\qquad\bar N=z\,\partial_z\ln\mathcal{Q}", 0, 1.4, 36, 12),
            E(r"\text{ideal gas: }\mathcal{Q}=e^{zQ_1};\qquad\text{localized: }\mathcal{Q}=(1-z\phi)^{-1}", 0, 0.35, 36, 12),
            E(r"\langle(\Delta N)^2\rangle=kT\,\frac{\partial\bar N}{\partial\mu},\qquad\frac{\langle(\Delta n)^2\rangle}{n^2}=\frac{kT\kappa_T}{V}", 0, -0.75, 36, 12),
            E(r"\langle(\Delta E)^2\rangle=\langle(\Delta E)^2\rangle_{\rm can}+(\partial U/\partial N)^2\langle(\Delta N)^2\rangle", 0, -1.85, 36, 12),
            E(r"\text{coexistence: }\mu_A=\mu_B,\qquad\frac{dP}{dT}=\frac{L}{T\Delta v}", 0, -2.95, 36, 12),
        )
        self.nar("To summarise, a system open to energy and particles has Gibbs factor probabilities. The grand partition function adds up canonical ones, weighted by powers of the fugacity, and its logarithm is P V over k T. We solved the ideal gas and localized particles, and from them the vapour pressure of a solid. Number fluctuations are set by the compressibility. Energy fluctuations gain a term from the changing number of particles. Phases coexist when their chemical potentials agree, and the boundary slopes obey Clausius and Clapeyron. Next we follow a single particle jostled by its surroundings, the random walk.",
                 [FadeIn(h), FadeIn(rows[0])],
                 FadeIn(rows[1]),
                 FadeIn(rows[2]),
                 FadeIn(rows[3]),
                 FadeIn(rows[4]),
                 FadeIn(rows[5]),
                 still())

    def sc33_end(self):
        self.end_card("SM05", "Random walks, Brownian motion and diffusion", course=COURSE)
