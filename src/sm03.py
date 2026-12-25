"""SM03: the canonical ensemble. Flow: Pathria and Beale, chapter 3 (reservoir, ensemble counting, thermodynamics,
degeneracy and density of states, classical systems, fluctuations, equipartition and virial, oscillators, paramagnetism)."""
from smhelp_I import *


class SM03(PH):
    def sc00_title(self):
        self.title_card("SM03", "The canonical ensemble", course=COURSE)

    # ------------------------------------------------------------ why
    def sc01_why(self):
        h = H("Why we need another ensemble")
        box1 = R(-3.8, 0.3, 4.2, 3.2, BLUEc, 0.08, 6)
        gas = cloud(-3.8, 0.3, 3.8, 2.8, 30, BLUEc, 3)
        lw = N("insulating walls: N, V, E fixed", -3.8, -1.8, BLUEc, 22, 5.4)
        a1 = E(r"\Omega(N,V,E)=\text{number of microstates}", 3.2, 2.2, 34)
        a2 = E(r"S=k\ln\Omega", 3.2, 1.2, 40)
        t1 = N("counting at fixed energy is usually very hard", 3.2, 0.2, REDc, 22, 6.4)
        t2 = N("the energy of a real body is rarely measured or held fixed", 3.2, -0.8, GREY_B, 22, 6.4)
        bt = R(-3.8, 0.3, 5.4, 4.3, HOT, 0.10, 3)
        lt = N("large bath at temperature T", -3.8, 2.75, HOT, 22, 5.4)
        a3 = E(r"\text{fixed }N,\ V,\ T", 3.2, -2.0, 44, col=GLD)
        t3 = N("canonical ensemble", 3.2, -3.0, GLD, 28, 6)
        self.nar("In the microcanonical ensemble each system is isolated. Its particle number, volume and energy are all fixed. All the physics comes from one number, omega, the count of microstates with that energy. The entropy is Boltzmann's constant times the logarithm of omega. But for most systems that counting is very hard to do. There is also a practical problem. We almost never measure the total energy of a body, and we can hardly hold it fixed. What we do control is temperature. Put the body in contact with a huge bath, and energy can flow back and forth. Now the fixed quantities are the number of particles, the volume and the temperature. The collection of imagined copies of the system prepared this way is called the canonical ensemble.",
                 [FadeIn(h), Create(box1)],
                 [FadeIn(gas), FadeIn(lw)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(t1),
                 still(),
                 FadeIn(t2),
                 FadeIn(lt),
                 [FadeIn(bt), FadeOut(lw)],
                 FadeIn(a3),
                 FadeIn(t3))

    def sc02_plan(self):
        h = H("The question of this lecture")
        a1 = E(r"P_r=\ \text{probability that the system is in microstate }r", 0, 2.2, 34, 12)
        lv = levels(-4.5, [-2.2, -1.4, -0.8, -0.3, 0.2, 0.6], 2.2)
        lab = N("energy levels Eᵣ of the system", -4.5, -2.9, GREY_B, 20, 5)
        ball = D(-4.5, -2.0, GLD, 0.14)
        t1 = N("route 1: system plus heat reservoir", 2.0, 0.6, BLUEc, 24, 8)
        t2 = N("route 2: many copies sharing a total energy", 2.0, -0.4, GRNc, 24, 8)
        t3 = N("then: thermodynamics, fluctuations, two theorems, oscillators, magnets", 2.0, -1.8, GLD, 24, 8)
        self.nar("The energy of a system in contact with a bath is not fixed. It can be in any of its microstates, with energy E r. A microstate means one complete quantum state of the whole system. So the central question is this. What is the probability of finding the system in state r? We will answer it in two different ways. First, by watching one system exchange energy with a reservoir. Second, by counting how a total energy is shared among many identical copies. Once we have the probability, all of thermodynamics follows.",
                 [FadeIn(h), Create(lv), FadeIn(lab)],
                 [FadeIn(ball), ApplyMethod(ball.shift, UP * 1.2)],
                 ApplyMethod(ball.shift, UP * 0.5),
                 still(),
                 FadeIn(a1),
                 ApplyMethod(ball.shift, DOWN * 1.1),
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(t3))

    # ------------------------------------------------------------ 3.1
    def sc03_reservoir(self):
        h = H("A system and its heat reservoir")
        pic = bath(-3.8, 0.0, 5.6, 4.4, "reservoir A'", "system A")
        p1 = cloud(-3.8, -0.2, 1.6, 1.1, 8, BLUEc, 4)
        p2 = cloud(-3.8, -1.55, 5.2, 0.9, 30, HOT, 5)
        exch = DoubleArrow(P2(-3.0, -0.2), P2(-1.6, -0.2), buff=0, color=GLD, stroke_width=4)
        a1 = E(r"E_r+E'=E^{(0)}=\text{constant}", 3.2, 2.3, 36)
        t1 = N("the reservoir is far larger: Eᵣ is a tiny part of the total", 3.2, 1.4, GREY_B, 22, 6.4)
        a2 = E(r"\Omega'(E')=\text{microstates of the reservoir}", 3.2, 0.4, 34)
        t2 = N("all states of A plus A' with total energy E⁰ are equally likely", 3.2, -0.6, GRNc, 22, 6.4)
        a3 = E(r"P_r\ \propto\ \Omega'\!\left(E^{(0)}-E_r\right)", 3.2, -1.8, 44, col=GLD)
        t3 = N("one state of A, times all states left to A'", 3.2, -2.9, GREY_B, 22, 6.4)
        self.nar("Call the system A and the very large reservoir A prime. They exchange energy, and in equilibrium they share a common temperature. Their total energy is fixed, because together they are isolated. So when the system has energy E r, the reservoir has all the rest. The reservoir is much bigger, so E r is only a tiny fraction of the total. Fix the system in one particular state r. The reservoir can still be in a huge number of states, omega prime of its remaining energy. Now use the basic postulate of the microcanonical ensemble. Every state of the combined isolated system is equally likely. So the chance of state r is proportional to the number of reservoir states that go with it.",
                 [FadeIn(h), FadeIn(pic), FadeIn(p1), FadeIn(p2)],
                 Create(exch),
                 still(),
                 FadeIn(a1),
                 FadeIn(t1),
                 Create(B(pic[1], GLD)),
                 FadeIn(a2),
                 still(),
                 FadeIn(t2),
                 [FadeIn(a3), Create(B(a3)), FadeIn(t3)])

    def sc04_boltzmann(self):
        h = H("The Boltzmann factor")
        a1 = E(r"\ln\Omega'(E^{(0)}-E_r)\simeq\ln\Omega'(E^{(0)})-E_r\left.\frac{\partial\ln\Omega'}{\partial E'}\right|_{E^{(0)}}", 0, 2.3, 34, 12)
        a2 = E(r"\frac{\partial\ln\Omega'}{\partial E'}=\beta=\frac{1}{kT}", 0, 1.0, 38, 8, GLD)
        a3 = E(r"P_r\ \propto\ e^{-\beta E_r}", 0, -0.2, 46, 8)
        a4 = E(r"P_r=\frac{e^{-\beta E_r}}{\sum_{r}e^{-\beta E_r}}", 0, -1.8, 48, 8, GLD)
        t1 = N("T belongs to the reservoir; nothing else about it survives", 0, -3.2, GRNc, 24, 12)
        t0 = N("expand the logarithm, not Ω' itself: it varies far too fast", 0, -2.7, GREY_B, 20, 12)
        self.nar("The reservoir function omega prime is enormously steep. A power series for it would converge badly. So we expand its logarithm, which varies gently, in the small quantity E r. The first term is a constant, the same for every state of the system. The second term is minus E r times the slope of log omega prime. From the microcanonical ensemble, that slope is exactly one over k T. We call it beta. Here k is Boltzmann's constant and T is the temperature of the reservoir. Put the two terms back into an exponential. The probability of state r is proportional to e to the minus beta E r. This is the Boltzmann factor. Divide by the sum over all states, so that the probabilities add to one. Notice what is missing. Nothing about the reservoir remains except its temperature.",
                 [FadeIn(h), still()],
                 FadeIn(t0),
                 FadeIn(a1),
                 Create(B(a1, GREY_D)),
                 still(),
                 FadeIn(a2),
                 still(),
                 Create(B(a2)),
                 still(),
                 FadeIn(a3),
                 Create(B(a3, BLUEc)),
                 FadeIn(a4),
                 still(),
                 FadeIn(t1))

    def sc05_twolevel(self):
        h = H("Worked example: a two-level system")
        lv = levels(-4.8, [-1.6, 1.0], 2.4, WHITE)
        l0 = N("energy 0", -2.8, -1.6, GREY_B, 20, 3)
        l1 = N("energy ε", -2.8, 1.0, GREY_B, 20, 3)
        d0 = cloud(-4.8, -1.35, 2.2, 0.25, 9, BLUEc, 2, 0.08)
        d1 = cloud(-4.8, 1.25, 1.0, 0.25, 1, HOT, 2, 0.08)
        a1 = E(r"Z=1+e^{-\beta\varepsilon}", 3.0, 2.3, 40)
        a2 = E(r"P_{\rm up}=\frac{e^{-\beta\varepsilon}}{1+e^{-\beta\varepsilon}}=\frac{1}{e^{\beta\varepsilon}+1}", 3.0, 1.1, 40)
        ax = Ax(0.6, -2.9, 5.2, 2.6, (0, 5), (0, 0.55))
        fr = ax.frame("kT / ε", "probability of the upper state")
        cu = ax.curve(lambda t: 1 / (np.exp(1 / max(t, 1e-3)) + 1), HOT)
        half = ax.seg((0, 0.5), (5, 0.5), GREY_B)
        lh = ax.lab("1/2", 5.35, 0.5, GREY_B)
        d_a = ax.dot(1.0, 0.269, GLD, 0.1)
        ta = N("kT = ε : P = 0.27", -4.8, -2.7, GLD, 24, 5)
        tb = N("kT = ε/4 : P = 0.018", -4.8, -3.3, BLUEc, 24, 5)
        ticks = VGroup(ax.tick(1, "1"), ax.tick(3, "3"), ax.tick(5, "5"))
        self.nar("Let us try the formula on the simplest possible system. It has just two states, with energy zero and energy epsilon. The sum in the denominator, which we name Z, has two terms. The probability of the upper state is its Boltzmann factor divided by Z. Plot it against temperature, measured in units of epsilon over k. At low temperature the upper state is almost never occupied. When k T equals epsilon over four, the probability is only about two percent. When k T equals epsilon, it has risen to about twenty seven percent. At very high temperature it approaches one half, never more. Heat alone cannot make the upper state more likely than the lower one.",
                 [FadeIn(h), Create(lv), FadeIn(l0), FadeIn(l1)],
                 [FadeIn(d0), FadeIn(d1)],
                 FadeIn(a1),
                 FadeIn(a2),
                 [FadeIn(fr), FadeIn(ticks)],
                 cont(Create(cu), 3),
                 FadeIn(tb),
                 [FadeIn(d_a), FadeIn(ta)],
                 [Create(half), FadeIn(lh)],
                 still())

    # ------------------------------------------------------------ 3.2
    def sc06_copies(self):
        h = H("The ensemble view: many copies sharing energy")
        cells = VGroup()
        for j in range(3):
            for i in range(5):
                cells.add(R(-6.0 + 1.0 * i, 1.4 - 1.0 * j, 0.85, 0.85, BLUEc, 0.08, 2))
        nums = [0, 1, 0, 2, 0, 1, 0, 0, 1, 0, 0, 2, 0, 1, 0]
        tags = VGroup(*[words(str(v), 24, GLD).move_to(cells[i]) for i, v in enumerate(nums)])
        lc = N("N identical copies, each labelled by its energy", -4.0, -1.75, GREY_B, 20, 5.6)
        a1 = E(r"\sum_r n_r=\mathcal{N}", 3.2, 2.4, 38)
        a2 = E(r"\sum_r n_rE_r=\mathcal{E}=\mathcal{N}U", 3.2, 1.3, 38)
        t1 = N("nᵣ copies are in state r; U is the average energy per copy", 3.2, 0.4, GREY_B, 22, 6.4)
        a3 = E(r"W\{n_r\}=\frac{\mathcal{N}!}{n_0!\,n_1!\,n_2!\cdots}", 3.2, -0.9, 42, col=GLD)
        t2 = N("number of ways to share out the states among labelled copies", 3.2, -2.1, GREY_B, 22, 6.4)
        t3 = N("every allowed arrangement is equally likely", 3.2, -3.0, GRNc, 22, 6.4)
        self.nar("Here is the second route. Imagine a very large number of identical copies of the system. Call that number script N. The copies are in thermal contact with each other, and together they hold a fixed total energy. Let n r be the number of copies found in the state with energy E r. The numbers n r must add up to the total number of copies. And their energies must add up to the total energy, script N times the average U. A list of the numbers n r is called a distribution. The same distribution can be realised in many ways, by swapping copies that are in different states. The count of ways is a factorial of script N, divided by the factorials of all the n r. Every arrangement that respects the two conditions is equally likely. So a distribution occurs in proportion to its count W.",
                 [FadeIn(h), LaggedStart(*[Create(c) for c in cells], lag_ratio=0.05)],
                 FadeIn(lc),
                 LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.05),
                 still(),
                 FadeIn(t1),
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 [Swap(tags[1], tags[3])],
                 FadeIn(a3),
                 [FadeIn(t3)],
                 FadeIn(t2))

    def sc07_tiny(self):
        h = H("A tiny case we can count by hand")
        a0 = E(r"6\text{ copies, levels }0,1,2,\ \text{total energy }3", 0, 2.5, 34, 12, GLD)
        t1 = N("(n0, n1, n2) = (3, 3, 0)", -3.6, 1.3, BLUEc, 26, 6)
        w1 = E(r"W=\frac{6!}{3!\,3!\,0!}=20", -3.6, 0.3, 38)
        t2 = N("(n0, n1, n2) = (4, 1, 1)", 3.6, 1.3, GRNc, 26, 6)
        w2 = E(r"W=\frac{6!}{4!\,1!\,1!}=30", 3.6, 0.3, 38)
        b1 = bars(-4.2, -2.4, [3, 3, 0], 0.4, 0.7, 0.5, BLUEc, ["0", "1", "2"])
        b2 = bars(3.0, -2.4, [4, 1, 1], 0.4, 0.7, 0.5, GRNc, ["0", "1", "2"])
        m = E(r"\langle n_0\rangle=\frac{3(20)+4(30)}{50}=3.6", 0, -1.2, 36, 4.6, GLD)
        m2 = E(r"\frac{\langle n_r\rangle}{6}=0.6,\ \ 0.3,\ \ 0.1", 0, -3.25, 34, 6)
        self.nar("A small case makes this concrete. Take six copies, levels of energy zero, one and two, and a total energy of three units. Only two distributions work. The first puts three copies in level zero and three in level one. It can be arranged in twenty ways. The second puts four copies at zero, one at one, and one at two. That one can be arranged in thirty ways. So there are fifty arrangements in all, each equally likely. The average number of copies in the ground level weighs each distribution by its count. It comes out as three point six. Dividing by six, the three levels are occupied with fractions zero point six, zero point three and zero point one. Already the higher levels are less populated.",
                 [FadeIn(h)],
                 FadeIn(a0),
                 still(),
                 [FadeIn(t1), FadeIn(b1)],
                 FadeIn(w1),
                 [FadeIn(t2), FadeIn(b2)],
                 FadeIn(w2),
                 still(),
                 still(),
                 FadeIn(m),
                 [FadeIn(m2), Create(B(m2))],
                 still())

    def sc08_mostprob(self):
        h = H("The most probable distribution")
        a1 = E(r"\ln W=\ln\mathcal{N}!-\sum_r\ln n_r!\ \simeq\ \mathcal{N}\ln\mathcal{N}-\sum_r n_r\ln n_r", 0, 2.4, 34, 12)
        t1 = N("Stirling: ln n! ≈ n ln n − n for large n", 0, 1.55, GREY_B, 22, 12)
        a2 = E(r"\delta\ln W=-\sum_r(\ln n_r+1)\,\delta n_r=0", -3.3, 0.6, 34, 6.4)
        a3 = E(r"\sum_r\delta n_r=0,\qquad\sum_r E_r\,\delta n_r=0", 3.5, 0.6, 34, 6.2)
        a4 = E(r"\sum_r\left[-(\ln n_r+1)-\alpha-\beta E_r\right]\delta n_r=0", 0, -0.55, 36, 12)
        t2 = N("α, β: Lagrange multipliers, one for each constraint", 0, -1.4, GRNc, 22, 12)
        a5 = E(r"n_r^{*}=C\,e^{-\beta E_r}", -3.3, -2.5, 42, 6, GLD)
        a6 = E(r"\frac{n_r^{*}}{\mathcal{N}}=\frac{e^{-\beta E_r}}{\sum_r e^{-\beta E_r}}", 3.3, -2.6, 42, 6, GLD)
        t3 = N("β is fixed by the required average energy U", 0, -3.6, GREY_B, 20, 12)
        self.nar("When the number of copies is huge, one distribution dominates. So we look for the set of n r that makes W largest. It is easier to maximise the logarithm of W. Stirling's formula replaces each factorial's logarithm by n log n minus n. Now change every n r by a small amount and ask that log W should not change to first order. The changes are not free. The number of copies must stay fixed, and so must the total energy. Lagrange's method handles this. Multiply each constraint by an unknown constant, alpha and beta, and add it in. Now all the changes can be treated as independent, so each bracket must vanish. That gives n r as a constant times e to the minus beta E r. The constant follows from the total number of copies. The result is exactly the Boltzmann probability found before. The number beta is fixed by demanding the correct average energy, and thermodynamics will show that it equals one over k T.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(a1),
                 FadeIn(t1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(t2),
                 FadeIn(a4),
                 Create(B(a4, GRNc)),
                 FadeIn(a5),
                 still(),
                 [FadeIn(a6), Create(B(a6))],
                 FadeIn(t3))

    def sc09_mean(self):
        h = H("Mean values give the same answer")
        a1 = E(r"\langle n_r\rangle=\frac{\sum' n_r\,W\{n_r\}}{\sum' W\{n_r\}}", -3.5, 2.1, 38, 6)
        t1 = N("primed sum: only distributions obeying both constraints", -3.5, 0.95, GREY_B, 20, 6)
        a2 = E(r"G(\mathcal{N},z)=\left(\sum_r z^{E_r}\right)^{\mathcal{N}}", 3.5, 2.1, 38, 6)
        t2 = N("coefficient of z to the total energy = total count (Darwin and Fowler)", 3.5, 0.95, GREY_B, 20, 6.2)
        a3 = E(r"\text{saddle point }z=x_0\equiv e^{-\beta}\ \Rightarrow\ \frac{\langle n_r\rangle}{\mathcal{N}}=\frac{e^{-\beta E_r}}{\sum_re^{-\beta E_r}}", 0, 0.0, 34, 12, GLD)
        ax = Ax(-5.0, -3.1, 4.6, 1.4, (0, 1.2), (0, 6))
        fr = ax.frame("z", "integrand along the real axis")
        x0 = 0.5
        cu = ax.curve(lambda z: (1 + z + z * z) ** 1.5 / max(z, 1e-3) ** 0.75 / 1.6, BLUEc, 0.05, 1.2)
        tm = N("a sharp minimum on the real axis is a maximum across it", 3.6, -1.15, GREY_B, 20, 6)
        tb = N("tiny case, exact counting, average energy half a unit", 3.6, -2.0, WHITE, 20, 6.2)
        r1 = N("6 copies: n0/N = 0.6000", 3.6, -2.55, GREY_B, 20, 6)
        r2 = N("600 copies: n0/N = 0.6161", 3.6, -3.05, GREY_B, 20, 6)
        r3 = N("large N limit: n0/N = 0.6162", 3.6, -3.55, GLD, 20, 6)
        self.nar("The most probable set is not obviously the same as the average set. The honest average sums every allowed distribution, weighted by its count. The difficulty is that the sum is restricted by two conditions at once. Darwin and Fowler removed one condition with a generating function. Its power series in z collects, under each power, all distributions with that total energy. So the count we need is a single coefficient, which a contour integral can pick out. For many copies the integrand has a very sharp saddle point on the real axis. Along the real axis it is a minimum, and across it a maximum. Integrating near that point alone gives the mean values. The result is the same exponential form. In our tiny example, with average energy one half, six copies gave zero point six for the ground level. Six hundred copies give zero point six one six one. The exponential formula predicts zero point six one six two.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(t1),
                 FadeIn(a2),
                 FadeIn(t2),
                 still(),
                 [FadeIn(fr), Create(cu)],
                 FadeIn(tm),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 [FadeIn(tb), FadeIn(r1)],
                 FadeIn(r2),
                 FadeIn(r3))

    def sc10_sharp(self):
        h = H("The distribution is infinitely sharp")
        a1 = E(r"\left\langle\left(\frac{n_r-\langle n_r\rangle}{\langle n_r\rangle}\right)^{2}\right\rangle=\frac{1}{\langle n_r\rangle}-\frac{1}{\mathcal{N}}\left[1+\frac{(E_r-U)^2}{\langle(E_r-U)^2\rangle}\right]", 0, 2.3, 36, 12)
        t1 = N("both terms vanish as the number of copies grows", 0, 1.1, GRNc, 24, 12)
        ax = Ax(-4.6, -3.0, 5.0, 3.0, (0, 4), (0, 0.15))
        fr = ax.frame("copies (powers of ten)", "relative spread of n0")
        pts = [(np.log10(6), 0.1361), (np.log10(60), 0.0420), (np.log10(600), 0.01321), (np.log10(6000), 0.00418)]
        cu = VMobject(color=BLUEc, stroke_width=3).set_points_as_corners([ax.pt(*p) for p in pts])
        ds = VGroup(*[ax.dot(*p, GLD, 0.09) for p in pts])
        ticks = VGroup(*[ax.tick(i, "10^%d" % i if False else str(i)) for i in (1, 2, 3, 4)])
        v = VGroup(N("6 copies: 0.14", 4.0, -0.4, WHITE, 22, 4), N("60 copies: 0.042", 4.0, -1.0, WHITE, 22, 4),
                   N("600 copies: 0.013", 4.0, -1.6, WHITE, 22, 4), N("6000 copies: 0.0042", 4.0, -2.2, WHITE, 22, 4))
        t2 = N("so average and most probable agree", 4.2, -2.75, GLD, 22, 5)
        self.nar("The same method also gives the spread of each n r about its mean. The relative mean square fluctuation is made of terms of order one over n r and one over script N. Both go to zero as the number of copies grows. Here is the tiny example again, computed exactly. With six copies the relative spread of the ground level count is fourteen percent. With sixty it is about four percent. With six hundred it is one point three percent. With six thousand it is under half a percent. Each factor of one hundred in size shrinks the spread by ten. So only one distribution effectively ever appears, and that is why two such different methods agree.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(t1),
                 [FadeIn(fr), FadeIn(ticks)],
                 [FadeIn(ds[0]), FadeIn(v[0])],
                 [FadeIn(ds[1]), FadeIn(v[1])],
                 [FadeIn(ds[2]), FadeIn(v[2])],
                 [FadeIn(ds[3]), FadeIn(v[3])],
                 Create(cu),
                 FadeIn(t2))

    # ------------------------------------------------------------ 3.3
    def sc11_partition(self):
        h = H("The partition function")
        a1 = E(r"Q_N(V,T)=\sum_r e^{-E_r/kT}", 0, 2.4, 44, 9, GLD)
        t1 = N("the sum over states: every microstate r of the N particles in volume V", 0, 1.5, GREY_B, 22, 12)
        a2 = E(r"U=\frac{\sum_rE_re^{-\beta E_r}}{\sum_re^{-\beta E_r}}=-\frac{\partial}{\partial\beta}\ln Q", -3.3, 0.2, 36, 6.4)
        a3 = E(r"U=\left[\frac{\partial(A/T)}{\partial(1/T)}\right]_{N,V}", 3.5, 0.2, 36, 6)
        t2 = N("A = U − TS is the Helmholtz free energy", 3.5, -0.8, GREY_B, 20, 6)
        a4 = E(r"\beta=\frac{1}{kT},\qquad \ln Q=-\frac{A}{kT}", 0, -1.8, 40, 10)
        a5 = E(r"A(N,V,T)=-kT\ln Q_N(V,T)", 0, -3.05, 46, 10, GLD)
        self.nar("The denominator in the Boltzmann probability carries all the information. We call it Q, the partition function. It is the sum of the Boltzmann factor over every microstate. It depends on temperature directly, and on N and V through the energy levels. The average energy is the sum of E r times its probability. Notice that differentiating the logarithm of Q with respect to beta produces exactly that average, with a minus sign. Now recall a thermodynamic identity. The free energy A, equal to U minus T S, gives U as the derivative of A over T with respect to one over T. Compare the two expressions for U. They match if beta equals one over k T and log Q equals minus A over k T. So the free energy is minus k T times the logarithm of the partition function. This is the central result of the canonical ensemble.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(t1),
                 still(),
                 FadeIn(a2),
                 Create(B(a2, BLUEc)),
                 still(),
                 [FadeIn(a3), FadeIn(t2)],
                 still(),
                 FadeIn(a4),
                 [FadeIn(a5), Create(B(a5))],
                 still())

    def sc12_recipe(self):
        h = H("Everything follows from A")
        a0 = E(r"dA=-S\,dT-P\,dV+\mu\,dN", 0, 2.45, 42, 10, GLD)
        a1 = E(r"S=-\left(\frac{\partial A}{\partial T}\right)_{N,V}", -3.5, 1.0, 36, 6)
        a2 = E(r"P=-\left(\frac{\partial A}{\partial V}\right)_{N,T}", 3.5, 1.0, 36, 6)
        a3 = E(r"\mu=\left(\frac{\partial A}{\partial N}\right)_{V,T}", -3.5, -0.6, 36, 6)
        a4 = E(r"C_V=\left(\frac{\partial U}{\partial T}\right)_{N,V}=-T\left(\frac{\partial^2A}{\partial T^2}\right)_{N,V}", 3.3, -0.6, 36, 6.4)
        a5 = E(r"G=A+PV=A-V\left(\frac{\partial A}{\partial V}\right)_{N,T}=N\mu", 0, -2.0, 36, 11)
        t1 = N("ln Q must grow in proportion to the size of the system, so that A is extensive", 0, -3.2, GREY_B, 22, 12)
        self.nar("Once A is known, the rest is differentiation. The change in A has three parts, from temperature, volume and particle number. So the entropy is minus the temperature derivative of A. The pressure is minus its volume derivative. The chemical potential, mu, is the free energy cost of adding one particle. The heat capacity at constant volume is the temperature derivative of U. The Gibbs free energy is A plus P V, and for a large system it equals N times mu. One check is worth making. A must double when the system is doubled, so the logarithm of Q must be proportional to size.",
                 [FadeIn(h)],
                 FadeIn(a0),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(t1),
                 still())

    def sc13_pressure(self):
        h = H("Pressure as a mechanical force")
        cyl = VGroup(L((-6.4, -1.6), (-1.4, -1.6), GREY_B), L((-6.4, 1.2), (-1.4, 1.2), GREY_B), L((-6.4, -1.6), (-6.4, 1.2), GREY_B))
        pist = R(-3.0, -0.2, 0.25, 2.75, GLD, 0.6)
        gas = cloud(-4.8, -0.2, 2.8, 2.4, 22, BLUEc, 8)
        lv1 = levels(-5.4, [-3.3, -2.9, -2.3], 1.3, BLUEc)
        lv2 = levels(-3.0, [-3.4, -3.1, -2.7], 1.3, HOT)
        ar = V((-4.6, -2.9), (-3.8, -3.05), WHITE, 3, 0.14)
        a1 = E(r"P=-\frac{\sum_r\left(\partial E_r/\partial V\right)e^{-\beta E_r}}{\sum_re^{-\beta E_r}}", 3.2, 1.9, 38)
        a2 = E(r"P\,dV=-\sum_rP_r\,dE_r=-dU\quad(P_r\text{ fixed})", 3.2, 0.3, 36)
        t1 = N("pressure: the average force the levels exert when the volume changes", 3.2, -0.9, GRNc, 22, 6.4)
        t2 = N("levels move when the box changes size", 3.2, -2.1, GREY_B, 22, 6.4)
        self.nar("The pressure has a second, mechanical meaning. Each energy level E r depends on the size of the box. Push the piston out and the levels shift downward. From the formula for A, the pressure is the average of minus the slope of E r with volume. So imagine changing the volume while keeping every probability unchanged. The average energy then changes only because the levels move. The work done by the system, P d V, equals the loss of average energy. In this sense pressure is the average force that goes with a change of the levels.",
                 [FadeIn(h), Create(cyl), FadeIn(pist), FadeIn(gas)],
                 FadeIn(lv1),
                 [ApplyMethod(pist.shift, RIGHT * 1.2), Create(ar), FadeIn(lv2), FadeIn(t2)],
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(a2),
                 FadeIn(t1))

    def sc14_entropy(self):
        h = H("Entropy from probabilities alone")
        a1 = E(r"\ln P_r=-\ln Q-\beta E_r", -3.4, 2.3, 36, 6)
        a2 = E(r"\langle\ln P_r\rangle=\beta(A-U)=-\frac{S}{k}", 3.4, 2.3, 36, 6)
        a3 = E(r"S=-k\sum_rP_r\ln P_r", 0, 0.95, 50, 10, GLD)
        b1 = bars(-6.0, -2.4, [1, 0, 0, 0, 0, 0], 1.8, 0.45, 0.32, BLUEc)
        b2 = bars(-1.2, -2.4, [1 / 6] * 6, 1.8, 0.45, 0.32, HOT)
        l1 = N("one state certain: S = 0", -4.9, -2.85, BLUEc, 20, 4.4)
        l2 = N("spread over many: S large", -0.1, -2.85, HOT, 20, 4.4)
        a4 = E(r"P_r=\frac{1}{\Omega}\ \Rightarrow\ S=-k\sum_{r=1}^{\Omega}\frac1\Omega\ln\frac1\Omega=k\ln\Omega", 3.9, -1.3, 34, 5.8)
        t1 = N("microcanonical result recovered", 3.9, -2.3, GRNc, 22, 5.6)
        t2 = N("degenerate ground state Ω0: S = k ln Ω0", 0, -3.5, GREY_B, 22, 12)
        self.nar("There is a beautiful expression for the entropy. Take the logarithm of the Boltzmann probability. Now average it over all states, and use the free energy relation. The result is minus S over k. So the entropy is minus k times the sum of P log P. It depends only on the probabilities, nothing else. If the ground state is unique, then at absolute zero the system is certainly in it. One probability is one, the others vanish, and the entropy is exactly zero. This is the third law of thermodynamics. As more states become likely, the entropy grows. Entropy measures how little we know about which state the system is in, the starting point of Shannon's information theory. For equally likely states, the formula returns k log omega. If the ground state is degenerate, the entropy at zero temperature is k log of its multiplicity.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 still(),
                 FadeIn(b1),
                 FadeIn(l1),
                 still(),
                 [FadeIn(b2), FadeIn(l2)],
                 still(),
                 [FadeIn(a4), FadeIn(t1)],
                 FadeIn(t2))

    def sc15_schottky(self):
        h = H("Worked example: thermodynamics of two levels")
        a1 = E(r"A=-kT\ln\left(1+e^{-\varepsilon/kT}\right)", -3.4, 2.3, 36, 6.4)
        a2 = E(r"U=\frac{\varepsilon}{e^{\varepsilon/kT}+1}", -3.4, 1.0, 38, 6)
        a3 = E(r"\frac{C}{k}=x^2\frac{e^{x}}{(e^{x}+1)^2},\quad x=\frac{\varepsilon}{kT}", -3.4, -0.4, 36, 6.4)
        ax = Ax(1.0, -2.7, 4.8, 3.8, (0, 3), (0, 0.72))
        fr = ax.frame("kT / ε", "per system, in units of k")
        cc = ax.curve(lambda t: (1 / t) ** 2 * np.exp(1 / t) / (np.exp(1 / t) + 1) ** 2, GLD, 0.06, 3)
        def sfun(t):
            p = 1 / (np.exp(1 / t) + 1)
            return -p * np.log(p) - (1 - p) * np.log(1 - p)
        sc = ax.curve(sfun, GRNc, 0.06, 3)
        lc = ax.lab("C/k", 2.6, 0.09, GLD)
        ls = ax.lab("S/k", 2.6, 0.62, GRNc)
        ln2 = ax.seg((0, np.log(2)), (3, np.log(2)))
        l2 = ax.lab("ln 2", 3.25, np.log(2), GREY_B)
        pk = ax.dot(0.417, 0.439, WHITE, 0.09)
        tp = N("peak C = 0.44 k at kT = 0.42 ε", -3.4, -1.8, GLD, 24, 6.4)
        tt = VGroup(ax.tick(1, "1"), ax.tick(2, "2"), ax.tick(3, "3"))
        self.nar("Let us run the whole recipe on the two-level system. The free energy is minus k T times the logarithm of one plus the Boltzmann factor. The average energy is epsilon times the probability of the upper state. Differentiate with respect to temperature to get the heat capacity. The entropy starts from zero, as the third law demands. It rises toward k log two, when both states are equally likely. The heat capacity is different. It vanishes at low temperature, because there is not enough thermal energy to excite the system. It also vanishes at high temperature, because both states are already equally filled. In between there is a peak, of zero point four four k, at k T equal to zero point four two epsilon. This bump is known as a Schottky anomaly.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(fr), FadeIn(tt), Create(sc), FadeIn(ls)],
                 [Create(ln2), FadeIn(l2)],
                 [cont(Create(cc), 3), FadeIn(lc)],
                 still(),
                 still(),
                 [FadeIn(pk), FadeIn(tp)],
                 Create(B(tp, GLD)))

    # ------------------------------------------------------------ 3.4
    def sc16_degeneracy(self):
        h = H("Degeneracy and the density of states")
        lv = VGroup()
        for y, g in [(-2.3, 1), (-1.0, 2), (0.2, 3), (1.3, 4)]:
            for j in range(g):
                lv.add(L((-6.3 + 0.75 * j, y), (-5.7 + 0.75 * j, y), BLUEc, 4))
        gl = VGroup(*[N("g = %d" % g, -2.6, y, GREY_B, 20, 2) for y, g in [(-2.3, 1), (-1.0, 2), (0.2, 3), (1.3, 4)]])
        a1 = E(r"Q=\sum_i g_i\,e^{-\beta E_i}", 3.0, 2.3, 40)
        a2 = E(r"P_i=\frac{g_i\,e^{-\beta E_i}}{\sum_ig_i\,e^{-\beta E_i}}", 3.0, 0.9, 40)
        t1 = N("gᵢ states share the energy Eᵢ", 3.0, -0.2, GREY_B, 22, 6)
        a3 = E(r"P(E)\,dE\ \propto\ e^{-\beta E}\,g(E)\,dE", 3.0, -1.3, 40, col=GLD)
        t2 = N("g(E) dE: number of states between E and E + dE", 3.0, -2.3, GREY_B, 22, 6.4)
        t3 = N("illustrative level scheme", -4.6, -3.1, GREY_B, 20, 4)
        self.nar("So far the sum ran over states, not over energies. Often many states share the same energy. That number of states is called the degeneracy, g i, of the level. Then the sum can run over distinct energies, with each Boltzmann factor weighted by g i. The probability of finding energy E i is the product of the weight and the Boltzmann factor, normalised. For a macroscopic system the levels are extremely close together. It is then natural to treat energy as continuous. We define the density of states g of E, so that g d E counts the states in a small energy window. The probability of an energy in that window is the Boltzmann factor times the number of states there.",
                 [FadeIn(h), Create(lv), FadeIn(t3)],
                 still(),
                 [FadeIn(gl), FadeIn(t1)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 still(),
                 FadeIn(t2),
                 [FadeIn(a3), Create(B(a3))])

    def sc17_laplace(self):
        h = H("The partition function as a Laplace transform")
        a1 = E(r"Q(\beta)=\int_0^{\infty}g(E)\,e^{-\beta E}\,dE", -3.3, 2.2, 40, 6.4, GLD)
        a2 = E(r"\langle f\rangle=\frac{\int_0^\infty f(E)\,e^{-\beta E}g(E)\,dE}{\int_0^\infty e^{-\beta E}g(E)\,dE}", 3.5, 2.2, 36, 6.2)
        a3 = E(r"g(E)=\frac{1}{2\pi i}\int_{\beta'-i\infty}^{\beta'+i\infty}e^{\beta E}\,Q(\beta)\,d\beta\qquad(\beta'>0)", 0, 0.4, 38, 11)
        a4 = E(r"g(E)=\frac{1}{2\pi}\int_{-\infty}^{\infty}e^{(\beta'+i\beta'')E}\,Q(\beta'+i\beta'')\,d\beta''", 0, -1.2, 38, 11)
        t1 = N("the path runs parallel to the imaginary axis, to the right of any singularity", 0, -2.3, GREY_B, 22, 12)
        t2 = N("Q and g carry the same information", 0, -3.1, GRNc, 26, 12)
        self.nar("With a density of states, the partition function becomes an integral. It is the Laplace transform of g of E, with beta as the transform variable. Any average of a function of energy takes the same form. A Laplace transform can be undone. So if we know Q for complex beta, we can recover the density of states. The inverse is an integral along a line in the complex beta plane, parallel to the imaginary axis. Writing beta as a real part plus an imaginary part gives an ordinary integral. So the partition function and the density of states contain the same information. We will use this inversion twice today.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 still(),
                 [FadeIn(a3), FadeIn(t1)],
                 FadeIn(a4),
                 FadeIn(t2),
                 still())

    # ------------------------------------------------------------ 3.5
    def sc18_classical(self):
        h = H("Classical systems: integrals over phase space")
        ax = VGroup(V((-6.3, -2.0), (-1.3, -2.0), GREY_B, 2.5), V((-6.3, -2.0), (-6.3, 1.8), GREY_B, 2.5))
        lq = N("q", -1.3, -2.4, GREY_B, 22, 1)
        lp = N("p", -6.6, 1.8, GREY_B, 22, 1)
        ells = VGroup(*[Ellipse(width=a, height=a * 0.65, color=c, stroke_width=3).move_to(P2(-3.8, -0.1)) for a, c in [(1.2, HOT), (2.4, GLD), (3.6, BLUEc)]])
        g = np.random.default_rng(6)
        pts = VGroup(*[D(-3.8 + 0.55 * u, -0.1 + 0.36 * v, WHITE, 0.035) for u, v in g.standard_normal((90, 2))])
        grid = VGroup(*[L((-6.3 + 0.5 * i, -2.0), (-6.3 + 0.5 * i, 1.5), GREY_D, 1) for i in range(1, 10)], *[L((-6.3, -2.0 + 0.5 * j), (-1.6, -2.0 + 0.5 * j), GREY_D, 1) for j in range(1, 8)])
        a1 = E(r"\rho(q,p)\ \propto\ e^{-\beta H(q,p)}", 3.1, 2.3, 40)
        a2 = E(r"\langle f\rangle=\frac{\int f(q,p)\,e^{-\beta H}\,d\omega}{\int e^{-\beta H}\,d\omega}", 3.1, 0.9, 38)
        t1 = N("dω = d³ᴺq d³ᴺp : a volume element of phase space", 3.1, -0.2, GREY_B, 20, 6.4)
        a3 = E(r"Q_N(V,T)=\frac{1}{N!\,h^{3N}}\int e^{-\beta H(q,p)}\,d\omega", 3.1, -1.4, 40, col=GLD)
        t2 = N("h³ᴺ: one quantum state per cell; N!: identical particles", 3.1, -2.7, GRNc, 22, 6.4)
        self.nar("Everything so far holds for quantum systems. When quantum effects are small, we can use classical mechanics instead. A microstate is then a point in phase space, the space of all positions q and momenta p. The probability density of points depends on the Hamiltonian H, the energy as a function of q and p. It is proportional to the Boltzmann factor of H. An average is then a ratio of two integrals over phase space. To turn the lower integral into a partition function, we must count states correctly. One quantum state occupies a cell of volume h to the three N, where h is Planck's constant. And permuting identical particles gives nothing new, so we divide by N factorial. That is the classical partition function.",
                 [FadeIn(h), Create(ax), FadeIn(lq), FadeIn(lp)],
                 still(),
                 [FadeIn(pts)],
                 Create(ells),
                 FadeIn(a1),
                 [FadeIn(a2), FadeIn(t1)],
                 still(),
                 [Create(grid)],
                 FadeIn(t2),
                 [FadeIn(a3), Create(B(a3))])

    def sc19_idealQ(self):
        h = H("The classical ideal gas")
        a1 = E(r"H=\sum_{i=1}^{N}\frac{p_i^2}{2m}", -3.6, 2.3, 36, 5.5)
        a2 = E(r"Q_N=\frac{V^N}{N!\,h^{3N}}\left[\int_0^\infty e^{-p^2/2mkT}\,4\pi p^2dp\right]^{N}", 3.0, 2.3, 34, 7)
        a3 = E(r"Q_N=\frac{1}{N!}\left(\frac{V}{\lambda^3}\right)^{N}", 0, 0.7, 46, 8, GLD)
        a4 = E(r"\lambda=\frac{h}{\sqrt{2\pi mkT}}", 4.6, 0.7, 36, 4)
        t1 = N("λ: thermal de Broglie wavelength", -4.5, 0.7, GREY_B, 20, 4.4)
        a5 = E(r"A=NkT\left[\ln\frac{N\lambda^3}{V}-1\right]", 0, -0.9, 42, 10)
        t2 = N("Stirling: ln N! ≈ N ln N − N", 0, -1.8, GREY_B, 20, 8)
        a6 = E(r"Q_1=\frac{V}{\lambda^3},\qquad Q_N=\frac{Q_1^N}{N!}\quad\text{(no interactions)}", 0, -2.9, 38, 11, GRNc)
        self.nar("Apply it to a gas of N non-interacting monatomic molecules of mass m. The energy is purely kinetic. The position integrals give one factor of the volume V for each particle. The momentum part splits into N identical Gaussian integrals. The result is V over lambda cubed, to the power N, divided by N factorial. Here lambda is a length, Planck's constant over the square root of two pi m k T. It is called the thermal de Broglie wavelength. Now take the logarithm, using Stirling's formula, to obtain the free energy. Notice the structure. The partition function of one particle is V over lambda cubed. For particles that do not interact, the N particle function is just its N th power, divided by N factorial.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(t1),
                 [FadeIn(a5), FadeIn(t2)],
                 Create(B(a5)),
                 still(),
                 FadeIn(a6))

    def sc20_idealthermo(self):
        h = H("Ideal gas thermodynamics")
        a1 = E(r"\mu=\left(\frac{\partial A}{\partial N}\right)_{V,T}=kT\ln\frac{N\lambda^3}{V}", -3.3, 2.2, 36, 6.4)
        a2 = E(r"P=-\left(\frac{\partial A}{\partial V}\right)_{N,T}=\frac{NkT}{V}", 3.5, 2.2, 36, 6)
        a3 = E(r"S=Nk\left[\ln\frac{V}{N\lambda^3}+\frac52\right]", -3.3, 0.7, 36, 6.4, GLD)
        a4 = E(r"U=A+TS=\frac32NkT", 3.5, 0.7, 36, 6)
        t1 = N("PV = NkT identifies k as Boltzmann's constant", 3.5, -0.3, GRNc, 22, 6)
        t2 = N("argon gas at 300 K and 1 atm:", -3.3, -0.9, WHITE, 24, 6.4)
        n1 = N("λ = 0.016 nm, mean spacing 3.4 nm", -3.3, -1.6, BLUEc, 22, 6.4)
        n2 = N("V / (N λ³) ≈ ten million", -3.3, -2.2, BLUEc, 22, 6.4)
        n3 = N("S / Nk ≈ 18.6 : 155 J / (mol K)", -3.3, -2.8, GLD, 22, 6.4)
        n4 = N("measured value: close to 155", -3.3, -3.4, GRNc, 22, 6.4)
        box1 = R(3.5, -2.2, 3.6, 2.2, BLUEc, 0.05)
        pts = cloud(3.5, -2.2, 3.3, 1.9, 9, BLUEc, 12, 0.05)
        self.nar("Differentiate A with respect to N, and we get the chemical potential. Differentiate with respect to volume, and we get the pressure. The pressure law P V equals N k T comes out. That is why the constant k must be Boltzmann's constant. The entropy is known as the Sackur and Tetrode formula. Adding T S back to A gives an energy of three halves k T per molecule. Let us put in numbers for argon at room temperature and atmospheric pressure. The thermal wavelength is about two hundredths of a nanometre. The molecules are about three point four nanometres apart, two hundred times farther. So the volume per molecule is ten million times lambda cubed, and the classical treatment is excellent. The entropy comes out as eighteen point six k per atom. That is about one hundred and fifty five joules per mole per kelvin. The value measured by calorimetry agrees closely.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 Create(B(a2)),
                 FadeIn(t1),
                 [FadeIn(a3), Create(B(a3, GRNc))],
                 FadeIn(a4),
                 FadeIn(t2),
                 [FadeIn(n1), Create(box1)],
                 FadeIn(pts),
                 FadeIn(n2),
                 FadeIn(n3),
                 Create(B(n3)),
                 FadeIn(n4))

    def sc21_dosgas(self):
        h = H("Two routes to the density of states")
        a1 = E(r"g(E)=\frac{1}{N!}\left(\frac{V}{h^3}\right)^{N}\frac{(2\pi m)^{3N/2}}{(3N/2-1)!}\,E^{3N/2-1}", 0, 2.25, 38, 11)
        a2 = E(r"\int_0^\infty g(E)e^{-\beta E}dE=\frac{1}{N!}\left(\frac{V}{h^3}\right)^{N}\left(\frac{2\pi m}{\beta}\right)^{3N/2}", 0, 0.8, 36, 11)
        t1 = N("same as Q from phase space", 0, -0.05, GRNc, 22, 12)
        a3 = E(r"\frac{1}{2\pi i}\int_{s-i\infty}^{s+i\infty}\frac{e^{sx}}{s^{n+1}}\,ds=\frac{x^n}{n!}\quad(x\geq0),\qquad 0\quad(x\leq0)", 0, -1.1, 36, 11)
        a4 = E(r"Q=C\,\beta^{-3N/2}\ \Rightarrow\ g(E)=C\,\frac{E^{3N/2-1}}{(3N/2-1)!}\quad(E\geq0)", 0, -2.5, 38, 11, GLD)
        t2 = N("useful when Q is easy and direct counting is hard", 0, -3.45, GREY_B, 22, 12)
        self.nar("For the ideal gas we can check the Laplace relation both ways. From the previous lecture, the density of states grows as a very high power of the energy. Laplace transform it, and the factorial cancels against the integral. What remains is exactly the partition function we just computed. Now go backward. Start from Q, which depends on beta as beta to the minus three N over two. A standard integral inverts any such inverse power. It returns a power of the energy divided by a factorial, and zero for negative energy. So the density of states follows from Q with no geometry at all. That trick pays off when Q is easy but direct counting is hard.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(t1),
                 still(),
                 FadeIn(a3),
                 still(),
                 [FadeIn(a4), Create(B(a4))],
                 FadeIn(t2),
                 still())

    # ------------------------------------------------------------ 3.6
    def sc22_fluct(self):
        h = H("How much does the energy fluctuate?")
        a1 = E(r"U=\frac{\sum_rE_re^{-\beta E_r}}{\sum_re^{-\beta E_r}}", -4.0, 2.2, 36, 5.2)
        a2 = E(r"\frac{\partial U}{\partial\beta}=-\langle E^2\rangle+\langle E\rangle^2", 2.8, 2.2, 38, 7)
        a3 = E(r"\langle(\Delta E)^2\rangle=-\frac{\partial U}{\partial\beta}=kT^2\frac{\partial U}{\partial T}=kT^2C_V", 0, 0.6, 42, 11, GLD)
        a4 = E(r"\frac{\sqrt{\langle(\Delta E)^2\rangle}}{U}=\frac{\sqrt{kT^2C_V}}{U}=O\!\left(N^{-1/2}\right)", 0, -0.9, 40, 11)
        a5 = E(r"\text{ideal gas: }\ \sqrt{\frac{2}{3N}}\approx 1\times10^{-12}\ \text{ for one mole}", 0, -2.3, 36, 11, GRNc)
        t1 = N("fluctuation (heat capacity) = response to temperature", 0, -3.3, GREY_B, 22, 12)
        self.nar("The microcanonical system has a sharp energy. The canonical system can have any energy. So why should both give the same thermodynamics? To find out, measure the spread. Differentiate the average energy with respect to beta, keeping the levels fixed. The quotient rule gives minus the average of E squared, plus the square of the average. That is minus the mean square fluctuation. Converting beta to temperature, the mean square fluctuation equals k T squared times the heat capacity. This links a spontaneous fluctuation to the response of the system to heating. Both U and the heat capacity grow like N. So the relative spread falls like one over the square root of N. For an ideal gas it is the square root of two over three N. For one mole that is about one part in a million million. In practice the energy is as sharp as in the microcanonical case.",
                 [FadeIn(h)],
                 still(),
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 Create(B(a2, BLUEc)),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 FadeIn(t1),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 still(),
                 still())

    def sc23_gauss(self):
        h = H("Most probable energy equals mean energy")
        N0 = 10
        ax = Ax(-6.0, -2.7, 6.0, 4.2, (0, 2.2), (0, 3.2))
        fr = ax.frame("E / U", "values relative to E = U (N = 10)")
        n = 1.5 * N0
        fg = ax.curve(lambda x: x ** (n - 1), GRNc, 0.01, 2.2)
        fb = ax.curve(lambda x: np.exp(-n * (x - 1)), HOT, 0.01, 2.2)
        fp = ax.curve(lambda x: x ** (n - 1) * np.exp(-n * (x - 1)), GLD, 0.01, 2.2)
        lg = ax.lab("g(E)", 1.26, 3.0, GRNc)
        lb = ax.lab("exp(−βE)", 0.55, 3.0, HOT)
        lpr = ax.lab("product", 1.6, 0.75, GLD)
        u1 = ax.seg((1, 0), (1, 1.1), WHITE)
        tk = VGroup(ax.tick(1, "1"), ax.tick(2, "2"))
        a1 = E(r"\left.\frac{\partial}{\partial E}\left[e^{-\beta E}g(E)\right]\right|_{E^*}=0", 3.8, 2.3, 34, 5.6)
        a2 = E(r"\left.\frac{\partial\ln g}{\partial E}\right|_{E^*}=\beta", 3.8, 1.0, 36, 5)
        a3 = E(r"S=k\ln g\ \Rightarrow\ E^*=U", 3.8, -0.3, 36, 5.6, GLD)
        t1 = N("ideal gas, N = 10:\nE* is 14/15 of U", 3.8, -1.5, GREY_B, 22, 5.6)
        t2 = N("width about 0.26 U", 3.8, -2.2, GREY_B, 22, 5.6)
        t3 = N("width / U falls as 1/√N", 3.8, -2.9, GRNc, 22, 5.6)
        self.nar("Now look at the whole probability curve for the energy. It is the product of two factors. The density of states rises very steeply with energy. The Boltzmann factor falls steeply. Their product therefore has a sharp peak somewhere in between. Set the derivative to zero to find it. The condition says the slope of log g equals beta. Since k log g is the entropy, this is the thermodynamic definition of temperature. So the most probable energy equals the mean energy. Here are the curves for a gas of only ten molecules. The peak sits at fourteen fifteenths of the mean, and the width is about a quarter of it. As N grows, the peak moves onto the mean, and the relative width shrinks to nothing.",
                 [FadeIn(h), FadeIn(fr), FadeIn(tk)],
                 [Create(fg), FadeIn(lg)],
                 [Create(fb), FadeIn(lb)],
                 [cont(Create(fp), 3), FadeIn(lpr)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 Create(u1),
                 [FadeIn(t1), FadeIn(t2)],
                 FadeIn(t3),
                 still())

    def sc24_AUTS(self):
        h = H("The canonical free energy agrees with U − TS")
        a1 = E(r"\ln\!\left[e^{-\beta E}g(E)\right]\simeq-\beta(U-TS)-\frac{(E-U)^2}{2kT^2C_V}", 0, 2.3, 40, 11)
        t1 = N("second order expansion about E = U: a Gaussian of variance kT²Cᵥ", 0, 1.35, GREY_B, 22, 12)
        a2 = E(r"Q\simeq e^{-\beta(U-TS)}\int_{-\infty}^{\infty}e^{-(E-U)^2/2kT^2C_V}\,dE=e^{-\beta(U-TS)}\sqrt{2\pi kT^2C_V}", 0, 0.15, 36, 12)
        a3 = E(r"A=-kT\ln Q\simeq(U-TS)-\tfrac12kT\ln(2\pi kT^2C_V)", 0, -1.3, 40, 11)
        t2 = N("first term: order N.  last term: order ln N", 0, -2.2, GRNc, 24, 12)
        a4 = E(r"A\simeq U-TS", 0, -3.2, 46, 8, GLD)
        self.nar("We can make the agreement explicit. Expand the logarithm of the probability about the mean energy, up to the square term. The constant piece involves U and the entropy S, which was defined microcanonically. The square term gives a Gaussian whose variance is exactly k T squared C V. Now integrate over energy to get the partition function. The Gaussian integral gives the square root of two pi times the variance. Taking minus k T times the logarithm gives the canonical free energy. The first part is proportional to N. The correction grows only like log N, so it is negligible. The canonical free energy therefore equals U minus T S. The two ensembles are equivalent for large systems.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 Create(B(a1, GREY_D)),
                 FadeIn(t1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(t2),
                 still(),
                 [FadeIn(a4), Create(B(a4))],
                 still())

    # ------------------------------------------------------------ 3.7
    def sc25_equip(self):
        h = H("The equipartition theorem")
        a1 = E(r"\left\langle x_i\frac{\partial H}{\partial x_j}\right\rangle=\frac{\int x_i\,\frac{\partial H}{\partial x_j}\,e^{-\beta H}\,d\omega}{\int e^{-\beta H}\,d\omega}", -3.2, 2.1, 34, 6.6)
        t0 = N("xᵢ, xⱼ: any two of the coordinates or momenta", 3.6, 2.1, GREY_B, 22, 6)
        a2 = E(r"\int x_i\frac{\partial H}{\partial x_j}e^{-\beta H}dx_j=\Big[-kT\,x_ie^{-\beta H}\Big]_{\rm ends}+kT\int\frac{\partial x_i}{\partial x_j}e^{-\beta H}dx_j", 0, 0.4, 36, 12)
        t1 = N("at the extreme values H is infinite, so the boundary term vanishes", 0, -0.6, GREY_B, 22, 12)
        a3 = E(r"\left\langle x_i\frac{\partial H}{\partial x_j}\right\rangle=\delta_{ij}\,kT", 0, -1.7, 48, 10, GLD)
        a4 = E(r"\left\langle p_i\frac{\partial H}{\partial p_i}\right\rangle=\left\langle p_i\dot q_i\right\rangle=kT,\qquad\left\langle q_i\frac{\partial H}{\partial q_i}\right\rangle=-\left\langle q_i\dot p_i\right\rangle=kT", 0, -3.1, 34, 12)
        self.nar("Classical statistical mechanics has two general theorems. To get them, average a coordinate or momentum times a derivative of the Hamiltonian. The indices can refer to any two of the coordinates and momenta. Integrate by parts over the variable x j. There is a boundary term, evaluated at the extreme values of x j. There the energy is infinite, either at a wall or at infinite momentum, so the factor vanishes. What remains contains the derivative of x i with respect to x j. That is one if they are the same variable, and zero otherwise. So the average is k T times the Kronecker delta, whatever the Hamiltonian is. Choosing momenta, and then positions, and using Hamilton's equations, gives these two special cases.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(t0),
                 FadeIn(a2),
                 Create(B(a2, GREY_D)),
                 FadeIn(t1),
                 still(),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 FadeIn(a4))

    def sc26_quadratic(self):
        h = H("Every square term carries kT/2")
        a1 = E(r"H=\sum_jA_jP_j^2+\sum_jB_jQ_j^2", -3.3, 2.3, 36, 6)
        a2 = E(r"\sum_j\left(P_j\frac{\partial H}{\partial P_j}+Q_j\frac{\partial H}{\partial Q_j}\right)=2H", 3.5, 2.3, 34, 6)
        a3 = E(r"\langle H\rangle=\tfrac12\,f\,kT", 0, 0.9, 50, 9, GLD)
        t1 = N("f = number of square terms with non-zero coefficient", 0, 0.0, GREY_B, 22, 12)
        ex = VGroup(N("monatomic molecule: 3 square terms,  C = 3k/2", -2.6, -1.0, BLUEc, 24, 9),
                    N("1D oscillator: 2 square terms,  C = k", -2.6, -1.7, GRNc, 24, 9),
                    N("atom in a solid: 6 square terms,  C = 3k", -2.6, -2.4, HOT, 24, 9))
        t2 = N("per mole of solid: about 25 J per K (law of Dulong and Petit)", -0.0, -3.1, GLD, 22, 12)
        t3 = N("fails when a motion is frozen out by quantum effects", 0, -3.65, REDc, 20, 12)
        mol = VGroup(D(4.6, -1.5, BLUEc, 0.3), V((4.6, -1.5), (5.7, -1.5), WHITE), V((4.6, -1.5), (4.6, -0.6), WHITE), V((4.6, -1.5), (3.9, -2.2), WHITE))
        self.nar("The most useful case is a Hamiltonian that is a sum of squares. Many systems can be written this way, using suitable coordinates P and Q. For such a sum, each variable times its derivative adds up to twice H. The theorem says each of those averages is k T. Therefore the average energy is one half k T for every square term. This is the equipartition of energy. A monatomic molecule has three squared momenta, so its heat capacity is three halves k. A one dimensional oscillator has a momentum square and a position square, giving k. An atom held in a solid oscillates in three directions, giving three k. Per mole that is about twenty five joules per kelvin, close to what many solids show at room temperature. The theorem holds only if each motion can be freely excited. When the temperature is too low for that, quantum mechanics freezes the motion out.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 FadeIn(t1),
                 [FadeIn(ex[0]), FadeIn(mol)],
                 FadeIn(ex[1]),
                 FadeIn(ex[2]),
                 FadeIn(t2),
                 still(),
                 FadeIn(t3))

    def sc27_virial(self):
        h = H("The virial theorem")
        a1 = E(r"\mathcal{V}=\left\langle\sum_iq_i\dot p_i\right\rangle=-3NkT", 3.0, 2.3, 40, 7, GLD)
        t1 = N("virial: positions times forces, summed", 3.0, 1.4, GREY_B, 22, 6.4)
        box1 = R(-3.8, 0.1, 4.6, 3.6, GREY_B, 0.05, 4)
        gas = cloud(-3.8, 0.1, 4.0, 3.0, 24, BLUEc, 9)
        forces = VGroup(*[V((-6.1, y), (-5.4, y), REDc) for y in (-0.9, 0.1, 1.1)], *[V((-1.5, y), (-2.2, y), REDc) for y in (-0.9, 0.1, 1.1)],
                        *[V((x, 1.9), (x, 1.2), REDc) for x in (-4.8, -3.8, -2.8)], *[V((x, -1.7), (x, -1.0), REDc) for x in (-4.8, -3.8, -2.8)])
        lf = N("walls push inward: force −P dS", -3.8, -2.4, REDc, 22, 5.6)
        a2 = E(r"\mathcal{V}_0=-P\oint_S\mathbf{r}\cdot d\mathbf{S}=-P\int_V(\nabla\cdot\mathbf{r})\,dV=-3PV", 3.0, 0.3, 34, 7.2)
        a3 = E(r"PV=NkT", 3.0, -1.0, 46, 6, GLD)
        a4 = E(r"\mathcal{V}=-2\langle K\rangle,\qquad K=\tfrac32NkT", 3.0, -2.2, 36, 7)
        t2 = N("K: total kinetic energy", 3.0, -3.1, GREY_B, 22, 6)
        self.nar("The second case gives the virial theorem. The virial is the average of each position times the force on that particle, summed over everything. By Hamilton's equations the force is the rate of change of momentum. So from the theorem, the virial equals minus three N k T, whatever the forces are. Take a gas without interactions. The only forces come from the walls, which push inward with pressure P. Add up position dot force over the whole surface. The divergence theorem turns it into a volume integral. The divergence of the position vector is three. So the virial of the gas is minus three P V. Setting the two equal gives the ideal gas law. We also see that the virial is minus twice the average kinetic energy.",
                 [FadeIn(h)],
                 [FadeIn(t1), Create(box1), FadeIn(gas)],
                 still(),
                 FadeIn(a1),
                 still(),
                 [LaggedStart(*[Create(f) for f in forces], lag_ratio=0.05), FadeIn(lf)],
                 FadeIn(a2),
                 Create(B(a2, GREY_D)),
                 still(),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 [FadeIn(a4), FadeIn(t2)])

    def sc28_vireos(self):
        h = H("Interacting particles: the virial equation of state")
        pos = [(-5.6, 0.9), (-4.2, 1.3), (-3.0, 0.2), (-4.7, -0.4), (-3.5, -1.3), (-5.5, -1.4)]
        ds = VGroup(*[D(x, y, BLUEc, 0.2) for x, y in pos])
        pairs = [(0, 1), (1, 2), (0, 3), (2, 3), (3, 4), (3, 5), (4, 5)]
        ls = VGroup(*[L(pos[i], pos[j], GREY_D, 2) for i, j in pairs])
        lr = N("pair potential u(r), separation r", -4.3, -2.4, GREY_B, 20, 6.4)
        a1 = E(r"\frac{PV}{NkT}=1-\frac{1}{NdkT}\left\langle\sum_{i<j}\frac{\partial u(r_{ij})}{\partial r_{ij}}\,r_{ij}\right\rangle", 2.9, 1.8, 36, 7.4, GLD)
        t1 = N("d: number of space dimensions", 2.9, 0.4, GREY_B, 22, 6.4)
        t2 = N("repulsion (u falling with r) raises the pressure", 2.9, -0.6, HOT, 22, 7)
        t3 = N("attraction (u rising with r) lowers it", 2.9, -1.4, BLUEc, 22, 7)
        t4 = N("used in computer simulations to measure pressure", 2.9, -2.5, GRNc, 22, 7)
        self.nar("The virial theorem is also useful when the particles do interact. Suppose every pair has a potential energy u that depends on their separation r. Then the pair forces add their own contribution to the virial. In d space dimensions, the pressure equals the ideal value plus a correction. The correction is the average of r times the derivative of u, summed over all pairs. If the force is repulsive, u decreases with r, and the pressure goes up. If the force is attractive, the pressure goes down. This is called the virial equation of state, and computer simulations use it to measure pressure.",
                 [FadeIn(h), FadeIn(ds)],
                 [Create(ls), FadeIn(lr)],
                 still(),
                 [FadeIn(a1), FadeIn(t1)],
                 Create(B(a1)),
                 FadeIn(t2),
                 FadeIn(t3),
                 FadeIn(t4))

    # ------------------------------------------------------------ 3.8
    def sc29_classosc(self):
        h = H("N classical harmonic oscillators")
        xs = np.linspace(-6.4, -1.4, 4)

        def osc(x, y):
            end = y + 0.22
            pts = [P2(x + 0.18 * (-1) ** k * (0 < k < 12), 1.8 - (1.8 - end) * k / 12) for k in range(13)]
            return VGroup(VMobject(color=GREY_B, stroke_width=3).set_points_as_corners(pts), D(x, y, BLUEc, 0.22))
        spr = VGroup(*[osc(x, -0.3) for x in xs])
        t0 = N("N independent, localized (distinguishable) oscillators", -3.9, -1.3, GREY_B, 22, 5.6)
        a1 = E(r"H=\tfrac12m\omega^2q^2+\frac{p^2}{2m}", 3.1, 2.3, 36)
        a2 = E(r"Q_1=\int\!\!\int e^{-\beta H}\frac{dq\,dp}{h}=\frac{kT}{\hbar\omega}", 3.1, 1.0, 38, col=GLD)
        a3 = E(r"Q_N=Q_1^N=\left(\frac{kT}{\hbar\omega}\right)^{N}\quad(\text{no }N!)", 3.1, -0.3, 36)
        a4 = E(r"A=NkT\ln\frac{\hbar\omega}{kT},\ \ \mu=\frac{A}{N},\ \ P=0", 3.1, -1.6, 34)
        a5 = E(r"S=Nk\left[\ln\frac{kT}{\hbar\omega}+1\right],\ \ U=NkT,\ \ C_V=Nk", -0.0, -2.9, 36, 12, GRNc)
        t1 = N("ω: angular frequency, ħ = h / 2π", -3.9, -2.0, GREY_B, 20, 5.6)
        self.nar("Our next system is a set of N oscillators that are practically independent. They matter a great deal, because radiation and lattice vibrations both reduce to them. Start with classical oscillators of mass m and angular frequency omega. For one oscillator the integral is a product of two Gaussians. The result is k T over h bar omega. You can read it as the number of accessible states, thermal energy divided by level spacing. The oscillators are fixed to their own places, so they are distinguishable. So we take the N th power and do not divide by N factorial. The free energy, chemical potential and pressure follow. The pressure is zero, because no energy level depends on volume. The energy is N k T, one k T per oscillator. That is two square terms of one half k T each, exactly as equipartition says.",
                 [FadeIn(h), FadeIn(spr)],
                 [LaggedStart(*[Transform(s, osc(x, -0.3 - 0.3 * (-1) ** i)) for i, (s, x) in enumerate(zip(spr, xs))], lag_ratio=0.1)],
                 [FadeIn(a1), FadeIn(t1)],
                 still(),
                 [FadeIn(a2), Create(B(a2))],
                 still(),
                 FadeIn(t0),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 Create(B(a5, GRNc)))

    def sc30_qosc(self):
        h = H("Quantum oscillators")
        ax = Ax(-6.2, -2.8, 3.8, 4.6, (-2, 2), (0, 5))
        par = ax.curve(lambda x: 1.2 * x * x, GREY_B, -2, 2)
        lv = VGroup(*[ax.seg((-np.sqrt((n + 0.5) / 1.2), n + 0.5), (np.sqrt((n + 0.5) / 1.2), n + 0.5), BLUEc, 4, False) for n in range(4)])
        lbl = VGroup(*[ax.lab("n = %d" % n, 2.6, n + 0.5, BLUEc) for n in range(4)])
        a1 = E(r"\varepsilon_n=\left(n+\tfrac12\right)\hbar\omega,\quad n=0,1,2,\ldots", 3.1, 2.4, 36, 7)
        a2 = E(r"Q_1=\sum_{n=0}^{\infty}e^{-\beta(n+1/2)\hbar\omega}=\frac{e^{-\beta\hbar\omega/2}}{1-e^{-\beta\hbar\omega}}", 3.1, 1.1, 36, 7.2)
        a3 = E(r"Q_1=\left[2\sinh\left(\tfrac12\beta\hbar\omega\right)\right]^{-1},\qquad Q_N=Q_1^N", 3.1, -0.2, 36, 7.2, GLD)
        a4 = E(r"A=N\left[\tfrac12\hbar\omega+kT\ln\left(1-e^{-\beta\hbar\omega}\right)\right]", 3.1, -1.5, 36, 7.2)
        a5 = E(r"S=Nk\left[\frac{\beta\hbar\omega}{e^{\beta\hbar\omega}-1}-\ln\left(1-e^{-\beta\hbar\omega}\right)\right]", 3.1, -2.8, 34, 7.2)
        t1 = N("evenly spaced levels", -4.3, -3.4, GREY_B, 22, 4)
        self.nar("Real oscillators are quantum mechanical. The allowed energies are n plus one half, times h bar omega, with n a whole number. So the levels are evenly spaced, and even the lowest has half a quantum, the zero point energy. The partition function of one oscillator is a geometric series. Summing it gives this closed form. It can also be written using a hyperbolic sine. Again N independent oscillators give the N th power. The free energy is the zero point energy, plus a thermal part. Differentiating with respect to temperature gives the entropy.",
                 [FadeIn(h), Create(par), FadeIn(t1)],
                 [FadeIn(a1), Create(lv), FadeIn(lbl)],
                 Indicate(lv[0], color=GLD),
                 FadeIn(a2),
                 Create(B(a2, BLUEc)),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5))

    def sc31_qosc_energy(self):
        h = H("Energy of a quantum oscillator")
        a1 = E(r"\frac{U}{N}=\frac{\hbar\omega}{2}\coth\frac{\beta\hbar\omega}{2}=\hbar\omega\left[\frac12+\frac{1}{e^{\beta\hbar\omega}-1}\right]", -3.0, 2.4, 34, 7)
        ax = Ax(-5.6, -3.0, 6.0, 4.0, (0, 3), (0, 3.2))
        fr = ax.frame("kT / ħω", "mean energy / ħω")
        c1 = ax.curve(lambda t: 1 / np.expm1(1 / t), GRNc, 0.04, 3)
        c2 = ax.curve(lambda t: 0.5 + 1 / np.expm1(1 / t), GLD, 0.04, 3)
        c3 = ax.curve(lambda t: t, HOT, 0, 3)
        l1 = ax.lab("Planck", 3.45, 2.3, GRNc)
        l2 = ax.lab("quantum", 3.45, 2.75, GLD)
        l3 = ax.lab("classical kT", 3.0, 3.35, HOT)
        tk = VGroup(ax.tick(1, "1"), ax.tick(2, "2"), ax.tick(3, "3"))
        t1 = N("always at least kT: no equipartition", 4.5, 1.4, GLD, 22, 4.6)
        t2 = N("kT = ħω/5 : U = 1.014 (ħω/2), almost pure zero point", 4.5, 0.3, BLUEc, 20, 4.6)
        t3 = N("kT = ħω : U = 1.08 kT", 4.5, -0.9, WHITE, 22, 4.6)
        t4 = N("kT = 10 ħω : U = 1.001 kT", 4.5, -1.7, WHITE, 22, 4.6)
        t5 = N("without zero point: U → kT − ħω/2", 4.5, -2.7, GRNc, 20, 4.6)
        self.nar("The mean energy per oscillator has a simple form. It is the zero point half quantum, plus one over an exponential minus one, in units of the quantum. Plot it against temperature. At low temperature it sits flat at the zero point value. At k T equal to one fifth of the quantum, it is still within two percent of it. The classical prediction, k T, is a straight line through the origin. The quantum energy always lies above it, so equipartition fails. But the gap closes at high temperature. At k T equal to the quantum, the energy is eight percent above k T. At ten quanta, the difference is one part in a thousand. If we leave out the zero point term, we get the curve known as Planck's oscillator. It lies below k T by half a quantum at high temperature.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 [FadeIn(fr), FadeIn(tk)],
                 [cont(Create(c2), 3), FadeIn(l2)],
                 FadeIn(t2),
                 [Create(c3), FadeIn(l3)],
                 FadeIn(t1),
                 still(),
                 FadeIn(t3),
                 FadeIn(t4),
                 [Create(c1), FadeIn(l1)],
                 FadeIn(t5))

    def sc32_qosc_C(self):
        h = H("Freezing out: the heat capacity")
        a1 = E(r"\frac{C_V}{Nk}=(\beta\hbar\omega)^2\,\frac{e^{\beta\hbar\omega}}{\left(e^{\beta\hbar\omega}-1\right)^2}", -3.2, 2.2, 40, 6.6, GLD)
        ax = Ax(-5.8, -2.8, 5.6, 3.4, (0, 2), (0, 1.1))
        fr = ax.frame("kT / ħω", "C / Nk")
        cu = ax.curve(lambda t: (1 / t) ** 2 * np.exp(1 / t) / np.expm1(1 / t) ** 2, GLD, 0.04, 2)
        one = ax.seg((0, 1), (2, 1), HOT)
        lo = ax.lab("classical value", 1.5, 1.08, HOT)
        tk = VGroup(ax.tick(1, "1"), ax.tick(2, "2"))
        a2 = E(r"\Theta=\hbar\omega/k", 3.6, 1.6, 40, 5)
        t1 = N("carbon monoxide vibration:\nΘ ≈ 3100 K", 3.6, 0.5, WHITE, 22, 6)
        t2 = N("at 300 K: C / Nk ≈ 0.003", 3.6, -0.3, BLUEc, 24, 6)
        t3 = N("the vibration is frozen out", 3.6, -1.1, BLUEc, 22, 6)
        t4 = N("same C for the Planck oscillator: a constant shift in U does not matter", 3.6, -2.4, GREY_B, 20, 6)
        self.nar("The heat capacity shows the freezing directly. It depends only on the ratio of the quantum to k T. At high temperature it approaches the classical value, one k per oscillator, from below. At low temperature it vanishes exponentially. To excite the first level costs a whole quantum, and thermal energy is rarely enough. It helps to define a characteristic temperature, the quantum divided by k. For the vibration of a carbon monoxide molecule it is about three thousand one hundred kelvin. So at room temperature the vibration contributes only three thousandths of k. This is why classical theory overestimates the heat capacity of gases and solids. The zero point energy makes no difference here, because it is a constant.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 [FadeIn(fr), FadeIn(tk), cont(Create(cu), 3)],
                 [Create(one), FadeIn(lo)],
                 still(),
                 FadeIn(a2),
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(t3),
                 FadeIn(t4))

    def sc33_oscdos(self):
        h = H("Density of states of N oscillators")
        a1 = E(r"Q_N=e^{-N\beta\hbar\omega/2}\left(1-e^{-\beta\hbar\omega}\right)^{-N}=\sum_{R=0}^{\infty}\binom{N+R-1}{R}e^{-\beta\hbar\omega\left(\frac N2+R\right)}", 0, 2.35, 36, 12)
        a2 = E(r"g(E)=\sum_{R=0}^{\infty}\binom{N+R-1}{R}\,\delta\!\left(E-\left[R+\tfrac12N\right]\hbar\omega\right)", 0, 1.0, 36, 12, GLD)
        t1 = N("R: number of quanta above the zero point energy", 0, 0.1, GREY_B, 22, 12)
        order = [1, 1, 1, 0, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1]
        row = VGroup()
        for i, o in enumerate(order):
            x = -5.5 + 0.5 * i
            row.add(D(x, -1.2, BLUEc, 0.16) if o else L((x, -1.6), (x, -0.8), HOT, 6))
        t2 = N("R = 17 quanta (dots) in N = 7 oscillators (6 partitions)", 0, -2.1, WHITE, 22, 12)
        a3 = E(r"\frac{(R+N-1)!}{R!\,(N-1)!}=\frac{23!}{17!\,6!}=100\,947", 0, -3.1, 40, 11, GRNc)
        self.nar("We can now use the other route, from Q to the density of states. Write Q for N oscillators, and expand it with the binomial series. Each term is a Boltzmann factor with an integer number R of quanta above the zero point. Comparing with the Laplace transform, the density of states is a set of sharp spikes. Each spike sits at an allowed energy, with a weight given by a binomial coefficient. That weight has a simple meaning. It counts the ways to hand out R identical quanta to N distinct oscillators. Picture the quanta as dots in a row, cut into boxes by N minus one dividers. Each arrangement of dots and dividers is one microstate. For seven oscillators and seventeen quanta, there are one hundred thousand, nine hundred and forty seven of them.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 Create(B(a2)),
                 [FadeIn(t1)],
                 still(),
                 [LaggedStart(*[FadeIn(m) for m in row], lag_ratio=0.05), FadeIn(t2)],
                 still(),
                 [FadeIn(a3), Create(B(a3, GRNc))])

    def sc34_oscmicro(self):
        h = H("The microcanonical route agrees")
        a1 = E(r"S\simeq k\left[(R+N)\ln(R+N)-R\ln R-N\ln N\right]", 0, 2.3, 40, 11)
        a2 = E(r"\frac1T=\left(\frac{\partial S}{\partial E}\right)_N=\frac{k}{\hbar\omega}\ln\frac{R+N}{R}", 0, 0.9, 40, 11)
        a3 = E(r"\frac{E}{N}=\frac{\hbar\omega}{2}\,\frac{e^{\hbar\omega/kT}+1}{e^{\hbar\omega/kT}-1}", 0, -0.6, 44, 11, GLD)
        t1 = N("identical to the canonical mean energy", 0, -1.65, GRNc, 24, 12)
        a4 = E(r"R\gg N:\quad\Omega\simeq\frac{R^{N-1}}{(N-1)!},\quad S\simeq Nk\left[\ln\frac{E}{N\hbar\omega}+1\right],\quad\frac EN\simeq kT", 0, -2.9, 36, 12)
        self.nar("Treat that count as omega, and take its logarithm with Stirling's formula. This is the entropy of the isolated set of oscillators. Differentiate with respect to energy to get the temperature. The number R is just the energy, in quanta, beyond the zero point. Solve for the energy. It is exactly the canonical result, once again. Finally take the classical limit, many quanta per oscillator. The count becomes R to the N minus one, over a factorial. The energy per oscillator is then k T, as before.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 FadeIn(a2),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 FadeIn(t1),
                 FadeIn(a4),
                 still(),
                 Create(B(a4, HOT)))

    # ------------------------------------------------------------ 3.9
    def sc35_para(self):
        h = H("Paramagnetism: the model")
        rng = np.random.default_rng(3)
        angs = rng.uniform(0, TAU, 20)
        pos = [(-6.0 + 1.0 * i, 1.4 - 1.0 * j) for j in range(4) for i in range(5)]
        arrows = VGroup(*[V((x - 0.3 * np.cos(a), y - 0.3 * np.sin(a)), (x + 0.3 * np.cos(a), y + 0.3 * np.sin(a)), BLUEc) for (x, y), a in zip(pos, angs)])
        al = np.where(rng.random(20) < 0.8, PI / 2 + rng.normal(0, 0.45, 20), rng.uniform(0, TAU, 20))
        arrows2 = VGroup(*[V((x - 0.3 * np.cos(a), y - 0.3 * np.sin(a)), (x + 0.3 * np.cos(a), y + 0.3 * np.sin(a)), HOT) for (x, y), a in zip(pos, al)])
        fld = V((-0.6, -1.6), (-0.6, 1.4), GLD, 6, 0.3)
        lH = N("field H", -0.6, -2.0, GLD, 22, 2)
        t1 = N("N identical dipoles, moment μ, fixed in place, not interacting", 3.6, 2.3, WHITE, 22, 6)
        a1 = E(r"E=-\mu_0\mu H\sum_{i=1}^{N}\cos\theta_i", 3.6, 1.0, 38, 6)
        a2 = E(r"Q_N=Q_1^N,\qquad Q_1=\sum e^{\beta\mu_0\mu H\cos\theta}", 3.6, -0.3, 34, 6)
        a3 = E(r"M_z=N\langle\mu\cos\theta\rangle=\frac{N}{\beta\mu_0}\frac{\partial}{\partial H}\ln Q_1", 3.6, -1.7, 34, 6, GLD)
        t2 = N("μ0: vacuum permeability;  θ: angle between dipole and field", 3.6, -2.9, GREY_B, 20, 6.2)
        t3 = N("illustrative orientations", -4.0, -2.4, GREY_B, 20, 4)
        self.nar("The last example is a set of N magnetic dipoles, each with magnetic moment mu. They sit at fixed places, so they are distinguishable, and they do not interact. A magnetic field H tries to line them up. Thermal motion works against this and scrambles their directions. The energy of a dipole is minus mu zero mu H times the cosine of its angle to the field. Since the dipoles are independent, the partition function is the single dipole function to the power N. The total magnetization along the field is N times the average of mu cosine theta. It is obtained by differentiating log Q one with respect to the field. So everything reduces to computing Q one.",
                 [FadeIn(h), FadeIn(arrows), FadeIn(t1), FadeIn(t3)],
                 still(),
                 [Create(fld), FadeIn(lH), Transform(arrows, arrows2)],
                 [Transform(arrows, arrows2.copy().set_color(HOT))],
                 [FadeIn(a1), FadeIn(t2)],
                 FadeIn(a2),
                 FadeIn(a3),
                 Create(B(a3)),
                 still())

    def sc36_langevin(self):
        h = H("Classical dipoles: the Langevin function")
        a1 = E(r"h=\beta\mu_0\mu H", -5.0, 2.45, 36, 3.6)
        a2 = E(r"Q_1=\int_0^{2\pi}\!\!\int_0^{\pi}e^{h\cos\theta}\sin\theta\,d\theta\,d\phi=4\pi\frac{\sinh h}{h}", 1.8, 2.45, 34, 8.4)
        a3 = E(r"\frac{M_z}{N\mu}=\coth h-\frac1h\equiv L(h)", -3.2, 1.2, 40, 6.6, GLD)
        ax = Ax(0.9, -2.8, 5.0, 2.8, (0, 10), (0, 1.1))
        fr = ax.frame("h = μ0 μH / kT", "L(h)")
        cu = ax.curve(lambda x: 1 / np.tanh(x) - 1 / x, GLD, 0.02, 10)
        sl = ax.curve(lambda x: x / 3, GREY_B, 0, 3.2, w=2.5)
        one = ax.seg((0, 1), (10, 1), HOT)
        tk = VGroup(ax.tick(2, "2"), ax.tick(5, "5"), ax.tick(10, "10"))
        t1 = N("strong field or low T:\nsaturation, L → 1", -3.6, -0.1, HOT, 22, 6.4)
        a4 = E(r"h\ll1:\ \ L(h)=\frac h3-\frac{h^3}{45}+\ldots", -3.4, -1.1, 36, 6)
        a5 = E(r"\chi=\lim_{H\to0}\frac1V\left(\frac{\partial M_z}{\partial H}\right)_T=\frac{N}{V}\frac{\mu_0\mu^2}{3kT}=\frac{C}{T}", -3.4, -2.3, 36, 6.6, GRNc)
        t2 = N("Curie's law; C is the Curie constant", -3.4, -3.4, GREY_B, 22, 6)
        self.nar("First treat the dipoles classically, free to point in any direction. It is convenient to define h, the ratio of magnetic to thermal energy. We integrate the Boltzmann factor over all solid angles. The integral is elementary. Differentiating its logarithm gives the average alignment, cotangent hyperbolic h minus one over h. This is the Langevin function. At large h the dipoles are nearly all aligned, and the magnetization saturates. At small h the function is h over three. So the magnetization is proportional to the field. The susceptibility, magnetization per volume per unit field, then varies as one over temperature. This is Curie's law, and it is seen clearly in many dilute magnetic salts.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 [FadeIn(a3), Create(B(a3))],
                 [FadeIn(fr), FadeIn(tk), cont(Create(cu), 3)],
                 [Create(one), FadeIn(t1)],
                 [FadeIn(a4), Create(sl)],
                 still(),
                 FadeIn(a5),
                 FadeIn(t2))

    def sc37_brillouin(self):
        h = H("Quantum dipoles: only some orientations")
        o = (-4.3, -0.3)
        sph = Circle(radius=2.0, color=GREY_D, stroke_width=2).move_to(P2(*o))
        axis = V((-4.3, -2.6), (-4.3, 2.4), GLD, 4)
        vecs = VGroup()
        for m in (-1.5, -0.5, 0.5, 1.5):
            z = 2.0 * m / np.sqrt(1.5 * 2.5)
            x = np.sqrt(4.0 - z * z)
            vecs.add(VGroup(V(o, (o[0] + x, o[1] + z), BLUEc), DashedLine(P2(o[0], o[1] + z), P2(o[0] + x, o[1] + z), color=GREY_B, stroke_width=2),
                            words("m = %+d/2" % int(2 * m), 20, BLUEc).move_to(P2(o[0] + x + 0.8, o[1] + z))))
        lj = N("J = 3/2 : four orientations", -4.3, -3.2, GREY_B, 22, 5)
        a1 = E(r"\mu_z=g\,\mu_B\,m,\quad m=-J,-J+1,\ldots,J", 3.0, 2.3, 36, 7)
        a2 = E(r"\mu_B=\frac{e\hbar}{2m_e},\qquad\mu^2=g^2\mu_B^2J(J+1)", 3.0, 1.2, 34, 7)
        a3 = E(r"g=\frac32+\frac{S(S+1)-L(L+1)}{2J(J+1)}", 3.0, 0.0, 34, 7)
        a4 = E(r"x=\beta(g\mu_BJ)\mu_0H,\qquad Q_1=\sum_{m=-J}^{J}e^{mx/J}", 3.0, -1.3, 34, 7)
        a5 = E(r"Q_1=\frac{\sinh\left[\left(1+\frac{1}{2J}\right)x\right]}{\sinh\left[\frac{x}{2J}\right]}", 3.0, -2.8, 38, 7, GLD)
        self.nar("Quantum mechanics changes one thing. A magnetic moment is tied to angular momentum, so its component along the field is quantized. It equals g times the Bohr magneton times m. The quantum number m runs from minus J to plus J in steps of one. So there are only two J plus one orientations. The Bohr magneton is the electron charge times h bar, over twice the electron mass. The factor g, called the Lande factor, is one for purely orbital moments and two for pure spin. In general it depends on the spin S and orbital number L. Now the integral over angles becomes a finite sum. Define x as the magnetic energy of a fully aligned dipole over k T. The sum is a geometric series. It gives a ratio of two hyperbolic sines.",
                 [FadeIn(h), Create(sph), Create(axis)],
                 [FadeIn(vecs[2]), FadeIn(vecs[3])],
                 FadeIn(a1),
                 [FadeIn(vecs[0]), FadeIn(vecs[1])],
                 FadeIn(lj),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 still(),
                 FadeIn(a4),
                 still(),
                 [FadeIn(a5), Create(B(a5))])

    def sc38_BJ(self):
        h = H("The Brillouin function")
        a1 = E(r"\frac{\bar\mu_z}{g\mu_BJ}=B_J(x)=\left(1+\tfrac{1}{2J}\right)\coth\left[\left(1+\tfrac{1}{2J}\right)x\right]-\tfrac{1}{2J}\coth\frac{x}{2J}", 0, 2.4, 36, 12, GLD)
        ax = Ax(-6.0, -2.8, 5.8, 3.8, (0, 5), (0, 1.08))
        fr = ax.frame("x", "alignment")

        def BJ(J):
            a = 1 + 1 / (2 * J)
            b = 1 / (2 * J)
            return lambda x: a / np.tanh(a * x) - b / np.tanh(b * x)
        c1 = ax.curve(BJ(0.5), HOT, 0.02, 5)
        c2 = ax.curve(BJ(1.5), GRNc, 0.02, 5)
        c3 = ax.curve(BJ(3.5), BLUEc, 0.02, 5)
        c4 = DashedVMobject(ax.curve(lambda x: 1 / np.tanh(x) - 1 / x, WHITE, 0.02, 5, w=3), num_dashes=45)
        one = ax.seg((0, 1), (5, 1))
        tk = VGroup(ax.tick(1, "1"), ax.tick(3, "3"), ax.tick(5, "5"))
        lg = VGroup(N("J = 1/2 : tanh x", 3.8, 1.2, HOT, 22, 5), N("J = 3/2", 3.8, 0.6, GRNc, 22, 5), N("J = 7/2", 3.8, 0.0, BLUEc, 22, 5), N("J → ∞ : Langevin (dashed)", 3.8, -0.6, WHITE, 22, 5.6))
        a2 = E(r"x\ll1:\ B_J\simeq\frac{x}{3}\left(1+\frac1J\right)", 3.8, -1.7, 34, 5.6)
        a3 = E(r"C_J=\frac NV\frac{\mu_0g^2\mu_B^2J(J+1)}{3k}=\frac{N}{V}\frac{\mu_0\mu^2}{3k}", 3.8, -2.9, 34, 6.2, GRNc)
        self.nar("Differentiating log Q one gives the average moment. In units of its largest value, it is the Brillouin function of order J. Plot it for several values of J. All curves rise from zero and saturate at one. For J equals one half, the function is simply the hyperbolic tangent of x. Larger J gives a slower rise, shown here for three halves and seven halves. As J grows without limit, with the moment held fixed, the curves approach the classical Langevin function. In a weak field the alignment is linear in x. So Curie's law holds again. Its constant involves J times J plus one, which is the eigenvalue of the squared angular momentum.",
                 [FadeIn(h), FadeIn(a1)],
                 Create(B(a1)),
                 [FadeIn(fr), FadeIn(tk)],
                 Create(one),
                 [Create(c1), FadeIn(lg[0])],
                 [Create(c2), FadeIn(lg[1]), Create(c3), FadeIn(lg[2])],
                 [Create(c4), FadeIn(lg[3])],
                 FadeIn(a2),
                 FadeIn(a3),
                 still())

    def sc39_numbers(self):
        h = H("Worked numbers: how hard is it to saturate?")
        a1 = E(r"x=\frac{g\mu_BJB}{kT},\qquad B=\mu_0H", 0, 2.4, 40, 10, GLD)
        t1 = N("electron spin (g = 2, J = 1/2)\nin 1 T at 300 K", -3.6, 1.1, WHITE, 24, 6.4)
        a2 = E(r"x\approx0.0022,\quad\tanh x\approx0.22\%", -3.6, 0.2, 38, 6)
        b1 = bars(-5.0, -2.9, [0.5011, 0.4989], 3.6, 2.4, 1.0, BLUEc, ["up 50.11%", "down 49.89%"])
        t2 = N("paramagnetic salt, J = 3/2 to 7/2, 5 T at 1.3 K", 3.6, 1.1, WHITE, 24, 6.4)
        a3 = E(r"x\approx 8\ \text{to}\ 18", 3.6, 0.2, 38, 6)
        a4 = E(r"B_J(x)>0.99", 3.6, -1.0, 42, 6, GRNc)
        t3 = N("measured curves for alums and gadolinium salts follow the theory closely", 3.6, -2.4, GREY_B, 22, 6.4)
        self.nar("Let us get a feeling for the sizes. Write x in terms of the magnetic flux density B, which is mu zero times H. Take a single electron spin in one tesla at room temperature. The ratio x is only about two thousandths. So the alignment is about a fifth of one percent. Out of ten thousand spins, only about twenty two more point along the field than against it. Now cool a magnetic salt to one point three kelvin in five tesla. The ratio x is then between about eight and eighteen. The Brillouin function exceeds ninety nine percent, essentially full saturation. Experiments on chromium, iron and gadolinium salts follow these curves very well.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(t1),
                 FadeIn(a2),
                 still(),
                 FadeIn(b1),
                 FadeIn(t2),
                 FadeIn(a3),
                 [FadeIn(a4), Create(B(a4, GRNc))],
                 FadeIn(t3))

    # ------------------------------------------------------------ recap
    def sc40_recap(self):
        h = H("Summary of the canonical ensemble")
        rows = VGroup(
            E(r"P_r=e^{-\beta E_r}/Q,\qquad\beta=1/kT", -0.0, 2.45, 34, 11),
            E(r"Q=\sum_re^{-\beta E_r}=\int g(E)e^{-\beta E}dE,\qquad A=-kT\ln Q", 0, 1.55, 34, 11),
            E(r"\text{classical: }\ Q_N=\frac{1}{N!h^{3N}}\int e^{-\beta H}d\omega", 0, 0.55, 34, 11),
            E(r"S=-k\sum_rP_r\ln P_r,\qquad\langle(\Delta E)^2\rangle=kT^2C_V", 0, -0.45, 34, 11),
            E(r"\langle x_i\,\partial H/\partial x_j\rangle=\delta_{ij}kT\ \ (\text{equipartition, virial})", 0, -1.35, 34, 11),
            E(r"\text{oscillator: }\ Q_1=[2\sinh(\beta\hbar\omega/2)]^{-1}", 0, -2.25, 34, 11),
            E(r"\text{dipole: }\ \bar\mu_z=g\mu_BJ\,B_J(x),\quad\chi\propto1/T\ \text{at high }T", 0, -3.15, 34, 11),
        )
        self.nar("Let us collect the results. A system at fixed temperature occupies state r with its Boltzmann factor divided by Q. The partition function, as a sum or an integral, gives the free energy. For classical systems it is a phase space integral, with the factors of h and N factorial. Entropy is set by the probabilities, and energy fluctuations by the heat capacity. Classically, every square term in the energy carries one half k T. The quantum oscillator shows how that rule fails at low temperature. And magnetic dipoles give Curie's law at high temperature and saturation at low temperature. Next we let the number of particles fluctuate too.",
                 [FadeIn(h)],
                 FadeIn(rows[0]),
                 FadeIn(rows[1]),
                 FadeIn(rows[2]),
                 FadeIn(rows[3]),
                 FadeIn(rows[4]),
                 FadeIn(rows[5]),
                 FadeIn(rows[6]),
                 still())

    def sc41_end(self):
        self.end_card("SM04", "The grand canonical ensemble", course=COURSE)
