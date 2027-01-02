from qhelp_E import *
from three_d import ThreeD
from up3d_b import Up3D, unit, surf, pline, arrow3


def leg(l, c):
    return np.polynomial.legendre.legval(c, [0] * l + [1])


def cube_slice(x, z, N=41):
    """potential over V on the slice y = a/2 of the cube with top and bottom at V"""
    s = 0.0
    for n in range(1, N, 2):
        for m in range(1, N, 2):
            g = PI * np.hypot(n, m)
            h = (np.exp(-g * z) + np.exp(-g * (1 - z))) / (1 + np.exp(-g))
            s = s + 16 / PI ** 2 / (n * m) * np.sin(n * PI * x) * (-1) ** ((m - 1) // 2) * h
    return s


def shells(r, c, a=1.0, b=2.0, L=40):
    r = np.asarray(r, float)
    s = 0.5 + 0.0 * r
    for l in range(1, L, 2):
        cl = (leg(l - 1, 0.0) - leg(l + 1, 0.0)) / 2
        den = 1 - (a / b) ** (2 * l + 1)
        # stable forms of A r^l and B r^-(l+1)
        Arl = -cl * (1 + (a / b) ** (l + 1)) / den * (r / b) ** l
        Brl = cl * (1 + (a / b) ** l) / den * (a / r) ** (l + 1)
        s = s + (Arl + Brl) * leg(l, c)
    return s


def oblate(rho, z):
    return 2 / PI * np.arcsin(np.minimum(1.0, 2 / (np.hypot(rho - 1, z) + np.hypot(rho + 1, z))))


def disc_phi(rho, z):
    u, wu = np.polynomial.legendre.leggauss(48)
    rp = 0.5 * (u + 1)
    wr = 0.5 * wu * rp
    ps = (np.arange(64) + 0.5) * TAU / 64
    out = 0.0
    for r, w in zip(rp, wr):
        for p in ps:
            out = out + w * (rho ** 2 + r ** 2 - 2 * rho * r * np.cos(p) + z ** 2) ** -1.5
    return out * (TAU / 64) * z / TAU


class Q05(Up3D, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Practice questions, Topic 5", "Laplace's equation and separation of variables")

    # ------------------------------------------------------------ Q23
    def sc01_q23ask(self):
        self.cam(72, -62, (-4.0, -0.4))
        h = self.hud(ttl("A cube with two faces at V"))
        s = 1.5
        c = lambda i, j, k: s * np.array([i, j, k], dtype=float)

        def face(pts, col, op):
            f = Polygon(*pts, color=col, stroke_width=3).set_fill(col, op)
            return f.set_shade_in_3d(True)

        top = face([c(-1, -1, 1), c(1, -1, 1), c(1, 1, 1), c(-1, 1, 1)], REDc, 0.5)
        bot = face([c(-1, -1, -1), c(1, -1, -1), c(1, 1, -1), c(-1, 1, -1)], REDc, 0.5)
        walls = VGroup(*[face([c(*p, -1), c(*q, -1), c(*q, 1), c(*p, 1)], GREY_B, 0.07)
                         for p, q in [((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))]])
        lt = self.lab3("V", [0, 0, 2.05], REDc, 36)
        lb = self.lab3("V", [0, 0, -2.05], REDc, 36)
        l0 = self.hud(lbl(r"\text{4 side walls: }0", P2(-4.0, -3.35), GREY_B))
        ax = arrow3(c(-1, -1, -1) + np.array([-0.55, 0, 0]), c(-1, -1, 1) + np.array([-0.55, 0, 0.5]), WHITE, 3)
        zl = self.lab3("z", c(-1, -1, 1) + np.array([-0.85, 0, 0.5]))
        a1 = Tn("A cube of side a has the faces z = 0 and z = a at potential V. The other four faces are at zero.")
        a2 = Tn("(a) Find the potential inside.")
        a3 = Tn("(b) Evaluate it at the centre to three figures. How many terms were needed? Compare with the average of the wall potentials.")
        a4 = Tn("(c) Find the surface charge on the face z = a. How does it behave at the edges?")
        stack(a1, a2, a3, a4, buff=0.5)
        self.hud(a1, a2, a3, a4)
        self.nar("This question is a box with a simple looking boundary. A cube of side a has its bottom and top at potential V. The four side walls are grounded. Part a asks for the potential everywhere inside. Part b asks for the number at the centre, and how fast the series delivers it. Part c asks for the charge on the top face, and what happens at its edges.",
                 [FadeIn(h), FadeIn(walls), FadeIn(a1)],
                 [FadeIn(top), FadeIn(bot), FadeIn(lt), FadeIn(lb), Create(ax), FadeIn(zl)],
                 FadeIn(l0),
                 [FadeIn(a2)] + self.swing(3.0, 72, -40),
                 FadeIn(a3),
                 [FadeIn(a4)] + self.swing(3.0, 55, -55))

    def sc02_q23sep(self):
        h = ttl("(a)  Separate and fit")
        x0, w = -6.2, 4.6

        def mode(n, col, y):
            return VMobject(color=col, stroke_width=4).set_points_as_corners([P2(x0 + w * t, y + 0.6 * np.sin(n * PI * t)) for t in np.linspace(0, 1, 150)])

        ax = VGroup(*[Line(P2(x0, y), P2(x0 + w, y), color=GREY_D) for y in (1.7, -0.2, -2.1)])
        m1, m3, m5 = mode(1, GF, 1.7), mode(3, GLD, -0.2), mode(5, EC, -2.1)
        ml = VGroup(lbl("n=1", P2(x0 + w + 0.35, 2.1), GF, 26), lbl("n=3", P2(x0 + w + 0.35, 0.3), GLD, 26), lbl("n=5", P2(x0 + w + 0.35, -1.6), EC, 26))
        key = Tn("Key idea: sines that vanish on the side walls, then fit z to the top and bottom.", GLD)
        e1 = VGroup(Mq(r"\Phi_{nm}=\sin\frac{n\pi x}{a}\,\sin\frac{m\pi y}{a}\,Z(z)"), Mq(r"Z''=\gamma^2Z,\ \ \gamma=\frac{\pi}{a}\sqrt{n^2+m^2}")).arrange(DOWN, buff=0.1)
        e2 = Mq(r"Z(0)=Z(a)\ \Rightarrow\ Z\propto\cosh\gamma\big(z-\tfrac a2\big)")
        e3 = Mq(r"1=\sum_{n,m}c_{nm}\sin\frac{n\pi x}{a}\sin\frac{m\pi y}{a},\qquad c_{nm}=\frac{16}{\pi^2nm}\ (n,m\ \text{odd})")
        e4 = Mq(r"\Phi=\frac{16V}{\pi^2}\sum_{n,m\ \rm odd}\frac{\sin\frac{n\pi x}{a}\sin\frac{m\pi y}{a}}{nm}\,\frac{\cosh\gamma(z-\frac a2)}{\cosh\frac{\gamma a}{2}}", GRNc)
        t1 = Tn("Even n or m drop out by symmetry.", GREY_B, 22)
        stack(key, e1, e2, e3, e4, t1, buff=0.42)
        bx = boxed(e4)
        self.nar("The key idea is to choose functions that already vanish on the side walls. Products of sines in x and y do that. Laplace's equation then forces the z factor to grow or decay exponentially, at a rate gamma. Because the top and bottom carry the same potential, the z factor is symmetric about the middle plane. That picks the hyperbolic cosine, centred at half the height. To fit the value V on the faces, expand the number one in the same sines. Only odd indices survive, with coefficient sixteen over pi squared n m. Putting everything together gives the potential. The pictures show the first odd modes along x.",
                 [FadeIn(h), FadeIn(key), FadeIn(ax)],
                 [Create(m1), FadeIn(ml[0])],
                 FadeIn(e1),
                 FadeIn(e2),
                 still(),
                 FadeIn(e3),
                 FadeIn(t1),
                 [FadeIn(e4), Create(bx)],
                 [Create(m3), Create(m5), FadeIn(ml[1]), FadeIn(ml[2])])

    def sc03_q23centre(self):
        h = ttl("(b)  The centre")
        g, c2p = plot(-6.2, -0.7, 4.6, 2.8, (0.5, 4.5), (0.32, 0.35), xt=[(1, "1"), (2, "3"), (3, "4"), (4, "6")], yt=[(0.32, "0.32"), (1 / 3, r"1/3"), (0.35, "0.35")], xlab=r"\text{terms}", ylab=r"\Phi_c/V")
        third = DashedLine(c2p(0.5, 1 / 3), c2p(4.5, 1 / 3), color=GLD, stroke_width=3)
        vals = [0.34755, 0.33250, 0.33296, 0.33339]
        dots = VGroup(*[Dot(c2p(i + 1, v), color=EC, radius=0.11) for i, v in enumerate(vals)])
        vl = VGroup(*[MathTex("%.5f" % v, font_size=26).next_to(dots[i], UP if i != 1 else DOWN, buff=0.14) for i, v in enumerate(vals)])
        e1 = Mq(r"\sin\tfrac{n\pi}{2}\sin\tfrac{m\pi}{2}=\pm1,\quad\text{terms}\ \ \frac{16}{\pi^2nm\cosh(\gamma a/2)}")
        e2 = Mq(r"(1,1):+0.34755\quad(1,3)\!+\!(3,1):-0.01505")
        e3 = Mq(r"(3,3):+0.00046\quad(1,5)\!+\!(5,1):+0.00043")
        e4 = Mq(r"\Phi_c=0.333\,V\ \ \text{after 4 terms}", GRNc, 36)
        t1 = Tn("Exact value without the series: add the cube rotated three ways. All six faces at V, so three times the centre is V.", GLD, 21)
        e5 = Mq(r"3\,\Phi_c=V\ \Rightarrow\ \Phi_c=\frac V3=\frac{V+V+0+0+0+0}{6}", GRNc)
        stack(e1, e2, e3, e4, t1, e5, buff=0.45)
        bx = boxed(e5)
        om = self.omg("curious", (-6.28, -3.22))
        q = self.ask("Any way without a series?", om, RIGHT)
        self.nar("At the centre each sine is plus or minus one. The first term already gives nearly point three four eight. The two mixed terms, counted separately, subtract about point zero one five. The third step, the three three term, barely moves it. So four terms give point three three three to three figures. Can we get this number with no series at all? Yes, exactly. Take this cube in its three orientations and add them. The sum has every face at V, so it equals V inside. By symmetry the three centres are equal, so each is V over three, the average of the six walls.",
                 [FadeIn(h), FadeIn(g), FadeIn(e1)],
                 [FadeIn(dots[0]), FadeIn(vl[0]), FadeIn(e2)],
                 [FadeIn(dots[1]), FadeIn(vl[1])],
                 [FadeIn(dots[2]), FadeIn(vl[2]), FadeIn(e3)],
                 [FadeIn(dots[3]), FadeIn(vl[3]), Create(third), FadeIn(e4)],
                 [FadeIn(om), FadeIn(q)],
                 [FadeOut(q), om.to_pose("happy"), FadeIn(t1)],
                 still(),
                 still(),
                 [FadeOut(om), FadeIn(e5), Create(bx)])

    def sc04_q23sigma(self):
        self.cam(68, -55, (-4.1, 0.25))
        h = self.hud(ttl("(c)  Charge on the top face"))
        O, s = P2(-6.2, -2.3), 3.4
        f = lambda X, Y: cube_slice((X - O[0]) / s, (Y - O[1]) / s)
        sq = Square(s, color=GREY_B, stroke_width=4).move_to(O + P2(s / 2, s / 2))
        faces = VGroup(Line(O, O + RIGHT * s, color=REDc, stroke_width=8), Line(O + UP * s, O + P2(s, s), color=REDc, stroke_width=8))
        eq = heat_lines(f, [0.1, 0.25, 0.4, 0.55, 0.7, 0.85], (O[0] + 0.02, O[0] + s - 0.02), (O[1] + 0.02, O[1] + s - 0.02), n=130)
        sl = lbl(r"\text{slice }y=a/2", O + P2(s / 2, -0.4), GREY_B, 28)
        e1 = Mq(r"\sigma=-\epsilon_0\,\frac{\partial\Phi}{\partial n}\ \ (n=-\hat z)\ \Rightarrow\ \sigma=\epsilon_0\frac{\partial\Phi}{\partial z}\Big|_{z=a}")
        e2 = Mq(r"\sigma=\frac{16\epsilon_0V}{\pi^2}\sum_{n,m\ \rm odd}\frac{\gamma\tanh(\gamma a/2)}{nm}\sin\frac{n\pi x}{a}\sin\frac{m\pi y}{a}", GRNc)
        t1 = Tn("Near an edge: two faces at 90 degrees, jump V.", GLD)
        e3 = Mq(r"\Phi\simeq\frac{2V}{\pi}\,\theta\quad\Rightarrow\quad\sigma\simeq\frac{2\epsilon_0V}{\pi s}", GRNc, 36)
        t2 = Tn("Total charge diverges logarithmically; a real gap cuts it off.")
        chk = Mq(r"\text{series: }s\sigma/\epsilon_0V=0.64\ \text{at}\ s=0.02a\ \ (2/\pi=0.64)", GREY_B, 28)
        stack(e1, e2, t1, e3, t2, chk, buff=0.42)
        bx = boxed(e2)
        corner = O + P2(0, s)
        arc = Arc(radius=0.6, start_angle=-PI / 2, angle=PI / 2, color=GLD, stroke_width=4).shift(corner)
        th = lbl(r"\theta", corner + P2(0.55, -0.6), GLD)
        flat = VGroup(sq, faces, eq, sl, arc, th)
        self.hud(e1, e2, t1, e3, t2, chk, bx, sq, faces, eq, sl, arc, th)
        # the charge density on the top face, from the series with smoothing factors
        grid = 0.03 + 0.94 * (1 - np.cos(PI * np.linspace(0, 1, 49))) / 2
        n = np.arange(1, 601, 2)
        S = np.sin(PI * np.multiply.outer(grid, n)) * np.sinc(n / 601) / n
        G = PI * np.hypot(n[:, None], n[None, :])
        sig = 16 / PI ** 2 * S @ (G * np.tanh(G / 2)) @ S.T
        side = 2.7

        def sheet(u, v):
            x, y = (0.03 + 0.94 * (1 - np.cos(PI * t)) / 2 for t in (u, v))
            i = min(47, int(np.searchsorted(grid, x, "right")) - 1)
            j = min(47, int(np.searchsorted(grid, y, "right")) - 1)
            a = (x - grid[i]) / (grid[i + 1] - grid[i])
            b = (y - grid[j]) / (grid[j + 1] - grid[j])
            val = (1 - a) * (1 - b) * sig[i, j] + a * (1 - b) * sig[i + 1, j] + (1 - a) * b * sig[i, j + 1] + a * b * sig[i + 1, j + 1]
            return np.array([side * (x - 0.5), side * (y - 0.5), 0.07 * val - 0.55])

        dens = surf(sheet, (0, 1), (0, 1), (18, 18), GLD, 0.55, 0.8, 0.9)
        dens.important = True
        base = pline([[side * i / 2, side * j / 2, -0.55] for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)]], REDc, 4)
        dl = self.hud(lbl(r"\sigma\ \text{on the top face, as height}", P2(-4.1, 2.35), GLD, 28))
        om = self.omg("surprised", (-6.28, -3.22))
        q = self.ask("Infinite charge, really?", om, RIGHT)
        self.nar("The normal at the top face points down into the cavity, so the density is epsilon nought times the z derivative. Differentiate the series, and each term picks up gamma times a hyperbolic tangent. On a slice through the middle, the equipotentials bunch up at the corners. That is where the top, at V, meets a grounded wall. Very close to an edge the geometry is just two planes at right angles, with a jump V. The potential grows linearly with the angle, so the field is two V over pi s. The density diverges as one over the distance. Here it is over the whole face, rising steeply toward all four edges. Can a real box really carry that much charge? The total diverges only like a logarithm, and a real narrow gap cuts it off.",
                 [FadeIn(h), FadeIn(sq), FadeIn(faces), FadeIn(e1)],
                 [FadeIn(e2), Create(bx)],
                 [cont(Create(eq), 3.0), FadeIn(sl)],
                 Indicate(faces[1], color=GLD),
                 [FadeIn(t1), Create(arc), FadeIn(th)],
                 FadeIn(e3),
                 FadeIn(chk),
                 [FadeOut(flat), FadeIn(base), FadeIn(dens), FadeIn(dl)],
                 [FadeIn(om), FadeIn(q)] + self.swing(4.0, 76, -30),
                 [FadeOut(q), om.to_pose("neutral"), FadeIn(t2)])

    # ------------------------------------------------------------ Q24
    def _spheres(self, O=P2(-3.9, -0.3), a=1.1, b=2.4):
        ia = Arc(radius=a, start_angle=0, angle=PI, color=REDc, stroke_width=8).shift(O)
        ib = Arc(radius=a, start_angle=PI, angle=PI, color=GREY_B, stroke_width=8).shift(O)
        oa = Arc(radius=b, start_angle=0, angle=PI, color=GREY_B, stroke_width=8).shift(O)
        ob = Arc(radius=b, start_angle=PI, angle=PI, color=REDc, stroke_width=8).shift(O)
        eq = DashedLine(O + LEFT * 2.9, O + RIGHT * 2.9, color=GREY_D)
        labs = VGroup(lbl("V", O + P2(0, a + 0.3), REDc), lbl("0", O + P2(0, -a + 0.3), GREY_B), lbl("0", O + P2(0, b + 0.3), GREY_B), lbl("V", O + P2(0, -b - 0.3), REDc), lbl("a", O + P2(a - 0.25, -0.25), WHITE), lbl("b", O + P2(b - 0.25, -0.25), WHITE))
        return VGroup(ia, ib, oa, ob, eq), labs

    def sc05_q24ask(self):
        self.cam(74, -90, (-4.3, -0.3))
        h = self.hud(ttl("Two cut spheres with swapped halves"))
        a, b = 1.1, 2.35

        def half(r, th0, th1, p0, p1, col, op):
            return surf(lambda u, v: r * unit(u, v), (th0, th1), (p0, p1), (6, 12), col, op, 0.6, 0.6)

        inner = VGroup(half(a, 0, PI / 2, 0, TAU, REDc, 0.65), half(a, PI / 2, PI, 0, TAU, GREY_B, 0.4))
        outer = VGroup(half(b, 0, PI / 2, 0, PI, GREY_B, 0.22), half(b, PI / 2, PI, 0, PI, REDc, 0.3))
        rims = VGroup(*[pline([r * unit(PI / 2, p) for p in np.linspace(0, TAU, 80)], GREY_B, 2) for r in (a, b)])
        labs = VGroup(self.lab3("V", [0, 0, a + 0.35], REDc, 34), self.lab3("0", [0, -a, -0.75], GREY_B, 34),
                      self.lab3("0", [0, 0, b + 0.3], GREY_B, 34), self.lab3("V", [0, 0, -b - 0.3], REDc, 34),
                      self.lab3("a", [a - 0.2, 0, 0.28]), self.lab3("b", [b - 0.2, 0, 0.28]))
        a1 = Tn("Concentric spheres of radii a < b are cut by the same equatorial plane.")
        a2 = Tn("The upper half of the inner sphere and the lower half of the outer one are at V. The other halves are at zero.")
        a3 = Tn("Find the potential between them up to l = 4.")
        a4 = Tn("Check the limits b → ∞ and a → 0.", GLD)
        stack(a1, a2, a3, a4, buff=0.55)
        self.hud(a1, a2, a3, a4)
        self.nar("This question is about two concentric spheres. Both are cut at the equator into two insulated halves. The inner sphere has its top half at V, and the outer one its bottom half. The other halves are grounded. We need the potential in the space between, through the fourth Legendre order. Then we test the answer by removing one sphere or the other.",
                 [FadeIn(h), FadeIn(inner), FadeIn(outer), FadeIn(a1)],
                 [FadeIn(rims)] + self.swing(3.0, 68, -70),
                 [FadeIn(labs), FadeIn(a2)],
                 FadeIn(a3),
                 [FadeIn(a4)] + self.swing(3.0, 60, -110),
                 self.swing(3.0, 74, -90))

    def sc06_q24expand(self):
        h = ttl("Expand the boundary data")
        g, c2p = plot(-6.2, -1.6, 4.6, 3.0, (-1, 1), (-0.25, 1.3), xt=[(-1, "-1"), (1, "1")], yt=[(0.5, "1/2"), (1, "1")], xlab=r"\cos\theta", ylab="f/V")
        cl = lambda l: (leg(l - 1, 0.0) - leg(l + 1, 0.0)) / 2

        def part(L, col):
            return curve(c2p, lambda u: 0.5 + sum(cl(l) * leg(l, u) for l in range(1, L + 1, 2)), -1, 1, col, 4, n=300)

        step = VGroup(Line(c2p(-1, 0), c2p(0, 0), color=WHITE, stroke_width=4), Line(c2p(0, 1), c2p(1, 1), color=WHITE, stroke_width=4))
        c = part(1, GLD)
        n1, n3, n9 = [lbl(s, P2(-3.9, 2.3), GLD) for s in (r"l\le1", r"l\le3", r"l\le11")]
        key = Tn("Key idea: match Legendre coefficients on both spheres, one order l at a time.", GLD)
        e1 = Mq(r"\Phi=\sum_l\big(A_lr^l+B_lr^{-l-1}\big)P_l(\cos\theta)")
        e2 = Mq(r"\text{inner: }f=V\,\Theta(\cos\theta),\qquad\text{outer: }V-f")
        e3 = Mq(r"c_l=\frac{2l+1}{2}\int_0^1P_l(u)\,du")
        e4 = Mq(r"f=V\Big[\tfrac12+\tfrac34P_1-\tfrac7{16}P_3+\tfrac{11}{32}P_5-\dots\Big]", GRNc)
        t1 = Tn("Even l above zero vanish.", GREY_B, 22)
        e5 = Mq(r"V-f=V\Big[\tfrac12-\tfrac34P_1+\tfrac7{16}P_3-\dots\Big]")
        stack(key, e1, e2, e3, e4, t1, e5, buff=0.32)
        bx = boxed(e4)
        self.nar("Between the spheres there is no charge, and everything is symmetric about the axis. So the potential is a sum of powers of r times Legendre polynomials. The inner sphere carries a step in cosine theta, and the outer one the complementary step. Project the step onto each polynomial. A half plus three quarters P one, minus seven sixteenths P three, and so on. Even orders above zero vanish. Watch the partial sums approach the step, with ringing near the jump. The outer data are the same with the odd terms reversed.",
                 [FadeIn(h), FadeIn(g), FadeIn(e1), FadeIn(key)],
                 [Create(step), FadeIn(e2)],
                 [FadeIn(e3)],
                 [FadeIn(e4), Create(bx), Create(c), FadeIn(n1)],
                 FadeIn(t1),
                 [Transform(c, part(3, GLD)), FadeOut(n1), FadeIn(n3)],
                 [Transform(c, part(11, GLD)), FadeOut(n3), FadeIn(n9), FadeIn(e5)],
                 still())

    def sc07_q24solve(self):
        h = ttl("Solve order by order")
        e1 = Mq(r"l=0:\quad A_0+\frac{B_0}{a}=\frac V2,\quad A_0+\frac{B_0}{b}=\frac V2\ \Rightarrow\ A_0=\frac V2,\ B_0=0", w=13)
        e2 = Mq(r"l\ \text{odd}:\quad A_la^l+B_la^{-l-1}=Vc_l,\qquad A_lb^l+B_lb^{-l-1}=-Vc_l", w=13)
        e3 = Mq(r"\text{multiply by }a^{l+1},\,b^{l+1}\ \text{and subtract:}\quad A_l\big(b^{2l+1}-a^{2l+1}\big)=-Vc_l\big(b^{l+1}+a^{l+1}\big)", w=13)
        e4 = Mq(r"A_l=-Vc_l\,\frac{b^{l+1}+a^{l+1}}{b^{2l+1}-a^{2l+1}},\qquad B_l=Vc_l\,(ab)^{l+1}\,\frac{b^l+a^l}{b^{2l+1}-a^{2l+1}}", GRNc, w=13)
        e5 = Mq(r"\Phi\simeq\frac V2+\big(A_1r+B_1r^{-2}\big)P_1+\big(A_3r^3+B_3r^{-4}\big)P_3\qquad(c_1=\tfrac34,\ c_3=-\tfrac7{16})", WHITE, w=13)
        t = Tn("Orders 2 and 4 vanish: the full answer up to l = 4.", GLD, 23, 12)
        stack(e1, e2, e3, e4, e5, t, x=0, top=2.7, buff=0.5)
        bx = boxed(e4)
        self.nar("The constant term is easy. Both spheres average to one half V, so A nought is half V and there is no one over r part. For each odd order we get two equations, one per sphere. Multiply them by a and b to the power l plus one, then subtract. This isolates A l. Substituting back gives B l. Up to order four only orders zero, one and three appear. Orders two and four vanish, so this is the whole answer to that order.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)],
                 still(),
                 FadeIn(e5),
                 FadeIn(t))

    def sc08_q24check(self):
        h = ttl("The picture and the two limits")
        O, a, b = P2(-3.9, -0.3), 1.2, 2.4
        g, labs = self._spheres(O, a, b)

        def f(X, Y):
            x, y = X - O[0], Y - O[1]
            r = np.sqrt(x * x + y * y)
            v = shells(np.clip(r, a, b) / a, y / (r + 1e-9), 1.0, b / a)
            return np.where((r > a * 1.03) & (r < b * 0.97), v, np.nan)

        eq = heat_lines(f, [0.2, 0.35, 0.5, 0.65, 0.8], (O[0] - b, O[0] + b), (O[1] - b, O[1] + b), n=170)
        t0 = Tn("Level curves of the series.", GREY_B, 22)
        e1 = Mq(r"b\to\infty:\quad A_{l\ge1}\to0,\quad B_l\to Vc_la^{l+1}")
        e2 = Mq(r"\Phi\to\frac V2+V\sum_{l\ \rm odd}c_l\Big(\frac ar\Big)^{l+1}P_l", GRNc)
        t1 = Tn("Far away: V/2, left by the distant sphere.", GREY_B, 22)
        e3 = Mq(r"a\to0:\quad B_l\to0,\quad A_l\to-Vc_l\,b^{-l}")
        e4 = Mq(r"\Phi\to\frac V2-V\sum_{l\ \rm odd}c_l\Big(\frac rb\Big)^{l}P_l", GRNc)
        t2 = Tn("Outer sphere alone: regular at the centre.", GREY_B, 22)
        stack(t0, e1, e2, t1, e3, e4, t2, buff=0.34)
        tk = takeaway("Takeaway: one l at a time, two spheres give two equations for two unknowns.")
        self.nar("Here are the level curves of the full series. The half V surface runs between the two hot halves. Now send the outer radius to infinity. The growing coefficients vanish, and only decaying terms survive. We recover the exterior problem of the inner sphere, sitting on the constant half V. Now instead shrink the inner sphere to nothing. The singular coefficients vanish. What remains is the regular interior solution of the outer sphere alone. Both limits come out right, so take one order at a time and solve two equations.",
                 [FadeIn(h), Create(g), FadeIn(labs)],
                 [cont(Create(eq), 3.0), FadeIn(t0)],
                 FadeIn(e1),
                 still(),
                 [FadeIn(e2), FadeIn(t1)],
                 FadeIn(e3),
                 still(),
                 [FadeIn(e4), FadeIn(t2)],
                 FadeIn(tk))

    # ------------------------------------------------------------ Q25
    def sc09_q25ask(self):
        self.cam(72, -75, (-4.1, -0.7))
        h = self.hud(ttl("A charged conducting disc"))
        R = 1.8
        disc = surf(lambda s, p: np.array([s * np.cos(p), s * np.sin(p), 0.0]), (0.001, R), (0, TAU), (4, 24), RHO, 0.35)
        dens = surf(lambda s, p: np.array([s * np.cos(p), s * np.sin(p), 0.36 / np.sqrt(1 - (s / R) ** 2)]),
                    (0.001, 0.975 * R), (0, TAU), (9, 24), RHO, 0.22, 0.8, 0.8)
        zax = arrow3([0, 0, -1.4], [0, 0, 3.1], GREY_B, 3)
        Rl = VGroup(Line(ORIGIN, R * unit(PI / 2, -0.6), color=WHITE), self.lab3("R", 0.6 * R * unit(PI / 2, -0.6) + np.array([0, 0, -0.3])))
        P = 3.0 * unit(42 * DEGREES, 0.25)
        rv = arrow3(ORIGIN, P, EC, 4)
        rl = self.lab3(r"(r,\theta)", P + np.array([0.15, 0, 0.35]), EC)
        vl = self.lab3("V", [-R - 0.65, 0, 0], RHO, 34)
        dl = self.hud(lbl(r"\text{density drawn as height (illustrative scale)}", P2(-4.1, -3.4), GREY_B, 26))
        a1 = Tn("A conducting disc of radius R is held at V. Use that its charge density is proportional to")
        a2 = Mq(r"\frac{1}{\sqrt{R^2-\rho^2}}")
        a3 = Tn("Show that for r > R")
        a4 = Mq(r"\Phi=\frac{2V}{\pi}\frac Rr\sum_{l=0}^\infty\frac{(-1)^l}{2l+1}\Big(\frac Rr\Big)^{2l}P_{2l}(\cos\theta)")
        a5 = Tn("Then find the potential for r < R, and the capacitance.")
        stack(a1, a2, a3, a4, a5, buff=0.36)
        self.hud(a1, a2, a3, a4, a5)
        self.nar("This question is a thin conducting disc held at potential V. We are given the shape of its charge density, which piles up at the rim. We have to show that far from the disc the potential is a series in even Legendre polynomials. Then we find the potential inside the sphere of radius R as well. Finally we extract the capacitance.",
                 [FadeIn(h), FadeIn(disc), Create(zax), FadeIn(Rl), FadeIn(vl), FadeIn(a1), FadeIn(a2)],
                 [FadeIn(dens), FadeIn(dl)] + self.swing(3.0, 64, -55),
                 [FadeIn(a3), FadeIn(a4), Create(rv), FadeIn(rl)],
                 [FadeIn(a5)] + self.swing(3.0, 80, -95),
                 self.swing(3.0, 60, -75))

    def sc10_q25axis(self):
        h = ttl("First, the axis fixes everything")
        g, c2p = plot(-6.2, -1.9, 4.6, 3.3, (0, 0.999), (0, 4.0), xt=[(0.5, "0.5"), (0.999, "1")], yt=[(1, "1"), (3, "3")], xlab=r"\rho/R", ylab=r"\sigma R/C")
        sg = curve(c2p, lambda u: 1 / np.sqrt(1 - u * u), 0, 0.999, RHO, 5, clip=(0, 4.0))
        lab = lbl(r"\sigma=\frac{C}{\sqrt{R^2-\rho^2}}\ \text{(both faces together)}", P2(-3.9, -2.8), RHO, 28)
        key = Tn("Key idea: an axially symmetric potential is fixed by its values on the axis.", GLD)
        e1 = Mq(r"\Phi(0,z)=\frac{1}{4\pi\epsilon_0}\int_0^R\frac{C}{\sqrt{R^2-\rho^2}}\,\frac{2\pi\rho\,d\rho}{\sqrt{\rho^2+z^2}}")
        e2 = Mq(r"w^2=R^2-\rho^2:\quad\int_0^R\frac{dw}{\sqrt{R^2+z^2-w^2}}=\arcsin\frac{R}{\sqrt{R^2+z^2}}")
        e3 = Mq(r"\Phi(0,z)=\frac{C}{2\epsilon_0}\arctan\frac{R}{|z|}")
        e4 = Mq(r"z\to0:\ \frac{C\pi}{4\epsilon_0}=V\ \Rightarrow\ C=\frac{4\epsilon_0V}{\pi}")
        e5 = Mq(r"\Phi(0,z)=\frac{2V}{\pi}\arctan\frac{R}{|z|}", GRNc, 38)
        stack(key, e1, e2, e3, e4, e5, buff=0.33)
        bx = boxed(e5)
        self.nar("Because the problem has no azimuthal dependence, knowing the potential on the axis fixes it everywhere. The density is smallest at the centre and diverges at the rim, though its integral stays finite. On the axis, add the Coulomb contribution of each ring. A change of variable turns the integral into an arcsine. That is the same as the arctangent of R over z. At the disc the potential must equal V. That fixes the constant C. So on the axis the potential is two V over pi times this arctangent.",
                 [FadeIn(h), FadeIn(key)],
                 [FadeIn(g), Create(sg), FadeIn(lab)],
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 still(),
                 [FadeIn(e4)],
                 [FadeIn(e5), Create(bx)])

    def sc11_q25out(self):
        self.cam(76, -90, (-3.9, -0.3))
        h = self.hud(ttl("Extend off the axis"))
        s = 1.25
        disc = surf(lambda r, p: np.array([r * np.cos(p), r * np.sin(p), 0.0]), (0.001, s), (0, TAU), (3, 20), RHO, 0.8)
        # exact level surfaces: oblate spheroids with cosh(mu) = 1 / sin(pi v / 2), cut open toward the viewer
        shells_ = []
        for v, col in [(0.7, REDc), (0.55, PUR), (0.4, BLUEc)]:
            ch = 1 / np.sin(PI * v / 2)
            sh_ = 1 / np.tan(PI * v / 2)
            shells_.append(surf(lambda u, p, ch=ch, sh_=sh_: s * np.array([ch * np.sin(u) * np.cos(p), ch * np.sin(u) * np.sin(p), sh_ * np.cos(u)]),
                                (0, PI), (0, PI), (10, 12), col, 0.22, 0.6, 0.5))
        f = lambda X, Y: oblate(np.abs(X) / s, Y / s + 1e-9)
        eq = heat_lines(f, [0.4, 0.55, 0.7, 0.85], (-2.7, 2.7), (-2.4, 2.4), cols=(BLUEc, REDc), n=200)
        eq.rotate(PI / 2, axis=RIGHT, about_point=ORIGIN)
        sph = DashedVMobject(pline([s * unit(t, 0) for t in np.linspace(0, TAU, 80)], WHITE, 2), num_dashes=36)
        zax = arrow3([0, 0, -2.2], [0, 0, 2.5], GREY_B, 2)
        sl = self.lab3("r=R", [1.15, 0, 1.15])
        e1 = Mq(r"z>R:\quad\arctan\frac Rz=\sum_{l=0}^\infty\frac{(-1)^l}{2l+1}\Big(\frac Rz\Big)^{2l+1}")
        t1 = Mq(r"\text{decaying solution matching it:}", GLD, 28)
        e2 = Mq(r"z^{-2l-1}\ \to\ r^{-2l-1}P_{2l}(\cos\theta)\qquad(P_{2l}(1)=1)")
        e3 = Mq(r"\Phi=\frac{2V}{\pi}\sum_{l}\frac{(-1)^l}{2l+1}\Big(\frac Rr\Big)^{2l+1}P_{2l}(\cos\theta)", GRNc)
        t2 = Mq(r"r<R:\ \arctan\tfrac Rz=\tfrac\pi2-\arctan\tfrac zR\quad(z>0)", GLD, 28)
        e4 = Mq(r"\Phi=V-\frac{2V}{\pi}\sum_l\frac{(-1)^l}{2l+1}\Big(\frac rR\Big)^{2l+1}P_{2l+1}(|\cos\theta|)", GRNc)
        t3 = Mq(r"\theta=\tfrac\pi2:\ P_{2l+1}(0)=0\ \Rightarrow\ \Phi=V", GREY_B, 28)
        stack(e1, t1, e2, e3, t2, e4, t3, buff=0.3)
        b1, b2 = boxed(e3), boxed(e4)
        self.hud(e1, t1, e2, e3, t2, e4, t3, b1, b2)
        self.nar("Outside radius R, expand the arctangent in powers of R over z. Each term is the axis value of a decaying solution of Laplace's equation. So we attach the matching Legendre polynomial, which equals one on the axis. That is the requested series, with even orders only, as the up and down symmetry demands. The picture shows the exact level surfaces, cut open, flattened near the disc and rounder farther out. Inside the sphere, rewrite the arctangent as pi over two minus the complementary one, and expand in z over R. Now odd polynomials appear, taken with the absolute value of cosine theta. On the disc every odd term vanishes, so the potential is V.",
                 [FadeIn(h), FadeIn(e1), FadeIn(disc), FadeIn(zax)],
                 FadeIn(t1),
                 FadeIn(e2),
                 [FadeIn(e3), Create(b1)],
                 [*[FadeIn(m) for m in shells_], cont(Create(eq), 3.0), Create(sph), FadeIn(sl)] + self.swing(3.0, 68, -72),
                 [FadeIn(t2)] + self.swing(3.0, 88, -90),
                 [FadeIn(e4), Create(b2)],
                 [FadeIn(t3)] + self.swing(3.0, 70, -105))

    def sc12_q25cap(self):
        h = ttl("Capacitance and a check")
        g, c2p = plot(-6.2, -2.0, 4.6, 3.6, (0, 3), (0, 1.1), xt=[(1, "1"), (2, "2"), (3, "3")], yt=[(0.5, "0.5"), (1, "1")], xlab="r/R", ylab=r"\Phi/V")
        ex = curve(c2p, lambda r: 2 / PI * np.arctan(1 / max(r, 1e-6)), 0, 3, WHITE, 7)
        out_ = curve(c2p, lambda r: 2 / PI * sum((-1) ** l / (2 * l + 1) * r ** (-2 * l - 1) for l in range(12)), 1.02, 3, GLD, 3)
        in_ = curve(c2p, lambda r: 1 - 2 / PI * sum((-1) ** l / (2 * l + 1) * r ** (2 * l + 1) for l in range(12)), 0, 0.98, GRNc, 3)
        k = VGroup(lbl(r"\text{outer series}", P2(-2.9, 0.4), GLD, 26), lbl(r"\text{inner series}", P2(-4.6, -1.3), GRNc, 26))
        e1 = Mq(r"Q=\int_0^R\frac{C\,2\pi\rho\,d\rho}{\sqrt{R^2-\rho^2}}=2\pi RC=8\epsilon_0VR")
        e2 = Mq(r"C_{\rm disc}=\frac QV=8\epsilon_0R", GRNc, 42)
        t1 = Tn("A sphere of the same radius has 4πε0R, which is π/2 times larger.", GREY_B, 21)
        e3 = Mq(r"\text{far field: }\Phi\simeq\frac{2V}{\pi}\frac Rr=\frac{Q}{4\pi\epsilon_0r}\ \checkmark", GLD)
        t2 = Tn("Numerical Coulomb integral over the disc agrees at (2R, 0.9) and (0.6R, 0.7).", GREY_B, 21)
        stack(e1, e2, t1, e3, t2, buff=0.55)
        bx = boxed(e2)
        tk = takeaway("Takeaway: solve on the axis, then dress each power of r with its Legendre polynomial.")
        self.nar("For the capacitance, integrate the density over the disc. The result is eight epsilon nought V R. So the capacitance is eight epsilon nought R, a neat number for a flat plate. A sphere of equal radius holds about one and a half times as much. Two checks. The leading far term is exactly the point charge potential of the total charge. And on the axis both series lie on the arctangent, each in its own range. So solve on the axis first, and then dress each power with its polynomial.",
                 [FadeIn(h), FadeIn(e1)],
                 [FadeIn(e2), Create(bx)],
                 still(),
                 FadeIn(t1),
                 [FadeIn(g), Create(ex), FadeIn(e3)],
                 [Create(out_), Create(in_), FadeIn(k)],
                 [FadeIn(t2), FadeIn(tk)],
                 still())

    # ------------------------------------------------------------ Q26
    def _shell(self, O=P2(-3.9, -0.3), R=1.5):
        up = Arc(radius=R, start_angle=0, angle=PI, color=REDc, stroke_width=8).shift(O + UP * 0.08)
        lo = Arc(radius=R, start_angle=PI, angle=PI, color=BLUEc, stroke_width=8).shift(O + DOWN * 0.08)
        return O, R, up, lo

    def sc13_q26ask(self):
        self.cam(76, -70, (-4.1, -0.2))
        h = self.hud(ttl("Holding two hemispheres together"))
        R = 1.45

        def half(th0, th1):
            return surf(lambda u, v: R * unit(u, v), (th0, th1), (0, TAU), (7, 20), GREY_B, 0.45, 0.7, 0.7)

        up, lo = half(0, PI / 2), half(PI / 2, PI)
        ef = VGroup(*[arrow3([x, y, -2.8], [x, y, -1.85], EC, 4) for x, y in [(-1.9, 0), (-0.7, -1.2), (0.7, 1.2), (1.9, 0), (0.7, -1.2), (-0.7, 1.2)]])
        el = self.lab3("E_0", [2.5, 0, -2.3], EC, 32)
        al = VGroup(Line(ORIGIN, R * unit(0.95, -0.4), color=WHITE), self.lab3("a", 0.6 * R * unit(0.95, -0.4) + np.array([-0.2, 0, 0.15]), WHITE))
        cut = DashedVMobject(pline([2.0 * unit(PI / 2, p) for p in np.linspace(0, TAU, 80)], GLD, 4), num_dashes=40)
        a1 = Tn("An insulated conducting shell of radius a sits in a uniform field E0.")
        a2 = Tn("It is cut into two hemispheres by a plane normal to the field.")
        a3 = Tn("Find the force needed to hold the halves together:")
        a4 = Tn("(a) when the shell is uncharged,")
        a5 = Tn("(b) when it carries total charge Q.")
        stack(a1, a2, a3, a4, a5, buff=0.5)
        self.hud(a1, a2, a3, a4, a5)
        self.nar("This question is a mechanics problem hidden in electrostatics. A conducting spherical shell sits in a uniform field. It is cut across the field into two hemispheres. How hard must we hold them so they do not fly apart? First with no net charge, and then with total charge Q.",
                 [FadeIn(h), FadeIn(up), FadeIn(lo), FadeIn(al), FadeIn(a1), FadeIn(ef), FadeIn(el)],
                 [Create(cut), FadeIn(a2)] + self.swing(3.0, 68, -45),
                 [FadeIn(a3), up.animate.shift(OUT * 0.55), lo.animate.shift(IN * 0.25), FadeOut(al)],
                 [FadeIn(a4), FadeIn(a5)],
                 self.swing(4.0, 74, -95))

    def sc14_q26sigma(self):
        h = ttl("The surface charge and the pull on it")
        O, R, up, lo = self._shell()
        Qv = ValueTracker(0.0)

        def arrows():
            g = VGroup()
            for t in np.linspace(0.12, TAU + 0.12, 24, endpoint=False):
                u = P2(np.sin(t), np.cos(t))
                s = 3 * np.cos(t) + Qv.get_value()
                L = 0.075 * s * s
                if L > 0.04:
                    g.add(arr(O + R * u, O + (R + L) * u, REDc if s > 0 else BLUEc, 3.5, 0.13))
            return g

        ar = always_redraw(arrows)
        circ = Circle(radius=R, color=GREY_B, stroke_width=6).move_to(O)
        al = lbl(r"\text{arrows: outward pressure }\sigma^2/2\epsilon_0", O + P2(0, -2.9), GREY_B, 26)
        key = Tn("Key idea: every patch of conductor is pulled outward by σ²/2ε0, whatever the sign of σ.", GLD)
        e1 = Mq(r"\Phi=-E_0\Big(r-\frac{a^3}{r^2}\Big)\cos\theta+\text{const}+\frac{Q}{4\pi\epsilon_0r}")
        e2 = Mq(r"\sigma=3\epsilon_0E_0\cos\theta+\frac{Q}{4\pi a^2}", GRNc, 38)
        e3 = Mq(r"\mathbf{f}=\frac{\sigma^2}{2\epsilon_0}\,\hat{\mathbf r}\quad(\text{per unit area})")
        e4 = Mq(r"F_z=\int\frac{\sigma^2}{2\epsilon_0}\cos\theta\;2\pi a^2\sin\theta\,d\theta")
        t1 = Tn("Only the field component survives.", GREY_B, 22)
        stack(key, e1, e2, e3, e4, t1, buff=0.4)
        bx = boxed(e2)
        self.nar("The key idea is that a conductor surface is always pulled outward, by sigma squared over two epsilon nought per unit area. The potential is the uniform field, the induced dipole, and a Coulomb term for the charge. So the density is three epsilon nought E nought cosine theta plus a uniform part. Each patch feels a radial pull. With no charge the pull is strongest at the two poles, pointing away from each other. Now give the shell some charge. One pole gets stronger and the other weaker, so the two halves are no longer equal. To find the force, project along the field and integrate over each hemisphere.",
                 [FadeIn(h), FadeIn(circ), FadeIn(key)],
                 FadeIn(e1),
                 [FadeIn(e2), Create(bx)],
                 [FadeIn(e3), FadeIn(al)],
                 FadeIn(ar),
                 cont(Qv.animate.set_value(1.6), 3.5),
                 still(),
                 [FadeIn(e4), FadeIn(t1)])

    def sc15_q26force(self):
        h = ttl("Integrate over each half")
        O, R, up, lo = self._shell(R=1.4)
        fu = arr(O + P2(0, R + 0.2), O + P2(0, R + 1.6), REDc, 9, 0.3)
        fl = arr(O + P2(0, -R - 0.2), O + P2(0, -R - 1.1), BLUEc, 9, 0.3)
        tu = lbl("F_{\\rm up}", O + P2(0.8, R + 1.1), REDc)
        tl = lbl("F_{\\rm low}", O + P2(0.85, -R - 0.8), BLUEc)
        nl = lbl(r"\text{sketch for }Q>0", O + P2(-1.9, 2.8), GREY_B, 26)
        e1 = Mq(r"u=\cos\theta,\ \ s=\frac{Q}{4\pi a^2}:\quad F_{\rm up}=\frac{\pi a^2}{\epsilon_0}\int_0^1(3\epsilon_0E_0u+s)^2u\,du")
        e2 = Mq(r"=\frac{\pi a^2}{\epsilon_0}\Big[\tfrac94\epsilon_0^2E_0^2+2\epsilon_0E_0s+\tfrac12s^2\Big]")
        e3 = Mq(r"F_{\rm up}=\frac94\pi\epsilon_0E_0^2a^2+\frac{QE_0}{2}+\frac{Q^2}{32\pi\epsilon_0a^2}\quad(\text{up})")
        e4 = Mq(r"F_{\rm low}=\frac94\pi\epsilon_0E_0^2a^2-\frac{QE_0}{2}+\frac{Q^2}{32\pi\epsilon_0a^2}\quad(\text{down})")
        t1 = Mq(r"\text{net: }F_{\rm up}-F_{\rm low}=QE_0\ \checkmark", GLD, 30)
        e5 = Mq(r"F_{\rm hold}=\frac{F_{\rm up}+F_{\rm low}}{2}=\frac94\pi\epsilon_0E_0^2a^2+\frac{Q^2}{32\pi\epsilon_0a^2}", GRNc)
        t2 = Tn("(a) Q = 0: keep the first term only.", WHITE, 22)
        stack(e1, e2, e3, e4, t1, e5, t2, buff=0.3)
        bx = boxed(e5)
        self.nar("Take u equal to cosine theta, and s for the uniform part of the density. On the upper half u runs from zero to one. Expand the square and integrate term by term. The upper half is pushed up by three pieces. The lower half is pushed down, with the cross term reversed. The difference of the two is Q E nought, the total force of the field on a charge Q. That part accelerates the sphere, or is taken by its support, and does not tear the halves apart. The pull between the halves is the average. So the holding force is the field term plus the charge term.",
                 [FadeIn(h), FadeIn(up), FadeIn(lo), FadeIn(e1)],
                 still(),
                 FadeIn(e2),
                 [FadeIn(e3), GrowArrow(fu), FadeIn(tu), FadeIn(nl)],
                 [FadeIn(e4), GrowArrow(fl), FadeIn(tl)],
                 FadeIn(t1),
                 still(),
                 FadeIn(e5),
                 [Create(bx), FadeIn(t2)])

    def sc16_q26check(self):
        h = ttl("Checks, and one hidden assumption")
        O, R, up, lo = self._shell(P2(-3.9, 0.45), 1.2)
        sup = VGroup(Line(O + P2(2.6, -2.2), O + P2(2.6, 0), color=GREY_B, stroke_width=6), Line(O + P2(2.6, 0), O + P2(R + 0.1, 0), color=GREY_B, stroke_width=6))
        sl = lbl(r"\text{support}", O + P2(2.0, -2.5), GREY_B, 26)
        e1 = Mq(r"E_0=0:\quad F=\frac{Q^2}{32\pi\epsilon_0a^2}=\frac{\sigma^2}{2\epsilon_0}\,\pi a^2")
        t1 = Tn("That is pressure times the area of the flat cut, as it must be for a uniform pressure.", GREY_B, 21)
        e2 = Mq(r"\text{units: }\epsilon_0E_0^2a^2\ \to\ \text{pressure}\times\text{area}=\text{force}\ \checkmark")
        t2 = Tn("For Q ≠ 0 the average assumes the net force QE0 is shared equally (free halves of equal mass).", GLD, 22)
        t3 = Tn("If an outside support holds only one half, the joint carries the boxed value plus or minus QE0/2.", GLD, 22)
        stack(e1, t1, e2, t2, t3, top=2.5, buff=0.6)
        tk = takeaway("Takeaway: separate the force that moves the whole body from the force that splits it.")
        om = self.omg("doubtful", (-6.28, -3.22))
        q = self.ask("Who takes QE0?", om, RIGHT)
        self.nar("First check: with no field, the answer is the uniform pressure times the area of the cut disc. The units of the field term are those of a pressure times an area. There is one assumption hiding in part b. Who takes the force on the whole shell? The charged sphere as a whole is pushed by the field, and someone or something takes that push. My boxed value assumes the two halves share it equally. If only one half is held from outside, the joint carries half of Q E nought more or less. So separate the force that moves the body from the force that splits it.",
                 [FadeIn(h), FadeIn(up), FadeIn(lo), FadeIn(e1), FadeIn(t1)],
                 FadeIn(e2),
                 still(),
                 [FadeIn(om), FadeIn(q)],
                 [FadeOut(q), om.to_pose("neutral"), FadeIn(t2)],
                 still(),
                 [FadeOut(om), FadeIn(sup), FadeIn(sl), FadeIn(t3)],
                 FadeIn(tk))

    # ------------------------------------------------------------ Q27
    def _cyl(self, O=P2(-3.9, -0.3), R=2.0):
        r = Arc(radius=R, start_angle=-PI / 2 + 0.03, angle=PI - 0.06, color=REDc, stroke_width=9).shift(O)
        l = Arc(radius=R, start_angle=PI / 2 + 0.03, angle=PI - 0.06, color=BLUEc, stroke_width=9).shift(O)
        return O, R, r, l

    def sc17_q27ask(self):
        self.cam(58, -72, (-3.9, -0.5))
        h = self.hud(ttl("A cylinder in two halves"))
        R, L = 1.6, 1.5

        def half(p0, p1, col):
            return surf(lambda p, z: np.array([R * np.cos(p), R * np.sin(p), z]), (p0, p1), (-L, L), (12, 5), col, 0.4, 0.7, 0.7)

        r = half(-PI / 2 + 0.05, PI / 2 - 0.05, REDc)
        l = half(PI / 2 + 0.05, 3 * PI / 2 - 0.05, BLUEc)
        v1 = self.lab3("V_1", [R + 0.55, 0, 0], REDc, 36)
        v2 = self.lab3("V_2", [-R - 0.55, 0, 0], BLUEc, 36)
        q = R * unit(PI / 2, 0.8) + np.array([0, 0, L])
        ph = arrow3([0, 0, L], q, WHITE, 3)
        al = self.lab3(r"b,\ \varphi", np.array([0.75, 0.15, L + 0.35]), WHITE)
        a1 = Tn("Two half cylinders of radius b are held at V1 and V2, with V1 on the half where cos φ > 0.")
        a2 = Tn("Show that inside")
        a3 = Mq(r"\Phi=\frac{V_1+V_2}{2}+\frac{V_1-V_2}{\pi}\tan^{-1}\frac{2b\rho\cos\varphi}{b^2-\rho^2}")
        a4 = Tn("Find the surface charge on each half, and discuss what happens at the gaps.")
        stack(a1, a2, a3, a4, buff=0.55)
        self.hud(a1, a2, a3, a4)
        self.nar("This question is a long cylinder split into two halves. The right half is held at V one and the left half at V two, with small gaps between them. We must show that a series sums into a single inverse tangent. Then we find the surface charge and look closely at the gaps.",
                 [FadeIn(h), FadeIn(r), FadeIn(l), FadeIn(a1), Create(ph), FadeIn(al)],
                 [FadeIn(v1), FadeIn(v2)] + self.swing(3.0, 40, -90),
                 [FadeIn(a2), FadeIn(a3)],
                 [FadeIn(a4)] + self.swing(4.0, 68, -55))

    def sc18_q27series(self):
        h = ttl("Separate in polar coordinates")
        g, c2p = plot(-6.2, -1.7, 4.6, 3.2, (-PI, PI), (-1.3, 1.3), xt=[], yt=[(-1, "-1"), (1, "1")], xlab=r"\varphi", ylab=r"\text{square wave}")
        # numbers beside the jumps, inside them, so no curve or gap line crosses them
        g.add(lbl(r"-\pi/2", c2p(-PI / 2, 0) + P2(0.42, -0.24), GREY_B, 24), lbl(r"\pi/2", c2p(PI / 2, 0) + P2(-0.36, -0.24), GREY_B, 24))

        def part(N):
            return curve(c2p, lambda p: 4 / PI * sum((-1) ** ((n - 1) // 2) * np.cos(n * p) / n for n in range(1, N + 1, 2)), -PI, PI, GLD, 4, n=400)

        sq = VGroup(Line(c2p(-PI, -1), c2p(-PI / 2, -1), color=WHITE), Line(c2p(-PI / 2, 1), c2p(PI / 2, 1), color=WHITE), Line(c2p(PI / 2, -1), c2p(PI, -1), color=WHITE))
        c = part(1)
        key = Tn("Key idea: inside the cylinder only powers ρⁿ are allowed, so fit a Fourier series on the rim.", GLD)
        e1 = Mq(r"\Phi=a_0+\sum_{n\ge1}\rho^n\big(a_n\cos n\varphi+b_n\sin n\varphi\big)")
        e2 = Mq(r"\Phi(b,\varphi)=\bar V+\frac{\Delta V}{2}\,{\rm sq}(\varphi),\quad\bar V=\frac{V_1+V_2}{2},\ \Delta V=V_1-V_2")
        e3 = Mq(r"{\rm sq}(\varphi)=\frac4\pi\sum_{n\ \rm odd}\frac{(-1)^{(n-1)/2}}{n}\cos n\varphi")
        e4 = Mq(r"\Phi=\bar V+\frac{2\Delta V}{\pi}\sum_{n\ \rm odd}\frac{(-1)^{(n-1)/2}}{n}\Big(\frac\rho b\Big)^n\cos n\varphi", GRNc)
        stack(key, e1, e2, e3, e4, buff=0.42)
        bx = boxed(e4)
        self.nar("Inside the cylinder the potential must stay finite on the axis. So only positive powers of rho appear, each with a cosine or a sine. On the rim the data are the mean value plus half the difference times a square wave. The square wave is even, so it has only cosines. Only odd ones appear, with alternating signs and size one over n. Watch a few partial sums build the step. Then each term inside just picks up rho over b to the n.",
                 [FadeIn(h), FadeIn(key), FadeIn(e1)],
                 still(),
                 [FadeIn(g), Create(sq), FadeIn(e2)],
                 [FadeIn(e3), Create(c)],
                 still(),
                 Transform(c, part(5)),
                 [Transform(c, part(15)), FadeIn(e4), Create(bx)])

    def sc19_q27sum(self):
        self.cam(68, -62, (-3.9, -0.4))
        h = self.hud(ttl("Sum the series"))
        R, H_ = 1.85, 1.25
        val = lambda s, p: 2 / PI * np.arctan(2 * s * np.cos(p) / max(1 - s * s, 1e-9))

        def rim(p0, p1, z, col):
            return pline([R * unit(PI / 2, p) + np.array([0, 0, z]) for p in np.linspace(p0, p1, 50)], col, 7)

        r = rim(-PI / 2 + 0.04, PI / 2 - 0.04, H_, REDc)
        l = rim(PI / 2 + 0.04, 3 * PI / 2 - 0.04, -H_, BLUEc)
        vl = VGroup(self.lab3("V_1", [R + 0.45, 0, H_], REDc, 32), self.lab3("V_2", [-R - 0.45, 0, -H_], BLUEc, 32))
        sheet = surf(lambda s, p: np.array([R * s * np.cos(p), R * s * np.sin(p), H_ * val(s, p)]),
                     (0.001, 0.985), (0, TAU), (12, 48), PUR, 0.45, 0.6, 0.6)
        f = lambda X, Y: np.where(X ** 2 + Y ** 2 < (0.985 * R) ** 2, 2 / PI * np.arctan(2 * R * X / (R * R - X ** 2 - Y ** 2 + 1e-9)), np.nan)
        lv = [-0.8, -0.6, -0.4, -0.2, 0.0001, 0.2, 0.4, 0.6, 0.8]
        eq = VGroup()
        for i, v in enumerate(lv):
            g = heat_lines(f, [v], (-R, R), (-R, R), cols=[interpolate_color(ManimColor(BLUEc), ManimColor(REDc), i / 8)] * 2, n=200)
            eq.add(g.shift(OUT * (H_ * v + 0.02)))
        hl = self.hud(lbl(r"\text{height}=\text{potential}", P2(-3.9, 2.35), GREY_B, 28))
        e1 = Mq(r"w=\frac{\rho}{b}e^{i\varphi}:\qquad\sum_{n\ \rm odd}\frac{(-1)^{(n-1)/2}}{n}\Big(\frac\rho b\Big)^n\cos n\varphi={\rm Re}\,\arctan w")
        e2 = Mq(r"\arctan w+\arctan\bar w=\arctan\frac{w+\bar w}{1-|w|^2}")
        e3 = Mq(r"2\,{\rm Re}\arctan w=\arctan\frac{2x\cos\varphi}{1-x^2},\qquad x=\frac\rho b")
        e4 = Mq(r"\Phi=\bar V+\frac{\Delta V}{\pi}\tan^{-1}\frac{2b\rho\cos\varphi}{b^2-\rho^2}", GRNc, 38)
        chk = Tn("Checks: the axis gives the mean; on the rim the arctangent tends to ±π/2, giving V1 or V2. The Poisson integral agrees numerically.", GLD, 21)
        stack(e1, e2, e3, e4, chk, buff=0.55)
        bx = boxed(e4)
        self.hud(e1, e2, e3, e4, chk, bx)
        self.nar("Recognise the alternating odd series as the arctangent of a complex number. Take w with modulus rho over b and angle phi, and keep the real part. A real part is half the sum with the conjugate. The addition formula for arctangents combines the two. The result is the closed form we wanted. Drawn as a height, its level curves all crowd into the two gaps, where the data jump. On the axis we get the mean, and on the rim we recover V one or V two.",
                 [FadeIn(h), FadeIn(e1)],
                 [FadeIn(r), FadeIn(l), FadeIn(vl)],
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4), Create(bx)],
                 [FadeIn(sheet), FadeIn(hl), cont(Create(eq), 3.5)] + self.swing(3.5, 60, -72),
                 [FadeIn(chk)] + self.swing(4.0, 74, -90))

    def sc20_q27sigma(self):
        h = ttl("Surface charge and the gaps")
        g, c2p = plot(-6.2, -1.3, 4.6, 3.3, (-PI, PI), (-4, 4), xt=[], yt=[(-2, "-2"), (2, "2")], xlab=r"\varphi", ylab=r"\sigma\,\frac{\pi b}{\epsilon_0\Delta V}")
        # numbers beside the jumps, inside them, so no curve or gap line crosses them
        g.add(lbl(r"-\pi/2", c2p(-PI / 2, 0) + P2(0.42, -0.24), GREY_B, 24), lbl(r"\pi/2", c2p(PI / 2, 0) + P2(-0.36, -0.24), GREY_B, 24))
        parts = VGroup(*[curve(c2p, lambda p: 1 / np.cos(p), a, b, col, 4, n=200, clip=(-4, 4)) for a, b, col in [(-PI, -PI / 2 - 0.05, BLUEc), (-PI / 2 + 0.05, PI / 2 - 0.05, REDc), (PI / 2 + 0.05, PI, BLUEc)]])
        gaps = VGroup(*[DashedLine(c2p(p, -4), c2p(p, 4), color=GLD) for p in (-PI / 2, PI / 2)])
        t0 = Tn("Inner surface: normal points to the axis.", GREY_B, 22)
        e1 = Mq(r"\sigma=\epsilon_0\frac{\partial\Phi}{\partial\rho}\Big|_{\rho=b}")
        e2 = Mq(r"\frac{d}{dx}{\rm Re}\arctan(xe^{i\varphi})\Big|_{x=1}={\rm Re}\frac{e^{i\varphi}}{1+e^{2i\varphi}}=\frac{1}{2\cos\varphi}")
        e3 = Mq(r"\sigma=\frac{\epsilon_0(V_1-V_2)}{\pi b\cos\varphi}", GRNc, 40)
        t1 = Tn("Sign follows the half; 1/distance at the gaps.", WHITE, 22)
        t2 = Tn("Charge per half diverges logarithmically.", GLD, 22)
        stack(t0, e1, e2, e3, t1, t2, buff=0.45)
        bx = boxed(e3)
        tk = takeaway("Takeaway: a jump in boundary potential always means charge piling up like one over distance.")
        om = self.omg("surprised", (-6.28, -3.22))
        q = self.ask("Infinite charge?!", om, RIGHT)
        self.nar("On the inner surface the normal from the metal points to the axis, so sigma is epsilon nought times the radial derivative. Differentiate the complex arctangent at the rim. The real part collapses to one over two cosine phi. That gives a remarkably simple density. It is positive on the higher half and negative on the lower one. It grows without limit at the two gaps. Integrate across one half and the charge diverges logarithmically. Is an infinite charge a problem? It only says that a gap of zero width is impossible; a real gap keeps it finite. A jump in potential always forces charge to pile up like one over distance.",
                 [FadeIn(h), FadeIn(t0), FadeIn(e1)],
                 FadeIn(e2),
                 still(),
                 [FadeIn(e3), Create(bx), FadeIn(g)],
                 [Create(parts), FadeIn(t1)],
                 Create(gaps),
                 FadeIn(t2),
                 [FadeIn(om), FadeIn(q)],
                 [FadeOut(q), om.to_pose("neutral")],
                 [FadeOut(om), FadeIn(tk)])

    # ------------------------------------------------------------ Q28
    def sc21_q28ask(self):
        self.cam(72, -70, (-3.9, -1.0))
        h = self.hud(ttl("The disc in a plane, by Bessel functions"))
        s = 1.3
        ring = surf(lambda r, p: np.array([r * np.cos(p), r * np.sin(p), 0.0]), (s + 0.07, 2.8), (0, TAU), (3, 24), GREY_B, 0.35)
        disc = surf(lambda r, p: np.array([r * np.cos(p), r * np.sin(p), 0.0]), (0.001, s), (0, TAU), (3, 24), REDc, 0.7)
        ax = DashedLine(ORIGIN, [0, 0, 3.0], color=WHITE)
        zl = self.lab3("z", [0, 0, 3.3])
        lab = VGroup(self.lab3("V", [0.5, -0.4, 0.4], REDc, 36), self.lab3("0", [2.2, 0, 0.35], GREY_B, 36))
        a1 = Tn("An infinite grounded plane has a circular hole of radius a, filled by an insulated disc held at V.")
        a2 = Tn("Write the potential above the plane as a Bessel function integral.")
        a3 = Tn("Show that on the axis")
        a4 = Mq(r"\Phi=V\Big(1-\frac{z}{\sqrt{a^2+z^2}}\Big)")
        a5 = Tn("Compare with the Green function result and explain.", GLD)
        stack(a1, a2, a3, a4, a5, buff=0.45)
        self.hud(a1, a2, a3, a4, a5)
        self.nar("This question should feel familiar. A grounded plane has a circular hole, filled with an insulated disc held at V. This time we must write the potential with Bessel functions. Then we evaluate it on the axis. Finally we compare with the answer found earlier with a Green function.",
                 [FadeIn(h), FadeIn(ring), FadeIn(disc), FadeIn(lab), FadeIn(a1)],
                 [FadeIn(a2)] + self.swing(3.0, 60, -45),
                 [Create(ax), FadeIn(zl), FadeIn(a3), FadeIn(a4)],
                 [FadeIn(a5)] + self.swing(3.0, 80, -90),
                 self.swing(3.0, 66, -70))

    def sc22_q28hankel(self):
        h = ttl("Build the solution from Bessel modes")
        g, c2p = plot(-6.2, -0.7, 4.6, 2.6, (0, 10), (-0.5, 1.05), xt=[(5, "5"), (10, "10")], yt=[(1, "1")], xlab=r"x", ylab="")

        def bj(n, x):
            t = (np.arange(64) + 0.5) * PI / 64
            return np.mean(np.cos(n * t - x * np.sin(t)))

        j0c = curve(c2p, lambda x: bj(0, x), 0, 10, EC, 4)
        j1c = curve(c2p, lambda x: bj(1, x), 0, 10, GLD, 4)
        jl = VGroup(lbl("J_0", P2(-4.9, 2.2), EC), lbl("J_1", P2(-3.3, 2.2), GLD))
        rho_ = lbl(r"\text{each mode: }J_0(k\rho)\,e^{-kz}", P2(-3.9, -1.7), WHITE, 30)
        key = Tn("Key idea: the modes are J0(kρ) e^(-kz), every k > 0.", GLD)
        e1 = Mq(r"\Phi(\rho,z)=\int_0^\infty A(k)\,e^{-kz}J_0(k\rho)\,dk")
        e2 = Mq(r"z=0:\quad\int_0^\infty A(k)J_0(k\rho)\,dk=V\,\Theta(a-\rho)")
        e3 = Mq(r"\text{Hankel: }\ f(\rho)=\int_0^\infty F(k)J_0(k\rho)\,k\,dk,\quad F(k)=\int_0^\infty fJ_0(k\rho)\rho\,d\rho")
        e4 = Mq(r"\frac{A(k)}{k}=V\int_0^aJ_0(k\rho)\,\rho\,d\rho=V\,\frac{a\,J_1(ka)}{k}")
        t1 = Mq(r"\text{using }\ \tfrac{d}{dx}\big[xJ_1\big]=xJ_0", GREY_B, 28)
        e5 = Mq(r"\Phi=Va\int_0^\infty e^{-kz}J_1(ka)\,J_0(k\rho)\,dk", GRNc, 38)
        stack(key, e1, e2, e3, e4, t1, e5, buff=0.28)
        bx = boxed(e5)
        self.nar("With symmetry about the axis, the separated solutions are Bessel functions of order zero times a decaying exponential. No radius is imposed, so every wave number is allowed, and the sum becomes an integral. On the plane the integral must reproduce the disc profile. The Hankel transform inverts such an integral. So the weight comes from integrating J nought over the disc. That integral is elementary, because x J one differentiates to x J nought. Putting the weight back gives the integral representation.",
                 [FadeIn(h), FadeIn(key), FadeIn(e1), FadeIn(rho_)],
                 [FadeIn(g), Create(j0c), FadeIn(jl[0])],
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4)],
                 [FadeIn(t1), Create(j1c), FadeIn(jl[1])],
                 [FadeIn(e5), Create(bx)])

    def sc23_q28axis(self):
        h = ttl("On the axis, and the comparison")
        cx, y, s = -3.9, -2.3, 1.3
        O = P2(cx, y)
        f = lambda X, Y: disc_phi((X - cx) / s, (Y - y) / s)
        eq = heat_lines(f, [0.05, 0.1, 0.2, 0.35, 0.5, 0.7], (cx - 2.8, cx + 2.8), (y + 0.07, y + 4.4), n=90)
        pl = VGroup(Line(O + LEFT * 2.9, O + LEFT * s, color=GREY_B, stroke_width=7), Line(O + RIGHT * s, O + RIGHT * 2.9, color=GREY_B, stroke_width=7), Line(O + LEFT * s, O + RIGHT * s, color=REDc, stroke_width=9))
        cap = lbl(r"\text{one field, two formulas}", O + P2(0, -0.45), GREY_B, 26)
        e1 = Mq(r"\rho=0:\ J_0=1,\qquad\Phi=Va\int_0^\infty e^{-kz}J_1(ka)\,dk")
        e2 = Mq(r"\int_0^\infty e^{-kz}J_1(ka)\,dk=\frac1a\Big(1-\frac{z}{\sqrt{a^2+z^2}}\Big)")
        e3 = Mq(r"\Phi(0,z)=V\Big(1-\frac{z}{\sqrt{a^2+z^2}}\Big)", GRNc, 36)
        t1 = Tn("Same region, same boundary values, decay at infinity: by uniqueness this is the potential found with the Green function.", GLD)
        e4 = Mq(r"Va\int_0^\infty e^{-kz}J_1J_0\,dk=\frac{Vz}{2\pi}\int_0^a\!\!\int_0^{2\pi}\frac{\rho'\,d\rho'\,d\phi'}{R^3}", WHITE, 27)
        chk = Tn("Numerical check, on and off the axis: they agree.", GREY_B, 22)
        stack(e1, e2, e3, t1, e4, chk, top=2.95, bottom=-3.3, buff=0.3)
        bx = boxed(e3)
        tk = takeaway("Takeaway: different methods must give one answer, because the solution is unique.")
        om = self.omg("curious")
        q = self.ask("Just luck?", om)
        self.nar("On the axis J nought equals one. The remaining Laplace transform of J one is a standard integral. It gives exactly the formula we expected. It is the same as the Green function result for this disc. Is that just luck? Not at all, since both solve Laplace's equation in the same half space, with the same values on the plane, vanishing far away. Uniqueness says there is only one such function. So the Bessel integral and the Green function integral are equal at every point, not just on the axis. A numerical comparison confirms it.",
                 [FadeIn(h), FadeIn(e1), FadeIn(pl)],
                 FadeIn(e2),
                 [FadeIn(e3), Create(bx)],
                 still(),
                 [FadeIn(om), FadeIn(q)],
                 [FadeOut(q), FadeOut(om), FadeIn(t1)],
                 [cont(Create(eq), 3.0), FadeIn(cap)],
                 FadeIn(e4),
                 [FadeIn(chk), FadeIn(tk)])

    def sc24_end(self):
        self.end_card("Practice questions, Topic 6", "Electric multipole expansion")
