"""Q07: practice problems Q34 to Q39, electric polarization"""
from up3d_C import H, Up3D
from up3d_H import *
from three_d import ThreeD
from qhelp_F import *

EPS0 = 8.8541878128e-12
KB = 1.380649e-23
T34 = np.array([393, 423, 453, 483.0])
p34 = np.array([56.49, 60.93, 65.34, 69.75])
chi34 = np.array([400.2, 371.7, 348.8, 328.7]) * 1e-5
n34 = p34 * 1333.22 / (KB * T34)
g34 = 3 / n34 * chi34 / (chi34 + 3)
m34, c34 = np.polyfit(1 / T34, g34, 1)
p034 = np.sqrt(3 * EPS0 * KB * m34)


def coeffs37(k=4.0, a=1.0, b=2.0, E0=1.0):
    D_ = (k + 1) ** 2 * b ** 2 - (k - 1) ** 2 * a * a
    A = -4 * k * E0 * b ** 2 / D_
    B = -2 * E0 * (k + 1) * b ** 2 / D_
    C = -2 * E0 * (k - 1) * a * a * b * b / D_
    D = E0 * b ** 2 * (k * k - 1) * (b * b - a * a) / D_
    return A, B, C, D


class Q07(Up3D, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Q07", "Practice problems: electric polarization")

    # ---------------- Q34 ----------------
    def table34(self, x, y, extra=False):
        rows = [["T (K)", "p (cm Hg)", "(ε/ε₀ - 1) × 10⁵"]]
        rows += [["%d" % t, "%.2f" % p, "%.1f" % (c * 1e5)] for t, p, c in zip(T34, p34, chi34)]
        g = VGroup()
        for i, r in enumerate(rows):
            g.add(VGroup(*[N(s, x + dx, y - 0.55 * i, GLD if i == 0 else WHITE, 22, 3.2) for s, dx in zip(r, (0, 1.8, 4.4))]))
        return g

    def sc34a_state(self):
        h = H("The dipole moment of a water molecule")
        tb = self.table34(-5.9, 1.9)
        ask = N("find the permanent dipole moment from how the polarizability changes with temperature", 0, -2.3, WHITE, 26, 12)
        note = N("water vapour, treated as an ideal gas", -3.7, -1.3, GREY_B, 22)
        c = (3.8, 0.6)
        mol = VGroup(dot(c[0], c[1], REDc, 0.45), dot(c[0] - 0.55, c[1] - 0.45, WHITE, 0.25), dot(c[0] + 0.55, c[1] - 0.45, WHITE, 0.25),
                     vec((c[0], c[1] + 1.0), (c[0], c[1] - 0.8), GLD, 6, 0.25))
        lm = N("a bent molecule: permanent moment p₀", 3.8, -0.9, GLD, 22, 5.4)
        self.nar("Water vapour is a polar gas, and its dielectric constant depends noticeably on temperature. Here are four measurements, each with a temperature, a pressure, and the small excess of the dielectric constant over one. The water molecule is bent, so it carries a dipole moment even with no field applied. Our job is to extract that moment from these four rows.",
                 [FadeIn(h), FadeIn(note)],
                 FadeIn(tb),
                 [FadeIn(mol), FadeIn(lm)],
                 FadeIn(ask))

    def sc34b_idea(self):
        h = H("Key idea: two ways to polarize")
        rng = np.random.RandomState(3)
        angs = rng.uniform(0, TAU, 15)
        pos = [(-6.0 + 1.1 * (i % 5) + 0.15 * rng.rand(), 1.6 - 1.1 * (i // 5)) for i in range(15)]

        def mols(ang):
            return VGroup(*[vec((x - 0.32 * np.cos(a), y - 0.32 * np.sin(a)), (x + 0.32 * np.cos(a), y + 0.32 * np.sin(a)), GLD, 4, 0.16) for (x, y), a in zip(pos, ang)])

        m0 = mols(angs)
        al = [np.arctan2(0.5 * np.sin(a), 0.5 * np.cos(a) + 0.38) for a in angs]
        m1 = mols(al)
        fld = vec((-6.2, -1.9), (-1.4, -1.9), EC, 6, 0.25)
        lf = N("applied field E", -3.8, -2.35, EC, 22)
        cap = N("orientations (illustrative)", -3.8, 2.4, GREY_B, 20)
        e1 = E(r"\gamma_{\rm mol}=\gamma_i+\frac{p_0^2}{3\epsilon_0kT}", 3.3, 1.8, 40, GLD)
        t1 = N("γᵢ: stretching the electron cloud, no temperature dependence", 3.3, 0.4, EC, 22)
        t2 = N("orientation: thermal motion fights the alignment", 3.3, -0.8, GF, 22)
        e2 = E(r"\text{plot }\gamma_{\rm mol}\text{ against }1/T:\quad\text{slope}=\frac{p_0^2}{3\epsilon_0k}", 3.3, -2.3, 30)
        self.nar("Without a field the molecular moments point every which way and cancel. A field does two things. It stretches each molecule's charge cloud, and it tilts the permanent moments toward itself. Stretching does not care about temperature. Tilting does, because thermal collisions keep scrambling the directions. So the molecular polarizability is a constant, plus p zero squared over three epsilon zero k T. Plotted against one over T, it is a straight line whose slope gives the dipole moment.",
                 [FadeIn(h), FadeIn(m0), FadeIn(cap)],
                 [Create(fld), FadeIn(lf)],
                 Transform(m0, m1),
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(e1),
                 FadeIn(e2))

    def sc34c_numbers(self):
        h = H("From the data to the polarizability")
        e1 = E(r"n=\frac{p}{kT},\qquad 1\,{\rm cm\,Hg}=1333.2\,{\rm Pa}", -3.3, 2.3, 34)
        e2 = E(r"\gamma_{\rm mol}=\frac{3}{n}\,\frac{\epsilon/\epsilon_0-1}{\epsilon/\epsilon_0+2}", 3.3, 2.3, 34)
        cols = (-5.0, -2.2, 0.8, 4.2)
        hd = VGroup(*[N(s, x, 0.9, GLD, 22, 3.6) for s, x in zip(["T (K)", "n (10²⁵ m⁻³)", "γ (10⁻²⁸ m³)", "1/T (10⁻³ K⁻¹)"], cols)])
        rows = VGroup(*[VGroup(*[N(s, x, 0.2 - 0.6 * i, WHITE, 22, 3) for s, x in zip(["%d" % T34[i], "%.3f" % (n34[i] / 1e25), "%.3f" % (g34[i] / 1e-28), "%.3f" % (1e3 / T34[i])], cols)]) for i in range(4)])
        t = take("density almost constant, polarizability clearly falling with temperature", -2.9)
        self.nar("The gas is ideal, so the number density is the pressure over k T. The Clausius Mossotti relation turns the dielectric constant into a polarizability per molecule. Here the gas is so dilute that the denominator is very close to three. At three hundred and ninety three kelvin we get about two point nine times ten to the minus twenty eight cubic metres. The next temperature gives a smaller value. And so on for the other two. The density barely changes, yet the polarizability falls steadily.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 e2.animate.set_color(EC),
                 [FadeIn(hd), FadeIn(rows[0])],
                 FadeIn(rows[1]),
                 [FadeIn(rows[2]), FadeIn(rows[3])],
                 FadeIn(t))

    def sc34d_plot(self):
        h = H("The straight line")
        g = Graph(-5.8, -2.4, 6.2, 4.6, (1.9, 2.7), (2.0, 3.1))
        ax = g.axes(False)
        x = 1e3 / T34
        y = g34 / 1e-28
        dots = VGroup(*[dot(*g.p(a, b), GLD, 0.11) for a, b in zip(x, y)])
        fit = g.plot(lambda t: (m34 * t / 1e3 + c34) / 1e-28, 1.95, 2.65, EC)
        ticks = VGroup(*[N("%.1f" % v, g.p(v, 2)[0], -2.7, GREY_B, 20) for v in (2.0, 2.2, 2.4, 2.6)],
                       *[N("%.1f" % v, -6.25, g.p(1.9, v)[1], GREY_B, 20) for v in (2.2, 2.6, 3.0)])
        xl = N("1/T (10⁻³ K⁻¹)", -2.7, -3.2, GREY_B, 20)
        yl = N("γ (10⁻²⁸ m³)", -5.0, 2.5, GREY_B, 20)
        e1 = E(r"\text{slope}=1.10\times10^{-25}\,{\rm m^3K}", 3.6, 2.0, 32, EC)
        e2 = E(r"p_0=\sqrt{3\epsilon_0k\times\text{slope}}", 3.6, 0.5, 34)
        e3 = E(r"p_0\approx6.4\times10^{-30}\,{\rm C\,m}", 3.6, -1.0, 40, GLD)
        bx = box(e3)
        ck = N("about 1.9 debye; accepted value near 6.2 × 10⁻³⁰ C m", 3.6, -2.3, GF, 22, 6)
        ck2 = N("p₀/e = 0.04 nm, smaller than the molecule", 3.6, -3.2, GREY_B, 20, 6)
        self.nar("Now plot the four values against one over T. They fall on a straight line, here fitted by least squares. Its slope is one point one times ten to the minus twenty five. Multiply by three epsilon zero k and take the square root. The permanent moment of water is about six point four times ten to the minus thirty coulomb metres. That agrees well with the accepted value. It also makes sense, since it is one electron charge displaced by a fraction of a bond length. The intercept is a long extrapolation, so it fixes the stretching part only very roughly.",
                 [FadeIn(h), Create(ax), FadeIn(ticks), FadeIn(xl), FadeIn(yl), FadeIn(dots)],
                 Create(fit),
                 FadeIn(e1),
                 FadeIn(e2),
                 [FadeIn(e3), Create(bx)],
                 FadeIn(ck),
                 FadeIn(ck2),
                 cont(Flash(g.P(1.95, (m34 * 1.95e-3 + c34) / 1e-28), color=GLD), 1.5))

    # ---------------- Q35 ----------------
    def sc35a_state(self):
        h = H("Frozen polarization, two shapes")
        c1, c2 = (-3.8, 0.1), (3.0, 0.1)
        cyl = circ(c1[0], c1[1], 1.5, GREY_B, 3, 0.25)
        P1 = VGroup(*[vec((c1[0] + x, c1[1] + y - 0.3), (c1[0] + x, c1[1] + y + 0.3), WHITE, 3, 0.12) for x in (-0.8, 0, 0.8) for y in (-0.6, 0.6)])
        sh = VGroup(circ(c2[0], c2[1], 1.8, GREY_B, 3, 0.25), circ(c2[0], c2[1], 0.8, GREY_B, 3, 1.0, "#0d1117"))
        P2_ = radial(c2[0], c2[1], 0.95, 1.65, 10, WHITE)
        t1 = N("(a) long cylinder, P across the axis", -3.8, -2.2, WHITE, 24)
        t2 = N("(b) thick shell, P = (k/r) r̂, no free charge", 3.0, -2.2, WHITE, 24)
        t3 = take("(c) why does the flux law for D finish (b) at once but not (a)?", -3.2)
        self.nar("Two objects carry a polarization that is frozen into them. The first is a very long cylinder, polarized at right angles to its axis. We need the field inside and outside. The second is a thick spherical shell with a radial polarization that falls off as one over r. We find its field twice, from bound charges and from D. Finally we ask why D works so easily for one and not the other.",
                 [FadeIn(h), FadeIn(cyl), FadeIn(P1)],
                 FadeIn(t1),
                 cyl.animate.set_stroke(width=5),
                 [FadeIn(sh), Create(P2_), FadeIn(t2)],
                 sh[0].animate.set_stroke(width=5),
                 FadeIn(t3))

    def sc35b_inside(self):
        self.look(74, -55, at=(-3.8, -0.2), zoom=0.95)
        h = self.fix(H("(a) Two displaced charged cylinders"))
        pos = key(cyl_charge(REDc, 0.5))
        neg = key(cyl_charge(BLUEc, -0.5))
        cap = self.fix(N("+ρ shifted up, -ρ shifted down by d", -3.8, -3.3, GREY_B, 20, 6))
        om, bub = self.narrator("curious", "Why two cylinders?", size=0.45)
        e1 = E(r"\text{one uniform cylinder:}\quad\mathbf{E}=\frac{\rho\,\mathbf{s}}{2\epsilon_0}", 3.2, 2.3, 32)
        e2 = E(r"\mathbf{E}_{\rm in}=\frac{\rho}{2\epsilon_0}\big(\mathbf{s}_+-\mathbf{s}_-\big)=-\frac{\rho\,\mathbf{d}}{2\epsilon_0}", 3.2, 0.7, 32)
        e3 = E(r"\rho\,\mathbf{d}=\mathbf{P}", 3.2, -0.8, 34, RHO)
        e4 = E(r"\mathbf{E}_{\rm in}=-\frac{\mathbf{P}}{2\epsilon_0}", 3.2, -2.4, 44, GLD)
        bx = box(e4)
        arrows = VGroup(*[arrow3((x, 0, 0.5), (x, 0, -0.5), WHITE, 6, 0.2) for x in (-0.9, 0, 0.9)])
        for m in (e1, e2, e3, e4, bx):
            self.fix(m)
        self.nar("A uniformly polarized cylinder is the same as two cylinders of opposite uniform charge, displaced slightly. Gauss's law gives the field inside one uniform cylinder, rho s over two epsilon zero. Add the two, each measured from its own axis. The position vectors differ only by the displacement, so the sum is the same at every point. Keep rho times d fixed, equal to P, while d shrinks. The inside field is uniform, minus P over two epsilon zero.",
                 [FadeIn(h), FadeIn(pos), FadeIn(neg), FadeIn(cap), FadeIn(om), FadeIn(bub)],
                 FadeIn(e1),
                 [FadeOut(om, bub), FadeIn(e2)],
                 [FadeIn(arrows), e2.animate.set_color(EC)] + self.go(3.0, 82, -70, 0.95),
                 [FadeIn(e3), cont(ApplyMethod(pos.shift, IN * 0.375), 3.0), cont(ApplyMethod(neg.shift, OUT * 0.375), 3.0)],
                 [FadeIn(e4), Create(bx)])

    def sc35c_outside(self):
        h = H("(a) Outside: a line dipole")
        c = np.array([-3.5, -0.2, 0])
        a = 1.0

        def F(p):
            v = p[:2] - c[:2]
            s = np.linalg.norm(v)
            if s < a:
                return np.array([0, -0.5, 0])
            u = v / s
            E2 = a * a / (2 * s * s) * (2 * u[1] * u - np.array([0, 1]))
            return np.array([E2[0], E2[1], 0])

        lines = VGroup()
        for ang in (-1.3, -0.95, -0.7, -0.5, 0.0, 0.5, 0.7, 0.95, 1.3):
            st = c + (a + 0.02) * np.array([np.sin(ang), np.cos(ang), 0])
            pts = stream(F, st, 0.04, 600, lambda p: np.linalg.norm(p[:2] - c[:2]) < a - 0.02, (-6.9, -0.2, -3.6, 2.8))
            lines.add(poly_line(pts, EC, 2.5))
        inner = VGroup(*[vec((c[0] + x, c[1] + 0.4), (c[0] + x, c[1] - 0.4), EC, 3, 0.14) for x in (-0.5, 0, 0.5)])
        cyl = circ(c[0], c[1], a, WHITE, 3, 0.12, GREY_B)
        e1 = E(r"\lambda=\pm\rho\,\pi a^2,\qquad\lambda\,\mathbf{d}=\pi a^2\,\mathbf{P}", 3.4, 2.3, 30)
        e2 = E(r"\mathbf{E}_{\rm out}=\frac{a^2}{2\epsilon_0s^2}\big[2(\mathbf{P}\cdot\hat{\mathbf{s}})\hat{\mathbf{s}}-\mathbf{P}\big]", 3.4, 0.9, 34, GLD)
        e3 = E(r"\text{at }s=a:\quad E_{\phi}^{\rm out}=E_\phi^{\rm in}=\frac{P\sin\phi}{2\epsilon_0}", 3.4, -0.7, 28)
        e4 = E(r"E_s^{\rm out}-E_s^{\rm in}=\frac{P\cos\phi}{\epsilon_0}=\frac{\sigma_b}{\epsilon_0}", 3.4, -2.2, 30)
        bx = box(e2)
        self.nar("Outside, each cylinder acts like a line charge on its axis. Two opposite lines a small distance apart make a line dipole. Its field falls off as one over s squared. These field lines are traced from that formula, and they join the uniform field inside. Check the surface. The tangential field is continuous, as it must be. The normal field jumps by the bound surface charge over epsilon zero.",
                 [FadeIn(h), FadeIn(cyl), FadeIn(e1)],
                 e1.animate.set_color(RHO),
                 [FadeIn(e2), Create(bx)],
                 [cont(Create(lines), 3.0), FadeIn(inner)],
                 cyl.animate.set_stroke(color=GLD),
                 FadeIn(e3),
                 FadeIn(e4))

    def sc35d_bound(self):
        self.look(76, -90, at=(-4.4, -0.3))
        h = self.fix(H("(b) First way: bound charges"))
        sh, plus, minus, vol = shell_cut()
        key(sh)
        e1 = E(r"\sigma_b=\mathbf{P}\cdot\hat{\mathbf{n}}:\quad +\frac kb\ (r=b),\quad -\frac ka\ (r=a)", 2.9, 2.3, 30, w=7.6)
        e2 = E(r"\rho_b=-\nabla\cdot\mathbf{P}=-\frac{1}{r^2}\frac{d}{dr}(rk)=-\frac{k}{r^2}", 2.9, 1.0, 30, w=7.6)
        e3 = E(r"a<r<b:\ \ Q_{\rm enc}=-4\pi ka-4\pi k(r-a)=-4\pi kr", 2.9, -0.3, 30, w=7.6)
        e4 = E(r"\mathbf{E}=-\frac{k}{\epsilon_0r}\,\hat{\mathbf{r}}", 2.9, -1.6, 38, GLD)
        e5 = E(r"r>b:\ Q_{\rm enc}=-4\pi kb+4\pi b^2\frac kb=0;\qquad\mathbf{E}=0\ \text{for }r<a\text{ and }r>b", 2.9, -3.0, 26, w=7.8)
        bx = box(e4)
        for m in (e1, e2, e3, e4, e5, bx):
            self.fix(m)
        self.nar("The shell has surface bound charge on both faces, positive outside and negative inside. It also has a volume bound charge, because the divergence of P is not zero. That volume charge is negative and spread through the shell. Inside the hollow there is no enclosed charge, so there is no field. Within the material, add the inner surface charge and the volume charge out to radius r. The enclosed charge grows linearly, so the field falls as one over r, pointing inward. Outside, the positive outer surface cancels everything, and the field vanishes again.",
                 [FadeIn(h), FadeIn(sh), FadeIn(e1), FadeIn(plus), FadeIn(minus)],
                 [FadeIn(e2), FadeIn(vol)],
                 self.go(3.0, 64, -42),
                 self.go(3.0, 76, -90),
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)],
                 FadeIn(e5))

    def sc35e_D(self):
        h = H("(b) Second way: from D")
        g = Graph(-6.4, -1.6, 5.8, 3.4, (0, 3), (-1.3, 0.4))
        ax = g.axes()
        cv = VGroup(path([g.p(0, 0), g.p(1, 0)], EC, 6), g.plot(lambda r: -1 / r, 1, 2, EC, w=6), path([g.p(2, 0), g.p(3, 0)], EC, 6))
        la = N("a", g.p(1, 0)[0], g.p(1, 0)[1] + 0.3, GREY_B, 24)
        lb = N("b = 2a", g.p(2, 0)[0], g.p(2, 0)[1] + 0.3, GREY_B, 24)
        cap = N("radial field, in units of k/(ε₀a)", -3.5, -2.3, EC, 22, 6)
        e1 = E(r"\oint\mathbf{D}\cdot d\mathbf{a}=Q_{\rm free}=0", 3.3, 2.2, 34)
        e2 = E(r"\text{spherical symmetry}\;\Rightarrow\;\mathbf{D}=0\ \text{everywhere}", 3.3, 0.8, 30)
        e3 = E(r"\mathbf{E}=\frac{\mathbf{D}-\mathbf{P}}{\epsilon_0}=-\frac{\mathbf{P}}{\epsilon_0}", 3.3, -0.6, 36)
        e4 = E(r"\mathbf{E}=-\frac{k}{\epsilon_0r}\hat{\mathbf{r}}\ \ (a<r<b),\quad 0\ \text{elsewhere}", 3.3, -2.3, 30, GLD)
        bx = box(e4)
        self.nar("Now the second route. There is no free charge anywhere, so the flux of D through every sphere is zero. By symmetry D is radial and the same all over a sphere, so D itself vanishes. Then E is just minus P over epsilon zero. That is nonzero only in the material, exactly as before. The plot shows the field: nothing, then an inward one over r field, then nothing.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)],
                 e4.animate.set_color(WHITE),
                 [Create(ax), Create(cv), FadeIn(la), FadeIn(lb), FadeIn(cap)])

    def sc35f_why(self):
        h = H("(c) Flux is only half of a field")
        c = (-4.0, -0.2)
        cyl = circ(c[0], c[1], 1.6, GREY_B, 3, 0.25)
        P1 = VGroup(*[vec((c[0] + x, c[1] + y - 0.3), (c[0] + x, c[1] + y + 0.3), WHITE, 3, 0.12) for x in (-0.6, 0.3) for y in (-0.6, 0.6)])
        loop = Rectangle(width=1.0, height=1.4, color=GLD, stroke_width=5).move_to(P2(c[0] + 1.6, c[1]))
        ll = N("loop across the side", c[0] + 1.3, c[1] - 2.0, GLD, 22)
        e1 = E(r"\nabla\times\mathbf{D}=\epsilon_0\nabla\times\mathbf{E}+\nabla\times\mathbf{P}=\nabla\times\mathbf{P}", 3.0, 2.3, 32, w=7.2)
        e2 = E(r"\text{cylinder: tangential }\mathbf{P}\text{ jumps at the side}\;\Rightarrow\;\oint\mathbf{P}\cdot d\mathbf{l}\neq0", 3.0, 0.8, 30, BC, 7.2)
        e3 = E(r"\mathbf{D}_{\rm in}=\epsilon_0\mathbf{E}+\mathbf{P}=\frac{\mathbf{P}}{2}\neq0\quad\text{with no free charge}", 3.0, -0.6, 32, w=7.2)
        e4 = E(r"\text{shell: }\mathbf{P}\ \text{radial}\;\Rightarrow\;\nabla\times\mathbf{P}=0", 3.0, -2.0, 32, GF, 7.2)
        tk = take("free charge fixes D only when symmetry also makes the curl of P vanish")
        om, bub = self.narrator("doubtful", "No free charge: is D zero?", size=0.42)
        self.nar("A vector field is fixed by its divergence and its curl together. The divergence of D is the free charge, but the curl of D equals the curl of P. For the cylinder, take a small loop straddling the side. P runs along the loop inside and is zero outside, so the circulation is not zero. Indeed D inside equals P over two, although there is not one free charge. In the shell, P is radial and depends only on r, so it has no curl. There the flux law alone settles everything.",
                 [FadeIn(h), FadeIn(cyl), FadeIn(P1), FadeIn(om), FadeIn(bub)],
                 FadeIn(e1),
                 [Create(loop), FadeIn(ll)],
                 [FadeOut(om, bub), FadeIn(e2)],
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(tk), loop.animate.set_stroke(width=8)])

    # ---------------- Q36 ----------------
    def pic36(self, c=(-4.0, -0.2), a=1.0, b=2.4):
        fill = AnnularSector(inner_radius=a, outer_radius=b, angle=PI, start_angle=-PI / 2, color=GF, fill_opacity=0.25, stroke_width=0).shift(P2(*c))
        g = VGroup(circ(c[0], c[1], a, REDc, 5), circ(c[0], c[1], b, BLUEc, 5),
                   DashedLine(P2(c[0], c[1] + a), P2(c[0], c[1] + b), color=WHITE), DashedLine(P2(c[0], c[1] - a), P2(c[0], c[1] - b), color=WHITE))
        return fill, g

    def sc36a_state(self):
        h = H("A half filled spherical capacitor")
        fill, g = self.pic36()
        lq = N("+Q", -4.0, -0.2, REDc, 28)
        lm = N("–Q", -6.3, 1.7, BLUEc, 28)
        le = N("ε", -2.3, -0.2, GF, 34)
        l0 = N("ε₀", -5.7, -0.2, WHITE, 30)
        t1 = N("find E everywhere in the gap", 3.0, 1.7, WHITE, 24)
        t2 = N("the free charge on the inner sphere", 3.0, 0.6, WHITE, 24)
        t3 = N("the bound charge on the dielectric surface at r = a", 3.0, -0.5, WHITE, 24)
        t4 = N("and so the capacitance", 3.0, -1.6, WHITE, 24)
        self.nar("Two concentric conducting spheres of radii a and b carry charges plus Q and minus Q. One hemisphere of the gap is filled with a dielectric, the other is empty. We want the field throughout the gap. Then the free charge on the inner sphere. Then the bound charge on the dielectric face touching it, and finally the capacitance.",
                 [FadeIn(h), FadeIn(g), FadeIn(lq), FadeIn(lm)],
                 [FadeIn(fill), FadeIn(le), FadeIn(l0)],
                 FadeIn(t1),
                 FadeIn(t2),
                 [FadeIn(t3), FadeIn(t4)])

    def sc36b_guess(self):
        self.look(78, -90, at=(-4.0, -0.2))
        h = self.fix(H("Key idea: the field stays radial"))
        cap3 = key(capacitor_cut())
        ar = key(radial_arrows())
        e1 = E(r"\text{try}\quad\mathbf{E}=\frac{C}{r^2}\,\hat{\mathbf{r}}\quad\text{in both halves}", 3.0, 2.3, 32, EC)
        e2 = E(r"\text{each conductor is an equipotential}\ \checkmark", 3.0, 0.9, 28)
        e3 = E(r"\text{on the flat face: }E_{\rm tan}\text{ is continuous}\ \checkmark", 3.0, -0.3, 28)
        e4 = E(r"D_{\rm normal}=0\ \text{on both sides}\ \checkmark", 3.0, -1.5, 28)
        t = N("by uniqueness, a field passing all the conditions is the field", 3.0, -2.8, GLD, 24, 6.4)
        for m in (e1, e2, e3, e4, t):
            self.fix(m)
        self.nar("We guess that the field is still radial, with the same strength in both halves. Both spheres are then equipotentials. At the flat face between the halves, a radial field runs along the face, and its tangential part is the same on the two sides. No field crosses the face, so the normal displacement is zero on both sides, with no charge needed there. Every condition is satisfied. The uniqueness theorem then says this guess is the answer.",
                 [FadeIn(h), FadeIn(cap3), FadeIn(e1), FadeIn(ar)],
                 FadeIn(e2),
                 [FadeIn(e3)] + self.go(3.0, 68, -50),
                 FadeIn(e4),
                 [FadeIn(t)] + self.go(3.0, 78, -90),
                 ApplyMethod(ar.set_color, GLD))

    def sc36c_gauss(self):
        self.look(76, -90, at=(-4.0, -0.2))
        h = self.fix(H("Fix the constant with D"))
        cap3 = key(capacitor_cut())
        ar = key(radial_arrows())
        sph = key(dashed_circle(1.45))
        e1 = E(r"\oint\mathbf{D}\cdot d\mathbf{a}=Q", 3.0, 2.3, 36)
        e2 = E(r"\epsilon_0\frac{C}{r^2}\,(2\pi r^2)+\epsilon\frac{C}{r^2}\,(2\pi r^2)=Q", 3.0, 0.9, 32)
        e3 = E(r"C=\frac{Q}{2\pi(\epsilon_0+\epsilon)}", 3.0, -0.5, 36)
        e4 = E(r"\mathbf{E}=\frac{Q}{2\pi(\epsilon_0+\epsilon)\,r^2}\,\hat{\mathbf{r}}", 3.0, -2.2, 40, GLD)
        bx = box(e4)
        for m in (e1, e2, e3, e4, bx):
            self.fix(m)
        self.nar("Surround the inner sphere with a Gaussian sphere in the gap. The flux of D counts only the free charge Q. Half of that surface lies in vacuum, and half lies in the dielectric. Each half has area two pi r squared. Solve for the constant. So this is the field everywhere between the spheres.",
                 [FadeIn(h), FadeIn(cap3), FadeIn(ar), FadeIn(sph)],
                 FadeIn(e1),
                 [FadeIn(e2)] + self.go(3.0, 66, -62),
                 ApplyMethod(sph.set_color, GF),
                 [FadeIn(e3)] + self.go(3.0, 76, -90),
                 [FadeIn(e4), Create(bx)])

    def sc36d_charges(self):
        h = H("Free and bound charge on the inner sphere")
        c = (-4.2, 0.0)
        core = circ(c[0], c[1], 1.3, GREY_B, 3)

        def marks(n, r, a0, a1, s, col):
            return VGroup(*[N(s, c[0] + r * np.cos(a), c[1] + r * np.sin(a), col, 26) for a in np.linspace(a0, a1, n)])

        left = marks(5, 1.55, PI * 0.62, PI * 1.38, "+", REDc)
        right = marks(12, 1.55, -PI * 0.45, PI * 0.45, "+", REDc)
        bound = marks(7, 1.95, -PI * 0.36, PI * 0.36, "–", BLUEc)
        cap = N("illustrative: ε = 2.4 ε₀", -4.2, -2.4, GREY_B, 20)
        e1 = E(r"\sigma_{\rm vac}=D_r=\frac{\epsilon_0Q}{2\pi(\epsilon_0+\epsilon)a^2}", 2.8, 2.3, 32)
        e2 = E(r"\sigma_{\rm diel}=\frac{\epsilon\,Q}{2\pi(\epsilon_0+\epsilon)a^2}", 2.8, 0.9, 32, REDc)
        e3 = E(r"Q_{\rm vac}+Q_{\rm diel}=\frac{\epsilon_0Q}{\epsilon_0+\epsilon}+\frac{\epsilon Q}{\epsilon_0+\epsilon}=Q", 2.8, -0.4, 30)
        e4 = E(r"\sigma_b=\mathbf{P}\cdot(-\hat{\mathbf{r}})=-\frac{(\epsilon-\epsilon_0)\,Q}{2\pi(\epsilon_0+\epsilon)a^2}", 2.8, -1.8, 32, BLUEc)
        e5 = E(r"\sigma_{\rm diel}+\sigma_b=\sigma_{\rm vac}", 2.8, -3.1, 36, GLD)
        bx = box(e5)
        self.nar("The free charge density on the conductor equals the radial component of D just outside it. On the empty side it is small. On the filled side it is larger by the factor epsilon over epsilon zero. The two halves add up to Q. The dielectric face touching the sphere carries bound charge, P dotted into the outward normal, which points toward the centre. It is negative. Add it to the free charge there, and the total is exactly the same as on the empty side.",
                 [FadeIn(h), FadeIn(core), FadeIn(e1), FadeIn(cap)],
                 FadeIn(left),
                 [FadeIn(e2), FadeIn(right)],
                 FadeIn(e3),
                 [FadeIn(e4), FadeIn(bound)],
                 core.animate.set_stroke(color=GLD),
                 [FadeIn(e5), Create(bx)])

    def sc36e_cap(self):
        h = H("The capacitance")
        e1 = E(r"V=\int_a^b E_r\,dr=\frac{Q}{2\pi(\epsilon_0+\epsilon)}\left(\frac1a-\frac1b\right)", -3.0, 2.0, 34, w=7)
        e2 = E(r"C=\frac{Q}{V}=\frac{2\pi(\epsilon_0+\epsilon)\,ab}{b-a}", -3.0, 0.2, 44, GLD)
        bx = box(e2)
        e3 = E(r"\epsilon=\epsilon_0:\quad C=\frac{4\pi\epsilon_0ab}{b-a}\ \checkmark", -3.0, -1.7, 32, GF)
        t1 = pill("half capacitor, vacuum", WHITE, 4.6).move_to(P2(3.8, 1.3))
        t2 = pill("half capacitor, dielectric", GF, 4.6).move_to(P2(3.8, -0.1))
        t3 = N("same voltage: they add, as in parallel", 3.8, -1.4, GLD, 24, 5.6)
        tk = take("radial symmetry of the field survives, though the free charge is lopsided")
        self.nar("Integrate the field from the inner to the outer radius to get the voltage. Divide the charge by it. With no dielectric this reduces to the usual spherical capacitor. The result is also the sum of two half capacitors sharing the same voltage, that is, connected in parallel. Notice the takeaway: the field keeps its symmetry, while the free charge does not.",
                 [FadeIn(h), FadeIn(e1)],
                 [FadeIn(e2), Create(bx)],
                 FadeIn(e3),
                 [FadeIn(t1), FadeIn(t2), FadeIn(t3)],
                 FadeIn(tk))

    # ---------------- Q37 ----------------
    def shell37(self, c, a=1.0, b=2.0):
        return VGroup(circ(c[0], c[1], b, GF, 4, 0.2), circ(c[0], c[1], a, GF, 4, 1.0, "#0d1117"))

    def sc37a_state(self):
        h = H("A dielectric shell in a uniform field")
        c = (-3.6, -0.2)
        sh = self.shell37(c, 0.9, 1.8)
        ar = VGroup(*[vec((-6.8, y), (-5.7, y), EC, 4) for y in (-1.6, -0.6, 0.4, 1.4)])
        le = N("E₀", -6.4, 2.0, EC, 26)
        la = N("a", c[0] + 0.35, c[1] + 0.25, WHITE, 24)
        ra = vec(c, (c[0] + 0.9, c[1]), WHITE, 3, 0.12)
        lb = N("b", c[0] - 0.3, c[1] - 1.3, WHITE, 24)
        rb = vec(c, (c[0] - 0.6, c[1] - 1.7), WHITE, 3, 0.12)
        le2 = N("ε", c[0], c[1] + 1.35, GF, 30)
        t1 = N("find Φ and E in all three regions", 3.3, 1.3, WHITE, 26)
        t2 = N("then the limits: solid cylinder, and cylindrical cavity", 3.3, -0.1, WHITE, 26)
        t3 = E(r"\kappa=\epsilon/\epsilon_0,\qquad\text{field along }x", 3.3, -1.6, 30)
        self.nar("A very long dielectric tube, inner radius a and outer radius b, is placed across a uniform field. Inside the hole and outside the tube there is vacuum. We want the potential and field in all three regions. Then we read off two limits, a solid cylinder, and a cylindrical cavity in a large block.",
                 [FadeIn(h), FadeIn(sh), Create(ar), FadeIn(le), FadeIn(ra), FadeIn(la), FadeIn(rb), FadeIn(lb), FadeIn(le2)],
                 FadeIn(t3),
                 FadeIn(t1),
                 FadeIn(t2))

    def sc37b_ansatz(self):
        h = H("Key idea: only cos φ is excited")
        c = (-4.3, -0.2)
        sh = self.shell37(c, 0.9, 1.8)
        t_in = N("I", c[0], c[1], WHITE, 28)
        t_sh = N("II", c[0], c[1] + 1.35, WHITE, 28)
        t_out = N("III", c[0], c[1] + 2.4, WHITE, 28)
        g = VGroup(*[vec((c[0] - 2.3, y), (c[0] - 1.9, y), EC, 4, 0.14) for y in (-1.3, -0.2, 0.9)])
        e0 = E(r"\nabla^2\Phi=0,\qquad\Phi\to-E_0\,\rho\cos\phi\ \text{far away}", 2.6, 2.3, 32, w=8)
        e1 = E(r"\Phi_{I}=A\,\rho\cos\phi", 2.6, 0.9, 36, PHI)
        e2 = E(r"\Phi_{II}=\left(B\rho+\frac{C}{\rho}\right)\cos\phi", 2.6, -0.4, 36, GF)
        e3 = E(r"\Phi_{III}=\left(-E_0\rho+\frac{D}{\rho}\right)\cos\phi", 2.6, -1.9, 36, EC)
        t = N("no 1/ρ in the hole: the potential is finite on the axis", 2.6, -3.2, GREY_B, 22, 8)
        self.nar("There is no free charge, so the potential obeys Laplace's equation in each region. The applied field has potential minus E zero rho cos phi, a single angular harmonic. Cylindrical interfaces cannot mix it with any other. So in the hole we keep only rho cos phi, since it must stay finite on the axis. In the dielectric both rho and one over rho are allowed. Outside we have the applied term plus a decaying one. Four unknown constants remain.",
                 [FadeIn(h), FadeIn(sh), FadeIn(t_in), FadeIn(t_sh), FadeIn(t_out), FadeIn(e0)],
                 Create(g),
                 e0.animate.set_color(GLD),
                 [FadeIn(e1), FadeIn(t)],
                 FadeIn(e2),
                 FadeIn(e3),
                 t_in.animate.set_color(GLD))

    def sc37c_match(self):
        h = H("Match at both surfaces")
        sh = self.shell37((-5.5, -0.3), 0.6, 1.2)
        r1 = N("continuity of Φ, and of ε ∂Φ/∂ρ", 1.4, 2.6, GREY_B, 24, 10)
        a1 = E(r"\rho=a:\quad A=B+\frac{C}{a^2},\qquad A=\kappa\Big(B-\frac{C}{a^2}\Big)", 1.4, 1.7, 34, w=10.2)
        a2 = E(r"\Rightarrow\quad C=\frac{\kappa-1}{\kappa+1}\,a^2B,\qquad A=\frac{2\kappa}{\kappa+1}B", 1.4, 0.5, 34, GF, 11)
        b1 = E(r"\rho=b:\quad B+\frac{C}{b^2}=-E_0+\frac{D}{b^2},\qquad\kappa\Big(B-\frac{C}{b^2}\Big)=-E_0-\frac{D}{b^2}", 1.4, -0.7, 34, w=10.6)
        b2 = E(r"\text{add:}\quad(\kappa+1)B-(\kappa-1)\frac{C}{b^2}=-2E_0", 1.4, -1.9, 34, w=10.2)
        b3 = E(r"B=-\frac{2E_0(\kappa+1)\,b^2}{\Delta},\qquad\Delta=(\kappa+1)^2b^2-(\kappa-1)^2a^2", 1.4, -3.2, 34, GLD, 11)
        self.nar("At each surface the potential is continuous, and so is the normal component of D. At the inner surface these are two relations among A, B and C. They give C and A in terms of B alone. At the outer surface there are two more. Adding them removes D. Substituting C leaves one equation for B, with a common denominator that we call delta.",
                 [FadeIn(h), FadeIn(r1), FadeIn(sh)],
                 [FadeIn(a1), ApplyMethod(sh[1].set_stroke, {'color': GLD, 'width': 8})],
                 FadeIn(a2),
                 [FadeIn(b1), ApplyMethod(sh[1].set_stroke, {'color': GF, 'width': 4}), sh[0].animate.set_stroke(color=GLD, width=8)],
                 FadeIn(b2),
                 FadeIn(b3))

    def sc37d_results(self):
        self.look(66, -75, at=(-4.75, -1.4))
        h = self.fix(H("The fields in the three regions"))
        c1 = E(r"A=-\frac{4\kappa b^2E_0}{\Delta},\quad C=-\frac{2(\kappa-1)a^2b^2E_0}{\Delta},\quad D=\frac{(\kappa^2-1)(b^2-a^2)\,b^2E_0}{\Delta}", 0, 2.4, 32, w=12.5)
        e1 = E(r"\text{I:}\quad\mathbf{E}=\frac{4\kappa b^2}{\Delta}\,E_0\hat{\mathbf{x}}", 0, 0.7, 38, PHI)
        e2 = E(r"\text{II:}\quad\mathbf{E}=-B\,\hat{\mathbf{x}}+\frac{C}{\rho^2}\big(\cos\phi\,\hat{\boldsymbol\rho}+\sin\phi\,\hat{\boldsymbol\phi}\big)", 0, -1.0, 36, GF, 11)
        e3 = E(r"\text{III:}\quad\mathbf{E}=E_0\hat{\mathbf{x}}+\frac{D}{\rho^2}\big(\cos\phi\,\hat{\boldsymbol\rho}+\sin\phi\,\hat{\boldsymbol\phi}\big)", 0, -2.6, 36, EC, 11)
        for m in (e1, e2, e3):
            if m.width > 8.4:
                m.scale_to_fit_width(8.4)
            m.shift(RIGHT * 2.2)
        bx = box(VGroup(e1, e2, e3))
        cA, cB, cC, cD = coeffs37()

        def pot(x, y):
            r = np.hypot(x, y)
            if r < 1:
                return cA * x
            if r < 2:
                return (cB + cC / r ** 2) * x
            return (-1 + cD / r ** 2) * x

        top = key(height(pot, (-3, 3), (-3, 3), (30, 30), BLUEc, 0.4, 0.4, 0.55))
        colour_faces(top, lambda p: PUR if np.hypot(p[0], p[1]) < 0.55 else GREEN if np.hypot(p[0], p[1]) < 1.1 else BLUEc, 0.6)
        rings = [key(path3([(0.55 * r * np.cos(t), 0.55 * r * np.sin(t), 0.4 * pot(r * np.cos(t), r * np.sin(t))) for t in np.linspace(0, TAU, 61)], WHITE, 3.5)) for r in (0.999, 2.0)]
        lab = self.fix(N("height: Φ over the cross section", -4.75, -3.55, GREY_B, 20, 6))
        for m in (c1, e1, e2, e3, bx):
            self.fix(m)
        self.nar("The other constants follow at once from B. In the hole the field is uniform and parallel to the applied one. In the dielectric it is a uniform part plus the field of a line dipole on the axis. Outside it is the applied field plus another line dipole, produced by the whole polarized tube. Each region is now known.",
                 [FadeIn(h), FadeIn(c1), FadeIn(top), FadeIn(lab)],
                 [FadeIn(e1), FadeIn(rings[0])],
                 [FadeIn(e2), FadeIn(rings[1])],
                 [FadeIn(e3)] + self.go(4.0, 60, -102),
                 Create(bx))

    def sc37e_lines(self):
        h = H("Lines of force for b = 2a, κ = 4")
        cx, cy = -2.0, -0.3
        A, B, C, D = coeffs37()
        s = 1.25

        def F(p):
            x, y = (p[0] - cx) / s, (p[1] - cy) / s
            r = np.hypot(x, y) + 1e-9
            cs, sn = x / r, y / r
            dip = np.array([cs * cs - sn * sn, 2 * cs * sn]) / (r * r)
            if r < 1:
                v = np.array([-A, 0])
            elif r < 2:
                v = np.array([-B, 0]) + C * dip
            else:
                v = np.array([1, 0]) + D * dip
            return np.array([v[0], v[1], 0])

        lines = VGroup()
        for y0 in (-3.1, -2.45, -1.8, -1.2, -0.7, -0.25, 0.25, 0.7, 1.2, 1.8, 2.45, 3.1):
            pts = stream(F, (cx - 4.9, cy + y0, 0.0), 0.03, 700, None, (cx - 4.95, cx + 4.9, -3.75, 2.85))
            lines.add(poly_line(pts, EC, 2.5))
        sh = VGroup(Annulus(inner_radius=s, outer_radius=2 * s, color=GF, fill_opacity=0.18, stroke_width=0).move_to(P2(cx, cy)),
                    circ(cx, cy, s, GF, 3), circ(cx, cy, 2 * s, GF, 3))
        inside = vec((cx - 0.6, cy - 0.45), (cx + 0.6, cy - 0.45), GLD, 5)
        v_in = -A
        t1 = N("field in the hole:", 5.1, 1.3, GLD, 22, 3.6)
        t2 = E(r"\frac{4\kappa b^2}{\Delta}=%.2f" % v_in, 5.1, 0.4, 32, GLD, 3.4)
        t3 = N("times the applied field", 5.1, -0.4, GLD, 20, 3.6)
        t4 = N("lines crowd into the dielectric and thin out in the hole", 5.1, -1.8, WHITE, 22, 3.4)
        self.nar("Here are the field lines, traced from those formulas for an outer radius twice the inner, and a dielectric constant of four. Far away they are straight and parallel. Near the tube they bend inward and cross it, bending sharply at each surface. In the hole they are straight again, but sparser, with the field reduced to about seven tenths. The tube partly shields its interior.",
                 [FadeIn(h), FadeIn(sh)],
                 cont(Create(lines), 4.0),
                 lines.animate.set_stroke(width=3),
                 [Create(inside), FadeIn(t1), FadeIn(t2), FadeIn(t3)],
                 FadeIn(t4))

    def sc37f_limits(self):
        h = H("Limits")
        c1, c2 = (-4.2, 1.0), (3.6, 1.0)
        solid = circ(c1[0], c1[1], 1.1, GF, 4, 0.3)
        a1 = VGroup(*[vec((c1[0] - 0.4, c1[1] + y), (c1[0] + 0.4, c1[1] + y), EC, 4, 0.14) for y in (-0.35, 0.35)])
        block = Rectangle(width=3.6, height=2.3, color=GF, stroke_width=0).set_fill(GF, 0.3).move_to(P2(*c2))
        hole = circ(c2[0], c2[1], 0.75, GF, 4, 1.0, "#0d1117")
        a2 = VGroup(*[vec((c2[0] - 0.4, c2[1] + y), (c2[0] + 0.4, c2[1] + y), EC, 4, 0.14) for y in (-0.25, 0.25)])
        t1 = N("solid cylinder: a → 0", c1[0], 2.6, WHITE, 24)
        t2 = N("cavity in a large block: b → ∞", c2[0], 2.6, WHITE, 24)
        e1 = E(r"\mathbf{E}_{\rm in}=\frac{2}{\kappa+1}\,\mathbf{E}_0", c1[0], -0.9, 36, GLD)
        e2 = E(r"\mathbf{E}_{\rm cav}=\frac{2\kappa}{\kappa+1}\,\mathbf{E}_d,\quad\mathbf{E}_d=\frac{2\mathbf{E}_0}{\kappa+1}", c2[0], -0.9, 32, GLD)
        ck = E(r"\kappa=1:\ \mathbf{E}=\mathbf{E}_0\ \text{everywhere};\qquad\kappa\to\infty:\ \text{field in the hole}\to0", 0, -2.4, 30, w=12)
        tk = take("a dielectric weakens the field inside itself and strengthens it in a cavity")
        self.nar("Shrink the hole to nothing and we have a solid cylinder, with a uniform field reduced to two over kappa plus one. For a cavity, let the outer radius grow without bound. The field far from the hole, inside the dielectric, is then E d. The cavity field is larger than E d, by two kappa over kappa plus one. As checks, a tube of vacuum changes nothing, and an enormous dielectric constant shields the hole completely. So inside dielectric matter the field is weakened, and in a cavity it recovers.",
                 [FadeIn(h), FadeIn(solid), Create(a1), FadeIn(t1), FadeIn(e1)],
                 [FadeIn(block), FadeIn(hole), FadeIn(t2)],
                 Create(a2),
                 FadeIn(e2),
                 FadeIn(ck),
                 FadeIn(tk))

    # ---------------- Q38 ----------------
    def sc38a_state(self):
        h = H("A charge next to a dielectric sphere")
        c = (-4.2, -0.8)
        sph = circ(c[0], c[1], 1.3, GF, 4, 0.3)
        ch = q(c[0], c[1] + 2.6, 1, 0.22)
        axl = DashedLine(P2(c[0], c[1] - 1.9), P2(c[0], c[1] + 3.0), color=GREY_B)
        ld = vec((c[0] - 0.5, c[1]), (c[0] - 0.5, c[1] + 2.6), WHITE, 3, 0.14)
        td = N("d", c[0] - 0.8, c[1] + 1.8, WHITE, 26)
        ra = vec(c, (c[0] + 1.3, c[1]), WHITE, 3, 0.14)
        ta = N("a", c[0] + 0.65, c[1] - 0.3, WHITE, 26)
        t1 = N("(a) the potential everywhere, as a series", 3.0, 1.6, WHITE, 24)
        t2 = N("(b) the field near the centre", 3.0, 0.4, WHITE, 24)
        t3 = N("(c) recover the conducting sphere; is there a single image charge for finite ε?", 3.0, -1.0, WHITE, 24)
        self.nar("A point charge q sits a distance d from the centre of an uncharged dielectric sphere of radius a. First find the potential inside and outside. Then the field close to the centre. Finally, show that a very large dielectric constant reproduces the conducting sphere. And decide whether one image charge can do the job for a finite constant.",
                 [FadeIn(h), FadeIn(axl), FadeIn(sph), FadeIn(ch), FadeIn(ld), FadeIn(td), FadeIn(ra), FadeIn(ta)],
                 FadeIn(t1),
                 FadeIn(t2),
                 FadeIn(t3),
                 sph.animate.set_fill(GF, 0.45))

    def sc38b_match(self):
        h = H("(a) Legendre series on both sides")
        e0 = E(r"\frac{4\pi\epsilon_0\Phi_q}{q}=\sum_l\frac{r_<^{\,l}}{r_>^{\,l+1}}P_l(\cos\theta),\qquad r_<,r_>\ \text{of}\ r\ \text{and}\ d", 0, 2.4, 30, w=12)
        e1 = E(r"\frac{4\pi\epsilon_0\Phi_{\rm in}}{q}=\sum_lA_l\,r^lP_l,\qquad\frac{4\pi\epsilon_0\Phi_{\rm out}}{q}=\frac{4\pi\epsilon_0\Phi_q}{q}+\sum_l\frac{B_l}{r^{l+1}}P_l", 0, 1.1, 30, w=12.5)
        e2 = E(r"\Phi\ \text{continuous:}\quad A_la^l=\frac{a^l}{d^{l+1}}+\frac{B_l}{a^{l+1}}", 0, -0.2, 32)
        e3 = E(r"\epsilon\,\partial_r\Phi\ \text{continuous:}\quad\kappa\,lA_la^{l-1}=\frac{la^{l-1}}{d^{l+1}}-\frac{(l+1)B_l}{a^{l+2}}", 0, -1.4, 32, w=11)
        e4 = E(r"A_l=\frac{2l+1}{(\kappa+1)l+1}\,\frac{1}{d^{l+1}},\qquad B_l=-\frac{(\kappa-1)\,l}{(\kappa+1)l+1}\,\frac{a^{2l+1}}{d^{l+1}}", 0, -2.9, 34, GLD, 12)
        for m in (e0, e1, e2, e3, e4):
            if m.width > 10.2:
                m.scale_to_fit_width(10.2)
            m.shift(RIGHT * 1.6)
        bx = box(e4)
        sph = circ(-5.6, -0.6, 0.9, GF, 4, 0.2)
        ch = q(-5.6, 1.2, 1, 0.16)
        axl = DashedLine(P2(-5.6, -1.8), P2(-5.6, 1.6), color=GREY_B)
        self.nar("The problem is symmetric about the line through the charge, so Legendre polynomials are all we need. The charge's own potential has the familiar expansion. Inside the sphere we take regular powers of r. Outside we add decaying powers to the charge's potential. Continuity of the potential gives one equation for each l. Continuity of the normal D gives another, with kappa on the inside. Solving the pair gives both coefficients, and B zero vanishes, as it should for an uncharged sphere.",
                 [FadeIn(h), FadeIn(e0), FadeIn(axl), FadeIn(sph), FadeIn(ch)],
                 e0.animate.set_color(PHI),
                 FadeIn(e1),
                 [e1.animate.set_color(GF), ApplyMethod(sph.set_fill, GF, 0.45)],
                 [FadeIn(e2), ApplyMethod(sph.set_stroke, {'color': GLD, 'width': 7})],
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)])

    def sc38c_center(self):
        h = H("(b) The field near the centre")
        c = (-4.0, -0.3)
        sph = circ(c[0], c[1], 2.0, GF, 4, 0.25)
        ch = q(c[0], c[1] + 2.75, 1, 0.2)
        k = 4.0
        a, d = 1.0, 2.0

        def Ein(x, z):
            r = np.hypot(x, z) + 1e-9
            ct = z / r
            P = [1, ct]
            for l in range(1, 30):
                P.append(((2 * l + 1) * ct * P[l] - l * P[l - 1]) / (l + 1))

            def phi(x_, z_):
                rr = np.hypot(x_, z_) + 1e-12
                cc = z_ / rr
                pm, pc, s = 1.0, cc, 1 / d
                for l in range(1, 30):
                    s += (2 * l + 1) / ((k + 1) * l + 1) * rr ** l / d ** (l + 1) * pc
                    pm, pc = pc, ((2 * l + 1) * cc * pc - l * pm) / (l + 1)
                return s

            h_ = 1e-5
            return np.array([-(phi(x + h_, z) - phi(x - h_, z)) / (2 * h_), -(phi(x, z + h_) - phi(x, z - h_)) / (2 * h_)])

        arrows = VGroup()
        for x in (-0.6, -0.3, 0, 0.3, 0.6):
            for z in (-0.6, -0.3, 0, 0.3, 0.6):
                if x * x + z * z > 0.6:
                    continue
                v = Ein(x, z)
                u = v * 3.6
                px, py = c[0] + 2 * x, c[1] + 2 * z
                arrows.add(vec((px - u[0] / 2, py - u[1] / 2), (px + u[0] / 2, py + u[1] / 2), EC, 3, 0.11))
        cap = N("computed from the series, κ = 4, d = 2a", -4.0, -2.9, GREY_B, 20, 6)
        e1 = E(r"\Phi\simeq\frac{q}{4\pi\epsilon_0}\left[\frac1d+\frac{3z}{(\kappa+2)d^2}+\frac{5\,(z^2-\frac{x^2+y^2}{2})}{(2\kappa+3)d^3}\right]", 3.0, 2.0, 30, w=7.2)
        e2 = E(r"\mathbf{E}(0)=-\frac{3q}{4\pi\epsilon_0(\kappa+2)\,d^2}\,\hat{\mathbf{z}}", 3.0, 0.3, 36, GLD)
        e3 = E(r"E_z=-\frac{q}{4\pi\epsilon_0d^2}\left[\frac{3}{\kappa+2}+\frac{10}{2\kappa+3}\frac zd\right]", 3.0, -1.3, 30, w=7)
        e4 = E(r"E_{x}=\frac{q}{4\pi\epsilon_0d^2}\,\frac{5}{2\kappa+3}\,\frac xd,\qquad E_y\ \text{likewise}", 3.0, -2.8, 30, w=7)
        bx = box(e2)
        self.nar("Near the centre only the first few terms matter. The constant term gives no field. The l equals one term is linear in z, and gives a uniform field. It points away from the charge, and equals the bare field at the centre times three over kappa plus two. The next term, l equals two, adds a gradient. Its axial part strengthens the field toward the charge, and its transverse part points outward from the axis.",
                 [FadeIn(h), FadeIn(sph), FadeIn(ch), FadeIn(cap), FadeIn(e1)],
                 e1.animate.set_color(PHI),
                 Create(arrows),
                 [FadeIn(e2), Create(bx)],
                 FadeIn(e3),
                 FadeIn(e4))

    def sc38d_conductor(self):
        h = H("(c) The conducting limit")
        c = (-3.8, -0.5)
        k = ValueTracker(1.0)
        s = 1.1
        d = 2.0

        def pot(X_, Y_, kap):
            x, z = (X_ - c[0]) / s, (Y_ - c[1]) / s
            r = np.hypot(x, z) + 1e-9
            ct = z / r
            src = 1 / np.sqrt(x * x + (z - d) ** 2 + 1e-3)
            inside = np.full_like(r, 1 / d)
            out = src.copy()
            pm, pc = np.ones_like(r), ct.copy()
            rin = np.minimum(r, 1.0)
            rout = np.maximum(r, 1.0)
            for l in range(1, 30):
                inside += (2 * l + 1) / ((kap + 1) * l + 1) * rin ** l / d ** (l + 1) * pc
                out += -(kap - 1) * l / ((kap + 1) * l + 1) / d ** (l + 1) / rout ** (l + 1) * pc
                pm, pc = pc, ((2 * l + 1) * ct * pc - l * pm) / (l + 1)
            return np.where(r < 1, inside, out)

        def eqp():
            kap = k.get_value()
            return contours(lambda X_, Y_: pot(X_, Y_, kap), [0.22, 0.3, 0.38, 0.46, 0.56, 0.7, 0.95], (c[0] - 2.9, c[0] + 2.9), (c[1] - 2.6, c[1] + 3.2), PHI, 2.5, n=90)

        lines = always_redraw(eqp)
        sph = circ(c[0], c[1], s, GF, 4)
        ch = q(c[0], c[1] + d * s, 1, 0.16)
        lk = always_redraw(lambda: N("κ = %.0f" % k.get_value(), -6.2, -3.2, GLD, 26))
        e1 = E(r"\kappa\to\infty:\quad A_{l\ge1}\to0,\quad\Phi_{\rm in}=\frac{q}{4\pi\epsilon_0d}", 3.2, 2.2, 30, w=7)
        e2 = E(r"B_l\to-\frac{a^{2l+1}}{d^{l+1}}\ \ (l\ge1),\qquad B_0=0", 3.2, 0.8, 32, w=7)
        e3 = E(r"\sum_{l\ge1}\to\ \text{image }-\frac{qa}{d}\ \text{at}\ \frac{a^2}{d}\ \text{and}\ +\frac{qa}{d}\ \text{at the centre}", 3.2, -0.8, 30, GLD, 7)
        t = N("exactly the insulated, uncharged conducting sphere", 3.2, -2.2, GF, 24, 6.6)
        bx = box(e3)
        self.nar("These curves are equipotentials computed from the series. Now turn the dielectric constant up. Inside, every term above l zero dies, and the sphere becomes an equipotential. Outside, each coefficient approaches minus a to the two l plus one over d to the l plus one. Summed, they are the potential of an image charge at a squared over d, with a compensating charge at the centre. That is the familiar insulated conducting sphere.",
                 [FadeIn(h), FadeIn(lines), FadeIn(sph), FadeIn(ch), FadeIn(lk)],
                 cont(ApplyMethod(k.set_value, 60.0), 4.0),
                 [FadeIn(e1), cont(ApplyMethod(k.set_value, 300.0), 2.0)],
                 FadeIn(e2),
                 [FadeIn(e3), Create(bx)],
                 FadeIn(t))

    def sc38e_image(self):
        h = H("(c) No single image for finite ε")
        c = (-4.2, -0.6)
        R = 2.0
        sph = circ(c[0], c[1], R, GF, 4, 0.15)
        ax = DashedLine(P2(c[0] - 2.4, c[1]), P2(c[0] + 2.7, c[1]), color=GREY_B)
        h0 = R / 2
        ax = VGroup(ax, N("to q →", c[0] + 2.5, c[1] + 0.35, REDc, 20))
        pim = q(c[0] + h0, c[1], -1, 0.2)
        s = 0.2
        bars = VGroup()
        for i in range(10):
            t0, t1 = i / 10, (i + 1) / 10
            height = (t1 ** s - t0 ** s) * 2.4
            bars.add(Rectangle(width=h0 / 10, height=height, stroke_width=0).set_fill(REDc, 0.85).move_to(P2(c[0] + h0 * (t0 + t1) / 2, c[1] + height / 2)))
        cap1 = N("point charge at a²/d", c[0] + 1.2, c[1] - 0.55, BLUEc, 20)
        cap2 = N("line of positive charge (bar heights: charge per piece)", -4.2, -3.2, REDc, 20, 6)
        e1 = E(r"\beta=\frac{\kappa-1}{\kappa+1},\ \ s=\frac{1}{\kappa+1}:\quad B_l=-\beta\,\frac{a^{2l+1}}{d^{l+1}}\left[1-\frac{s}{l+s}\right]", 3.0, 2.3, 30, w=7.4)
        e2 = E(r"\frac{1}{l+s}=\int_0^1t^{\,l+s-1}\,dt", 3.0, 0.8, 34)
        e3 = E(r"\text{point }-\beta\frac{qa}{d}\ \text{at}\ h_0=\frac{a^2}{d}", 3.0, -0.4, 32, BLUEc)
        e4 = E(r"\text{line on }0<h<h_0,\ \text{density}\ \propto\Big(\frac{h}{h_0}\Big)^{s-1},\ \text{total}\ +\beta\frac{qa}{d}", 3.0, -1.7, 30, REDc, 7.2)
        e5 = E(r"\text{no single image charge when }\kappa\ \text{is finite}", 3.0, -3.0, 34, GLD)
        bx = box(e5)
        om, bub = self.narrator("thinking", "Why not one image charge?", size=0.45)
        self.nar("For finite kappa the coefficients are not a pure geometric series. Split each one into a pure power part, and a correction carrying one over l plus s. The pure part is a point image, at the same spot as for a conductor, but weaker. The correction can be written as an integral over t, which is a continuous set of image points. They fill the radius from the centre up to the image point, with total charge cancelling the point charge. So a single image charge does not exist. As kappa grows, the line piles up at the centre, giving back the conductor.",
                 [FadeIn(h), FadeIn(sph), FadeIn(ax), FadeIn(e1), FadeIn(om), FadeIn(bub)],
                 e1.animate.set_color(PHI),
                 [FadeOut(om, bub), FadeIn(e3), FadeIn(pim), FadeIn(cap1)],
                 FadeIn(e2),
                 [FadeIn(bars), FadeIn(e4), FadeIn(cap2)],
                 [FadeIn(e5), Create(bx)],
                 bars.animate.set_opacity(0.6))

    # ---------------- Q39 ----------------
    def tubes(self, hh):
        return coax(hh.get_value())

    def sc39a_state(self):
        self.look(76, -90, at=(-3.9, -0.1))
        h = self.fix(H("A liquid pulled up between two tubes"))
        hh = ValueTracker(0.01)
        liq = key(always_redraw(lambda: self.tubes(hh)))
        lv = N("V", -3.9, 2.5, GLD, 30)
        lh = N("h", -1.9, -0.7, WHITE, 28)
        ah = vec((-2.3, -1.46), (-2.3, -0.1), WHITE, 3, 0.14)
        cap = N("coaxial cylinders cut open, radii a and b", -3.9, -3.4, GREY_B, 20, 6)
        t1 = N("show that the liquid's susceptibility is", 3.0, 1.8, WHITE, 24)
        e1 = E(r"\chi_e=\frac{(b^2-a^2)\,\rho g h\,\ln(b/a)}{\epsilon_0V^2}", 3.0, 0.5, 38, GLD)
        t2 = N("why would a fixed V calculation give the wrong sign if the battery were ignored?", 3.0, -1.6, WHITE, 24)
        for m in (lv, lh, ah, cap, t1, e1, t2):
            self.fix(m)
        self.nar("Two long coaxial metal cylinders dip vertically into a dielectric liquid. Connect a potential difference V, and the liquid between them climbs by a height h. We have to show that this height measures the susceptibility of the liquid. We also have to explain a sign trap involving the battery.",
                 [FadeIn(h), FadeIn(liq), FadeIn(cap)],
                 [FadeIn(lv), cont(hh.animate.set_value(1.4), 3.0), FadeIn(ah), FadeIn(lh)],
                 [FadeIn(t1), FadeIn(e1)],
                 FadeIn(t2))

    def sc39b_cap(self):
        self.look(76, -90, at=(-3.9, -0.1))
        h = self.fix(H("Capacitance with a partly filled gap"))
        hh = ValueTracker(0.8)
        liq = key(always_redraw(lambda: self.tubes(hh)))
        e1 = E(r"\text{per length:}\quad C'=\frac{2\pi\epsilon}{\ln(b/a)}", 2.8, 2.3, 34)
        e2 = E(r"C(h)=\frac{2\pi}{\ln(b/a)}\,\big[\epsilon h+\epsilon_0(L-h)\big]", 2.8, 0.9, 34)
        e3 = E(r"\frac{dC}{dh}=\frac{2\pi(\epsilon-\epsilon_0)}{\ln(b/a)}=\frac{2\pi\epsilon_0\chi_e}{\ln(b/a)}", 2.8, -0.7, 36, GLD)
        t = N("L: total length of tube above the outer liquid level; air counted as vacuum", 2.8, -2.4, GREY_B, 22, 7.4)
        for m in (e1, e2, e3, t):
            self.fix(m)
        self.nar("A coaxial capacitor has a capacitance per unit length of two pi epsilon over the logarithm of b over a. Here the lower part of the length is filled with liquid and the rest with air. The two parts share the same voltage, so their capacitances add. Raise the liquid a little, and air is replaced by dielectric. The capacitance grows at a steady rate, proportional to the susceptibility.",
                 [FadeIn(h), FadeIn(liq), FadeIn(e1)],
                 FadeIn(e2),
                 FadeIn(t),
                 cont(hh.animate.set_value(2.2), 3.0),
                 FadeIn(e3))

    def sc39c_force(self):
        h = H("The force, with the battery included")
        e1 = E(r"\text{field energy at fixed }V:\quad dW=\tfrac12V^2\,dC", -3.0, 2.3, 32, EC, 7)
        e2 = E(r"\text{battery supplies:}\quad dW_b=V\,dQ=V^2\,dC=2\,dW", -3.0, 1.0, 32, GF, 7)
        e3 = E(r"F\,dh=dW_b-dW=+\tfrac12V^2\,dC", -3.0, -0.3, 34, w=7)
        e4 = E(r"F=\frac{V^2}{2}\frac{dC}{dh}=\frac{\pi\epsilon_0\chi_eV^2}{\ln(b/a)}\quad(\text{upward})", -3.0, -1.9, 34, GLD, 7)
        bx = box(e4)
        g = Graph(1.4, -0.6, 5.2, 2.6, (0, 4), (-2.3, 2.3))
        ax = arr(g.P(0, 0), g.P(4, 0), GREY_B, 2.5, 0.14)

        def bar(x, v, col):
            a, b = g.p(x, 0), g.p(x, v)
            return Rectangle(width=0.9, height=abs(b[1] - a[1]), stroke_width=0).set_fill(col, 0.85).move_to(P2(a[0], (a[1] + b[1]) / 2))

        b1, b2, b3 = bar(0.7, 1, EC), bar(2.0, -2, GF), bar(3.3, -1, GLD)
        l1 = N("field +dW", g.p(0.7, 0)[0], g.p(0.7, 1)[1] + 0.3, EC, 20)
        l2 = N("battery -2dW", g.p(2.0, 0)[0], g.p(2.0, -2)[1] - 0.3, GF, 20)
        l3 = N("net -dW", g.p(3.3, 0)[0] + 0.2, g.p(3.3, -1)[1] - 0.3, GLD, 20)
        cap = N("change in stored energy of field and battery", 4.0, -2.8, GREY_B, 20, 5.4)
        self.nar("Let the liquid rise by d h at fixed voltage. The field energy goes up by one half V squared d C. But the battery must push extra charge on to the plates, and it gives up V squared d C. That is exactly twice the field's gain. These bars show the bookkeeping: the total stored energy of field plus battery goes down. So the liquid is pulled up, with a force equal to plus one half V squared d C by d h. Inserting the derivative gives the electric force.",
                 [FadeIn(h), Create(ax)],
                 [FadeIn(e1), FadeIn(b1), FadeIn(l1)],
                 [FadeIn(e2), FadeIn(b2), FadeIn(l2)],
                 e2.animate.set_color(WHITE),
                 [FadeIn(b3), FadeIn(l3), FadeIn(cap)],
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)])

    def sc39d_balance(self):
        self.look(76, -90, at=(-3.9, -0.1))
        h = self.fix(H("Balance against the weight"))
        hh = ValueTracker(1.4)
        liq = key(always_redraw(lambda: self.tubes(hh)))
        up = vec((-3.15, 0.1), (-3.15, 1.4), GLD, 6, 0.22)
        dn = vec((-4.65, 0.0), (-4.65, -1.2), WHITE, 6, 0.22)
        lu = N("electric", -2.0, 0.9, GLD, 22)
        ld = N("weight", -6.0, -0.6, WHITE, 22)
        e1 = E(r"\text{lifted weight}=\rho g\,h\,\pi(b^2-a^2)", 2.8, 2.3, 34)
        e2 = E(r"\frac{\pi\epsilon_0\chi_eV^2}{\ln(b/a)}=\pi(b^2-a^2)\,\rho gh", 2.8, 0.8, 36)
        e3 = E(r"\chi_e=\frac{(b^2-a^2)\,\rho gh\,\ln(b/a)}{\epsilon_0V^2}", 2.8, -0.9, 42, GLD)
        bx = box(e3)
        ck = E(r"a=5\,{\rm mm},\ b=8\,{\rm mm},\ \chi_e=4,\ V=10\,{\rm kV},\ \rho=900:\ \ h\approx2.2\,{\rm cm}", 2.8, -2.4, 26, GREY_B, 7.4)
        ck2 = N("illustrative values", 2.8, -3.2, GREY_B, 20, 6)
        for m in (up, dn, lu, ld, e1, e2, e3, bx, ck, ck2):
            self.fix(m)
        self.nar("Gravity pulls down on the raised liquid, which fills the ring between the cylinders up to height h. The liquid settles where the two forces are equal. Solving for the susceptibility gives exactly the required formula. To get a feeling for the size, take some illustrative numbers, and the liquid rises a couple of centimetres. The units on both sides are newtons.",
                 [FadeIn(h), FadeIn(liq), FadeIn(e1), Create(dn), FadeIn(ld)],
                 [FadeIn(e2), Create(up), FadeIn(lu)],
                 [FadeIn(e3), Create(bx)],
                 FadeIn(ck),
                 FadeIn(ck2))

    def sc39e_sign(self):
        h = H("The sign trap")
        a1 = pill("wrong: F = -dW/dh at fixed V", BC, 6).move_to(P2(-3.6, 2.1))
        e1 = E(r"F_{\rm wrong}=-\frac{V^2}{2}\frac{dC}{dh}<0:\ \text{liquid pushed down}", -3.6, 0.8, 32, BC, 6.4)
        a2 = pill("fixed Q, battery removed", GF, 5).move_to(P2(3.6, 2.1))
        e2 = E(r"F=-\frac{\partial}{\partial h}\frac{Q^2}{2C}\Big|_Q=\frac{Q^2}{2C^2}\frac{dC}{dh}=+\frac{V^2}{2}\frac{dC}{dh}", 3.6, 0.8, 30, GF, 6.6)
        t = N("W = CV²/2 rises as the liquid enters, so minus its slope points the wrong way. The battery pays twice that rise.", 0, -1.0, WHITE, 24, 11)
        t2 = N("the physical force cannot depend on whether a battery is attached", 0, -2.3, GREY_B, 24, 11)
        tk = take("at fixed V, the energy balance must include the battery")
        self.nar("Why is there a trap? The force is minus the change of the total energy of an isolated system. At fixed voltage the capacitor is not isolated. Using only the field energy would predict that the liquid is pushed down. Disconnect the battery instead, and hold the charge fixed. Then the field energy alone does the accounting, and it gives the same upward force. So at fixed voltage, always include the battery.",
                 FadeIn(h),
                 FadeIn(t),
                 FadeIn(a1),
                 FadeIn(e1),
                 [FadeIn(a2), FadeIn(t2)],
                 FadeIn(e2),
                 FadeIn(tk))

    def sc99_end(self):
        self.end_card("Q08", "Practice problems: magnetostatic boundary value problems")
