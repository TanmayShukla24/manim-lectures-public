"""SM07: Quantum statistical mechanics, density matrix, ideal quantum gases."""
from math import factorial
from smhelp_L import *


def box(pos, w=1.0, h=0.7, col=GREY_B):
    return Rectangle(width=w, height=h, color=col, stroke_width=3).move_to(P2(*pos))


def mat(rows, pos, fs=34, col=WHITE):
    body = r"\\".join(" & ".join(r) for r in rows)
    return E(r"\begin{pmatrix}" + body + r"\end{pmatrix}", pos, fs, col)


def levels(x0, ys, w=1.6, col=GREY_B):
    return VGroup(*[Line(P2(x0, y), P2(x0 + w, y), color=col, stroke_width=3) for y in ys])


def ball(x, y, col=GLD, r=0.12):
    return Dot(P2(x, y), radius=r, color=col)


class SM07(PH):
    def sc00_title(self):
        self.title_card("SM07", "Quantum statistics: the density matrix and ideal quantum gases", course=COURSE)

    def sc01_plan(self):
        h = sec("Why quantum statistics?")
        rows = VGroup(*[pill(s, c, 5.8, 0.66, 21) for s, c in [
            ("the density matrix", EC), ("the three ensembles", GF), ("spin, free particle, oscillator", PHI),
            ("identical particles", RHO), ("ideal Bose and Fermi gases", BC), ("occupation numbers", EC)]])
        for i, r in enumerate(rows):
            r.move_to(P2(3.3, 2.3 - 0.86 * i))
        a = box((-3.7, 0.4), 5.0, 3.6)
        dots = VGroup(*[ball(-5.6 + 1.0 * i + 0.3 * (j % 2), -0.75 + 0.75 * j, EC, 0.08) for i in range(4) for j in range(4)])
        small = VGroup(*[Circle(radius=0.14, stroke_width=0).set_fill(EC, 0.3).move_to(d) for d in dots])
        blobs = VGroup(*[Circle(radius=0.48, stroke_width=0).set_fill(EC, 0.22).move_to(d) for d in dots])
        t1 = N("hot and dilute: points", (-3.7, -2.0), GREY_B, 22)
        t2 = N("cold or dense: waves overlap", (-3.7, -2.0), GLD, 22)
        self.nar("So far we have counted the microstates of a system as cells in classical phase space. Nature is quantum mechanical, so that picture is only an approximation. Each particle is really spread out, like a small wave packet. When the gas is hot and dilute, the packets are tiny compared with their spacing. When it is cold or dense, they overlap, and then new effects appear. To handle them we first need a quantum version of the phase space density. It is called the density matrix. Next we rebuild the three ensembles with it, and solve three small examples. Then we ask what it really means for particles to be identical. That leads to the ideal Bose and Fermi gases. Finally we study how many particles sit in each single particle state.",
                 [FadeIn(h), Create(a)],
                 still(),
                 FadeIn(dots),
                 [FadeIn(small), FadeIn(t1)],
                 [ReplacementTransform(small, blobs), FadeOut(t1), FadeIn(t2)],
                 FadeIn(rows[0]),
                 hl(rows[0]),
                 [FadeIn(rows[1]), FadeIn(rows[2])],
                 FadeIn(rows[3]),
                 FadeIn(rows[4]),
                 FadeIn(rows[5]))

    def sc02_states(self):
        h = sec("Quantum mechanics in five lines")
        a1 = E(r"|\psi\rangle\quad\text{state}", (-3.5, 2.4), 38, EC)
        a2 = E(r"\langle\phi|\psi\rangle=\int d^3r\,\phi^*(\mathbf r)\,\psi(\mathbf r)", (-3.5, 1.3), 34)
        a3 = E(r"\hat H|n\rangle=E_n|n\rangle,\qquad\langle m|n\rangle=\delta_{mn}", (-3.5, 0.2), 34)
        a4 = E(r"|\psi\rangle=\sum_n c_n|n\rangle,\quad c_n=\langle n|\psi\rangle,\quad\sum_n|c_n|^2=1", (-3.5, -1.0), 30)
        a5 = E(r"\langle A\rangle=\langle\psi|\hat A|\psi\rangle", (-3.5, -2.3), 38, GF)
        o = P2(2.6, -1.6)
        ax1 = arr(o, o + P2(3.4, 0), GREY_B, 3)
        ax2 = arr(o, o + P2(0, 3.4), GREY_B, 3)
        v = arr(o, o + P2(2.6 * np.cos(0.7), 2.6 * np.sin(0.7)), GLD, 6)
        p1 = DashedLine(v.get_end(), P2(v.get_end()[0], o[1]), color=EC)
        p2 = DashedLine(v.get_end(), P2(o[0], v.get_end()[1]), color=EC)
        l1 = E(r"|1\rangle", (6.3, -1.6), 30)
        l2 = E(r"|2\rangle", (2.6, 2.2), 30)
        c1 = E(r"c_1", (v.get_end()[0], -2.0), 32, EC)
        c2 = E(r"c_2", (2.2, v.get_end()[1]), 32, EC)
        lv = E(r"\psi", (v.get_end()[0] + 0.3, v.get_end()[1] + 0.2), 34, GLD)
        self.nar("We need only a few facts from quantum mechanics. The state of a system is a vector, written psi inside a bracket called a ket. The inner product of two states is a number, obtained by integrating one conjugated wave function against the other. Its squared size gives the probability of finding one state when the system is in the other. Observables, such as energy or momentum, are Hermitian operators, marked here with a hat. The Hamiltonian has eigenstates n with energies E n, and these states are orthonormal. Any state can be expanded in them, with complex coefficients c n. Picture the state as an arrow, and the coefficients as its components along the basis directions. The squared components add to one. The average of an observable in a given state is the operator sandwiched between the state and itself. This average is already statistical, even when the state is known perfectly.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 [Create(ax1), Create(ax2), Create(v), FadeIn(l1), FadeIn(l2), FadeIn(lv)],
                 [Create(p1), Create(p2), FadeIn(c1), FadeIn(c2)],
                 FadeIn(a5),
                 hl(a5, GF))

    def sc03_pure(self):
        h = sec("Can one pure state be in equilibrium?")
        a1 = E(r"|\psi(t)\rangle=\sum_n c_n\,e^{-iE_nt/\hbar}|n\rangle", (-3.4, 2.4), 36)
        a2 = E(r"\langle A\rangle_t=\sum_n|c_n|^2A_{nn}", (-3.4, 1.0), 36, GF)
        a3 = E(r"+\sum_{m\ne n}c_m^*c_n\,A_{mn}\,e^{i(E_m-E_n)t/\hbar}", (-3.4, -0.2), 34, BC)
        a4 = E(r"A_{mn}=\langle m|\hat A|n\rangle", (-3.4, -1.5), 32, GREY_B)
        ax = Ax(0.9, -1.6, 5.2, 3.8, (0, 10), (0, 2), r"t", r"\langle A\rangle_t")
        f = lambda t: 1.0 + 0.45 * np.cos(2.0 * t) + 0.35 * np.cos(3.3 * t + 1.0)
        c = ax.curve(f, BC, n=400)
        m = DashedLine(ax.pt(0, 1), ax.pt(10, 1), color=GF, stroke_width=4)
        lab = N("illustrative: three energy levels", (3.5, -2.3), GREY_B, 20)
        t = N("An isolated pure state never forgets its initial phases", (-3.4, -2.8), GLD, 24, 6.6)
        self.nar("Let the system start in some pure state and evolve. Each energy component just picks up a phase that rotates at its own rate. Now take the average of an observable A at time t. The terms with the same state twice do not depend on time. The cross terms oscillate with the energy differences. So the average wobbles around a steady value, as in this illustration. It does not settle down by itself. Even the steady part depends on which coefficients we happened to start with. Large systems with interactions can still look thermal in their small subsystems, an idea called eigenstate thermalization. We will not need that here. Instead we do what worked classically, and average over an ensemble of systems.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 [FadeIn(a4), Create(ax.g), FadeIn(lab)],
                 FadeIn(a2),
                 FadeIn(a3),
                 [cont(Create(c), 3.5), Create(m)],
                 still(),
                 hl(a2, GF),
                 FadeIn(t),
                 still(),
                 still())

    def sc04_define(self):
        h = sec("The density matrix")
        boxes = VGroup(*[box((-6.0 + 1.15 * (i % 4), 2.0 - 1.0 * (i // 4)), 0.95, 0.75, c) for i, c in enumerate([EC] * 6 + [GF] * 4 + [RHO] * 2)])
        labs = VGroup(*[E(r"\psi_%d" % k, (boxes[i].get_x(), boxes[i].get_y()), 28, c) for i, (k, c) in enumerate([(1, EC)] * 6 + [(2, GF)] * 4 + [(3, RHO)] * 2)])
        p = E(r"p_1=\tfrac{6}{12},\quad p_2=\tfrac{4}{12},\quad p_3=\tfrac{2}{12}", (-4.2, -1.1), 34)
        a1 = E(r"\langle A\rangle=\sum_k p_k\,\langle\psi_k|\hat A|\psi_k\rangle", (3.2, 2.4), 36)
        a2 = E(r"\text{insert }\ 1=\sum_a|a\rangle\langle a|", (3.2, 1.35), 32, GREY_B)
        a3 = E(r"=\sum_a\langle a|\Big(\sum_kp_k|\psi_k\rangle\langle\psi_k|\Big)\hat A|a\rangle", (3.2, 0.2), 32)
        a4 = E(r"\hat\rho=\sum_kp_k\,|\psi_k\rangle\langle\psi_k|", (3.2, -1.1), 40, GLD)
        a5 = E(r"\langle A\rangle=\mathrm{Tr}\,(\hat\rho\hat A)", (3.2, -2.4), 44, GF)
        a6 = E(r"\mathrm{Tr}\,M=\sum_a\langle a|M|a\rangle", (-3.6, -2.4), 34)
        t = N("two kinds of averaging: quantum (inside each state) and ensemble (over the copies)", (-3.6, -3.3), GREY_B, 20, 6.6)
        self.nar("Imagine a very large number of copies of the system, all with the same Hamiltonian. Different copies may start in different states. Let a fraction p k of them be in the state psi k. In this picture six copies are in the first state, four in the second, and two in the third. These states need not be orthogonal, and they need not be energy eigenstates. The ensemble average of A is the quantum average in each state, weighted by p k. So there are two averages here, one quantum and one over the copies. Now choose any complete orthonormal basis, with states a. Because the basis is complete, the sum of a ket a times bra a is the identity. Insert it between the bra and the operator, and move the numbers around. What appears inside is a single operator that knows everything about the ensemble. It is called the density operator, rho, and its table of components is the density matrix. The trace of an operator is the sum of its diagonal components in any basis. So every ensemble average is the trace of rho times A.",
                 [FadeIn(h), Create(boxes)],
                 still(),
                 FadeIn(labs),
                 FadeIn(p),
                 still(),
                 FadeIn(a1),
                 FadeIn(t),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 hl(a3, GREY_B),
                 FadeIn(a4),
                 FadeIn(a6),
                 FadeIn(a5))

    def sc05_props(self):
        h = sec("Properties of the density matrix")
        a1 = E(r"\hat\rho^\dagger=\hat\rho", (-3.5, 2.5), 36)
        a2 = E(r"\langle a|\hat\rho|a\rangle=\sum_kp_k\,|\langle a|\psi_k\rangle|^2\in[0,1]", (-3.5, 1.5), 32)
        a3 = E(r"\mathrm{Tr}\,\hat\rho=\sum_kp_k=1", (-3.5, 0.4), 36, GF)
        a4 = E(r"\hat\rho=\sum_i w_i\,|i\rangle\langle i|,\quad w_i\ge0,\ \sum_iw_i=1", (-3.5, -0.8), 32)
        a5 = E(r"\mathrm{Tr}\,\hat\rho^2=\sum_iw_i^2\le\sum_iw_i=1", (-3.5, -2.0), 36, GLD)
        t = N("equality only if one weight is 1 and the rest vanish: a pure state", (-3.5, -3.0), GREY_B, 21, 6.4)
        m1 = mat([["1", "0"], ["0", "0"]], (2.1, 1.3), 38, EC)
        m2 = mat([[r"\tfrac12", "0"], ["0", r"\tfrac12"]], (5.0, 1.3), 38, BC)
        l1 = N("pure", (2.1, 2.4), EC, 26)
        l2 = N("mixed", (5.0, 2.4), BC, 26)
        v1 = E(r"\mathrm{Tr}\,\rho^2=1", (2.1, 0.0), 32, EC)
        v2 = E(r"\mathrm{Tr}\,\rho^2=\tfrac12", (5.0, 0.0), 32, BC)
        pp = E(r"\text{pure:}\quad\hat\rho=|\psi\rangle\langle\psi|,\quad\hat\rho^2=\hat\rho", (3.6, -1.5), 34)
        self.nar("Four properties follow directly from the definition. First, rho is Hermitian, because every term in the sum is. Second, a diagonal element is the probability of finding a randomly chosen copy in the basis state a. It is an average of squared overlaps, so it lies between zero and one. Third, the trace of rho is one, because the probabilities add to one. Now, a Hermitian matrix can always be diagonalised. Call its eigenvalues w i and its eigenstates i. They are not negative, and they add to one, so each one is at most one. Then each square is no larger than the number itself. So the trace of rho squared is at most one. Equality needs every weight to be zero or one. That means a single state carries all the weight. Such an ensemble is called pure, and then rho squared equals rho. Anything else is called mixed. For two states, here is a pure matrix, and here is the most mixed one possible. The trace of the square tells them apart, one versus one half.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 hl(a2, EC),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5[0]),
                 hl(a5),
                 FadeIn(t),
                 still(),
                 FadeIn(pp),
                 still(),
                 [FadeIn(m1), FadeIn(m2), FadeIn(l1), FadeIn(l2)],
                 [FadeIn(v1), FadeIn(v2)])

    def sc06_motion(self):
        h = sec("How the density matrix moves")
        a1 = E(r"i\hbar\,\partial_t|\psi_k\rangle=\hat H|\psi_k\rangle", (-3.5, 2.4), 36)
        a2 = E(r"-i\hbar\,\partial_t\langle\psi_k|=\langle\psi_k|\hat H", (-3.5, 1.4), 36)
        a3 = E(r"i\hbar\,\partial_t\hat\rho=\sum_kp_k\big(\hat H|\psi_k\rangle\langle\psi_k|-|\psi_k\rangle\langle\psi_k|\hat H\big)", (-3.3, 0.1), 30)
        a4 = E(r"i\hbar\,\frac{\partial\hat\rho}{\partial t}=[\hat H,\hat\rho]", (-3.5, -1.3), 44, GLD)
        a5 = E(r"\hat\rho(t)=U\hat\rho(0)\,U^\dagger,\qquad U=e^{-i\hat Ht/\hbar}", (-3.5, -2.7), 34, GF)
        c1 = N("classical (Liouville)", (3.5, 2.4), GREY_B, 24)
        c2 = E(r"\frac{\partial\rho}{\partial t}=\{H,\rho\}", (3.5, 1.4), 38)
        c3 = E(r"\{\,,\,\}\ \longrightarrow\ \frac{[\,,\,]}{i\hbar}", (3.5, -0.1), 38, EC)
        o = P2(3.5, -2.1)
        circ = Circle(radius=1.2, color=GREY_D).move_to(o)
        v1 = arr(o, o + P2(1.2, 0), EC, 5)
        v2 = arr(o, o + 0.6 * P2(np.cos(1.9), np.sin(1.9)), GF, 5)
        self.nar("How does rho change in time? Only the states move, while the fractions p k stay fixed. Each ket obeys the Schrodinger equation. Each bra obeys the conjugate equation, with a minus sign. Differentiate every ket and bra product with the product rule. The two terms combine into the commutator of H with rho. This is the von Neumann equation. It is the quantum form of Liouville's equation, with the Poisson bracket replaced by the commutator over i h bar. Its solution is a unitary rotation of rho, built from the operator U. A rotation changes the eigenvectors, but never the eigenvalues. So the weights w i stay the same for all time. In particular, a pure state stays pure, and a mixed state stays equally mixed.",
                 [FadeIn(h), still()],
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 hl(a4),
                 [FadeIn(c1), FadeIn(c2), FadeIn(c3)],
                 FadeIn(a5),
                 [Create(circ), Create(v1), Create(v2)],
                 cont(AnimationGroup(Rotate(v1, 2.4, about_point=o), Rotate(v2, 2.4, about_point=o)), 3.0),
                 still())

    def sc07_entropy(self):
        h = sec("Entropy and the equilibrium density matrix")
        a1 = E(r"S=-k\,\mathrm{Tr}\,(\hat\rho\ln\hat\rho)=-k\sum_iw_i\ln w_i", (-3.4, 2.4), 36, GLD)
        a2 = E(r"\text{pure: }S=0\qquad\text{mixed: }S>0", (-3.4, 1.3), 32)
        ax = Ax(-6.0, -2.9, 5.0, 2.9, (0, 1), (0, 0.8), "w", "S/k", xt=(0.5, 1), yt=(0.5,))
        c = ax.curve(lambda w: -w * np.log(w) - (1 - w) * np.log(1 - w) if 0 < w < 1 else 0.0, EC)
        lab = N("two states with weights w and 1 - w", (-3.5, -3.55), GREY_B, 20)
        b1 = E(r"\text{equilibrium: }\partial_t\hat\rho=0\ \Rightarrow\ [\hat H,\hat\rho]=0", (3.4, 2.4), 32)
        b2 = E(r"\hat\rho=\rho(\hat H),\qquad\rho_{mn}=\rho(E_n)\,\delta_{mn}", (3.4, 1.35), 34, GF)
        b3 = N("maximise S at fixed norm and fixed mean energy", (3.4, 0.35), GREY_B, 22)
        b4 = E(r"\delta\sum_n\big(-w_n\ln w_n-\alpha w_n-\beta w_nE_n\big)=0", (3.4, -0.6), 32)
        b5 = E(r"-\ln w_n-1-\alpha-\beta E_n=0", (3.4, -1.6), 34)
        b6 = E(r"\hat\rho=\frac{e^{-\beta\hat H}}{\mathrm{Tr}\,e^{-\beta\hat H}}", (3.4, -2.9), 40, GLD)
        self.nar("The entropy of a quantum ensemble is minus k times the trace of rho log rho. In the basis where rho is diagonal, it is the familiar sum over the weights. It was introduced by von Neumann. It vanishes for a pure state and is positive otherwise. For two states it peaks when the weights are equal. Because the motion never changes the weights, this entropy stays constant in an isolated system. For equilibrium we want rho to stop changing. By the von Neumann equation, rho must then commute with the Hamiltonian. The natural choice is that rho is a function of the Hamiltonian, so it is diagonal in the energy basis. Which function? Among all such states with a given mean energy, take the one with the largest entropy. Add the two constraints with Lagrange multipliers alpha and beta, and vary each weight. The condition says that the logarithm of w n is linear in the energy. So the weights are Boltzmann factors, and we recover the canonical density matrix, with beta equal to one over k T.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 still(),
                 FadeIn(a2),
                 [Create(ax.g), Create(c), FadeIn(lab)],
                 still(),
                 still(),
                 hl(a1),
                 FadeIn(b1),
                 FadeIn(b2),
                 FadeIn(b3),
                 FadeIn(b4),
                 FadeIn(b5),
                 [FadeIn(b6), hl(b6)])

    def sc07b_reduced(self):
        h = sec("Where mixed states come from")
        a = Circle(radius=0.75, color=EC, stroke_width=4).move_to(P2(-5.2, 1.6))
        b = Circle(radius=0.75, color=GF, stroke_width=4).move_to(P2(-2.0, 1.6))
        la = E("A", (-5.2, 1.6), 40, EC)
        lb = E("B", (-2.0, 1.6), 40, GF)
        link = DashedLine(a.get_right(), b.get_left(), color=GLD, stroke_width=4)
        s = E(r"|\psi\rangle=\tfrac{1}{\sqrt2}\big(|\!\uparrow\downarrow\rangle-|\!\downarrow\uparrow\rangle\big)", (-3.6, 0.0), 36, GLD)
        t = N("the pair: a pure state, entropy 0", (-3.6, -1.0), GLD, 23)
        a1 = E(r"\langle O_A\rangle=\mathrm{Tr}\,(\rho\,O_A\otimes1)=\mathrm{Tr}_A(\rho_A O_A)", (3.3, 2.4), 32)
        a2 = E(r"\rho_A=\mathrm{Tr}_B\,\rho=\sum_b\langle b|\rho|b\rangle", (3.3, 1.2), 34, EC)
        a3 = E(r"\rho_A=\tfrac12\begin{pmatrix}1&0\\0&1\end{pmatrix}", (3.3, -0.2), 36, EC)
        a4 = E(r"S_A=k\ln2\ >\ 0", (3.3, -1.6), 40, BC)
        a5 = N("fine grained entropy of the whole stays fixed; entropy of the parts can grow as they become entangled", (0, -2.9), WHITE, 24, 11.5)
        self.nar("There is a second reason to need density matrices, even if the whole world is in a pure state. Take two spins prepared together in the singlet state. The pair is in one definite state, so its entropy is zero. Now suppose we can only observe spin A. Its observables act on A and do nothing to B. To average them, we can sum over the states of B once and for all. The result is called the reduced density matrix of A. For the singlet it is one half times the identity. So spin A on its own is completely unpolarised, although the pair is perfectly known. Its entropy is k log two. This resolves a puzzle. The entropy of an isolated system never changes under the von Neumann equation. What can grow is the entropy of its parts, as they become entangled with one another.",
                 [FadeIn(h), FadeIn(a), FadeIn(b), FadeIn(la), FadeIn(lb)],
                 [Create(link), FadeIn(s)],
                 FadeIn(t),
                 ApplyMethod(b.set_opacity, 0.3),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 still(),
                 still(),
                 FadeIn(a5))

    def sc08_ensembles(self):
        h = sec("The three ensembles")
        cols = [(-4.6, "microcanonical", "fixed N, V, E", EC), (0.0, "canonical", "fixed N, V, T", GF), (4.6, "grand canonical", "fixed \u03bc, V, T", RHO)]
        heads = VGroup(*[pill(t, c, 3.6, 0.7, 24).move_to(P2(x, 2.5)) for x, t, s, c in cols])
        subs = VGroup(*[N(s, (x, 1.75), GREY_B, 20, 4.3) for x, t, s, c in cols])
        m1 = E(r"w_n=\begin{cases}1/\Omega & \text{in the shell}\\0&\text{outside}\end{cases}", (-4.6, 0.5), 30, EC, 4.3)
        m2 = E(r"S=k\ln\Omega", (-4.6, -0.8), 36, EC, 4.3)
        m3 = N("two postulates: equal a priori probabilities and random a priori phases", (-4.6, -2.2), GLD, 21, 4.2)
        c1 = E(r"\hat\rho=\frac{e^{-\beta\hat H}}{Q_N}", (0, 0.5), 38, GF, 4.3)
        c2 = E(r"Q_N=\mathrm{Tr}\,e^{-\beta\hat H}", (0, -0.8), 36, GF, 4.3)
        c3 = E(r"A=-kT\ln Q_N", (0, -2.0), 36, GF, 4.3)
        g1 = E(r"\hat\rho=\frac{e^{-\beta(\hat H-\mu\hat N)}}{\mathcal Q}", (4.6, 0.5), 36, RHO, 4.3)
        g2 = E(r"\mathcal Q=\sum_{N}z^N Q_N,\quad z=e^{\beta\mu}", (4.6, -0.8), 32, RHO, 4.3)
        g3 = E(r"PV=kT\ln\mathcal Q", (4.6, -2.0), 36, RHO, 4.3)
        bot = E(r"\text{in all three: }\ \langle G\rangle=\mathrm{Tr}(\hat\rho\hat G),\qquad S=-k\,\mathrm{Tr}(\hat\rho\ln\hat\rho)", (0, -3.35), 32, GLD, 12)
        self.nar("Now we can restate the three ensembles. In the microcanonical ensemble, the energy lies in a thin shell. Every energy eigenstate in the shell gets the same weight, one over Omega, where Omega counts those states. This is the postulate of equal a priori probabilities. Quantum mechanics needs a second postulate. The copies must be incoherent mixtures, with random relative phases between the states. That keeps rho diagonal, with no leftover interference. The entropy is then k log Omega, and it vanishes if there is only one state. In the canonical ensemble, the system exchanges energy with a bath. Rho is the Boltzmann operator divided by its trace, and that trace is the partition function. The free energy is minus k T times its logarithm. In the grand canonical ensemble, particles are exchanged too. The operator now also commutes with the particle number, and the fugacity z is e to the beta mu. The grand partition function sums z to the N times Q N. In every case, averages are traces, and the entropy has the same formula.",
                 [FadeIn(h), FadeIn(heads)],
                 [FadeIn(subs[0]), hl(heads[0], EC)],
                 FadeIn(m1),
                 FadeIn(m3),
                 still(),
                 still(),
                 still(),
                 FadeIn(m2),
                 [FadeIn(subs[1]), hl(heads[1], GF)],
                 [FadeIn(c1), FadeIn(c2)],
                 FadeIn(c3),
                 [FadeIn(subs[2]), hl(heads[2], RHO)],
                 FadeIn(g1),
                 [FadeIn(g2), FadeIn(g3)],
                 FadeIn(bot))

    def sc09_spin(self):
        h = sec("Example 1: an electron spin in a magnetic field")
        a1 = E(r"\hat H=-\mu_BB\,\hat\sigma_z", (-3.6, 2.4), 36)
        sx = E(r"\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix}\ \ \sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix}\ \ \sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}", (-3.4, 1.1), 28)
        a2 = E(r"\hat\rho=\frac{1}{2\cosh\beta\mu_BB}\begin{pmatrix}e^{\beta\mu_BB}&0\\0&e^{-\beta\mu_BB}\end{pmatrix}", (-3.4, -0.6), 32, GF)
        a3 = E(r"\langle\sigma_z\rangle=\mathrm{Tr}(\rho\sigma_z)=\tanh(\beta\mu_BB)", (-3.4, -2.0), 34, GLD)
        t = N("at T = 1 K and B = 1 T:  tanh(0.672) = 0.59", (-3.4, -3.1), GREY_B, 22)
        ax = Ax(1.1, -1.8, 5.0, 3.8, (0, 4), (0, 1.1), r"\mu_BB/kT", r"\langle\sigma_z\rangle", xt=(1, 2, 3), yt=(1,))
        c = ax.curve(lambda x: np.tanh(x), GLD)
        d = ax.dot(0.6717, np.tanh(0.6717), GF, 0.1)
        self.nar("Our first example is a single electron spin in a magnetic field B along the z axis. The Hamiltonian is minus the Bohr magneton times B times the Pauli matrix sigma z. Here are the three Pauli matrices. In the basis where sigma z is diagonal, the Hamiltonian is diagonal too. So the exponential just acts on each diagonal entry. Dividing by the trace, two cosh, gives the canonical density matrix. To find the average of sigma z, multiply the two matrices and take the trace. The result is the hyperbolic tangent of beta mu B. In a weak field or at high temperature, both orientations are nearly equally likely. In a strong field or at low temperature, the spin lines up. For one kelvin and one tesla, the argument is about zero point six seven, and the average is zero point five nine.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(sx),
                 still(),
                 still(),
                 FadeIn(a2),
                 still(),
                 [FadeIn(a3), Create(ax.g), Create(c)],
                 still(),
                 still(),
                 [FadeIn(d), FadeIn(t)])

    def sc10_bloch(self):
        h = sec("Any two state density matrix: the polarisation vector")
        a1 = E(r"\hat\rho=\tfrac12\big(I+\mathbf p\cdot\boldsymbol\sigma\big),\qquad \mathbf p=\mathrm{Tr}(\rho\,\boldsymbol\sigma)", (-3.3, 2.4), 36, GLD)
        a2 = E(r"w_\pm=\tfrac12(1\pm|\mathbf p|),\qquad|\mathbf p|\le1", (-3.3, 1.3), 36)
        o = P2(3.6, -0.2)
        sph = Circle(radius=2.1, color=GREY_B).move_to(o)
        eq = Ellipse(width=4.2, height=1.2, color=GREY_D).move_to(o)
        za = arr(o, o + P2(0, 2.6), GREY_B, 2)
        xa = arr(o, o + P2(2.6, 0), GREY_B, 2)
        lz = E(r"p_z", (4.0, 2.4), 30)
        lx = E(r"p_x", (6.5, -0.2), 30)
        up = Dot(o + P2(0, 2.1), color=EC, radius=0.12)
        xd = Dot(o + P2(2.1, 0), color=GF, radius=0.12)
        cd = Dot(o, color=BC, radius=0.12)
        p = arr(o, o + P2(1.0, 1.2), GLD, 6)
        m1 = mat([["1", "0"], ["0", "0"]], (-5.2, -0.3), 32, EC)
        m2 = E(r"\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}", (-3.2, -0.3), 32, GF)
        m3 = E(r"\tfrac12\begin{pmatrix}1&0\\0&1\end{pmatrix}", (-1.2, -0.3), 32, BC)
        t1 = N("surface: pure     centre: unpolarised", (-3.3, -1.5), GREY_B, 22, 6.4)
        a3 = E(r"\frac{d\mathbf p}{dt}=\frac{\mathrm{Tr}\big(\sigma\,[\hat H,\rho]\big)}{i\hbar}\quad\Rightarrow\quad\text{precession}", (-3.3, -2.4), 32)
        t2 = N("the same language describes the polarisation of light", (-3.3, -3.3), GREY_B, 21, 6.4)
        self.nar("This example has a neat geometric form that works for any two state system. Every two by two Hermitian matrix with trace one can be written with three real numbers. They form the polarisation vector p, which is just the average of the three Pauli matrices. The eigenvalues are one half of one plus or minus the length of p. Neither may be negative, so the length is at most one. All allowed states therefore fill a ball. Points on the surface are pure states, and points inside are mixed. Spin up sits at the north pole. An equal superposition of up and down points along x. A half and half mixture of up and down sits at the centre. Notice how different those last two are. Both give up with probability one half, but only the superposition has off diagonal terms. In a magnetic field the von Neumann equation makes p precess around the field, keeping its length. Light polarisation is another two state system, so the same matrices describe it.",
                 [FadeIn(h), still()],
                 [FadeIn(a1), Create(xa), Create(za), FadeIn(lx), FadeIn(lz)],
                 still(),
                 FadeIn(a2),
                 still(),
                 [Create(sph), Create(eq)],
                 [FadeIn(t1), Create(p)],
                 [FadeIn(up), FadeIn(m1)],
                 [FadeIn(xd), FadeIn(m2)],
                 [FadeIn(cd), FadeIn(m3)],
                 still(),
                 hl(m2, GF),
                 [FadeIn(a3), cont(Rotate(p, TAU, axis=UP, about_point=o), 3.0)],
                 FadeIn(t2))

    def sc10b_measure(self):
        h = sec("Superposition or mixture? Measure along x")
        t1 = N("superposition (up + down)", (-3.4, 2.5), GF, 26)
        t2 = N("half up, half down mixture", (3.4, 2.5), BC, 26)
        r1 = E(r"\rho=\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}", (-3.4, 1.3), 36, GF)
        r2 = E(r"\rho=\tfrac12\begin{pmatrix}1&0\\0&1\end{pmatrix}", (3.4, 1.3), 36, BC)
        z1 = E(r"\langle\sigma_z\rangle=0", (-3.4, 0.0), 36, GF)
        z2 = E(r"\langle\sigma_z\rangle=0", (3.4, 0.0), 36, BC)
        x1 = E(r"\langle\sigma_x\rangle=\mathrm{Tr}(\rho\sigma_x)=1", (-3.4, -1.2), 36, GF)
        x2 = E(r"\langle\sigma_x\rangle=0", (3.4, -1.2), 36, BC)
        p1 = E(r"\mathrm{Tr}\rho^2=1", (-3.4, -2.3), 34, GF)
        p2 = E(r"\mathrm{Tr}\rho^2=\tfrac12", (3.4, -2.3), 34, BC)
        n = N("off diagonal terms are the record of quantum phase", (0, -3.3), GLD, 24, 12)
        self.nar("Let us check that these two really differ, because it is the heart of the density matrix. On the left is an equal superposition of up and down. On the right is a random mixture, half up and half down. Measure along z, and both give up and down equally often. Now measure along x instead. For the superposition the trace of rho times sigma x is one, so the result is certain. For the mixture it is zero, so the two outcomes are equally likely. No choice of axis ever gives a certain answer for the mixture. The difference lives entirely in the off diagonal elements.",
                 [FadeIn(h), still()],
                 [FadeIn(t1), FadeIn(r1)],
                 [FadeIn(t2), FadeIn(r2)],
                 [FadeIn(z1), FadeIn(z2)],
                 still(),
                 [FadeIn(x1)],
                 [FadeIn(x2)],
                 [FadeIn(p1), FadeIn(p2)],
                 [FadeIn(n), hl(r1, GLD)])

    def sc11_free(self):
        h = sec("Example 2: a free particle in a box")
        a1 = E(r"\phi_{\mathbf k}(\mathbf r)=\frac{e^{i\mathbf k\cdot\mathbf r}}{\sqrt V},\quad\mathbf k=\frac{2\pi}{L}(n_x,n_y,n_z),\quad E=\frac{\hbar^2k^2}{2m}", (-3.3, 2.5), 28)
        a2 = E(r"\langle\mathbf r|e^{-\beta\hat H}|\mathbf r'\rangle=\frac1V\sum_{\mathbf k}e^{-\beta\hbar^2k^2/2m+i\mathbf k\cdot(\mathbf r-\mathbf r')}", (-3.3, 1.3), 30)
        a3 = E(r"\frac1V\sum_{\mathbf k}\ \to\ \int\frac{d^3k}{(2\pi)^3}", (-3.3, 0.2), 32, GREY_B)
        a4 = E(r"=\Big(\frac{m}{2\pi\beta\hbar^2}\Big)^{3/2}e^{-m|\mathbf r-\mathbf r'|^2/2\beta\hbar^2}", (-3.3, -0.9), 32)
        a5 = E(r"Q_1=\mathrm{Tr}\,e^{-\beta\hat H}=\frac{V}{\lambda^3},\qquad\lambda=\frac{h}{\sqrt{2\pi mkT}}", (-3.3, -2.1), 32, GF)
        a6 = E(r"\langle\mathbf r|\hat\rho|\mathbf r'\rangle=\frac1V\,e^{-\pi|\mathbf r-\mathbf r'|^2/\lambda^2}", (-3.3, -3.25), 34, GLD)
        ax = Ax(1.2, -0.6, 5.0, 2.6, (-3, 3), (0, 1.15), r"|r-r'|/\lambda", r"V\rho", xt=(-2, -1, 1, 2), yt=(1,))
        c = ax.curve(lambda x: np.exp(-np.pi * x * x), GLD)
        c2 = ax.curve(lambda x: np.exp(-np.pi * x * x / 6), EC)
        t1 = N("colder gas: longer coherence length", (3.7, -1.75), EC, 21)
        t2 = E(r"\langle\mathbf p|\hat\rho|\mathbf p'\rangle\propto e^{-\beta p^2/2m}\,\delta_{\mathbf p\mathbf p'}", (3.6, -2.4), 32)
        t3 = E(r"\langle H\rangle=-\partial_\beta\ln Q_1=\tfrac32kT", (3.6, -3.3), 32)
        self.nar("The second example is one free particle in a cube of side L. With periodic boundary conditions the energy eigenstates are plane waves. Let us write the Boltzmann operator in position space. Insert the eigenstates, and each one contributes its Boltzmann factor times a phase. For a large box the allowed wave vectors are very dense. So the sum over them becomes an integral. That integral is a product of three Gaussian integrals, and the result is a Gaussian in the separation of the two points. Setting the points equal and integrating over the box gives the partition function. It is V divided by lambda cubed, where lambda is the thermal wavelength. Dividing gives the density matrix itself. Its diagonal is one over V everywhere, so the particle is equally likely anywhere. The off diagonal part measures quantum coherence between two points, and it dies over a distance of order lambda. Cooling the particle makes lambda longer, and the coherence reaches further. In the momentum basis the same matrix is diagonal, with Boltzmann weights. Either way, the mean energy is three halves k T.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3[0]),
                 hl(a3, GREY_B),
                 FadeIn(a4),
                 FadeIn(a5[0]),
                 hl(a5, GF),
                 FadeIn(a6),
                 [Create(ax.g)],
                 Create(c),
                 [Create(c2), FadeIn(t1)],
                 FadeIn(t2),
                 FadeIn(t3))

    def sc12_osc(self):
        h = sec("Example 3: the harmonic oscillator")
        a1 = E(r"\hat H=\frac{\hat p^2}{2m}+\tfrac12m\omega^2\hat q^2,\qquad E_n=\hbar\omega(n+\tfrac12)", (-3.4, 2.5), 32)
        a2 = E(r"Q=\sum_ne^{-\beta E_n}=\frac{1}{2\sinh(\beta\hbar\omega/2)}", (-3.4, 1.35), 32)
        a3 = E(r"\langle q|e^{-\beta\hat H}|q'\rangle=\sqrt{\frac{m\omega}{2\pi\hbar\sinh\beta\hbar\omega}}\;e^{-\Phi}", (-3.3, 0.05), 30)
        a4 = E(r"\Phi=\tfrac{m\omega}{4\hbar}\Big[(q+q')^2\tanh\tfrac{\beta\hbar\omega}{2}+(q-q')^2\coth\tfrac{\beta\hbar\omega}{2}\Big]", (-3.3, -1.2), 28)
        a5 = E(r"\langle q^2\rangle=\frac{\hbar}{2m\omega}\coth\frac{\beta\hbar\omega}{2}=\frac{\langle H\rangle}{m\omega^2}", (-3.3, -2.7), 34, GLD)
        ax = Ax(1.1, -0.3, 5.0, 2.5, (-4, 4), (0, 0.6), r"q", r"\rho(q,q)")
        s = lambda T: 0.5 / np.tanh(0.5 / T)
        gq = lambda T: (lambda q: np.exp(-q * q / (2 * s(T))) / np.sqrt(2 * np.pi * s(T)))
        c0 = ax.curve(gq(0.05), EC)
        c1 = ax.curve(gq(1.0), GF)
        c2 = ax.curve(gq(3.0), BC)
        l0 = N("kT much below hbar omega: ground state", (3.6, -1.0), EC, 21)
        l1 = N("kT = hbar omega", (3.6, -1.6), GF, 21)
        l2 = N("kT = 3 hbar omega: nearly classical", (3.6, -2.2), BC, 21)
        sw = N("momentum: replace q by p over m omega (the Hamiltonian is symmetric)", (3.6, -3.2), GREY_B, 21, 6.0)
        self.nar("The third example is the harmonic oscillator, with its evenly spaced levels. The partition function is a geometric series, and it sums to one over two sinh. For the position matrix we must sum products of Hermite functions, weighted by Boltzmann factors. We quote the known result. It is again a Gaussian, in the sum and in the difference of the two positions. The sum term is controlled by tanh, and the difference term by its inverse, coth. On the diagonal the two positions are equal. Then the probability density of the position is a Gaussian centred at zero. Its variance is h bar over two m omega, times coth of half beta h bar omega. At low temperature the coth tends to one, and we see the ground state wave function squared. At high temperature the variance grows to k T over m omega squared, the classical value. In between, the curve widens smoothly. The variance always equals the mean energy over m omega squared. Momentum behaves in the same way, because the Hamiltonian is symmetric between q and p.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 still(),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 [Create(ax.g)],
                 FadeIn(a5[0]),
                 [Create(c0), FadeIn(l0)],
                 [Create(c2), FadeIn(l2)],
                 [Create(c1), FadeIn(l1)],
                 hl(a5),
                 FadeIn(sw))

    def sc12b_coherence(self):
        h = sec("What the oscillator matrix looks like")
        def heat(u, x0):
            g = VGroup()
            n = 29
            qs = np.linspace(-3, 3, n)
            t, c = np.tanh(u / 2), 1 / np.tanh(u / 2)
            for i, a in enumerate(qs):
                for j, b in enumerate(qs):
                    v = np.exp(-((a + b) ** 2 * t + (a - b) ** 2 * c) / 4)
                    if v > 0.04:
                        g.add(Square(side_length=0.13, stroke_width=0).set_fill(GLD, float(v)).move_to(P2(x0 + 0.13 * (i - 14), 0.3 + 0.13 * (j - 14))))
            return g
        cold = heat(5.0, -3.7)
        hot = heat(0.35, 3.7)
        fr = VGroup(*[Square(side_length=3.8, color=GREY_B).move_to(P2(x, 0.3)) for x in (-3.7, 3.7)])
        t1 = N("cold: beta hbar omega = 5", (-3.7, 2.6), EC, 24)
        t2 = N("hot: beta hbar omega = 0.35", (3.7, 2.6), BC, 24)
        d = N("horizontal q, vertical q'", (0, 0.3), GREY_B, 20, 3.0)
        a1 = E(r"\rho(q,q')\to\phi_0(q)\,\phi_0(q')", (-3.7, -2.3), 34, EC)
        a2 = E(r"\text{narrow in }q-q':\ \text{nearly classical}", (3.7, -2.3), 30, BC)
        n = N("off diagonal width = quantum coherence length", (0, -3.3), GLD, 24, 12)
        self.nar("It helps to see the whole matrix as a picture, with q across and q prime up. Brightness shows the size of each element, computed from the formula. In the cold case the blob is round. Then the matrix splits into a function of q times the same function of q prime. That is exactly the pure ground state. In the hot case the blob is a thin ridge along the diagonal. Many positions are likely, but there is little coherence between different ones. So heating stretches the diagonal and squeezes the off diagonal width.",
                 [FadeIn(h), Create(fr), FadeIn(d)],
                 still(),
                 [FadeIn(cold), FadeIn(t1)],
                 FadeIn(a1),
                 hl(a1, EC),
                 [FadeIn(hot), FadeIn(t2)],
                 FadeIn(a2),
                 FadeIn(n))

    def sc13_identical(self):
        h = sec("Identical particles")
        a = levels(-6.4, [-1.0, 0.4, 1.8], 2.0)
        al = VGroup(*[E(s, (-6.75, y), 28) for s, y in [("a", -1.0), ("b", 0.4), ("c", 1.8)]])
        b1 = ball(-5.9, -1.0, BC)
        b2 = ball(-5.0, 0.4, EC)
        n1 = E("1", (-5.9, -0.6), 26, BC)
        n2 = E("2", (-5.0, 0.8), 26, EC)
        a1 = E(r"\psi=u_a(1)\,u_b(2)", (-5.4, -2.1), 32)
        c1 = E(r"\hat P\,\psi=u_a(2)\,u_b(1)", (-5.4, -3.0), 32)
        q1 = E(r"|\psi(1,2)|^2=|\psi(2,1)|^2", (1.0, 2.5), 36, GLD)
        s = E(r"\psi_S=\tfrac{1}{\sqrt2}\big[u_a(1)u_b(2)+u_a(2)u_b(1)\big]", (1.4, 1.35), 34, GF)
        an = E(r"\psi_A=\tfrac{1}{\sqrt2}\big[u_a(1)u_b(2)-u_a(2)u_b(1)\big]", (1.4, 0.2), 34, BC)
        det = E(r"\psi_A=\frac{1}{\sqrt{N!}}\det\big[u_i(j)\big]", (1.4, -1.0), 34)
        pauli = E(r"a=b\ \Rightarrow\ \psi_A=0\quad\text{(Pauli exclusion)}", (1.4, -2.1), 34, BC)
        bos = N("symmetric: bosons, integer spin (photons, helium-4)", (1.5, -2.85), GF, 21, 11.0)
        fer = N("antisymmetric: fermions, half odd integer spin (electrons, helium-3)", (1.5, -3.45), BC, 21, 11.0)
        self.nar("Now take N particles of the same kind that do not interact. The Hamiltonian is a sum of one particle terms. So a product of one particle wave functions solves the Schrodinger equation. Here particle one is in state a and particle two is in state b. Classically, swapping the labels gives a new, different microstate. Quantum mechanically identical particles carry no labels at all. So no measurable probability may change when we exchange two of them. The wave function can therefore change at most by a phase, and in three dimensions only two cases occur. Either it stays the same, and we call it symmetric. We build it by adding all the permuted products. Or it changes sign under every exchange, and we call it antisymmetric. For N particles this is a determinant, called the Slater determinant. If two particles are put in the same state, two rows coincide and the wave function vanishes. That is the Pauli exclusion principle. Particles with symmetric wave functions are called bosons, and they have integer spin. Particles with antisymmetric ones are called fermions, with half odd integer spin.",
                 [FadeIn(h), Create(a), FadeIn(al)],
                 still(),
                 FadeIn(a1),
                 [FadeIn(b1), FadeIn(b2), FadeIn(n1), FadeIn(n2)],
                 [FadeIn(c1), ApplyMethod(n1.move_to, P2(-5.0, 0.8)), ApplyMethod(n2.move_to, P2(-5.9, -0.6))],
                 [FadeOut(n1), FadeOut(n2), ApplyMethod(b1.set_color, GLD), ApplyMethod(b2.set_color, GLD)],
                 FadeIn(q1),
                 still(),
                 FadeIn(s),
                 still(),
                 FadeIn(an),
                 FadeIn(det),
                 FadeIn(pauli),
                 still(),
                 FadeIn(bos),
                 FadeIn(fer))

    def sc14_counting(self):
        h = sec("Counting states: two particles, two levels")
        heads = VGroup(*[N(s, (x, 2.6), c, 25) for s, x, c in [("classical (labels)", -4.6, GREY_B), ("bosons", 0.0, GF), ("fermions", 4.6, BC)]])

        def st(x, y, lo, hi, col, labels=None):
            g = VGroup(levels(x - 0.7, [y - 0.22, y + 0.22], 1.4))
            pos = [(x - 0.25, y - 0.22)] * lo + [(x - 0.25, y + 0.22)] * hi
            if lo == 2:
                pos = [(x - 0.3, y - 0.22), (x + 0.3, y - 0.22)]
            if hi == 2:
                pos = [(x - 0.3, y + 0.22), (x + 0.3, y + 0.22)]
            if lo == 1 and hi == 1:
                pos = [(x - 0.3, y - 0.22), (x + 0.3, y + 0.22)]
            for i, (px, py) in enumerate(pos):
                g.add(ball(px, py, col, 0.13))
                if labels:
                    g.add(Text(labels[i], font_size=20, color=BLACK).move_to(P2(px, py)))
            return g
        cl = VGroup(st(-4.6, 1.6, 2, 0, WHITE, "12"), st(-4.6, 0.55, 1, 1, WHITE, "12"), st(-4.6, -0.5, 1, 1, WHITE, "21"), st(-4.6, -1.55, 0, 2, WHITE, "12"))
        bo = VGroup(st(0, 1.6, 2, 0, GF), st(0, 0.55, 1, 1, GF), st(0, -0.5, 0, 2, GF))
        fe = VGroup(st(4.6, 0.55, 1, 1, BC))
        n1 = E(r"4\ \text{states}", (-4.6, -2.4), 32)
        n2 = E(r"3\ \text{states}", (0, -2.4), 32, GF)
        n3 = E(r"1\ \text{state}", (4.6, -2.4), 32, BC)
        z = E(r"Z_2^{\text{Bose, Fermi}}(\beta)=\tfrac12\Big[Z_1(\beta)^2\pm Z_1(2\beta)\Big],\qquad Z_1(\beta)=\sum_{\text{levels}}e^{-\beta\varepsilon}", (0, -3.35), 32, GLD, 12)
        self.nar("The effect on counting is dramatic, even for two particles and two levels. With labelled particles there are four states. Both can be low, both can be high, or they can be split in two ways. For bosons the two split states are one and the same, so there are three. For fermions the two particles may not share a level, so only one state is left. The same counting works for any set of levels. Square the one particle partition function, and every distinct pair is counted twice. Every doubled state is counted once, although it should survive whole for bosons and vanish for fermions. Adding or subtracting the sum over doubled states fixes this. That sum is the one particle partition function at twice beta. Halving then gives the exact two particle result for both statistics.",
                 [FadeIn(h), FadeIn(heads)],
                 [FadeIn(cl[0]), FadeIn(cl[3]), FadeIn(n1)],
                 [FadeIn(cl[1]), FadeIn(cl[2])],
                 [FadeIn(bo), FadeIn(n2)],
                 [FadeIn(fe), FadeIn(n3)],
                 still(),
                 FadeIn(z),
                 still(),
                 still(),
                 hl(z),
                 still())

    def sc15_nparticle(self):
        h = sec("The density matrix of N free particles")
        a1 = E(r"\Psi_{\mathbf k}(1,\dots,N)=\frac{1}{\sqrt{N!}}\sum_P\delta_P\,u_{\mathbf k_1}(P1)\cdots u_{\mathbf k_N}(PN)", (0, 2.6), 32, w=12)
        a2 = E(r"\delta_P=1\ \text{(bosons)},\qquad\delta_P=\pm1\ \text{by parity of }P\ \text{(fermions)}", (0, 1.7), 28, GREY_B, 12)
        a3 = E(r"\langle1\dots N|e^{-\beta\hat H}|1\dots N\rangle=\frac{1}{N!\,\lambda^{3N}}\sum_P\delta_P\,f(P1-1)\cdots f(PN-N)", (0, 0.6), 32, GLD, 12)
        a4 = E(r"f(\mathbf r)=e^{-\pi r^2/\lambda^2},\qquad f(0)=1", (0, -0.5), 34)
        a5 = E(r"\sum_P=1\ \pm\sum_{i<j}f_{ij}^2\ +\sum_{i<j<k}f_{ij}f_{jk}f_{ki}\ \pm\dots", (0, -1.6), 34, GF, 12)
        a6 = E(r"\text{classical limit }n\lambda^3\ll1:\quad Q_N\simeq\frac{V^N}{N!\,\lambda^{3N}}", (0, -2.7), 34, w=12)
        t = N("the 1/N! of Gibbs is now derived, not inserted by hand", (0, -3.5), GLD, 22, 12)
        self.nar("Now build the canonical density matrix for N free particles in a box. The one particle states are plane waves with wave vectors k. The properly symmetrised state is a sum over all N factorial permutations P of the coordinates. Each term carries a sign, which is always plus for bosons, and follows the parity of P for fermions. Insert these states, and sum the Boltzmann factors over all wave vectors. Each sum gives the same Gaussian as before. The result is a sum over permutations of products of Gaussians f, each linking a particle to its partner. The first term is the identity permutation, where every factor equals one. Next come single pair exchanges. Each gives f squared for that pair, with a plus sign for bosons and a minus sign for fermions. Then come exchanges of three, and longer cycles. When particles are much farther apart than lambda, all exchange terms are negligible. The partition function then reduces to V to the N over N factorial lambda to the three N. That is the classical ideal gas, with the Gibbs factor one over N factorial built in. The test for classical behaviour is n lambda cubed much less than one, where n is the number density.",
                 [FadeIn(h), still()],
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a4),
                 FadeIn(a3),
                 hl(a4),
                 FadeIn(a5[0]),
                 hl(a5, GF),
                 still(),
                 still(),
                 FadeIn(a6),
                 FadeIn(t),
                 hl(a6))

    def sc16_degeneracy(self):
        h = sec("When is a gas degenerate?")
        rows = [("air at 300 K", r"n\lambda^3\approx 2\times10^{-7}", EC, "classical"),
                ("electrons in copper, 300 K", r"n\lambda^3\approx 7\times10^{3}", BC, "strongly quantum"),
                ("liquid helium-4 near 2 K", r"n\lambda^3\sim 5", GF, "quantum")]
        g = VGroup()
        for i, (s, f, c, v) in enumerate(rows):
            y = 1.9 - 1.3 * i
            g.add(VGroup(N(s, (-4.3, y), WHITE, 24), E(f, (0.3, y), 36, c), N(v, (4.6, y), c, 24)))
        cr = E(r"n\lambda^3\ll1\ \text{classical},\qquad n\lambda^3\gtrsim1\ \text{degenerate}", (0, -2.3), 38, GLD, 12)
        w = E(r"\lambda\propto\frac{1}{\sqrt{mT}}", (0, -3.3), 34)
        self.nar("This single number, n lambda cubed, decides whether quantum statistics matters. It is roughly the number of particles inside one thermal wavelength cube. For air at room temperature it is about two ten millionths, so classical physics is excellent. For the conduction electrons in copper it is in the thousands, even at room temperature. Electrons are so light that their wavelength is large, and their density is high. For liquid helium near two kelvin it is larger than one. A gas with n lambda cubed of order one or more is called degenerate. Low temperature, high density and small mass all push a system that way.",
                 [FadeIn(h), still()],
                 still(),
                 FadeIn(g[0]),
                 FadeIn(g[1]),
                 hl(g[1][1], BC),
                 FadeIn(g[2]),
                 FadeIn(cr),
                 FadeIn(w))

    def sc17_statpot(self):
        h = sec("Correlations without forces")
        a1 = E(r"\langle\mathbf r_1\mathbf r_2|\hat\rho|\mathbf r_1\mathbf r_2\rangle\simeq\frac{1}{V^2}\Big(1\pm e^{-2\pi r_{12}^2/\lambda^2}\Big)", (-3.4, 2.4), 34)
        ax = Ax(-5.9, -0.9, 4.8, 2.3, (0, 2), (0, 2.2), r"r/\lambda", r"V^2\rho", xt=(1,), yt=(1, 2))
        cb = ax.curve(lambda r: 1 + np.exp(-2 * np.pi * r * r), GF)
        cf = ax.curve(lambda r: 1 - np.exp(-2 * np.pi * r * r), BC)
        cl = DashedLine(ax.pt(0, 1), ax.pt(2, 1), color=GREY_B)
        lb = N("bosons bunch", (-2.3, 0.9), GF, 22)
        lf = N("fermions avoid", (-2.3, -0.3), BC, 22)
        a2 = E(r"v_s(r)=-kT\ln\Big(1\pm e^{-2\pi r^2/\lambda^2}\Big)", (3.4, 2.4), 34, GLD)
        ax2 = Ax(1.2, 0.0, 4.8, 1.5, (0.0, 1.5), (-1.0, 2.0), r"r/\lambda", r"v_s/kT")
        vb = ax2.curve(lambda r: -np.log(1 + np.exp(-2 * np.pi * r * r)), GF)
        vf = ax2.curve(lambda r: -np.log(max(1 - np.exp(-2 * np.pi * r * r), 1e-6)), BC, 0.153, 1.5)
        z = ax2.pt(0, 0)
        zl = DashedLine(z, ax2.pt(1.5, 0), color=GREY_B)
        b1 = E(r"\text{classical gas with pair factor }1+f_M,\quad f_M=e^{-\beta v_s}-1", (0, -1.9), 30, w=12)
        b2 = E(r"\frac{PV}{NkT}\simeq1+nB_2,\qquad B_2=-\tfrac12\int f_M\,d^3r=\mp\frac{\lambda^3}{2^{5/2}}", (0, -3.0), 36, GF, 12)
        self.nar("Identical particles are correlated even without any force between them. Take just two particles, and keep the identity and the single exchange. The probability of finding them a distance r apart is then changed by a Gaussian factor. For bosons it is enhanced, up to twice the classical value at contact. For fermions it is suppressed, and it vanishes at contact. We can mimic this with a classical gas that has a fictitious pair potential. Choose it so that its Boltzmann factor equals that correction. It is attractive for bosons, repulsive for fermions, and short ranged, of order lambda. Remember that this is a bookkeeping device and not a real force. It is very useful at high temperature. A weakly interacting classical gas has a first correction called the second virial coefficient, B two. It is minus one half the integral of the Boltzmann factor minus one. For our Gaussian the integral is elementary. So the pressure of a Bose gas is slightly lowered, and that of a Fermi gas slightly raised.",
                 [FadeIn(h), still()],
                 [FadeIn(a1), Create(ax.g), Create(cl)],
                 [still()],
                 [Create(cb), FadeIn(lb)],
                 [Create(cf), FadeIn(lf)],
                 still(),
                 FadeIn(a2),
                 [Create(ax2.g), Create(zl), Create(vb), Create(vf)],
                 still(),
                 still(),
                 FadeIn(b1),
                 FadeIn(b2[0]),
                 still(),
                 hl(b2, GF))

    def sc18_cells(self):
        h = sec("The ideal quantum gas, counted in cells")
        ax = Ax(-6.2, -0.1, 12.0, 0.01, (0, 12), (0, 1), r"\varepsilon", "")
        ticks = VGroup()
        rng = np.random.RandomState(2)
        for i in range(60):
            ticks.add(Line(P2(-6.0 + 0.195 * i, 0.55), P2(-6.0 + 0.195 * i, 1.15), color=GREY_B, stroke_width=2))
        br = VGroup(*[Rectangle(width=2.25, height=0.95, color=c, stroke_width=4).move_to(P2(-4.85 + 2.34 * i, 0.85)) for i, c in enumerate([EC, GF, RHO, PHI, BC])])
        cl = VGroup(*[E(r"g_%d,\,n_%d" % (i + 1, i + 1), (br[i].get_x(), 1.8), 30, br[i].get_color()) for i in range(5)])
        line = Line(P2(-6.2, 0.45), P2(6.0, 0.45), color=GREY_B)
        e = E(r"\varepsilon\ \longrightarrow", (5.6, -0.1), 30)
        a1 = E(r"\text{cell }i:\quad g_i\ \text{levels near }\varepsilon_i,\quad n_i\ \text{particles}", (0, 2.7), 34, w=12)
        a2 = E(r"\sum_in_i=N,\qquad\sum_in_i\varepsilon_i=E", (0, -1.1), 36, GLD)
        a3 = E(r"\Omega(N,V,E)=\sum_{\{n_i\}}{}'\;\prod_i w(i)", (0, -2.3), 40)
        a4 = N("w(i) = number of ways to place the particles of cell i in its levels", (0, -3.3), GREY_B, 22, 12)
        self.nar("We now find the equilibrium of an ideal quantum gas, first in the microcanonical ensemble. In a large box the single particle levels are extremely dense. So we group neighbouring levels into cells. Cell i holds g i levels, all with energy close to epsilon i. Suppose n i particles sit in that cell. Both g i and n i are taken to be large. The total particle number and total energy are fixed. For each set of numbers n i, let w of i count the distinct ways to fill cell i. The number of microstates is the sum, over allowed sets, of the product of those factors. Everything now depends on the statistics, through w of i.",
                 [FadeIn(h), Create(line)],
                 [FadeIn(ticks), FadeIn(e)],
                 Create(br),
                 [FadeIn(cl), FadeIn(a1)],
                 still(),
                 still(),
                 FadeIn(a2),
                 FadeIn(a4),
                 FadeIn(a3),
                 still())

    def sc19_ways(self):
        h = sec("Counting one cell: Bose, Fermi, Boltzmann")
        # Bose: stars and bars
        t1 = N("bosons: n particles, g - 1 partitions, in a row", (-3.4, 2.6), GF, 24)
        items = "ssbsbbsss"
        seq = VGroup()
        for i, ch in enumerate(items):
            x = -6.0 + 0.55 * i
            seq.add(Dot(P2(x, 1.7), radius=0.14, color=GF) if ch == "s" else Line(P2(x, 1.35), P2(x, 2.05), color=GLD, stroke_width=6))
        ex = N("here n = 6, g = 4: levels hold 2, 1, 0, 3", (-3.4, 0.85), GREY_B, 21, 8.0)
        w1 = E(r"w_{BE}=\frac{(n_i+g_i-1)!}{n_i!\,(g_i-1)!}", (3.4, 1.9), 40, GF)
        t2 = N("fermions: choose which n of the g levels are occupied", (-3.4, -0.1), BC, 24)
        boxes = VGroup(*[box((-6.0 + 0.62 * i, -0.95), 0.55, 0.55) for i in range(8)])
        fd = VGroup(*[ball(-6.0 + 0.62 * i, -0.95, BC, 0.15) for i in (0, 2, 3, 6)])
        w2 = E(r"w_{FD}=\frac{g_i!}{n_i!\,(g_i-n_i)!}", (3.4, -0.5), 40, BC)
        t3 = N("Maxwell-Boltzmann: each particle picks any level, divide by n!", (-3.4, -2.2), RHO, 24)
        w3 = E(r"w_{MB}=\frac{g_i^{\,n_i}}{n_i!}", (3.4, -2.4), 40, RHO)
        ex2 = E(r"g=4,\ n=2:\qquad w_{BE}=10,\quad w_{FD}=6,\quad w_{MB}=8", (0, -3.4), 34, GLD, 12)
        self.nar("Start with bosons. Any number may occupy a level, and only the occupation numbers matter. Draw the n particles as dots, and separate the g levels with g minus one bars. Every arrangement of dots and bars in a row is exactly one filling. In this picture the four levels hold two, one, zero and three particles. So we count the arrangements of all the symbols, and divide by the orderings of identical dots and identical bars. For fermions each level holds at most one particle. We only choose which n of the g levels are filled, which is a binomial coefficient. The old classical count lets every labelled particle pick any level, and then divides by n factorial. It is not a true count of states, but it is the classical limit. For two particles in four levels the three answers are ten, six and eight. When g is much larger than n, all three agree.",
                 [FadeIn(h), FadeIn(t1)],
                 still(),
                 FadeIn(seq[0:9]),
                 hl(seq, GREY_B),
                 FadeIn(ex),
                 FadeIn(w1),
                 [FadeIn(t2), Create(boxes)],
                 [FadeIn(fd), FadeIn(w2)],
                 [FadeIn(t3), FadeIn(w3)],
                 still(),
                 FadeIn(ex2),
                 still())

    def sc20_maximise(self):
        h = sec("The most probable distribution")
        a1 = E(r"S=k\ln\Omega\simeq k\ln W\{n_i^*\},\qquad W=\prod_iw(i)", (0, 2.6), 36, w=12)
        a2 = E(r"\delta\Big[\ln W-\alpha\sum_in_i-\beta\sum_in_i\varepsilon_i\Big]=0", (0, 1.55), 36, GLD)
        a3 = E(r"\ln x!\simeq x\ln x-x,\qquad a=-1\ \text{(BE)},\ \ a=+1\ \text{(FD)},\ \ a\to0\ \text{(MB)}", (0, 0.5), 30, GREY_B, 12)
        a4 = E(r"\ln W\simeq\sum_i\Big[n_i\ln\Big(\frac{g_i}{n_i}-a\Big)-\frac{g_i}{a}\ln\Big(1-a\frac{n_i}{g_i}\Big)\Big]", (0, -0.65), 34, w=12)
        a5 = E(r"\ln\Big(\frac{g_i}{n_i^*}-a\Big)=\alpha+\beta\varepsilon_i", (-3.3, -1.95), 34)
        a6 = E(r"\frac{n_i^*}{g_i}=\frac{1}{e^{\alpha+\beta\varepsilon_i}+a}", (3.2, -1.95), 40, GF)
        a7 = E(r"\beta=\frac{1}{kT},\qquad\alpha=-\frac{\mu}{kT}", (0, -3.2), 36, GLD)
        self.nar("For a large system, the sum for Omega is dominated by its largest term. So the entropy is k times the logarithm of the biggest product W. We maximise it while keeping the particle number and energy fixed, using two multipliers, alpha and beta. Use Stirling's formula for the factorials. All three statistics then fit one formula, with a number a that is minus one, plus one, or zero. Differentiate with respect to one n i. The extra terms cancel, and we get a very simple condition. Solving it gives the mean number of particles per level. It is one over the exponential of alpha plus beta epsilon, plus a. Comparing with thermodynamics identifies beta as one over k T, and alpha as minus mu over k T.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3[0]),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 still(),
                 FadeIn(a6),
                 [FadeIn(a7), hl(a6, GF)])

    def sc21_entropy(self):
        h = sec("The entropy of a quantum gas")
        a1 = E(r"\bar n=\frac{n_i^*}{g_i},\qquad\text{upper sign Bose, lower sign Fermi}", (0, 2.6), 34, w=12)
        a2 = E(r"S=k\sum_ig_i\Big[-\bar n\ln\bar n\ \pm(1\pm\bar n)\ln(1\pm\bar n)\Big]", (0, 1.3), 40, GLD, 12)
        ax = Ax(-6.0, -3.0, 5.0, 3.0, (0, 2), (0, 2.0), r"\bar n", r"S/kg", xt=(1,), yt=(1,))
        cb = ax.curve(lambda n: (1 + n) * np.log(1 + n) - n * np.log(n) if n > 0 else 0, GF)
        cf = ax.curve(lambda n: -n * np.log(n) - (1 - n) * np.log(1 - n) if 0 < n < 1 else 0, BC, 0, 1)
        lb = N("Bose", (-2.9, -0.25), GF, 24)
        lf = N("Fermi", (-2.6, -2.2), BC, 24)
        b1 = E(r"\text{a single fermion level: }p(0)=1-\bar n,\ \ p(1)=\bar n", (3.3, -0.3), 30, BC)
        b2 = E(r"-\sum_np(n)\ln p(n)=-\bar n\ln\bar n-(1-\bar n)\ln(1-\bar n)", (3.3, -1.4), 30)
        b3 = N("entropy = missing information about each level, added over all levels", (3.3, -2.7), GF, 23)
        self.nar("Putting the best occupations back into log W gives the entropy. It has a neat form in terms of the mean occupation n bar of each level. The upper sign is for bosons and the lower sign for fermions. It depends only on how full each level is. For fermions it vanishes when a level is empty or full, because then nothing is uncertain. For bosons it keeps growing with n bar. There is a second way to read this formula. A single fermion level is empty with probability one minus n bar, and occupied with probability n bar. Its missing information, minus the sum of p log p, reproduces the bracket exactly. The same is true for bosons, using the distribution we find shortly. So the entropy of the gas is the sum of independent contributions from all the levels.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 [Create(ax.g)],
                 [Create(cf), FadeIn(lf)],
                 [Create(cb), FadeIn(lb)],
                 still(),
                 FadeIn(b1),
                 FadeIn(b2),
                 still(),
                 FadeIn(b3))

    def sc22_grand(self):
        h = sec("The easy route: canonical and grand canonical")
        a1 = E(r"Q_N(V,T)=\sum_{\{n_\varepsilon\}}{}'\;g\{n_\varepsilon\}\,e^{-\beta\sum_\varepsilon n_\varepsilon\varepsilon},\qquad\sum_\varepsilon n_\varepsilon=N", (0, 2.6), 32, w=12)
        a2 = E(r"\mathcal Q=\sum_{N=0}^\infty z^NQ_N=\prod_\varepsilon\sum_{n}\big(ze^{-\beta\varepsilon}\big)^{n}", (0, 1.4), 36, GLD, 12)
        b1 = E(r"\text{Bose: }n=0,1,2,\dots:\quad\mathcal Q=\prod_\varepsilon\frac{1}{1-ze^{-\beta\varepsilon}}", (0, 0.25), 32, GF, 12)
        b2 = E(r"\text{Fermi: }n=0,1:\quad\mathcal Q=\prod_\varepsilon\big(1+ze^{-\beta\varepsilon}\big)", (0, -0.75), 32, BC, 12)
        a3 = E(r"\frac{PV}{kT}=\ln\mathcal Q=\frac1a\sum_\varepsilon\ln\big(1+aze^{-\beta\varepsilon}\big)", (0, -1.85), 36, w=12)
        a4 = E(r"N=\sum_\varepsilon\frac{1}{z^{-1}e^{\beta\varepsilon}+a},\qquad E=\sum_\varepsilon\frac{\varepsilon}{z^{-1}e^{\beta\varepsilon}+a}", (0, -3.1), 36, GF, 12)
        self.nar("There is a much quicker route that needs no cells. In the canonical ensemble we sum over all sets of occupation numbers with total N. The weight g of a set is one for bosons, and one or zero for fermions. The constraint of fixed N makes that sum awkward. In the grand canonical ensemble the constraint disappears. We sum over all N, weighted by z to the N, and every level becomes independent. The sum then factorises into one small sum for each level. For bosons it is a geometric series, which needs z e to the minus beta epsilon to be below one. For fermions it has only two terms. The same method works for any other limit on the occupation, by summing exactly the allowed values. Both cases combine into one formula for P V over k T, with the same number a. Differentiating with respect to mu gives N, and with respect to beta gives the energy. The occupations are exactly those found by maximising the entropy.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(a2[0]),
                 hl(a2),
                 still(),
                 FadeIn(b1),
                 FadeIn(b2),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 hl(a4, GF))

    def sc23_occupation(self):
        h = sec("Mean occupation numbers")
        ax = Ax(-6.0, -2.7, 7.0, 4.7, (-3, 4), (0, 3.0), r"x=(\varepsilon-\mu)/kT", r"\langle n\rangle", xt=(-2, -1, 1, 2, 3), yt=(1, 2, 3))
        be = ax.curve(lambda x: min(1 / (np.exp(x) - 1), 3.0), GF, 0.27, 4)
        fd = ax.curve(lambda x: 1 / (np.exp(x) + 1), BC)
        mb = ax.curve(lambda x: min(np.exp(-x), 3.0), RHO, -np.log(3.0), 4)
        lb = N("Bose-Einstein", (-1.2, 1.6), GF, 24)
        lf = N("Fermi-Dirac", (-4.6, -0.6), BC, 24)
        lm = N("Maxwell-Boltzmann", (-5.2, 1.6), RHO, 24)
        a1 = E(r"\langle n_\varepsilon\rangle=\frac{1}{e^{(\varepsilon-\mu)/kT}+a}", (4.2, 1.5), 38, GLD, 5.0)
        a2 = E(r"\text{Bose: }\mu<\varepsilon_{\min}", (4.2, 0.2), 32, GF)
        a3 = E(r"\text{Fermi: }\langle n\rangle\le1", (4.2, -0.8), 32, BC)
        a4 = E(r"\langle n\rangle\ll1:\ \text{all agree}", (4.2, -1.8), 32, RHO)
        self.nar("Let us look at the three mean occupations together. The horizontal axis is the energy measured from the chemical potential, in units of k T. The Fermi function never exceeds one, and it passes through one half at the chemical potential. The Bose function blows up as the energy approaches mu. So for bosons the chemical potential must stay below the lowest level. The classical curve is a plain exponential. Far to the right, where the occupation is tiny, the three curves merge. That happens for every level when the gas is dilute and hot, with z much less than one. So quantum statistics matters when some levels are likely to be occupied more than rarely.",
                 [FadeIn(h), Create(ax.g)],
                 FadeIn(a1),
                 [Create(fd), FadeIn(lf), FadeIn(a3)],
                 [Create(be), FadeIn(lb)],
                 FadeIn(a2),
                 [Create(mb), FadeIn(lm)],
                 FadeIn(a4),
                 still(),
                 still())

    def sc24_fluct(self):
        h = sec("Fluctuations of the occupation numbers")
        a1 = E(r"\langle n^2\rangle-\langle n\rangle^2=\Big(z\frac{\partial}{\partial z}\Big)\langle n\rangle=kT\,\frac{\partial\langle n\rangle}{\partial\mu}", (0, 2.6), 36, w=12)
        a2 = E(r"\operatorname{var}n=\langle n\rangle\big(1-a\langle n\rangle\big)", (0, 1.4), 40, GLD)
        a3 = E(r"\frac{\operatorname{var}n}{\langle n\rangle^2}=\frac{1}{\langle n\rangle}-a", (0, 0.2), 40, GF)
        heads = VGroup(*[N(s, (x, -0.9), c, 25) for s, x, c in [("Bose", -4.5, GF), ("Fermi", 0.0, BC), ("classical", 4.5, RHO)]])
        r = VGroup(*[E(s, (x, -1.9), 36, c, 4.2) for s, x, c in [(r"\frac1{\langle n\rangle}+1", -4.5, GF), (r"\frac1{\langle n\rangle}-1", 0.0, BC), (r"\frac1{\langle n\rangle}", 4.5, RHO)]])
        t = VGroup(*[N(s, (x, -3.1), GREY_B, 21, 4.2) for s, x in [("stays of order one: bunching", -4.5), ("vanishes for a full level", 0.0), ("independent particles", 4.5)]])
        self.nar("The mean is not the whole story, so we ask how much an occupation number fluctuates. Each level is independent, with its own small partition function. Differentiating its logarithm with respect to z gives the mean, and differentiating once more gives the variance. So the variance is k T times the rate at which the mean occupation changes with mu. Carrying out the derivative gives a compact answer. The variance is the mean times one minus a times the mean. Divide by the mean squared to get the relative variance. For classical particles it is one over the mean, which is ordinary counting noise. For bosons there is an extra one, so the relative noise never disappears, however full the level. For fermions there is a minus one. A level that is certainly full does not fluctuate at all.",
                 [FadeIn(h), still()],
                 still(),
                 still(),
                 FadeIn(a1),
                 still(),
                 [FadeIn(a2), hl(a2)],
                 FadeIn(a3),
                 [FadeIn(heads[2]), FadeIn(r[2]), FadeIn(t[2])],
                 [FadeIn(heads[0]), FadeIn(r[0]), FadeIn(t[0])],
                 [FadeIn(heads[1]), FadeIn(r[1])],
                 FadeIn(t[1]))

    def sc25_prob(self):
        h = sec("The probability of n particles in one level")
        xs = np.arange(0, 7)
        nbar = 1.5
        pb = [nbar ** n / (1 + nbar) ** (n + 1) for n in xs]
        pm = [np.exp(-0.8) * 0.8 ** n / factorial(int(n)) for n in xs]
        pmb = [np.exp(-nbar) * nbar ** n / factorial(int(n)) for n in xs]
        pf = [0.3, 0.7]
        a1 = Ax(-6.4, -0.6, 3.4, 2.4, (-0.6, 6.6), (0, 0.8), "n", "p(n)", xt=(0, 2, 4, 6), yt=(0.4,))
        a2 = Ax(-1.7, -0.6, 3.4, 2.4, (-0.6, 6.6), (0, 0.8), "n", "p(n)", xt=(0, 2, 4, 6), yt=(0.4,))
        a3 = Ax(3.0, -0.6, 3.4, 2.4, (-0.6, 6.6), (0, 0.8), "n", "p(n)", xt=(0, 2, 4, 6), yt=(0.4,))
        b1 = a1.bars(xs, pb, GF)
        b2 = a2.bars([0, 1], pf, BC)
        b3 = a3.bars(xs, pmb, RHO)
        t1 = N("Bose, mean 1.5: geometric", (-4.6, 2.6), GF, 22, 4.2)
        t2 = N("Fermi, mean 0.7", (0.1, 2.6), BC, 22, 4.2)
        t3 = N("classical, mean 1.5: Poisson", (4.6, 2.6), RHO, 22, 5.0)
        f1 = E(r"p(n)=\frac{\bar n^{\,n}}{(\bar n+1)^{n+1}}", (-4.6, -2.1), 36, GF, 4.2)
        f2 = E(r"p(1)=\bar n,\ \ p(0)=1-\bar n", (0.1, -2.1), 32, BC, 4.2)
        f3 = E(r"p(n)=\frac{\bar n^{\,n}}{n!}e^{-\bar n}", (4.8, -2.1), 36, RHO, 4.2)
        f4 = E(r"\text{in every case }\ p(n)\propto(\text{weight of }n)\times\big(ze^{-\beta\varepsilon}\big)^n", (0, -3.35), 30, GREY_B, 12)
        self.nar("We can even find the full probability of having n particles in a given level. It is proportional to the term with n particles in that level's own sum. For bosons the terms form a geometric series. So the most likely occupation is always zero, even when the mean is large. The long tail is what makes the fluctuations so big. For fermions there are only two possibilities, empty or occupied. For classical particles the weight carries one over n factorial, and the result is a Poisson distribution. It peaks near its mean, and is much narrower than the Bose one. These bar charts are computed from the three formulas.",
                 [FadeIn(h), Create(a1.g), Create(a2.g), Create(a3.g)],
                 FadeIn(f4),
                 [FadeIn(b1), FadeIn(t1), FadeIn(f1)],
                 hl(b1[0], GLD),
                 still(),
                 [FadeIn(b2), FadeIn(t2), FadeIn(f2)],
                 [FadeIn(b3), FadeIn(t3), FadeIn(f3)],
                 still(),
                 still())

    def sc25b_expand(self):
        h = sec("Spin, and a check of the dilute limit")
        a1 = E(r"\text{spin }s:\ \text{each momentum state comes }g=2s+1\ \text{times}", (0, 2.6), 34, w=12)
        a2 = E(r"\sum_\varepsilon\ \to\ g\,\frac{V}{h^3}\int d^3p", (0, 1.5), 36, GLD)
        a3 = E(r"\frac{P}{kT}=\frac{g}{\lambda^3}\Big(z\pm\frac{z^2}{2^{5/2}}+\dots\Big),\qquad n=\frac{g}{\lambda^3}\Big(z\pm\frac{z^2}{2^{3/2}}+\dots\Big)", (0, 0.1), 34, w=12)
        a4 = E(r"\frac{P}{nkT}=1\mp\frac{1}{2^{5/2}}\,\frac{n\lambda^3}{g}+\dots\qquad(\text{upper: Bose})", (0, -1.4), 38, GF, 12)
        t = N("the same coefficient as the statistical potential gave: two routes agree", (0, -2.8), GLD, 24, 12)
        self.nar("Two final points. First, spin. A particle of spin s has two s plus one internal states, each with the same energy. So every momentum state can be used that many times. We just multiply all the sums by this number g. Second, a check. For small z, expand the logarithm and integrate over momentum. Both the pressure and the density become power series in z, with the sign of the second term set by the statistics. Eliminate z between them. The first correction to the classical gas law comes out with coefficient two to the minus five halves. It is exactly what the statistical potential gave, by a completely different route. With more spin states each one is less crowded, so the correction is smaller.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(a1),
                 still(),
                 hl(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 hl(a4, GF),
                 FadeIn(t),
                 still())

    def sc26_worked(self):
        h = sec("Worked example: two particles, levels 0 and eps")
        a0 = E(r"x=e^{-\beta\varepsilon},\qquad\text{two particles, levels }0\text{ and }\varepsilon", (0, 2.6), 34, w=12)
        rows = [("bosons", r"Z=1+x+x^2", r"\langle E\rangle=\varepsilon\,\frac{x+2x^2}{1+x+x^2}", GF),
                ("fermions (one spin state)", r"Z=x", r"\langle E\rangle=\varepsilon", BC),
                ("labelled particles", r"Z=(1+x)^2", r"\langle E\rangle=\frac{2\varepsilon\,x}{1+x}", GREY_B),
                ("classical with 1/2!", r"Z=\tfrac12(1+x)^2", r"\langle E\rangle=\frac{2\varepsilon\,x}{1+x}", RHO)]
        g = VGroup()
        for i, (s, z, en, c) in enumerate(rows):
            y = 1.45 - 1.05 * i
            g.add(VGroup(N(s, (-4.7, y), c, 23, 3.8), E(z, (-0.7, y), 34, c, 3.4), E(en, (3.8, y), 32, c, 5.0)))
        e1 = E(r"\text{at }x=\tfrac12:\quad\langle E\rangle/\varepsilon=\ 0.571\ \text{(B)},\ \ 1\ \text{(F)},\ \ 0.667\ \text{(cl.)}", (0, -3.3), 32, GLD, 12)
        self.nar("Let us finish the theory with a small example, small enough to check by hand. Put two particles on two levels, with energies zero and epsilon, and call the Boltzmann factor x. For bosons the three states have energies zero, epsilon and two epsilon. Their partition function has three terms, and the mean energy is the weighted average. For fermions with one spin state there is only one arrangement, so the energy is fixed at epsilon. Labelled particles give the square of the one particle sum. Dividing by two factorial changes the partition function but not the mean energy. At x equal to one half, the bosons have the least energy, because they like to crowd into the ground state. The fermions have the most, because exclusion forces one of them up.",
                 [FadeIn(h), still()],
                 FadeIn(a0),
                 [FadeIn(g[0][0]), FadeIn(g[0][1])],
                 FadeIn(g[0][2]),
                 FadeIn(g[1]),
                 FadeIn(g[2]),
                 FadeIn(g[3]),
                 FadeIn(e1),
                 still())

    def sc27_summary(self):
        h = sec("Summary")
        rows = VGroup(*[pill(s, c, 11.0, 0.66, 22) for s, c in [
            (r"density matrix: averages are $\mathrm{Tr}(\rho A)$, motion is $i\hbar\dot\rho=[H,\rho]$", EC),
            (r"equilibrium: $\rho$ is a function of $H$ (and of $N$)", GF),
            (r"identical particles: symmetric (Bose) or antisymmetric (Fermi)", RHO),
            (r"$\langle n\rangle=1/(e^{(\varepsilon-\mu)/kT}+a)$ with $a=-1,+1,0$", GLD),
            (r"fluctuations: $\mathrm{var}\,n=\langle n\rangle(1-a\langle n\rangle)$", BC),
            (r"quantum effects matter when $n\lambda^3\gtrsim1$", PHI)]])
        for i, r in enumerate(rows):
            r.move_to(P2(0, 2.4 - 0.92 * i))
        self.nar("Let us collect the main results. The density matrix holds a whole ensemble, gives every average as a trace, and obeys the von Neumann equation. In equilibrium it depends only on the conserved quantities, energy and particle number. Identical particles force the wave function to be symmetric or antisymmetric. That gives the two quantum mean occupations, with the classical one as their common limit. Fluctuations are enhanced for bosons and suppressed for fermions. And all of this matters when n lambda cubed is not small. Next we follow the Bose gas into its most surprising behaviour, condensation.",
                 [FadeIn(h)],
                 FadeIn(rows[0]),
                 FadeIn(rows[1]),
                 FadeIn(rows[2]),
                 FadeIn(rows[3]),
                 FadeIn(rows[4]),
                 FadeIn(rows[5]),
                 still())

    def sc28_end(self):
        self.end_card("SM08", "The ideal Bose gas: condensation, photons and phonons", course=COURSE)
