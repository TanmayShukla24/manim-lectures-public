from ph import *


def charge(pos, q=1, r=0.22):
    return chg(np.array([pos[0], pos[1], 0.0]), q, r)


def row(*m, buff=0.16):
    return VGroup(*m).arrange(RIGHT, buff=buff)


def pair_lines(cx, qy, iy, py, n=10, stop_plane=False, box=(-6.3, -0.3, -2.7, 2.6), col=EC):
    """field lines of +1 at (cx,qy) and -1 at (cx,iy); mirror plane at py"""
    F = coul_field([(P2(cx, qy), 1.0), (P2(cx, iy), -1.0)])
    g = VGroup()
    for a in np.linspace(0.3, TAU + 0.3, n, endpoint=False):
        p0 = P2(cx + 0.3 * np.cos(a), qy + 0.3 * np.sin(a))

        def stop(p):
            if stop_plane and p[1] < py:
                return True
            return np.linalg.norm(p - P2(cx, iy)) < 0.2

        pts = stream(F, p0, 0.07, 320, stop, box)
        if len(pts) > 4:
            g.add(poly_line(pts, col, 3, 3))
    return g


class Lecture3(PH):
    def sc00_title(self):
        self.title_card("Lecture 3", "The method of images")

    def sc00b_recap(self):
        h = ttl("Last time")
        l1 = X(r"\nabla^2\Phi=-\frac{\rho}{\epsilon_0}\ \ \text{in}\ V", 40).move_to(P2(0, 1.5))
        l2 = X(r"G_D=\frac{1}{4\pi\epsilon_0|\mathbf{r}-\mathbf{r}'|}+F,\qquad G_D=0\ \text{on}\ S", 36).move_to(P2(0, 0.2))
        p = pill("today: finding F without any hard mathematics", GLD, 8.2).move_to(P2(0, -2.4))
        u = pill("unique: a guess that fits is the answer", GRNc, 7.6).move_to(P2(0, -1.1))
        self.nar("Last time we met boundary value problems. The Dirichlet Green function is the Coulomb potential plus a correction F, chosen to vanish on the surface. We also proved the solution unique, so any guess that satisfies the conditions is the answer. Today we find F with a trick that needs almost no mathematics.",
                 [FadeIn(h), FadeIn(l1)],
                 FadeIn(l2),
                 FadeIn(u),
                 FadeIn(p))

    def sc01_idea(self):
        h = ttl("The idea: replace the plate")
        py = -0.2
        qy = 1.0
        iy = -1.4
        cL, cR = -3.3, 3.3
        plate = Rectangle(width=5.6, height=0.16, color=GREY_B, stroke_width=2).set_fill(GREY_D, 1).move_to(P2(cL, py - 0.08))
        qL = charge((cL, qy), 1, 0.2)
        ind = VGroup(*[Text("−", font_size=24, color=EC).move_to(P2(cL + dx, py + 0.22)) for dx in np.linspace(-2.4, 2.4, 9)])
        linesL = pair_lines(cL, qy, iy, py, 10, True, (-6.3, -0.3, py - 0.01, 2.0))
        mirror = DashedLine(P2(cR - 2.8, py), P2(cR + 2.8, py), color=GREY_B, stroke_width=2)
        qR = charge((cR, qy), 1, 0.2)
        iR = charge((cR, iy), -1, 0.2)
        linesR = pair_lines(cR, qy, iy, py, 10, False, (0.3, 6.3, -2.7, 2.0))
        fict = Rectangle(width=5.6, height=2.4, color=GREY_D, stroke_width=0).set_fill(BG, 0.65).move_to(P2(cR, py - 1.2))
        fl = tg("fictitious", P2(cR + 1.6, -2.35), GREY_B, 22, 3)
        tl = tg("real problem", P2(cL, -2.9), GREY_B, 24, 4)
        tr = tg("image problem", P2(cR, -2.9), GREY_B, 24, 4)
        un = pill("unique: Poisson's equation above, zero on the plane", GLD, 9.6, 0.7, 24).move_to(P2(0, 2.55))
        self.nar("Take a point charge above a grounded metal plate. The plate carries an induced charge that we do not know, which is what makes the problem hard. Its field lines end on that charge, meeting the plate at right angles. The method of images removes the plate, and puts an opposite charge at the mirror position. Above the mirror plane, the field lines are exactly the same as before. Below the plane the picture is fictitious, but we never look there. Uniqueness guarantees the answer, since the potential obeys Poisson's equation above the plane and is zero on it.",
                 [FadeIn(h), FadeIn(plate), FadeIn(qL), FadeIn(tl)],
                 FadeIn(ind),
                 Create(linesL),
                 [FadeIn(mirror), FadeIn(qR), FadeIn(iR), FadeIn(tr)],
                 Create(linesR),
                 [FadeIn(fict), FadeIn(fl)],
                 FadeIn(un))

    def sc02_potential(self):
        h = ttl("The potential, in one line")
        cx = -3.4
        py = -0.4
        qy = 1.2
        iy = -2.0
        plane = Line(P2(-6.2, py), P2(-0.6, py), color=GREY_B, stroke_width=5)
        qa = charge((cx, qy), 1, 0.2)
        ia = charge((cx, iy), -1, 0.2).set_opacity(0.6)
        dl = DashedLine(P2(cx, py), P2(cx, qy), color=WHITE, stroke_width=2)
        dt = X("d", 30).next_to(dl, RIGHT, buff=0.1)
        cs = contours(lambda x, y: 1.0 / np.sqrt((x - cx) ** 2 + (y - qy) ** 2 + 1e-3) - 1.0 / np.sqrt((x - cx) ** 2 + (y - iy) ** 2 + 1e-3), [0.15, 0.3, 0.5, 0.8, 1.4, 2.4], (-6.2, -0.6), (py + 0.02, 2.4), col=PHI, w=2.5, n=150)
        t1 = X(r"\Phi=\frac{q}{4\pi\epsilon_0}\frac{1}{\sqrt{x^2+y^2+(z-d)^2}}", 28, BC).move_to(P2(3.4, 2.0))
        t2 = X(r"-\frac{q}{4\pi\epsilon_0}\frac{1}{\sqrt{x^2+y^2+(z+d)^2}}", 28, EC).move_to(P2(3.4, 0.0))
        a1 = tg("from the real charge q at height d", P2(3.4, 1.2), GREY_B, 22, 5.8)
        a2 = tg("from the image −q at depth d", P2(3.4, -0.9), GREY_B, 22, 5.8)
        cn = tg("above the plane these are the equipotentials", P2(3.4, -2.0), GLD, 24, 5.8)
        self.nar("Place the real charge q at height d above the plane, and the image, minus q, at depth d below it. The potential is the sum of two Coulomb terms. The first term comes from the real charge. The second, with a minus sign, comes from the image. Above the plane, this sum has equipotentials like these.",
                 [FadeIn(plane), FadeIn(qa), FadeIn(ia), FadeIn(dl), FadeIn(dt), FadeIn(h)],
                 FadeIn(t1),
                 FadeIn(a1),
                 [FadeIn(t2), FadeIn(a2)],
                 [Create(cs), FadeIn(cn)])

    def sc03_check(self):
        h = ttl("Does it obey the boundary condition?")
        cx = -3.3
        py = -0.2
        plate = Rectangle(width=5.6, height=0.16, color=GREY_B, stroke_width=2).set_fill(GREY_D, 1).move_to(P2(cx, py - 0.08))
        qa = charge((cx, 1.2), 1, 0.2)
        lines = pair_lines(cx, 1.2, -1.6, py, 12, True, (-6.3, -0.3, py - 0.01, 2.6))
        right = P2(-0.3, py)
        e1 = X(r"z=0:\ \ (z-d)^2=(z+d)^2=d^2", 34).move_to(P2(3.4, 1.8))
        e2 = X(r"\Phi(z=0)=\frac{q}{4\pi\epsilon_0}\left(\frac{1}{r_0}-\frac{1}{r_0}\right)=0", 32).move_to(P2(3.4, 0.4))
        t3 = tg("on the plane E has only a z component", P2(3.4, -0.8), GREY_B, 24, 5.4)
        pl = pill("so this is the solution", GRNc, 4.6).move_to(P2(3.4, -2.0))
        self.nar("Check the plane z equals zero. There the two distances are equal, so the two terms cancel and the potential is zero, as it must be on a grounded conductor. The electric field on the plane has only a z component, so the field lines meet it at right angles, as they must at a conductor. The potential also obeys Poisson's equation above the plane, so uniqueness tells us we are done.",
                 [FadeIn(h), FadeIn(plate), FadeIn(qa)],
                 FadeIn(e1),
                 FadeIn(e2),
                 [Create(lines), FadeIn(t3)],
                 FadeIn(pl))

    def sc04_sigma(self):
        h = ttl("The induced charge on the plate")
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 0.2, 0.05], x_length=5.4, y_length=3.0, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(-3.4, -0.4))
        g = ax.plot(lambda r: 1.0 / (2 * PI) * (r * r + 1) ** -1.5, x_range=[0, 4, 0.02], color=GLD, stroke_width=5)
        ar = ax.get_area(g, x_range=[0, 4], color=GLD, opacity=0.25)
        xl = Text("distance from the foot of the charge", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.15)
        yl = Text("−σ", font_size=26, color=GREY_B).next_to(ax.get_y_axis(), UP, buff=0.1)
        e1 = X(r"\sigma=-\epsilon_0\frac{\partial\Phi}{\partial z}\Big|_{z=0}", 36).move_to(P2(3.4, 2.2))
        e2 = X(r"\sigma=-\frac{q\,d}{2\pi\left(r^2+d^2\right)^{3/2}}", 36).move_to(P2(3.4, 0.9))
        t3 = tg("largest right under the charge, falling fast", P2(3.4, -0.2), GREY_B, 24, 5.4)
        e3 = X(r"\int\sigma\,dA=-q", 40).move_to(P2(3.4, -1.4))
        t4 = tg("the plate carries exactly the image charge", P2(3.4, -2.5), GRNc, 24, 5.4)
        self.nar("Now we can read off the charge on the plate, at distance r from the foot of the charge. The surface charge density is minus epsilon zero times the normal derivative of the potential. Taking the derivative gives minus q d over two pi, times r squared plus d squared to the three halves. It is largest right under the charge, and falls off quickly. Integrate over the whole plane, and the total is exactly minus q.",
                 FadeIn(h),
                 FadeIn(e1),
                 FadeIn(e2),
                 [Create(ax), Create(g), FadeIn(xl), FadeIn(yl), FadeIn(t3)],
                 [FadeIn(ar), FadeIn(e3), FadeIn(t4)])

    def sc05_force(self):
        h = ttl("Force and energy")
        cx = -3.0
        py = -0.2
        plate = Rectangle(width=5.4, height=0.16, color=GREY_B, stroke_width=2).set_fill(GREY_D, 1).move_to(P2(cx, py - 0.08))
        qa = charge((cx, 1.5), 1, 0.2)
        ia = charge((cx, -1.9), -1, 0.2).set_opacity(0.6)
        fa = arr(P2(cx, 1.15), P2(cx, 0.35), GLD, 6, 0.25)
        fl = Text("F", font_size=28, color=GLD).next_to(fa, RIGHT, buff=0.15)
        br = DoubleArrow(P2(cx - 1.2, 1.5), P2(cx - 1.2, -1.9), buff=0, color=WHITE, stroke_width=3, tip_length=0.18)
        bl = X("2d", 30).move_to(P2(cx - 1.75, 0.9))
        e1 = X(r"F=-\frac{q^2}{4\pi\epsilon_0(2d)^2}=-\frac{q^2}{16\pi\epsilon_0d^2}", 32).move_to(P2(3.4, 1.8))
        t2 = tg("toward the plate", P2(3.4, 0.9), GREY_B, 24, 5)
        e3 = X(r"W=-\frac{q^2}{16\pi\epsilon_0d}", 36).move_to(P2(3.4, -0.2))
        t4 = tg(r"half of the pair energy, $-\frac{q^2}{8\pi\epsilon_0d}$", P2(3.4, -1.2), GREY_B, 24, 5.6)
        half = Rectangle(width=5.4, height=2.6, color=GREY_D, stroke_width=0).set_fill(EC, 0.12).move_to(P2(cx, py + 1.3))
        t5 = tg("the field fills only the half above the plate", P2(3.4, -2.4), GLD, 24, 5.6)
        self.nar("The charge is attracted to its image. The force is Coulomb's law for charges q and minus q separated by two d, so it points toward the plate. The same force is exerted by the induced charge on the plate. The energy needed to bring the charge in from far away is half the energy of the pair. The reason is that the field fills only half of space, the half above the plate.",
                 [FadeIn(h), FadeIn(plate), FadeIn(qa), FadeIn(ia), FadeIn(fa), FadeIn(fl)],
                 [FadeIn(br), FadeIn(bl), FadeIn(e1), FadeIn(t2)],
                 still(),
                 [FadeIn(e3), FadeIn(t4)],
                 [FadeIn(half), FadeIn(t5)])

    def sc06_sphere(self):
        h = ttl("A grounded sphere")
        O = P2(-3.9, -0.2)
        a = 1.6
        y = 3.4
        yp = a * a / y
        circ = Circle(radius=a, color=GREY_B, stroke_width=5).move_to(O).set_fill(GREY_D, 0.25)
        qq = charge((O[0] + y, O[1]), 1, 0.2)
        qi = charge((O[0] + yp, O[1]), -1, 0.15)
        ql = Text("q", font_size=26, color=WHITE).next_to(qq, UP, buff=0.12)
        qil = Text("q′", font_size=26, color=WHITE).next_to(qi, UP, buff=0.1)
        ax_ = DashedLine(O + LEFT * 0.4, qq.get_center(), color=GREY_B, stroke_width=2)
        th = 105 * DEGREES
        Pp = O + a * P2(np.cos(th), np.sin(th))
        pd = Dot(Pp, radius=0.08, color=WHITE)
        pl = Text("P", font_size=26, color=WHITE).next_to(pd, UP, buff=0.1)
        s1 = Line(O, Pp, color=GREY_B, stroke_width=2)
        s2 = Line(Pp, qq.get_center(), color=GLD, stroke_width=3)
        s3 = Line(Pp, qi.get_center(), color=GRNc, stroke_width=3)
        tr1 = Polygon(O, Pp, qq.get_center(), color=GLD, stroke_width=3).set_fill(GLD, 0.12)
        tr2 = Polygon(O, qi.get_center(), Pp, color=GRNc, stroke_width=3).set_fill(GRNc, 0.12)
        r1 = X(r"q'=-\frac{a}{y}\,q", 36).move_to(P2(3.4, 2.0))
        r2 = X(r"y'=\frac{a^2}{y}", 36).move_to(P2(3.4, 0.9))
        r3 = X(r"\frac{|Pq|}{|Pq'|}=\frac{y}{a}", 36).move_to(P2(3.4, -0.4))
        r4a = X(r"\frac{q}{|Pq|}+\frac{q'}{|Pq'|}", 32).move_to(P2(3.4, -1.7))
        r4b = X(r"=\frac{q}{|Pq|}-\frac{q}{|Pq|}=0", 32).move_to(P2(3.4, -2.7))
        self.nar("The same trick works for a grounded conducting sphere of radius a. Put a charge q at distance y from its centre. The image is a charge q prime equal to minus a over y times q, placed inside the sphere at distance a squared over y. To see why it works, pick any point P on the sphere. The triangles joining the centre, P and the two charges are similar. So the distance ratio from P to the two charges is y over a, the same for every P. With the charge ratio minus a over y, the two potentials cancel at every point of the sphere.",
                 [FadeIn(h), FadeIn(circ)],
                 [FadeIn(qq), FadeIn(ql), Create(ax_)],
                 [FadeIn(qi), FadeIn(qil), FadeIn(r1), FadeIn(r2)],
                 [FadeIn(pd), FadeIn(pl), Create(s1), Create(s2), Create(s3)],
                 [FadeIn(tr1), FadeIn(tr2)],
                 FadeIn(r3),
                 [FadeIn(r4a), FadeIn(r4b)])

    def sc07_sphere_results(self):
        h = ttl("Forces and variants for the sphere")
        ax = Axes(x_range=[1.3, 4, 1], y_range=[0, 3, 1], x_length=5.4, y_length=3.0, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(-3.4, -0.3))
        g = ax.plot(lambda u: u / (u * u - 1) ** 2, x_range=[1.3, 4, 0.01], color=GLD, stroke_width=5)
        xl = Text("y / a", font_size=24, color=GREY_B).next_to(ax, DOWN, buff=0.15)
        yl = Text("|F|", font_size=26, color=GREY_B).next_to(ax.get_y_axis(), UP, buff=0.1)
        e1 = X(r"F=-\frac{q^2}{4\pi\epsilon_0}\frac{a\,y}{\left(y^2-a^2\right)^2}", 34).move_to(P2(3.4, 1.9))
        t2 = tg("grows without bound near the surface", P2(3.4, 0.7), GREY_B, 24, 5.4)
        p3 = pill(r"neutral: add $+\frac{a}{y}q$ at the centre", EC, 6.2, 0.75, 22).move_to(P2(3.2, -0.5))
        p4 = pill(r"at potential $V$: add $4\pi\epsilon_0aV$ at centre", PHI, 6.2, 0.75, 22).move_to(P2(3.2, -1.7))
        self.nar("The force on the charge is attractive, and has a simple closed form. It grows without bound as the charge approaches the surface, and falls like one over y cubed far away. If the sphere is isolated and neutral, add a second image, plus a q over y, at the centre. If it is held at potential V, add instead a charge four pi epsilon zero a V at the centre.",
                 [FadeIn(h), FadeIn(e1)],
                 [Create(ax), Create(g), FadeIn(xl), FadeIn(yl), FadeIn(t2)],
                 FadeIn(p3),
                 FadeIn(p4))

    def sc08_wedge(self):
        h = ttl("Two planes at a right angle")
        O = P2(0, -0.3)
        s = 1.0
        a, b = 1.7, 1.1
        horiz = Line(O + LEFT * 3.6, O + RIGHT * 3.6, color=GREY_B, stroke_width=6)
        vert = Line(O + DOWN * 2.4, O + UP * 2.6, color=GREY_B, stroke_width=6)
        shade = Rectangle(width=3.6, height=2.6, color=GREY_D, stroke_width=0).set_fill(EC, 0.08).move_to(O + P2(1.8, 1.3))
        q0 = charge((O[0] + a, O[1] + b), 1, 0.2)
        q1 = charge((O[0] - a, O[1] + b), -1, 0.2)
        q2 = charge((O[0] + a, O[1] - b), -1, 0.2)
        q3 = charge((O[0] - a, O[1] - b), 1, 0.2)

        def pot(x, y):
            f = 0
            for sx, sy, qs in [(a, b, 1), (-a, b, -1), (a, -b, -1), (-a, -b, 1)]:
                f = f + qs / np.sqrt((x - O[0] - sx) ** 2 + (y - O[1] - sy) ** 2 + 1e-3)
            return f

        cs = contours(pot, [0.15, 0.3, 0.5, 0.8, 1.3, 2.2], (O[0] + 0.02, O[0] + 3.6), (O[1] + 0.02, O[1] + 2.6), col=PHI, w=2.5, n=150)
        pl = pill(r"angle $\pi/n$ needs $2n-1$ images", GLD, 5.6, 0.75, 24).move_to(P2(3.3, -2.3))
        self.nar("Images also work for two planes meeting at a right angle. A charge q in the corner needs three images, not one. Reflect across the vertical plane to get minus q. Reflect across the horizontal plane to get another minus q. The charge diagonally opposite is plus q. Together they make the potential zero on both planes, and the equipotentials in the corner follow. The angle must be pi over an integer, otherwise the images land inside the region.",
                 [FadeIn(h), FadeIn(horiz), FadeIn(vert), FadeIn(shade)],
                 FadeIn(q0),
                 FadeIn(q1),
                 FadeIn(q2),
                 FadeIn(q3),
                 Create(cs),
                 FadeIn(pl))

    def sc09_green(self):
        h = ttl("The image method builds the Green function")
        p = pill("the same idea as last lecture, in one line", GLD, 7.6).move_to(P2(0, 2.2))
        e1 = X(r"G_D(\mathbf{r},\mathbf{r}')=\frac{1}{4\pi\epsilon_0|\mathbf{r}-\mathbf{r}'|}-\frac{1}{4\pi\epsilon_0|\mathbf{r}-\bar{\mathbf{r}}'|}", 34).move_to(P2(0, 0.8))
        t1 = tg("the second term is the image, with the mirror point r̄′ in place of r′", P2(0, -0.3), GREY_B, 24, 10)
        e2 = X(r"G_D=0\ \text{when}\ \mathbf{r}\ \text{is on the plane}", 36).move_to(P2(0, -1.3))
        e3 = X(r"G_D(\mathbf{r},\mathbf{r}')=G_D(\mathbf{r}',\mathbf{r})", 36).move_to(P2(0, -2.5))
        self.nar("In the language of the last lecture, the image method builds the Dirichlet Green function. For a plane, it is the Coulomb term of the unit source minus the Coulomb term of its image. It vanishes whenever r lies on the plane, exactly as a Dirichlet Green function must. Swapping r and r prime leaves it unchanged, as reciprocity demands.",
                 [FadeIn(h), FadeIn(p)],
                 [FadeIn(e1), FadeIn(t1)],
                 FadeIn(e2),
                 FadeIn(e3))

    def sc10_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("replace the boundary by image charges outside the region", GLD, 10.4, 0.7, 24),
                    pill("the image potential must meet the boundary condition", EC, 10.4, 0.7, 24),
                    pill("plane: image −q at the mirror point", PHI, 10.4, 0.7, 24),
                    pill(r"sphere: image $q'=-\frac{a}{y}q$ at $\frac{a^2}{y}$", PHI, 10.4, 0.7, 24),
                    pill("charge density, force and energy come from the real region only", GRNc, 10.4, 0.7, 24)).arrange(DOWN, buff=0.28).move_to(P2(0, 0.25))
        ps = with_icons(ps, ['mirror', 'one', 'grounded', 'sphere', 'charge'])
        nx = pill("next: Laplace's equation and separation of variables", GLD, 9.0, 0.8, 24).move_to(P2(0, -3.0))
        self.nar("Here is what to keep. Replace the boundary by image charges outside the region. The image potential must meet the boundary condition, and uniqueness does the rest. For a plane the image is minus q at the mirror point. For a sphere it is minus a over y times q, at a squared over y. Charge density, force and energy all come from the real region only. Next time we handle problems where no image exists.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(ps[4]),
                 FadeIn(nx))

    def sc99_end(self):
        self.end_card("Lecture 4", "Laplace's equation and separation of variables")
