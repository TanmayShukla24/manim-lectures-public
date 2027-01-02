"""Q01: Topic 1 practice questions 1 to 10, Maxwell's equations and the potentials."""
import math
from qhelp_d import *
from up3d_D import *
from three_d import ThreeD


def cloud(c, a0, n=260, seed=3, col=EC):
    rng = np.random.RandomState(seed)
    r = rng.gamma(3.0, a0 / 2.0, n)
    th = rng.uniform(0, TAU, n)
    keep = r < 2.6
    return VGroup(*[Dot(P2(c[0] + x * np.cos(t), c[1] + x * np.sin(t)), radius=0.028, color=col).set_opacity(0.8)
                    for x, t in zip(r[keep], th[keep])])


def cross(pos, r=0.14, c=BC):
    return VGroup(Circle(radius=r, color=c, stroke_width=2.5),
                  Line(P2(-r * 0.6, -r * 0.6), P2(r * 0.6, r * 0.6), color=c, stroke_width=2.5),
                  Line(P2(-r * 0.6, r * 0.6), P2(r * 0.6, -r * 0.6), color=c, stroke_width=2.5)).move_to(P2(*pos))


def meter(pos, name):
    c = Circle(radius=0.36, color=GF, stroke_width=4).set_fill(BG, 1).move_to(P2(*pos))
    t = Text(name, font_size=22, color=GF).move_to(c)
    return VGroup(c, t)


def resistor(a, b, c=WHITE, n=6):
    a, b = P2(*a), P2(*b)
    d = b - a
    u = d / np.linalg.norm(d)
    nv = P2(-u[1], u[0])
    pts = [a]
    for i in range(n):
        pts.append(a + d * (i + 0.5) / n + nv * 0.17 * (1 if i % 2 == 0 else -1))
    pts.append(b)
    return VMobject(color=c, stroke_width=4).set_points_as_corners(pts)


def cloud3d(a0, n=300, seed=3):
    """points with radial density r^2 exp(-2r/a0) and random directions"""
    rng = np.random.RandomState(seed)
    r = rng.gamma(3.0, a0 / 2.0, n)
    u = rng.normal(size=(n, 3))
    u /= np.linalg.norm(u, axis=1)[:, None]
    return cloud3([x * v for x, v in zip(r, u) if x < 2.4], EC, 6, 0.75)


def ball3(col, r=0.16, at=(0, 0, 0)):
    return Dot3D(V(*at), radius=r, color=col, resolution=(6, 10))


class Q01(Up3D, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Q01", "Practice problems: Maxwell's equations and the potentials")

    # ================================================================ Q1
    def sc01a_s(self):
        self.look(70, -60, at=(-3.8, -0.4))
        h = self.fix(ttl("The charge inside a hydrogen atom"))
        nuc = ball3(REDc, 0.13)
        cl = key(cloud3d(0.62))
        st = col([("Given: the time averaged potential of a neutral hydrogen atom.", WHITE),
                  r"\Phi=\frac{q}{4\pi\epsilon_0}\,\frac{e^{-\alpha r}}{r}\left(1+\frac{\alpha r}{2}\right)",
                  r"\alpha=2/a_0",
                  ("Find: all the charge, smeared out and point-like. Show the total is zero.", GLD)], top=2.4, fs=36, gap=0.55)
        self.flat(*st)
        self.nar("Here is a potential, measured as a time average around a hydrogen atom. It contains a decaying exponential and a length, the Bohr radius a zero. We must find the charge distribution that produces it. That includes any continuous cloud and any point charge. We also check that the atom is neutral, and say what each piece means.",
                 [FadeIn(h), FadeIn(nuc), FadeIn(st[0])],
                 [FadeIn(st[1]), FadeIn(st[2])],
                 FadeIn(st[3]),
                 [FadeIn(cl)] + self.go(2.0, 70, -45),
                 self.go(4.0, 60, 10))

    def sc01b_s(self):
        h = ttl("Key idea: Poisson's equation backwards")
        ax = Ax((-6.4, -2.8), 5.0, 4.4, 0, 5, 0, 6)
        fr = ax.frame()
        c1 = ax.curve(lambda r: np.exp(-r) * (1 / r + 0.5), PHI, 0.17, 5)
        c2 = ax.curve(lambda r: 1 / r, GREY_B, 0.17, 5, w=2)
        l1 = ax.lab(r"\Phi", 1.0, 0.55, PUR, 30, UP * 0.4 + RIGHT * 0.2)
        l2 = ax.lab(r"1/r", 2.2, 1 / 2.2, GREY_B, 26, UP * 0.55)
        rl = ax.lab(r"r", 5, 0, GREY_B, 26, DOWN * 0.3)
        eq = col([r"\rho=-\epsilon_0\nabla^2\Phi",
                  r"u(r)=r\,\Phi\,\frac{4\pi\epsilon_0}{q}=e^{-\alpha r}\left(1+\frac{\alpha r}{2}\right)",
                  r"\nabla^2\Phi=\frac{q}{4\pi\epsilon_0}\,\frac{u''}{r}\qquad (r>0)",
                  r"u'=-\frac{\alpha}{2}\,e^{-\alpha r}\left(1+\alpha r\right)",
                  r"u''=\frac{\alpha^3 r}{2}\,e^{-\alpha r}"], top=2.7, fs=32, gap=0.36)
        self.nar("The key idea is Poisson's equation run backwards: differentiate the potential twice and read off the density. The curve shows the potential. Near the nucleus it looks like a bare point charge, then it dies much faster. Away from the origin, define u as r times the potential, with constants removed. For a spherical function, the Laplacian is just the second derivative of u, divided by r. One derivative gives this. The second derivative is very simple.",
                 [FadeIn(h), Create(fr), FadeIn(rl), FadeIn(eq[0])],
                 [Create(c1), FadeIn(l1)],
                 [Create(c2), FadeIn(l2)],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]))

    def sc01c_s(self):
        self.look(70, -70, at=(-4.0, -0.4))
        h = self.fix(ttl("The two pieces of charge"))
        cl = key(cloud3d(0.62))
        nuc = ball3(REDc, 0.2)
        ball = sphere3(0.5, GF, 0.15, (8, 14), sop=0.7)
        lc = N("cloud: negative", (-4.0, -3.3), EC, 22, 4)
        ln = N("point charge +q", (-4.0, 2.4), REDc, 22, 4)
        eq = col([r"\rho_{\rm cloud}=-\epsilon_0\nabla^2\Phi=-\frac{q\,\alpha^3}{8\pi}\,e^{-\alpha r}",
                  r"r\to0:\quad\Phi\to\frac{q}{4\pi\epsilon_0 r}+\text{finite}",
                  r"\nabla^2\frac1r=-4\pi\,\delta(\mathbf{x})",
                  r"\rho(\mathbf{x})=q\,\delta(\mathbf{x})-\frac{q\,\alpha^3}{8\pi}\,e^{-\alpha r}",
                  r"\int\rho_{\rm cloud}\,d^3x=-\frac{q\alpha^3}{8\pi}\cdot 4\pi\cdot\frac{2}{\alpha^3}=-q"], top=2.7, fs=32, gap=0.4)
        b = box(eq[3])
        self.flat(lc, ln, b, *eq)
        self.nar("So away from the origin the density is a negative exponential cloud. But the formula for the Laplacian missed the origin. Very close to it, the potential behaves like q over four pi epsilon zero r. The Laplacian of one over r is a delta function, so there is a point charge plus q. Adding both, this is the complete charge density. Now integrate the cloud over all space. The integral of r squared times the exponential is two over alpha cubed, so the cloud holds exactly minus q.",
                 [FadeIn(h), FadeIn(cl), FadeIn(lc), FadeIn(eq[0])],
                 [FadeIn(ball), FadeIn(eq[1])],
                 FadeIn(eq[2]),
                 [FadeIn(nuc), FadeIn(ln)],
                 [FadeIn(eq[3]), Create(b), FadeOut(ball)],
                 self.go(4.0, 55, 0),
                 FadeIn(eq[4]))

    def sc01d_s(self):
        h = ttl("Check with Gauss, and what it means")
        ax = Ax((-6.4, -2.4), 5.4, 3.8, 0, 5, 0, 1.15)
        a = 2.0
        fr = ax.frame()
        Qr = ax.curve(lambda r: np.exp(-a * r) * (1 + a * r + (a * r) ** 2 / 2), GLD)
        dens = ax.curve(lambda r: a ** 3 * np.exp(-a * r) / 2 * r * r, EC)
        v1 = ax.vline(1.0, WHITE)
        l1 = ax.lab(r"Q_{\rm in}/q", 1.9, np.exp(-3.8) * 12, GLD, 26, UP * 0.55 + RIGHT * 0.3)
        l2 = ax.lab(r"4\pi r^2|\rho|", 2.4, 0.62, EC, 26, RIGHT * 0.3)
        l3 = ax.lab(r"r=a_0", 1.0, 1.1, WHITE, 24, UP * 0.2 + RIGHT * 0.3)
        rl = ax.lab(r"r/a_0", 4.6, 0, GREY_B, 24, DOWN * 0.35)
        eq = col([r"Q_{\rm in}(r)=q\,e^{-\alpha r}\left(1+\alpha r+\frac{\alpha^2r^2}{2}\right)",
                  r"Q_{\rm in}(0)=q,\qquad Q_{\rm in}(\infty)=0",
                  r"\alpha=2/a_0:\quad \rho_{\rm cloud}=-q\,\frac{e^{-2r/a_0}}{\pi a_0^3}=-q\,|\psi_{100}|^2",
                  ("Proton at the centre, plus the ground state electron cloud.", WHITE),
                  ("Takeaway: differentiate, then look separately at every singular point.", GF)], top=2.7, fs=32, gap=0.45)
        self.nar("A sanity check uses Gauss's law. The charge inside radius r follows from the radial field. It starts at q, the bare proton, and falls to zero far away. Its plot confirms the atom looks neutral from outside. With alpha equal to two over a zero, the cloud is minus q times the hydrogen ground state probability density. The radial charge density peaks exactly at the Bohr radius. So we have a proton plus one smeared electron. Remember to examine singular points separately.",
                 [FadeIn(h), Create(fr), FadeIn(rl), FadeIn(eq[0])],
                 [Create(Qr), FadeIn(l1)],
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 [Create(dens), FadeIn(l2), Create(v1), FadeIn(l3)],
                 FadeIn(eq[3]),
                 FadeIn(eq[4]))

    # ================================================================ Q2
    def sc02a_s(self):
        self.look(70, -55, at=(-3.9, -0.4))
        h = self.fix(ttl("What if a magnetic monopole existed?"))
        core = ball3(BC, 0.18)
        ar = key(radial3(0.35, 1.9, 22, BC))
        sph = sphere3(1.4, GREY_B, 0.07)
        st = col([r"\mathbf{B}=g\,\frac{\hat{\mathbf{r}}}{r^2}",
                  ("(a) zero divergence away from the origin, yet flux through every sphere", WHITE),
                  ("(b) no single smooth vector potential on a sphere can give this field", WHITE),
                  ("(c) find potentials that work patch by patch, and the gauge function joining them", WHITE)], top=2.4, fs=40, gap=0.6)
        self.flat(*st)
        om, say = self.ask("A lone magnetic pole?", "curious", at=(5.9, -3.1))
        self.nar("Suppose there were a magnetic charge at the origin, with a radial field falling as one over r squared. First we show that its divergence vanishes away from the origin, although it sends flux through every sphere. Second, we prove that no single smooth vector potential on a sphere can produce it. Third, we construct potentials that do work, one for each patch, and join them by a gauge transformation.",
                 [FadeIn(h), FadeIn(core), Create(ar), FadeIn(st[0]), FadeIn(om), FadeIn(say)],
                 [FadeIn(sph), FadeIn(st[1])] + self.go(3.0, 65, -20),
                 [FadeIn(st[2]), FadeOut(om), FadeOut(say)],
                 [FadeIn(st[3])] + self.go(3.0, 75, 10))

    def sc02b_s(self):
        self.look(74, -65, at=(-3.9, -0.4))
        h = self.fix(ttl("(a) and (b): flux versus Stokes"))
        core = ball3(BC, 0.14)
        ar = radial3(1.75, 2.35, 14, BC)
        R = 1.55
        top = key(sphere3(R, EC, 0.28, (6, 20), th=(0.001, PI / 2), sop=0.6))
        bot = key(sphere3(R, GF, 0.28, (6, 20), th=(PI / 2, PI - 0.001), sop=0.6))
        rim = ring3((0, 0, 0), R, col=GLD, w=6)
        rim2 = ring3((0, 0, -0.35), R, col=GLD, w=6)

        def going(z, sign, colr):
            g = VGroup()
            for a in np.linspace(0, TAU, 5, endpoint=False):
                p, t = V(R * np.cos(a), R * np.sin(a), z), sign * V(-np.sin(a), np.cos(a), 0)
                g.add(arrow3(p - 0.4 * t, p + 0.4 * t, colr, 6, 0.24))
            return g
        a1, a2 = going(0.35, 1, EC), going(-0.35, -1, GF)
        eq = col([r"\nabla\cdot\mathbf{B}=\frac{1}{r^2}\frac{d}{dr}\!\left(r^2\frac{g}{r^2}\right)=0\quad(r\neq0)",
                  r"\oint\mathbf{B}\cdot d\mathbf{a}=\frac{g}{r^2}\,4\pi r^2=4\pi g",
                  r"\nabla\cdot\mathbf{B}=4\pi g\,\delta(\mathbf{x})",
                  r"\mathbf{B}=\nabla\times\mathbf{A}\ \text{on all of } S:",
                  r"\oint_S\mathbf{B}\cdot d\mathbf{a}=\oint_{C}\mathbf{A}\cdot d\mathbf{l}-\oint_{C}\mathbf{A}\cdot d\mathbf{l}=0",
                  r"0\neq 4\pi g\quad\text{contradiction}"], top=2.75, fs=32, gap=0.36)
        bx = box(eq[5], REDc)
        self.flat(bx, *eq)
        self.nar("For a purely radial field, the divergence is the derivative of r squared times the field, divided by r squared. Here that product is the constant g, so the divergence is zero everywhere except the origin. Yet the flux through any sphere is four pi g. The only way out is a delta function source at the origin. Now suppose a single smooth potential A covered the whole sphere. Cut the sphere into two caps that share one rim. By Stokes' theorem each cap's flux is a line integral around the rim, taken in opposite directions. They cancel, so the total flux would be zero. That contradicts four pi g, so no such potential exists.",
                 [FadeIn(h), FadeIn(core), FadeIn(eq[0])],
                 still(),
                 [Create(ar), FadeIn(eq[1])],
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), FadeIn(top), FadeIn(bot)],
                 [Create(rim), ApplyMethod(top.shift, V(0, 0, 0.35)), ApplyMethod(bot.shift, V(0, 0, -0.35))] + self.go(2.0, 68, -45),
                 [ApplyMethod(rim.shift, V(0, 0, 0.35)), FadeIn(rim2), Create(a1), Create(a2)],
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(bx)])

    def sc02c_s(self):
        self.look(75, -60, at=(-4.3, -0.2))
        h = self.fix(ttl("(c) A potential that works, and where it breaks"))
        R = 1.7
        sph = sphere3(R, GREY_B, 0.04)
        axis = DashedLine(V(0, 0, 2.4), V(0, 0, -2.5), color=GREY_B)
        core = ball3(BC, 0.12)
        string = line3((0, 0, 0), (0, 0, -2.5), REDc, 9)
        sl = N("red: singular line", (-2.8, -3.2), REDc, 22, 4)
        th = ValueTracker(0.45)

        def ring():
            t = th.get_value()
            return ring3((0, 0, R * np.cos(t)), max(R * np.sin(t), 0.03), col=GLD, w=7)

        def upper():
            return sphere3(R, GLD, 0.3, (6, 18), th=(0.001, th.get_value()), sop=0.35)

        def bar():
            f = (1 - np.cos(th.get_value())) / 2
            return VGroup(Line(P2(-1.25, -1.9), P2(-1.25, -1.9 + 3.6 * f + 0.01), color=GLD, stroke_width=16))

        cp, rg, br = key(always_redraw(upper)), always_redraw(ring), always_redraw(bar)
        bl = E(r"4\pi g", (-1.25, 2.05), 28)
        bb = E(r"\oint\mathbf{A}\cdot d\mathbf{l}", (-1.2, -2.45), 26)
        eq = col([r"A_\phi^{N}=\frac{g\,(1-\cos\theta)}{r\sin\theta}",
                  r"B_r=\frac{1}{r\sin\theta}\,\partial_\theta\!\left(\sin\theta\,A_\phi^N\right)=\frac{g}{r^2}",
                  r"B_\theta=-\frac1r\,\partial_r\!\left(r\,A_\phi^N\right)=0",
                  r"\theta\to0:\ A_\phi^N\approx\frac{g\,\theta}{2r}\to0",
                  r"\theta\to\pi:\ A_\phi^N\approx\frac{2g}{r\sin\theta}\to\infty",
                  r"\oint\mathbf{A}^N\cdot d\mathbf{l}=2\pi g\,(1-\cos\theta)"], x=3.4, top=2.75, w=6.6, fs=32, gap=0.34)
        self.flat(sl, br, bl, bb, *eq)
        self.nar("Take this azimuthal potential. Its curl has a radial part, and it gives exactly g over r squared. The theta component of the curl vanishes, because r times A does not depend on r. Near the north pole the potential goes smoothly to zero. Near the south pole it blows up, so the whole negative z axis is singular. To see why, follow a circle at polar angle theta. The line integral of A around it equals the flux through the cap above it. As the circle slides down, the flux grows. At the south pole the circle shrinks to nothing, yet its integral is four pi g. That is only possible because A is infinite there.",
                 [FadeIn(h), FadeIn(sph), Create(axis), FadeIn(core), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), Create(string), FadeIn(sl)],
                 [FadeIn(rg), FadeIn(cp), FadeIn(br), FadeIn(bl), FadeIn(bb)],
                 FadeIn(eq[5]),
                 cont(ApplyMethod(th.set_value, 2.3), 4.0),
                 cont(ApplyMethod(th.set_value, 3.135), 3.5),
                 self.go(3.0, 110, -40))
        for m in (cp, rg, br):
            m.clear_updaters()

    def sc02d_s(self):
        self.look(76, -60, at=(-4.1, -0.3))
        h = self.fix(ttl("(c) Two patches and the gauge function"))
        sph = sphere3(1.55, GREY_B, 0.04, sop=0.25)
        nc = key(sphere3(1.75, EC, 0.28, (8, 18), th=(0.001, 2 * PI / 3), sop=0.6))
        sc = key(sphere3(1.95, GF, 0.2, (8, 18), th=(PI / 3, PI - 0.001), sop=0.6))
        ln = N("north patch: $A^N$", (-4.1, 2.35), EC, 22, 4)
        ls = N("south patch: $A^S$", (-4.1, -3.0), GF, 22, 4)
        lo = N("apart: both include the equator", (-4.1, -3.55), GLD, 22, 5.4)
        eq = col([r"A_\phi^{S}=-\frac{g\,(1+\cos\theta)}{r\sin\theta}",
                  ("Same curl, and regular at the south pole.", WHITE),
                  r"A_\phi^N-A_\phi^S=\frac{2g}{r\sin\theta}",
                  r"\mathbf{A}^N-\mathbf{A}^S=\nabla\chi,\qquad\chi=2g\,\phi",
                  r"\chi(\phi+2\pi)-\chi(\phi)=4\pi g",
                  ("Check: the jump in the gauge function equals the total flux.", WHITE),
                  ("Takeaway: a field with net flux needs potentials defined in patches.", GF)], top=2.75, fs=32, gap=0.34)
        bx = box(eq[3])
        self.flat(ln, ls, lo, bx, *eq)
        self.nar("A second potential has a plus sign inside the bracket and an overall minus sign. It has the same curl and is perfectly regular at the south pole. So cover the northern part with the first potential and the southern part with the second. Where both are valid, their difference is this. It is the gradient of two g times the azimuthal angle. That gauge function is not single valued. Going once around the axis, it jumps by four pi g, which is precisely the total flux. So a field with net flux cannot come from one global potential.",
                 [FadeIn(h), FadeIn(sph), FadeIn(eq[0])],
                 [FadeIn(eq[1])],
                 [FadeIn(nc), FadeIn(sc), FadeIn(ln), FadeIn(ls)],
                 [FadeIn(eq[2]), FadeIn(lo), ApplyMethod(nc.shift, V(0, 0, 0.55)), ApplyMethod(sc.shift, V(0, 0, -0.55))] + self.go(3.0, 82, -60),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), Create(bx)] + self.go(3.0, 55, -20),
                 FadeIn(eq[5]),
                 FadeIn(eq[6]))

    # ================================================================ Q3
    def circuit(self):
        c = (-3.9, -0.3)
        sol = Circle(radius=0.65, color=GREY_B, stroke_width=4).set_fill(BC, 0.15).move_to(P2(*c))
        xs = VGroup(*[cross((c[0] + x, c[1] + y)) for x, y in [(-0.25, 0.2), (0.25, 0.2), (-0.25, -0.25), (0.25, -0.25)]])
        A, B = (c[0], c[1] - 1.6), (c[0], c[1] + 1.6)
        L, R = c[0] - 1.45, c[0] + 1.45
        w = VGroup(Line(P2(*B), P2(L, B[1])), Line(P2(L, B[1]), P2(L, c[1] + 0.6)), Line(P2(L, c[1] - 0.6), P2(L, A[1])),
                   Line(P2(L, A[1]), P2(*A)), Line(P2(*A), P2(R, A[1])), Line(P2(R, A[1]), P2(R, c[1] - 0.6)),
                   Line(P2(R, c[1] + 0.6), P2(R, B[1])), Line(P2(R, B[1]), P2(*B))).set_stroke(WHITE, 3)
        r1 = resistor((L, c[1] - 0.6), (L, c[1] + 0.6))
        r2 = resistor((R, c[1] - 0.6), (R, c[1] + 0.6))
        nodes = VGroup(dot(A, GLD), dot(B, GLD), N("A", (A[0], A[1] - 0.3), GLD, 22), N("B", (B[0], B[1] + 0.3), GLD, 22))
        rl = VGroup(E(r"R_1", (L + 0.4, c[1] - 0.75), 26), E(r"R_2", (R - 0.4, c[1] - 0.75), 26))
        m1 = meter((c[0] - 2.5, c[1]), "V1")
        m2 = meter((c[0] + 2.5, c[1]), "V2")
        x1, x2 = c[0] - 2.5, c[0] + 2.5
        l1 = VGroup(Line(P2(*A), P2(x1, A[1] - 0.0)), Line(P2(x1, A[1]), P2(x1, c[1] - 0.36)), Line(P2(x1, c[1] + 0.36), P2(x1, B[1])), Line(P2(x1, B[1]), P2(*B))).set_stroke(GF, 3)
        l2 = VGroup(Line(P2(*A), P2(x2, A[1])), Line(P2(x2, A[1]), P2(x2, c[1] - 0.36)), Line(P2(x2, c[1] + 0.36), P2(x2, B[1])), Line(P2(x2, B[1]), P2(*B))).set_stroke(GF, 3)
        cur = Arc(radius=0.88, start_angle=0.2, angle=TAU - 0.9, color=GLD, stroke_width=4).shift(P2(*c))
        cur.add_tip(tip_length=0.18)
        return sol, xs, w, r1, r2, nodes, rl, m1, m2, l1, l2, cur

    def sc03a_s(self):
        h = ttl("Voltmeters around a changing flux")
        sol, xs, w, r1, r2, nodes, rl, m1, m2, l1, l2, cur = self.circuit()
        st = col([r"V=-\int_A^B\mathbf{E}\cdot d\mathbf{l}\quad\text{along the meter's own leads}",
                  ("(a) resistors around a solenoid with flux alpha t: both readings", WHITE),
                  ("(b) a ring of resistance R around a uniform field, leads along a chord", WHITE),
                  ("(c) the same ring with the leads outside the field", WHITE),
                  ("(d) the first displacement current correction inside a solenoid", WHITE)], x=3.4, top=2.4, w=6.6, fs=30, gap=0.55)
        self.nar("In this question the magnetic field inside a long solenoid changes, and outside it we take the field to be zero. An ideal voltmeter draws no current, and reads minus the line integral of E along its own leads. First we place two meters across the same two points in a circuit around the solenoid. Then we study a ring that exactly bounds a region of uniform field. Then we move the meter leads outside. Finally we find the first correction from the displacement current.",
                 [FadeIn(h), FadeIn(sol), FadeIn(xs), Create(w), FadeIn(r1), FadeIn(r2), FadeIn(nodes), FadeIn(rl)],
                 [FadeIn(st[0])],
                 [FadeIn(st[1]), FadeIn(m1), FadeIn(m2), Create(l1), Create(l2)],
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 FadeIn(st[4]))

    def sc03b_s(self):
        h = ttl("(a) Same two points, two readings")
        sol, xs, w, r1, r2, nodes, rl, m1, m2, l1, l2, cur = self.circuit()
        dots, mv = flow(Circle(radius=0.88).shift(P2(-3.9, -0.3)), 5, run=4)
        eq = col([r"\oint\mathbf{E}\cdot d\mathbf{l}=-\frac{d\Phi_B}{dt},\qquad|\mathcal{E}|=\alpha",
                  r"I=\frac{\alpha}{R_1+R_2}\quad\text{counterclockwise}",
                  r"\text{meter 1}+R_1:\ \text{no flux enclosed}",
                  r"V_1=+IR_1=\frac{\alpha R_1}{R_1+R_2}",
                  r"V_2=-IR_2=-\frac{\alpha R_2}{R_1+R_2}",
                  r"V_1-V_2=\alpha",
                  ("A voltage is path dependent when the flux changes.", GF)], x=3.4, top=2.75, w=6.6, fs=32, gap=0.34)
        lp = Polygon(P2(-6.4, -1.9), P2(-5.35, -1.9), P2(-5.35, 1.3), P2(-6.4, 1.3), stroke_width=0).set_fill(GF, 0.22)
        big = Polygon(P2(-6.4, -1.9), P2(-1.4, -1.9), P2(-1.4, 1.3), P2(-6.4, 1.3), stroke_width=0).set_fill(GLD, 0.14)
        om, say = self.ask("Same points, two readings?", "surprised", at=(5.9, -3.0), size=0.45)
        self.nar("The flux grows into the page, so the induced electric field circulates counterclockwise, with total emf alpha. The only current path is through the two resistors, so the current is alpha over their sum. Meter one and resistor one form a loop with no flux through it. So the meter reads the same as the drop across R one, counted from B to A, which is positive. For meter two, the current in R two runs from A to B, so its reading is negative. Both meters touch points A and B, yet they differ by alpha. The difference is the loop made by the two sets of leads, which does enclose the flux.",
                 [FadeIn(h), FadeIn(sol), FadeIn(xs), Create(w), FadeIn(r1), FadeIn(r2), FadeIn(nodes), FadeIn(rl), FadeIn(eq[0])],
                 [Create(cur), FadeIn(eq[1]), mv],
                 [FadeIn(m1), Create(l1), FadeIn(lp), FadeIn(eq[2]), FadeIn(om), FadeIn(say)],
                 FadeIn(eq[3]),
                 [FadeOut(lp), FadeIn(m2), Create(l2), FadeIn(eq[4]), FadeOut(om), FadeOut(say)],
                 FadeIn(eq[5]),
                 [FadeIn(big), FadeIn(eq[6]), Create(box(eq[5]))])

    def ring_pic(self):
        c = np.array([-3.9, -0.4])
        R = 1.8
        field = VGroup(*[cross((c[0] + x, c[1] + y), 0.12) for x in (-1.1, -0.4, 0.4, 1.1) for y in (-0.9, -0.2, 0.55) if x * x + y * y < 2.4])
        ring = Circle(radius=R, color=WHITE, stroke_width=5).move_to(P2(*c))
        P = c + R * np.array([np.cos(3 * PI / 4), np.sin(3 * PI / 4)])
        Q = c + R * np.array([np.cos(PI / 4), np.sin(PI / 4)])
        pq = VGroup(dot(tuple(P), GLD), dot(tuple(Q), GLD), N("P", (P[0] - 0.3, P[1] + 0.15), GLD, 22), N("Q", (Q[0] + 0.3, Q[1] + 0.15), GLD, 22))
        return c, R, field, ring, P, Q, pq

    def sc03c_s(self):
        h = ttl("(b) Leads along the chord")
        c, R, field, ring, P, Q, pq = self.ring_pic()
        chord = Line(P2(*P), P2(*Q), color=GF, stroke_width=5)
        m = meter((c[0], P[1]), "V")
        seg = VMobject(stroke_width=0).set_points_as_corners([P2(c[0] + R * np.cos(t), c[1] + R * np.sin(t)) for t in np.linspace(PI / 4, 3 * PI / 4, 40)] + [P2(*Q)]).set_fill(GLD, 0.4)
        circ = VGroup()
        for rr in (0.7, 1.45):
            for t in np.linspace(0, TAU, 8, endpoint=False):
                p = c + rr * np.array([np.cos(t), np.sin(t)])
                tn = np.array([-np.sin(t), np.cos(t)])
                L = 0.22 * rr
                circ.add(arr(P2(*(p - tn * L / 1.0)), P2(*(p + tn * L / 1.0)), EC, 3, 0.12))
        y0 = P[1]
        comp = VGroup(*[vec((x + 0.2, y0 - 0.32), (x - 0.2, y0 - 0.32), GLD, 3, 0.1) for x in np.linspace(P[0] + 0.3, Q[0] - 0.3, 5)])
        perp = DashedLine(P2(*c), P2(c[0], y0), color=GLD)
        dl = E(r"r/\sqrt2", (c[0] + 0.45, c[1] + 0.17), 24, 2, GLD)
        eq = col([r"I=\frac{\mathcal{E}}{R}=\frac{\pi r^2\alpha}{R}",
                  r"\mathbf{E}=\frac{\alpha\rho}{2}\,\hat{\boldsymbol\phi}\quad\text{(inside)}",
                  r"E_{\parallel}=\frac{\alpha}{2}\cdot\frac{r}{\sqrt2}\quad\text{constant on the chord}",
                  r"|V|=\frac{\alpha r}{2\sqrt2}\cdot\sqrt2\,r=\frac{\alpha r^2}{2}",
                  r"\text{check: }\ \frac{IR}{4}-\alpha\left(\frac{\pi r^2}{4}-\frac{r^2}{2}\right)=\frac{\alpha r^2}{2}"], x=3.4, top=2.6, w=6.6, fs=32, gap=0.5)
        self.nar("Now the ring of radius r and total resistance R bounds the field region, with B equal to alpha t. The emf is the area times alpha, so the current follows. By symmetry the induced electric field inside is circular, growing in proportion to distance from the centre. P and Q are a quarter turn apart, and the meter leads run straight along the chord. Project the circular field onto the chord. Every point of the chord gives the same component, because it depends only on the perpendicular distance from the centre. Multiply by the chord length, and the reading has magnitude alpha r squared over two. Check it with Stokes. The quarter arc drop, minus the changing flux through the shaded segment, gives the same number.",
                 [FadeIn(h), FadeIn(field), Create(ring), FadeIn(pq)],
                 FadeIn(eq[0]),
                 [FadeIn(circ), FadeIn(eq[1])],
                 [Create(chord), FadeIn(m)],
                 [FadeOut(circ), FadeIn(comp)],
                 [Create(perp), FadeIn(dl), FadeIn(eq[2])],
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 [FadeOut(comp), FadeOut(perp), FadeOut(dl), FadeIn(seg)],
                 FadeIn(eq[4]))

    def sc03d_s(self):
        h = ttl("(c) Leads outside the field region")
        c, R, field, ring, P, Q, pq = self.ring_pic()
        top = c[1] + R + 0.55
        s = VMobject(color=GF, stroke_width=5).set_points_as_corners([P2(*P), P2(P[0], top), P2(Q[0], top), P2(*Q)])
        m = meter((c[0], top), "V")
        bot = c[1] - R - 0.5
        lx, rx = c[0] - R - 0.55, c[0] + R + 0.55
        lg = VMobject(color=GF, stroke_width=5).set_points_as_corners([P2(*P), P2(lx, P[1]), P2(lx, bot), P2(rx, bot), P2(rx, Q[1]), P2(*Q)])
        m2 = meter((c[0], bot), "V")
        sa = Arc(radius=R, start_angle=PI / 4, angle=PI / 2, color=GLD, stroke_width=9).shift(P2(*c))
        la = Arc(radius=R, start_angle=3 * PI / 4, angle=3 * PI / 2, color=REDc, stroke_width=9).shift(P2(*c))
        eq = col([("Leads and short arc enclose no changing flux.", WHITE),
                  r"|V_{\rm short}|=I\,\frac{R}{4}=\frac{\pi\alpha r^2}{4}",
                  ("Leads and long arc enclose no changing flux either.", WHITE),
                  r"|V_{\rm long}|=I\,\frac{3R}{4}=\frac{3\pi\alpha r^2}{4}\quad\text{(opposite sign)}",
                  r"|V_{\rm short}|+|V_{\rm long}|=\pi r^2\alpha=\mathcal{E}",
                  ("Takeaway: the reading belongs to the loop of the leads, not to the two points.", GF)], x=3.4, top=2.8, w=6.6, fs=32, gap=0.28)
        self.nar("Move the leads outside the field, running beside the short arc. The loop made by the leads and that arc encloses no changing flux. So the meter reads exactly the resistive drop along the short arc, a quarter of the emf. Now take the leads around beside the long arc instead. Again no flux lies between leads and arc. The reading is now three quarters of the emf, and it has the opposite sign, because current runs the other way along this arc. The two readings differ by the full emf. That difference is the rate of change of the flux trapped between the two routes of the leads.",
                 [FadeIn(h), FadeIn(field), Create(ring), FadeIn(pq), Create(s), FadeIn(m)],
                 [Create(sa), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeOut(s), FadeOut(m), FadeOut(sa), Create(lg), FadeIn(m2)],
                 [Create(la), FadeIn(eq[2])],
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]))

    def sc03e_s(self):
        self.look(72, -60, at=(-4.0, -1.1))
        h = self.fix(ttl("(d) The first displacement current correction"))
        a = 1.9
        ka = ValueTracker(0.05)

        def bump():
            k = ka.get_value()
            return surf(lambda r, p: (r * np.cos(p), r * np.sin(p), 4.0 * k * k / 4 * (1 - (r / a) ** 2) + 0.002),
                        (0.001, a), (0, TAU), BC, 0.4, (8, 24), 0.7, 0.6)
        cur = key(always_redraw(bump))
        base = VGroup(ring3((0, 0, 0), a, col=GREY_B, w=5), ring3((0, 0, 1.7), a, col=GREY_B, w=2, op=0.6),
                      line3((a, 0, 0), (a, 0, 1.7), GREY_B, 2), line3((-a, 0, 0), (-a, 0, 1.7), GREY_B, 2),
                      arrow3((0, 0, 0), (0, 0, 2.5), GREY_B, 2.5))
        lb = N("height: B_z/(μ₀nI) − 1, magnified", (-4.1, 2.2), BC, 22, 6)
        lr = N("flat base: uniform field; rim: solenoid wall", (-4.1, -3.0), GREY_B, 20, 6)
        lk = N("illustrative: ka grows to 1.2", (-4.1, -3.55), GLD, 22, 6)
        eq = col([r"B_0=\mu_0 nI_0\sin\omega t",
                  r"E_\phi=-\frac{\rho}{2}\,\frac{dB_0}{dt}=-\frac{\mu_0nI_0\,\omega\rho}{2}\cos\omega t",
                  r"-\frac{\partial B_z}{\partial\rho}=\frac{1}{c^2}\frac{\partial E_\phi}{\partial t}=\frac{\mu_0nI_0\,\omega^2\rho}{2c^2}\sin\omega t",
                  r"B_z(a)=\mu_0nI\quad(\text{outside field taken as }0)",
                  r"B_z=\mu_0nI_0\sin\omega t\left[1+\frac{\omega^2(a^2-\rho^2)}{4c^2}\right]",
                  r"\text{quasistatic only if}\ \ \omega a/c\ll1"], x=3.4, top=2.75, w=6.6, fs=31, gap=0.34)
        bx = box(eq[4])
        self.flat(lb, lr, lk, bx, *eq)
        self.nar("The solenoid now has radius a and carries a sinusoidal current. To lowest order the field inside is uniform, mu zero n times the current. Its time variation induces a circular electric field. That changing electric field acts as a displacement current, which changes B across the radius. We fix the constant using the stated assumption that the field just outside is zero. The result is a small parabolic bump, largest on the axis. Raising the frequency raises the bump. The quasistatic answer holds only when omega a over c is much smaller than one.",
                 [FadeIn(h), Create(base), FadeIn(lb), FadeIn(lr), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(cur), FadeIn(eq[3])],
                 [FadeIn(eq[4]), Create(bx)],
                 [cont(ApplyMethod(ka.set_value, 1.2), 3.5), FadeIn(lk)],
                 self.go(4.0, 78, -20),
                 FadeIn(eq[5]))
        cur.clear_updaters()

    def sc03f_s(self):
        h = ttl("A caution about the outside field")
        eq = col([("A truly infinite solenoid in open space sends out a cylindrical wave.", WHITE),
                  r"B_{\rm in}=A\,J_0(k\rho),\qquad A=\mu_0nI\,\frac{i\pi ka}{2}\,H_1^{(1)}(ka)",
                  r"\frac{A}{\mu_0nI}\simeq1+\frac{(ka)^2}{4}\left[1-2\gamma-2\ln\frac{ka}{2}+i\pi\right]",
                  ("The outside field is small but not negligible at this order: it shifts the constant.", GLD),
                  ("The radial shape, minus k squared rho squared over four, is unchanged.", GF)], x=0, top=2.4, w=11.5, fs=36, gap=0.6)
        self.nar("One honest caution. For an infinitely long solenoid in open space, an outgoing wave leaves a small field outside. Solving that problem exactly gives this amplitude inside, with Bessel and Hankel functions. Expanded for small k a, the constant picks up a logarithm that the simple answer misses. So the constant depends on the outside condition. The radial shape of the correction does not.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]))

    # ================================================================ Q4
    def cap(self):
        a, z = 2.0, 0.8
        top = key(disc3(a, z, GREY_B, 0.22, (3, 24)))
        bot = key(disc3(a, -z, GREY_B, 0.35, (3, 24)))
        w1 = line3((0, 0, z), (0, 0, 2.2), WHITE, 5)
        w2 = line3((0, 0, -z), (0, 0, -2.2), WHITE, 5)
        i1 = arrow3((0.35, 0, 2.15), (0.35, 0, 1.15), GLD, 5)
        il = self.fix(E(r"I_0\cos\omega t", (-2.4, 1.9), 26, 2.5, GLD))
        base = VGroup(bot, w2, top, w1, i1)
        spots = [(r * np.cos(t), r * np.sin(t), r) for r, n in ((0.75, 5), (1.55, 9)) for t in np.linspace(0, TAU, n, endpoint=False)]

        def evec(bend):
            g = VGroup()
            for x, y, r in spots:
                half = 0.72 * (1 - bend * (r / a) ** 2)
                g.add(arrow3((x, y, half), (x, y, -half), EC, 4, 0.17))
            return key(g)

        def bsym():  # B circles clockwise seen from above, stronger further out
            g = VGroup()
            for r, n in ((0.7, 3), (1.35, 5)):
                g.add(ring3((0, 0, 0), r, col=BC, w=2 + 2.5 * r))
                for t in np.linspace(0, TAU, n, endpoint=False) + 0.4:
                    p, d = V(r * np.cos(t), r * np.sin(t), 0), V(np.sin(t), -np.cos(t), 0)
                    g.add(head3(p + 0.15 * d, d, BC, 0.3))
            return key(g)
        return base, il, evec, bsym

    def sc04a_s(self):
        self.look(70, -70, at=(-3.9, -0.4))
        h = self.fix(ttl("A circular capacitor at finite frequency"))
        base, il, evec, bsym = self.cap()
        dims = arrow3((0, 0, -0.8), (2.0 * np.cos(-0.5), 2.0 * np.sin(-0.5), -0.8), WHITE, 4)
        lab = N("radius a, gap d much smaller than a", (-3.9, -3.3), GREY_B, 22, 6)
        st = col([("A round parallel plate capacitor is fed along its axis. Ignore fringing.", WHITE),
                  ("(a) the fields in the gap to second order in the frequency", WHITE),
                  ("(b) the electric and magnetic field energies", WHITE),
                  ("(c) the equivalent series L and C, the resonance, and the exact value", WHITE)], x=3.4, top=2.4, w=6.6, gap=0.6)
        self.flat(lab, *st)
        self.nar("A capacitor made of two circular plates, with a gap much smaller than the radius, is driven by an alternating current. At low frequency it is just a capacitor. We find the fields to second order in the frequency. Then we integrate the energy densities. Finally we read off an effective inductance and capacitance, and compare the predicted resonance with the exact answer.",
                 [FadeIn(h), FadeIn(base), FadeIn(il), FadeIn(dims), FadeIn(lab), FadeIn(st[0])],
                 [FadeIn(evec(0.0))] + self.go(3.0, 80, -70),
                 FadeIn(st[1]),
                 [FadeIn(st[2])] + self.go(3.0, 65, -30),
                 FadeIn(st[3]))

    def sc04b_s(self):
        self.look(70, -70, at=(-3.9, -0.4))
        h = self.fix(ttl("(a) Iterate Maxwell's equations"))
        base, il, evec, bsym = self.cap()
        e0, e1 = evec(0.0), evec(0.45)
        bs = bsym()
        note = N("field bending exaggerated", (-3.9, -3.45), GLD, 22, 5)
        eq = col([r"k=\omega/c,\quad \dot Q=I(t)",
                  r"E^{(0)}=\frac{Q}{\pi\epsilon_0a^2}\quad\text{uniform}",
                  r"\nabla\times\mathbf{B}=\mu_0\epsilon_0\,\partial_t\mathbf{E}\Rightarrow B\approx\frac{\mu_0 I\rho}{2\pi a^2}",
                  r"\nabla\times\mathbf{E}=-\partial_t\mathbf{B}\Rightarrow E=E_c\left(1-\frac{k^2\rho^2}{4}\right)",
                  r"\epsilon_0\!\int\! E\,da=Q\ \Rightarrow\ E_c=\frac{Q}{\pi\epsilon_0a^2}\left(1+\frac{k^2a^2}{8}\right)",
                  r"E=\frac{Q}{\pi\epsilon_0a^2}\left[1+\frac{k^2}{8}\left(a^2-2\rho^2\right)\right]",
                  r"B_\phi=\frac{\mu_0I\rho}{2\pi a^2}\left[1+\frac{k^2}{8}\left(a^2-\rho^2\right)\right]",
                  r"\text{check: }B_\phi(a)=\frac{\mu_0 I}{2\pi a}"], x=3.4, top=2.9, w=6.6, fs=27, gap=0.19)
        bx5, bx6 = box(eq[5]), box(eq[6])
        self.flat(note, bx5, bx6, *eq)
        self.nar("We build the fields by going back and forth between two Maxwell equations. Start with the static field of a charge Q on the plate, uniform across the gap. A changing electric field acts as a current, so Ampere's law gives a circular magnetic field that grows with radius. That changing magnetic field induces, through Faraday's law, a correction to the electric field. It falls off as rho squared. The constant is fixed by total charge: the field integrated over the plate must still give Q. Here is the electric field to second order. One more pass through Ampere's law gives the magnetic field. At the rim it equals the field of a straight wire carrying I, exactly as Ampere's law demands.",
                 [FadeIn(h), FadeIn(base), FadeIn(il), FadeIn(eq[0])],
                 [FadeIn(e0), FadeIn(eq[1])],
                 [FadeIn(bs), FadeIn(eq[2])] + self.go(3.0, 50, -70),
                 [Transform(e0, e1), FadeIn(note), FadeIn(eq[3])] + self.go(2.0, 82, -70),
                 self.go(4.0, 68, -25),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(bx5)],
                 [FadeIn(eq[6]), Create(bx6)],
                 FadeIn(eq[7]))

    def sc04c_s(self):
        h = ttl("(b) Field energies")
        ax = Ax((-6.3, -2.4), 4.8, 4.0, 0, 1, -1.2, 1.2)
        fr = VGroup(arr(ax.P(0, 0), ax.P(1.08, 0), GREY_B, 2.5, 0.13), arr(ax.P(0, -1.2), ax.P(0, 1.3), GREY_B, 2.5, 0.13))
        f = ax.curve(lambda x: 1 - 2 * x * x, EC)
        g = ax.curve(lambda x: (1 - 2 * x * x) * x * 1.15, GLD)
        l1 = ax.lab(r"a^2-2\rho^2", 0.2, 1.05, EC, 26, RIGHT * 0.8)
        l2 = ax.lab(r"\times\,\text{area weight}", 0.62, 0.6, GLD, 24, RIGHT * 0.9 + UP * 0.1)
        lr = ax.lab(r"\rho/a", 1.0, 0, GREY_B, 24, DOWN * 0.4)
        eq = col([r"\bar w_e=\tfrac14\epsilon_0|E|^2,\quad\bar w_m=\frac{|B|^2}{4\mu_0}",
                  r"|E|^2\propto1+\frac{k^2}{4}\left(a^2-2\rho^2\right)",
                  r"\int_0^a(a^2-2\rho^2)\,\rho\,d\rho=0",
                  r"\int w_e\,d^3x=\frac{|I|^2d}{4\pi\epsilon_0\,\omega^2a^2}",
                  r"\int w_m\,d^3x=\frac{\mu_0|I|^2d}{32\pi}\left(1+\frac{\omega^2a^2}{12c^2}\right)",
                  ("Here I is the current amplitude and Q = I/(iω) in size.", GREY_B)], x=3.4, top=2.75, w=6.6, fs=31, gap=0.38)
        self.nar("Use the time averaged energy densities, written with the current amplitude. The electric field squared has a correction shaped like a squared minus two rho squared. Weighted by the area of each ring, its positive and negative parts cancel exactly. So the electric energy has no second order correction at all. The magnetic energy does get one, a factor of one plus omega squared a squared over twelve c squared.",
                 [FadeIn(h), Create(fr), FadeIn(lr), FadeIn(eq[0])],
                 [Create(f), FadeIn(l1), FadeIn(eq[1])],
                 [Create(g), FadeIn(l2), FadeIn(eq[2])],
                 [FadeIn(eq[3]), Create(box(eq[3], EC))],
                 [FadeIn(eq[4]), Create(box(eq[4], BC)), FadeIn(eq[5])])

    def sc04d_s(self):
        h = ttl("(c) Circuit elements and resonance")

        def J(n, x):
            return sum((-1) ** m / (math.factorial(m) * math.factorial(m + n)) * (x / 2) ** (2 * m + n) for m in range(20))
        ax = Ax((-6.3, -2.4), 5.0, 4.2, 0, 3.5, -3, 1.5)
        fr = VGroup(arr(ax.P(0, 0), ax.P(3.6, 0), GREY_B, 2.5, 0.13), arr(ax.P(0, -3), ax.P(0, 1.6), GREY_B, 2.5, 0.13))
        ex = ax.curve(lambda x: -J(0, x) / J(1, x), EC, 0.62, 3.2)
        ap = ax.curve(lambda x: x / 4 - 2 / x, GLD, 0.62, 3.5)
        d1 = Dot(ax.P(2.4048, 0), radius=0.09, color=EC)
        d2 = Dot(ax.P(2.8284, 0), radius=0.09, color=GLD)
        l1 = E(r"2.405", ax.p(2.2, 0.45), 26, 2, EC)
        l2 = E(r"2.83", ax.p(3.1, -0.45), 26, 2, GLD)
        lx = ax.lab(r"ka", 3.6, 0, GREY_B, 24, DOWN * 0.3 + RIGHT * 0.1)
        ly = N("reactance, in units of μ₀cd/2πa", (-3.9, 2.45), GREY_B, 20, 5)
        lg = VGroup(N("exact", (-3.6, -2.0), EC, 22, 2), N("series L and C", (-3.4, -2.55), GLD, 22, 3))
        eq = col([r"X=\frac{4\omega}{|I|^2}\int(w_m-w_e)\,d^3x=\omega L-\frac{1}{\omega C}",
                  r"L=\frac{\mu_0 d}{8\pi},\qquad C=\frac{\pi\epsilon_0a^2}{d}",
                  r"\omega_{\rm res}=\frac{1}{\sqrt{LC}}=\frac{2\sqrt2\,c}{a}\approx\frac{2.83\,c}{a}",
                  r"\text{exact: }E\propto J_0(k\rho),\ \ X=-\frac{\mu_0cd}{2\pi a}\,\frac{J_0(ka)}{J_1(ka)}",
                  r"J_0(ka)=0\ \Rightarrow\ ka=2.405",
                  ("The estimate is 18 percent high: ka near 2.8 is not small.", GLD),
                  ("Takeaway: circuit elements are the first terms of the field solution.", GF)], x=3.4, top=2.75, w=6.6, fs=31, gap=0.3)
        self.nar("The reactance of the gap is set by the difference between magnetic and electric energy. Comparing with an inductor in series with a capacitor gives both values. The capacitance is the familiar static one. The resonance of this series pair sits at k a equal to two root two. The exact solution has Bessel functions, with reactance proportional to J zero over J one. It vanishes at the first zero of J zero. The two curves agree at low frequency, but the estimate is about eighteen percent high at resonance. Circuit elements are just the leading terms of the field solution.",
                 [FadeIn(h), Create(fr), FadeIn(lx), FadeIn(ly), FadeIn(eq[0])],
                 [FadeIn(eq[1]), Create(box(eq[1]))],
                 [Create(ap), FadeIn(d2), FadeIn(l2), FadeIn(eq[2]), FadeIn(lg[1])],
                 [Create(ex), FadeIn(lg[0]), FadeIn(eq[3])],
                 [FadeIn(d1), FadeIn(l1), FadeIn(eq[4])],
                 still(),
                 FadeIn(eq[5]),
                 FadeIn(eq[6]))

    # ================================================================ Q5
    def sc05a_s(self):
        h = ttl("Charge inside a conducting medium")
        c = (-3.9, -0.4)
        med = Circle(radius=2.3, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.25).move_to(P2(*c))
        bl = Circle(radius=0.7, stroke_width=0).set_fill(GLD, 0.8).move_to(P2(*c))
        ar = radial(c, 0.85, 1.6, 10, RHO)
        lm = N("uniform ε and σ", (-3.9, 2.3), GREY_B, 22, 4)
        st = col([r"\mathbf{J}=\sigma\mathbf{E}",
                  ("(a) free charge density decays exponentially, and how fast in copper", WHITE),
                  ("(b) for a spherical blob, B stays zero although currents flow", WHITE),
                  ("(c) where the charge and the lost energy go", WHITE)], top=2.4, fs=40, gap=0.6)
        self.nar("A medium with uniform permittivity and conductivity obeys Ohm's law. We put some free charge inside it. First we show the charge density decays exponentially, and estimate the time for copper. Second we explain why no magnetic field appears for a spherical blob. Third we ask where the charge and energy end up.",
                 [FadeIn(h), FadeIn(med), FadeIn(lm), FadeIn(st[0])],
                 FadeIn(bl),
                 FadeIn(st[1]),
                 [FadeIn(st[2]), Create(ar)],
                 FadeIn(st[3]))

    def sc05b_s(self):
        h = ttl("(a) Exponential decay")
        ax = Ax((-6.3, -2.4), 5.0, 4.0, 0, 4, 0, 1.1)
        fr = ax.frame()
        cv = ax.curve(lambda t: np.exp(-t), GLD)
        vl = ax.vline(1.0, WHITE)
        hl = ax.hline(np.exp(-1), WHITE)
        l1 = ax.lab(r"\rho(t)/\rho(0)", 0.4, 1.1, GLD, 26, RIGHT * 2.4)
        l2 = ax.lab(r"1/e", 4.0, np.exp(-1), WHITE, 24, UP * 0.3)
        lx = ax.lab(r"t/\tau", 4.0, 0, GREY_B, 24, DOWN * 0.35)
        eq = col([r"\partial_t\rho+\nabla\cdot\mathbf{J}=0",
                  r"\nabla\cdot\mathbf{J}=\sigma\,\nabla\cdot\mathbf{E}=\frac{\sigma}{\epsilon}\,\rho",
                  r"\partial_t\rho=-\frac{\sigma}{\epsilon}\,\rho",
                  r"\rho(\mathbf{r},t)=\rho(\mathbf{r},0)\,e^{-t/\tau},\qquad\tau=\epsilon/\sigma",
                  r"\text{copper: }\sigma\approx6\times10^7\,{\rm S/m},\ \epsilon\approx\epsilon_0",
                  r"\tau\approx1.5\times10^{-19}\ {\rm s}",
                  ("Shorter than the electron collision time (about 10⁻¹⁴ s), so DC Ohm's law fails there.", GLD)], x=3.4, top=2.75, w=6.6, fs=32, gap=0.32)
        self.nar("Charge conservation links the rate of change of density to the divergence of current. With Ohm's law and Gauss's law, that divergence is sigma over epsilon times the density. So each point obeys its own simple decay equation. The density at every point decays in place, with time constant epsilon over sigma. The shape of the blob never changes. For copper, taking epsilon near the vacuum value, the time is about ten to the minus nineteen seconds. That is shorter than the time between electron collisions, so treat it as a formal estimate, not a measured rate.",
                 [FadeIn(h), Create(fr), FadeIn(lx), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), Create(box(eq[3])), cont(Create(cv), 3.0), FadeIn(l1)],
                 [Create(vl), Create(hl), FadeIn(l2)],
                 [FadeIn(eq[4]), FadeIn(eq[5])],
                 FadeIn(eq[6]))

    def sc05c_s(self):
        self.look(72, -60, at=(-3.9, -0.5))
        h = self.fix(ttl("(b) and (c): no magnetic field, and where it all goes"))
        t = ValueTracker(0.0)
        R = 2.1
        med = sphere3(R, GREY_B, 0.03, sop=0.3)
        bl = key(always_redraw(lambda: sphere3(0.75, GLD, 0.05 + 0.7 * np.exp(-t.get_value()), (6, 12), sop=0.4)))
        sf = always_redraw(lambda: sphere3(R, GLD, 0.01 + 0.25 * (1 - np.exp(-t.get_value())), (8, 16), sop=0.7 * (1 - np.exp(-t.get_value()))))

        def arrows():
            f = np.exp(-t.get_value())
            g = VGroup()
            for i, u in enumerate(fib(16)):
                far = 0.9 + 0.12 + 0.9 * f
                if i % 2 == 0:
                    g.add(arrow3(0.85 * u, far * u, RHO, 5, 0.17))
                else:
                    g.add(arrow3(far * u, 0.85 * u, PUR, 5, 0.17))
            return g
        ar = key(always_redraw(arrows))
        lg = VGroup(N("conduction J", (-5.4, 2.4), RHO, 22, 3), N("displacement ε ∂E/∂t", (-2.6, 2.4), PUR, 22, 3.6))
        eq = col([r"\text{spherical symmetry: }\mathbf{B}=B_r(r)\,\hat{\mathbf{r}}",
                  r"\nabla\cdot\mathbf{B}=0\Rightarrow B_r=C/r^2,\ \text{regular}\Rightarrow\mathbf{B}=0",
                  r"0=\mu_0\left(\mathbf{J}+\epsilon\,\partial_t\mathbf{E}\right):\quad\epsilon\,\partial_t\mathbf{E}=-\sigma\mathbf{E}",
                  ("The charge reappears on the outer surface of the medium.", WHITE),
                  r"\text{heat}=\int_0^\infty\!\sigma E_0^2\,e^{-2t/\tau}dt=\frac{\epsilon E_0^2}{2}",
                  ("All the lost field energy, per unit volume, becomes Joule heat.", WHITE),
                  ("Takeaway: currents need not make magnetic fields.", GF)], x=3.4, top=2.75, w=6.6, fs=31, gap=0.34)
        b2, b4 = box(eq[2]), box(eq[4])
        self.flat(lg, b2, b4, *eq)
        om, say = self.ask("Current, but no B?", "doubtful", at=(5.9, -3.0))
        self.nar("The picture is spherically symmetric, so a magnetic field could only point radially. No divergence and regularity at the centre then force it to vanish. In the Ampere Maxwell equation the left side is zero. So the conduction current is cancelled, point by point, by the displacement current. As time passes the blob fades and the charge appears on the outer surface. The field outside the medium never changes, because the total charge is the same. The field inside dies, and its energy is dissipated. Integrating the Joule heating over all time gives exactly the initial energy density.",
                 [FadeIn(h), FadeIn(med), FadeIn(bl), FadeIn(ar), FadeIn(eq[0]), FadeIn(om), FadeIn(say)],
                 [FadeIn(eq[1])] + self.go(2.0, 72, -40),
                 FadeIn(eq[2]),
                 [FadeIn(lg), Create(b2), FadeOut(om), FadeOut(say)],
                 [FadeIn(sf), cont(ApplyMethod(t.set_value, 1.2), 3.5), FadeIn(eq[3])],
                 cont(ApplyMethod(t.set_value, 3.5), 3.0),
                 [FadeIn(eq[4])] + self.go(3.0, 65, -10),
                 [FadeIn(eq[5]), Create(b4), FadeIn(eq[6])])
        for m in (bl, sf, ar):
            m.clear_updaters()

    # ================================================================ Q6
    def wave(self, t):
        """E_z and B_y against x for the switched on sheet, front at |x|=t (c=1)"""
        axE = Ax((-6.6, 0.55), 5.6, 1.6, -4, 4, -3.2, 0.2)
        axB = Ax((-6.6, -2.9), 5.6, 2.4, -4, 4, -3.2, 3.2)

        def fE(x):
            return -max(t.get_value() - abs(x), 0.0)

        def fB(x):
            return np.sign(x) * max(t.get_value() - abs(x), 0.0)

        fr = VGroup(arr(axE.P(-4, 0), axE.P(4.3, 0), GREY_B, 2.5, 0.12), arr(axB.P(-4, 0), axB.P(4.3, 0), GREY_B, 2.5, 0.12),
                    DashedLine(P2(-3.8, 2.6), P2(-3.8, -2.9), color=GLD, stroke_width=3))
        ce = always_redraw(lambda: axE.curve(fE, EC, n=321))
        cb = always_redraw(lambda: axB.curve(fB, BC, n=321))
        lab = VGroup(E(r"E_z", (-6.3, 1.6), 30, 1, EC), E(r"B_y", (-6.3, -0.5), 30, 1, BC), E(r"x", (-0.6, -1.7), 26),
                     N("current sheet", (-3.8, -3.4), GLD, 22, 3))
        return axE, axB, fr, ce, cb, lab

    def sc06a_s(self):
        self.look(68, -65, at=(-3.8, -0.4))
        h = self.fix(ttl("Potentials that switch on"))
        t = ValueTracker(0.01)
        sx = 0.85

        def plane(x, colr, op, half=1.25):
            m = VMobject(color=colr, stroke_width=3)
            m.set_points_as_corners([V(x, -half, -half), V(x, half, -half), V(x, half, half), V(x, -half, half), V(x, -half, -half)])
            return m.set_fill(colr, op)

        def waves():
            T = t.get_value()
            g = VGroup(plane(-T * sx, EC, 0.08), plane(T * sx, EC, 0.08))
            for s in (-1, 1):
                for x in (0.4, 1.1, 1.8, 2.5):
                    amp = max(T - x, 0.0) * 0.55
                    seen = amp > 0.06
                    amp = max(amp, 0.07)
                    p = V(s * x * sx, 0, 0)
                    pair = VGroup(arrow3(p, p + V(0, 0, -amp), EC, 5, 0.18), arrow3(p, p + V(0, s * amp, 0), BC, 5, 0.18))
                    if not seen:
                        pair.set_opacity(0)
                    g.add(pair)
            return g
        sheet = key(plane(0, GLD, 0.3))
        kar = arrow3((0, -1.0, -0.8), (0, -1.0, 0.9), GLD, 7, 0.25)
        axis = arrow3((-2.9, 0, 0), (3.0, 0, 0), GREY_B, 2.5)
        wv = key(always_redraw(waves))
        lab = VGroup(N("E (blue), B (red)", (-3.8, -2.8), WHITE, 22, 5),
                     N("gold: current sheet at x = 0; blue squares: fronts", (-3.8, -3.35), GLD, 20, 6))
        st = col([r"\Phi=0,\quad\mathbf{A}=\frac{\mu_0k}{4c}\,(ct-|x|)^2\,\hat{\mathbf{z}}\ \ (|x|<ct)",
                  r"\mathbf{A}=0\quad\text{otherwise}",
                  ("(a) fields, all of Maxwell's equations, and the source", WHITE),
                  ("(b) field energy in a box at two times", WHITE),
                  ("(c) Poynting flux into the box", WHITE),
                  ("(d) power delivered by the source", WHITE)], x=3.4, top=2.6, w=6.6, fs=32, gap=0.45)
        self.flat(lab, *st)
        self.nar("Here the scalar potential is zero, and the vector potential is a parabola that switches on behind a front. The front moves outward from the plane x equals zero at the speed of light. We find the fields and check all of Maxwell's equations, including the jumps. Then we follow the energy: into a box, and out of the source.",
                 [FadeIn(h), FadeIn(st[0]), FadeIn(st[1]), Create(axis), FadeIn(sheet), Create(kar), FadeIn(lab)],
                 [FadeIn(wv), cont(ApplyMethod(t.set_value, 3.0), 4.0)],
                 [FadeIn(st[2])] + self.go(3.0, 75, -40),
                 [FadeIn(st[3]), FadeIn(st[4]), FadeIn(st[5])] + self.go(2.0, 65, -75))
        wv.clear_updaters()

    def sc06b_s(self):
        h = ttl("(a) Fields, Maxwell, and the source")
        t = ValueTracker(1.5)
        axE, axB, fr, ce, cb, lab = self.wave(t)
        eq = col([r"\mathbf{E}=-\partial_t\mathbf{A}=-\frac{\mu_0k}{2}(ct-|x|)\,\hat{\mathbf{z}}",
                  r"\mathbf{B}=\nabla\times\mathbf{A}=\pm\frac{\mu_0k}{2c}(ct-|x|)\,\hat{\mathbf{y}}\quad(x\gtrless0)",
                  r"\nabla\cdot\mathbf{E}=0,\qquad\nabla\cdot\mathbf{B}=0",
                  r"\nabla\times\mathbf{E}=\mp\frac{\mu_0k}{2}\,\hat{\mathbf{y}}=-\partial_t\mathbf{B}",
                  r"\nabla\times\mathbf{B}=-\frac{\mu_0k}{2c}\,\hat{\mathbf{z}}=\mu_0\epsilon_0\,\partial_t\mathbf{E}",
                  r"x=0:\ \hat{\mathbf{x}}\times\Delta\mathbf{B}=\mu_0\mathbf{K}\ \Rightarrow\ \mathbf{K}=kt\,\hat{\mathbf{z}}",
                  r"|x|=ct:\ E,B\to0\ \text{continuously}",
                  ("The source: a uniform sheet current in the plane x = 0, growing from t = 0.", GF)], x=3.4, top=2.8, w=6.6, fs=29, gap=0.24)
        self.nar("The electric field is minus the time derivative of A, a ramp pointing along minus z. The magnetic field is the curl, pointing along y, with opposite signs on the two sides. Both fields depend only on x and point across it, so both divergences vanish. The curl of E equals minus the rate of change of B. The curl of B matches the displacement current, so there is no volume current. Across the sheet B jumps by mu zero k t, which demands a surface current K equal to k t. At the front both fields vanish smoothly, so nothing sits there. So the source is a sheet current that starts at time zero and grows steadily.",
                 [FadeIn(h), Create(fr), FadeIn(lab), FadeIn(ce), FadeIn(eq[0])],
                 [FadeIn(cb), FadeIn(eq[1])],
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), cont(ApplyMethod(t.set_value, 2.6), 3.0)],
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(box(eq[5]))],
                 [FadeIn(eq[6]), cont(ApplyMethod(t.set_value, 3.6), 3.0)],
                 FadeIn(eq[7]))

    def sc06c_s(self):
        h = ttl("(b) and (c): energy in a box and the flux in")
        x0 = -6.3
        sheet = Line(P2(x0, -2.6), P2(x0, 1.9), color=GLD, stroke_width=8)
        bx = Rectangle(width=1.8, height=2.6, color=WHITE, stroke_width=3).move_to(P2(-3.0, -0.4))
        ld = E(r"x=d", (-3.9, -3.0), 26)
        lh = E(r"d+h", (-2.1, -3.0), 26)
        t = ValueTracker(0.05)

        def field():
            w = t.get_value()
            front = x0 + w
            g = VGroup(Line(P2(front, -2.6), P2(front, 1.9), color=EC, stroke_width=4))
            if front > -3.9:
                e = min(front, -2.1)
                g.add(Rectangle(width=e + 3.9, height=2.6, stroke_width=0).set_fill(EC, 0.35).move_to(P2((e - 3.9) / 2, -0.4)))
            return g
        fl = always_redraw(field)
        sv = vec((-4.8, -0.4), (-3.95, -0.4), GF, 8, 0.22)
        sl = E(r"\mathbf{S}", (-4.5, 0.05), 30, 1, GF)
        eq = col([r"u=\frac{\epsilon_0E^2}{2}+\frac{B^2}{2\mu_0}=\frac{\mu_0k^2}{4c^2}(ct-x)^2",
                  r"t_1=d/c:\quad W=0",
                  r"t_2=(d+h)/c:\quad W=lw\int_d^{d+h}\!u\,dx=\frac{\mu_0k^2\,lwh^3}{12c^2}",
                  r"\mathbf{S}=\frac{\mathbf{E}\times\mathbf{B}}{\mu_0}=\frac{\mu_0k^2}{4c}(ct-x)^2\,\hat{\mathbf{x}}",
                  r"P_{\rm in}=\frac{\mu_0k^2lw}{4c}(ct-d)^2\quad(\text{face }x=d\text{ only})",
                  r"\int_{t_1}^{t_2}\!P_{\rm in}\,dt=\frac{\mu_0k^2\,lwh^3}{12c^2}\quad\checkmark"], x=3.4, top=2.75, w=6.6, fs=30, gap=0.34)
        self.nar("The energy density has equal electric and magnetic parts, adding to this. The box starts a distance d from the sheet and is h long, with face area l w. At time t one the front only just touches the box, so it holds no energy. By time t two the front has crossed it, and integrating gives this energy. The Poynting vector points away from the sheet. Only the near face sees it, since the front has not yet passed the far face. Integrating the incoming power over the interval reproduces the stored energy exactly.",
                 [FadeIn(h), FadeIn(sheet), Create(bx), FadeIn(ld), FadeIn(lh), FadeIn(fl), FadeIn(eq[0])],
                 still(),
                 [cont(ApplyMethod(t.set_value, 2.4), 3.0), FadeIn(eq[1])],
                 [cont(ApplyMethod(t.set_value, 4.2), 3.0), FadeIn(eq[2])],
                 [Create(sv), FadeIn(sl), FadeIn(eq[3])],
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(box(eq[5], GF))])

    def sc06d_s(self):
        h = ttl("(d) What the source pays")
        sheet = Line(P2(-3.9, -2.4), P2(-3.9, 1.6), color=GLD, stroke_width=10)
        k = vec((-3.55, -1.0), (-3.55, 0.4), GLD, 6)
        kl = E(r"K=kt", (-2.9, 0.5), 28, 2, GLD)
        ev = vec((-4.25, 0.4), (-4.25, -1.0), EC, 6)
        el = E(r"E(0)", (-4.85, 0.5), 28, 2, EC)
        s1 = vec((-4.3, 1.2), (-6.0, 1.2), GF, 6)
        s2 = vec((-3.5, 1.2), (-1.8, 1.2), GF, 6)
        eq = col([r"E(0,t)=-\frac{\mu_0ck\,t}{2}",
                  r"P_{\rm source}=-\mathbf{E}\cdot\mathbf{K}=\frac{\mu_0ck^2t^2}{2}\ \ \text{per area}",
                  r"S(0^\pm)=\frac{\mu_0ck^2t^2}{4}\ \ \text{to each side}",
                  r"2\,S=P_{\rm source}\quad\checkmark",
                  r"\frac{d}{dt}\left[2\int_0^{ct}\!u\,dx\right]=\frac{d}{dt}\,\frac{\mu_0ck^2t^3}{6}=\frac{\mu_0ck^2t^2}{2}",
                  ("Takeaway: the energy in the wave is paid for by whoever drives the current against E.", GF)], x=3.4, top=2.75, w=6.6, fs=31, gap=0.32)
        self.nar("At the sheet the electric field points opposite to the current. So an external agent must push the charges against it. The power it supplies per unit area is minus E dot K. The Poynting vector carries half of this away on each side. The two halves add up to the input. As a second check, the total field energy grows as t cubed, and its rate of change is the same power.",
                 [FadeIn(h), FadeIn(sheet), FadeIn(k), FadeIn(kl), FadeIn(ev), FadeIn(el), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 [Create(s1), Create(s2), FadeIn(eq[2])],
                 [FadeIn(eq[3]), Create(box(eq[3], GF))],
                 [FadeIn(eq[4]), FadeIn(eq[5])])

    # ================================================================ Q7
    def pcharge(self, t, c=(-3.9, -0.4)):
        def draw():
            s = np.sin(t.get_value())
            d = np.cos(t.get_value())
            g = VGroup(q(c, 1, 0.14 + 0.2 * (1 + s) / 2))
            if abs(d) > 0.06:
                for a in np.linspace(0, TAU, 8, endpoint=False):
                    u = P2(np.cos(a), np.sin(a))
                    p0, p1 = P2(*c) + 2.1 * u, P2(*c) + (2.1 - 1.3 * abs(d)) * u
                    if d < 0:
                        p0, p1 = P2(*c) + 0.55 * u, P2(*c) + (0.55 + 1.3 * abs(d)) * u
                    g.add(arr(p0, p1, RHO, 5, 0.16))
            return g
        return always_redraw(draw)

    def sc07a_s(self):
        self.look(70, -55, at=(-3.9, -0.4))
        h = self.fix(ttl("A charge that is being filled"))
        t = ValueTracker(0.0)

        def draw():
            s, d = np.sin(t.get_value()), np.cos(t.get_value())
            g = VGroup(ball3(REDc, 0.14 + 0.2 * (1 + s) / 2))
            for u in fib(14):
                L = max(1.3 * abs(d), 0.06)
                p0, p1 = (2.1 * u, (2.1 - L) * u) if d >= 0 else (0.55 * u, (0.55 + L) * u)
                g.add(arrow3(p0, p1, RHO, 5, 0.18))
            return g
        pc = key(always_redraw(draw))
        lj = N("current J flows radially", (-3.9, -3.3), RHO, 22, 5)
        st = col([r"\rho=q(t)\,\delta^3(\mathbf{r}),\qquad\mathbf{J}=-\frac{\dot q}{4\pi r^2}\,\hat{\mathbf{r}}",
                  ("(a) continuity, the Coulomb gauge potentials, the fields, all of Maxwell", WHITE),
                  ("(b) a gauge in which the scalar potential vanishes", WHITE),
                  ("(c) potentials with no scalar part for a constant charge, and their transform", WHITE)], x=3.4, top=2.4, w=6.6, fs=34, gap=0.6)
        self.flat(lj, *st)
        self.nar("A point charge at the origin changes with time, fed by a current flowing in radially from all directions. We check charge continuity and find the potentials in the Coulomb gauge. Then we find a gauge with no scalar potential. Finally, for a constant charge, we meet potentials that look strange but describe something very familiar.",
                 [FadeIn(h), FadeIn(pc), FadeIn(lj), FadeIn(st[0])],
                 [cont(ApplyMethod(t.set_value, 3 * PI), 4.0)] + self.go(4.0, 65, -25),
                 [FadeIn(st[1]), cont(ApplyMethod(t.set_value, 4 * PI), 3.0)],
                 FadeIn(st[2]),
                 FadeIn(st[3]))
        pc.clear_updaters()

    def sc07b_s(self):
        h = ttl("(a) Coulomb gauge")
        t = ValueTracker(0.0)
        pc = self.pcharge(t)
        eq = col([r"\nabla\cdot\mathbf{J}=-\dot q\,\delta^3(\mathbf{r})=-\partial_t\rho\quad\checkmark",
                  r"\nabla^2\Phi=-\rho/\epsilon_0\Rightarrow\Phi=\frac{q(t)}{4\pi\epsilon_0r}",
                  r"\Box\mathbf{A}=-\mu_0\mathbf{J}+\mu_0\epsilon_0\nabla\partial_t\Phi",
                  r"=\frac{\mu_0\dot q\,\hat{\mathbf{r}}}{4\pi r^2}-\frac{\mu_0\dot q\,\hat{\mathbf{r}}}{4\pi r^2}=0\ \Rightarrow\ \mathbf{A}=0",
                  r"\mathbf{E}=\frac{q(t)}{4\pi\epsilon_0r^2}\,\hat{\mathbf{r}},\qquad\mathbf{B}=0",
                  r"\nabla\cdot\mathbf{E}=\rho/\epsilon_0,\ \ \nabla\times\mathbf{E}=0",
                  r"\mu_0\mathbf{J}+\mu_0\epsilon_0\,\partial_t\mathbf{E}=0=\nabla\times\mathbf{B}",
                  ("The displacement current cancels the conduction current exactly.", GF)], x=3.4, top=2.8, w=6.6, fs=31, gap=0.24)
        self.nar("The divergence of the current is minus q dot times a delta function, which is exactly what continuity requires. In the Coulomb gauge the scalar potential solves Poisson's equation instant by instant. The wave equation for A has two source terms. The first comes from the current, the second from the changing scalar potential. They cancel exactly, so A is zero. The electric field is then an ordinary Coulomb field with the present value of q, and there is no magnetic field. Gauss's law and Faraday's law are clearly satisfied. In Ampere's law the two currents add to zero, matching zero curl of B. So a real current flows, yet makes no magnetic field.",
                 [FadeIn(h), FadeIn(pc), FadeIn(eq[0])],
                 [FadeIn(eq[1]), cont(ApplyMethod(t.set_value, PI), 3.0)],
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 [FadeIn(eq[4]), cont(ApplyMethod(t.set_value, 2 * PI), 3.0)],
                 FadeIn(eq[5]),
                 FadeIn(eq[6]),
                 FadeIn(eq[7]))

    def sc07c_s(self):
        h = ttl("(b) and (c): same fields, different potentials")
        a = pill("Φ = q/4πε₀r,   A = 0", PHI, 5.2, 1.0, 26).move_to(P2(-3.9, 1.3))
        b = pill("Φ = 0,   A radial, growing with t", PUR, 5.2, 1.0, 24).move_to(P2(-3.9, -1.6))
        ar1 = CurvedArrow(P2(-5.6, 0.7), P2(-5.6, -1.0), angle=1.2, color=GLD)
        ar2 = CurvedArrow(P2(-2.2, -1.0), P2(-2.2, 0.7), angle=1.2, color=GF)
        l1 = E(r"+\nabla\chi,\ -\partial_t\chi", (-3.9, -0.15), 28, 3, GLD)
        lf = E(r"\text{same }\mathbf{E},\ \mathbf{B}", (-3.9, -2.9), 30, 3, GF)
        eq = col([r"\chi=\frac{1}{4\pi\epsilon_0r}\int_0^tq\,dt'",
                  r"\Phi'=\Phi-\partial_t\chi=0",
                  r"\mathbf{A}'=\nabla\chi=-\frac{\hat{\mathbf{r}}}{4\pi\epsilon_0r^2}\int_0^tq\,dt'",
                  r"\text{(c)}\ \ \mathbf{A}=-\frac{qt\,\hat{\mathbf{r}}}{4\pi\epsilon_0r^2}:\ \ \mathbf{E}=\frac{q\,\hat{\mathbf{r}}}{4\pi\epsilon_0r^2},\ \ \mathbf{B}=0",
                  r"\rho=q\,\delta^3(\mathbf{r}),\qquad\mathbf{J}=0",
                  r"\chi=-\frac{qt}{4\pi\epsilon_0r}:\ \ \mathbf{A}'=0,\ \ \Phi'=\frac{q}{4\pi\epsilon_0r}",
                  ("A static charge at rest, written in unfamiliar potentials.", GF)], x=3.4, top=2.8, w=6.6, fs=30, gap=0.3)
        self.nar("To remove the scalar potential we choose a gauge function whose time derivative equals Phi. The new scalar potential is then zero. The new vector potential is the gradient of that function, radial and accumulating in time. Its time derivative returns the same electric field. Now take a potential with no scalar part, growing linearly in time. Its fields are just a static Coulomb field and no magnetic field. The sources are a fixed point charge and no current. The given gauge function removes the vector potential and restores the usual Coulomb potential. So potentials can look time dependent while the physics is completely static.",
                 [FadeIn(h), FadeIn(a), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [Create(ar1), FadeIn(l1), FadeIn(b), FadeIn(eq[2])],
                 [FadeIn(lf)],
                 FadeIn(eq[3]),
                 still(),
                 FadeIn(eq[4]),
                 [Create(ar2), FadeIn(eq[5]), Create(box(eq[5]))],
                 FadeIn(eq[6]))

    # ================================================================ Q8
    def sc08a_s(self):
        h = ttl("The Lorenz gauge")
        phi = pill("Φ equation", PHI, 2.8, 0.9).move_to(P2(-5.3, 0.9))
        aa = pill("A equation", PUR, 2.8, 0.9).move_to(P2(-2.3, 0.9))
        ln = Line(P2(-4.3, 0.4), P2(-3.3, -0.9), color=GLD, stroke_width=5)
        ln2 = Line(P2(-3.3, 0.4), P2(-4.3, -0.9), color=GLD, stroke_width=5)
        L = pill("L couples them", GLD, 3.4, 0.9).move_to(P2(-3.8, -1.5))
        st = col([r"L=\nabla\cdot\mathbf{A}+\mu_0\epsilon_0\,\partial_t\Phi",
                  ("(a) write both potential equations symmetrically; L = 0 decouples them", WHITE),
                  ("(b) show L = 0 can always be reached; what about Φ = 0 or A = 0?", WHITE),
                  ("(c) show that retarded potentials satisfy L = 0", WHITE)], x=3.4, top=2.4, w=6.6, fs=34, gap=0.6)
        self.nar("Maxwell's equations written with potentials are coupled through one combination, which we call L. First we write both equations in a symmetric form. Second we show a gauge with L equal to zero always exists, and ask about two other choices. Third we verify directly that the retarded potentials obey it.",
                 [FadeIn(h), FadeIn(phi), FadeIn(aa), Create(ln), Create(ln2), FadeIn(L), FadeIn(st[0])],
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc08b_s(self):
        h = ttl("(a) Symmetric form and decoupling")
        phi = pill("Φ,  source ρ", PHI, 3.0, 0.9).move_to(P2(-5.3, 0.9))
        aa = pill("A,  source J", PUR, 3.0, 0.9).move_to(P2(-2.1, 0.9))
        L = pill("L", GLD, 1.0, 0.9).move_to(P2(-3.7, -1.2))
        l1 = Line(phi.get_bottom(), L.get_top(), color=GLD, stroke_width=5)
        l2 = Line(aa.get_bottom(), L.get_top(), color=GLD, stroke_width=5)
        z = N("L = 0 cuts the link", (-3.7, -2.5), GF, 24, 5)
        eq = col([r"\Box\equiv\nabla^2-\mu_0\epsilon_0\,\partial_t^2",
                  r"\nabla^2\Phi+\partial_t(\nabla\cdot\mathbf{A})=-\rho/\epsilon_0",
                  r"\Box\mathbf{A}-\nabla L=-\mu_0\mathbf{J}",
                  r"\partial_t(\nabla\cdot\mathbf{A})=\partial_tL-\mu_0\epsilon_0\,\partial_t^2\Phi",
                  r"\Box\Phi+\partial_tL=-\rho/\epsilon_0",
                  r"L=0:\quad\Box\Phi=-\rho/\epsilon_0,\quad\Box\mathbf{A}=-\mu_0\mathbf{J}"], x=3.4, top=2.6, w=6.6, fs=32, gap=0.42)
        self.nar("Use the box symbol for the wave operator. Gauss's law gives this equation for Phi, which also contains the divergence of A. Ampere's law gives a wave equation for A, with a gradient of L attached. Now rewrite the time derivative of the divergence in terms of L. The equation for Phi takes the matching form, with a time derivative of L. When L vanishes, the two potentials obey separate wave equations with their own sources.",
                 [FadeIn(h), FadeIn(phi), FadeIn(aa), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), FadeIn(L), Create(l1), Create(l2)],
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), Create(box(eq[4])), Create(box(eq[2]))],
                 [FadeIn(eq[5]), FadeOut(l1), FadeOut(l2), FadeOut(L), FadeIn(z)])

    def sc08c_s(self):
        h = ttl("(b) Which gauges are always available?")
        a = pill("Lorenz: always", GF, 4.6, 0.9, 26).move_to(P2(-3.9, 1.4))
        b = pill("Φ = 0: always", GF, 4.6, 0.9, 26).move_to(P2(-3.9, -0.1))
        c = pill("A = 0: only if B = 0", REDc, 4.6, 0.9, 26).move_to(P2(-3.9, -1.6))
        eq = col([r"\mathbf{A}'=\mathbf{A}+\nabla\chi,\quad\Phi'=\Phi-\partial_t\chi",
                  r"L'=L+\Box\chi",
                  r"\text{solve }\Box\chi=-L\quad(\text{retarded solution})",
                  ("Any extra χ with □χ = 0 keeps the gauge.", GREY_B),
                  r"\Phi'=0:\quad\chi=\int^t\Phi\,dt'",
                  r"\mathbf{A}'=0:\quad\nabla\chi=-\mathbf{A}\ \Rightarrow\ \nabla\times\mathbf{A}=\mathbf{B}=0"], x=3.4, top=2.6, w=6.6, fs=32, gap=0.45)
        self.nar("Under a gauge transformation, A gains a gradient and Phi loses a time derivative. So L changes by the wave operator acting on chi. To reach the Lorenz gauge we solve a wave equation with a source, which we know how to do. The solution is not unique. To make Phi vanish we just integrate Phi over time, so that is always possible. To make A vanish we would need A to be a pure gradient. That forces the magnetic field to be zero, so it is impossible whenever B is not.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), FadeIn(a)],
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), FadeIn(b)],
                 FadeIn(eq[5]),
                 [FadeIn(c), Create(box(eq[5], REDc))])

    def sc08d_s(self):
        h = ttl("(c) Retarded potentials obey the condition")
        src = Ellipse(width=1.9, height=1.3, color=GLD, stroke_width=3).set_fill(GLD, 0.2).move_to(P2(-5.0, -0.9))
        xs = dot((-4.9, -0.8), GLD, 0.09)
        ob = dot((-1.9, 1.3), WHITE, 0.11)
        Rl = DashedLine(P2(-4.9, -0.8), P2(-1.9, 1.3), color=WHITE)
        lr = E(r"R=|\mathbf{r}-\mathbf{r}'|", (-4.2, 0.8), 28, 3)
        lx = E(r"\mathbf{r}'", (-5.0, -1.3), 30)
        lo = E(r"\mathbf{r}", (-1.7, 1.65), 30)
        tr = E(r"t_r=t-R/c", (-3.9, -2.4), 32, 4, GF)
        rings = VGroup(*[Circle(radius=r, color=GREY_D, stroke_width=2).move_to(P2(-1.9, 1.3)) for r in (0.8, 1.7, 2.6)])
        rings = VGroup(*[Arc(radius=r, start_angle=PI * 0.95, angle=PI * 0.6, color=GREY_D, stroke_width=3).shift(P2(-1.9, 1.3)) for r in (1.0, 2.0, 3.66)])
        eq = col([r"\nabla\cdot\frac{\mathbf{J}}{R}=\frac{\nabla\cdot\mathbf{J}}{R}+\frac{\nabla'\cdot\mathbf{J}}{R}-\nabla'\cdot\frac{\mathbf{J}}{R}",
                  r"\nabla\cdot\mathbf{J}=-\frac1c\,\dot{\mathbf{J}}\cdot\nabla R",
                  r"\nabla'\cdot\mathbf{J}=-\dot\rho(\mathbf{r}',t_r)+\frac1c\,\dot{\mathbf{J}}\cdot\nabla R",
                  r"\nabla\cdot\frac{\mathbf{J}}{R}=-\frac{\dot\rho}{R}-\nabla'\cdot\frac{\mathbf{J}}{R}",
                  r"\nabla\cdot\mathbf{A}=-\frac{\mu_0}{4\pi}\int\frac{\dot\rho(\mathbf{r}',t_r)}{R}d^3x'",
                  r"=-\mu_0\epsilon_0\,\partial_t\Phi\qquad\checkmark",
                  ("Takeaway: charge conservation is what the Lorenz condition encodes.", GF)], x=3.4, top=2.8, w=6.6, fs=30, gap=0.3)
        self.nar("The source current is evaluated at the retarded time, which depends on both the field point and the source point. A standard identity moves the derivative from the field point to the source point. The derivative with respect to the field point acts only through the retarded time. The derivative with respect to the source point acts twice. Once directly, where charge conservation gives minus the rate of change of density. And once through the retarded time, with the opposite sign to before. Adding them, the retarded time pieces cancel. The leftover total divergence integrates to a surface term at infinity, which vanishes. What remains is minus mu zero epsilon zero times the time derivative of Phi.",
                 [FadeIn(h), FadeIn(src), FadeIn(xs), FadeIn(ob), Create(Rl), FadeIn(lr), FadeIn(lx), FadeIn(lo), FadeIn(tr), Create(rings)],
                 FadeIn(eq[0]),
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(box(eq[5], GF)), FadeIn(eq[6])])

    # ================================================================ Q9
    def loops(self):
        """field lines r = C sin^2(theta) of the dipole pattern, theta measured from the x axis, in several planes"""
        g = VGroup()
        for C, n in ((1.0, 4), (1.7, 6), (2.5, 6)):
            for az in np.linspace(0, TAU, n, endpoint=False) + 0.3:
                e = V(0, np.cos(az), np.sin(az))
                pts = [C * np.sin(th) ** 2 * (np.cos(th) * V(1, 0, 0) + np.sin(th) * e) for th in np.linspace(0.25, PI - 0.25, 50)]
                g.add(path3(pts, PUR, 2.5, 0.9))
                d = pts[27] - pts[23]
                g.add(head3(pts[25] + 0.1 * d / np.linalg.norm(d), d, PUR, 0.22))
        return g

    def sc09a_s(self):
        h = ttl("The Coulomb gauge and causality")
        src = vec((-4.25, -0.4), (-3.55, -0.4), RHO, 8, 0.22)
        sl = N("a little current J", (-3.9, -0.95), RHO, 22, 3)
        st = col([r"\nabla\cdot\mathbf{A}=0",
                  ("Show that A obeys a wave equation driven only by the transverse current.", WHITE),
                  ("Show that this transverse current is nonzero even outside the source.", WHITE),
                  ("Explain how E stays causal although Φ responds instantly.", WHITE)], x=3.4, top=2.4, w=6.6, fs=36, gap=0.6)
        self.nar("In the Coulomb gauge the vector potential has zero divergence. The scalar potential then follows the charge density instantly, everywhere. We show that A is driven only by the transverse part of the current. That part turns out to spread over all space. And yet the electric field still obeys causality.",
                 [FadeIn(h), Create(src), FadeIn(sl), FadeIn(st[0])],
                 still(),
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc09b_s(self):
        self.look(72, -75, at=(-3.9, -0.5))
        h = self.fix(ttl("Splitting the current"))
        src = key(arrow3((-0.4, 0, 0), (0.4, 0, 0), RHO, 8, 0.25))
        lp = key(self.loops())
        lj = N("transverse current $\\mathbf{J}_t$ outside the source", (-3.9, -3.5), PUR, 20, 6)
        eq = col([r"\nabla^2\Phi=-\rho/\epsilon_0",
                  r"\Box\mathbf{A}=-\mu_0\mathbf{J}+\mu_0\epsilon_0\,\nabla\partial_t\Phi",
                  r"\mathbf{J}=\mathbf{J}_l+\mathbf{J}_t,\ \ \nabla\times\mathbf{J}_l=0,\ \ \nabla\cdot\mathbf{J}_t=0",
                  r"\nabla\cdot\mathbf{J}_l=-\partial_t\rho\ \Rightarrow\ \mathbf{J}_l=\epsilon_0\nabla\partial_t\Phi",
                  r"\Box\mathbf{A}=-\mu_0\mathbf{J}_t",
                  r"\text{outside: }\mathbf{J}=0,\ \ \mathbf{J}_t=-\mathbf{J}_l=-\epsilon_0\nabla\partial_t\Phi",
                  r"\mathbf{J}_t=\frac{3(\dot{\mathbf{p}}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}-\dot{\mathbf{p}}}{4\pi r^3}"], x=3.4, top=2.8, w=6.6, fs=31, gap=0.28)
        bx4 = box(eq[4])
        self.flat(lj, bx4, *eq)
        self.nar("Gauss's law gives Poisson's equation for Phi with no time delay. The equation for A has the current, plus a term from the changing Phi. Split the current into a part with no curl and a part with no divergence. Charge conservation fixes the curl free part, and it equals the extra term exactly. So only the transverse part is left as a source. Now look outside the region that carries current. The total J vanishes there, so the transverse part must cancel the longitudinal part. For a changing dipole moment it has the shape of a dipole field, falling off as one over r cubed.",
                 [FadeIn(h), Create(src), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), Create(bx4)],
                 [FadeIn(eq[5])],
                 [Create(lp), FadeIn(lj)],
                 [FadeIn(eq[6])] + self.go(4.0, 65, -35))

    def sc09c_s(self):
        h = ttl("Why E is still causal")
        c = P2(-3.9, -0.4)
        src = dot((-3.9, -0.4), RHO, 0.14)
        rad = ValueTracker(0.2)
        cone = always_redraw(lambda: Circle(radius=rad.get_value(), color=GLD, stroke_width=4).move_to(c))
        ob = dot((-1.5, 1.4), WHITE, 0.11)
        e1 = vec((-1.5, 1.4), (-0.75, 1.95), PHI, 5)
        e2 = vec((-1.5, 1.4), (-2.25, 0.85), GF, 6)
        l1 = E(r"-\nabla(\Delta\Phi)", (-1.1, 2.45), 34, 3, PHI)
        l2 = E(r"-\partial_t\mathbf{A}", (-2.3, 0.2), 34, 3, GF)
        li = N("outside the light sphere the two changes cancel", (-3.9, -3.45), GLD, 22, 6.4)
        eq = col([r"\nabla\times(\nabla\times\mathbf{E})=-\mu_0\,\partial_t\mathbf{J}-\frac{1}{c^2}\partial_t^2\mathbf{E}",
                  r"\Box\mathbf{E}=\frac{1}{\epsilon_0}\nabla\rho+\mu_0\,\partial_t\mathbf{J}",
                  ("The sources here are local, so E is given by a retarded integral.", WHITE),
                  r"\mathbf{E}=-\nabla\Phi-\partial_t\mathbf{A}",
                  r"r>ct:\quad\Delta\mathbf{E}=0\ \Rightarrow\ -\partial_t\mathbf{A}=+\nabla(\Delta\Phi)",
                  ("Takeaway: a potential may be instantaneous, the fields are not.", GF)], x=3.4, top=2.6, w=6.6, fs=31, gap=0.45)
        om, say = self.ask("Is causality broken?", "surprised", at=(-6.2, -3.3), side=RIGHT, size=0.4)
        self.nar("To see what the electric field does, eliminate the potentials entirely. Take the curl of Faraday's law and use Ampere's law. The result is a wave equation for E whose sources are just the charge and current where they are. So a change at the source reaches a distant point only after the light travel time. But Phi changes there immediately. The missing piece is supplied by the vector potential, driven by the transverse current that fills all space. Outside the light sphere the two changes are equal and opposite. Instantaneous potentials are allowed, because only fields are measured.",
                 [FadeIn(h), FadeIn(src), FadeIn(eq[0]), FadeIn(om), FadeIn(say)],
                 still(),
                 [FadeIn(eq[1]), FadeOut(om), FadeOut(say)],
                 [FadeIn(cone), cont(ApplyMethod(rad.set_value, 2.2), 3.0), FadeIn(eq[2]), FadeIn(ob)],
                 [Create(e1), FadeIn(l1), FadeIn(eq[3])],
                 [Create(e2), FadeIn(l2)],
                 [FadeIn(eq[4]), Create(box(eq[4])), FadeIn(li)],
                 FadeIn(eq[5]))

    # ================================================================ Q10
    def sc10a_s(self):
        h = ttl("Fields of a moving point charge")
        path = VMobject(color=GREY_B, stroke_width=3).set_points_smoothly([P2(-6.4, -2.0), P2(-5.0, -0.4), P2(-3.6, -1.2), P2(-2.2, 0.2), P2(-1.2, -0.3)])
        ch = q((-6.4, -2.0), 1, 0.2)
        ob = dot((-2.6, 2.0), WHITE, 0.12)
        lo = N("observer at x", (-4.3, 2.0), WHITE, 22, 3)
        st = col([r"\mathbf{R}=\mathbf{x}-\mathbf{r}_0,\qquad\kappa=1-\frac{\mathbf{v}\cdot\hat{\mathbf{R}}}{c}",
                  r"\text{(a)}\ \ \int d^3x'\,\delta\!\left[\mathbf{x}'-\mathbf{r}_0(t_{\rm ret})\right]=\frac1\kappa",
                  ("(b) from Jefimenko's equations, derive the Heaviside and Feynman forms of E and B", WHITE)], x=3.4, top=2.4, w=6.6, fs=34, gap=0.7)
        self.nar("A point charge moves along a given path, and we watch from a fixed point. Because signals travel at the speed of light, what we see depends on where the charge was earlier. First we show that integrating the retarded delta function gives one over kappa, not one. Then we turn Jefimenko's formulas into two famous expressions for the fields.",
                 [FadeIn(h), Create(path), FadeIn(ob), FadeIn(lo), FadeIn(st[0])],
                 [FadeIn(ch), cont(MoveAlongPath(ch, path), 4.0)],
                 FadeIn(st[1]),
                 FadeIn(st[2]))

    def sc10b_s(self):
        h = ttl("(a) The factor one over kappa")
        c_, v_, L_ = 1.0, 0.5, 1.2
        t = ValueTracker(0.0)
        y = -0.3
        track = Line(P2(-6.8, y - 0.6), P2(-0.8, y - 0.6), color=GREY_D)
        ob = dot((-0.8, y), WHITE, 0.14)
        lo = N("observer", (-1.2, y + 1.7), WHITE, 22, 2)
        x0 = -6.6
        rod = always_redraw(lambda: Rectangle(width=L_, height=0.5, stroke_width=0).set_fill(GLD, 0.85).move_to(P2(x0 + v_ * t.get_value() + L_ / 2 + 0.4, y)))
        front = always_redraw(lambda: Line(P2(x0 + c_ * t.get_value(), y - 0.6), P2(x0 + c_ * t.get_value(), y + 1.1), color=EC, stroke_width=6))
        t_in = 0.4 / (c_ - v_)
        t_out = (0.4 + L_) / (c_ - v_)
        a, b = x0 + c_ * t_in, x0 + c_ * t_out

        def swept():
            u = t.get_value()
            if u <= t_in:
                return VGroup()
            e = x0 + c_ * min(u, t_out)
            return VGroup(Line(P2(a, y - 0.85), P2(e, y - 0.85), color=REDc, stroke_width=9))
        sw = always_redraw(swept)
        ls = N("distance the front travels inside the charge: L/(1 − v/c)", (-3.8, y - 1.6), REDc, 22, 6)
        lf = N("information front, speed c", (-4.6, 1.6), EC, 22, 6)
        eq = col([r"\mathbf{y}=\mathbf{x}'-\mathbf{r}_0\!\left(t-\frac{|\mathbf{x}-\mathbf{x}'|}{c}\right)",
                  r"\frac{\partial y_i}{\partial x'_j}=\delta_{ij}-\frac{v_i\,n_j}{c},\quad\mathbf{n}=\hat{\mathbf{R}}",
                  r"\det\left(1-\frac{\mathbf{v}\,\mathbf{n}^T}{c}\right)=1-\frac{\mathbf{v}\cdot\mathbf{n}}{c}=\kappa",
                  r"\int\delta(\mathbf{y})\,d^3x'=\int\delta(\mathbf{y})\,\frac{d^3y}{\kappa}=\frac1\kappa",
                  ("A charge moving toward us looks longer to the front that collects its signal.", GF)], x=3.5, top=2.7, w=6.4, fs=31, gap=0.5)
        om, say = self.ask("Why not simply one?", "thinking", at=(-6.2, -3.3), side=RIGHT, size=0.4)
        self.nar("Picture a small spread out charge as a rod moving toward the observer. The signal that reaches the observer at one instant is collected by a front moving toward them at speed c. The front enters the rod at the back and must chase the front end, which is running away. So it spends longer inside, and counts more charge than the rod really holds. The stretch factor is one over one minus v over c. In three dimensions, change variables to y, the argument of the delta function. The Jacobian matrix is the identity minus an outer product. Its determinant is exactly kappa. So the integral is one over kappa, evaluated at the retarded time.",
                 [FadeIn(h), Create(track), FadeIn(ob), FadeIn(lo), FadeIn(rod), FadeIn(om), FadeIn(say)],
                 [FadeIn(front), FadeIn(lf), FadeIn(sw)],
                 cont(ApplyMethod(t.set_value, t_in + 0.9), 3.0),
                 cont(ApplyMethod(t.set_value, t_out + 0.3), 4.0),
                 [FadeIn(ls), FadeOut(om), FadeOut(say)],
                 FadeIn(eq[0]),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), Create(box(eq[3])), FadeIn(eq[4])])

    def sc10c_s(self):
        h = ttl("(b) Jefimenko to Heaviside")
        w, A, om = 1.0, 1.2, 0.6
        obs = np.array([-1.3, 1.9])
        cen = np.array([-4.8, -1.0])

        def pos(s):
            return cen + A * np.array([np.cos(om * s), np.sin(om * s)])

        def tret(t):
            s = t - np.linalg.norm(obs - cen)
            for _ in range(60):
                s = t - np.linalg.norm(obs - pos(s)) / 2.0
            return s
        t = ValueTracker(0.0)
        orbit = Circle(radius=A, color=GREY_D, stroke_width=3).move_to(P2(*cen))
        now = always_redraw(lambda: q(tuple(pos(t.get_value())), 1, 0.18))
        ret = always_redraw(lambda: Circle(radius=0.18, color=GLD, stroke_width=4).move_to(P2(*pos(tret(t.get_value())))))
        lineR = always_redraw(lambda: Line(P2(*pos(tret(t.get_value()))), P2(*obs), color=GLD, stroke_width=3))
        ob = dot(tuple(obs), WHITE, 0.12)
        lg = VGroup(N("charge now", (-5.3, 2.3), REDc, 22, 3), N("seen: retarded position", (-4.9, 1.75), GLD, 22, 4))
        eq = col([r"\mathbf{E}=\frac{1}{4\pi\epsilon_0}\int\!\left\{\frac{\hat{\mathbf{R}}}{R^2}[\rho]+\frac{\hat{\mathbf{R}}}{cR}[\dot\rho]-\frac{[\dot{\mathbf{J}}]}{c^2R}\right\}d^3x'",
                  r"\mathbf{B}=\frac{\mu_0}{4\pi}\int\!\left\{\frac{[\mathbf{J}]\times\hat{\mathbf{R}}}{R^2}+\frac{[\dot{\mathbf{J}}]\times\hat{\mathbf{R}}}{cR}\right\}d^3x'",
                  r"[\dot\rho]=\partial_t[\rho]\quad(\mathbf{x},\mathbf{x}'\ \text{fixed})",
                  r"\rho=q\,\delta,\ \ \mathbf{J}=\rho\,\mathbf{v}\ \Rightarrow\ \int f\,\delta\,d^3x'=\left[\frac{f}{\kappa}\right]_{\rm ret}",
                  r"\mathbf{E}=\frac{q}{4\pi\epsilon_0}\left\{\left[\frac{\mathbf{n}}{\kappa R^2}\right]+\frac{\partial_t}{c}\left[\frac{\mathbf{n}}{\kappa R}\right]-\frac{\partial_t}{c^2}\left[\frac{\mathbf{v}}{\kappa R}\right]\right\}",
                  r"\mathbf{B}=\frac{\mu_0q}{4\pi}\left\{\left[\frac{\mathbf{v}\times\mathbf{n}}{\kappa R^2}\right]+\frac{\partial_t}{c}\left[\frac{\mathbf{v}\times\mathbf{n}}{\kappa R}\right]\right\}"], x=3.4, top=2.8, w=6.8, fs=31, gap=0.34)
        self.nar("Jefimenko's equations give the fields as integrals over the retarded sources. Here is the electric field, and here the magnetic field. Each time derivative at the retarded time can be taken outside, since the field point and source point are held fixed. Now insert a point charge: its density is a delta function, and its current is that times the velocity. By part a, every integral returns its integrand at the retarded position, divided by kappa. That gives the electric field in Heaviside's form. The magnetic field follows the same way. In the animation the gold circle is the position the observer currently sees.",
                 [FadeIn(h), Create(orbit), FadeIn(ob), FadeIn(now), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), cont(ApplyMethod(t.set_value, 2.0), 3.0)],
                 [FadeIn(eq[3]), cont(ApplyMethod(t.set_value, 3.5), 3.0)],
                 still(),
                 [FadeIn(eq[4]), Create(box(eq[4], EC))],
                 [FadeIn(eq[5]), Create(box(eq[5], BC))],
                 [FadeIn(ret), FadeIn(lineR), FadeIn(lg)],
                 cont(ApplyMethod(t.set_value, 8.0), 4.5))

    def sc10d_s(self):
        h = ttl("(b) From Heaviside to Feynman")
        pa = pill("1. retarded Coulomb field", GLD, 5.8, 0.85, 20).move_to(P2(-3.8, 1.5))
        pb = pill("2. its rate of change times delay", EC, 5.8, 0.85, 20).move_to(P2(-3.8, 0.0))
        pc = pill("3. second derivative of the direction", GF, 5.8, 0.85, 20).move_to(P2(-3.8, -1.5))
        lr = N("acceleration enters the 1/R part of term 3: radiation", (-3.8, -2.7), GF, 22, 6)
        eq = col([r"t'=t-R(t')/c\ \Rightarrow\ \frac{dt'}{dt}=\frac1\kappa",
                  r"\frac1\kappa=1-\frac1c\,\partial_tR,\qquad\left[\frac{\mathbf{v}}{\kappa}\right]=-\partial_t\mathbf{R}",
                  r"\partial_t\mathbf{R}=\dot R\,\mathbf{n}+R\,\dot{\mathbf{n}}",
                  r"-\frac{\partial_t}{c^2}\left[\frac{\mathbf{v}}{\kappa R}\right]=\frac{\partial_t}{c^2}\left(\frac{\dot R}{R}\mathbf{n}+\dot{\mathbf{n}}\right)",
                  r"\mathbf{E}=\frac{q}{4\pi\epsilon_0}\left\{\frac{\mathbf{n}}{R^2}+\frac{R}{c}\,\partial_t\frac{\mathbf{n}}{R^2}+\frac{1}{c^2}\,\partial_t^2\mathbf{n}\right\}_{\rm ret}",
                  r"\mathbf{B}=\frac{\mu_0q}{4\pi}\left\{\frac{\mathbf{v}\times\mathbf{n}}{\kappa^2R^2}+\frac{1}{cR}\,\partial_t\frac{\mathbf{v}\times\mathbf{n}}{\kappa}\right\}_{\rm ret}"], x=3.4, top=2.8, w=6.8, fs=31, gap=0.34)
        self.nar("For Feynman's form we need how the retarded time runs. Differentiating its definition shows that retarded time advances at the rate one over kappa. So one over kappa is one minus the rate of change of R over c. And velocity over kappa is minus the time derivative of the separation vector. Split that vector into its length times its direction. The velocity term then becomes a derivative of two pieces. When we add the other terms, the pieces with R dot times n cancel, leaving three terms. Those three terms are Feynman's formula. The magnetic field simplifies the same way. At large distance, the part that falls only as one over R comes from acceleration, inside the third term.",
                 [FadeIn(h), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(pa), FadeIn(pb), FadeIn(pc)],
                 [FadeIn(eq[4]), Create(box(eq[4]))],
                 [FadeIn(eq[5]), Create(box(eq[5], BC))],
                 FadeIn(lr))

    def sc10e_s(self):
        h = ttl("Check and takeaway")
        c = (-3.9, -0.4)
        ch = q(c, 1, 0.25)
        ar = radial(c, 0.45, 2.2, 12, EC)
        lb = N("charge at rest: a pure Coulomb field", (-3.9, -3.3), EC, 22, 6)
        eq = col([r"\mathbf{v}=0:\quad\kappa=1,\quad\mathbf{n},\,R\ \text{constant}",
                  r"\mathbf{E}=\frac{q\,\mathbf{n}}{4\pi\epsilon_0R^2},\qquad\mathbf{B}=0",
                  ("Numerical test on an oscillating path: Heaviside, Feynman and Liénard-Wiechert give the same E.", WHITE),
                  ("Takeaway: evaluate at the retarded time, and remember the factor one over kappa.", GF)], x=3.4, top=2.2, w=6.6, fs=34, gap=0.7)
        self.nar("As a check, put the charge at rest. Then kappa is one and every time derivative vanishes. Both forms reduce to Coulomb's law, with no magnetic field. We also tested a moving charge numerically, and the different formulas agree. The lesson: evaluate at the retarded time, and never forget the factor one over kappa.",
                 [FadeIn(h), FadeIn(ch), FadeIn(eq[0])],
                 still(),
                 [Create(ar), FadeIn(lb), FadeIn(eq[1])],
                 FadeIn(eq[2]),
                 FadeIn(eq[3]))

    def sc99_end(self):
        self.end_card("Q02", "Practice problems: boundary value problems")
