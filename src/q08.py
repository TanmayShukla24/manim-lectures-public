"""Q08: practice questions 40 to 45, boundary value problems in magnetostatics."""
from up3d_I import *
from three_d import ThreeD
from qhelp_G import *


# ---- exact field pictures ----------------------------------------------------
def tube_psi(mu, a, b):
    """flux function for a line dipole inside a permeable tube; source strength A = -1"""
    A = -1.0
    D_ = (mu + 1) ** 2 * b * b - (mu - 1) ** 2 * a * a
    D = 2 * A * (mu + 1) * b * b / D_
    C = D * (mu - 1) / (b * b * (mu + 1))
    Eo = D * 2 * mu / (mu + 1)
    Bi = C + D / a ** 2 - A / a ** 2

    def f(x, y):
        r = np.hypot(x, y)
        cs = x / r
        return np.where(r < a, (Bi * r - A / r) * cs, np.where(r < b, mu * (C * r - D / r) * cs, (-Eo / r) * cs))
    return f


def cyl_psi(mu, a, b):
    """flux function for a permeable tube across a unit uniform field along x"""
    D_ = (mu + 1) ** 2 * b * b - (mu - 1) ** 2 * a * a
    A1 = -4 * mu * b * b / D_
    C = -2 * b * b * (mu + 1) / D_
    D = -2 * b * b * a * a * (mu - 1) / D_
    Eo = b * b * (mu * mu - 1) * (b * b - a * a) / D_

    def f(x, y):
        r = np.hypot(x, y)
        sn = y / r
        return np.where(r < a, -A1 * r * sn, np.where(r < b, -mu * (C * r - D / r) * sn, (r + Eo / r) * sn))
    return f


def slab_A(mu, h=1.0):
    k = (mu - 1) / (mu + 1)
    qq = 2 * mu / (mu + 1)

    def f(x, y):
        r1 = np.sqrt(x * x + (y - h) ** 2)
        r2 = np.sqrt(x * x + (y + h) ** 2)
        return np.where(y >= 0, -(np.log(r1) + k * np.log(r2)), -qq * np.log(r1))
    return f


def sol_psi(L=5.0, a=1.0, nl=60):
    """flux function rho*A_phi of a finite solenoid (rings, complete elliptic integrals by AGM)"""
    zs = -L / 2 + (np.arange(nl) + 0.5) * L / nl

    def f(z, x):
        rho = np.abs(x) + 1e-6
        tot = 0.0
        for z0 in zs:
            k2 = 4 * a * rho / ((a + rho) ** 2 + (z - z0) ** 2)
            k2 = np.minimum(k2, 1 - 1e-7)
            am, g = np.ones_like(k2), np.sqrt(1 - k2)
            c2, p2 = k2.copy(), 1.0
            for _ in range(6):
                cn = (am - g) / 2
                am, g = (am + g) / 2, np.sqrt(am * g)
                p2 *= 2
                c2 = c2 + p2 * cn ** 2
            K = PI / (2 * am)
            Ee = K * (1 - c2 / 2)
            tot = tot + np.sqrt(a * rho / k2) * ((1 - k2 / 2) * K - Ee)
        return tot * (L / nl) / PI
    return f


class Q08(Up3I, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Q08", "Practice problems: boundary value problems in magnetostatics")

    # ================================================================ Q40
    def sc40a_s(self):
        self.look(66, -100, at=(-3.6, -0.35))
        h = self.fix(H("Two wires inside a steel tube"))
        a_, b_ = 1.125, 1.5
        w1 = key(arrow3((0.22, 0, -1.7), (0.22, 0, 1.9), RHO, 6, 0.25))
        w2 = key(arrow3((-0.22, 0, 1.9), (-0.22, 0, -1.7), GLD, 6, 0.25))
        lab = VGroup(self.tag(r"+I", (0.65, 0, 2.0), RHO), self.tag(r"-I", (-0.65, 0, 2.0), GLD))
        dl = self.tag(r"d", (0, -0.1, -2.05))
        lv = [-6, -2, -0.7, -0.26, -0.09, 0.09, 0.26, 0.7, 2, 6]
        put = [lambda x, y: (b_ * x, b_ * y, 0.0)]
        bare = curves3(tube_psi(1.0, 0.75, 1.0), lv, (-1.75, 1.75), (-1.75, 1.75), put, BC, 2.6)
        steel = curves3(tube_psi(100.0, 0.75, 1.0), lv, (-1.75, 1.75), (-1.75, 1.75), put, BC, 2.6)
        tube = VGroup(*[surf(lambda t, z: (R * np.cos(t), R * np.sin(t), z), (0, PI), (-1.4, 1.4), GREY_B, 0.2, (12, 2)) for R in (a_, b_)],
                      *[surf(lambda r, t: (r * np.cos(t), r * np.sin(t), z0), (a_, b_), (0, TAU), GREY_B, 0.22, (1, 28)) for z0 in (-1.4, 1.4)])
        tl = self.fix(E(r"\mu_r,\ a<\rho<b", (-3.6, -3.35), 28))
        st = col([("Two long parallel wires, a distance d apart, carry opposite currents.", WHITE),
                  ("(a) For small d, find the magnetic scalar potential.", GLD),
                  ("(b) Centre the pair in a steel tube. By what factor F does the outside field drop?", GLD),
                  r"F=\frac{4\mu_r b^2}{(\mu_r+1)^2b^2-(\mu_r-1)^2a^2}",
                  (r"Then put in $\mu_r=200$, $b=1.25$ cm, wall 3 mm.", WHITE)], top=2.6, fs=34, gap=0.5)
        self.hud(*st)
        self.nar("Household wiring is a pair of wires carrying the same current in opposite directions. Their stray field can be reduced by running them inside a steel pipe. First we find the potential of the bare pair when the spacing is small. Then we add the pipe, with inner radius a and outer radius b. We want the factor by which the outside field drops. Finally we put in real numbers.",
                 [FadeIn(h), FadeIn(w1), FadeIn(w2), FadeIn(lab), FadeIn(dl), FadeIn(st[0])],
                 cont(Create(bare), 3.0),
                 [FadeIn(st[1])] + self.go(3.0, 50, -90),
                 [FadeIn(tube), ReplacementTransform(bare, steel), FadeIn(tl), FadeIn(st[2])],
                 [FadeIn(st[3])] + self.go(3.0, 30, -90),
                 [FadeIn(st[4])] + self.go(3.0, 68, -70))

    def sc40b_s(self):
        h = H("(a) The pair as a line dipole")
        O = (-4.2, -1.0)
        w1, w2 = cur((-3.6, -1.0), True), cur((-4.8, -1.0), False)
        P = (-2.2, 1.7)
        v1 = vec((-3.6, -1.0), P, GREY_B, 3)
        v2 = vec((-4.8, -1.0), P, GREY_B, 3)
        v0 = vec(O, P, EC, 4)
        pl = E(r"P\,(\rho,\phi)", (-2.0, 2.05), 28)
        x_ax = arr(P2(-6.4, -1.0), P2(-1.2, -1.0), GREY_D, 2, 0.12)
        eq = col([r"\Phi_M=-\frac{I}{2\pi}\,\phi\quad(\text{one wire, }\mathbf{H}=-\nabla\Phi_M)",
                  r"\Phi_M=-\frac{I}{2\pi}\,(\phi_1-\phi_2)",
                  r"\phi_{1,2}\simeq\phi\mp\frac d2\,\frac{\partial\phi}{\partial x}",
                  r"\frac{\partial\phi}{\partial x}=-\frac{\sin\phi}{\rho}",
                  r"\phi_1-\phi_2\simeq\frac{d\sin\phi}{\rho}",
                  r"\Phi_M\simeq-\frac{I\,d\,\sin\phi}{2\pi\rho}"], top=2.75, fs=32, gap=0.3)
        self.nar("Outside the wires there is no current, so H is minus the gradient of a scalar potential. For one straight wire that potential is just the angle around the wire, times minus I over two pi. With two wires, we subtract the angle seen from the second wire from the angle seen from the first. Each wire is shifted by half of d along x. So each angle differs from the central angle by a small derivative. That derivative is minus sine phi over rho. The difference of the two angles is therefore d sine phi over rho. This is the potential of a two dimensional dipole, falling as one over rho.",
                 [FadeIn(h), FadeIn(w1), FadeIn(w2), FadeIn(x_ax), FadeIn(eq[0])],
                 still(),
                 [Create(v1), Create(v2), FadeIn(pl), FadeIn(eq[1])],
                 Create(v0),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(box(eq[5]))])

    def sc40c_s(self):
        h = H("(b) Three regions, four unknowns")
        c = (-3.8, -0.4)
        tube = ring_region(c, 1.45, 2.0)
        w1, w2 = cur((-3.62, -0.4), True, 0.13), cur((-3.98, -0.4), False, 0.13)
        r1 = E(r"1", (-3.8, 0.55), 32, 1, GLD)
        r2 = E(r"2", (-3.8, 1.3), 32, 1, WHITE)
        r3 = E(r"3", (-3.8, 2.2), 32, 1, GF)
        ra = vec(c, (-2.55, -1.1), WHITE, 3, 0.12)
        rb = vec(c, (-4.8, -2.13), WHITE, 3, 0.12)
        ral = VGroup(E(r"a", (-2.95, -0.62), 26), E(r"b", (-4.62, -1.3), 26))
        eq = col([r"\Phi_1=\left(\frac{p}{\rho}+B\rho\right)\sin\phi,\qquad p=-\frac{Id}{2\pi}",
                  r"\Phi_2=\left(C\rho+\frac{D}{\rho}\right)\sin\phi",
                  r"\Phi_3=\frac{E}{\rho}\sin\phi",
                  r"\text{continuity of }\Phi\ \ \text{and of}\ \ \mu\,\partial\Phi/\partial\rho",
                  r"b:\ \ C=\frac{\mu_r-1}{\mu_r+1}\,\frac{D}{b^2},\qquad E=\frac{2\mu_r}{\mu_r+1}\,D",
                  r"a:\ \ 2p=C a^2(1-\mu_r)+D(1+\mu_r)",
                  r"E=p\,\frac{4\mu_r b^2}{(\mu_r+1)^2b^2-(\mu_r-1)^2a^2}"], top=2.8, fs=30, gap=0.26)
        self.nar("The source only contains sine phi, so every region keeps the same angular dependence. In the bore we have the source term plus a regular term from the steel. In the wall both powers of rho are allowed. Outside only the decaying power survives. At each surface the tangential H is continuous, which means the potential is continuous. The normal B is continuous, which means mu times the radial derivative is continuous. The two conditions at b give C and E in terms of D. The two conditions at a then fix D from the source. Putting D into E gives the outside strength.",
                 [FadeIn(h), FadeIn(tube), FadeIn(w1), FadeIn(w2)],
                 [FadeIn(eq[0]), FadeIn(r1), Create(ra), Create(rb), FadeIn(ral)],
                 [FadeIn(eq[1]), FadeIn(r2)],
                 [FadeIn(eq[2]), FadeIn(r3)],
                 FadeIn(eq[3]),
                 still(),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 [FadeIn(eq[6]), Create(box(eq[6]))])

    def sc40d_s(self):
        h = H("The shielding factor, seen and counted")
        c = (-3.8, -0.4)
        lv = [-6, -3.5, -2, -1.2, -0.7, -0.42, -0.26, -0.16, -0.09, 0.09, 0.16, 0.26, 0.42, 0.7, 1.2, 2, 3.5, 6]
        bare = lines(tube_psi(1.0, 0.75, 1.0), lv, c, 1.9, 3.0, 2.9, BC)
        steel = lines(tube_psi(100.0, 0.75, 1.0), lv, c, 1.9, 3.0, 2.9, BC)
        tube = ring_region(c, 1.9 * 0.75, 1.9, GREY_B, 0.35)
        src = VGroup(cur((-3.66, -0.4), True, 0.11), cur((-3.94, -0.4), False, 0.11))
        note = N("drawn for permeability 100, a/b = 0.75", (-3.8, -3.55), GREY_B, 20, 9)
        eq = col([r"\frac{\Phi_{\rm outside}}{\Phi_{\rm bare}}=F=\frac{4\mu_r b^2}{(\mu_r+1)^2b^2-(\mu_r-1)^2a^2}",
                  r"\mu_r=200,\ b=1.25,\ a=0.95\ \text{cm}:",
                  r"F=\frac{4\cdot200\cdot1.5625}{201^2\cdot1.5625-199^2\cdot0.9025}=0.0456",
                  r"\mu_r\gg1,\ t\ll b:\quad F\simeq\frac{2b}{\mu_r t+2b}\approx0.040",
                  r"\mu_r=1:\ \ F=\frac{4b^2}{4b^2}=1\quad\checkmark",
                  ("Takeaway: a thin permeable wall short circuits the flux.", GF)], top=2.75, fs=32, gap=0.45)
        self.nar("Here are the field lines of the bare pair, computed from the potential. Now switch on the steel wall. The lines are drawn into the wall and travel around inside it. Very little escapes. The ratio of outside strengths is the factor F. With the numbers given, b is one point two five and a is zero point nine five centimetres. F comes out near zero point zero four six, a reduction of about twenty two times. A thin wall estimate gives zero point zero four, the same size. As a check, with no steel the factor is exactly one.",
                 [FadeIn(h), Create(bare), FadeIn(src), FadeIn(note)],
                 [FadeIn(tube), ReplacementTransform(bare, steel)],
                 still(),
                 still(),
                 FadeIn(eq[0]),
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), Create(box(eq[2]))],
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), FadeIn(eq[5])])

    # ================================================================ Q41
    def sc41a_s(self):
        self.look(75, -68, at=(-3.8, -0.2))
        h = self.fix(H("A uniformly magnetized cylinder"))
        R, L2 = 0.95, 2.0
        cyl = surf(lambda x, t: (x, R * np.cos(t), R * np.sin(t)), (-L2, L2), (0, TAU), GREY_B, 0.18, (4, 20))
        axis = DashedLine(V(-3.1, 0, 0), V(3.1, 0, 0), color=GREY_B)
        ms = key(VGroup(*[arrow3((x - 0.45, y, z), (x + 0.45, y, z), WHITE, 4, 0.18) for x in (-1.2, 0.1, 1.4) for y, z in ((0, 0.4), (0, -0.4))]))
        ml = self.fix(E(r"\mathbf{M}=M_0\,\hat{\mathbf{z}}", (-3.8, 1.9), 30))
        dims = self.fix(N("length L, radius a", (-3.8, -2.6), GREY_B, 24, 5))
        ends = VGroup(*[surf(lambda r, t, x0=x0: (x0, r * np.cos(t), r * np.sin(t)), (0.001, R), (0, TAU), c_, 0.65, (2, 20)) for x0, c_ in ((L2, REDc), (-L2, BLUEc))])
        pm = VGroup(self.tag("+", (L2 + 0.55, 0, 0.4), REDc, 44), self.tag("-", (-L2 - 0.55, 0, 0.4), BLUEc, 44))

        def ring(x, col_=GLD):
            path = path3([(x, R * 1.02 * np.cos(t), R * 1.02 * np.sin(t)) for t in np.linspace(0, TAU, 37)], col_, 4)
            tips = VGroup(*[head3((x, R * 1.02 * np.cos(t), R * 1.02 * np.sin(t)), (0, -np.sin(t), np.cos(t)), col_, 0.24) for t in (PI, 1.45 * PI)])
            return VGroup(path, tips)
        rings = key(VGroup(*[ring(x) for x in np.linspace(-1.6, 1.6, 6)]))
        st = col([("A permanent magnet: a cylinder of length L and radius a, uniformly magnetized along its axis.", WHITE),
                  (r"Find $\mathbf{H}$ and $\mathbf{B}$ everywhere on the axis, in two different ways.", GLD),
                  ("Way 1: magnetic surface charges.", WHITE),
                  ("Way 2: bound currents.", WHITE),
                  (r"Plot both for $L/a=5$.", WHITE)], top=2.4, gap=0.55)
        self.hud(*st)
        self.nar("Take a permanent magnet shaped as a cylinder, magnetized uniformly along its length. We want both H and B at every point on the axis, inside and outside. We will get them twice. The first way treats the ends as sheets of magnetic charge. The second treats the side as a sheet of bound current. Then we plot both for a length five times the radius.",
                 [FadeIn(h), FadeIn(cyl), Create(axis), FadeIn(ms), FadeIn(ml), FadeIn(dims), FadeIn(st[0])],
                 [FadeIn(st[1])] + self.go(3.0, 70, -90),
                 [still()] + self.go(3.0, 78, -55),
                 [FadeIn(ends), FadeIn(pm), FadeIn(st[2])],
                 [FadeOut(ends), FadeOut(pm), FadeIn(rings), FadeIn(st[3])] + self.go(3.0, 72, -45),
                 [FadeIn(st[4])] + self.go(3.0, 75, -75))

    def sc41b_s(self):
        h = H("Way 1: charges on the two ends give H")
        cyl = Rectangle(width=3.8, height=2.0, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.3).move_to(P2(-3.8, -0.2))
        axis = DashedLine(P2(-6.9, -0.2), P2(-0.7, -0.2), color=GREY_B)
        plus = VGroup(*[q((-1.9, y), 1, 0.13) for y in (0.55, 0.2, -0.6, -0.95)])
        minus = VGroup(*[q((-5.7, y), -1, 0.13) for y in (0.55, 0.2, -0.6, -0.95)])
        hin = VGroup(vec((-2.4, 0.35), (-3.3, 0.35), EC, 5), vec((-5.2, -0.75), (-4.3, -0.75), EC, 5).rotate(PI))
        hout = VGroup(vec((-1.6, -0.2), (-0.8, -0.2), EC, 5), vec((-6.8, -0.2), (-6.0, -0.2), EC, 5))
        eq = col([r"\rho_M=-\nabla\cdot\mathbf{M}=0,\qquad\sigma_M=\mathbf{M}\cdot\hat{\mathbf{n}}=\pm M_0",
                  r"\text{disc:}\ \ H_z=\frac{\sigma_M}{2}\left[\operatorname{sgn}u-\frac{u}{\sqrt{u^2+a^2}}\right]",
                  r"u=z\mp L/2,\qquad c(u)\equiv\frac{u}{\sqrt{u^2+a^2}}",
                  r"\frac{H_z}{M_0}=\frac{c(z+\frac L2)-c(z-\frac L2)}{2}-1\quad(\text{inside})",
                  r"\frac{H_z}{M_0}=\frac{c(z+\frac L2)-c(z-\frac L2)}{2}\quad(\text{outside})"], top=2.65, fs=32, gap=0.38)
        self.nar("In a region with no free current, H comes from a potential whose source is minus the divergence of M. The magnetization is uniform, so there is no volume charge. It ends abruptly on the two faces, giving positive charge on one and negative on the other. Each face is a uniformly charged disc, and the field of a disc on its axis is familiar. Here u is the distance along the axis from the disc. Add the two discs. Inside, the two sign terms add to minus two, so H is negative and points backwards. Outside they cancel, leaving only the difference of the two c functions.",
                 [FadeIn(h), FadeIn(cyl), FadeIn(axis), FadeIn(eq[0])],
                 still(),
                 [FadeIn(plus), FadeIn(minus)],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3]), Create(hin)],
                 [FadeIn(eq[4]), Create(hout)])

    def sc41c_s(self):
        h = H("Way 2: a current sheet on the side gives B")
        cyl = Rectangle(width=3.8, height=2.0, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.3).move_to(P2(-3.8, -0.2))
        axis = DashedLine(P2(-6.9, -0.2), P2(-0.7, -0.2), color=GREY_B)
        top = VGroup(*[cur((x, 0.8), True, 0.14) for x in np.linspace(-5.5, -2.1, 8)])
        bot = VGroup(*[cur((x, -1.2), False, 0.14) for x in np.linspace(-5.5, -2.1, 8)])
        sl = Rectangle(width=0.35, height=2.0, color=GLD, stroke_width=4).move_to(P2(-4.3, -0.2))
        zp = dot((-2.9, -0.2), EC, 0.1)
        eq = col([r"\mathbf{J}_M=\nabla\times\mathbf{M}=0,\quad\mathbf{K}_M=\mathbf{M}\times\hat{\mathbf{n}}=M_0\,\hat{\boldsymbol\phi}",
                  r"dB_z=\frac{\mu_0M_0a^2\,dz'}{2\,[(z-z')^2+a^2]^{3/2}}",
                  r"\frac{B_z}{\mu_0M_0}=\frac12\left[c\!\left(z+\tfrac L2\right)-c\!\left(z-\tfrac L2\right)\right]",
                  r"\mathbf{B}=\mu_0(\mathbf{H}+\mathbf{M})",
                  ("Same answer as way 1, inside and outside.", GF)], top=2.65, fs=32, gap=0.4)
        om, bub = self.narrator("surprised", "A magnet is a solenoid?", size=0.4)
        self.nar("For B we replace the magnet by its bound currents. The curl of a uniform magnetization vanishes inside. On the curved side, M cross the normal gives a current running around the axis. So the magnet is exactly a short solenoid. Slice it into rings and use the on axis field of each ring. Integrating over the length gives the same difference of c functions, with one formula everywhere. The relation B equals mu zero times H plus M now confirms way one, including the minus one inside.",
                 [FadeIn(h), FadeIn(cyl), FadeIn(axis)],
                 FadeIn(eq[0]),
                 [FadeIn(top), FadeIn(bot), FadeIn(om), FadeIn(bub)],
                 [FadeOut(om), FadeOut(bub), Create(sl), FadeIn(zp), FadeIn(eq[1])],
                 [sl.animate.shift(RIGHT * 1.0), FadeIn(eq[2])],
                 [FadeIn(eq[3]), FadeOut(sl)],
                 FadeIn(eq[4]))

    def sc41d_s(self):
        h = H("The plot for L/a = 5")
        c = P2(-3.9, -0.4)
        s = 0.62
        body = Rectangle(width=5 * s, height=2 * s, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.4).move_to(c)
        psi = sol_psi()
        fl = lines(psi, [0.06, 0.17, 0.3, 0.42, 0.52, 0.66], (c[0], c[1]), s, 3.0, 2.9, BC, 2.5, 200)
        ax = Ax((0.6, -1.3), 5.8, 3.5, -5, 5, -0.6, 1.1)
        fr = ax.frame()
        cf = lambda u: u / np.sqrt(u * u + 1)
        Bf = lambda z: 0.5 * (cf(z + 2.5) - cf(z - 2.5))
        Bc = ax.curve(Bf, BC)
        Hc = VGroup(DashedVMobject(ax.curve(Bf, EC, -5, -2.5, w=4), num_dashes=12), ax.curve(lambda z: Bf(z) - 1, EC, -2.5, 2.5), DashedVMobject(ax.curve(Bf, EC, 2.5, 5, w=4), num_dashes=12))
        v = VGroup(ax.vline(-2.5), ax.vline(2.5))
        lb = ax.lab(r"B_z/\mu_0M_0", 0, 0.93, BC, 26, UP * 0.3)
        lh = ax.lab(r"H_z/M_0", 0, -0.07, EC, 26, DOWN * 0.55)
        zl = ax.lab(r"z/a", 5, 0, GREY_B, 24, DOWN * 0.3 + LEFT * 0.1)
        vals = col([r"z=0:\ \ B=0.928,\ \ H=-0.072",
                    r"z=L/2:\ \ B=0.490,\ \ H=-0.510\,|\,+0.490"], x=3.5, top=-2.0, fs=30, gap=0.25)
        chk = N("B is continuous. H jumps by M at the end faces.", (0.0, -3.45), GF, 22, 13)
        self.nar("These field lines of B were computed from the bound current of the real shape. They close on themselves, leaving one end and returning to the other. Now plot the two formulas along the axis. The induction B is smooth everywhere and large inside. H is different: inside it points against the magnetization. At the centre B is nearly the full value and H is small. At each end H jumps by exactly M zero, while B passes through about one half. So B is continuous, and H carries the jump from the magnetic charge.",
                 [FadeIn(h), FadeIn(body)],
                 cont(Create(fl), 4.0),
                 [Create(fr), FadeIn(zl), Create(v)],
                 [Create(Bc), FadeIn(lb)],
                 [Create(Hc), FadeIn(lh)],
                 FadeIn(vals[0]),
                 FadeIn(vals[1]),
                 FadeIn(chk))

    # ================================================================ Q42
    def sc42a_s(self):
        h = H("A current above a permeable half space")
        slab = Rectangle(width=6.0, height=2.6, color=GREY_B, stroke_width=0).set_fill(GREY_D, 0.55).move_to(P2(-3.8, -2.0))
        surf = Line(P2(-6.8, -0.7), P2(-0.8, -0.7), color=WHITE, stroke_width=3)
        lp = VGroup(ell((-3.8, 0.9), 1.4, 0.5), arr(P2(-3.85, 0.4), P2(-3.2, 0.42), RHO, 4, 0.16))
        lab = VGroup(E(r"\mathbf{J},\ \mu_r=1", (-5.4, 2.1), 30), E(r"\mu_r", (-5.8, -2.4), 34))
        st = col([("Currents in the upper half space sit above a block of permeable material.", WHITE),
                  ("Show that above, the material acts like an image current:", GLD),
                  r"\mathbf{J}^*=\frac{\mu_r-1}{\mu_r+1}\,(J_x,\,J_y,\,-J_z)(x,y,-z)",
                  ("Show that below, the field is that of this current in vacuum:", GLD),
                  r"\frac{2\mu_r}{\mu_r+1}\,\mathbf{J}"], top=2.6, fs=34, gap=0.45)
        self.nar("Some current distribution sits above a large block of permeable material, filling the lower half space. The claim is that the whole effect of the block can be copied by currents in empty space. Above the surface, we add an image current below it, reflected and scaled. Its component normal to the surface also changes sign. Below the surface, we see the original current, scaled by a different factor. We must prove both statements.",
                 [FadeIn(h), FadeIn(slab), Create(surf), FadeIn(st[0]), FadeIn(lab)],
                 Create(lp),
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(st[4])],
                 still())

    def sc42b_s(self):
        h = H("Key idea: the mirror image of a whole field")
        surf = Line(P2(-6.8, -0.4), P2(-0.8, -0.4), color=WHITE, stroke_width=3)
        up = VGroup(ell((-3.8, 1.1), 1.2, 0.42), arr(P2(-3.85, 0.68), P2(-3.2, 0.7), RHO, 4, 0.16))
        dn = VGroup(ell((-3.8, -1.9), 1.2, 0.42), arr(P2(-3.85, -1.48), P2(-3.2, -1.5), RHO, 4, 0.16))
        lu = E(r"\mathbf{J}", (-5.6, 1.1), 32, 2, RHO)
        ld = E(r"\mathbf{J}_m", (-5.6, -1.9), 32, 2, RHO)
        P = (-2.0, -0.4)
        b1 = vec(P, (-1.45, 0.25), BC, 5)
        b2 = vec(P, (-2.55, 0.25), GF, 5)
        eq = col([r"\mathbf{J}_m(\mathbf{x})=R\,\mathbf{J}(R\mathbf{x}),\qquad R=\mathrm{diag}(1,1,-1)",
                  r"\mathbf{B}_m(\mathbf{x})=-R\,\mathbf{B}_J(R\mathbf{x})",
                  r"z=0:\quad B_{m,z}=+B_{J,z}",
                  r"z=0:\quad B_{m,x}=-B_{J,x},\quad B_{m,y}=-B_{J,y}",
                  ("B is an axial vector, so it picks up an extra minus sign in a mirror.", WHITE)], top=2.6, fs=34, gap=0.5)
        self.nar("Let B J be the field the given current would make in empty space. Now reflect the current in the surface to get the mirror current. Because B is built from a cross product, the mirrored field gets an extra minus sign. So on the surface itself, the mirror field has the same normal component. Its tangential components are exactly reversed. These two facts are all we need.",
                 [FadeIn(h), Create(surf), Create(up), FadeIn(lu)],
                 [Create(dn), FadeIn(ld), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), Create(b1)],
                 [FadeIn(eq[3]), Create(b2)],
                 FadeIn(eq[4]))

    def sc42c_s(self):
        h = H("Impose the two boundary conditions")
        surf = Line(P2(-6.8, -0.4), P2(-0.8, -0.4), color=WHITE, stroke_width=3)
        slab = Rectangle(width=6.0, height=2.8, stroke_width=0).set_fill(GREY_D, 0.55).move_to(P2(-3.8, -1.8))
        a = VGroup(E(r"z>0:\ \ \mathbf{B}_1=\mathbf{B}_J+k\,\mathbf{B}_m", (-3.8, 1.3), 34),
                   E(r"z<0:\ \ \mathbf{B}_2=s\,\mathbf{B}_J", (-3.8, -1.6), 34))
        eq = col([r"B_z\ \text{continuous:}\quad 1+k=s",
                  r"H_t\ \text{continuous:}\quad 1-k=\frac{s}{\mu_r}",
                  r"\text{add:}\ \ 2=s\,\frac{\mu_r+1}{\mu_r}",
                  r"s=\frac{2\mu_r}{\mu_r+1},\qquad k=\frac{\mu_r-1}{\mu_r+1}",
                  r"\mathbf{J}^*=k\,\mathbf{J}_m",
                  ("Each half obeys its own field equations, so uniqueness makes this the answer.", GF)], top=2.6, fs=34, gap=0.42)
        self.nar("Guess that above the surface the field is the original plus k times the mirror field. Guess that below it is s times the original field. The normal component of B must be continuous, which gives one plus k equals s. The tangential H is B divided by the permeability, which gives one minus k equals s over mu r. Adding the two equations gives s, and then k. Those are exactly the factors claimed. The added currents lie outside the half where we use them, so both halves obey the correct equations.",
                 [FadeIn(h), FadeIn(slab), Create(surf), FadeIn(a[0])],
                 FadeIn(a[1]),
                 FadeIn(eq[0]),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 [FadeIn(eq[4]), FadeIn(eq[5])])

    def sc42d_s(self):
        h = H("Watch it: a straight wire above the block")
        c = (-2.8, -0.8)
        lv = [-1.6, -1.2, -0.85, -0.55, -0.28, -0.02, 0.25, 0.55, 0.9, 1.35]
        sc = 1.25
        slab = Rectangle(width=8.0, height=2.9, stroke_width=0).set_fill(GREY_D, 0.45).move_to(P2(-2.8, -2.25))
        surf = Line(P2(-6.8, -0.8), P2(1.2, -0.8), color=WHITE, stroke_width=3)
        wire = cur((c[0], c[1] + sc), True, 0.18)
        mu = ValueTracker(0.0)

        def field():
            return lines(slab_A(10 ** mu.get_value()), lv, c, sc, 4.0, 2.9, BC, 2.5, 150)

        fl = always_redraw(field)
        eq = col([r"\mu_r=1:\ \ k=0,\ s=1", r"\mu_r\to\infty:\ \ k=1,\ s=2",
                  r"\mu_r\to0:\ \ k=-1"], x=4.2, top=2.4, w=4.6, fs=32, gap=0.5)
        nt = col([("Lines meet iron at right angles.", WHITE), ("A superconductor expels them.", WHITE),
                  ("Takeaway: mirror the source.", GF)], x=4.2, top=-0.3, w=4.6, gap=0.45)
        self.nar("As a picture, take a straight wire above the block. With permeability one there is no image, and the lines are circles. Now raise the permeability. The image current flows the same way as the wire, so the lines are pulled into the block. For very large permeability they meet the surface at right angles. In the opposite limit of zero permeability, k is minus one, and the block expels the field. So the image method turns a boundary problem into a problem in free space.",
                 [FadeIn(h), FadeIn(slab), Create(surf), FadeIn(wire)],
                 [Create(fl), FadeIn(eq[0])],
                 still(),
                 cont(Glide(mu, 0.7), 4.0),
                 [cont(Glide(mu, 2.3), 3.0), FadeIn(eq[1]), FadeIn(nt[0])],
                 [cont(Glide(mu, -2.3), 4.0), FadeIn(eq[2]), FadeIn(nt[1])],
                 FadeIn(nt[2]))

    # ================================================================ Q43
    def sc43a_s(self):
        h = H("A hollow cylinder across a uniform field")
        c = (-3.8, -0.4)
        tube = ring_region(c, 1.0, 1.6)
        fld = VGroup(*[vec((-6.9, y), (-6.0, y), BC, 4) for y in (-2.2, -0.4, 1.4)])
        bl = E(r"\mathbf{B}_0", (-6.4, 1.9), 32)
        lab = VGroup(E(r"a", (-3.45, -0.15), 26), E(r"b", (-4.35, -1.65), 26), vec(c, (-2.93, 0.1), WHITE, 3, 0.12), vec(c, (-4.6, -1.79), WHITE, 3, 0.12), E(r"\mu_r", (-3.8, 1.0), 30))
        st = col([("A long hollow cylinder of permeable material lies with its axis across a uniform field.", WHITE),
                  (r"Find $\mathbf{B}$ everywhere.", GLD),
                  (r"Sketch $\log(B_{\rm axis}/B_0)$ against $\log\mu_r$ for $a^2/b^2=0.5$ and $0.1$.", GLD),
                  ("Give the thin wall, large permeability form.", GLD)], top=2.4, gap=0.65)
        self.nar("A long steel pipe is placed across a uniform magnetic field, and we ask how well its bore is shielded. We need the field in all three regions. Then we sketch the field on the axis against the permeability, on logarithmic scales, for two wall thicknesses. Finally we want the simple form for a thin wall of large permeability.",
                 [FadeIn(h), FadeIn(tube), FadeIn(lab), Create(fld), FadeIn(bl), FadeIn(st[0])],
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc43b_s(self):
        h = H("Scalar potential in three regions")
        c = (-3.8, -0.4)
        tube = ring_region(c, 1.2, 1.9)
        r1 = E(r"\Phi_1", (-3.8, -0.4), 30)
        r2 = E(r"\Phi_2", (-3.8, 1.15), 30)
        r3 = E(r"\Phi_3", (-3.8, 2.3), 30)
        eq = col([r"\Phi_1=A\,\rho\cos\phi",
                  r"\Phi_2=\left(C\rho+\frac{D}{\rho}\right)\cos\phi",
                  r"\Phi_3=\left(-H_0\rho+\frac{E}{\rho}\right)\cos\phi",
                  r"D=\frac{\mu_r-1}{\mu_r+1}\,C a^2,\qquad A=\frac{2\mu_r}{\mu_r+1}\,C",
                  r"\Delta=(\mu_r+1)^2b^2-(\mu_r-1)^2a^2",
                  r"C=-\frac{2H_0b^2(\mu_r+1)}{\Delta},\quad A=-\frac{4\mu_r b^2H_0}{\Delta}",
                  r"E=H_0b^2\,\frac{(\mu_r^2-1)(b^2-a^2)}{\Delta}"], top=2.8, fs=30, gap=0.24)
        self.nar("There are no free currents, so H is the gradient of a potential with cosine phi dependence. Inside the bore only the regular term is allowed. In the wall we keep both powers. Outside there is the applied field plus a decaying term. Matching the potential and mu times its radial derivative at the inner surface relates A, C and D. The outer surface conditions then involve one combination, which we call delta. Solving gives C and A. The last condition gives the outside coefficient E.",
                 [FadeIn(h), FadeIn(tube)],
                 [FadeIn(eq[0]), FadeIn(r1)],
                 [FadeIn(eq[1]), FadeIn(r2)],
                 [FadeIn(eq[2]), FadeIn(r3)],
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 FadeIn(eq[6]))

    def sc43c_s(self):
        h = H("B everywhere, and the field lines")
        c = (-3.8, -0.4)
        a, b, s = 0.707, 1.0, 1.7
        tube = ring_region(c, s * a, s * b, GREY_B, 0.35)
        lv = [v for v in np.linspace(-1.65, 1.65, 16)]
        mu = ValueTracker(0.0)

        def field():
            return lines(cyl_psi(10 ** mu.get_value(), a, b), lv, c, s, 3.1, 2.8, BC, 2.5, 140)

        fl = always_redraw(field)
        note = N("computed for a²/b² = 0.5", (-3.8, -3.55), GREY_B, 22, 5)
        eq = col([r"\mathbf{B}_{\rm bore}=\mathbf{B}_0\,\frac{4\mu_r b^2}{\Delta}\quad(\text{uniform})",
                  r"B_\rho^{\rm wall}=B_0\,\frac{2\mu_r b^2}{\Delta}\left[\mu_r+1-(\mu_r-1)\frac{a^2}{\rho^2}\right]\cos\phi",
                  r"B_\phi^{\rm wall}=-B_0\,\frac{2\mu_r b^2}{\Delta}\left[\mu_r+1+(\mu_r-1)\frac{a^2}{\rho^2}\right]\sin\phi",
                  r"B_\rho^{\rm out}=B_0\left(1+\kappa\frac{b^2}{\rho^2}\right)\cos\phi",
                  r"B_\phi^{\rm out}=-B_0\left(1-\kappa\frac{b^2}{\rho^2}\right)\sin\phi",
                  r"\kappa=\frac{(\mu_r^2-1)(b^2-a^2)}{\Delta}"], top=2.75, fs=30, gap=0.3)
        self.nar("Differentiating the potential gives the field. In the bore it is uniform and parallel to the applied field. In the wall there is a radial and an angular part. Outside we have the applied field plus a two dimensional dipole of strength kappa. Watch the lines as the permeability rises from one. The wall collects the flux and carries it around the bore. At large permeability the bore is almost empty.",
                 [FadeIn(h), FadeIn(tube), Create(fl), FadeIn(note)],
                 FadeIn(eq[0]),
                 [FadeIn(eq[1]), FadeIn(eq[2])],
                 [FadeIn(eq[3]), FadeIn(eq[4]), FadeIn(eq[5])],
                 cont(Glide(mu, 0.8), 4.0),
                 cont(Glide(mu, 2.0), 4.0),
                 still())

    def sc43d_s(self):
        h = H("The shielding curves")
        ax = Ax((-6.2, -2.5), 5.8, 4.6, 0, 4, -4, 0)
        fr = VGroup(arr(ax.P(0, -4), ax.P(4, -4) + RIGHT * 0.2, GREY_B, 2.5, 0.13), arr(ax.P(0, -4), ax.P(0, 0) + UP * 0.3, GREY_B, 2.5, 0.13))
        ticks = VGroup(*[E(str(i), (0, 0), 22, 1, GREY_B).move_to(ax.P(i, -4) + DOWN * 0.28) for i in range(5)],
                       *[E(str(j), (0, 0), 22, 1, GREY_B).move_to(ax.P(0, j) + LEFT * 0.35) for j in range(-4, 1)])

        def f(r2):
            return lambda x: np.log10(4 * 10 ** x / ((10 ** x + 1) ** 2 - (10 ** x - 1) ** 2 * r2))
        c1 = ax.curve(f(0.5), EC)
        c2 = ax.curve(f(0.1), GLD)
        l1 = ax.lab(r"a^2/b^2=0.5", 2.0, f(0.5)(2.0), EC, 26, LEFT * 1.25 + DOWN * 0.35)
        l2 = ax.lab(r"a^2/b^2=0.1", 2.6, f(0.1)(2.6), GLD, 26, RIGHT * 0.8 + UP * 0.35)
        xl = E(r"\log_{10}\mu_r", (-1.0, -3.4), 26)
        yl = E(r"\log_{10}(B_{\rm axis}/B_0)", (-4.4, 2.75), 26)
        eq = col([r"\mu_r=1:\ \ \frac{B}{B_0}=1\quad(\log=0)",
                  r"\mu_r\gg1:\ \ \frac{B}{B_0}\simeq\frac{4b^2}{\mu_r(b^2-a^2)}",
                  r"\frac{8}{\mu_r}\ (0.5),\qquad\frac{4.4}{\mu_r}\ (0.1)",
                  r"b=a+t,\ t\ll b:\ \ \frac{B}{B_0}\simeq\frac{2b}{\mu_r t+2b}",
                  r"a\to0:\ \ \frac{B}{B_0}=\frac{2}{\mu_r+1}\cdot\frac{2\mu_r}{\mu_r+1}\ \ \checkmark",
                  ("Takeaway: thick walls and high permeability shield best.", GF)], top=2.7, fs=30, gap=0.32)
        self.nar("Now plot the logarithm of the bore field against the logarithm of the permeability. Both curves start at zero, because a pipe with permeability one does nothing. Here is the wall with radius ratio squared one half. The thicker wall, ratio squared one tenth, lies lower. At large permeability both become straight lines of slope minus one. The thin wall form is two b over mu r t plus two b. As a check, a tiny bore in a solid rod reads the H of the rod, two over mu plus one, times two mu over mu plus one.",
                 [FadeIn(h), Create(fr), FadeIn(ticks), FadeIn(xl), FadeIn(yl)],
                 FadeIn(eq[0]),
                 [Create(c1), FadeIn(l1)],
                 [Create(c2), FadeIn(l2)],
                 [FadeIn(eq[1]), FadeIn(eq[2])],
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 [FadeIn(eq[4]), FadeIn(eq[5])])

    # ================================================================ Q44
    def sc44a_s(self):
        h = H("A superconductor keeps the field out")
        sp = disc((-3.8, -0.4), 1.3, BC, 0.5)
        fld = VGroup(*[vec((x, -3.0), (x, -2.3), BC, 4) for x in (-6.2, -5.0, -3.8, -2.6, -1.4)])
        bl = E(r"\mathbf{B}_0", (-5.9, -1.7), 32)
        inside = E(r"\mathbf{B}=0", (-3.8, -0.4), 32)
        st = col([("(a) Show the current is only on the surface. Find the field and current for a sphere in a uniform field.", WHITE),
                  ("(b) Cut it by a plane normal to the field. Force on each half?", WHITE),
                  ("(c) A small magnet floats above a flat superconductor. How high?", WHITE),
                  ("(d) If free to rotate, how does it sit, and at what height?", WHITE)], top=2.5, gap=0.6)
        self.nar("A superconductor has no magnetic field inside it, and this one rule drives all four parts. First we show the current lives on the surface, and solve the sphere. Second, we find the force on each half of a cut sphere. Third, we levitate a small magnet over a flat superconductor. Fourth, we let the magnet turn and ask which way it settles.",
                 [FadeIn(h), FadeIn(sp), FadeIn(inside), Create(fld), FadeIn(bl), FadeIn(st[0])],
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]),
                 still())

    def sc44b_s(self):
        self.look(76, -80, at=(-3.8, -0.1))
        h = self.fix(H("(a) The sphere: field and surface current"))
        s = 1.2

        def psi(x, z):
            x, z = x / s, z / s
            r = np.hypot(x, z)
            return np.where(r > 1.0, (r * r - 1.0 / r) * x * x / (r * r), np.nan)
        lv = [0.04, 0.2, 0.55, 1.1, 1.9]
        fl = curves3(psi, lv, (-2.7, 2.7), (-2.6, 2.6), [meridian(0.0)], BC, 2.5, n=220)
        sp = surf(lambda t, p: (s * np.sin(t) * np.cos(p), s * np.sin(t) * np.sin(p), s * np.cos(t)),
                  (0.001, PI - 0.001), (0, TAU), BC, 0.22, (10, 18))
        ks = VGroup()
        for t in (0.6, 1.05, PI / 2, PI - 1.05, PI - 0.6):
            rr, z = 1.03 * s * np.sin(t), 1.03 * s * np.cos(t)
            ks.add(circle3(rr, z, RHO, 2 + 5 * np.sin(t)), heads3(rr, z, RHO, 3, -1, 0.14 + 0.14 * np.sin(t), -1.2))
        key(ks)
        b0 = VGroup(*[arrow3((x, 0, -2.8), (x, 0, -2.15), BC, 4, 0.18) for x in (-1.6, 0.0, 1.6)])
        bl = self.tag(r"\mathbf{B}_0", (2.4, 0, -2.5), BC, 32)
        inside = self.tag(r"\mathbf{B}=0", (0, 0, 0), WHITE, 32)
        eq = col([r"\mathbf{B}=0\ \Rightarrow\ \mathbf{J}=\nabla\times\mathbf{B}/\mu_0=0\ \text{inside}",
                  r"\text{outside: }\mathbf{B}_0+\text{dipole }\mathbf{m}",
                  r"B_r(a)=0\ \Rightarrow\ \mathbf{m}=-\frac{2\pi a^3}{\mu_0}\,\mathbf{B}_0",
                  r"B_r=B_0\cos\theta\left(1-\frac{a^3}{r^3}\right)",
                  r"B_\theta=-B_0\sin\theta\left(1+\frac{a^3}{2r^3}\right)",
                  r"\mathbf{K}=\frac{\hat{\mathbf{r}}\times\mathbf{B}}{\mu_0}=-\frac{3B_0}{2\mu_0}\sin\theta\,\hat{\boldsymbol\phi}"], top=2.75, fs=32, gap=0.32)
        bx = box(eq[5])
        self.hud(*eq, bx)
        om, bub = self.narrator("curious", "No current inside?", size=0.4)
        self.nar("Inside, B vanishes, so its curl vanishes, and Ampere's law says there is no current in the bulk. Any current must therefore flow on the surface. Outside, we try the applied field plus a point dipole at the centre. The normal component of B is continuous, so it must vanish on the surface. That fixes the dipole, which points against the applied field. Here are the two field components. The lines slide around the sphere without entering. The jump of the tangential field gives the surface current, strongest at the equator.",
                 [FadeIn(h), FadeIn(sp), FadeIn(inside), FadeIn(eq[0]), FadeIn(om), FadeIn(bub)],
                 om.to_pose("neutral"),
                 [FadeOut(om), FadeOut(bub), FadeIn(b0), FadeIn(bl), FadeIn(eq[1])],
                 [still()] + self.go(3.0, 82, -90),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), FadeIn(eq[4])],
                 [FadeOut(inside), cont(Create(fl), 4.0)] + self.go(4.0, 85, -80),
                 [FadeIn(ks), FadeIn(eq[5]), Create(bx)] + self.go(3.0, 70, -75))

    def sc44c_s(self):
        h = H("(b) Force on each half")
        c = P2(-3.8, -0.4)
        R = 1.5
        top = Sector(radius=R, start_angle=0, angle=PI, color=BC).set_fill(BC, 0.35).set_stroke(GREY_B, 2).shift(c)
        bot = Sector(radius=R, start_angle=PI, angle=PI, color=BC).set_fill(BC, 0.35).set_stroke(GREY_B, 2).shift(c)
        cut = DashedLine(c + LEFT * 2.2, c + RIGHT * 2.2, color=GLD)
        pr = VGroup()
        for t in np.linspace(0, TAU, 24, endpoint=False):
            L = 0.85 * np.sin(t) ** 2
            u = np.array([np.sin(t), np.cos(t), 0.0])
            if L > 0.15:
                pr.add(arr(c + (R + 0.1 + L) * u, c + (R + 0.1) * u, GLD, 4, 0.15))
        f1 = vec((-3.8, 0.75), (-3.8, -0.15), WHITE, 8, 0.25)
        f2 = vec((-3.8, -1.55), (-3.8, -0.65), WHITE, 8, 0.25)
        eq = col([r"\mathbf{f}=\mathbf{K}\times\mathbf{B}_{\rm avg},\qquad\mathbf{B}_{\rm avg}=\tfrac12 B_\theta\,\hat{\boldsymbol\theta}",
                  r"\mathbf{f}=-\frac{B_\theta^2}{2\mu_0}\,\hat{\mathbf{r}}=-\frac{9B_0^2}{8\mu_0}\sin^2\theta\,\hat{\mathbf{r}}",
                  r"F_z=-\frac{9B_0^2}{8\mu_0}\,2\pi a^2\int_0^{\pi/2}\sin^3\theta\cos\theta\,d\theta",
                  r"F_z^{\rm north}=-\frac{9\pi a^2B_0^2}{16\mu_0},\quad F_z^{\rm south}=+\frac{9\pi a^2B_0^2}{16\mu_0}",
                  ("The halves are pressed together. No glue is needed.", GF),
                  ("The current circles the axis, so the cut never interrupts it.", WHITE)], top=2.75, fs=30, gap=0.36)
        self.nar("The force on a current sheet uses the average of the fields on its two sides. Inside the field is zero, so the average is half the outside value. The result is a pure inward pressure, B squared over two mu zero. It is strongest at the equator and vanishes at the poles. By symmetry only the component along the field survives on each half. The integral gives nine pi a squared B zero squared over sixteen mu zero. The force on the top half points down, and on the bottom half up. So the field squeezes the halves together. This is the opposite of a conducting sphere in an electric field, which is pulled apart.",
                 [FadeIn(h), FadeIn(top), FadeIn(bot), Create(cut), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 LaggedStart(*[GrowArrow(m) if isinstance(m, Arrow) else FadeIn(m) for m in pr]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 [Create(f1), Create(f2)],
                 FadeIn(eq[4]),
                 FadeIn(eq[5]))

    def sc44d_s(self):
        self.look(76, -78, at=(-3.8, -0.65))
        h = self.fix(H("(c) The floating magnet"))
        slab = surf(lambda r, t: (r * np.cos(t), r * np.sin(t), 0.0), (0.001, 2.7), (0, TAU), GREY_B, 0.3, (2, 28))
        y = ValueTracker(2.2)
        mag = always_redraw(lambda: arrow3((0, 0, y.get_value() - 0.4), (0, 0, y.get_value() + 0.4), REDc, 9, 0.28))
        img = always_redraw(lambda: arrow3((0, 0, -y.get_value() + 0.4), (0, 0, -y.get_value() - 0.4), GREY_B, 7, 0.28))
        mag.important = True
        fu = arrow3((0.75, 0, 1.5), (0.75, 0, 2.6), GF, 6, 0.24)
        fd = arrow3((-0.75, 0, 2.6), (-0.75, 0, 1.5), GLD, 6, 0.24)
        lab = VGroup(self.tag(r"F_{\rm mag}", (1.55, 0, 2.2), GF), self.tag(r"Mg", (-1.35, 0, 2.2), GLD))
        ml = self.tag(r"\text{image}\ -\mathbf{m}", (1.5, 0, -1.9), GREY_B)
        hl = self.tag(r"h", (-2.35, 0, 0.9))
        hh = VGroup(arrow3((-2.0, 0, 0.75), (-2.0, 0, 1.5), GREY_B, 3, 0.18), arrow3((-2.0, 0, 0.75), (-2.0, 0, 0.0), GREY_B, 3, 0.18))
        hv = 1.5

        def shape(r):
            return r / (r * r + hv * hv) ** 2.5
        br = VGroup(*[arrow3((r * np.cos(t), r * np.sin(t), 0.03), ((r - 11 * shape(r)) * np.cos(t), (r - 11 * shape(r)) * np.sin(t), 0.03), BC, 4, 0.16)
                      for r in (1.0, 1.8, 2.5) for t in np.linspace(0, TAU, 8, endpoint=False)])
        kc = VGroup(*[VGroup(circle3(r, 0.04, RHO, 1.5 + 90 * shape(r)), heads3(r, 0.04, RHO, 3, -1, 0.2)) for r in (0.45, 1.0, 1.7, 2.4)])
        hump = surf(lambda r, t: (r * np.cos(t), r * np.sin(t), 18 * shape(r)), (0.001, 2.7), (0, TAU), RHO, 0.28, (10, 22))
        cap = N("height of the sheet: size of K (scaled)", (-3.8, -3.55), GREY_B, 20, 7)
        eq = col([r"B_z=0\ \text{on the surface}\ \Rightarrow\ \text{image }-\mathbf{m}\ \text{at depth }h",
                  r"F=\frac{3\mu_0m^2}{2\pi(2h)^4}=\frac{3\mu_0m^2}{32\pi h^4}\quad(\text{repulsion})",
                  r"F=Mg\ \Rightarrow\ h=\left(\frac{3\mu_0m^2}{32\pi Mg}\right)^{1/4}",
                  r"B_\rho(\rho,0^+)=-\frac{3\mu_0mh\rho}{2\pi(\rho^2+h^2)^{5/2}}",
                  r"\mathbf{K}=\frac{\hat{\mathbf{z}}\times\mathbf{B}}{\mu_0}=-\frac{3mh\rho}{2\pi(\rho^2+h^2)^{5/2}}\,\hat{\boldsymbol\phi}"], top=2.75, fs=32, gap=0.38)
        bx = box(eq[2])
        self.hud(*eq, bx, cap)
        om, bub = self.narrator("surprised", "What holds it up?", DL, RIGHT, 0.4)
        self.nar("For a flat superconductor the normal field must vanish on the surface. A vertical magnet is cancelled by an image of reversed moment at the same depth. The two dipoles are opposed, so they repel, with a force falling as the inverse fourth power of the separation. The magnet drops until this push equals its weight. That fixes the height, the fourth root shown. The surface carries only the tangential field, which is twice that of the magnet alone. The surface current then circles the point below the magnet, against the sense of the magnet.",
                 [FadeIn(h), FadeIn(slab), FadeIn(mag), FadeIn(eq[0])],
                 [FadeIn(img), FadeIn(ml), FadeIn(om), FadeIn(bub)],
                 [FadeOut(om), FadeOut(bub), FadeIn(eq[1]), FadeIn(fu), FadeIn(fd), FadeIn(lab)],
                 [FadeOut(fu), FadeOut(fd), FadeOut(lab), FadeOut(ml), cont(Glide(y, hv), 3.0), FadeIn(hh), FadeIn(hl)],
                 [FadeIn(eq[2]), Create(bx)],
                 [FadeOut(hh), FadeOut(hl), FadeIn(br), FadeIn(eq[3])] + self.go(4.0, 45, -90),
                 [FadeOut(br), FadeIn(kc), FadeIn(hump), FadeIn(cap), FadeIn(eq[4])] + self.go(4.0, 81, -60))

    def sc44e_s(self):
        h = H("(d) Let the magnet turn")
        surf = Line(P2(-6.8, -0.9), P2(-0.8, -0.9), color=WHITE, stroke_width=4)
        th = ValueTracker(0.0)
        c1 = P2(-3.8, 0.9)
        c2 = P2(-3.8, -2.7)

        def m1():
            t = th.get_value()
            u = np.array([np.sin(t), np.cos(t), 0.0])
            return arr(c1 - 0.7 * u, c1 + 0.7 * u, REDc, 9, 0.25)

        def m2():
            t = th.get_value()
            u = np.array([np.sin(t), -np.cos(t), 0.0])
            return DashedVMobject(arr(c2 - 0.7 * u, c2 + 0.7 * u, GREY_B, 7, 0.25))

        a1, a2 = always_redraw(m1), always_redraw(m2)
        ax = Ax((-6.3, 1.9), 2.6, 0.9, 0, PI, 0, 2.3)
        tl = E(r"U(\theta)\ \text{at fixed}\ h", (-2.0, 2.45), 24, 2.6)
        uc = ax.curve(lambda t: 1 + np.cos(t) ** 2, GF)
        fr = ax.frame()
        md = always_redraw(lambda: Dot(ax.P(th.get_value(), 1 + np.cos(th.get_value()) ** 2), radius=0.09, color=GLD))
        eq = col([r"\mathbf{m}'=(m_x,\,m_y,\,-m_z)",
                  r"U=\tfrac12\,U_{\rm dipoles}=\frac{\mu_0m^2}{64\pi h^3}\,(1+\cos^2\theta)",
                  r"U_{\rm min}\ \text{at}\ \theta=90^\circ:\ \text{horizontal}",
                  r"F=-\frac{\partial U}{\partial h}=\frac{3\mu_0m^2}{64\pi h^4}",
                  r"h'=\left(\frac{3\mu_0m^2}{64\pi Mg}\right)^{1/4}=2^{-1/4}h\approx0.84\,h",
                  ("Takeaway: the energy with an induced image carries a factor one half.", GF)], top=2.75, fs=32, gap=0.38)
        self.nar("For a tilted magnet the image keeps the horizontal parts and reverses the vertical part. The image is induced, so the true energy is half that of two permanent dipoles. The result depends on the tilt through one plus cosine squared. The minimum is at ninety degrees, so the magnet lies down. Differentiating with respect to height gives half the earlier force. The new height is smaller by the fourth root of two. At zero tilt the energy gives back the force on the upright floating magnet, which checks the factor one half.",
                 [FadeIn(h), Create(surf), FadeIn(a1), FadeIn(a2), FadeIn(N("image below the surface", (-5.2, -1.3), GREY_B, 20, 4)), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [Create(fr), Create(uc), FadeIn(md), FadeIn(tl)],
                 [cont(Glide(th, PI / 2), 4.0), FadeIn(eq[2])],
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), Create(box(eq[4]))],
                 FadeIn(eq[5]))

    # ================================================================ Q45
    def sc45a_s(self):
        self.look(74, -75, at=(-3.8, -0.1))
        h = self.fix(H("A spinning charged shell"))
        R = 1.5
        sp = surf(lambda t, p: (R * np.sin(t) * np.cos(p), R * np.sin(t) * np.sin(p), R * np.cos(t)),
                  (0.001, PI - 0.001), (0, TAU), GREY_B, 0.14, (10, 18))
        axis = DashedLine(V(0, 0, -2.2), V(0, 0, 2.2), color=GREY_B)
        ts = (0.6, 1.1, PI / 2, PI - 1.1, PI - 0.6)
        lats = VGroup(*[circle3(R * np.sin(t), R * np.cos(t), RHO, 2 + 4 * np.sin(t)) for t in ts])
        tips = VGroup(*[heads3(R * np.sin(t), R * np.cos(t), RHO, 3, 1, 0.14 + 0.16 * np.sin(t), -2.2) for t in ts])
        key(lats)
        om_ = arrow3((0, 0, 1.55), (0, 0, 2.6), WHITE, 6, 0.26)
        labs = VGroup(self.tag(r"\omega", (0.4, 0, 2.4), WHITE, 32), self.tag(r"\sigma", (-1.9, 0, 0.9), WHITE, 32))
        st = col([("A spherical shell of radius a carries a uniform surface charge and spins about a diameter.", WHITE),
                  (r"Find $\mathbf{A}$ and $\mathbf{B}$ inside and outside.", GLD),
                  r"\mathbf{K}=\sigma\mathbf{v}=\sigma\omega a\sin\theta\,\hat{\boldsymbol\phi}",
                  ("Key idea: the source varies as sin θ, so A does too. Solve in each region and match.", WHITE)], top=2.4, fs=34, gap=0.6)
        self.hud(*st)
        om, bub = self.narrator("curious", "Is spinning charge a current?", size=0.4)
        self.nar("A charged spherical shell spins at a steady rate, and we want the potential and field everywhere. The moving charge is a surface current. Its speed is omega times the distance from the axis, so it goes as sine theta. The current points around the axis, so A has only that component. Away from the shell there is no current, so we solve there and match at the surface.",
                 [FadeIn(h), FadeIn(sp), Create(axis), FadeIn(om_), FadeIn(labs), FadeIn(st[0]), FadeIn(om), FadeIn(bub)],
                 [FadeIn(st[1]), cont(Create(lats), 3.0), om.to_pose("happy")],
                 [FadeOut(om), FadeOut(bub), FadeIn(tips), FadeIn(st[2])] + self.go(3.0, 60, -75),
                 [still()] + self.go(4.0, 35, -90),
                 [FadeIn(st[3])] + self.go(3.0, 74, -60))

    def sc45b_s(self):
        h = H("Solve and match")
        ax = Ax((-6.3, -2.2), 5.2, 3.8, 0, 3, 0, 1.15)
        fr = ax.frame()
        c1 = ax.curve(lambda r: r, PUR, 0, 1)
        c2 = ax.curve(lambda r: 1 / r ** 2, PUR, 1, 3)
        v = ax.vline(1, WHITE)
        lbl = VGroup(ax.lab(r"r/a", 3, 0, GREY_B, 24, DOWN * 0.3), ax.lab(r"A_\phi", 0, 1.15, PUR, 26, RIGHT * 0.5 + UP * 0.2), ax.lab(r"\propto r", 0.5, 0.5, PUR, 26, LEFT * 0.5 + UP * 0.2), ax.lab(r"\propto 1/r^2", 1.8, 0.32, PUR, 26, UP * 0.45 + RIGHT * 0.4))
        eq = col([r"A_\phi=C\,r\sin\theta\ (r<a),\qquad A_\phi=\frac{D\sin\theta}{r^2}\ (r>a)",
                  r"\text{continuity:}\ \ Ca=\frac{D}{a^2}\ \Rightarrow\ D=Ca^3",
                  r"\hat{\mathbf{r}}\times(\mathbf{B}_{\rm out}-\mathbf{B}_{\rm in})=\mu_0\mathbf{K}",
                  r"B_\theta=-\frac1r\partial_r(rA_\phi):\ \text{jump}=\left(\frac{D}{a^3}+2C\right)\sin\theta",
                  r"3C=\mu_0\sigma\omega a\ \Rightarrow\ C=\frac{\mu_0\sigma\omega a}{3}",
                  r"A_\phi=\frac{\mu_0\sigma\omega a}{3}\,r\sin\theta,\qquad\frac{\mu_0\sigma\omega a^4}{3}\,\frac{\sin\theta}{r^2}"], top=2.75, fs=32, gap=0.34)
        self.nar("The solutions with sine theta dependence are r inside, which is regular, and one over r squared outside. The vector potential is continuous across the shell. The tangential field jumps by mu zero times the surface current. Take the theta component of the curl on each side. Their difference must equal mu zero sigma omega a sine theta. So C is one third of mu zero sigma omega a. The profile rises linearly to the shell and then falls off.",
                 [FadeIn(h), FadeIn(eq[0]), Create(fr), Create(v), Create(c1), Create(c2), FadeIn(lbl)],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 still(),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(box(eq[5]))])

    def sc45c_s(self):
        h = H("The magnetic field")
        c = (-3.8, -0.4)
        s = 1.25

        def psi(x, y):
            r = np.hypot(x, y)
            sn2 = x * x / (r * r + 1e-9)
            return np.where(r < 1, r * r * sn2, sn2 / (r + 1e-9))
        fl = lines(psi, [0.05, 0.16, 0.3, 0.46, 0.64, 0.85], c, s, 3.0, 2.85, BC, 2.5, 220)
        sp = Circle(radius=s, color=GREY_B, stroke_width=3).move_to(P2(*c))
        axis = DashedLine(P2(-3.8, -3.3), P2(-3.8, 2.6), color=GREY_D)
        eq = col([r"\mathbf{B}_{\rm in}=\frac23\mu_0\sigma a\omega\,\hat{\mathbf{z}}\quad\text{uniform}",
                  r"B_r=\frac{2\mu_0\sigma\omega a^4}{3r^3}\cos\theta,\ \ B_\theta=\frac{\mu_0\sigma\omega a^4}{3r^3}\sin\theta",
                  r"\text{dipole with}\ \ m=\frac{4\pi}{3}\sigma\omega a^4",
                  r"\text{check:}\ \ m=\int_0^\pi\pi a^2\sin^2\theta\,(\sigma\omega a^2\sin\theta\,d\theta)=\frac{4\pi}{3}\sigma\omega a^4",
                  ("Takeaway: a sin θ surface current gives uniform inside, pure dipole outside.", GF)], top=2.7, fs=30, gap=0.5)
        self.nar("Taking the curl inside gives a perfectly uniform field along the rotation axis. Outside, the field is exactly that of a point dipole, with no higher terms. The field lines come straight up through the shell and loop back outside. The dipole moment is four pi over three sigma omega a to the fourth. We can check it directly by adding rings of current times their areas. So one angular pattern in the source gives one angular pattern in the field.",
                 [FadeIn(h), FadeIn(sp), FadeIn(axis), FadeIn(eq[0])],
                 [FadeIn(eq[1]), FadeIn(eq[2])],
                 cont(Create(fl), 4.0),
                 still(),
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 FadeIn(eq[4]))

    def sc99_end(self):
        self.end_card("Q09", "Practice problems: magnetic multipoles")
