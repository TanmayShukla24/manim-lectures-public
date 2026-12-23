from ph import *
from scipy.special import j0, eval_legendre


def charge(pos, q=1, r=0.22):
    return chg(np.array([pos[0], pos[1], 0.0]), q, r)


def eq_row(tex, fs=34):
    return X(tex, fs)


class Lecture0(PH):
    def sc00_title(self):
        self.title_card("Lecture 0", "The course in one picture")

    def sc01_hook(self):
        pills = VGroup(pill("a light switch", EC, 3.2), pill("a radio signal", GRNc, 3.2), pill("a photo sent worldwide", RHO, 4.4)).arrange(RIGHT, buff=0.35).shift(UP * 0.3)
        q0 = P2(0, 0.2)
        T = ValueTracker(0)
        q = always_redraw(lambda: charge(q0 + UP * 0.22 * np.sin(6 * T.get_value()) * (1 if T.get_value() > 0 else 0)))
        rad = VGroup(*[arr(q0 + 0.45 * np.array([np.cos(a), np.sin(a), 0]), q0 + 2.7 * np.array([np.cos(a), np.sin(a), 0]), EC, 3, 0.2).set_opacity(0.6) for a in np.linspace(0, TAU, 12, endpoint=False)])

        def rings():
            t = T.get_value();
            g = VGroup()
            for k in range(6):
                r = (t - 0.8 * k) * 1.1
                if 0.3 < r < 3.8:
                    g.add(Circle(radius=r, color=GLD, stroke_width=3, stroke_opacity=max(0, 1 - r / 3.8)).move_to(q0))
            return g

        rg = always_redraw(rings)
        self.add(rg)
        words = VGroup(tg("light", q0 + RIGHT * 3.6 + UP * 1.5, GLD, 26), tg("radio", q0 + LEFT * 3.6 + UP * 1.5, GRNc, 26), tg("wifi", q0 + RIGHT * 3.6 + DOWN * 1.7, EC, 26))
        bot = VGroup(pill("how fields are made", EC, 3.7), pill("how they meet matter", RHO, 4.1), pill("how they travel", GRNc, 3.4)).arrange(RIGHT, buff=0.3).shift(DOWN * 3.0)
        self.nar("Every time you switch on a light, tune a radio, or send a photograph across the world, you are using one small set of ideas. That set of ideas is classical electrodynamics, and it starts with a single object, an electric charge. A charge fills the space around it with an electric field, a push or a pull waiting for another charge to arrive. Now shake the charge. The change cannot be felt far away at once, so a ripple spreads outward at a fixed speed. That ripple is light, and a radio wave, and every signal you have ever received. This course is about how those fields are made, how they behave around metals and glass, and how they travel.",
                 LaggedStart(*[FadeIn(p) for p in pills], lag_ratio=0.5),
                 [FadeOut(pills), FadeIn(q)],
                 Create(rad),
                 [FadeOut(rad), cont(T.animate.set_value(4.5), 4.5)],
                 still(),
                 FadeIn(words),
                 LaggedStart(*[FadeIn(p) for p in bot], lag_ratio=0.4))

    def sc02_maxwell(self):
        h = ttl("Maxwell's equations")
        ys = [2.25, 1.0, -0.25, -1.5, -2.75]
        X0 = -3.9

        def icon_gauss():
            c = VGroup(*[arr(0.28 * np.array([np.cos(a), np.sin(a), 0]), 0.7 * np.array([np.cos(a), np.sin(a), 0]), EC, 3, 0.14) for a in np.linspace(0, TAU, 8, endpoint=False)])
            return VGroup(c, charge((0, 0), 1, 0.2))

        def icon_nomono():
            e = Ellipse(width=1.5, height=0.8, color=BC, stroke_width=4)
            t = Triangle(color=BC, fill_opacity=1, stroke_width=0).scale(0.1).rotate(-PI / 2).move_to(e.get_top())
            m = Rectangle(width=0.7, height=0.22, color=WHITE, stroke_width=2).set_fill(GREY_D, 1)
            return VGroup(e, t, m)

        def icon_faraday():
            lp = Circle(radius=0.45, color=EC, stroke_width=4).shift(RIGHT * 0.3)
            m = Rectangle(width=0.6, height=0.35, color=WHITE, stroke_width=2).set_fill(BC, 0.6).shift(LEFT * 0.55)
            a = arr(LEFT * 0.25 + DOWN * 0.45, RIGHT * 0.0 + DOWN * 0.45, WHITE, 3, 0.14)
            return VGroup(lp, m, a)

        def icon_ampere():
            w = Line(DOWN * 0.7, UP * 0.7, color=GLD, stroke_width=6)
            c = Ellipse(width=1.5, height=0.5, color=BC, stroke_width=3).shift(UP * 0.15)
            return VGroup(w, c)

        def icon_lorentz():
            d = charge((0, 0), 1, 0.2)
            v = arr(RIGHT * 0.3, RIGHT * 0.95, WHITE, 3, 0.14)
            f = arr(UP * 0.3, UP * 0.85, GLD, 3, 0.14)
            return VGroup(d, v, f)

        icons = [icon_gauss(), icon_nomono(), icon_faraday(), icon_ampere(), icon_lorentz()]
        eqs = [X(r"\nabla\cdot\mathbf{E}=\frac{\rho}{\epsilon_0}", 36), X(r"\nabla\cdot\mathbf{B}=0", 36), X(r"\nabla\times\mathbf{E}=-\frac{\partial\mathbf{B}}{\partial t}", 36)]
        e4a = X(r"\nabla\times\mathbf{B}=\mu_0\mathbf{J}", 34)
        e4b = X(r"+\,\mu_0\epsilon_0\frac{\partial\mathbf{E}}{\partial t}", 34)
        e4 = VGroup(e4a, e4b).arrange(RIGHT, buff=0.18)
        eqs.append(e4)
        eqs.append(X(r"\mathbf{F}=q\left(\mathbf{E}+\mathbf{v}\times\mathbf{B}\right)", 34))
        labels = ["charge makes field", "no magnetic charges", "changing B circulates E", "current and changing E circulate B", "force on a moving charge"]
        rows = []
        for i in range(5):
            ic = icons[i].move_to(P2(-5.6, ys[i]))
            eq = eqs[i].move_to(P2(X0, ys[i]), aligned_edge=LEFT)
            lb = Text(wrap(labels[i], 4.2, 22), font_size=22, color=GREY_B).move_to(P2(4.8, ys[i]))
            rows.append(VGroup(ic, eq, lb))
        box = SurroundingRectangle(e4b, color=GLD, buff=0.1)
        self.nar("In the eighteen sixties, James Clerk Maxwell collected everything known about electricity and magnetism into four equations. The first says that electric charge is the source of electric field. The second says there are no magnetic charges, so magnetic field lines never begin or end. The third says a changing magnetic field makes a circulating electric field, which is how a generator works. The fourth says a current makes a circulating magnetic field. Maxwell added the second term himself, a changing electric field, and it turned out to predict light. Add one more rule, the Lorentz force, which says how fields push on charges, and you have all of classical electromagnetism.",
                 Write(h), [FadeIn(rows[0][0]), FadeIn(rows[0][1]), FadeIn(rows[0][2])], [FadeIn(rows[1][0]), FadeIn(rows[1][1]), FadeIn(rows[1][2])], [FadeIn(rows[2][0]), FadeIn(rows[2][1]), FadeIn(rows[2][2])], [FadeIn(rows[3][0]), FadeIn(e4a), FadeIn(rows[3][2])], [FadeIn(e4b), Create(box)], [FadeIn(rows[4][0]), FadeIn(rows[4][1]), FadeIn(rows[4][2])])

    def sc03_hard(self):
        h1 = Text("four equations fit on one slide", font_size=30, color=GREY_B).shift(UP * 3.0)
        h2 = Text("but writing an equation is not solving it", font_size=30, color=REDc).shift(UP * 2.4)
        xs = [-4.5, 0.0, 4.5]
        heads = [Text(t, font_size=30, color=c).move_to(P2(x, 1.5)) for t, c, x in [("boundaries", EC, xs[0]), ("matter", GLD, xs[1]), ("time", GRNc, xs[2])]]
        # boundaries picture: charge above a grounded plate, field lines (valid: image pair)
        pc = 0.0;
        cx = xs[0];
        yp = -1.45
        qpos = np.array([cx, yp + 1.5, 0]);
        ipos = np.array([cx, yp - 1.5, 0])
        F = coul_field([(qpos, 1), (ipos, -1)])
        plate = Line(P2(cx - 1.9, yp), P2(cx + 1.9, yp), color=GREY_B, stroke_width=8)
        lines = VGroup()
        for a in np.linspace(0.0, TAU, 10, endpoint=False):
            p0 = qpos + 0.25 * np.array([np.cos(a - 0), np.sin(a - 0), 0])
            pts = stream(F, p0, step=0.06, nmax=300, stop=lambda p: p[1] <= yp, box=(cx - 2.0, cx + 2.0, yp - 0.1, 0.9))
            lines.add(poly_line(pts, EC, 3, 3))
        qd = charge(qpos, 1, 0.2)
        # shift lines to the visible upper half only: lines starting downward end at plate
        pic1 = VGroup(plate, lines, qd)
        # matter: slab with dipoles
        slab = Rectangle(width=3.0, height=2.0, color=GLD, stroke_width=3).set_fill(GLD, 0.08).move_to(P2(xs[1], -1.0))
        dips = VGroup()
        for i in range(4):
            for j in range(3):
                c = P2(xs[1] - 1.05 + i * 0.7, -1.0 - 0.6 + j * 0.6)
                dips.add(VGroup(Dot(c + LEFT * 0.14 + UP * 0.0, radius=0.07, color=BLUEc), Dot(c + RIGHT * 0.14, radius=0.07, color=REDc)))
        pic2 = VGroup(slab, dips)
        # time: travelling wave
        ax = Line(P2(xs[2] - 2.0, -1.0), P2(xs[2] + 2.0, -1.0), color=GREY_D, stroke_width=2)
        wave = ParametricFunction(lambda t: P2(xs[2] - 2.0 + t, -1.0 + 0.7 * np.sin(2.4 * t)), t_range=[0, 4.0], color=GRNc, stroke_width=4)
        ar = arr(P2(xs[2] - 0.3, -2.3), P2(xs[2] + 1.2, -2.3), WHITE, 3, 0.2)
        pic3 = VGroup(ax, wave, ar)
        self.nar("If the equations fit on one slide, why is there a whole course? Because writing an equation is not solving it. Real problems have boundaries. A charge near a metal plate must have field lines that meet the metal at right angles. Then there is matter. Glass and water respond to the fields they feel, and that response changes the field. And there is time. When things change, the fields turn into waves that carry energy through empty space. Each of these three needs its own set of ideas, and they make up the three parts of this course.",
                 FadeIn(h1), FadeIn(h2), FadeIn(heads[0]), Create(pic1),
                 FadeIn(heads[1]), FadeIn(pic2), FadeIn(heads[2]), Create(pic3), still())

    def sc04_image(self):
        h = ttl("A hint of what is coming")
        yp = -1.0;
        xl = -3.3;
        xr = 3.3
        qpos = lambda x: np.array([x, yp + 2.0, 0.0])
        ipos = lambda x: np.array([x, yp - 2.0, 0.0])
        plate = Line(P2(xl - 2.6, yp), P2(xl + 2.6, yp), color=GREY_B, stroke_width=9)
        platelbl = tg("grounded metal plate", P2(xl, yp - 0.5), GREY_B, 22, 4)
        Fl = coul_field([(qpos(xl), 1), (ipos(xl), -1)])
        Fr = coul_field([(qpos(xr), 1), (ipos(xr), -1)])
        seeds = np.linspace(0.2, TAU - 0.2, 9)

        def lines(F, cx, up_only):
            g = VGroup()
            for a in seeds:
                p0 = qpos(cx) + 0.28 * np.array([np.cos(a), np.sin(a), 0])
                st = (lambda p: p[1] <= yp) if up_only else (lambda p: np.linalg.norm(p - ipos(cx)) < 0.25)
                pts = stream(F, p0, step=0.07, nmax=260, stop=st, box=(cx - 2.6, cx + 2.6, -3.0, 2.1))
                if len(pts) > 4: g.add(poly_line(pts, EC, 3, 3))
            return g

        ll = lines(Fl, xl, True)
        lr = lines(Fr, xr, False)
        dash = DashedLine(P2(xr - 2.6, yp), P2(xr + 2.6, yp), color=GREY_B, stroke_width=3)
        t1 = Text("real problem", font_size=26, color=WHITE).move_to(P2(xl, 2.45))
        t2 = Text("imagined problem", font_size=26, color=WHITE).move_to(P2(xr, 2.45))
        up_r = VGroup(*[m for m in lr if m.get_center()[1] > yp])
        low_r = VGroup(*[m for m in lr if m.get_center()[1] <= yp])
        same = tg("above the line the two fields are identical", P2(0, -3.35), GLD, 24, 10)
        self.nar("Here is a hint of what is coming. On the left, a charge sits above a grounded metal plate. The metal rearranges its own charges until the field above it is exactly what the equations demand. On the right, there is no plate at all, only a second charge of opposite sign placed at the mirror image. Above the dashed line, the two fields are identical. That trick, and the theorem that says it must work, are the subject of lectures two and three.",
                 [FadeIn(h), FadeIn(t1), FadeIn(t2)],
                 [FadeIn(plate), FadeIn(charge(qpos(xl), 1, 0.2)), FadeIn(platelbl)],
                 Create(ll),
                 [FadeIn(charge(qpos(xr), 1, 0.2)), FadeIn(charge(ipos(xr), -1, 0.2)), Create(dash)],
                 [Create(lr)],
                 FadeIn(same))

    def sc05_map(self):
        h = ttl("The road map")
        acts = [
            ("I  Electrostatics", EC, ["potentials", "Green fn", "images", "Laplace", "multipoles"], [-2.5, -0.55, 1.4, 3.35, 5.3]),
            ("II  Matter, magnetism", RHO, ["dielectrics", "boundaries", "dipoles", "Ampère"], [-2.5, 0.0, 2.5, 5.0]),
            ("III  Energy", GRNc, ["Poynting", "stress"], [-2.5, 0.0]),
            ("IV  Waves", PUR, ["in vacuum", "polarization", "Fresnel", "conductors"], [-2.5, 0.0, 2.5, 5.0]),
            ("V  Radiation", BC, ["antennas", "scattering", "waveguides"], [-2.5, 0.0, 2.5]),
        ]
        ys = [2.3, 1.1, -0.1, -1.3, -2.5]
        groups = []
        for (name, col, st, xs), y in zip(acts, ys):
            lab = Text(name, font_size=24, color=col).move_to(P2(-6.5, y), aligned_edge=LEFT)
            line = Line(P2(xs[0], y), P2(xs[-1], y), color=col, stroke_width=6) if len(xs) > 1 else VGroup()
            dots = VGroup(*[Dot(P2(x, y), radius=0.14, color=WHITE).set_stroke(col, 4) for x in xs])
            txt = VGroup(*[Text(s, font_size=20, color=GREY_B).move_to(P2(x, y - 0.42)) for s, x in zip(st, xs)])
            groups.append(VGroup(lab, line, dots, txt))
        self.nar("Here is the road map, in five acts, following the topics of your course handout. Act one is electrostatics: potentials, Green functions, images, separation of variables, and multipole expansions. Act two brings in matter and magnetism: dielectrics, magnetic boundary problems, magnetic dipoles, and Ampère's law in media. Act three is energy and momentum, carried by the fields themselves, through the Poynting vector and the stress tensor. Act four is waves: in vacuum and in materials, their polarization, reflection at interfaces, and propagation inside conductors. Act five is radiation and guides: antennas, scattering of light by small objects, and waveguides.",
                 Write(h), LaggedStart(*[FadeIn(m) for m in groups[0]], lag_ratio=0.25), LaggedStart(*[FadeIn(m) for m in groups[1]], lag_ratio=0.25), LaggedStart(*[FadeIn(m) for m in groups[2]], lag_ratio=0.25), LaggedStart(*[FadeIn(m) for m in groups[3]], lag_ratio=0.25), LaggedStart(*[FadeIn(m) for m in groups[4]], lag_ratio=0.25))

    def sc06_calc(self):
        h = ttl("Three tools: vector calculus")
        # divergence picture
        c1 = P2(-3.6, 0.2)
        src = VGroup(*[arr(c1 + 0.35 * np.array([np.cos(a), np.sin(a), 0]), c1 + 1.3 * np.array([np.cos(a), np.sin(a), 0]), EC, 4, 0.2) for a in np.linspace(0, TAU, 10, endpoint=False)])
        dv = Text("divergence: spreads out from a point?", font_size=22, color=EC).move_to(P2(-3.6, -1.9))
        c2 = P2(3.6, 0.2)
        sw = VGroup(*[arr(c2 + 1.0 * np.array([np.cos(a), np.sin(a), 0]), c2 + 1.0 * np.array([np.cos(a + 0.5), np.sin(a + 0.5), 0]), BC, 4, 0.2) for a in np.linspace(0, TAU, 8, endpoint=False)])
        sw2 = VGroup(*[arr(c2 + 0.5 * np.array([np.cos(a), np.sin(a), 0]), c2 + 0.5 * np.array([np.cos(a + 0.7), np.sin(a + 0.7), 0]), BC, 3, 0.15) for a in np.linspace(0, TAU, 5, endpoint=False)])
        cv = Text("curl: circulates around a point?", font_size=22, color=BC).move_to(P2(3.6, -1.9))
        eF = X(r"\nabla\cdot\mathbf{F}\qquad\nabla\times\mathbf{F}", 36).move_to(P2(0, 2.4))
        surf = Circle(radius=1.6, color=GLD, stroke_width=3).move_to(c1)
        loop = Circle(radius=1.5, color=GLD, stroke_width=3).move_to(c2)
        g1 = tg("Gauss: spreading inside a closed surface = flux out through it", P2(-3.6, -2.9), GLD, 22, 6.2)
        g2 = tg("Stokes: circulation inside a loop = circulation along it", P2(3.6, -2.9), GLD, 22, 6.2)
        self.nar("Three tools will appear again and again. The first is vector calculus. Divergence measures how much a field spreads out from a point. Curl measures how much it circulates around one. Two theorems, named after Gauss and Stokes, turn these local measures into statements about whole surfaces and loops.",
                 Write(h), Write(eF), [Create(src), FadeIn(dv)], [Create(sw), Create(sw2), FadeIn(cv)],
                 [Create(surf), Create(loop), FadeIn(g1), FadeIn(g2)])

    def sc07_super(self):
        h = ttl("Three tools: superposition")
        a = np.array([-2.6, 0.2, 0.0]);
        b = np.array([2.6, 0.2, 0.0])
        box = (-6.4, 6.4, -2.5, 2.5)
        FA = coul_field([(a, 1)]);
        FB = coul_field([(b, 1)]);
        FT = coul_field([(a, 1), (b, 1)])

        def fl(F, c, n=10, col=EC, w=3, off=0.0):
            g = VGroup()
            for ang in np.linspace(0, TAU, n, endpoint=False) + off:
                p0 = c + 0.27 * np.array([np.cos(ang), np.sin(ang), 0])
                g.add(poly_line(stream(F, p0, step=0.08, nmax=170, box=box), col, w, 3))
            return g

        LA = fl(FA, a, 10, EC, 3, 0.1)
        LB = fl(FB, b, 10, BC, 3, 0.1)
        LT = VGroup(fl(FT, a, 10, WHITE, 4, 0.1), fl(FT, b, 10, WHITE, 4, 0.1))
        e1 = X(r"\mathbf{E}=\mathbf{E}_1+\mathbf{E}_2", 42).move_to(P2(0, 2.85))
        qa = charge(a, 1, 0.25);
        qb = charge(b, 1, 0.25)
        cloud = VGroup(*[Dot(P2(-3.2 + 0.32 * i, -2.95 + 0.12 * np.sin(i)), radius=0.05, color=GLD) for i in range(21)])
        ct = tg("a cloud of charge is the same idea with infinitely many pieces", P2(0, -3.4), GLD, 22, 12)
        self.nar("The second tool is superposition. The equations are linear, so the field of two charges is just the sum of the field of each. Blue shows the first charge's field alone, red the second's alone, and white their sum. A continuous cloud of charge is the same idea, with infinitely many tiny pieces.",
                 [Write(h), Write(e1)], [FadeIn(qa), FadeIn(qb), Create(LA), Create(LB)],
                 [LA.animate.set_stroke(opacity=0.25), LB.animate.set_stroke(opacity=0.25), Create(LT)], [FadeIn(cloud), FadeIn(ct)])

    def sc08_expand(self):
        h = ttl("Three tools: special functions")
        ax = Axes(x_range=[0, 6.3, 1], y_range=[-1.5, 1.5, 1], x_length=9.0, y_length=2.6, axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to(P2(0, 1.0))
        sq = VGroup(Line(ax.c2p(0, 1), ax.c2p(PI, 1), color=GREY_B, stroke_width=3), Line(ax.c2p(PI, -1), ax.c2p(2 * PI, -1), color=GREY_B, stroke_width=3))

        def partial(n):
            return ax.plot(lambda x: sum(4 / np.pi * np.sin(k * x) / k for k in range(1, n + 1, 2)), x_range=[0.02, 6.26], color=PHI, stroke_width=4, use_smoothing=False)

        c1 = partial(1)
        c3 = partial(3);
        c9 = partial(9);
        c25 = partial(25)
        lab = Text("a sum of sines", font_size=24, color=PHI).move_to(P2(0, -0.75))
        # three small plots
        def mini(f, xr, yr, col, cx, name):
            a = Axes(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1], x_length=3.2, y_length=1.6, axis_config={"color": GREY_D, "stroke_width": 2, "include_ticks": False}).move_to(P2(cx, -2.3))
            c = a.plot(f, x_range=xr, color=col, stroke_width=4)
            t = Text(name, font_size=22, color=col).next_to(a, DOWN, buff=0.12)
            return VGroup(a, c, t)

        m1 = mini(lambda x: eval_legendre(3, x), (-1, 1), (-1.1, 1.1), BLUEc, -4.6, "Legendre")
        m2 = mini(lambda x: np.sin(3 * x), (0, 3.14), (-1.2, 1.2), GRNc, -0.0, "sines")
        m3 = mini(lambda x: j0(x), (0, 10), (-0.5, 1.1), GLD, 4.6, "Bessel")
        self.nar("The third tool is expansion in special functions. Any boundary pattern can be built by adding simple waves, the way a chord is a sum of pure notes. Watch a square pattern emerge as more waves are added. Spherical problems use Legendre polynomials. Boxes use sines and cosines. Round problems use Bessel functions. Choose the set that fits the geometry, and the boundary conditions fix how much of each to add.",
                 Write(h), [Create(ax), Create(sq)], [Create(c1), FadeIn(lab)],
                 cont(Transform(c1, c25), 4.5), FadeIn(m1), FadeIn(m2), FadeIn(m3), still())

    def sc09_potentials(self):
        h = ttl("Potentials run through everything")
        qa = np.array([-4.8, 0.0, 0.0]);
        qb = np.array([-1.6, 0.0, 0.0])
        f = lambda X, Y: coul_pot([(qa, 1), (qb, -1)])(X, Y)
        lv = [-3, -2, -1.2, -0.6, -0.25, 0.25, 0.6, 1.2, 2, 3]
        con = contours(f, lv, (-6.5, 0.4), (-2.9, 2.9), PHI, 2.5, 0.9, n=170)
        F = coul_field([(qa, 1), (qb, -1)])
        arrows = field_arrows(F, [(-3.2, 1.6), (-3.2, -1.6), (-2.0, 2.2), (-4.4, 2.2), (-5.8, 1.0), (-0.4, 1.2), (-5.8, -1.0), (-0.4, -1.2)], EC, 0.55, 4)
        e1 = X(r"\mathbf{E}=-\nabla\Phi", 46).move_to(P2(3.6, 2.0))
        t0 = tg("each contour line: one value of the potential", P2(-3.2, -3.25), GREY_B, 22, 8)
        tm = Text("magnetism", font_size=24, color=BC).move_to(P2(3.6, -0.3))
        t1 = tg("3 unknown components become 1 unknown function", P2(3.6, 0.85), GREY_B, 24, 5.6)
        e2 = X(r"\mathbf{B}=\nabla\times\mathbf{A}", 46).move_to(P2(3.6, -1.0))
        t2 = tg("potentials are not unique: that freedom is useful", P2(3.6, -2.2), GLD, 24, 5.6)
        ca = charge(qa, 1, 0.2);
        cb = charge(qb, -1, 0.2)
        self.nar("One idea will run quietly through the whole course: potentials. In electrostatics the electric field has no curl, so it can be written as minus the gradient of one scalar function, the potential. Picture the potential as the height of a landscape. The field points downhill, and it is strongest where the contour lines crowd together. Instead of juggling three components of the field, we solve for one function. Magnetism has its own version. Since magnetic field lines never begin or end, the magnetic field is the curl of a vector potential. And there is freedom in how these potentials are chosen, which we will use to simplify hard problems.",
                 [Write(h), Create(con), FadeIn(ca), FadeIn(cb)], Write(e1), FadeIn(t0), Create(arrows), FadeIn(t1), FadeIn(tm), Write(e2), FadeIn(t2))

    def sc10_howto(self):
        h = ttl("How the series works")
        ps = VGroup(pill("intuition", EC, 2.8, 0.9, 26), pill("derivation", RHO, 2.8, 0.9, 26), pill("example", GRNc, 2.8, 0.9, 26), pill("recap", PUR, 2.8, 0.9, 26)).arrange(RIGHT, buff=0.55).shift(UP * 2.2)
        ars = VGroup(*[arr(ps[i].get_right(), ps[i + 1].get_left(), GREY_B, 3, 0.16) for i in range(3)])
        sub = ["a picture before any symbols", "one step at a time", "see the method run", "keep the main points"]
        st = VGroup(*[tg(s, ps[i].get_center() + DOWN * 0.85, GREY_B, 20, 2.8) for i, s in enumerate(sub)])
        goals = VGroup(pill("solve boundary value problems", EC, 8.0, 0.7, 24), pill("find fields of any localized source from far away", RHO, 8.0, 0.7, 24), pill("predict how waves travel, reflect and radiate", GRNc, 8.0, 0.7, 24)).arrange(DOWN, buff=0.2).move_to(P2(0, -1.25))
        goal_h = Text("By the end you can", font_size=24, color=GREY_B).move_to(P2(0, 0.45))
        nx = pill("Next: Maxwell's equations and the potentials", PUR, 9.5, 0.8, 26).move_to(P2(0, -3.2))
        self.nar("Each lecture in this series follows the same rhythm. First the intuition, a picture before any symbols. Then the derivation, one step at a time. Then a worked example, to see the method run. And a short recap, so the main points stay with you. By the end of the course, you should be able to solve boundary value problems by images, by Green functions, and by series. You should be able to find the fields of any localized charge or current from far away. And you should be able to predict how waves travel, reflect and radiate. In the next lecture we begin properly, with Maxwell's equations and the potentials. See you there.",
                 Write(h), [FadeIn(ps[0]), FadeIn(st[0])], [FadeIn(ps[1]), Create(ars[0]), FadeIn(st[1])], [FadeIn(ps[2]), Create(ars[1]), FadeIn(st[2])], [FadeIn(ps[3]), Create(ars[2]), FadeIn(st[3])],
                 [FadeIn(goal_h), FadeIn(goals[0])], FadeIn(goals[1]), FadeIn(goals[2]), FadeIn(nx), still())

    def sc99_end(self):
        self.end_card("Lecture 1", "Maxwell's equations and the potentials")
