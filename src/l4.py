from ph import *
from scipy.special import eval_legendre, j0, j1


def charge(pos, q=1, r=0.22):
    return chg(np.array([pos[0], pos[1], 0.0]), q, r)


def row(*m, buff=0.16):
    return VGroup(*m).arrange(RIGHT, buff=buff)


def slot_phi(u, v, N):
    s = 0
    for n in range(1, N + 1, 2):
        s = s + 4.0 / (n * PI) * np.sin(n * u) * np.exp(-n * v)
    return s


def hemi_coef(l):
    return eval_legendre(l - 1, 0.0) - eval_legendre(l + 1, 0.0)


def hemi_surface(x, m):
    s = 0
    k = 0
    for l in range(1, 60, 2):
        w = float(np.clip(m - k, 0, 1))
        s = s + w * hemi_coef(l) * eval_legendre(l, x)
        k += 1
    return s


def hemi_axis(r):
    s = 0
    for l in range(1, 120, 2):
        s += hemi_coef(l) * (r ** l if r < 1 else r ** (-(l + 1)))
    return s


class Lecture4(PH):
    def sc00_title(self):
        self.title_card("Lecture 4", "Laplace's equation and separation of variables")

    def sc00b_recap(self):
        h = ttl("Last time")
        c = P2(-3.6, 0.3)
        plate = Rectangle(width=3.4, height=0.14, color=GREY_B, stroke_width=2).set_fill(GREY_D, 1).move_to(c + DOWN * 0.7)
        qa = charge(c + UP * 0.6, 1, 0.18)
        im = charge(c + DOWN * 2.0, -1, 0.18).set_opacity(0.6)
        p1 = pill("an image exists only for special shapes", GLD, 7.0).move_to(P2(3.0, 0.9))
        p2 = pill("today: a method for any simple boundary", PHI, 7.0).move_to(P2(3.0, -0.5))
        mline = DashedLine(c + LEFT * 2.0 + DOWN * 0.7, c + RIGHT * 2.0 + DOWN * 0.7, color=GLD, stroke_width=4)
        self.nar("Last time we replaced a plate or a sphere by image charges. Each image was placed so that the boundary condition came out right, and uniqueness did the rest. That works only for special geometries. Today we meet a method that handles any boundary built from simple shapes.",
                 [FadeIn(h), FadeIn(plate), FadeIn(qa), FadeIn(im)],
                 Create(mline),
                 FadeIn(p1),
                 FadeIn(p2))

    def sc01_idea(self):
        h = ttl("Separation of variables")
        r1 = VGroup(pill("planes", EC, 2.4, 0.6, 24), pill("spheres", RHO, 2.4, 0.6, 24), pill("cylinders", GRNc, 2.4, 0.6, 24)).arrange(RIGHT, buff=0.4).move_to(P2(0, 2.4))
        p2 = pill("one partial differential equation becomes two ordinary ones", GLD, 9.6, 0.6, 24).move_to(P2(0, 1.6))
        e1 = X(r"\frac{\partial^2\Phi}{\partial x^2}+\frac{\partial^2\Phi}{\partial y^2}=0", 34).move_to(P2(0, 0.6))
        e2 = X(r"\Phi(x,y)=X(x)\,Y(y)", 34).move_to(P2(0, -0.3))
        e3 = X(r"\frac{X''}{X}+\frac{Y''}{Y}=0", 34).move_to(P2(0, -1.15))
        e4a = X(r"\frac{X''}{X}=-k^2", 34, ).move_to(P2(-2.2, -2.2))
        e4b = X(r"\frac{Y''}{Y}=+k^2", 34).move_to(P2(2.2, -2.2))
        t4 = tg("each term depends on one variable only, so each is a constant", P2(0, -3.1), GREY_B, 22, 12.5)
        self.nar("Many boundaries lie on the surfaces of simple shapes, such as planes, spheres and cylinders. For these there is a systematic method, called separation of variables. Start with Laplace's equation in two dimensions. Guess that the potential is a product of a function of x and a function of y. Substitute, and divide by the product. The two terms add to zero, and each depends on one variable alone, so each must be a constant.",
                 [FadeIn(h), FadeIn(r1)],
                 FadeIn(p2),
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4a), FadeIn(e4b), FadeIn(t4)])

    def sc02_slot(self):
        h = ttl("Example: a grounded slot")
        a = 2.6
        x0 = -5.2
        yb = -2.2
        wl = Line(P2(x0, yb), P2(x0, 2.6), color=GREY_B, stroke_width=6)
        wr = Line(P2(x0 + a, yb), P2(x0 + a, 2.6), color=GREY_B, stroke_width=6)
        fl = Line(P2(x0, yb), P2(x0 + a, yb), color=GLD, stroke_width=8)
        l1 = X(r"\Phi=0", 26).move_to(P2(x0 + 0.5, 2.2))
        l2 = X(r"\Phi=0", 26).move_to(P2(x0 + a - 0.5, 2.2))
        l3 = X(r"\Phi=V_0", 30, GLD).move_to(P2(x0 + a / 2, yb - 0.4))
        la = X("a", 28).move_to(P2(x0 + a / 2, 0.2))
        ar = DoubleArrow(P2(x0 + 0.1, 0.8), P2(x0 + a - 0.1, 0.8), buff=0, color=WHITE, stroke_width=2, tip_length=0.15)
        s3 = X(r"X''=-k^2X\ \Rightarrow\ X=\sin kx", 32).move_to(P2(2.9, 2.0))
        s4 = X(r"\sin ka=0\ \Rightarrow\ k=\frac{n\pi}{a}", 32).move_to(P2(2.9, 0.8))
        s5 = X(r"Y''=k^2Y\ \Rightarrow\ Y=e^{-ky}", 32).move_to(P2(2.9, -0.4))
        s6 = X(r"\Phi=\sum_nA_n\sin\frac{n\pi x}{a}\,e^{-n\pi y/a}", 32).move_to(P2(2.9, -1.8))
        bx = SurroundingRectangle(s6, color=GRNc, buff=0.18, stroke_width=3)
        self.nar("Here is a classic example, a long slot with grounded walls at x equal zero and x equal a. Its floor, at y equal zero, is held at potential V zero. Choose the separation constant so the x part is a sine, which vanishes at x equal zero. Requiring it to vanish at x equal a as well forces k to be n pi over a. The y part is then a decaying exponential, so the potential dies away far up the slot. Any sum of these terms, with arbitrary coefficients, still solves Laplace's equation.",
                 [FadeIn(h), FadeIn(wl), FadeIn(wr), FadeIn(l1), FadeIn(l2), FadeIn(ar), FadeIn(la)],
                 [FadeIn(fl), FadeIn(l3)],
                 FadeIn(s3),
                 FadeIn(s4),
                 FadeIn(s5),
                 [FadeIn(s6), Create(bx)])

    def sc03_fourier(self):
        h = ttl("Fitting the floor with sines")
        ax = Axes(x_range=[0, PI, PI / 2], y_range=[-0.4, 1.5, 0.5], x_length=9.0, y_length=3.0, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(0, 0.55))
        tgt = DashedLine(ax.c2p(0, 1.0), ax.c2p(PI, 1.0), color=GLD, stroke_width=4)
        tl = X(r"V_0", 30, GLD).next_to(ax.c2p(0, 1.0), LEFT, buff=0.15)
        m = ValueTracker(1.0)

        def curve():
            mm = m.get_value()
            def f(x):
                s = 0
                for k in range(0, 30):
                    w = float(np.clip(mm - k, 0, 1))
                    n = 2 * k + 1
                    s += w * 4.0 / (n * PI) * np.sin(n * x)
                return s
            return ax.plot(f, x_range=[0, PI, 0.01], color=PUR, stroke_width=5)

        cv = always_redraw(curve)
        tg1 = tg("each new term sharpens the corners and flattens the plateau", P2(0, -1.8), GREY_B, 24, 10)
        eq = X(r"A_n=\frac{4V_0}{n\pi}\quad(n\ \text{odd}),\qquad A_n=0\quad(n\ \text{even})", 34).move_to(P2(0, -2.7))
        self.nar("The remaining condition is on the floor, where the sum of sines must equal V zero for every x. A constant is not a sine, but a sum of many sines can imitate it. Watch what happens as we add odd harmonics, one at a time. Each new term sharpens the corners and flattens the plateau. The coefficients that make this work are four V zero over n pi, for odd n.",
                 [FadeIn(h), Create(ax), Create(tgt), FadeIn(tl)],
                 [FadeIn(cv)],
                 cont(m.animate.set_value(24.0), 5.0),
                 FadeIn(tg1),
                 FadeIn(eq))

    def sc04_slotmap(self):
        h = ttl("The potential inside the slot")
        W = 3.6
        x0 = -5.6
        yb = -2.7
        wl = Line(P2(x0, yb), P2(x0, 2.7), color=GREY_B, stroke_width=6)
        wr = Line(P2(x0 + W, yb), P2(x0 + W, 2.7), color=GREY_B, stroke_width=6)
        fl = Line(P2(x0, yb), P2(x0 + W, yb), color=GLD, stroke_width=8)
        lv = np.linspace(0.08, 0.95, 10)
        cols = color_gradient([GREY_B, PUR, GLD], len(lv))

        def cmap(N):
            return contours(lambda x, y: slot_phi((x - x0) * PI / W, (y - yb) * PI / W, N), lv, (x0 + 0.02, x0 + W - 0.02), (yb + 0.02, 2.7), cols=cols, w=3, n=160)

        c1 = cmap(1)
        c2 = cmap(3)
        c3 = cmap(39)
        t1 = tg("1 term", P2(3.0, 2.0), GLD, 30, 4)
        t2 = tg("2 terms", P2(3.0, 2.0), GLD, 30, 4)
        t3 = tg("20 terms", P2(3.0, 2.0), GLD, 30, 4)
        t4 = tg("the potential dies away quickly up the slot", P2(3.0, 0.7), GREY_B, 24, 5.4)
        t5 = X(r"e^{-n\pi y/a}", 40).move_to(P2(3.0, -0.6))
        t6 = tg("higher harmonics decay faster, so only the first survives high up", P2(3.0, -1.8), GRNc, 24, 5.4)
        self.nar("Here is the map for the first term alone, and it has the right character. Add the next odd harmonic, and the floor flattens. With twenty terms, the floor is almost exactly at V zero. Notice how quickly the potential dies away up the slot. High in the slot only the first harmonic survives, because higher harmonics decay faster.",
                 [FadeIn(h), FadeIn(wl), FadeIn(wr), FadeIn(fl), Create(c1), FadeIn(t1)],
                 [FadeOut(c1), FadeIn(c2), Transform(t1, t2)],
                 [FadeOut(c2), FadeIn(c3), Transform(t1, t3)],
                 FadeIn(t4),
                 [FadeIn(t5), FadeIn(t6)])

    def sc05_spherical(self):
        h = ttl("Spheres: powers and Legendre polynomials")
        O = P2(-3.8, 0.2)
        rr = 1.5
        circ = Circle(radius=rr, color=GREY_B, stroke_width=4).move_to(O)
        zax = Line(O + DOWN * 2.1, O + UP * 2.3, color=GREY_B, stroke_width=2)
        th = 55 * DEGREES
        pt = O + 1.5 * P2(np.sin(th), np.cos(th))
        rl = Line(O, pt, color=GLD, stroke_width=4)
        arc = Arc(radius=0.7, start_angle=PI / 2, angle=-th, arc_center=O, color=WHITE, stroke_width=3)
        pd = Dot(pt, radius=0.08, color=WHITE)
        lr = X("r", 30).move_to(O + 0.55 * P2(np.sin(th), np.cos(th)) + RIGHT * 0.25 + UP * 0.1)
        lt = X(r"\theta", 28).move_to(O + 0.95 * P2(np.sin(th / 2), np.cos(th / 2)) + UP * 0.05)
        sk = VGroup(circ, zax, rl, arc, pd, lr, lt)
        axs = Axes(x_range=[-1, 1, 0.5], y_range=[-1.1, 1.1, 0.5], x_length=5.0, y_length=3.4, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(-3.6, -0.1))
        pls = VGroup(*[axs.plot(lambda x, l=l: eval_legendre(l, x), x_range=[-1, 1, 0.01], color=c, stroke_width=4) for l, c in zip(range(1, 5), [EC, BC, GRNc, GLD])])
        lg = tg("P₁, P₂, P₃, P₄ against cos θ", P2(-3.6, -2.35), GREY_B, 22, 5)
        e2 = X(r"\Phi=R(r)\,\Theta(\theta)", 36).move_to(P2(3.2, 2.0))
        e3 = X(r"R=r^{l}\quad\text{or}\quad r^{-(l+1)}", 34).move_to(P2(3.2, 0.8))
        e4 = X(r"\Theta=P_l(\cos\theta)", 36).move_to(P2(3.2, -0.4))
        e5 = X(r"\Phi=\sum_l\left(A_lr^l+\frac{B_l}{r^{l+1}}\right)P_l(\cos\theta)", 30).move_to(P2(3.2, -1.8))
        bx = SurroundingRectangle(e5, color=GRNc, buff=0.18, stroke_width=3)
        self.nar("For spheres the natural coordinates are r, theta and phi. If the boundary values do not depend on phi, the product form has a radial part and an angular part. The radial part is a power, r to the l, or r to the minus l plus one. The angular part is a Legendre polynomial of cosine theta, with l a whole number. The general solution is a sum over l, with one coefficient for each radial power.",
                 [FadeIn(h), FadeIn(sk)],
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeOut(sk), Create(axs), Create(pls), FadeIn(lg), FadeIn(e4)],
                 [FadeIn(e5), Create(bx)])

    def sc06_orth(self):
        h = ttl("Orthogonality picks out coefficients")
        ax = Axes(x_range=[-1, 1, 0.5], y_range=[-0.5, 1.1, 0.5], x_length=5.6, y_length=3.2, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(-3.3, 0.0))
        p1p3 = lambda x: eval_legendre(1, x) * eval_legendre(3, x)
        g1 = ax.plot(p1p3, x_range=[-1, 1, 0.01], color=PUR, stroke_width=5)
        xr = float(np.sqrt(0.6))
        a_pos1 = ax.get_area(g1, x_range=[-1, -xr], color=EC, opacity=0.4)
        a_neg = ax.get_area(g1, x_range=[-xr, xr], color=BC, opacity=0.4)
        a_pos2 = ax.get_area(g1, x_range=[xr, 1], color=EC, opacity=0.4)
        lb1 = tg("P₁ · P₃", P2(-3.3, 2.0), GREY_B, 24, 4)
        g2 = ax.plot(lambda x: eval_legendre(3, x) ** 2, x_range=[-1, 1, 0.01], color=PUR, stroke_width=5)
        a2 = ax.get_area(g2, x_range=[-1, 1], color=EC, opacity=0.4)
        lb2 = tg("P₃ · P₃", P2(-3.3, 2.0), GREY_B, 24, 4)
        e1 = X(r"\int_{-1}^{1}P_1P_3\,dx=0", 34).move_to(P2(3.2, 1.8))
        e2 = X(r"\int_{-1}^{1}P_lP_{l'}\,dx=\frac{2}{2l+1}\,\delta_{ll'}", 34).move_to(P2(3.2, 0.5))
        p5 = pill("any one coefficient can be isolated", GLD, 6.2, 0.7, 24).move_to(P2(3.2, -0.8))
        e3 = X(r"A_la^l=\frac{2l+1}{2}\int_{-1}^{1}V(\cos\theta)\,P_l\,d\cos\theta", 28).move_to(P2(3.2, -2.1))
        bx = SurroundingRectangle(e3, color=GRNc, buff=0.18, stroke_width=3)
        self.nar("Fitting the boundary uses orthogonality. Take two different Legendre polynomials, multiply them, and integrate from minus one to one. The positive and negative areas cancel exactly, so the result is zero. Multiply a polynomial by itself, and every area is positive, giving two over two l plus one. This lets us isolate any coefficient. Multiply the boundary condition by P sub l and integrate, and only one term of the sum survives.",
                 FadeIn(h),
                 [Create(ax), Create(g1), FadeIn(lb1)],
                 [FadeIn(a_pos1), FadeIn(a_neg), FadeIn(a_pos2), FadeIn(e1)],
                 [FadeOut(g1), FadeOut(a_pos1), FadeOut(a_neg), FadeOut(a_pos2), FadeOut(lb1), Create(g2), FadeIn(a2), FadeIn(lb2), FadeIn(e2)],
                 FadeIn(p5),
                 [FadeIn(e3), Create(bx)])

    def sc07_hemi(self):
        h = ttl("Example: two hemispheres")
        O = P2(-4.1, 0.9)
        a = 1.3
        top = Arc(radius=a, start_angle=0, angle=PI, arc_center=O, color=BC, stroke_width=8)
        bot = Arc(radius=a, start_angle=PI, angle=PI, arc_center=O, color=EC, stroke_width=8)
        circ = Circle(radius=a, color=GREY_B, stroke_width=2).move_to(O)
        eqt = DashedLine(O + LEFT * (a + 0.3), O + RIGHT * (a + 0.3), color=GREY_B, stroke_width=2)
        lt = X(r"+V", 32, BC).move_to(O + UP * 0.45)
        lb = X(r"-V", 32, EC).move_to(O + DOWN * 0.45)
        pf = pill("regular at the centre", GLD, 4.2, 0.65, 24).move_to(P2(-4.1, -1.3))
        ax = Axes(x_range=[-1, 1, 0.5], y_range=[-1.3, 1.3, 0.5], x_length=6.0, y_length=2.8, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(3.0, 0.7))
        step = VGroup(Line(ax.c2p(-1, -1), ax.c2p(0, -1), color=GLD, stroke_width=4), Line(ax.c2p(0, 1), ax.c2p(1, 1), color=GLD, stroke_width=4), DashedLine(ax.c2p(0, -1), ax.c2p(0, 1), color=GLD, stroke_width=3))
        xl = tg("surface potential against cos θ", P2(3.0, -1.05), GREY_B, 22, 6)
        m = ValueTracker(1.0)
        cv = always_redraw(lambda: ax.plot(lambda x: hemi_surface(x, m.get_value()), x_range=[-1, 1, 0.005], color=PUR, stroke_width=5))
        eq = X(r"\Phi=V\left[\frac{3}{2}\frac{r}{a}P_1-\frac{7}{8}\left(\frac{r}{a}\right)^3P_3+\frac{11}{16}\left(\frac{r}{a}\right)^5P_5-\cdots\right]", 30).move_to(P2(0, -2.4))
        self.nar("Here is a classic problem. A spherical shell of radius a is split along the equator. The upper half is held at plus V, and the lower half at minus V. Inside, the potential must stay finite at the centre, so only the positive powers of r survive. On the surface the sum must reproduce a step, plus V above the equator and minus V below. Only odd l appear, with coefficients three halves, minus seven eighths, eleven sixteenths, and so on. Watch the sum build the step.",
                 [FadeIn(h), FadeIn(circ)],
                 Create(eqt),
                 [FadeIn(top), FadeIn(bot), FadeIn(lt), FadeIn(lb)],
                 FadeIn(pf),
                 [Create(ax), Create(step), FadeIn(xl)],
                 FadeIn(eq),
                 [FadeIn(cv), cont(m.animate.set_value(14.0), 5.0)])

    def sc08_outside(self):
        h = ttl("Outside the shell")
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 1.3, 0.5], x_length=5.4, y_length=3.0, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(-3.4, -0.2))
        inn = ax.plot(lambda r: hemi_axis(r), x_range=[0.0, 0.93, 0.01], color=PUR, stroke_width=5)
        out = ax.plot(lambda r: hemi_axis(r), x_range=[1.07, 4, 0.02], color=PUR, stroke_width=5)
        dip = ax.plot(lambda r: 1.5 / r ** 2, x_range=[1.1, 4, 0.02], color=GLD, stroke_width=3)
        xl = tg("distance along the axis, in units of a", P2(-3.4, -2.2), GREY_B, 22, 5.4)
        mk = DashedLine(ax.c2p(1, 0), ax.c2p(1, 1.2), color=GREY_B, stroke_width=2)
        e1 = X(r"R=r^{-(l+1)}", 36).move_to(P2(3.2, 2.0))
        e2 = X(r"\Phi\to\frac{3V}{2}\frac{a^2}{r^2}\cos\theta", 36).move_to(P2(3.2, 0.7))
        t4 = tg("the potential of a dipole, dominant far away", P2(3.2, -0.5), GLD, 24, 5.6)
        e5 = X(r"-\frac{7V}{8}\frac{a^4}{r^4}P_3", 34).move_to(P2(3.2, -1.5))
        t5 = tg("falls much faster", P2(3.2, -2.3), GREY_B, 24, 5)
        p6 = pill("far away, the lowest surviving term wins", GRNc, 7.4, 0.7, 24).move_to(P2(3.2, -3.1))
        self.nar("Outside the shell, the rule changes. The potential must fall to zero far away, so we keep the negative powers. For the hemispheres, the first surviving term goes like one over r squared. That is the potential of a dipole, and it dominates far from the source. The next term falls like one over r to the fourth, and fades much faster. Far from any localised source, the lowest surviving term wins, which is the idea behind the next lecture.",
                 [FadeIn(h), Create(ax), Create(inn), Create(mk), FadeIn(xl)],
                 FadeIn(e1),
                 [Create(out), FadeIn(e2)],
                 [Create(dip), FadeIn(t4)],
                 [FadeIn(e5), FadeIn(t5)],
                 FadeIn(p6))

    def sc09_cyl(self):
        h = ttl("Cylinders: Bessel functions")
        ax = Axes(x_range=[0, 10, 2], y_range=[-0.6, 1.1, 0.5], x_length=6.0, y_length=3.0, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(-3.3, 0.5))
        g0 = ax.plot(lambda x: j0(x), x_range=[0, 10, 0.02], color=PUR, stroke_width=5)
        g1 = ax.plot(lambda x: j1(x), x_range=[0, 10, 0.02], color=GRNc, stroke_width=4)
        l0 = X(r"J_0", 30, PUR).move_to(ax.c2p(0.7, 1.0))
        l1 = X(r"J_1", 30, GRNc).move_to(ax.c2p(1.7, 0.8))
        zs = [2.405, 5.520, 8.654]
        zd = VGroup(*[Dot(ax.c2p(z, 0), radius=0.09, color=GLD) for z in zs])
        e1 = X(r"\Phi\propto\cos m\phi\ \text{or}\ \sin m\phi", 30).move_to(P2(3.2, 2.2))
        e2 = X(r"R=J_m(k\rho)", 34).move_to(P2(3.2, 1.2))
        e5 = X(r"J_0(ka)=0:\ ka=2.405,\ 5.520,\ 8.654", 28).move_to(P2(3.2, 0.1))
        d1 = VGroup(Circle(radius=0.85, color=GREY_B, stroke_width=3).set_fill(PUR, 0.5)).move_to(P2(1.9, -1.8))
        d2 = VGroup(Circle(radius=0.85, color=GREY_B, stroke_width=3).set_fill(GRNc, 0.5), Circle(radius=0.85 * 2.405 / 5.520, color=GREY_B, stroke_width=2).set_fill(PUR, 0.5)).move_to(P2(4.6, -1.8))
        dl1 = tg("first zero", P2(1.9, -3.0), GREY_B, 22, 3)
        dl2 = tg("second zero", P2(4.6, -3.0), GREY_B, 22, 3)
        self.nar("For cylinders, the angle part is a sine or cosine of m phi. The radial part obeys Bessel's equation, and its solutions are Bessel functions, J sub m of k rho. They look like waves that fade slowly as rho grows. A grounded wall at rho equals a requires that J vanish there, so k a must be a zero of J sub m. For m equal zero, the first zero is at about two point four. Each zero gives one pattern, in the same way that a drum has one pattern per zero.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 [Create(ax), Create(g0), Create(g1), FadeIn(l0), FadeIn(l1)],
                 FadeIn(zd),
                 FadeIn(e5),
                 [FadeIn(d1), FadeIn(d2), FadeIn(dl1), FadeIn(dl2)])

    def sc10_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("choose coordinates in which the boundary is a constant surface", GLD, 10.4, 0.7, 24),
                    pill("planes: sines and exponentials", EC, 10.4, 0.7, 24),
                    pill("spheres: powers of r and Legendre polynomials", PHI, 10.4, 0.7, 24),
                    pill("cylinders: Bessel functions", GRNc, 10.4, 0.7, 24),
                    pill("orthogonality of each family gives the coefficients", GLD, 10.4, 0.7, 24)).arrange(DOWN, buff=0.28).move_to(P2(0, 0.25))
        ps = with_icons(ps, ['region', 'sine', 'legendre', 'bessel', 'one'])
        nx = pill("next: what a distant observer sees, the multipole expansion", GLD, 10.4, 0.7, 24).move_to(P2(0, -3.0))
        self.nar("To summarise, choose coordinates in which the boundary is a constant surface. Planes lead to sines and exponentials. Spheres lead to powers of r and Legendre polynomials. Cylinders lead to Bessel functions. Orthogonality of each family gives the coefficients. Next time we ask what a distant observer sees, which is the multipole expansion.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(ps[4]),
                 FadeIn(nx))

    def sc99_end(self):
        self.end_card("Lecture 5", "The electric multipole expansion")
