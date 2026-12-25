"""SM06: Ising model, mean field theory, Bethe approximation, transfer matrix, two dimensions."""
from scipy.optimize import brentq
from smhelp_K import *


def spin_grid(S, center, side, up=(242, 209, 107), dn=(40, 90, 140)):
    img = np.where((S > 0)[..., None], np.array(up, np.uint8), np.array(dn, np.uint8)).astype(np.uint8)
    img = np.kron(img, np.ones((12, 12, 1), np.uint8))
    m = ImageMobject(img)
    m.height = side
    return m.move_to(P2(*center))


def metropolis(T, n=48, sweeps=400, seed=1, start=None):
    r = np.random.RandomState(seed)
    S = r.choice([-1, 1], (n, n)) if start is None else start.copy()
    ii, jj = np.indices((n, n))
    for _ in range(sweeps):
        for par in (0, 1):
            nb = sum(np.roll(S, s, a) for s in (1, -1) for a in (0, 1))
            dE = 2 * S * nb
            flip = (r.rand(n, n) < np.exp(-dE / T)) & ((ii + jj) % 2 == par)
            S = np.where(flip, -S, S)
    return S


def arrows_grid(center, spins, gap=0.62):
    g = VGroup()
    nr, nc = spins.shape
    for i in range(nr):
        for j in range(nc):
            p = P2(center[0] + (j - (nc - 1) / 2) * gap, center[1] - (i - (nr - 1) / 2) * gap)
            s = spins[i, j]
            g.add(Arrow(p - UP * 0.24 * s, p + UP * 0.24 * s, buff=0, color=GLD if s > 0 else EC, stroke_width=5,
                        tip_length=0.16, max_tip_length_to_length_ratio=0.5, max_stroke_width_to_length_ratio=50))
    return g


def m_bw(t):
    if t >= 1:
        return 0.0
    return brentq(lambda m: m - np.tanh(m / t), 1e-7, 1.0)


def bethe_x(K, q=4):
    if (q - 1) * np.tanh(K) <= 1 + 1e-9:
        return 0.0
    return brentq(lambda x: x - (q - 1) / 2 * np.log(np.cosh(x + K) / np.cosh(x - K)), 1e-6, 60)


def m_bethe(T, q=4):
    K = 1 / T
    x = bethe_x(K, q)
    return np.sinh(2 * x) / (np.cosh(2 * x) + np.exp(-2 * K))


def c_onsager(K):
    th = np.linspace(0, PI / 2, 4001)

    def lnz(K):
        k = 2 * np.sinh(2 * K) / np.cosh(2 * K) ** 2
        f = np.log((1 + np.sqrt(np.maximum(1 - (k * np.sin(th)) ** 2, 0))) / 2)
        return np.log(2 * np.cosh(2 * K)) + np.sum((f[1:] + f[:-1]) / 2) * (th[1] - th[0]) / PI

    d = 2e-4
    return K * K * (lnz(K + d) - 2 * lnz(K) + lnz(K - d)) / d ** 2


class SM06(PH):
    def sc00_title(self):
        self.title_card("SM06", "Ising model, transfer matrix and mean field theory", course=COURSE)

    def sc01_plan(self):
        h = sec("Order out of interaction")
        S = metropolis(1.7, sweeps=60, seed=4)
        im = spin_grid(S, (-3.8, -0.1), 4.6)
        rows = VGroup(*[pill(s, c, 5.8, 0.62, 21) for s, c in [
            ("the Ising model and its cousins", EC), ("mean field theory", GF), ("the Bethe approximation", PHI),
            ("exact solution in one dimension", RHO), ("two dimensions: exact results", BC)]])
        for i, r in enumerate(rows):
            r.move_to(P2(3.4, 2.0 - 1.0 * i))
        self.nar("A piece of iron can be a magnet even with no field applied. Heat it beyond about a thousand kelvin and the magnetism disappears. Each atom carries a tiny magnetic moment, and neighbouring moments influence each other. Nothing in that local rule mentions a special temperature. Yet the whole crystal changes its behaviour sharply at one. Such cooperative changes are called phase transitions. The picture shows a computer simulation of spins that prefer to agree. In this lecture we study the simplest model that does this. First we approximate it by mean field theory, then by the better Bethe method. Then we solve it exactly in one dimension, and quote the exact results in two.",
                 FadeIn(h),
                 still(),
                 still(),
                 still(),
                 still(),
                 still(),
                 FadeIn(im),
                 FadeIn(rows[0]),
                 [FadeIn(rows[1]), FadeIn(rows[2])],
                 [FadeIn(rows[3]), FadeIn(rows[4])])

    def sc10_model(self):
        h = sec("From exchange to the Ising model")
        rng = np.random.RandomState(7)
        sp = rng.choice([-1, 1], (5, 5))
        g = arrows_grid((-3.8, 0.1), sp, 0.85)
        bond = Line(P2(-3.8, 0.1), P2(-2.95, 0.1), color=WHITE, stroke_width=4)
        a1 = R(r"\text{Heisenberg: }E=-2J\sum_{nn}\mathbf{s}_i\cdot\mathbf{s}_j+\text{const}", 2.5, fs=30)
        a2 = R(r"\text{Ising: keep one component, }\sigma_i=\pm1", 1.55, fs=30)
        a3 = R(r"H=-J\sum_{nn}\sigma_i\sigma_j-\mu B\sum_{i=1}^N\sigma_i", 0.4, GLD, 36)
        a4 = R(r"J>0:\ \text{ferromagnet};\quad J<0:\ \text{antiferromagnet}", -0.7, fs=30)
        a5 = R(r"\text{nn: each nearest neighbour pair once}", -1.6, GREY_B, 28)
        a6 = R(r"\mu:\ \text{moment per site},\quad B:\ \text{applied field}", -2.4, GREY_B, 28)
        a7 = R(r"2^N\ \text{configurations}", -3.15, GF, 32)
        self.nar("Place one magnetic atom on every site of a regular lattice. The interaction between neighbouring spins is mainly electrical, through quantum exchange. Electrons with parallel and antiparallel spins have different spatial wave functions, so different Coulomb energies. The result acts like a coupling between the two spin vectors, called the Heisenberg model. Lenz and Ising simplified it by keeping only one component. Each spin is then a number sigma, plus one for up or minus one for down. The energy has two terms. Each nearest neighbour pair lowers the energy by J if it agrees, and raises it by J if it disagrees. An applied field B favours spins pointing along it. Positive J favours alignment, a ferromagnet. Negative J favours alternation, an antiferromagnet. With N sites there are two to the N configurations.",
                 [FadeIn(h), FadeIn(g)],
                 Create(bond),
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 ApplyMethod(bond.set_color, GF),
                 [FadeIn(a6), FadeIn(a5)],
                 FadeIn(a4),
                 ApplyMethod(bond.set_color, BC),
                 FadeIn(a7))

    def sc11_thermo(self):
        h = sec("What we want to compute")
        a1 = E(r"Q_N(T,B)=\sum_{\sigma_1=\pm1}\cdots\sum_{\sigma_N=\pm1}e^{-H\{\sigma\}/kT}", (0, 2.4), 36, GLD, 11)
        a2 = E(r"A=-kT\ln Q_N\qquad U=kT^2\,\partial_T\ln Q_N\qquad C=\partial U/\partial T", (0, 1.0), 34, WHITE, 11)
        a3 = E(r"M=\Big\langle\mu\sum_i\sigma_i\Big\rangle=-\left(\frac{\partial A}{\partial B}\right)_T\qquad\chi=\left(\frac{\partial M}{\partial B}\right)_T", (0, -0.4), 34, WHITE, 11)
        a4 = E(r"\text{spontaneous magnetization: }M(T,B\to0^+)", (0, -1.8), 34, GF, 11)
        t = N("the order of the two limits matters: first infinite size, then vanishing field", (0, -3.0), GREY_B, 22, 11)
        self.nar("The canonical ensemble tells us what to do. Sum the Boltzmann factor over every configuration, giving the partition function Q. Its logarithm gives the free energy A. Temperature derivatives give the energy U and the heat capacity C. The magnetization M is the average total moment. It follows from the derivative of the free energy with respect to the field. Its derivative with respect to the field is the susceptibility. The question of ferromagnetism is whether M survives when the field is removed. Such a leftover is called spontaneous magnetization. We take the system infinitely large first, and only then let the field go to zero.",
                 FadeIn(h),
                 FadeIn(a1),
                 [FadeIn(a2)],
                 still(),
                 FadeIn(a3),
                 still(),
                 Create(rect(a3)),
                 FadeIn(a4),
                 Create(rect(a4, GF)),
                 FadeIn(t))

    def sc12_counting(self):
        h = sec("Why it is hard: counting configurations")
        sp = np.array([[1, 1, -1, -1], [1, 1, 1, -1], [-1, 1, -1, -1], [-1, -1, 1, 1]])
        g = arrows_grid((-4.0, 0.2), sp, 0.95)
        bonds = VGroup()
        for i in range(4):
            for j in range(4):
                p = P2(-4.0 + (j - 1.5) * 0.95, 0.2 - (i - 1.5) * 0.95)
                for di, dj in ((0, 1), (1, 0)):
                    if i + di < 4 and j + dj < 4:
                        col = GF if sp[i, j] == sp[i + di, j + dj] else BC
                        qq = P2(-4.0 + (j + dj - 1.5) * 0.95, 0.2 - (i + di - 1.5) * 0.95)
                        bonds.add(Line(p + (qq - p) * 0.3, p + (qq - p) * 0.7, color=col, stroke_width=5))
        lab = N("green bonds agree, red bonds disagree", (-4.0, -2.4), GREY_B, 20)
        a1 = R(r"q=\text{coordination number (neighbours per site)}", 2.55, fs=28)
        a2 = R(r"N_++N_-=N", 1.75, fs=32)
        a3 = R(r"qN_+=2N_{++}+N_{+-},\qquad qN_-=2N_{--}+N_{+-}", 0.95, fs=30)
        a4 = R(r"N_{++}+N_{--}+N_{+-}=\tfrac12qN", 0.15, fs=30)
        a5 = R(r"H=-J\left(\tfrac12qN-2qN_++4N_{++}\right)-\mu B\,(2N_+-N)", -0.85, GLD, 30)
        a6 = R(r"Q_N=\sum_{N_+,N_{++}}g_N(N_+,N_{++})\,e^{-H/kT}", -1.9, GF, 32)
        t = T("g: number of arrangements with these two counts; it is the hard part", -2.95, WHITE)
        self.nar("The energy does not depend on every spin separately. It depends only on a few counts. Let q be the number of neighbours of each site. It is two for a chain, four for a square lattice and six for a simple cubic one. Let N plus and N minus count up and down spins. Also count pairs of neighbours that are both up, both down, or mixed. Every up spin touches q bonds. A bond joining two up spins is counted twice this way, and a mixed bond once. The same holds for down spins. So all the counts follow from just N plus and N plus plus. The energy becomes a simple expression in these two numbers. The partition function is then a sum over them, weighted by the number of arrangements. Finding that number for a real lattice is the whole difficulty.",
                 [FadeIn(h), FadeIn(g)],
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 [Create(bonds), FadeIn(lab)],
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(a6),
                 [FadeIn(t)])

    def sc13_sim(self):
        h = sec("What the model actually does")
        ims, labs = [], []
        for i, (T_, s) in enumerate([(4.0, 2), (2.269, 3), (1.6, 6)]):
            start = None if T_ > 2 else np.ones((64, 64), int)
            S = metropolis(T_, n=64, sweeps=500, seed=s, start=start)
            ims.append(spin_grid(S, (-4.6 + 4.6 * i, 0.3), 3.9))
        for i, s in enumerate(["T = 4.0 J/k: disorder", "T = 2.27 J/k: critical", "T = 1.6 J/k: order"]):
            labs.append(N(s, (-4.6 + 4.6 * i, -2.05), (EC, GF, GLD)[i], 22, 4.2))
        t = N("Metropolis simulation, 64 x 64 spins, B = 0; the cold run starts all up", (0, -2.65), GREY_B, 20, 13)
        t2 = N("energy favours agreement, entropy favours disorder; T sets the winner", (0, -3.35), GLD, 21, 13)
        self.nar("Before approximating, let us watch the model. These are snapshots from a computer simulation of a square lattice. At high temperature, neighbouring spins agree only slightly more than by chance. The pattern is fine grained, and the net magnetization is close to zero. At low temperature almost all spins point the same way. Only small islands of the other colour flicker into existence. In between, near a special temperature, there are clusters of every size. This is the critical point. The cause is a competition. Agreement lowers the energy, while disorder has more configurations and so more entropy. Temperature decides which one wins.",
                 [FadeIn(h), FadeIn(t)],
                 still(),
                 [FadeIn(ims[0]), FadeIn(labs[0])],
                 still(),
                 [FadeIn(ims[2]), FadeIn(labs[2])],
                 still(),
                 [FadeIn(ims[1]), FadeIn(labs[1])],
                 still(),
                 FadeIn(t2),
                 still(),
                 still())

    def sc20_gas(self):
        h = sec("The same model as a lattice gas")
        rng = np.random.RandomState(13)
        occ = rng.rand(6, 6) < 0.4
        g = VGroup()
        for i in range(6):
            for j in range(6):
                p = P2(-5.9 + 0.8 * j, 2.1 - 0.8 * i)
                g.add(Dot(p, radius=0.22, color=GLD) if occ[i, j] else Circle(radius=0.22, color=GREY_B, stroke_width=2).move_to(p))
        lab = N("filled: atom (spin up); empty: hole (spin down)", (-3.9, -3.05), GREY_B, 20)
        a1 = R(r"E=-\varepsilon_0\,N_{aa}\qquad(\text{at most one atom per site})", 2.5, fs=30)
        a2 = R(r"\sigma_i=2n_i-1,\qquad n_i=0\ \text{or}\ 1", 1.6, fs=32)
        a3 = R(r"-J\sigma_i\sigma_j=-4J\,n_in_j+2J(n_i+n_j)-J", 0.7, fs=30)
        a4 = R(r"\varepsilon_0=4J", -0.3, GLD, 40)
        a5 = R(r"\text{chemical potential}\ \leftrightarrow\ 2\mu B-2qJ", -1.3, fs=30)
        a6 = R(r"\text{grand canonical gas}\ \leftrightarrow\ \text{canonical magnet}", -2.3, GF, 30)
        t = T("number of atoms free to vary plays the role of magnetization free to vary", -3.15, GREY_B, 20)
        self.nar("The same mathematics describes systems that are not magnets. Let each lattice site hold at most one atom. Two atoms on neighbouring sites attract with energy epsilon zero. This is called a lattice gas. Let n be one for an occupied site and zero for an empty one. Then a spin is two n minus one. Substitute this into the magnetic energy of a bond. The product term becomes an attraction between occupied sites, of strength four J. So the gas maps onto the magnet with epsilon zero equal to four J. The leftover terms are linear in n, like a chemical potential. Because the number of atoms can change, the gas is in the grand canonical ensemble. Its grand partition function is the magnet's canonical one, apart from a simple factor. Condensation of the gas into liquid is then the twin of magnetic ordering.",
                 [FadeIn(h), FadeIn(g)],
                 [FadeIn(lab)],
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 [FadeIn(a6)],
                 still(),
                 FadeIn(t))

    def sc21_alloy(self):
        h = sec("And as a binary alloy or mixture")
        rng = np.random.RandomState(5)

        def lat(order, cx):
            g = VGroup()
            for i in range(5):
                for j in range(5):
                    a = ((i + j) % 2 == 0) if order else (rng.rand() < 0.5)
                    g.add(Dot(P2(cx + 0.52 * (j - 2), 0.8 - 0.52 * (i - 2)), radius=0.2, color=BC if a else EC))
            return g

        g1, g2 = lat(True, -5.1), lat(False, -2.0)
        l1 = N("ordered alloy", (-5.1, -1.0), GREY_B, 20, 2.8)
        l2 = N("mixed (disordered)", (-2.0, -1.0), GREY_B, 20, 2.8)
        a1 = R(r"E=\varepsilon_{11}N_{11}+\varepsilon_{22}N_{22}+\varepsilon_{12}N_{12}", 2.5, fs=32)
        a2 = R(r"qN_1=2N_{11}+N_{12},\qquad qN_2=2N_{22}+N_{12}", 1.4, fs=30)
        a3 = R(r"E=\text{const}_{N_1}+(\varepsilon_{11}+\varepsilon_{22}-2\varepsilon_{12})\,N_{11}", 0.3, GLD, 30)
        a4 = R(r"\text{only this combination shapes the physics}", -0.7, fs=28)
        a5 = R(r"\text{unlike neighbours preferred: order at low }T", -1.7, GF, 28)
        a6 = R(r"\text{like neighbours preferred: separation at low }T", -2.6, BC, 28)
        t = N("species 1 and 2 on the sites, numbers fixed", (-3.6, -2.0), GREY_B, 20)
        self.nar("A third example is an alloy of two metals on a crystal lattice. Each site holds an atom of kind one or kind two. Each type of neighbouring pair has its own bond energy. The numbers of each kind are fixed, so the pair counts are linked. Exactly as for spins, only one pair count stays free. The energy then depends on one combination of the three bond energies. If unlike neighbours are cheaper, atoms alternate at low temperature, as on the left. Heating mixes them up until the preference for particular sites is lost. That is an order disorder transition. If like neighbours are cheaper, the two metals instead separate into two regions. In magnetic language the first case is an antiferromagnet and the second a ferromagnet with fixed magnetization.",
                 [FadeIn(h), FadeIn(t)],
                 [FadeIn(g2), FadeIn(l2)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 [FadeIn(a5), FadeIn(g1), FadeIn(l1)],
                 still(),
                 FadeIn(a4),
                 FadeIn(a6),
                 still())

    def sc30_meanfield(self):
        h = sec("Mean field theory: Bragg-Williams")
        c = P2(-3.9, 0.1)
        center = Arrow(c - UP * 0.4, c + UP * 0.4, buff=0, color=GLD, stroke_width=7)
        nbs, lines = VGroup(), VGroup()
        for k, (dx, dy, s) in enumerate([(1.4, 0, 1), (-1.4, 0, 1), (0, 1.4, -1), (0, -1.4, 1)]):
            p = c + P2(dx, dy)
            nbs.add(Arrow(p - UP * 0.35 * s, p + UP * 0.35 * s, buff=0, color=EC, stroke_width=5))
            lines.add(DashedLine(c + P2(dx, dy) * 0.3, c + P2(dx, dy) * 0.62, color=GREY_B))
        avg = VGroup(*[Arrow(c + P2(dx, dy) - UP * 0.22, c + P2(dx, dy) + UP * 0.22, buff=0, color=GF, stroke_width=5) for dx, dy in [(1.4, 0), (-1.4, 0), (0, 1.4), (0, -1.4)]])
        al = N("each neighbour replaced by the average spin", (-3.9, -2.4), GF, 20)
        a1 = R(r"L=\frac1N\sum_i\sigma_i=\frac{N_+-N_-}{N},\qquad-1\le L\le1", 2.5, fs=30)
        a2 = R(r"N_\pm=\tfrac N2(1\pm L),\qquad M=N\mu L", 1.45, fs=32)
        a3 = R(r"\sum_{nn}\sigma_i\sigma_j\ \to\ \tfrac12qL\sum_i\sigma_i", 0.4, GF, 32)
        a4 = R(r"U=-\tfrac12qJN\,L^2-\mu BN\,L", -0.75, GLD, 36)
        a5 = R(r"\text{field felt by one spin: }B+B',\quad \mu B'=qJL", -1.85, fs=30)
        a6 = T("Weiss molecular field: produced by the order itself", -2.9)
        self.nar("The zeroth approximation is called mean field theory, or the Bragg Williams approximation. Its idea is to replace each neighbour by the average behaviour of all spins. Define the order parameter L as the average of sigma over the lattice. It is zero for a random arrangement and plus or minus one for perfect order. It fixes the numbers of up and down spins, and the magnetization. Now look at one spin with its q neighbours. Replace the spin of each neighbour by L. In the sum over bonds, a factor one half avoids counting every bond twice. The energy then depends only on L. In effect, each spin feels the applied field plus an internal field. That internal field is q J L over mu. Weiss proposed such a molecular field in nineteen oh seven. What is thrown away are the fluctuations of the neighbours about their mean.",
                 [FadeIn(h), FadeIn(center), FadeIn(nbs), Create(lines)],
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 ApplyMethod(center.set_color, WHITE),
                 [FadeOut(nbs), FadeIn(avg), FadeIn(al)],
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 Create(rect(a5)),
                 FadeIn(a6),
                 still())

    def sc31_selfcon(self):
        h = sec("The self-consistency condition")
        a1 = R(r"\text{flip up}\to\text{down costs }\ \Delta\varepsilon=2(qJL+\mu B)", 2.55, fs=30)
        a2 = R(r"\frac{N_-}{N_+}=\frac{1-L}{1+L}=e^{-\Delta\varepsilon/kT}", 1.45)
        a3 = R(r"\frac{qJL+\mu B}{kT}=\frac12\ln\frac{1+L}{1-L}=\tanh^{-1}L", 0.25, fs=32)
        a4 = R(r"L=\tanh\left(\frac{qJL+\mu B}{kT}\right)", -0.95, GLD, 40)
        a5 = R(r"B=0:\quad L_0=\tanh\left(\frac{qJL_0}{kT}\right)", -2.2, GF)
        ax = Ax(-6.3, -0.2, 5.2, 2.0, (-1.6, 1.6), (-1.2, 1.2), "L", "", xt=(-1, 1))
        ax.g.shift(DOWN * 0.0)
        diag = ax.curve(lambda x: x, WHITE, a=-1.2, b=1.2, sw=3)
        hi = ax.curve(lambda x: np.tanh(0.6 * x), EC)
        lo = ax.curve(lambda x: np.tanh(2.0 * x), BC)
        r0 = brentq(lambda m: m - np.tanh(2 * m), 0.1, 1)
        pts = VGroup(ax.dot(r0, r0), ax.dot(-r0, -r0), ax.dot(0, 0))
        l1 = N("warm: one crossing", (-5.0, -1.2), EC, 21, 2.8)
        l2 = N("cold: three crossings", (-2.2, -1.2), BC, 21, 2.8)
        l3 = N("line y = L and curve y = tanh(qJL/kT)", (-3.6, -2.3), GREY_B, 20)
        self.nar("Now find the value of L in equilibrium. Flipping one up spin down costs an energy delta epsilon. With the neighbours at their average, it is twice q J L plus mu B. The two orientations are populated according to the Boltzmann factor of that cost. Take the logarithm and rearrange. The result is the inverse hyperbolic tangent of L. So L equals the hyperbolic tangent of the total field over k T. The unknown appears on both sides, because the field that aligns a spin is made by the alignment. Set the applied field to zero and solve graphically. Draw the straight line y equals L and the tanh curve. When warm, the curve is shallow, and they cross only at zero. When cold, the curve starts steeper than the line, and two more crossings appear.",
                 FadeIn(h),
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 Create(rect(a4)),
                 [FadeIn(a5), Create(ax.g)],
                 [Create(diag), FadeIn(l3)],
                 [Create(hi), FadeIn(l1)],
                 [Create(lo), FadeIn(pts), FadeIn(l2)])

    def sc32_tc(self):
        h = sec("The critical temperature")
        ax = Ax(-6.3, -2.2, 5.6, 4.0, (0, 1.3), (-1.1, 1.1), r"T/T_c", r"L_0", xt=(0.5, 1))
        up = ax.curve(lambda t: m_bw(t) if t > 0.02 else 1.0, GLD, a=0.001, b=1.0, n=400)
        dn = ax.curve(lambda t: -(m_bw(t) if t > 0.02 else 1.0), EC, a=0.001, b=1.0, n=400)
        zero = Line(ax.pt(1, 0), ax.pt(1.3, 0), color=WHITE, stroke_width=4)
        a1 = R(r"\text{nonzero }L_0\ \text{needs slope }\ \frac{qJ}{kT}>1", 2.5, fs=30)
        a2 = R(r"T_c=\frac{qJ}{k}", 1.4, GLD, 44)
        a3 = R(r"\tanh x\simeq x-\frac{x^3}{3},\qquad x=L_0T_c/T", 0.25, fs=30)
        a4 = R(r"L_0\simeq\sqrt{3\left(1-T/T_c\right)}\quad(T\to T_c^-)", -0.85, GF, 34)
        a5 = R(r"L_0\simeq1-2e^{-2T_c/T}\quad(T\ll T_c)", -1.9, fs=32)
        a6 = T("B to 0+ selects the positive branch: the up-down symmetry is broken", -2.95, WHITE)
        self.nar("The nonzero solutions exist only if the curve starts steeper than the line. That means q J over k T exceeds one. So there is a sharp temperature, T c equal to q J over k. It is called the Curie temperature. Above it the only solution is zero magnetization. Below it we get a pair of solutions, plus and minus. Close to T c the magnetization is small, so expand the tanh to third order. Solving gives a square root of the distance from T c. The power one half is called the critical exponent beta. At very low temperature the magnetization is exponentially close to one. With no field, nothing prefers up over down, and the two values are equally likely. A vanishingly small positive field picks the upper branch. The system then has less symmetry than its energy, which is called spontaneous symmetry breaking.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(a1),
                 FadeIn(a2),
                 Create(rect(a2)),
                 Create(zero),
                 cont(AnimationGroup(Create(up), Create(dn)), 3.0),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 FadeIn(a6),
                 ApplyMethod(dn.set_stroke, GREY_D),
                 still())

    def sc33_free(self):
        h = sec("The free energy landscape")
        a1 = R(r"g=\frac{N!}{N_+!\,N_-!}\ \ \Rightarrow\ \ \text{random mixing entropy}", 2.55, fs=28)
        a2 = R(r"\frac{S}{Nk}=-\frac{1+L}2\ln\frac{1+L}2-\frac{1-L}2\ln\frac{1-L}2", 1.45, fs=30)
        a3 = R(r"\frac{A(L)}{N}=-\tfrac12qJL^2-\mu BL-\frac{TS}{N}", 0.3, GLD, 34)
        a4 = R(r"\frac{\partial A}{\partial L}=0\ \Rightarrow\ \tanh^{-1}L=\frac{qJL+\mu B}{kT}", -0.85, GF, 30)
        a5 = R(r"\text{near }T_c:\ \ \frac{A}{NkT_c}\simeq\text{c}+\frac{T-T_c}{2T_c}L^2+\frac{L^4}{12}", -2.1, fs=30)
        t = T("minimum of A(L) is the equilibrium state", -3.1)
        ax = Ax(-6.3, -2.2, 5.4, 4.0, (-1, 1), (-0.8, -0.35), "L", "", xt=(-1, 1))

        def F(tt):
            def f(x):
                p = min(max((1 + x) / 2, 1e-9), 1 - 1e-9)
                return -0.5 * x * x + tt * (p * np.log(p) + (1 - p) * np.log(1 - p))
            return f

        def scaled(tt):
            f0 = F(tt)(0)
            g = lambda x: -0.66 + 2.2 * (F(tt)(x) - f0)
            m = max(x for x in np.linspace(0, 0.995, 2000) if g(x) <= -0.35)
            return ax.curve(g, (EC if tt > 1.01 else (GF if tt > 0.99 else BC)), a=-m, b=m)

        c1, c2, c3 = scaled(1.25), scaled(1.0), scaled(0.75)
        l1 = N("T = 1.25 Tc", (-5.0, 2.3), EC, 21, 2.2)
        l2 = N("T = Tc", (-3.4, 2.3), GF, 21, 1.6)
        l3 = N("T = 0.75 Tc", (-1.8, 2.3), BC, 21, 2.2)
        lab = N("free energy minus its value at L = 0, computed", (-3.6, -2.95), GREY_B, 20)
        self.nar("The same theory can be written as a free energy for each value of L. In mean field, the up spins are scattered at random over the lattice. The number of arrangements is then a binomial coefficient. Stirling's formula turns its logarithm into the entropy of mixing. The free energy is the mean field energy minus T times this entropy. The equilibrium state makes it smallest. Setting the derivative to zero gives back the tanh equation. So there are two routes to the same result. Plot the curve. Above T c it has a single minimum at zero. At T c the bottom becomes very flat. Below T c, zero turns into a maximum, and two equal minima appear. Near T c this is a quadratic term that changes sign, plus a positive quartic. That form is the seed of Landau theory, in a later lecture.",
                 FadeIn(h),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 still(),
                 [Create(ax.g), FadeIn(lab)],
                 [Create(c1), FadeIn(l1)],
                 [Create(c2), FadeIn(l2)],
                 [Create(c3), FadeIn(l3)],
                 [FadeIn(a5), FadeIn(t)],
                 still())

    def sc34_heat(self):
        h = sec("Energy, heat capacity and entropy")
        ax = Ax(-6.3, -2.2, 5.4, 4.0, (0, 1.6), (0, 1.8), r"T/T_c", r"C/Nk", xt=(0.5, 1, 1.5), yt=(0.5, 1, 1.5))

        def C(t):
            m = m_bw(t)
            if t < 0.05 or m == 0:
                return 0.0
            return m * m * (1 - m * m) / (t * t - t * (1 - m * m))

        c = ax.curve(C, GLD, a=0.05, b=0.999, n=400)
        c2 = Line(ax.pt(1, 0), ax.pt(1.6, 0), color=GLD, stroke_width=5)
        jump = DashedLine(ax.pt(1, 0), ax.pt(1, 1.5), color=BC)
        a1 = R(r"U_0=-\tfrac12qJN\,L_0^2", 2.5, fs=36)
        a2 = R(r"C_0=-qJN\,L_0\frac{dL_0}{dT}=\frac{Nk\,L_0^2}{\frac{(T/T_c)^2}{1-L_0^2}-\frac{T}{T_c}}", 1.3, fs=32)
        a3 = R(r"C_0(T_c^-)=\tfrac32Nk,\qquad C_0(T>T_c)=0", 0.0, GLD, 34)
        a4 = R(r"T\to0:\ \ C_0\simeq4Nk\left(\frac{T_c}{T}\right)^{2}e^{-2T_c/T}", -1.2, fs=30)
        a5 = R(r"S(T_c)=\int_0^{T_c}\frac{C_0}{T}\,dT=Nk\ln2", -2.4, GF, 34)
        self.nar("Thermodynamics now follows. The zero field energy is minus one half q J N times L squared. Differentiate with respect to temperature to get the heat capacity. Using the self consistency equation, the slope of L can be eliminated. Above T c, L is zero, so both energy and heat capacity vanish. Just below T c, L squared is three times the distance from T c. The energy then falls linearly, and the heat capacity equals three halves N k. So the heat capacity jumps at the transition. At low temperature it dies off exponentially, because flipping a spin costs a finite energy. Integrate C over T from zero to T c. The entropy comes out as N k log two, all configurations equally likely. That explains the flat zero above T c: the model has no order left at all. Real magnets keep some local order there, and that is a flaw of this approximation.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 Create(c2),
                 [cont(Create(c), 3.0)],
                 [FadeIn(a3), Create(jump)],
                 still(),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 still(),
                 still())

    def sc35_chi(self):
        h = sec("Susceptibility and the critical isotherm")
        ax = Ax(-6.3, -2.2, 5.4, 3.9, (0, 2), (0, 8), r"T/T_c", "", xt=(0.5, 1, 1.5))

        def chi(t):
            if t > 1:
                return 1 / (t - 1)
            m = m_bw(t)
            return (1 - m * m) / (t - (1 - m * m))

        c1 = ax.curve(chi, BC, a=0.2, b=0.937, n=300)
        c2 = ax.curve(chi, EC, a=1.125, b=2.0, n=300)
        yl = N("susceptibility, scaled units", (-3.6, -2.95), GREY_B, 20)
        a1 = R(r"\chi=\frac{\partial M}{\partial B}=\frac{N\mu^2}{k}\,\frac{1-L^2}{T-T_c(1-L^2)}", 2.45, fs=32)
        a2 = R(r"T>T_c,\ B\to0:\ \ \chi=\frac{N\mu^2}{k(T-T_c)}", 1.25, EC, 34)
        a3 = R(r"T\to T_c^-:\ \ \chi\simeq\frac{N\mu^2}{2k(T_c-T)}", 0.05, BC, 34)
        a4 = R(r"T=T_c:\ \ L=L+\frac{\mu B}{kT_c}-\frac{L^3}{3}", -1.15, fs=30)
        a5 = R(r"L\simeq\left(\frac{3\mu B}{kT_c}\right)^{1/3}", -2.25, GLD, 36)
        a6 = R(r"\beta=\tfrac12,\ \gamma=1,\ \delta=3", -3.25, GF, 34)
        self.nar("How strongly does a small field magnetize the system? Differentiate the self consistency equation with respect to B and solve for the slope. Above T c, set L to zero. The susceptibility is N mu squared over k times T minus T c. This is the Curie Weiss law. Compare it with a free paramagnet, where the temperature alone appears. Interaction shifts the divergence from zero temperature to T c. Below T c, insert the square root result for L. The susceptibility again diverges, with half the amplitude. So on both sides it grows like one over the distance from T c, with exponent gamma equal to one. Right at T c, expand the tanh to third order. The linear terms cancel, leaving L cubed proportional to the field. So L grows as the one third power of B, and the exponent delta is three.",
                 [FadeIn(h), Create(ax.g), FadeIn(yl)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 Create(c2),
                 still(),
                 ApplyMethod(c2.set_stroke, GLD),
                 [FadeIn(a3), Create(c1)],
                 still(),
                 still(),
                 FadeIn(a4),
                 still(),
                 [FadeIn(a5), FadeIn(a6)])

    def sc36_variational(self):
        h = sec("Why mean field: a variational principle")
        a1 = E(r"F_\rho=\sum_{\{\sigma\}}\rho\,H+kT\sum_{\{\sigma\}}\rho\ln\rho\qquad(\rho:\ \text{any trial probability})", (0, 2.45), 32, WHITE, 12)
        a2 = E(r"\text{with }\rho_{eq}=e^{-H/kT}/Q:\quad H=-kT\ln\rho_{eq}-kT\ln Q", (0, 1.35), 32, WHITE, 12)
        a3 = E(r"F_\rho=A+kT\sum\rho\ln\frac{\rho}{\rho_{eq}}", (0, 0.25), 36, GLD, 12)
        a4 = E(r"\ln y\le y-1\ \Rightarrow\ \sum\rho\ln\frac{\rho}{\rho_{eq}}\ge\sum(\rho-\rho_{eq})=0", (0, -0.85), 32, WHITE, 12)
        a5 = E(r"F_\rho\ge A", (0, -1.95), 44, GF, 12)
        t = N("mean field = the best trial distribution in which the spins are independent", (0, -3.0), GLD, 23, 11)
        self.nar("There is a cleaner way to see what mean field theory does. Take any probability distribution rho over the configurations. Define its trial free energy as average energy minus temperature times its entropy. Now compare with the true equilibrium distribution. Express the Hamiltonian through that distribution. The trial free energy splits into the true free energy plus a correction. The correction is k T times the average logarithm of rho over rho equilibrium. The logarithm of any y is at most y minus one. Applying this to the inverse ratio shows the correction is never negative. So every trial distribution gives an upper bound on the true free energy. We are free to choose a simple family and take its best member. Choosing independent spins gives exactly the Bragg Williams theory.",
                 FadeIn(h),
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 Create(rect(a3)),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 Create(rect(a5, GF)),
                 FadeIn(t))

    def sc37_exact(self):
        h = sec("When is mean field exact?")
        pts = [P2(-3.8 + 2.1 * np.cos(a), 0.2 + 2.1 * np.sin(a)) for a in np.linspace(0, TAU, 11, endpoint=False)]
        links = VGroup(*[Line(pts[i], pts[j], color=GREY_D, stroke_width=1.5) for i in range(11) for j in range(i + 1, 11)])
        dots = VGroup(*[Dot(p, radius=0.14, color=GLD if i % 4 else EC) for i, p in enumerate(pts)])
        dots.set_z_index(1)
        lab = N("every spin coupled to every other", (-3.8, -2.6), GREY_B, 20)
        a1 = R(r"H=-\frac{J_0}{2N}\Big(\sum_i\sigma_i\Big)^{2}", 2.45, fs=34)
        a2 = R(r"\text{field on one spin}=J_0\times(\text{average of all others})", 1.45, fs=28)
        a3 = R(r"Q=\sum_{L}\binom{N}{N(1+L)/2}e^{-H(L)/kT}", 0.35, fs=32)
        a4 = R(r"\ln Q=\text{largest term}+O(\ln N)", -0.75, GLD, 34)
        a5 = R(r"e^{a^2/2}=\int\frac{dy}{\sqrt{2\pi}}\,e^{-y^2/2+ay}", -1.85, GF, 32)
        a6 = T("Gaussian identity: turns a squared sum into independent spins in a shared random field", -2.95, GREY_B, 20)
        self.nar("The neglected fluctuations are small when each spin has very many neighbours. Imagine every spin coupled to every other, with strength J zero over N. The field on any one spin is then an average over almost the whole system. An average of so many terms barely fluctuates. So mean field theory becomes exact. We can also see it from the partition function. The energy depends only on L, so group configurations by their L. The sum has about N terms, each exponentially large in N. The logarithm is therefore given by the largest term alone, which is our free energy minimum. A useful trick handles such squared sums. A Gaussian integral over an auxiliary variable y replaces the square by a linear term. Then every spin sits independently in the shared field y, and the spin sum factorizes.",
                 [FadeIn(h), FadeIn(dots)],
                 [Create(links), FadeIn(a1), FadeIn(lab)],
                 FadeIn(a2),
                 still(),
                 still(),
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 [FadeIn(a6)],
                 still())

    def sc38_mixing(self):
        h = sec("Random mixing and phase separation")
        a1 = R(r"N_{++}=\tfrac12qN\left(\tfrac{1+L}2\right)^2\ \Rightarrow\ \frac{N_{++}N_{--}}{N_{+-}^2}=\frac14", 2.45, fs=28)
        a2 = R(r"\begin{gathered}\text{lattice gas, density }n:\\ \frac{A}{N_s}=-\frac{q\varepsilon_0}2n^2+kT\,[n\ln n+(1-n)\ln(1-n)]\end{gathered}", 1.25, fs=30)
        a3 = R(r"\text{uniform state unstable where }\ \frac{\partial^2A}{\partial n^2}<0", 0.15, fs=30)
        a4 = R(r"-q\varepsilon_0+\frac{kT}{n(1-n)}<0", -0.9, GLD, 34)
        a5 = R(r"kT_c=\frac{q\varepsilon_0}{4}=qJ", -2.05, GF, 38)
        t = T("below Tc: two coexisting densities, joined by a common tangent", -3.05, WHITE)
        ax = Ax(-6.3, -2.0, 5.4, 3.8, (0, 1), (-0.55, 0.25), "n", "", xt=(0.5, 1))

        def A(tt):
            def f(n):
                n = min(max(n, 1e-6), 1 - 1e-6)
                return -0.5 * n * n + 0.5 * n + (tt / 4) * (n * np.log(n) + (1 - n) * np.log(1 - n))
            return f

        c1 = ax.curve(A(1.4), EC, a=0.002, b=0.998)
        c2 = ax.curve(A(0.6), BC, a=0.002, b=0.998)
        n1 = brentq(lambda n: -n + 0.5 + 0.15 * np.log(n / (1 - n)), 0.001, 0.4)
        tan = DashedLine(ax.pt(n1, A(0.6)(n1)), ax.pt(1 - n1, A(0.6)(1 - n1)), color=GLD, stroke_width=4)
        dd = VGroup(ax.dot(n1, A(0.6)(n1)), ax.dot(1 - n1, A(0.6)(1 - n1)))
        l1 = N("T above Tc", (-3.6, -2.6), EC, 20, 3)
        l2 = N("T below Tc (linear term removed)", (-3.6, 2.35), BC, 20)
        self.nar("Mean field has an equivalent name in mixtures, random mixing. It assumes the atoms are distributed blindly over the sites. The number of like pairs is then just the product of the fractions. That gives a fixed ratio of one quarter between pair counts, at every temperature. Apply it to the lattice gas at fixed density n per site. The free energy is the pair attraction plus the entropy of placing the atoms. A uniform state is stable only if this curve bends upward. Otherwise, splitting into a dense and a dilute part lowers the free energy. The second derivative has an attraction term and an entropy term. It first turns negative at half filling, when k T equals q epsilon zero over four. With epsilon zero equal to four J, this is exactly the magnetic T c. Below it, a common tangent picks the two coexisting densities, liquid and vapour. A linear term in the free energy only tilts the graph, and does not affect this construction.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 [Create(ax.g), Create(c1), FadeIn(l1), FadeIn(a3)],
                 [Create(c2), FadeIn(l2)],
                 FadeIn(a4),
                 FadeIn(a5),
                 Create(rect(a5, GF)),
                 [Create(tan), FadeIn(dd), FadeIn(t)],
                 still(),
                 still())

    def sc40_bethe(self):
        h = sec("A better step: the Bethe approximation")
        c = P2(-3.8, 0.0)
        ctr = Dot(c, radius=0.24, color=GLD)
        nb = [c + P2(1.6, 0), c + P2(0, 1.6), c + P2(-1.6, 0), c + P2(0, -1.6)]
        bonds = VGroup(*[Line(c, p, color=WHITE, stroke_width=4) for p in nb])
        nd = VGroup(*[Dot(p, radius=0.2, color=EC) for p in nb])
        fields = VGroup(*[arr(p + (p - c) * 0.75, p + (p - c) * 0.22, GF, 5) for p in nb])
        l0 = N("central spin", (-2.75, -0.45), GLD, 20, 1.8)
        lf = N("effective field H' on each neighbour", (-3.8, -2.95), GF, 20)
        a1 = R(r"H_{q+1}=-\mu H\sigma_0-\mu(H+H')\sum_{j=1}^q\sigma_j-J\sum_{j=1}^q\sigma_0\sigma_j", 2.5, fs=28)
        a2 = R(r"h=\frac{\mu H}{kT},\quad x=\frac{\mu H'}{kT},\quad K=\frac{J}{kT}", 1.45, fs=30)
        a3 = R(r"Q_\pm=e^{\pm h}\,[2\cosh(h+x\pm K)]^q", 0.4, GLD, 34)
        a4 = R(r"\langle\sigma_0\rangle=\frac{Q_+-Q_-}{Q_++Q_-}", -0.7, fs=32)
        a5 = R(r"\text{self-consistency: }\ \langle\sigma_0\rangle=\langle\sigma_j\rangle", -1.8, GF, 32)
        a6 = R(r"e^{2x}=\left[\frac{\cosh(h+x+K)}{\cosh(h+x-K)}\right]^{q-1}", -2.9, GLD, 32)
        self.nar("Mean field ignores that a spin influences its own neighbours. Bethe's method does better by treating a small cluster exactly. Take one central spin and its q neighbours. Keep the interactions between the centre and each neighbour exactly. The rest of the lattice acts on the neighbours only through an extra field, H prime. Write all fields and the coupling in units of k T. For a fixed central spin the neighbours are independent. So each neighbour sum gives a hyperbolic cosine, and we get one term for each central value. The average central spin is their difference over their sum. The average of a neighbour follows by differentiating with respect to its field. In a uniform lattice the centre is no different from its neighbours. Setting the two averages equal gives one equation for the unknown field x.",
                 [FadeIn(h), FadeIn(ctr), FadeIn(nd)],
                 still(),
                 [Create(bonds), FadeIn(l0)],
                 FadeIn(a1),
                 [Create(fields), FadeIn(lf)],
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 [FadeIn(a6), Create(rect(a6))])

    def sc41_btc(self):
        h = sec("Bethe: transition temperature")
        ax = Ax(-6.3, -2.2, 5.6, 4.0, (0, 4.6), (0, 1.1), r"kT/J", r"L_0", xt=(1, 2, 3, 4), yt=(0.5, 1))
        bw = ax.curve(lambda T_: m_bw(T_ / 4) if T_ > 0.1 else 1.0, EC, a=0.01, b=4.0, n=400)
        be = ax.curve(lambda T_: m_bethe(T_) if T_ > 0.3 else 1.0, GF, a=0.05, b=2.884, n=400)

        def ons(T_):
            s = np.sinh(2 / max(T_, 0.1))
            return (1 - s ** -4) ** 0.125 if s > 1 else 0.0

        on = ax.curve(ons, GLD, a=0.05, b=2.2692, n=500)
        l1 = N("mean field", (-1.6, 0.9), EC, 20, 2)
        l2 = N("Bethe", (-2.5, -0.9), GF, 20, 1.6)
        l3 = N("exact", (-4.1, -0.9), GLD, 20, 1.4)
        a1 = R(r"h=0:\ \ x=\frac{q-1}{2}\ln\frac{\cosh(x+K)}{\cosh(x-K)}", 2.45, fs=30)
        a2 = R(r"x\simeq(q-1)\tanh K\;x-\ldots", 1.4, fs=32)
        a3 = R(r"(q-1)\tanh K_c=1", 0.4, GLD, 36)
        a4 = R(r"kT_c=\frac{2J}{\ln\frac{q}{q-2}}", -0.75, GLD, 38)
        a5 = R(r"q=4:\ \ T_c=2.885,\ \ \text{mean field }4,\ \ \text{exact }2.269", -1.95, fs=28)
        a6 = R(r"q=2:\ T_c=0\qquad q\to\infty:\ T_c\to qJ/k", -2.9, GF, 30)
        self.nar("Set the applied field to zero. The extra field x equal to zero is always a solution. A nonzero one needs the right side to start steeper than x itself. Its initial slope is q minus one times tanh K. So the transition is where that slope equals one. Solving for the temperature gives two J over k, divided by the log of q over q minus two. For a square lattice this is two point eight eight five J over k. Mean field said four, and the exact value is two point two seven. So Bethe is much closer. The plot compares the three magnetization curves. Near T c Bethe still gives a square root, so beta is still one half. Better cluster methods improve the numbers but not these exponents. For a chain, q is two, and the transition temperature drops to zero. For very many neighbours it returns to the mean field value.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 [Create(bw), FadeIn(l1)],
                 still(),
                 [Create(be), FadeIn(l2), Create(on), FadeIn(l3)],
                 ApplyMethod(be.set_stroke, GF, 7),
                 still(),
                 FadeIn(a6),
                 still())

    def sc42_short(self):
        h = sec("Bethe: short range order survives")
        ax = Ax(-6.3, -2.2, 5.4, 3.9, (0, 7), (0, 2.4), r"kT/J", r"C/Nk", xt=(2, 4, 6), yt=(1, 2))

        def U(T_):
            K = 1 / T_
            x = bethe_x(K)
            return -2 * (np.cosh(2 * x) - np.exp(-2 * K)) / (np.cosh(2 * x) + np.exp(-2 * K))

        Tc = 2 / np.log(2)
        C = lambda T_: (U(T_ + 1e-4) - U(T_ - 1e-4)) / 2e-4
        below = ax.curve(C, GF, a=0.3, b=Tc - 3e-4, n=300)
        above = ax.curve(C, GF, a=Tc + 3e-4, b=7, n=200)

        def Cb(T_):
            t = T_ / 4
            m = m_bw(t)
            if m == 0 or t < 0.05:
                return 0.0
            return m * m * (1 - m * m) / (t * t - t * (1 - m * m))

        bw = ax.curve(Cb, EC, a=0.3, b=3.995, n=300)
        l1 = N("Bethe, q = 4", (-3.9, 2.0), GF, 20, 2.4)
        l2 = N("mean field", (-2.0, -0.5), EC, 20, 2.2)
        a1 = R(r"\frac{N_{++}N_{--}}{N_{+-}^2}=\frac14\,e^{4J/kT}", 2.45, GLD, 36)
        a2 = R(r"\text{law of mass action: }\ (++)+(--)\rightleftharpoons2\,(+-)", 1.35, fs=30)
        a3 = R(r"T>T_c:\ \ U_0=-\tfrac12qJN\tanh K", 0.3, fs=32)
        a4 = R(r"\frac{C_0}{Nk}=\tfrac12q\,K^2\,\mathrm{sech}^2K", -0.7, fs=32)
        a5 = R(r"q=4:\ \ C/Nk:\ \ 2.13\ \text{just below},\ 0.21\ \text{just above}", -1.8, GF, 28)
        a6 = T("a tail of heat capacity above Tc, fading as one over T squared", -2.8, WHITE)
        self.nar("Bethe's method also keeps something mean field loses. Count neighbouring pairs within the cluster. The ratio of like pairs to unlike pairs now contains a Boltzmann factor, e to the four J over k T. It reads like the law of mass action for a reaction. Two like pairs turn into two unlike pairs, at an energy cost of four J. So neighbours remain correlated even when there is no long range order. This is called short range order. Above T c the energy is therefore not zero. It is minus one half q J N times tanh K. The heat capacity has a tail above the transition, falling off as one over T squared. It still jumps at T c, from about two point one down to about zero point two for a square lattice. That is a more realistic shape, though the exact answer is different again.",
                 [FadeIn(h), Create(ax.g)],
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 Create(rect(a1)),
                 still(),
                 still(),
                 [FadeIn(a3), Create(above), FadeIn(l1)],
                 [FadeIn(a4), FadeIn(a6)],
                 [Create(below), FadeIn(a5)],
                 [Create(bw), FadeIn(l2)])

    def sc43_bresp(self):
        h = sec("Bethe: response to a small field")
        a1 = R(r"x=\frac{q-1}{2}\ln\frac{\cosh(x+h+K)}{\cosh(x+h-K)}", 2.45, fs=32)
        a2 = R(r"T>T_c,\ h\ \text{small}:\quad x\simeq(q-1)\tanh K\,(x+h)", 1.3, fs=30)
        a3 = R(r"x\simeq\frac{(q-1)\tanh K}{1-(q-1)\tanh K}\,h", 0.0, GLD, 36)
        a4 = R(r"\text{denominator}\to0\ \text{at}\ T_c:\ \ \chi\propto\frac{1}{T-T_c}", -1.35, GF, 32)
        a5 = R(r"\text{then }\langle\sigma_0\rangle\ \text{follows from}\ Q_\pm\ \text{to first order}", -2.35, fs=28)
        a6 = T("below Tc: linearise about the nonzero solution x, not about zero", -3.15, GREY_B, 20)
        ax = Ax(-6.3, -2.0, 5.4, 3.8, (-1.6, 1.6), (-1.6, 1.6), "x", "")
        f = lambda K, h: (lambda x: 1.5 * np.log(np.cosh(x + h + K) / np.cosh(x + h - K)))
        diag = ax.curve(lambda x: x, WHITE, sw=3)
        c0 = ax.curve(f(0.25, 0), EC)
        c1 = ax.curve(f(0.25, 0.25), GF)
        xa = brentq(lambda x: x - f(0.25, 0.25)(x), 0, 1.5)
        d0 = ax.dot(0, 0, EC, 0.1)
        d1 = ax.dot(xa, xa, GF, 0.1)
        lab = N("square lattice, K = 0.25; a small field h shifts the curve", (-3.6, -2.7), GREY_B, 20)
        self.nar("The same equation gives the response to a field. Above T c, with no field, the solution is x equal to zero. Switch on a small h. Expand the right side to first order. Its slope with respect to x plus h is q minus one times tanh K. Solve this linear equation for x. Close to the transition, a small external field produces a much larger internal one. In the picture, the field shifts the curve, and the crossing moves a long way when the slope is near one. The denominator vanishes at exactly the Bethe transition. So the susceptibility diverges as one over T minus T c, again with gamma equal to one. To finish, insert x into the two cluster terms and keep first order in h. Below T c, expand about the nonzero solution instead.",
                 [FadeIn(h), FadeIn(a1)],
                 [Create(ax.g), Create(diag), Create(c0), FadeIn(d0), FadeIn(lab)],
                 [Create(c1)],
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 Create(rect(a3)),
                 [FadeIn(d1)],
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 FadeIn(a6))

    def sc50_tm(self):
        h = sec("One dimension, exactly: the transfer matrix")
        c = P2(-3.9, 0.0)
        ring = Circle(radius=1.9, color=GREY_D, stroke_width=3).move_to(c)
        spins = VGroup()
        sg = [1, 1, -1, 1, -1, -1, 1, 1, 1, -1, 1, -1]
        for i, s in enumerate(sg):
            a = PI / 2 - TAU * i / 12
            p = c + 1.9 * P2(np.cos(a), np.sin(a))
            spins.add(Arrow(p - UP * 0.28 * s, p + UP * 0.28 * s, buff=0, color=GLD if s > 0 else EC, stroke_width=6))
        lab = N("ring: spin N+1 is spin 1", (-3.9, -2.8), GREY_B, 20)
        a1 = R(r"-\frac H{kT}=\sum_{i=1}^N\left[K\sigma_i\sigma_{i+1}+\tfrac h2(\sigma_i+\sigma_{i+1})\right]", 2.45, fs=30)
        a2 = R(r"\langle\sigma|P|\sigma'\rangle=e^{K\sigma\sigma'+\frac h2(\sigma+\sigma')}", 1.35, fs=30)
        a3 = R(r"P=\begin{pmatrix}e^{K+h}&e^{-K}\\e^{-K}&e^{K-h}\end{pmatrix}", -0.05, GLD, 36)
        a4 = R(r"Q_N=\sum_{\{\sigma\}}P_{\sigma_1\sigma_2}P_{\sigma_2\sigma_3}\cdots P_{\sigma_N\sigma_1}", -1.45, fs=30)
        a5 = R(r"Q_N=\mathrm{Tr}\,P^N=\lambda_1^N+\lambda_2^N", -2.6, GF, 36)
        t = T("K = J/kT, h = mu B/kT; end effects do not matter for large N", -3.5, GREY_B, 20)
        self.nar("In one dimension the Ising model can be solved exactly. Join the two ends of the chain into a ring, so every spin looks the same. Split the field term equally between the two bonds that touch each spin. Then the Boltzmann weight is a product of one factor per bond. Each factor depends only on the two spins of that bond. Collect its four possible values into a two by two matrix P. Rows label the left spin and columns the right spin. The partition function is a sum over all spins of this chain of matrix elements. Summing over an inner spin is exactly matrix multiplication. The final sum over the first spin takes the trace of P to the N. The trace of a power is the sum of the powers of the eigenvalues. So a sum of two to the N terms reduces to finding two numbers. Nothing here needed exactly two states: with more states per site, P is just a larger matrix, and its largest eigenvalue still gives the free energy.",
                 [FadeIn(h), Create(ring), FadeIn(spins)],
                 [FadeIn(lab), FadeIn(t)],
                 FadeIn(a1),
                 still(),
                 ApplyMethod(ring.set_color, GF),
                 [FadeIn(a2), FadeIn(a3)],
                 still(),
                 FadeIn(a4),
                 still(),
                 still(),
                 FadeIn(a5),
                 [Create(rect(a5, GF))],
                 still())

    def sc51_eig(self):
        h = sec("The largest eigenvalue decides")
        a1 = R(r"\lambda^2-2e^K\cosh h\,\lambda+2\sinh 2K=0", 2.45, fs=32)
        a2 = R(r"\lambda_{1,2}=e^K\cosh h\pm\sqrt{e^{-2K}+e^{2K}\sinh^2h}", 1.35, fs=32)
        a3 = R(r"Q_N=\lambda_1^N\left[1+(\lambda_2/\lambda_1)^N\right]\to\lambda_1^N", 0.2, fs=32)
        a4 = R(r"A=-NkT\ln\lambda_1", -0.85, GLD, 38)
        a5 = R(r"A=-NJ-NkT\ln\left[\cosh h+\sqrt{\sinh^2h+e^{-4K}}\right]", -2.0, GF, 30)
        a6 = R(r"h=0:\ \ \lambda_1=2\cosh K,\ \ \lambda_2=2\sinh K", -3.1, fs=30)
        ax = Ax(-6.3, -2.2, 5.2, 4.0, (0, 2), (0, 8), "K", "", xt=(1, 2), yt=(2, 4, 6))
        c1 = ax.curve(lambda K: 2 * np.cosh(K), GLD)
        c2 = ax.curve(lambda K: 2 * np.sinh(K), EC)
        l1 = N("larger eigenvalue", (-4.3, 0.2), GLD, 20, 3)
        l2 = N("smaller eigenvalue", (-2.3, -1.7), EC, 20, 3)
        lab = N("zero field", (-3.6, -2.9), GREY_B, 20)
        self.nar("The eigenvalues solve the characteristic equation of the matrix. It is a quadratic, with these two roots. Both are real, and the first is always larger. In a long chain the ratio of the second to the first, raised to the N, is negligible. So only the largest eigenvalue matters. The free energy is minus N k T times its logarithm. Pulling out a factor e to the K gives a neat closed form. At zero field the eigenvalues are two cosh K and two sinh K. They approach each other as the temperature falls and K grows. That near equality will be responsible for long correlations. The same method works for spins with more orientations. The matrix simply becomes larger, and its symmetry helps to diagonalize it.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 [FadeIn(a6), Create(ax.g), Create(c1), Create(c2), FadeIn(l1), FadeIn(l2), FadeIn(lab)],
                 still(),
                 still(),
                 still(),
                 still())

    def sc52_mag(self):
        h = sec("Magnetization of the chain")
        ax = Ax(-6.3, -2.2, 5.4, 4.0, (-3, 3), (-1.15, 1.15), "h", r"M/N\mu", xt=(-2, 2), yt=(-1, 1))

        def M(K):
            return lambda hh: np.sinh(hh) / np.sqrt(np.sinh(hh) ** 2 + np.exp(-4 * K))

        c0, c1, c2 = ax.curve(M(0), EC), ax.curve(M(0.5), GF), ax.curve(M(1.5), BC, n=600)
        l0 = N("K = 0", (-1.6, -0.3), EC, 20, 1.4)
        l1 = N("K = 0.5", (-4.9, 1.2), GF, 20, 1.6)
        l2 = N("K = 1.5", (-5.6, 0.55), BC, 20, 1.6)
        a1 = R(r"M=-\left(\frac{\partial A}{\partial B}\right)_T=\frac{N\mu\sinh h}{\sqrt{\sinh^2h+e^{-4K}}}", 2.3, GLD, 32)
        a2 = R(r"J=0:\ \ M=N\mu\tanh h\quad(\text{paramagnet})", 1.0, EC, 30)
        a3 = R(r"h\to0:\ \ M\to0\ \ \text{for every finite }K", -0.1, fs=32)
        a4 = R(r"\chi_0=\frac{N\mu^2}{kT}\,e^{2J/kT}", -1.35, GF, 38)
        a5 = R(r"\text{no spontaneous magnetization at any }T>0", -2.6, BC, 30)
        self.nar("Differentiate the free energy with respect to the field. With no interaction we recover the paramagnet, a hyperbolic tangent. With positive coupling the curve rises more steeply and saturates sooner. Neighbours help each other to line up. Yet every curve passes through the origin. Remove the field, and the magnetization vanishes at any temperature above zero. So the chain has no ferromagnetic phase. The slope at the origin is the susceptibility. It equals the paramagnetic value times e to the two J over k T. It grows without bound as the temperature goes to zero. In a sense the transition sits exactly at zero temperature. Because the growth is exponential, it is not a power law of the usual kind.",
                 [FadeIn(h), Create(ax.g), FadeIn(a1)],
                 [Create(c0), FadeIn(l0), FadeIn(a2)],
                 [Create(c1), Create(c2), FadeIn(l1), FadeIn(l2)],
                 still(),
                 still(),
                 FadeIn(a3),
                 [FadeIn(a5)],
                 still(),
                 FadeIn(a4),
                 Create(rect(a4, GF)),
                 still(),
                 still())

    def sc53_heat(self):
        h = sec("Energy and heat capacity of the chain")
        ax = Ax(-6.3, -2.2, 5.4, 3.8, (0, 4), (0, 0.6), r"kT/J", r"C/Nk", xt=(1, 2, 3, 4), yt=(0.2, 0.4))
        c = ax.curve(lambda t: (1 / t) ** 2 / np.cosh(1 / t) ** 2, GLD, a=0.05, b=4, n=300)
        d = ax.dot(0.8336, 0.4392, GF, 0.1)
        a1 = R(r"U_0=-NJ\tanh K", 2.3, fs=38)
        a2 = R(r"C_0=Nk\,K^2\,\mathrm{sech}^2K", 1.1, GLD, 38)
        a3 = R(r"\text{peak }0.44\,Nk\ \text{near}\ kT\approx0.83\,J", -0.2, GF, 32)
        a4 = R(r"\text{smooth everywhere: no singularity for }T>0", -1.4, fs=30)
        a5 = R(r"\text{Bethe with }q=2\ \text{gives exactly these formulas}", -2.5, EC, 30)
        self.nar("The energy at zero field is minus N J times tanh K. It is what we get if each bond acts as an independent two state system. Its temperature derivative is the heat capacity. It has a broad rounded peak, where thermal energy is comparable to J. It goes to zero both when very cold and when very hot. There is no jump and no divergence, so no phase transition. Notice that these are the Bethe expressions with two neighbours. For a chain, Bethe's cluster method is exact, because there are no closed loops. Mean field, in contrast, predicts a transition here at two J over k, which is completely wrong. Fluctuations matter most when the number of neighbours is small.",
                 [FadeIn(h), Create(ax.g), FadeIn(a1)],
                 still(),
                 FadeIn(a2),
                 [cont(Create(c), 3.0), FadeIn(d), FadeIn(a3)],
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 still(),
                 still(),
                 still())

    def sc54_corr(self):
        h = sec("Correlations and the correlation length")
        a1 = R(r"\text{open chain, bonds }K_i:\ \ Q_N=2^N\prod_{i=1}^{N-1}\cosh K_i", 2.45, fs=30)
        a2 = R(r"\langle\sigma_k\sigma_{k+1}\rangle=\frac{\partial\ln Q_N}{\partial K_k}=\tanh K_k", 1.3, fs=32)
        a3 = R(r"\sigma_k\sigma_{k+r}=(\sigma_k\sigma_{k+1})(\sigma_{k+1}\sigma_{k+2})\cdots", 0.2, fs=30)
        a4 = R(r"g(r)=\tanh^rK=e^{-r/\xi}", -0.85, GLD, 38)
        a5 = R(r"\xi=\frac{1}{\ln\coth K}\ \xrightarrow{K\gg1}\ \tfrac12e^{2K}", -2.0, GF, 34)
        a6 = R(r"\text{general: }\ \xi^{-1}=\ln(\lambda_1/\lambda_2)", -3.1, fs=32)
        ax = Ax(-6.3, -1.9, 5.4, 3.7, (0, 12), (0, 1.05), "r", r"g(r)", xt=(4, 8, 12), yt=(0.5, 1))
        sets = VGroup()
        for K, col in [(0.5, EC), (1.0, GF), (2.0, BC)]:
            sets.add(VGroup(*[ax.dot(r, np.tanh(K) ** r, col, 0.07) for r in range(13)]))
        lab = N("K = 0.5 (blue), 1 (green), 2 (red); distance in lattice spacings", (-3.6, -2.7), GREY_B, 20)
        self.nar("How far does one spin influence another? Take an open chain and let each bond have its own coupling. Summing the last spin gives two cosh of its bond, whatever its neighbour is. Repeating this gives a simple product. The derivative of log Q with respect to one coupling gives the average of that pair. It is tanh of the coupling. For distant spins, insert every intermediate spin twice, using sigma squared equals one. The product is then differentiated bond by bond. So the correlation is tanh K raised to the distance. It decays exponentially, over a length called the correlation length xi. Here are three temperatures. The colder the chain, the slower the decay. At low temperature the length grows like e to the two K. In terms of eigenvalues, xi is the inverse of the log of their ratio. That form holds for any transfer matrix, with the two largest eigenvalues.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 Create(rect(a4)),
                 [Create(ax.g), FadeIn(sets[0]), FadeIn(lab)],
                 [FadeIn(sets[1]), FadeIn(sets[2])],
                 FadeIn(a5),
                 FadeIn(a6),
                 still())

    def sc55_scaling(self):
        h = sec("Scaling near zero temperature")
        a1 = R(r"t=e^{-2J/kT}\to0,\qquad h=\mu B/kT\to0", 2.45, fs=32)
        a2 = R(r"\frac{A+NJ}{NkT}\simeq-\sqrt{t^2+h^2}", 1.3, GLD, 36)
        a3 = R(r"=-t\,\sqrt{1+(h/t)^2}", 0.3, GLD, 36)
        a4 = R(r"m=\frac{M}{N\mu}\simeq\frac{h/t}{\sqrt{1+(h/t)^2}}", -0.9, GF, 34)
        a5 = R(r"\xi\simeq\frac1{2t}\quad(h=0)", -2.0, fs=34)
        a6 = R(r"\text{one combination, }h/t,\ \text{controls the response}", -3.05, fs=28)
        ax = Ax(-6.3, -2.0, 5.4, 3.8, (-5, 5), (-1.15, 1.15), r"h/t", "m", yt=(-1, 1))
        master = ax.curve(lambda u: u / np.sqrt(1 + u * u), WHITE, sw=3)
        pts = VGroup()
        for K, col in [(1.5, EC), (2.0, GF), (3.0, BC)]:
            tt = np.exp(-2 * K)
            for u in np.linspace(-4.5, 4.5, 10) + (K - 2) * 0.25:
                hh = u * tt
                pts.add(ax.dot(u, np.sinh(hh) / np.sqrt(np.sinh(hh) ** 2 + tt ** 2), col, 0.065))
        lab = N("exact values at K = 1.5, 2, 3 fall on one curve", (-3.6, -2.7), GREY_B, 20)
        self.nar("Near zero temperature the chain behaves like a critical system. The usual distance T minus T c is useless, since T c is zero. Choose instead t equal to e to the minus two J over k T. For small t and small h, the singular part of the free energy takes a very simple form. Factor out t. The free energy is a power of t times a function of h over t alone. This is called scaling form. So the magnetization depends on field and temperature only through that ratio. Here are exact results at three temperatures, plotted against h over t. They all fall on a single curve. The correlation length grows as one over two t. The same structure reappears at real transitions, with different powers.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 Create(rect(a3)),
                 still(),
                 [FadeIn(a4), Create(ax.g), Create(master)],
                 [FadeIn(pts), FadeIn(lab)],
                 FadeIn(a6),
                 FadeIn(a5),
                 still())

    def sc56_walls(self):
        h = sec("Why a chain cannot stay ordered")

        def row(y, sg):
            return VGroup(*[Arrow(P2(-6.4 + 0.5 * i, y - 0.28 * s), P2(-6.4 + 0.5 * i, y + 0.28 * s), buff=0, color=GLD if s > 0 else EC, stroke_width=5) for i, s in enumerate(sg)])

        r1 = row(1.8, [1] * 13)
        r2 = row(0.3, [1] * 6 + [-1] * 7)
        wall = DashedLine(P2(-3.65, -0.2), P2(-3.65, 0.8), color=BC, stroke_width=4)
        r3 = row(-1.6, [1] * 4 + [-1] * 5 + [1] * 4)
        br = Line(P2(-4.4, -2.1), P2(-2.4, -2.1), color=GF, stroke_width=4)
        rl = N("block of R reversed spins", (-3.4, -2.55), GF, 20)
        a1 = R(r"\text{one domain wall costs }\Delta E=2J", 2.45, fs=32)
        a2 = R(r"\text{about }N\ \text{positions:}\ \ \Delta S=k\ln N", 1.4, fs=32)
        a3 = R(r"\Delta A=2J-kT\ln N<0\ \ \text{for large }N", 0.3, GLD, 34)
        a4 = R(r"\text{long range }J(r)\sim J\,r^{-\alpha}:", -0.8, fs=30)
        a5 = R(r"\Delta E(R)=2\sum_{i\in\text{block}}\sum_{j\notin\text{block}}J(|i-j|)", -1.75, GF, 28)
        a6 = R(r"\text{order possible if }1<\alpha<2\ \ (\alpha=2\ \text{is marginal})", -2.85, BC, 28)
        self.nar("There is a simple reason why the chain cannot order. Start with all spins up. Now flip every spin to the right of one point. Only a single bond becomes unhappy, so this domain wall costs just two J. But the wall can be placed at any of about N bonds. Its entropy is k log N. In a long chain the entropy term beats the fixed energy, at any temperature above zero. So walls appear and break the order into domains. Long range couplings change this. If the coupling falls off as a power of distance, reversing a block of R spins costs more than two bonds. Every pair with one spin inside and one outside contributes. When that cost grows as a power of R, it can beat the logarithm of entropy. Order is then possible for exponents between one and two, and impossible above two. The case of exactly two is delicate, and needs far finer arguments.",
                 [FadeIn(h)],
                 FadeIn(r1),
                 FadeIn(r2),
                 [Create(wall), FadeIn(a1)],
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 Create(rect(a3)),
                 FadeIn(a4),
                 [FadeIn(r3), Create(br), FadeIn(rl)],
                 FadeIn(a5),
                 still(),
                 FadeIn(a6),
                 still())

    def sc60_peierls(self):
        h = sec("Two dimensions: walls become expensive")
        n = 14
        S = np.ones((n, n))
        cells = [(3, j) for j in range(4, 9)] + [(4, j) for j in range(3, 10)] + [(5, j) for j in range(3, 11)] + [(6, j) for j in range(4, 11)] + [(7, j) for j in range(4, 9)] + [(8, j) for j in range(5, 8)]
        for c in cells:
            S[c] = -1
        im = spin_grid(S, (-3.8, 0.1), 4.6)
        s = 4.6 / n
        x0, y0 = -3.8 - 2.3, 0.1 + 2.3
        edges = VGroup()
        cs = set(cells)
        for i, j in cells:
            for (di, dj, a, b) in [(-1, 0, (j, i), (j + 1, i)), (1, 0, (j, i + 1), (j + 1, i + 1)), (0, -1, (j, i), (j, i + 1)), (0, 1, (j + 1, i), (j + 1, i + 1))]:
                if (i + di, j + dj) not in cs:
                    edges.add(Line(P2(x0 + a[0] * s, y0 - a[1] * s), P2(x0 + b[0] * s, y0 - b[1] * s), color=BC, stroke_width=6))
        a1 = R(r"\text{island with boundary length }\ell:\ \ \Delta E=2J\,\ell", 2.45, fs=30)
        a2 = R(r"\text{number of boundary shapes}\lesssim3^{\ell}", 1.35, fs=30)
        a3 = R(r"\Delta A\gtrsim(2J-kT\ln3)\,\ell", 0.2, GLD, 36)
        a4 = R(r"\text{large islands are rare if }\ kT<\frac{2J}{\ln3}\approx1.82\,J", -1.05, GF, 30)
        a5 = R(r"\Rightarrow\ \text{order survives at low }T", -2.15, fs=32)
        a6 = T("Peierls' argument (1936): a rough estimate, not the exact Tc", -3.0)
        self.nar("In two dimensions the argument turns around. Start with all spins up, and reverse an island. The unhappy bonds now lie along its whole boundary. So the energy cost grows with the boundary length l. The entropy also grows with length. A boundary drawn on the grid has at most about three choices at each step. So the free energy of a long boundary is at least roughly l times a bracket. At low temperature the bracket is positive. Large islands are then exponentially rare, and the up majority is stable. This reasoning is due to Peierls. It proves that a two dimensional Ising model orders at some finite temperature, unlike the chain.",
                 [FadeIn(h), FadeIn(im)],
                 Create(edges),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(a4)],
                 still(),
                 FadeIn(a5),
                 FadeIn(a6),
                 Create(rect(a5, GF)))

    def sc61_high(self):
        h = sec("High temperature expansion")

        def lattice(c):
            g = VGroup()
            for i in range(5):
                for j in range(6):
                    g.add(Dot(P2(c[0] + 0.55 * j, c[1] + 0.55 * i), radius=0.04, color=GREY_B))
            return g

        o = (-6.2, -1.2)
        lat = lattice(o)

        def bond(a, b, col):
            return Line(P2(o[0] + 0.55 * a[0], o[1] + 0.55 * a[1]), P2(o[0] + 0.55 * b[0], o[1] + 0.55 * b[1]), color=col, stroke_width=6)

        openg = VGroup(bond((0, 0), (1, 0), BC), bond((1, 0), (1, 1), BC), bond((1, 1), (2, 1), BC))
        sq = VGroup(bond((0, 2), (1, 2), GF), bond((1, 2), (1, 3), GF), bond((1, 3), (0, 3), GF), bond((0, 3), (0, 2), GF))
        rec = VGroup(bond((3, 2), (4, 2), GLD), bond((4, 2), (5, 2), GLD), bond((5, 2), (5, 3), GLD), bond((5, 3), (4, 3), GLD), bond((4, 3), (3, 3), GLD), bond((3, 3), (3, 2), GLD))
        lab = N("red: open graph (sums to zero); green, gold: closed", (-4.8, -1.9), GREY_B, 20, 4)
        a1 = R(r"e^{K\sigma_i\sigma_j}=\cosh K\,(1+v\,\sigma_i\sigma_j),\qquad v=\tanh K", 2.45, fs=30)
        a2 = R(r"Q=(\cosh K)^{\mathcal N}\sum_{\{\sigma\}}\prod_{nn}(1+v\,\sigma_i\sigma_j)", 1.35, fs=30)
        a3 = R(r"\sum_{\sigma=\pm1}\sigma^{\text{odd}}=0,\qquad\sum_{\sigma=\pm1}\sigma^{\text{even}}=2", 0.25, fs=30)
        a4 = R(r"Q=2^N(\cosh K)^{\mathcal N}\sum_r n(r)\,v^r", -0.85, GLD, 34)
        a5 = R(r"\text{square lattice: }\ 1+Nv^4+2Nv^6+\cdots", -1.95, GF, 32)
        a6 = T("N sites, script N = qN/2 bonds; n(r): closed graphs with r bonds", -2.95, GREY_B, 20)
        self.nar("We cannot sum this exactly by elementary means, but we can expand it. Since the product of two spins is plus or minus one, each bond factor can be rewritten. It is cosh K times one plus v times the product, with v equal to tanh K. Multiply out over all bonds. Each term is a set of chosen bonds, which we can draw on the lattice. Now sum over the spins. A spin appearing an odd number of times makes the term vanish. So only closed graphs survive, where every site has an even number of bonds. Each such graph contributes two to the N. The smallest closed graph on a square lattice is a unit square, four bonds, with N positions. Next come two by one rectangles, six bonds, in two orientations. Higher terms include pairs of separate squares, which grow like N squared. In log Q these cancel, leaving only terms proportional to N, as they must for a free energy.",
                 [FadeIn(h), FadeIn(lat)],
                 FadeIn(a1),
                 FadeIn(a2),
                 [Create(openg), Create(sq), Create(rec), FadeIn(lab)],
                 FadeIn(a3),
                 ApplyMethod(openg.set_stroke, BC, 3, 0.3),
                 still(),
                 [FadeIn(a4), FadeIn(a6)],
                 [FadeIn(a5), ApplyMethod(sq.set_stroke, GF, 11)],
                 ApplyMethod(rec.set_stroke, GLD, 11),
                 still(),
                 still(),
                 still())

    def sc62_dual(self):
        h = sec("Low temperature expansion and duality")
        pts = VGroup(*[Dot(P2(-6.0 + 0.9 * j, -1.6 + 0.9 * i), radius=0.07, color=GLD) for i in range(5) for j in range(5)])
        flip = VGroup(*[Dot(P2(-6.0 + 0.9 * j, -1.6 + 0.9 * i), radius=0.13, color=EC) for i, j in [(2, 2), (2, 3)]])
        wall = Rectangle(width=1.8, height=0.9, color=BC, stroke_width=5).move_to(P2(-3.75, 0.2))
        dgrid = VGroup(*[DashedLine(P2(-5.55 + 0.9 * j, -2.05), P2(-5.55 + 0.9 * j, 2.45), color=GREY_D) for j in range(4)],
                       *[DashedLine(P2(-6.45, -1.15 + 0.9 * i), P2(-1.95, -1.15 + 0.9 * i), color=GREY_D) for i in range(4)])
        lab = N("walls between unlike spins live on the dual lattice", (-4.2, -2.75), GREY_B, 20)
        a1 = R(r"Q=2\,e^{2NK}\left(1+N e^{-8K}+2N e^{-12K}+\cdots\right)", 2.45, fs=30)
        a2 = R(r"\text{walls = closed loops; weight }e^{-2K}\ \text{per unit length}", 1.35, fs=28)
        a3 = R(r"\text{same graphs as before, with }v\leftrightarrow e^{-2K}", 0.3, fs=30)
        a4 = R(r"\tanh K^*=e^{-2K}\ \Leftrightarrow\ \sinh 2K\,\sinh 2K^*=1", -0.8, GLD, 32)
        a5 = R(r"\text{single transition: }K=K^*", -1.85, fs=32)
        a6 = R(r"\sinh\frac{2J}{kT_c}=1,\qquad kT_c=\frac{2J}{\ln(1+\sqrt2)}=2.269\,J", -2.95, GF, 30)
        self.nar("At low temperature, expand instead around the all up state, or all down. One flipped spin breaks four bonds. A neighbouring pair of flipped spins breaks six. Each broken bond costs a factor e to the minus two K. The broken bonds form closed loops that fence off the reversed islands. Those loops live on the dual lattice, whose sites sit at the centres of the squares. For the square lattice the dual is again a square lattice. So the low temperature series contains exactly the same closed graphs as the high temperature one. The only difference is that v is replaced by e to the minus two K. Hence a hot lattice and a cold lattice are related by a simple map. If there is only one transition, it must map onto itself. That gives sinh two J over k T c equal to one. Kramers and Wannier found this exact temperature in nineteen forty one.",
                 [FadeIn(h), FadeIn(pts)],
                 [FadeIn(flip[0])],
                 FadeIn(flip[1]),
                 FadeIn(a1),
                 [Create(wall), FadeIn(a2)],
                 [Create(dgrid), FadeIn(lab)],
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 [FadeIn(a6), Create(rect(a6, GF))],
                 still())

    def sc63_onsager(self):
        h = sec("Onsager's exact results")
        ax = Ax(-6.3, -2.2, 5.4, 4.0, (1, 4), (0, 2.6), r"kT/J", r"C/Nk", xt=(2, 3, 4), yt=(1, 2))
        Tc = 2.269185
        c1 = ax.curve(lambda t: c_onsager(1 / t), GLD, a=1.0, b=Tc - 0.004, n=200)
        c2 = ax.curve(lambda t: c_onsager(1 / t), GLD, a=Tc + 0.004, b=4.0, n=200)
        tl = ax.vline(Tc, BC)
        lab = N("square lattice, zero field, computed from Onsager's free energy", (-3.6, -3.2), GREY_B, 20)
        a1 = R(r"C\simeq-\frac{8kNK_c^2}{\pi}\ln\left|1-\frac{T}{T_c}\right|", 2.3, GLD, 34)
        a2 = R(r"M/N\mu=\left[1-\sinh^{-4}2K\right]^{1/8}\quad(T<T_c)", 0.95, GF, 32)
        a3 = R(r"T\to T_c^-:\ \ M/N\mu\simeq1.2224\,(1-T/T_c)^{1/8}", -0.25, fs=30)
        a4 = R(r"\chi\sim|t|^{-7/4},\quad\xi\sim|t|^{-1},\quad t=\tfrac{T-T_c}{T_c}", -1.45, fs=32)
        a5 = R(r"\beta=\tfrac18,\ \gamma=\tfrac74,\ \delta=15,\ \nu=1,\ \eta=\tfrac14", -2.6, EC, 32)
        self.nar("In nineteen forty four Onsager solved the square lattice exactly in zero field. He used the transfer matrix, now of size two to the number of spins in a row. The derivation is long, so we quote the results. The heat capacity does not jump. It diverges, slowly, as a logarithm of the distance from T c. The spontaneous magnetization, first published with a derivation by Yang, has a closed form. Near T c it rises as the one eighth power, far more sharply than a square root. The susceptibility diverges with exponent seven quarters, much stronger than one. The correlation length diverges with exponent one. Mean field and Bethe give one half, one and one half for these. So the exponents themselves are wrong in the approximations, not merely the transition temperature. The fifth exponent, eta, describes how correlations decay with distance right at T c.",
                 [FadeIn(h), Create(ax.g)],
                 still(),
                 still(),
                 [Create(tl), FadeIn(lab)],
                 [cont(Create(c1), 3.0), Create(c2), FadeIn(a1)],
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 still(),
                 still(),
                 FadeIn(a5))

    def sc64_compare(self):
        h = sec("How good are the approximations?")
        head = ["", "mean field", "Bethe", "exact 2D"]
        rows = [["kTc / J", "4", "2.885", "2.269"], ["beta", "1/2", "1/2", "1/8"], ["gamma", "1", "1", "7/4"],
                ["delta", "3", "3", "15"], ["heat capacity at Tc", "jump", "jump", "log divergence"]]
        xs = [-4.4, -1.0, 1.6, 4.6]
        cols = [WHITE, EC, GF, GLD]
        hd = VGroup(*[N(s, (x, 2.3), cols[i], 24, 3) for i, (s, x) in enumerate(zip(head, xs)) if s])
        body = [VGroup(*[N(s, (x, 1.35 - 0.75 * r), cols[i], 23, 3.4) for i, (s, x) in enumerate(zip(row, xs))]) for r, row in enumerate(rows)]
        line = Line(P2(-6.3, 1.85), P2(6.3, 1.85), color=GREY_D)
        t = N("in three dimensions there is no exact solution; numerics give kTc close to 4.51 J on the simple cubic lattice (mean field 6, Bethe 4.93)", (0, -2.9), GREY_B, 22, 12)
        self.nar("Let us put the square lattice results side by side. Each approximation keeps more local correlation than the one before. The transition temperature improves from four to two point eight nine, toward the exact two point two seven. But the exponents do not move at all between mean field and Bethe. Any method that treats a finite cluster and averages the rest gives the same powers. Real critical behaviour is shaped by fluctuations on all length scales, which clusters cannot capture. In three dimensions there is no exact solution. Numerical work shows the same trend, with approximations overestimating the transition temperature. With more neighbours the approximations become better. Understanding the exponents needs the ideas of scaling, in a later lecture.",
                 [FadeIn(h), FadeIn(hd), Create(line)],
                 still(),
                 FadeIn(body[0]),
                 [FadeIn(body[1]), FadeIn(body[2]), FadeIn(body[3])],
                 FadeIn(body[4]),
                 still(),
                 FadeIn(t),
                 still(),
                 still(),
                 still())

    def sc80_summary(self):
        h = sec("What to remember")
        rows = [
            (r"H=-J\sum_{nn}\sigma_i\sigma_j-\mu B\sum_i\sigma_i", "one model: magnet, gas, alloy", EC),
            (r"L=\tanh\left[(qJL+\mu B)/kT\right]", "mean field, Tc = qJ/k", GF),
            (r"kT_c=2J/\ln[q/(q-2)]", "Bethe: short range order", PHI),
            (r"Q_N=\mathrm{Tr}\,P^N\to\lambda_1^N", "transfer matrix: chain", GLD),
            (r"g(r)=\tanh^rK", "no order in one dimension", BC),
            (r"\sinh(2J/kT_c)=1", "square lattice, exact", EC),
        ]
        eqs = [E(a, (-2.8, 2.35 - 0.95 * i), 32, c, 7.0) for i, (a, b, c) in enumerate(rows)]
        notes = [N(b, (4.0, 2.35 - 0.95 * i), GREY_B, 21, 5.0) for i, (a, b, c) in enumerate(rows)]
        self.nar("Let us collect the results. The Ising model is one mathematical form for magnets, lattice gases and alloys. Mean field theory replaces neighbours by their average and predicts a transition at q J over k. Bethe's cluster keeps short range order and lowers that temperature. In one dimension the transfer matrix gives everything exactly. Correlations decay exponentially, and there is no order above zero temperature. In two dimensions there is a true transition, with exponents unlike the mean field ones. In the next lecture we return to quantum mechanics. We will learn to do statistical mechanics with density matrices, and meet the ideal quantum gases.",
                 FadeIn(h),
                 [FadeIn(eqs[0]), FadeIn(notes[0])],
                 [FadeIn(eqs[1]), FadeIn(notes[1])],
                 [FadeIn(eqs[2]), FadeIn(notes[2])],
                 [FadeIn(eqs[3]), FadeIn(notes[3])],
                 [FadeIn(eqs[4]), FadeIn(notes[4])],
                 [FadeIn(eqs[5]), FadeIn(notes[5])],
                 still(),
                 still())

    def sc90_end(self):
        self.end_card("SM07", "Quantum statistical mechanics and ideal quantum gases", course=COURSE)
