"""SM02: Basic principles of equilibrium statistical mechanics and the microcanonical ensemble."""
import itertools
from math import lgamma
from smhelp_H import *


def gas(cx, cy, w, h, n, col, seed, r=0.045):
    rng = np.random.RandomState(seed)
    return VGroup(*[Dot(P2(cx + rng.uniform(-0.46, 0.46) * w, cy + rng.uniform(-0.46, 0.46) * h), radius=r, color=col) for _ in range(n)])


def vessel(cx, cy, w, h, col=GREY_B):
    return Rectangle(width=w, height=h, color=col, stroke_width=4).move_to(P2(cx, cy))


class SM02(PH):
    def sc00_title(self):
        self.title_card("SM02", "Basic principles and the microcanonical ensemble", course=COURSE)

    def sc01_plan(self):
        h = sec("The question of statistical mechanics")
        v = vessel(-4.0, 0.4, 4.2, 3.6)
        d = gas(-4.0, 0.4, 4.2, 3.6, 80, EC, 1)
        top = E(r"N\sim10^{23},\quad V,\quad E", (-4.0, -2.1), 36, GLD)
        rows = VGroup(*[pill(s, c, 6.0, 0.62, 21) for s, c in [
            ("macrostates and microstates", EC), ("equilibrium and entropy", GF), ("the classical ideal gas", PHI),
            ("the Gibbs paradox", BC), ("phase space and Liouville", RHO), ("the microcanonical ensemble", EC),
            ("quantum states and cells", GF)]])
        for i, r in enumerate(rows):
            r.move_to(P2(3.2, 2.4 - 0.78 * i))
        self.nar("Here is a box of gas. It holds a huge number of molecules, N, in a volume V, with total energy E. Thermodynamics describes it with a handful of quantities, such as temperature, pressure and entropy. Mechanics describes it with the positions and velocities of every molecule. Statistical mechanics is the bridge between the two descriptions. In this lecture we lay its foundation. We count the ways a system can arrange itself, and find that entropy is the logarithm of that count. We apply this to the ideal gas, and meet a famous paradox about mixing. Then we make the counting precise in phase space, and define our first ensemble. We end with the role of Planck's constant.",
                 [FadeIn(h), Create(v)],
                 [FadeIn(d), FadeIn(top)],
                 still(),
                 ApplyMethod(d.set_color, RHO),
                 still(),
                 still(),
                 [FadeIn(rows[0]), FadeIn(rows[1])],
                 [FadeIn(rows[2]), FadeIn(rows[3])],
                 [FadeIn(rows[4]), FadeIn(rows[5])],
                 FadeIn(rows[6]))

    def sc02_states(self):
        h = sec("Macrostates and microstates")
        v = vessel(-4.3, 0.9, 3.6, 2.6)
        d = gas(-4.3, 0.9, 3.6, 2.6, 40, EC, 2)
        d2 = gas(-4.3, 0.9, 3.6, 2.6, 40, EC, 3)
        d3 = gas(-4.3, 0.9, 3.6, 2.6, 40, EC, 4)
        m1 = E(r"\text{macrostate: }(N,V,E)", (-4.3, -1.0), 36, GLD)
        m2 = E(r"E=\sum_in_i\epsilon_i,\qquad N=\sum_in_i", (-4.3, -2.0), 32)
        m3 = N("n_i particles in the one-particle state of energy ε_i (no interactions)", (-4.3, -2.9), GREY_B, 20, 5.4)
        t1 = N("microstate: the complete detailed state", (3.0, 2.4), EC, 23, 7)
        om = E(r"\Omega(N,V,E)=\text{number of microstates}", (3.0, 1.3), 36, GF)
        t2 = N("extensive: N, V, E grow with system size", (3.0, 0.2), WHITE, 22, 7)
        t3 = N("postulate of equal a priori probabilities: in equilibrium, every microstate compatible with the macrostate is equally likely", (3.0, -1.4), GLD, 23, 6.6)
        t4 = N("everything about equilibrium follows from counting", (3.0, -3.0), BC, 23, 7)
        self.nar("Start with N identical particles in a volume V. For now suppose they barely interact, so the total energy is just the sum of their separate energies. If n i particles have energy epsilon i, then those numbers must add to N. Their energies must add to E. The numbers N, V and E specify the state as we see it from outside. We call this the macrostate. But there are enormously many ways to realise it. The particles can be placed and can move in countless different ways with the same totals. Each complete detailed arrangement is called a microstate. In quantum mechanics a microstate is one independent wavefunction of the whole system. The number of microstates belonging to a macrostate is called omega. It depends on N, V and E. The basic postulate is that an isolated system in equilibrium is equally likely to be in any one of them. There is no deeper reason inside this theory. It is an assumption, and its success justifies it. So the whole problem becomes one of counting. Notice the difference in scale. A macrostate is three numbers, while a microstate needs a list with as many entries as there are particles.",
                 [FadeIn(h), Create(v), FadeIn(d)],
                 still(),
                 FadeIn(m2),
                 FadeIn(m3),
                 FadeIn(m1),
                 hl(m1, GLD),
                 Transform(d, d2),
                 Transform(d, d3),
                 FadeIn(t1),
                 still(),
                 FadeIn(om),
                 FadeIn(t2),
                 FadeIn(t3),
                 still(),
                 still(),
                 FadeIn(t4),
                 still(),
                 still())

    def sc03_count(self):
        h = sec("A first count: one particle in a cubical box")
        e1 = E(r"\epsilon=\frac{h^2}{8mL^2}\left(n_x^2+n_y^2+n_z^2\right),\quad n_x,n_y,n_z=1,2,3,\dots", (0, 2.5), 36, GLD, 11)
        e2 = E(r"\epsilon^*\equiv\frac{8mL^2\epsilon}{h^2}=n_x^2+n_y^2+n_z^2", (0, 1.3), 36)
        a = VGroup(*[pill(str(p), EC, 1.7, 0.55, 22) for p in sorted(set(itertools.permutations((1, 2, 3))))])
        for i, p in enumerate(a):
            p.move_to(P2(-5.4 + 1.9 * (i % 3), -0.3 - 0.7 * (i // 3)))
        la = E(r"\epsilon^*=14:\ \ \Omega=6", (-3.5, 0.45), 34, GF)
        b = VGroup(*[pill(s, PHI, 1.7, 0.55, 22) for s in ["(3, 3, 3)", "(5, 1, 1)", "(1, 5, 1)", "(1, 1, 5)"]])
        for i, p in enumerate(b):
            p.move_to(P2(2.5 + 1.9 * (i % 2), -0.3 - 0.7 * (i // 2)))
        lb = E(r"\epsilon^*=27:\ \ \Omega=4", (3.5, 0.45), 34, GF)
        t = N("the count jumps irregularly from one energy to the next", (0, -2.0), WHITE, 23, 12)
        e3 = E(r"\text{for }N\text{ particles: }\sum_{r=1}^{3N}n_r^2=\frac{8mL^2E}{h^2}", (0, -3.0), 36, BC)
        self.nar("Quantum mechanics makes the count concrete. A particle of mass m in a cube of side L has energy levels set by three positive integers. Here h is Planck's constant. Measure the energy in units of h squared over eight m L squared. Then it is just the sum of the three squared integers. A microstate is one choice of the three integers. At a scaled energy of fourteen there are six states, the orderings of one, two and three. At twenty seven there are four states, although the energy is almost twice as large. So the number of states jumps irregularly with energy. For N particles we need three N integers, whose squares add to the total. Counting these solutions is the whole problem for the ideal gas. We will solve it for large N, where the irregularities disappear.",
                 [FadeIn(h)],
                 FadeIn(e1),
                 still(),
                 FadeIn(e2[0][:8]),
                 FadeIn(e2[0][8:]),
                 still(),
                 [FadeIn(la), FadeIn(a)],
                 [FadeIn(lb), FadeIn(b)],
                 FadeIn(t),
                 FadeIn(e3),
                 hl(e3, BC),
                 still())

    def sc04_contact(self):
        h = sec("Two systems in thermal contact")
        v1 = vessel(-4.9, 1.3, 2.4, 2.2, EC)
        v2 = vessel(-2.5, 1.3, 2.4, 2.2, BC)
        d1 = gas(-4.9, 1.3, 2.4, 2.2, 20, EC, 5)
        d2 = gas(-2.5, 1.3, 2.4, 2.2, 30, BC, 6)
        wall = Line(P2(-3.7, 0.2), P2(-3.7, 2.4), color=GLD, stroke_width=8)
        fl = arr(P2(-4.3, -0.15), P2(-3.1, -0.15), GLD, 5)
        lab = VGroup(E(r"A_1:\ (N_1,V_1,E_1)", (-5.0, -0.7), 28, EC), E(r"A_2:\ (N_2,V_2,E_2)", (-2.2, -0.7), 28, BC))
        f1 = E(r"E^{(0)}=E_1+E_2=\text{const}", (3.3, 2.4), 36, GLD)
        f2 = E(r"\Omega^{(0)}(E_1)=\Omega_1(E_1)\,\Omega_2(E^{(0)}-E_1)", (3.3, 1.2), 34)
        f3 = E(r"\frac{\partial\ln\Omega_1}{\partial E_1}=\frac{\partial\ln\Omega_2}{\partial E_2}", (3.3, -0.2), 38, GF)
        f4 = E(r"\beta\equiv\left(\frac{\partial\ln\Omega(N,V,E)}{\partial E}\right)_{N,V}", (3.3, -1.7), 36)
        f5 = E(r"\text{equilibrium: }\beta_1=\beta_2", (3.3, -3.0), 40, BC)
        t = N("wall passes energy, not particles", (-3.7, -1.7), GREY_B, 21, 6)
        t2 = N("the most probable split: the one with the most microstates", (-3.7, -2.7), WHITE, 22, 6)
        self.nar("Now take two such systems, each with its own macrostate. Bring them into contact through a wall that passes energy but not particles. The volumes and particle numbers stay fixed. Energy can flow, so E one and E two can change. But the combined system is isolated, so their sum is constant. For a given split, any microstate of the first can go with any microstate of the second. So the number of microstates of the whole is the product of the two counts. All of these combined microstates are equally likely. Hence the most probable split of the energy is the one with the largest product. To find it, take the logarithm, which turns the product into a sum. Differentiate with respect to E one, remembering that E two falls when E one rises. The maximum occurs where the two slopes of log omega are equal. Give this slope a name, beta. It is the rate at which log omega grows with energy. So two systems are in equilibrium when their values of beta are equal.",
                 [FadeIn(h), Create(v1), Create(v2), FadeIn(d1), FadeIn(d2)],
                 [Create(wall), FadeIn(t)],
                 FadeIn(lab),
                 Create(fl),
                 FadeIn(f1),
                 still(),
                 FadeIn(f2),
                 still(),
                 FadeIn(t2),
                 hl(f2, GLD),
                 still(),
                 FadeIn(f3),
                 FadeIn(f4),
                 still(),
                 FadeIn(f5))

    def sc05_sharp(self):
        h = sec("How sharp is the most probable split?")
        f0 = E(r"\Omega_1\propto E_1^{3N_1/2}\ \text{(ideal gas, shown later)},\qquad N_1=N_2", (0, 2.6), 34, GLD, 11)
        ax = Ax(-6.0, -2.4, 5.2, 4.1, (0, 1), (0, 1.1), r"E_1/E^{(0)}", "", xt=(0.25, 0.5, 0.75))

        def prod(n):
            a = 1.5 * n
            return lambda x: 0.0 if x <= 0 or x >= 1 else np.exp(a * np.log(4 * x * (1 - x)))
        c = ax.curve(prod(2), EC, n=600)
        labs = [E(r"N_1=%s" % s, (-1.4, 1.2), 34, EC) for s in ("2", "10", "1000")]
        t = N("product Ω₁Ω₂ divided by its maximum", (-3.0, -3.3), GREY_B, 20, 6)
        f1 = E(r"\text{peak at }\frac{E_1}{E^{(0)}}=\frac{N_1}{N_1+N_2}", (3.5, 1.3), 36)
        f2 = E(r"\text{width}\approx\frac{1}{2\sqrt{3N_1}}", (3.5, 0.0), 36, GF)
        f3 = E(r"N_1=10:\ 0.091\qquad N_1=1000:\ 0.0091", (3.5, -1.3), 32)
        f4 = E(r"N_1=10^{22}:\ \ \text{width}\approx3\times10^{-12}", (3.5, -2.4), 34, BC)
        self.nar("Most probable is a weak phrase until we see how sharp the peak is. Borrow a result we derive shortly. For an ideal gas, omega grows as the energy to the power three N over two. Take two equal amounts of gas and plot the product of the counts, divided by its largest value. With two particles each, the curve is broad. Many different splits are reasonably likely. With ten particles each it is already much narrower. With a thousand it is a thin spike. The peak sits where each system gets energy in proportion to its particle number. The relative width falls like one over the square root of the number of particles. It is about nine percent for ten particles and under one percent for a thousand. For a macroscopic sample it is a few parts in ten to the twelve. So the most probable split is, in practice, the only one ever observed.",
                 FadeIn(h),
                 still(),
                 FadeIn(f0),
                 [Create(ax.g), FadeIn(t)],
                 [Create(c), FadeIn(labs[0])],
                 still(),
                 [Transform(c, ax.curve(prod(10), EC, n=600)), ReplacementTransform(labs[0], labs[1])],
                 [Transform(c, ax.curve(prod(1000), EC, n=900)), ReplacementTransform(labs[1], labs[2])],
                 [FadeIn(f1), Create(ax.vline(0.5, GLD, 1.05))],
                 FadeIn(f2),
                 FadeIn(f3),
                 FadeIn(f4),
                 still())

    def sc06_entropy(self):
        h = sec("Entropy and temperature")
        f1 = E(r"\frac{1}{T}=\left(\frac{\partial S}{\partial E}\right)_{N,V}\quad\text{(thermodynamics)}", (-3.4, 2.4), 34)
        f2 = E(r"\beta=\left(\frac{\partial\ln\Omega}{\partial E}\right)_{N,V}\quad\text{(counting)}", (3.4, 2.4), 34, GF)
        f3 = E(r"S=k\ln\Omega", (0, 0.9), 56, GLD)
        fr = rect(f3)
        f4 = E(r"\beta=\frac{1}{kT}", (0, -0.4), 42)
        f5 = E(r"k=1.381\times10^{-23}\ \text{J/K}\quad(\text{Boltzmann's constant})", (0, -1.4), 34, GREY_B, 11)
        t1 = N("additive: ln(Ω₁Ω₂) = ln Ω₁ + ln Ω₂", (-3.4, -2.4), WHITE, 22, 6)
        t2 = N("maximum entropy in equilibrium: the second law", (3.4, -2.4), WHITE, 22, 6.2)
        t3 = N("Ω = 1: one possible state, S = 0", (-3.4, -3.3), EC, 22, 6)
        t4 = N("equal β with a third system: the zeroth law", (3.4, -3.3), EC, 22, 6.2)
        self.nar("Thermodynamics already knows a quantity that is equal in two bodies at thermal equilibrium, the temperature. And it tells us that the slope of entropy with respect to energy is one over temperature. Our counting found a slope too, namely beta. The two statements match if entropy is proportional to the logarithm of omega. So we write S equals k log omega. This is perhaps the most important formula of the subject. It links a thermodynamic quantity to pure counting. It then follows that beta is one over k T. The constant k is Boltzmann's constant. Its value will be confirmed by the ideal gas. The logarithm is exactly what we need, since counts multiply while entropies add. Entropy rising to a maximum is now just the system moving to the most numerous arrangements. A system with a single possible state has zero entropy. And if two systems each share beta with a third, they share it with each other.",
                 [FadeIn(h)],
                 FadeIn(f1),
                 FadeIn(f2),
                 still(),
                 FadeIn(f3),
                 Create(fr),
                 still(),
                 FadeIn(f4),
                 FadeIn(f5),
                 still(),
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(t3),
                 FadeIn(t4))

    def sc07_more(self):
        h = sec("Exchanging volume and particles")
        v1 = vessel(-5.0, 1.6, 2.2, 1.8, EC)
        v2 = vessel(-2.8, 1.6, 2.2, 1.8, BC)
        d1 = gas(-5.0, 1.6, 2.2, 1.8, 20, EC, 7)
        d2 = gas(-2.8, 1.6, 2.2, 1.8, 20, BC, 8)
        piston = Line(P2(-3.9, 0.7), P2(-3.9, 2.5), color=GLD, stroke_width=8)
        porous = DashedLine(P2(-3.9, 0.7), P2(-3.9, 2.5), color=GLD, stroke_width=8, dash_length=0.16)
        f1 = E(r"\eta=\left(\frac{\partial\ln\Omega}{\partial V}\right)_{N,E}", (-5.3, -0.5), 32, GF)
        f2 = E(r"\zeta=\left(\frac{\partial\ln\Omega}{\partial N}\right)_{V,E}", (-2.0, -0.5), 32, PHI)
        f3 = E(r"dE=T\,dS-P\,dV+\mu\,dN", (3.4, 2.4), 38, GLD)
        f4 = E(r"dS=\frac{dE}{T}+\frac{P}{T}dV-\frac{\mu}{T}dN", (3.4, 1.2), 38)
        f5 = E(r"\eta=\frac{P}{kT},\qquad\zeta=-\frac{\mu}{kT}", (3.4, -0.1), 38, BC)
        t1 = E(r"\text{movable wall: }T_1=T_2,\ P_1=P_2", (3.4, -1.4), 34)
        t2 = E(r"\text{porous wall: }T_1=T_2,\ \mu_1=\mu_2", (3.4, -2.4), 34)
        t3 = N("μ, the chemical potential: energy needed to add one particle at fixed S and V", (-3.6, -2.3), WHITE, 22, 6.2)
        self.nar("What if the wall can also move? Then the two systems can trade volume as well as energy. The same maximization gives a second condition. The slopes of log omega with respect to volume must be equal. Call this slope eta. If the wall lets particles through, there is a third slope, with respect to N. Call it zeta. To see what these mean, compare with the basic relation of thermodynamics. A change of energy comes from heat, from work, and from adding particles. The new symbol mu is the chemical potential. It is the energy cost of adding one particle at fixed entropy and volume. Solve the relation for the change of entropy. Matching it to k times the change of log omega identifies both slopes. Eta is the pressure over k T. Zeta is minus mu over k T. So a movable wall equalizes temperature and pressure. A porous wall equalizes temperature and chemical potential.",
                 [FadeIn(h), Create(v1), Create(v2), FadeIn(d1), FadeIn(d2), Create(piston)],
                 [ApplyMethod(piston.shift, RIGHT * 0.5), Transform(v1, vessel(-4.75, 1.6, 2.7, 1.8, EC)), Transform(v2, vessel(-2.55, 1.6, 1.7, 1.8, BC)), Transform(d2, gas(-2.55, 1.6, 1.7, 1.8, 20, BC, 8))],
                 still(),
                 FadeIn(f1),
                 hl(f1, GF),
                 [FadeOut(piston), FadeIn(porous), Transform(v1, vessel(-5.0, 1.6, 2.2, 1.8, EC)), Transform(v2, vessel(-2.8, 1.6, 2.2, 1.8, BC)), Transform(d2, gas(-2.8, 1.6, 2.2, 1.8, 20, BC, 8))],
                 FadeIn(f2),
                 still(),
                 FadeIn(f3),
                 FadeIn(t3),
                 still(),
                 FadeIn(f4),
                 still(),
                 FadeIn(f5[0][:5]),
                 FadeIn(f5[0][5:]),
                 FadeIn(t1),
                 FadeIn(t2))

    def sc08_recipe(self):
        h = sec("The recipe: from counting to thermodynamics")
        a = pill("count Ω(N, V, E)", EC, 3.6, 0.8, 23).move_to(P2(-4.6, 2.3))
        b = pill("S = k ln Ω", GLD, 3.0, 0.8, 23).move_to(P2(0, 2.3))
        c = pill("all of thermodynamics", GF, 3.8, 0.8, 23).move_to(P2(4.6, 2.3))
        ar = VGroup(arr(P2(-2.7, 2.3), P2(-1.6, 2.3), WHITE), arr(P2(1.6, 2.3), P2(2.6, 2.3), WHITE))
        f1 = E(r"\frac1T=\left(\frac{\partial S}{\partial E}\right)_{N,V},\ \ \frac PT=\left(\frac{\partial S}{\partial V}\right)_{N,E},\ \ \frac\mu T=-\left(\frac{\partial S}{\partial N}\right)_{V,E}", (0, 0.9), 34, w=12)
        f2 = E(r"\text{Helmholtz free energy}\quad A=E-TS", (-3.3, -0.5), 32)
        f3 = E(r"\text{enthalpy}\quad H=E+PV", (3.4, -0.5), 32)
        f4 = E(r"\text{Gibbs free energy}\quad G=A+PV=\mu N", (-3.3, -1.6), 32, BC)
        f5 = E(r"C_V=T\left(\frac{\partial S}{\partial T}\right)_{N,V}=\left(\frac{\partial E}{\partial T}\right)_{N,V}", (-3.4, -2.9), 32)
        f6 = E(r"C_P=T\left(\frac{\partial S}{\partial T}\right)_{N,P}=\left(\frac{\partial H}{\partial T}\right)_{N,P}", (3.4, -2.9), 32)
        t = N("G = μN because E, S, V, N all scale together", (3.4, -1.6), GREY_B, 20, 6)
        self.nar("We now have a complete recipe. For a given macrostate, count the microstates. Take the logarithm and multiply by k. That is the entropy as a function of N, V and E. Its three partial derivatives give temperature, pressure and chemical potential. Everything else follows by ordinary thermodynamics. The Helmholtz free energy is the energy minus T S. It is the maximum work available at fixed temperature. The enthalpy adds P V to the energy, and is natural at fixed pressure. The Gibbs free energy adds P V to the Helmholtz one. For one kind of particle it equals mu times N. That is because doubling the system doubles E, S, V and N together. The heat capacities measure the heat needed per degree. At fixed volume it is the slope of energy with temperature. At fixed pressure it is the slope of enthalpy. Which of these functions is most useful depends on what an experiment holds fixed. In later lectures, other ensembles will lead to them directly.",
                 [FadeIn(h)],
                 FadeIn(a),
                 [Create(ar[0]), FadeIn(b)],
                 still(),
                 FadeIn(f1),
                 [Create(ar[1]), FadeIn(c)],
                 FadeIn(f2),
                 still(),
                 FadeIn(f3),
                 FadeIn(f4[0][:-3]),
                 FadeIn(f4[0][-3:]),
                 FadeIn(t),
                 still(),
                 FadeIn(f5),
                 FadeIn(f6),
                 still(),
                 still())

    def sc09_ideal_volume(self):
        h = sec("The classical ideal gas: the volume alone")
        v = vessel(-4.0, 0.3, 4.4, 4.0)
        grid = VGroup(*[Line(P2(-6.2 + 1.1 * i, -1.7), P2(-6.2 + 1.1 * i, 2.3), color=GREY_D, stroke_width=1.5) for i in range(1, 4)],
                      *[Line(P2(-6.2, -1.7 + 1.0 * j), P2(-1.8, -1.7 + 1.0 * j), color=GREY_D, stroke_width=1.5) for j in range(1, 4)])
        d = gas(-4.0, 0.3, 4.4, 4.0, 3, GLD, 9, 0.11)
        t = N("independent positions: each particle has a number of choices proportional to V", (-4.0, -2.6), GREY_B, 21, 5.4)
        f1 = E(r"\Omega\propto V^N", (3.0, 2.3), 48, GLD)
        f2 = E(r"\frac PT=k\left(\frac{\partial\ln\Omega}{\partial V}\right)_{N,E}=\frac{kN}{V}", (3.0, 0.8), 38)
        f3 = E(r"PV=NkT=nRT", (3.0, -0.8), 46, GF)
        fr = rect(f3, GF)
        f4 = E(r"N=nN_A,\qquad R=kN_A=8.314\ \text{J/(mol K)}", (3.0, -2.1), 32, w=7)
        t2 = N("assumes no interactions and no quantum overlap", (3.0, -3.2), BC, 22, 7)
        self.nar("Our test case is a gas of point particles that do not interact. One result needs almost no calculation. Since particles do not influence one another, each can be anywhere in the box, whatever the others do. Divide the box into small cells. The number of places available to one particle is proportional to the volume. For N particles the counts multiply, so omega is proportional to V to the N. Now use the pressure formula. The derivative of N log V is N over V. So P V equals N k T. This is the ideal gas law, obtained purely from counting. Writing N as the number of moles times Avogadro's number gives the familiar form with the gas constant R. This also confirms that k is the gas constant divided by Avogadro's number. The assumptions were no interactions, and no quantum overlap of the particles.",
                 [FadeIn(h), Create(v)],
                 FadeIn(d),
                 FadeIn(t),
                 Create(grid),
                 still(),
                 FadeIn(f1),
                 FadeIn(f2),
                 still(),
                 [FadeIn(f3), Create(fr)],
                 still(),
                 FadeIn(f4[0]),
                 hl(f4, GLD),
                 FadeIn(t2))

    def sc10_adiabat(self):
        h = sec("A result before counting: the adiabat")
        f1 = E(r"\frac{8mV^{2/3}E}{h^2}=\sum_{r=1}^{3N}n_r^2", (3.2, 2.4), 38, GLD)
        f2 = E(r"S=S\!\left(N,\;V^{2/3}E\right)", (3.2, 1.1), 40)
        f3 = E(r"\text{fixed }S,N:\quad V^{2/3}E=\text{const}", (3.2, 0.0), 36, GF)
        f4 = E(r"P=-\left(\frac{\partial E}{\partial V}\right)_{N,S}=\frac23\frac{E}{V}", (3.2, -1.4), 38)
        f5 = E(r"PV^{5/3}=\text{const}", (3.2, -2.9), 46, BC)
        ax = Ax(-6.0, -2.6, 4.8, 4.6, (0, 4), (0, 4.2), "V", "P")
        iso = ax.curve(lambda v: 2.0 / max(v, 0.2), EC, 0.5, 4)
        adi = ax.curve(lambda v: 2.0 / max(v, 0.2) ** (5 / 3), BC, 0.65, 4)
        l1 = E(r"\text{isotherm }P\propto1/V", (-3.0, 0.8), 28, EC)
        l2 = E(r"\text{adiabat }P\propto V^{-5/3}", (-2.9, 0.1), 28, BC)
        self.nar("We can learn more before doing the full count. The condition on the integers involves the volume and the energy only through the combination V to the two thirds times E. So omega, and hence the entropy, depends on just N and that combination. A slow process with no heat flow keeps the entropy and N fixed. Therefore V to the two thirds times E stays constant. Squeeze the gas, and its energy rises in a definite way. Pressure is minus the slope of energy with volume at fixed entropy. Differentiating gives two thirds of the energy per unit volume. Combining the two results, P times V to the five thirds is constant. On a pressure volume diagram this adiabat falls more steeply than the isotherm. Nothing here assumed classical counting, only free non relativistic particles.",
                 [FadeIn(h), FadeIn(f1)],
                 still(),
                 FadeIn(f2),
                 still(),
                 FadeIn(f3),
                 [Create(ax.g)],
                 FadeIn(f4[0][:12]),
                 FadeIn(f4[0][12:]),
                 FadeIn(f5),
                 [Create(iso), FadeIn(l1), Create(adi), FadeIn(l2)],
                 hl(f5, BC))

    def sc11_lattice(self):
        h = sec("Counting by volume: states up to a given energy")
        ax = Ax(-6.2, -2.9, 5.2, 5.2, (0, 10), (0, 10), "n_x", "n_y", xt=(5, 10), yt=(5, 10))
        inside = VGroup()
        outside = VGroup()
        for i in range(1, 10):
            for j in range(1, 10):
                (inside if i * i + j * j <= 81 else outside).add(ax.dot(i, j, GLD if i * i + j * j <= 81 else GREY_D, 0.055))
        arc = VMobject(color=EC, stroke_width=4).set_points_as_corners([ax.pt(9 * np.cos(t), 9 * np.sin(t)) for t in np.linspace(0, PI / 2, 60)])
        f1 = E(r"\Sigma_1(\epsilon^*)=\#\{\text{states with }n_x^2+n_y^2+n_z^2\le\epsilon^*\}", (3.2, 2.4), 32, GLD)
        f2 = E(r"\approx\frac18\cdot\frac{4\pi}{3}(\epsilon^*)^{3/2}=\frac{\pi}{6}(\epsilon^*)^{3/2}", (3.2, 1.2), 36)
        f3 = E(r"\Sigma_1\approx\frac{\pi}{6}{\epsilon^*}^{3/2}-\frac{3\pi}{8}\epsilon^*", (3.2, -0.1), 36, GF)
        f4 = E(r"\epsilon^*=200:\quad\text{exact count }1253", (3.2, -1.4), 34, RHO)
        f5 = E(r"\frac{\pi}{6}\epsilon^{*3/2}\approx1481,\qquad\text{corrected}\approx1245", (3.2, -2.4), 34)
        t = N("two of the three axes shown", (-3.6, -3.6), GREY_B, 20, 5)
        self.nar("An exact count at one energy is jagged. The number of states with energy up to a given value is much smoother. Call it capital sigma. Each state is a point with positive integer coordinates. The picture shows two of the three directions. We need the points inside a sphere whose radius is the square root of the scaled energy. Each point owns a unit cube. So the count is close to the volume of one eighth of the sphere. The sphere slightly overcounts near the coordinate planes, where points with a zero are excluded. A correction proportional to the area takes care of most of that. At a scaled energy of two hundred, a direct computer count finds one thousand two hundred and fifty three states. The volume alone gives about fifteen hundred. With the surface correction it gives twelve hundred and forty five. At large energy the correction becomes negligible.",
                 [FadeIn(h)],
                 FadeIn(f1[0][:6]),
                 FadeIn(f1[0][6:]),
                 [Create(ax.g), FadeIn(inside), FadeIn(outside)],
                 FadeIn(t),
                 Create(arc),
                 still(),
                 FadeIn(f2),
                 still(),
                 FadeIn(f3),
                 FadeIn(f4),
                 FadeIn(f5[0][:10]),
                 FadeIn(f5[0][10:]),
                 hl(f3, GF))

    def sc12_hypersphere(self):
        h = sec("N particles: a sphere in 3N dimensions")
        f1 = E(r"\Sigma(N,V,E)\approx\left(\tfrac12\right)^{3N}\frac{\pi^{3N/2}\,R^{3N}}{(3N/2)!},\qquad R^2=\frac{8mV^{2/3}E}{h^2}", (0, 2.5), 34, GLD, 12)
        f2 = E(r"\Sigma\approx\left(\frac{V}{h^3}\right)^N\frac{(2\pi mE)^{3N/2}}{(3N/2)!}", (0, 1.1), 40, GF)
        f3 = N("factorial of 3N/2 means the gamma function when 3N is odd", (0, 0.1), GREY_B, 20, 11)
        ax = Ax(-6.0, -3.2, 4.6, 2.6, (0.9, 1.0), (0, 1.0), "r/R", "", xt=(0.9, 0.95, 1))
        cur = [ax.curve(lambda r, D=D: r ** D, c) for D, c in [(3, EC), (30, GF), (300, PHI), (3000, BC)]]
        lab = [E(s, (x, y), 26, c) for s, x, y, c in [(r"D=3", -5.2, -0.9, EC), (r"D=30", -3.9, -2.5, GF), (r"D=300", -2.3, -2.6, PHI), (r"D=3000", -0.6, -2.0, BC)]]
        f4 = E(r"\text{fraction of volume within radius }r:\ (r/R)^{D}", (3.2, -0.9), 32)
        f5 = E(r"\text{outer }1\%:\quad D=3\to3\%", (3.2, -2.0), 34)
        f6 = E(r"D=300\to95\%,\qquad D=3000\to99.99999\%+", (3.2, -3.0), 32, BC)
        self.nar("For N particles the same picture lives in three N dimensions. We need the volume of the positive part of a sphere in that many dimensions. There is a standard formula for the volume of such a ball. Keeping only positive coordinates gives one half for every dimension. Inserting the radius gives a compact result. The volume appears as V to the N, as we already knew. The energy appears to the power three N over two. High dimensional spheres behave strangely, and this matters a great deal. The fraction of a ball inside radius r is r over R, raised to the dimension D. In three dimensions, the outer one percent of the radius holds about three percent of the volume. In three hundred dimensions it holds about ninety five percent. In three thousand it holds all but about one part in ten to the thirteen. Almost all the volume of a high dimensional ball sits right at its surface.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(f1[0][:12]),
                 [FadeIn(f1[0][12:])],
                 FadeIn(f2),
                 hl(f2, EC),
                 FadeIn(f3),
                 [Create(ax.g), FadeIn(f4)],
                 still(),
                 [Create(cur[0]), FadeIn(lab[0]), FadeIn(f5)],
                 [Create(cur[1]), Create(cur[2]), FadeIn(lab[1]), FadeIn(lab[2])],
                 [Create(cur[3]), FadeIn(lab[3]), FadeIn(f6)],
                 still())

    def sc13_shell(self):
        h = sec("The energy window barely matters")
        out = Circle(radius=2.2, color=EC, stroke_width=3).set_fill(EC, 0.08).move_to(P2(-4.0, 0.1))
        shell = Annulus(inner_radius=1.9, outer_radius=2.2, color=GLD, fill_opacity=0.55).move_to(P2(-4.0, 0.1))
        t = N("energies between E − Δ and E", (-4.0, -2.6), GLD, 22, 6)
        f1 = E(r"\Gamma(N,V,E;\Delta)\approx\frac{\partial\Sigma}{\partial E}\Delta=\frac{3N}{2}\frac{\Delta}{E}\,\Sigma", (2.8, 2.4), 36)
        f2 = E(r"\ln\Gamma=\ln\Sigma+\ln\frac{3N}{2}+\ln\frac{\Delta}{E}", (2.8, 1.1), 36, GF)
        f3 = E(r"\ln\Sigma\sim N,\qquad\text{the other two}\sim\ln N", (2.8, -0.1), 34)
        f4 = E(r"N=10^{23}:\quad\ln\Sigma\sim10^{24},\quad\ln N\approx53", (2.8, -1.3), 34, BC)
        f5 = E(r"\Rightarrow\quad\ln\Gamma\approx\ln\Sigma", (2.8, -2.5), 44, GLD)
        f6 = N("slope formula: Δ/E ≪ 1/N; a wider window only brings Γ closer to Σ", (2.8, -3.4), GREY_B, 20, 7)
        self.nar("No real system has a perfectly sharp energy, since it always has a little contact with its surroundings. So we allow energies in a window of width delta just below E. The number of states in this window is called gamma. For a very narrow window, with delta much smaller than E over N, it is the slope of sigma times delta. Since sigma grows as E to the three N over two, this is three N over two, times delta over E, times sigma. Now take the logarithm. The first term grows like N. The other two grow at most like the logarithm of N. For a macroscopic gas, the first is of order ten to the twenty four. The others are only of order fifty. So we may drop them, and a wider window, closer to the whole ball, changes nothing. The logarithms of gamma and of sigma are effectively equal. Whether we count states in a thin shell or in the whole ball makes no difference to the entropy.",
                 [FadeIn(h), Create(out)],
                 [FadeIn(shell), FadeIn(t)],
                 still(),
                 FadeIn(f1[0][:12]),
                 [FadeIn(f1[0][12:]), FadeIn(f6)],
                 FadeIn(f2),
                 hl(f2, GF),
                 FadeIn(f3),
                 FadeIn(f4),
                 still(),
                 still(),
                 FadeIn(f5),
                 ApplyMethod(out.set_fill, GLD, 0.45))

    def sc14_thermo(self):
        h = sec("Thermodynamics of the ideal gas")
        f1 = E(r"S=Nk\ln\left[\frac{V}{h^3}\left(\frac{4\pi mE}{3N}\right)^{3/2}\right]+\frac32Nk", (0, 2.4), 38, GLD, 11)
        f2 = E(r"E(S,V,N)=\frac{3h^2N}{4\pi mV^{2/3}}\exp\left(\frac{2S}{3Nk}-1\right)", (0, 1.0), 36, w=11)
        f3 = E(r"T=\left(\frac{\partial E}{\partial S}\right)_{N,V}=\frac{2E}{3Nk}\ \Rightarrow\ E=\frac32NkT", (-3.3, -0.5), 32, GF)
        f4 = E(r"C_V=\frac32Nk", (3.4, -0.5), 38)
        f5 = E(r"P=\frac23\frac EV=\frac{NkT}{V}", (-3.3, -1.8), 36)
        f6 = E(r"C_P=\frac52Nk,\quad\gamma=\frac{C_P}{C_V}=\frac53", (3.4, -1.8), 36)
        f7 = E(r"\text{isothermal expansion: }\Delta S=Nk\ln\frac{V_f}{V_i}", (-3.3, -3.1), 34, BC)
        f8 = E(r"V_f=2V_i:\ \Delta S=nR\ln2\approx5.76\,n\ \text{J/K}", (3.4, -3.1), 32)
        self.nar("Use Stirling's formula on the factorial, and the entropy of the ideal gas comes out. It depends on the volume, the energy per particle and the particle mass. Planck's constant also appears, setting the size of one state. Now simply turn the handle. Invert the formula to write energy as a function of entropy and volume. The temperature is the slope of energy with entropy. Because energy depends exponentially on S, the result is very simple. The energy is three halves N k T, independent of the volume. The heat capacity at constant volume is three halves N k. The pressure is two thirds of the energy density, which reproduces the gas law. At constant pressure the heat capacity is five halves N k. Their ratio gamma is five thirds, as measured for monatomic gases such as argon. In an expansion at constant temperature, the entropy grows as the logarithm of the volume ratio. Doubling the volume of one mole adds about five point eight joules per kelvin. Notice that the energy of an ideal gas depends only on temperature. Squeezing it at fixed temperature changes the entropy, but not the energy.",
                 [FadeIn(h), FadeIn(f1)],
                 hl(f1, GLD),
                 still(),
                 still(),
                 FadeIn(f2),
                 FadeIn(f3[0][:12]),
                 still(),
                 FadeIn(f3[0][12:]),
                 FadeIn(f4),
                 FadeIn(f5),
                 FadeIn(f6[0][:6]),
                 FadeIn(f6[0][6:]),
                 FadeIn(f7),
                 FadeIn(f8),
                 still(),
                 still())

    def sc14b_quanta(self):
        h = sec("The recipe on a second system: quanta in oscillators")
        t0 = N("N identical, distinguishable oscillators share M equal quanta, each of energy hν", (0, 2.6), GLD, 23, 12.5)
        osc = VGroup(*[Square(0.9, color=EC, stroke_width=3).move_to(P2(-5.6 + 1.1 * i, 1.4)) for i in range(3)])
        q1 = VGroup(*[Dot(P2(x, y), radius=0.11, color=GLD) for x, y in [(-5.8, 1.55), (-5.4, 1.55), (-4.5, 1.4), (-3.4, 1.4)]])
        q2 = VGroup(*[Dot(P2(x, y), radius=0.11, color=GLD) for x, y in [(-5.6, 1.4), (-4.7, 1.55), (-4.3, 1.55), (-4.5, 1.2)]])
        f1 = E(r"\Omega=\frac{(M+N-1)!}{M!\,(N-1)!}", (3.3, 1.5), 40, GF)
        f2 = E(r"N=3,\ M=4:\quad\Omega=15", (-4.3, 0.2), 34)
        f3 = E(r"\frac Sk\approx(M+N)\ln(M+N)-M\ln M-N\ln N", (0, -0.9), 36, w=11)
        f4 = E(r"\frac1T=\frac{1}{h\nu}\frac{\partial S}{\partial M}=\frac{k}{h\nu}\ln\left(1+\frac NM\right)", (-3.3, -2.2), 34)
        f5 = E(r"\frac{E}{N}=\frac{Mh\nu}{N}=\frac{h\nu}{e^{h\nu/kT}-1}", (3.5, -2.2), 38, BC)
        f6 = E(r"kT\gg h\nu:\quad E\approx NkT", (0, -3.4), 36, GLD)
        self.nar("The recipe is general, so try it on a different system. Take N oscillators that can hold energy only in equal packets, each of size h nu. The total energy is M packets, so E fixes M. A microstate says how many packets each oscillator holds. Picture the packets in a row, with N minus one dividers separating the oscillators. Every ordering of packets and dividers is one microstate. So omega is a binomial coefficient. With three oscillators and four packets there are fifteen states. For large numbers, apply Stirling's formula to each factorial. Differentiate with respect to M, which is the energy in units of h nu. That slope is one over temperature. Now solve for M. The mean energy per oscillator is h nu over the exponential minus one. This formula reappears for light and for lattice vibrations. At high temperature it becomes k T per oscillator, the classical value.",
                 [FadeIn(h), FadeIn(t0)],
                 [FadeIn(osc), FadeIn(q1)],
                 still(),
                 Transform(q1, q2),
                 still(),
                 still(),
                 FadeIn(f1),
                 FadeIn(f2),
                 FadeIn(f3),
                 FadeIn(f4[0][:12]),
                 FadeIn(f4[0][12:]),
                 FadeIn(f5[0][:6]),
                 FadeIn(f5[0][6:]),
                 still(),
                 FadeIn(f6))

    def sc14c_exchange(self):
        h = sec("Equilibrium by exact counting")
        t0 = N("two groups of 3 oscillators share 6 quanta", (0, 2.6), GLD, 24, 12)
        W = lambda q: (q + 2) * (q + 1) // 2
        ax = Ax(-5.8, -2.6, 6.0, 4.3, (-0.6, 6.6), (0, 115), "q_1", "", xt=(0, 1, 2, 3, 4, 5, 6), yt=(50, 100))
        bars = ax.bars(range(7), [W(q) * W(6 - q) for q in range(7)], EC, 0.7)
        nums = VGroup(*[Text(str(W(q) * W(6 - q)), font_size=20).move_to(ax.pt(q, W(q) * W(6 - q) + 7)) for q in range(7)])
        f1 = E(r"\Omega_1(q_1)=\frac{(q_1+2)!}{q_1!\,2!}", (3.7, 1.4), 36)
        f2 = E(r"\Omega^{(0)}=\Omega_1(q_1)\,\Omega_2(6-q_1)", (3.7, 0.1), 34, GF)
        f3 = E(r"\text{total: }462=\frac{11!}{6!\,5!}", (3.7, -1.2), 36)
        f4 = E(r"\text{prob}(q_1=3)=\frac{100}{462}\approx0.22", (3.7, -2.4), 36, BC)
        self.nar("We can watch equilibrium emerge by counting every state. Give two groups of three oscillators six packets to share. The first group, holding q one packets, has this many microstates. The joint count is the product with the second group. Here are all seven ways to split the energy. The equal split has the most microstates, one hundred. Lopsided splits have only twenty eight. All together there are four hundred and sixty two states, which matches counting six oscillators at once. So the equal split occurs about twenty two percent of the time. With only six oscillators, the other splits are quite common. Make the numbers enormous, and the peak becomes the sharp spike we saw.",
                 [FadeIn(h), FadeIn(t0)],
                 still(),
                 FadeIn(f1),
                 FadeIn(f2),
                 [Create(ax.g), FadeIn(bars)],
                 [FadeIn(nums), ApplyMethod(bars[3].set_color, GLD)],
                 ApplyMethod(VGroup(bars[0], bars[6]).set_color, PHI),
                 FadeIn(f3),
                 FadeIn(f4),
                 still(),
                 still())

    def sc15_extensive(self):
        h = sec("Something is wrong: the entropy is not extensive")
        v1 = vessel(-5.3, 1.2, 1.8, 1.8, EC)
        d1 = gas(-5.3, 1.2, 1.8, 1.8, 15, EC, 10)
        v2 = vessel(-3.4, 1.2, 1.8, 1.8, EC)
        d2 = gas(-3.4, 1.2, 1.8, 1.8, 15, EC, 11)
        f1 = E(r"\text{double }N,V,E\ \Rightarrow\ S\ \text{should double}", (2.9, 2.4), 36, GLD)
        f2 = E(r"S\approx Nk\ln\left[V\left(\tfrac{E}{N}\right)^{3/2}\right]+\dots", (2.9, 1.1), 36)
        f3 = E(r"S(2N,2V,2E)=2\,S(N,V,E)+2Nk\ln2", (2.9, -0.2), 36, BC)
        t = N("the extra term: ln V instead of ln(V/N)", (2.9, -1.3), WHITE, 23, 7)
        t2 = N("an entropy of a whole should equal the sum over its halves", (-4.3, -0.5), GREY_B, 21, 5)
        f4 = E(r"\text{where does }2Nk\ln2\text{ come from?}", (0, -2.7), 38, GF)
        self.nar("Before celebrating, test the formula. Entropy should be extensive. Two identical boxes of gas side by side should have twice the entropy of one. So double N, V and E together, keeping temperature and density fixed. The energy per particle is unchanged. But the volume inside the logarithm has doubled. So the formula gives twice the old entropy plus an extra term, two N k log two. That is unphysical. The entropy of a whole would not be the sum of the entropies of its parts. The trouble is clearest in a thought experiment about mixing, due to Gibbs.",
                 [FadeIn(h)],
                 FadeIn(f1[0][:8]),
                 [Create(v1), FadeIn(d1), Create(v2), FadeIn(d2), FadeIn(f1[0][8:])],
                 FadeIn(f2),
                 still(),
                 hl(f2[0][4:], BC),
                 FadeIn(f3),
                 FadeIn(t2),
                 [FadeIn(t), FadeIn(f4)],
                 still())

    def sc16_gibbs(self):
        h = sec("The entropy of mixing and the Gibbs paradox")
        outer = vessel(-3.8, 1.3, 4.8, 2.0)
        wall = Line(P2(-3.8, 0.3), P2(-3.8, 2.3), color=GLD, stroke_width=7)
        a = gas(-5.0, 1.3, 2.3, 1.9, 25, BC, 12, 0.06)
        b = gas(-2.6, 1.3, 2.3, 1.9, 25, EC, 13, 0.06)
        rng = np.random.RandomState(14)
        dest = [P2(-3.8 + rng.uniform(-2.2, 2.2), 1.3 + rng.uniform(-0.9, 0.9)) for _ in range(50)]
        lab = VGroup(E(r"N_1,\ V_1,\ T", (-5.0, -0.1), 30), E(r"N_2,\ V_2,\ T", (-2.6, -0.1), 30))
        f1 = E(r"\Delta S=k\left[N_1\ln\frac{V_1+V_2}{V_1}+N_2\ln\frac{V_1+V_2}{V_2}\right]", (3.3, 2.3), 34)
        f2 = N("different gases: correct, mixing is irreversible", (3.3, 1.1), GF, 22, 6.4)
        f3 = E(r"N_1=N_2=N,\ V_1=V_2:\quad\Delta S=2Nk\ln2", (3.3, 0.1), 34, GLD)
        f4 = E(r"\text{one mole each: }\Delta S=2R\ln2\approx11.5\ \text{J/K}", (3.3, -1.0), 32)
        f5 = N("same gas on both sides: replace the wall and nothing has changed, so ΔS must be 0", (-3.8, -1.6), BC, 23, 6)
        f6 = N("but the formula still predicts 2Nk ln 2: the Gibbs paradox", (3.3, -2.5), BC, 23, 6.4)
        self.nar("Separate two gases by a partition, at the same temperature. Call their particle numbers N one and N two, and their volumes V one and V two. Remove the partition, and each gas spreads through the whole volume. The temperature does not change, but each gas has more room. Using our entropy formula, each gas gains N k times the log of the volume ratio. For two different gases this is correct. Mixing cannot be undone by putting the partition back. For equal amounts and volumes the gain is two N k log two. With one mole of each it is about eleven and a half joules per kelvin. Now let both sides hold the same gas at the same density. Put the partition back, and the situation is exactly as before. Nothing has happened, so the entropy change must be zero. Yet our formula still predicts a gain. This contradiction is called the Gibbs paradox.",
                 [FadeIn(h), Create(outer), Create(wall), FadeIn(a), FadeIn(b)],
                 FadeIn(lab),
                 [FadeOut(wall), cont(AnimationGroup(*[ApplyMethod(dot.move_to, p) for dot, p in zip([*a, *b], dest)]), 3)],
                 still(),
                 FadeIn(f1),
                 FadeIn(f2),
                 still(),
                 FadeIn(f3),
                 FadeIn(f4),
                 ApplyMethod(b.set_color, BC),
                 Create(wall),
                 FadeIn(f5),
                 FadeIn(f6),
                 still())

    def sc17_remedy(self):
        h = sec("Gibbs' remedy and the Sackur-Tetrode formula")
        f1 = E(r"\Omega\ \to\ \frac{\Omega}{N!}\qquad S\to S-k\ln N!\approx S-kN\ln N+kN", (0, 2.5), 36, GLD, 11)
        f2 = E(r"S=Nk\ln\left[\frac{V}{Nh^3}\left(\frac{4\pi mE}{3N}\right)^{3/2}\right]+\frac52Nk", (0, 1.2), 40, GF, 11)
        fr = rect(f2, GF)
        f3 = E(r"S=Nk\left[\ln\frac{V}{N\lambda^3}+\frac52\right],\qquad\lambda=\frac{h}{\sqrt{2\pi mkT}}", (0, -0.2), 36, w=11)
        t = N("λ: thermal de Broglie wavelength", (0, -1.1), GREY_B, 22, 9)
        f4 = E(r"\text{same gas: }\Delta S=k\left[(N_1+N_2)\ln\frac{V_1+V_2}{N_1+N_2}-N_1\ln\frac{V_1}{N_1}-N_2\ln\frac{V_2}{N_2}\right]", (0, -2.1), 32, w=12)
        f5 = E(r"\frac{N_1}{V_1}=\frac{N_2}{V_2}\ \Rightarrow\ \Delta S=0", (-3.3, -3.2), 36, BC)
        f6 = N("different gases: each term keeps its own N!, so the mixing entropy stays", (3.4, -3.2), WHITE, 20, 6.4)
        self.nar("Gibbs proposed a cure. Divide the number of microstates by N factorial. This subtracts k log N factorial from the entropy. With Stirling's formula, the volume inside the logarithm becomes volume per particle. The result is the Sackur Tetrode formula. It is now properly extensive. It can be written neatly using a length lambda, called the thermal wavelength. That is roughly the quantum wavelength of a molecule with thermal momentum. Now mix two samples of the same gas. The entropy change involves the volume per particle before and after. If the two densities are equal, every logarithm is the same, and the change is exactly zero. For different gases, each species has its own factorial, so the mixing entropy survives. Energy, temperature and pressure are unchanged by the correction.",
                 [FadeIn(h)],
                 FadeIn(f1[0][:6]),
                 FadeIn(f1[0][6:]),
                 still(),
                 [FadeIn(f2), Create(fr)],
                 still(),
                 FadeIn(f3),
                 FadeIn(t),
                 still(),
                 FadeIn(f4),
                 FadeIn(f5),
                 FadeIn(f6),
                 still())

    def sc18_numbers(self):
        h = sec("Worked example, and the chemical potential")
        f0 = N("argon at 298.15 K and 1 bar", (-3.4, 2.5), GLD, 25, 6)
        f1 = E(r"\lambda=\frac{h}{\sqrt{2\pi mkT}}\approx1.60\times10^{-11}\ \text{m}", (-3.4, 1.5), 32)
        f2 = E(r"n=\frac{P}{kT}\approx2.43\times10^{25}\ \text{m}^{-3}", (-3.4, 0.3), 32)
        f3 = E(r"n\lambda^3\approx1.0\times10^{-7}\ll1", (-3.4, -0.8), 36, GF)
        f4 = E(r"S/n=R\left[\ln\frac{1}{n\lambda^3}+\frac52\right]\approx154.8\ \text{J/(mol K)}", (-3.4, -2.0), 32, BC)
        f5 = E(r"\text{helium: }126.2\ \text{J/(mol K)}", (-3.4, -3.1), 32)
        g1 = E(r"A=E-TS=NkT\left[\ln(n\lambda^3)-1\right]", (3.4, 2.4), 34)
        g2 = E(r"\mu=\left(\frac{\partial E}{\partial N}\right)_{V,S}=kT\ln(n\lambda^3)", (3.4, 1.0), 34, GLD)
        g3 = E(r"\mu N=E+PV-TS=G", (3.4, -0.4), 36)
        g4 = E(r"\text{argon: }\mu\approx-0.41\ \text{eV}", (3.4, -1.6), 34, GF)
        g5 = N("negative: adding a particle at fixed S and V lowers the energy", (3.4, -2.8), GREY_B, 21, 6.2)
        self.nar("Let us test the formula against experiment. Take argon at room temperature and a pressure of one bar. Its thermal wavelength is about sixteen trillionths of a metre. The number density follows from the gas law. The product of density and wavelength cubed is about one ten millionth. So the molecules are far apart compared with their wavelength, and classical counting is justified. The entropy per mole comes out as one hundred and fifty four point eight joules per kelvin. That agrees with the value found from heat measurements on argon. For helium the same formula gives one hundred and twenty six point two. A formula containing Planck's constant predicts a laboratory entropy. The corrected entropy also gives the free energy. Its derivative gives the chemical potential, which is k T times the log of n lambda cubed. It satisfies the relation G equals mu N, which the old formula did not. For argon it is about minus point four electron volts. It is negative, because a new particle brings so many new states that energy must be removed to keep the entropy fixed.",
                 [FadeIn(h)],
                 FadeIn(f0),
                 FadeIn(f1),
                 FadeIn(f2),
                 FadeIn(f3),
                 hl(f3, GF),
                 FadeIn(f4),
                 still(),
                 FadeIn(f5),
                 still(),
                 FadeIn(g1),
                 FadeIn(g2),
                 FadeIn(g3),
                 FadeIn(g4),
                 FadeIn(g5))

    def sc19_enumeration(self):
        h = sec("Why N factorial? Correct counting")
        t = N("2 particles in 3 one-particle states", (-3.6, 2.6), GLD, 23, 6)

        def box3(x, y, content, col):
            g = VGroup(*[Square(0.46, color=GREY_B, stroke_width=2).move_to(P2(x + 0.48 * i, y)) for i in range(3)])
            for i, s in enumerate(content):
                if s:
                    g.add(Text(s, font_size=20, color=col).move_to(P2(x + 0.48 * i, y)))
            return g
        lab = [("AB", "", ""), ("", "AB", ""), ("", "", "AB"), ("A", "B", ""), ("B", "A", ""), ("A", "", "B"), ("B", "", "A"), ("", "A", "B"), ("", "B", "A")]
        dist = VGroup(*[box3(-6.2 + 1.7 * (k % 3), 1.7 - 0.65 * (k // 3), c, EC) for k, c in enumerate(lab)])
        bos = [("oo", "", ""), ("", "oo", ""), ("", "", "oo"), ("o", "o", ""), ("o", "", "o"), ("", "o", "o")]
        ind = VGroup(*[box3(-6.2 + 1.7 * (k % 3), -1.1 - 0.65 * (k // 3), c, GF) for k, c in enumerate(bos)])
        f1 = E(r"\text{labelled: }3^2=9", (2.9, 2.4), 36, EC)
        f2 = E(r"\text{Gibbs: }9/2!=4.5\ \ (\text{not even a whole number})", (2.9, 1.3), 32, BC)
        f3 = E(r"\text{indistinguishable: }6", (2.9, 0.2), 36, GF)
        f4 = N("if no state may hold two particles: 3", (2.9, -0.7), PHI, 22, 6.6)
        f5 = E(r"\text{permutations of one set }\{n_i\}:\ \frac{N!}{n_1!\,n_2!\cdots}", (2.9, -1.8), 32)
        f6 = E(r"\text{classical limit: }\langle n_i\rangle\ll1", (2.9, -3.0), 38, GLD)
        self.nar("The correction worked, but why is it right? Identical particles are not merely alike, they are indistinguishable. Swapping two of them does not give a new state. A microstate is fixed only by how many particles occupy each one particle state. Take two particles and three states. With labels, there are nine arrangements. Gibbs's rule divides by two and gives four and a half, which is not even a whole number. Counting without labels, there are really six. If in addition no state may hold two particles, there are only three. Those two honest counts are the quantum statistics of bosons and fermions, studied later. In general, a set of occupation numbers has N factorial over the product of their factorials labelled versions. Dividing by N factorial is exact only when no state holds more than one particle. That is nearly true at high temperature and low density, when the average occupation of each state is far below one. That condition defines the classical limit.",
                 [FadeIn(h)],
                 still(),
                 still(),
                 still(),
                 FadeIn(t),
                 [FadeIn(dist), FadeIn(f1)],
                 FadeIn(f2),
                 [FadeIn(ind), FadeIn(f3)],
                 [FadeIn(f4), ApplyMethod(VGroup(ind[3], ind[4], ind[5]).set_color, PHI)],
                 still(),
                 FadeIn(f5),
                 still(),
                 FadeIn(f6),
                 hl(f6, GLD))

    def sc20_phase(self):
        h = sec("Phase space of a classical system")
        ax = Ax(-6.0, -2.8, 5.0, 4.8, (-1.6, 1.6), (-1.6, 1.6), "q", "p")
        tr = VMobject(color=EC, stroke_width=3).set_points_as_corners([ax.pt(1.2 * np.cos(-t) * (1 + 0.12 * np.sin(5 * t)), 1.0 * np.sin(-t) * (1 + 0.12 * np.sin(5 * t))) for t in np.linspace(0, TAU, 300)])
        pt = Dot(ax.pt(1.2, 0), color=GLD, radius=0.11)
        rng = np.random.RandomState(20)
        swarm = VGroup(*[ax.dot(r * np.cos(a), r * np.sin(a), GF, 0.035) for r, a in zip(rng.uniform(0.95, 1.2, 260), rng.uniform(0, TAU, 260))])
        f1 = E(r"(q_1,\dots,q_{3N},\ p_1,\dots,p_{3N})", (3.3, 2.5), 34, GLD)
        t = N("one point in a space of 6N dimensions", (3.3, 1.8), GREY_B, 21, 6)
        f2 = E(r"\dot q_i=\frac{\partial H}{\partial p_i},\qquad\dot p_i=-\frac{\partial H}{\partial q_i}", (3.3, 0.8), 36)
        f3 = E(r"H(q,p)=E\quad\text{or}\quad E-\Delta<H\le E", (3.3, -0.4), 34)
        f4 = E(r"\langle f\rangle=\frac{\int f(q,p)\,\rho(q,p;t)\,d^{3N}q\,d^{3N}p}{\int\rho\,d^{3N}q\,d^{3N}p}", (3.3, -1.8), 34, GF)
        f5 = E(r"\text{stationary ensemble: }\frac{\partial\rho}{\partial t}=0", (3.3, -3.2), 36, BC)
        cap = N("schematic projection", (-3.6, -3.4), GREY_B, 20, 4)
        self.nar("So far we counted quantum states. Classical mechanics needs a different language. The state of N particles at one instant is given by all their positions and momenta. That is six N numbers. Think of them as the coordinates of a single point, in a space of six N dimensions, called phase space. The point moves according to Hamilton's equations. H is the Hamiltonian, the energy written in terms of positions and momenta. As time passes the point traces out a trajectory. For an isolated system it stays on the surface of constant energy, or within a thin shell. Now imagine a huge number of mental copies of the system. All share the same macrostate, but each is in its own microstate. This collection is called an ensemble, and in phase space it is a swarm of points. Its density is rho. The ensemble average of a quantity is its average weighted by rho. If rho does not change with time at any fixed point, the ensemble is stationary. Only a stationary ensemble can represent a system in equilibrium.",
                 [FadeIn(h), Create(ax.g), FadeIn(cap)],
                 still(),
                 FadeIn(f1),
                 still(),
                 [FadeIn(pt), FadeIn(t)],
                 FadeIn(f2),
                 still(),
                 cont(AnimationGroup(MoveAlongPath(pt, tr), Create(tr)), 4.5),
                 FadeIn(f3),
                 still(),
                 still(),
                 [FadeOut(pt), FadeOut(tr), FadeIn(swarm)],
                 still(),
                 FadeIn(f4),
                 FadeIn(f5),
                 still())

    def sc21_liouville(self):
        h = sec("Liouville's theorem")
        f0 = E(r"\frac{\partial}{\partial t}\int_\omega\rho\,d\omega=-\oint_\sigma\rho\,\mathbf v\cdot\hat{\mathbf n}\,d\sigma", (0, 2.5), 36, w=11)
        f1 = E(r"\frac{\partial\rho}{\partial t}+\text{div}(\rho\mathbf v)=0", (0, 1.2), 40, GLD)
        f2 = E(r"\frac{\partial\rho}{\partial t}+\sum_{i}\left(\frac{\partial\rho}{\partial q_i}\dot q_i+\frac{\partial\rho}{\partial p_i}\dot p_i\right)+\rho\sum_i\left(\frac{\partial\dot q_i}{\partial q_i}+\frac{\partial\dot p_i}{\partial p_i}\right)=0", (0, 0.0), 34, w=12)
        f3 = E(r"\frac{\partial\dot q_i}{\partial q_i}=\frac{\partial^2H}{\partial q_i\partial p_i}=-\frac{\partial\dot p_i}{\partial p_i}", (0, -1.4), 36, GF)
        f4 = E(r"\frac{d\rho}{dt}=\frac{\partial\rho}{\partial t}+[\rho,H]=0", (-2.9, -2.9), 40, BC)
        f5 = E(r"[\rho,H]=\sum_i\left(\frac{\partial\rho}{\partial q_i}\frac{\partial H}{\partial p_i}-\frac{\partial\rho}{\partial p_i}\frac{\partial H}{\partial q_i}\right)", (3.4, -2.9), 30)
        self.nar("How does the swarm move? Take any fixed region of phase space, omega. The number of points inside changes only because points cross its boundary. No member of the ensemble is created or destroyed. The outflow is the flux of rho times the phase velocity v through the surface. The divergence theorem turns it into a volume integral. Since the region is arbitrary, the integrand itself must vanish. This is a continuity equation, like the one for mass in a fluid. Expand the divergence into two groups of terms. The first group describes rho changing along the flow. The second is rho times the divergence of the velocity itself. But Hamilton's equations give each pair of derivatives as equal and opposite mixed derivatives of H. So the second group vanishes identically. What remains says that the total time derivative of rho is zero. This is Liouville's theorem. The sum of products of derivatives that appears is called the Poisson bracket of rho with H. The bracket measures how rho changes as we move along the direction of the motion. If rho has the same value all along each trajectory, the bracket is zero.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(f0[0][:9]),
                 still(),
                 FadeIn(f0[0][9:]),
                 still(),
                 FadeIn(f1),
                 still(),
                 FadeIn(f2),
                 hl(f2[0][6:29], EC),
                 hl(f2[0][30:52], PHI),
                 FadeIn(f3),
                 still(),
                 FadeIn(f4),
                 FadeIn(f4[0][-9:].copy()),
                 FadeIn(f5),
                 still(),
                 still())

    def sc22_flow(self):
        h = sec("An incompressible flow")

        def rk(y, t, f, n=200):
            dt = t / n
            for _ in range(n):
                k1 = f(y)
                k2 = f(y + dt / 2 * k1)
                k3 = f(y + dt / 2 * k2)
                k4 = f(y + dt * k3)
                y = y + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            return y
        pend = lambda y: np.array([y[1], -np.sin(y[0])])
        th = np.linspace(0, TAU, 400)
        ring = np.array([1.5 + 0.45 * np.cos(th), 0.45 * np.sin(th)])
        ax = Ax(-6.3, -2.5, 6.0, 4.6, (-3.2, 3.2), (-2.3, 2.3), r"\theta", "p")

        def blob(t):
            y = rk(ring.copy(), t, pend) if t > 0 else ring
            return Polygon(*[ax.pt(a, b) for a, b in zip(y[0], y[1])], color=GLD, stroke_width=3).set_fill(GLD, 0.45)

        def area(t):
            y = rk(ring.copy(), t, pend) if t > 0 else ring
            return 0.5 * abs(np.sum(y[0] * np.roll(y[1], -1) - y[1] * np.roll(y[0], -1)))
        orbits = VGroup()
        for a0 in (0.6, 1.2, 1.8, 2.4):
            orbits.add(VMobject(color=GREY_D, stroke_width=2).set_points_as_corners([ax.pt(*rk(np.array([a0, 0.0]), t, pend, 80)) for t in np.linspace(0, 10, 160)]))
        b = blob(0)
        f0 = E(r"H=\frac{p^2}{2}-\cos\theta\quad(\text{pendulum, scaled units})", (3.5, 2.4), 32)
        labs = [E(r"t=%g:\ \ \text{area}=%.3f" % (t, area(t)), (3.5, 1.1 - 0.8 * i), 34, GLD) for i, t in enumerate((0, 4, 12, 24))]
        t1 = N("the shape stretches, the area does not change", (3.5, -2.3), GF, 23, 6)
        t2 = N("a point carries its density with it", (3.5, -3.2), WHITE, 22, 6)
        self.nar("Liouville's theorem has a vivid meaning. An observer riding on a representative point sees a constant density around it. The swarm moves like an incompressible fluid. Watch a pendulum, with angle theta and momentum p. The faint curves are trajectories at different energies. Release a round patch of initial states, computed numerically. Larger swings take longer, so different parts of the patch drift apart. After four time units it is already deformed. After twelve it is stretched and bent. After twenty four it is a long curved filament. Yet the computed area stays the same at every step. A patch never shrinks onto a point, and never spreads over a larger volume.",
                 [FadeIn(h), Create(ax.g), FadeIn(f0)],
                 still(),
                 still(),
                 FadeIn(t2),
                 Create(orbits),
                 [FadeIn(b), FadeIn(labs[0])],
                 still(),
                 [Transform(b, blob(4)), FadeIn(labs[1])],
                 [Transform(b, blob(12)), FadeIn(labs[2])],
                 [Transform(b, blob(24)), FadeIn(labs[3])],
                 FadeIn(t1),
                 still())

    def sc23_equil(self):
        h = sec("Which densities describe equilibrium?")
        f0 = E(r"\frac{\partial\rho}{\partial t}=0\quad\text{requires}\quad[\rho,H]=0", (0, 2.5), 40, GLD)
        a = pill("ρ = constant on the allowed region", EC, 6.0, 0.8, 22).move_to(P2(-3.4, 0.9))
        b = pill("ρ = ρ(H(q, p))", GF, 6.0, 0.8, 22).move_to(P2(3.4, 0.9))
        f1 = E(r"\text{microcanonical ensemble}", (-3.4, -0.2), 34, EC)
        f2 = E(r"[\rho(H),H]=\rho'(H)\,[H,H]=0", (3.4, -0.2), 34)
        f3 = E(r"\text{most natural choice: }\rho\propto e^{-H/kT}", (3.4, -1.4), 34, GF)
        f4 = E(r"\text{canonical ensemble (next lecture)}", (3.4, -2.4), 32)
        f5 = E(r"\rho=\begin{cases}\text{const}&E-\Delta\le H\le E\\0&\text{otherwise}\end{cases}", (-3.4, -2.0), 36, BC)
        self.nar("Equilibrium needs a density with no explicit time dependence. Liouville's theorem then requires its Poisson bracket with H to vanish. The simplest solution is a density that is constant over the allowed region. Every region of equal volume then carries equal probability. This is the postulate of equal a priori probabilities, now in classical form. The ensemble it defines is called microcanonical. A more general solution lets rho depend on position and momentum only through the energy H. The bracket then vanishes automatically, because H commutes with itself. The most natural member of this family is an exponential in H, the canonical ensemble. That is the subject of the next lecture. For now, rho is constant inside the energy shell, and zero outside it.",
                 [FadeIn(h)],
                 FadeIn(f0),
                 FadeIn(a),
                 still(),
                 still(),
                 FadeIn(f1),
                 FadeIn(b),
                 FadeIn(f2),
                 FadeIn(f3),
                 FadeIn(f4),
                 FadeIn(f5))

    def sc24_micro(self):
        h = sec("The microcanonical ensemble and time averages")
        out = Circle(radius=2.0, color=EC, stroke_width=3).move_to(P2(-4.2, 0.2))
        shell = Annulus(inner_radius=1.6, outer_radius=2.0, color=EC, fill_opacity=0.25).move_to(P2(-4.2, 0.2))
        pts = []
        for t in np.linspace(0, TAU * 9, 1400):
            r = 1.8 + 0.17 * np.sin(t * 0.618 * 3)
            a = t * 1.0 + 0.9 * np.sin(t * 0.271)
            pts.append(P2(-4.2 + r * np.cos(a), 0.2 + r * np.sin(a)))
        tr = VMobject(color=GLD, stroke_width=1.5).set_points_as_corners(pts)
        f1 = E(r"\omega=\int' d^{3N}q\,d^{3N}p", (2.8, 2.4), 36, GLD)
        t = N("prime: only the part with E − Δ ≤ H ≤ E", (2.8, 1.6), GREY_B, 21, 7.4)
        f2 = E(r"\langle f\rangle=\text{time average of ensemble average}", (2.8, 0.6), 30)
        f3 = E(r"=\text{ensemble average of time average}", (2.8, -0.2), 30)
        f4 = E(r"=\text{long-time average of one system}=f_{\text{measured}}", (2.8, -1.0), 30, GF)
        f5 = E(r"\Gamma=\frac{\omega}{\omega_0},\qquad S=k\ln\Gamma=k\ln\frac{\omega}{\omega_0}", (2.8, -2.3), 36, BC)
        f6 = N("ω₀: the phase-space volume that counts as one microstate", (2.8, -3.3), WHITE, 22, 7.6)
        s = N("schematic path in the energy shell", (-4.2, -2.6), GREY_B, 20, 5)
        self.nar("The allowed region has a total volume omega, the integral over the energy shell. Why should an average over imaginary copies match a measurement on one real system? The argument runs like this. The ensemble is stationary, so averaging its average over time changes nothing. The two averagings are independent, so their order can be swapped. Over a long enough time, every copy of the system should give the same time average. So the ensemble average equals the long time average of a single system. And a measurement is exactly such a long time average. The key assumption is that one trajectory passes close to every point of the energy shell. This is the quasi ergodic hypothesis, and it is hard to prove for real systems. To connect with thermodynamics we need to turn volume into a number of states. Divide omega by the volume that represents one microstate, omega zero. Then the entropy is k times the logarithm of that ratio.",
                 [FadeIn(h), Create(out), FadeIn(shell), FadeIn(f1), FadeIn(t)],
                 still(),
                 still(),
                 FadeIn(f2),
                 FadeIn(f3),
                 still(),
                 FadeIn(f4),
                 hl(f4, GF),
                 [cont(Create(tr), 5), FadeIn(s)],
                 still(),
                 still(),
                 [FadeIn(f5[0][:4]), FadeIn(f6)],
                 FadeIn(f5[0][4:]))

    def sc25_examples(self):
        h = sec("Fixing ω₀: the ideal gas and one particle")
        f1 = E(r"\omega=V^N\int'd^{3N}p\approx V^N\frac{\Delta}{E}\,\frac{(2\pi mE)^{3N/2}}{\left(\frac{3N}{2}-1\right)!}", (0, 2.4), 36, GLD, 11)
        f2 = E(r"\text{quantum count: }\Gamma\approx\frac{\Delta}{E}\,\frac{V^N}{h^{3N}}\,\frac{(2\pi mE)^{3N/2}}{\left(\frac{3N}{2}-1\right)!}", (0, 0.9), 34, w=11)
        f3 = E(r"\omega_0=\frac{\omega}{\Gamma}=h^{3N}", (0, -0.5), 46, GF)
        fr = rect(f3, GF)
        f4 = E(r"\text{one particle: }\#(p\le P)=\frac{V}{h^3}\frac{4\pi}{3}P^3", (-3.4, -1.9), 32)
        f5 = E(r"g(p)\,dp=\frac{V}{h^3}4\pi p^2\,dp", (3.4, -1.9), 34)
        f6 = E(r"a(\epsilon)\,d\epsilon=\frac{V}{h^3}2\pi(2m)^{3/2}\epsilon^{1/2}\,d\epsilon", (0, -3.1), 36, BC)
        self.nar("Evaluate the phase volume for the ideal gas. The positions give V to the N at once. The momenta fill a thin spherical shell in three N dimensions, of radius the square root of two m E. Its volume is the surface area times the thickness. Compare this with the quantum count in the same energy window. All the factors match, except a power of Planck's constant. So one microstate occupies a phase space volume of h to the three N. In general, with script N degrees of freedom, it is h to that power. For a single particle, the number of states with momentum below P is the volume of space times the volume of a momentum sphere, divided by h cubed. Differentiating gives the number of states with momentum between p and p plus d p. Changing variable to energy gives the density of states. It grows as the square root of the energy, a result we will use often. Notice that the volume element of phase space carries units of action for each degree of freedom. Planck's constant has exactly those units, so the ratio is a pure number.",
                 [FadeIn(h)],
                 FadeIn(f1[0][:8]),
                 still(),
                 FadeIn(f1[0][8:]),
                 FadeIn(f2),
                 [FadeIn(f3), Create(fr)],
                 still(),
                 FadeIn(f4),
                 FadeIn(f5),
                 FadeIn(f6),
                 still(),
                 hl(f6, BC),
                 still(),
                 still())

    def sc26_oscillator(self):
        h = sec("Check: the harmonic oscillator")
        f0 = E(r"H=\frac12\kappa q^2+\frac{p^2}{2m},\qquad\omega=\sqrt{\kappa/m}", (0, 2.6), 36, GLD)
        c = P2(-3.8, -0.4)
        ax = VGroup(Line(c + LEFT * 2.8, c + RIGHT * 2.8, color=GREY_B), Line(c + DOWN * 2.3, c + UP * 2.3, color=GREY_B),
                    MathTex("q", font_size=30).move_to(c + RIGHT * 3.05), MathTex("p", font_size=30).move_to(c + UP * 2.55))
        ells = VGroup(*[Ellipse(width=2 * 2.3 * np.sqrt((n + 0.5) / 4.5), height=2 * 1.9 * np.sqrt((n + 0.5) / 4.5), color=EC, stroke_width=2.5).move_to(c) for n in range(5)])
        band = Difference(Ellipse(width=4.6 * np.sqrt(3.5 / 4.5), height=3.8 * np.sqrt(3.5 / 4.5)), Ellipse(width=4.6 * np.sqrt(2.5 / 4.5), height=3.8 * np.sqrt(2.5 / 4.5)), color=GLD, fill_opacity=0.6, stroke_width=0).move_to(c)
        f1 = E(r"\frac{q^2}{2E/m\omega^2}+\frac{p^2}{2mE}=1", (3.2, 1.3), 34)
        f2 = E(r"\text{area inside}=\frac{2\pi E}{\omega}", (3.2, 0.2), 36, EC)
        f3 = E(r"\text{shell }\Delta:\quad\frac{2\pi\Delta}{\omega}", (3.2, -0.8), 36, GLD)
        f4 = E(r"E_n=\left(n+\tfrac12\right)\hbar\omega\ \Rightarrow\ \#\text{levels}\approx\frac{\Delta}{\hbar\omega}", (3.2, -1.9), 32)
        f5 = E(r"\omega_0=\frac{2\pi\Delta/\omega}{\Delta/\hbar\omega}=2\pi\hbar=h", (3.2, -3.1), 38, GF)
        self.nar("A second system makes the same point. A mass on a spring has kinetic plus elastic energy. Its trajectory in the phase plane is an ellipse. The two half axes grow as the square root of the energy. So the area inside grows in proportion to the energy. It is two pi E over the angular frequency. A shell of energy width delta therefore has area two pi delta over omega. Quantum mechanics allows only evenly spaced levels, separated by h bar omega. In phase space these are particular ellipses, and the area between neighbours is the same for every pair. A wide shell contains about delta over h bar omega levels. Dividing the area by this number gives exactly h. So one quantum state occupies an area h for each degree of freedom, just as for the gas.",
                 [FadeIn(h)],
                 FadeIn(f0),
                 [FadeIn(ax), Create(ells[-1]), FadeIn(f1)],
                 still(),
                 still(),
                 FadeIn(f2),
                 [FadeIn(band), FadeIn(f3)],
                 FadeIn(f4[0][:12]),
                 Create(ells[:-1]),
                 FadeIn(f4[0][12:]),
                 FadeIn(f5),
                 hl(f5, GF))

    def sc27_quantum(self):
        h = sec("Quantum states and phase space")
        f0 = E(r"\Delta q\,\Delta p\gtrsim\hbar", (-3.4, 2.4), 48, GLD)
        o = P2(-6.0, -2.3)
        grid = VGroup(*[Line(o + RIGHT * 0.6 * i, o + RIGHT * 0.6 * i + UP * 3.6, color=GREY_D) for i in range(9)],
                      *[Line(o + UP * 0.6 * j, o + UP * 0.6 * j + RIGHT * 4.8, color=GREY_D) for j in range(7)])
        cell = Square(0.6, color=GLD, stroke_width=4).set_fill(GLD, 0.4).move_to(o + P2(2.1, 2.1))
        rng = np.random.RandomState(30)
        dots = VGroup(*[Dot(cell.get_center() + np.array([rng.uniform(-0.24, 0.24), rng.uniform(-0.24, 0.24), 0]), radius=0.025, color=WHITE) for _ in range(12)])
        t = N("each cell of area of order h per (q, p) pair: one state", (-3.6, -3.0), GREY_B, 21, 5.6)
        f1 = E(r"\text{cells of volume }\sim\hbar^{\mathcal N}\text{ in }2\mathcal N\text{ dimensions}", (3.0, 2.4), 32)
        f2 = E(r"\text{exact value needs counting: }\omega_0=h^{\mathcal N}", (3.0, 1.3), 34, GF)
        f3 = N("Sackur and Tetrode fitted the entropy of mercury vapour and found the factor is 1", (3.0, 0.2), WHITE, 22, 6.8)
        f4 = E(r"\text{photons: }\ p=\frac{h\nu}{c}", (3.0, -1.0), 34)
        f5 = E(r"\frac{V\,4\pi p^2dp}{h^3}=V\frac{4\pi\nu^2}{c^3}d\nu", (3.0, -2.2), 36, BC)
        f6 = N("Rayleigh's mode count; times 2 for the polarizations", (3.0, -3.3), WHITE, 22, 6.8)
        self.nar("Why should Planck's constant appear in a classical counting problem? The uncertainty principle gives the reason. Position and momentum cannot both be sharp, and the product of their spreads is at least of order h bar. So a point in phase space cannot be located more finely than a small patch. Positions inside one patch are not physically distinct. It is natural to divide phase space into cells, one for each quantum state. This argument fixes only the order of magnitude. The exact size comes from comparing with real quantum counts, as we just did. Historically, Tetrode compared the entropy formula with data on mercury vapour, and found the numerical factor to be one. Bose used the same cells for light. A photon's momentum is h times frequency divided by the speed of light. Counting cells of volume h cubed then reproduces Rayleigh's count of standing waves. A factor of two for polarization leaves the cell size unchanged. This is a semiclassical picture. It works well when many states lie close together, which is the case at high energies.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(f0),
                 [Create(grid), FadeIn(cell)],
                 FadeIn(dots),
                 [FadeIn(f1), FadeIn(t)],
                 still(),
                 FadeIn(f2),
                 FadeIn(f3),
                 FadeIn(f4),
                 still(),
                 FadeIn(f5),
                 FadeIn(f6),
                 still(),
                 still())

    def sc28_recap(self):
        h = sec("Recap")
        rows = VGroup(*[pill(s, c, 11.8, 0.66, 22) for s, c in [
            ("isolated system in equilibrium: all microstates equally likely", EC),
            ("S = k ln Ω; its derivatives give T, P and μ", GLD),
            ("ideal gas: PV = NkT, E = 3NkT/2, Sackur-Tetrode entropy", GF),
            ("identical particles: divide by N! in the classical limit", BC),
            ("Liouville: the ensemble flows as an incompressible fluid", PHI),
            ("microcanonical ensemble: uniform density in the energy shell", EC),
            ("one quantum state occupies phase volume h per degree of freedom", RHO)]])
        for i, r in enumerate(rows):
            r.move_to(P2(0, 2.4 - 0.85 * i))
        self.nar("Here is the whole logic in a few lines. An isolated system is equally likely to be in any of its microstates. The logarithm of their number is the entropy, and its slopes give temperature, pressure and chemical potential. For the ideal gas this reproduces the gas law and predicts the absolute entropy. Indistinguishable particles require the factor of N factorial. In phase space, Liouville's theorem tells us which densities can be stationary. The simplest one is the microcanonical ensemble. And Planck's constant sets the size of one state. Counting at fixed energy is often awkward. Next we let the system exchange energy with a large reservoir, which makes calculations far easier.",
                 [FadeIn(h)],
                 FadeIn(rows[0]),
                 FadeIn(rows[1]),
                 FadeIn(rows[2]),
                 FadeIn(rows[3]),
                 FadeIn(rows[4]),
                 FadeIn(rows[5]),
                 FadeIn(rows[6]),
                 still(),
                 still())

    def sc29_end(self):
        self.end_card("SM03", "The canonical ensemble", course=COURSE)
