"""Q02: Topic 2 practice questions, Dirichlet and Neumann boundary value problems."""
from up3d_E import *
from three_d import ThreeD
from qhelp_d import *


class Q02(Up3D, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Q02", "Practice problems: boundary value problems")

    # ================================================================ Q11
    def sc11a_s(self):
        self.look(72, -75, at=(-3.9, -0.6))
        h = self.fix(ttl("Averages, equilibrium and Neumann data"))
        sph = keep(shell(1.6, col="#BBBBBB", op=0.14, res=(10, 20)))
        ctr = dots3([(0, 0, 0)], GLD, 20)
        src = dots3([(2.0, 0, 2.1)], REDc, 30)
        st = col([("(a) With no charge inside, the potential at a point equals its average over any sphere around it.", WHITE),
                  ("(b) Hence no electrostatic field can hold a point charge in stable equilibrium.", WHITE),
                  ("(c) Find the condition linking the charge and the Neumann data, and what fails without it.", WHITE)], x=3.4, top=2.3, w=6.6, gap=0.7)
        self.pin(*st)
        self.nar("This question has three parts about potentials in empty space and on boundaries. First we prove the mean value theorem: the potential at a point is its average over any surrounding sphere. Second we deduce that a static field cannot trap a point charge. Third, for the Neumann problem, we find the condition the boundary data must satisfy.",
                 [FadeIn(h), FadeIn(src)],
                 [Create(sph), FadeIn(ctr), FadeIn(st[0])],
                 [FadeIn(st[1])] + self.go(3.0, 76, -55),
                 [FadeIn(st[2])] + self.go(3.0, 70, -80))

    def sc11b_s(self):
        self.look(74, -75, at=(-3.9, -0.2))
        h = self.fix(ttl("(a) The mean value theorem"))
        s = V3(2.1, 0.0, 1.9)
        dist = np.linalg.norm(s)
        R = ValueTracker(0.4)

        def val(r, t, p):
            x = r * V3(np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t))
            return 1.0 / np.linalg.norm(x - s)

        def make(r):
            lo, hi = 1 / (dist + r), 1 / (dist - r)
            return shell(r, op=0.55, res=(10, 20), sop=0.25,
                         colfn=lambda t, p: interpolate_color(ManimColor("#1f2a6b"), ManimColor("#FFE066"), float(np.clip((val(r, t, p) - lo) / (hi - lo), 0, 1)) ** 0.6))
        sph = keep(make(R.get_value()))
        sph.add_updater(lambda m: m.become(make(R.get_value())))
        ctr = dots3([(0, 0, 0)], WHITE, 18)
        src = keep(dots3([s], REDc, 30))
        lc = self.fix(N("colour: potential on the sphere (bright is high)", (-3.9, -2.75), GREY_B, 20, 6.4))
        # average over the sphere, computed numerically on a fine grid
        tt = (np.arange(200) + 0.5) * PI / 200
        pp = np.arange(200) * TAU / 200
        T_, P_ = np.meshgrid(tt, pp, indexing="ij")

        def average(r):
            d = np.sqrt((r * np.sin(T_) * np.cos(P_) - s[0]) ** 2 + (r * np.sin(T_) * np.sin(P_) - s[1]) ** 2 + (r * np.cos(T_) - s[2]) ** 2)
            return float(np.sum(np.sin(T_) / d) / np.sum(np.sin(T_)))
        ladder = VGroup()
        for i, r in enumerate((0.4, 1.0, 1.9)):
            line = Text("R = %.1f : average %.3f" % (r, average(r)), font_size=20, color=PHI)
            ladder.add(line.move_to(P2(-3.9, -2.65 - 0.3 * i)))
        centre = self.fix(Text("value at the centre: %.3f  (q/4πε₀ = 1)" % (1 / dist), font_size=20, color=WHITE).move_to(P2(-3.9, -2.3)))
        self.pin(*ladder)
        eq = col([r"\bar\Phi(R)=\frac{1}{4\pi}\oint\Phi(\mathbf{x}_0+R\,\mathbf{n})\,d\Omega",
                  r"\frac{d\bar\Phi}{dR}=\frac{1}{4\pi}\oint\mathbf{n}\cdot\nabla\Phi\,d\Omega",
                  r"=\frac{1}{4\pi R^2}\oint_S\nabla\Phi\cdot d\mathbf{a}",
                  r"=\frac{1}{4\pi R^2}\int_V\nabla^2\Phi\,d^3x=0",
                  r"R\to0:\ \bar\Phi\to\Phi(\mathbf{x}_0)",
                  r"\bar\Phi(R)=\Phi(\mathbf{x}_0)",
                  ("Check: a point charge outside, at distance d, averages to q/4πε₀d.", GF)], x=3.4, top=2.8, w=6.6, fs=32, gap=0.3)
        bx = box(eq[5])
        self.pin(bx, *eq)
        om, bub = self.ask("curious", "What if the charge is inside?", DL, RIGHT, 0.4)
        self.nar("Take the average of the potential over a sphere of radius R about the point. Differentiate it with respect to the radius. Only the radial derivative of Phi appears under the angular integral. Write the solid angle as area over R squared, and this is the flux of the gradient. By the divergence theorem it equals the volume integral of the Laplacian, which is zero in empty space. So the average does not depend on the radius. As the sphere shrinks to the point, the average becomes the value there. Hence they are equal for every radius. A point charge outside gives an example: near side values are larger, far side smaller, and the average stays put. With the charge inside, the theorem fails, and the average is set by the sphere's radius instead.",
                 [FadeIn(h), FadeIn(ctr), FadeIn(src), FadeIn(sph), FadeIn(lc), FadeIn(eq[0])],
                 [cont(ApplyMethod(R.set_value, 1.0), 2.0), FadeIn(eq[1])],
                 self.go(3.0, 70, -55),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [cont(ApplyMethod(R.set_value, 1.9), 3.0)],
                 [cont(ApplyMethod(R.set_value, 0.4), 3.0), FadeIn(eq[4])],
                 [FadeIn(eq[5]), Create(bx)],
                 [FadeOut(lc), FadeIn(centre), FadeIn(ladder), FadeIn(eq[6]), cont(ApplyMethod(R.set_value, 0.8), 3.0)],
                 [FadeOut(centre), FadeOut(ladder), FadeIn(om), FadeIn(bub)] + self.go(3.0, 72, -75))
        sph.clear_updaters()

    def sc11c_s(self):
        self.look(66, -65, at=(-3.9, -0.3))
        h = self.fix(ttl("(b) No stable equilibrium"))
        a = 2.1

        def phi(x, y):
            return 1 / np.sqrt((x - a) ** 2 + y ** 2) + 1 / np.sqrt((x + a) ** 2 + y ** 2)
        mid = phi(0, 0)

        def H(x, y):
            return 2.2 * (phi(x, y) - mid)
        sf_ = keep(surf(lambda x, y: (x, y, H(x, y)), (-1.4, 1.4), (-2.0, 2.0), op=0.6, res=(16, 20), sw=0.5, sop=0.45,
                        colfn=lambda x, y: ramp(H(x, y) / 0.8, BLUEc, "#6F56AD", REDc)))
        along = path3([(x, 0, H(x, 0) + 0.04) for x in np.linspace(-1.4, 1.4, 25)], REDc, 5)
        across = path3([(0, y, H(0, y) + 0.04) for y in np.linspace(-2.0, 2.0, 25)], GF, 5)
        ball = keep(dots3([(0, 0, 0.12)], GLD, 30))
        lb = self.fix(N("height: Φ of two equal positive charges, on either side", (-3.9, -3.5), GREY_B, 20, 6.4))
        eq = col([r"U(\mathbf{x})=q\,\Phi_{\rm ext}(\mathbf{x})",
                  ("Stable would need U larger everywhere on a small sphere around the point.", WHITE),
                  r"\Rightarrow\ \overline{U}_{\rm sphere}>U(\mathbf{x}_0)",
                  r"\text{but}\ \ \overline{\Phi}=\Phi(\mathbf{x}_0)\quad\text{contradiction}",
                  ("So in some directions the energy can only fall: an equilibrium is never a true minimum.", GF),
                  ("Scope: this argument is for fields of fixed external charges. Moving induced charges need more.", GLD)], x=3.4, top=2.7, w=6.6, fs=34, gap=0.4)
        bx = box(eq[3], REDc)
        self.pin(bx, *eq)
        om, bub = self.ask("surprised", "So nothing can hold it?", DL, RIGHT, 0.4)

        def at_(x, y):
            return V3(x, y, H(x, y) + 0.12)
        self.nar("A charge q placed in the field of other fixed charges has potential energy q times Phi. Stable equilibrium would need the energy to rise in every direction from that point. Then its average over a small sphere would exceed the value at the centre. The mean value theorem says they are equal, so that cannot happen. Look at two equal positive charges. At the midpoint a positive test charge is pushed back along the axis. But sideways it slides away. So the point is a saddle, not a minimum. This proof covers fields from fixed charges; conductors whose charges move with q need a further argument. Oscillating fields or magnets can still hold a charge, which is how ion traps work.",
                 [FadeIn(h), Create(sf_), FadeIn(ball), FadeIn(lb), FadeIn(eq[0])],
                 [FadeIn(eq[1])] + self.go(3.0, 72, -35),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), Create(bx)],
                 self.go(4.0, 62, -80),
                 [Create(along), cont(UpdateFromAlphaFunc(ball, lambda m, s: m.move_to(at_(0.9 * np.sin(PI * s), 0))), 3.0)],
                 [Create(across), cont(UpdateFromAlphaFunc(ball, lambda m, s: m.move_to(at_(0, 1.9 * s ** 2))), 3.0)],
                 [FadeIn(eq[4])] + self.go(3.0, 66, -55),
                 FadeIn(eq[5]),
                 [FadeOut(sf_, along, across, ball, lb), FadeIn(om), FadeIn(bub)])

    def sc11d_s(self):
        self.look(72, -75, at=(-3.9, -0.3))
        h = self.fix(ttl("(c) The Neumann consistency condition"))
        Rr = 1.6
        S = keep(shell(Rr, col="#BBBBBB", op=0.14, res=(10, 20)))
        chs = keep(dots3([(-0.5, 0.2, 0.3), (0.5, -0.2, -0.4)], REDc, 26))
        dirs = fib3(30)
        out = VGroup(*[arrow3(Rr * u, (Rr + 0.75) * u, EC, 3.5, 0.17) for u in dirs])
        inw = VGroup(*[arrow3((Rr + 0.5) * u, Rr * u, REDc, 3.5, 0.17) for u in dirs])
        ls = self.fix(N("outward flux of E through the wall", (-3.9, -3.5), EC, 22, 6))
        lw = self.fix(N("wrong data: flux does not match the charge", (-3.9, -3.5), REDc, 22, 6))
        eq = col([r"\nabla^2\Phi=-\rho/\epsilon_0,\qquad\frac{\partial\Phi}{\partial n}=g\ \text{on }S",
                  r"\oint_Sg\,da=\oint_S\nabla\Phi\cdot\mathbf{n}\,da=\int_V\nabla^2\Phi\,d^3x",
                  r"\oint_S\frac{\partial\Phi}{\partial n}\,da=-\frac{1}{\epsilon_0}\int_V\rho\,d^3x",
                  ("This is Gauss's law: the wall flux of E must equal the enclosed charge over ε₀.", WHITE),
                  ("If violated, no potential exists that meets both conditions.", REDc),
                  ("If satisfied, the solution is unique up to an added constant.", WHITE),
                  ("Takeaway: in a Neumann problem the data are not free.", GF)], x=3.4, top=2.85, w=6.6, fs=30, gap=0.22)
        bx = box(eq[2])
        self.pin(bx, *eq)
        self.nar("In a Neumann problem we prescribe the normal derivative g on the boundary. Integrate it over the surface and use the divergence theorem. Poisson's equation turns the result into minus the total charge over epsilon zero. This is just Gauss's law in disguise. The outward flux of the electric field must equal the enclosed charge over epsilon zero. If the prescribed data say otherwise, the two requirements contradict each other and no solution exists. When the condition holds, the solution is fixed only up to a constant.",
                 [FadeIn(h), Create(S), FadeIn(chs), FadeIn(eq[0])],
                 [FadeIn(eq[1])] + self.go(3.0, 68, -55),
                 [FadeIn(eq[2]), Create(bx)],
                 FadeIn(eq[3]),
                 [Create(out), FadeIn(ls)] + self.go(3.0, 74, -90),
                 [FadeOut(out), FadeOut(ls), Create(inw), FadeIn(lw), FadeIn(eq[4])],
                 [FadeOut(inw), FadeOut(lw), Create(out), FadeIn(eq[5]), FadeIn(eq[6])])

    # ================================================================ Q12
    def sc12a_s(self):
        h = ttl("Uniqueness with a mixed condition")
        S = blob = Ellipse(width=4.4, height=3.4, color=WHITE, stroke_width=5).move_to(P2(-3.9, -0.5))
        ar = radial((-3.9, -0.5), 1.75, 2.35, 8, GLD)
        ls = N("surface S: Φ and its normal slope are tied", (-3.9, -3.3), GLD, 22, 6)
        st = col([r"\nabla^2\Phi=-\rho/\epsilon_0\ \text{ inside}",
                  r"\frac{\partial\Phi}{\partial n}+\alpha\,\Phi=f\ \text{ on }S",
                  ("Prove uniqueness when α is positive.", WHITE),
                  ("For a sphere with constant negative α, find where uniqueness fails and the nonzero solutions.", WHITE)], x=3.4, top=2.9, w=6.6, fs=34, gap=0.28)
        om, bub = self.ask("curious", "Why does the sign of α matter?", DR, LEFT, 0.38)
        self.nar("Here neither the value nor the slope is prescribed alone. The boundary condition ties the normal derivative to the value of the potential itself. We prove the solution is unique when the coefficient alpha is positive. Then we find negative values for a sphere where uniqueness breaks down. The sign matters because a positive alpha always forces the difference between two solutions to vanish.",
                 [FadeIn(h), Create(S), FadeIn(st[0])],
                 [Create(ar), FadeIn(ls), FadeIn(st[1])],
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(om), FadeIn(bub)],
                 still())

    def sc12b_s(self):
        h = ttl("Proof for positive alpha")
        S = Ellipse(width=4.4, height=3.4, color=WHITE, stroke_width=5).move_to(P2(-3.9, -0.3))
        lu = E(r"u=\Phi_1-\Phi_2", (-3.9, 0.2), 40)
        lv = N("volume term: never negative", (-3.9, -0.8), GF, 22, 4)
        sv = N("surface term: never positive if α > 0", (-3.9, -2.9), REDc, 20, 7)
        ring = Ellipse(width=4.4, height=3.4, color=REDc, stroke_width=11).move_to(P2(-3.9, -0.3))
        fill = Ellipse(width=4.2, height=3.2, stroke_width=0).set_fill(GF, 0.18).move_to(P2(-3.9, -0.3))
        eq = col([r"\nabla^2u=0,\qquad\frac{\partial u}{\partial n}=-\alpha\,u",
                  r"\nabla\cdot(u\nabla u)=|\nabla u|^2+u\,\nabla^2u",
                  r"\int_V|\nabla u|^2\,d^3x=\oint_Su\,\frac{\partial u}{\partial n}\,da",
                  r"=-\oint_S\alpha\,u^2\,da",
                  r"\underbrace{\int_V|\nabla u|^2}_{\ge0}=\underbrace{-\oint_S\alpha u^2}_{\le0}",
                  r"\Rightarrow\ \nabla u=0\ \text{in }V,\quad u=0\ \text{on }S",
                  r"\Rightarrow\ u\equiv0:\ \ \Phi_1=\Phi_2"], x=3.4, top=2.85, w=6.6, fs=32, gap=0.28)
        self.nar("Suppose there are two solutions and call their difference u. It obeys Laplace's equation with the same mixed condition and no source. Apply the divergence theorem to u times its gradient. The volume side is the integral of the gradient squared, and the surface side involves the normal derivative. Now use the boundary condition. The left side cannot be negative, and the right side cannot be positive. So both must vanish. Then u is constant inside and zero on the surface, so it is zero everywhere. The two solutions are the same. Alpha may even vary over the surface, as long as it stays positive.",
                 [FadeIn(h), Create(S), FadeIn(lu), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), FadeIn(fill), FadeIn(lv), Create(ring), FadeIn(sv)],
                 FadeIn(eq[5]),
                 [FadeIn(eq[6]), Create(box(eq[6]))],
                 still(),
                 still())

    def sc12c_s(self):
        self.look(72, -75, at=(-3.9, -0.5))
        h = self.fix(ttl("Negative alpha on a sphere: uniqueness fails"))

        def lobes(f, scale, res=(16, 24)):
            def val(t, p):
                return f(t, p)
            return keep(shell(lambda t, p: scale * max(abs(val(t, p)), 0.02), op=0.8, res=res, sop=0.3,
                              colfn=lambda t, p: REDc if val(t, p) >= 0 else BLUEc))
        S = shell(2.0, col="#BBBBBB", op=0.08, res=(10, 20))
        m1 = lobes(lambda t, p: np.cos(t), 2.0)
        m2 = lobes(lambda t, p: 0.5 * (3 * np.cos(t) ** 2 - 1), 2.0)
        m3 = lobes(lambda t, p: 0.5 * (5 * np.cos(t) ** 3 - 3 * np.cos(t)), 2.0)
        top = 2 / (3 * np.sqrt(3))  # largest value of sin^2 cos
        m32 = lobes(lambda t, p: np.sin(t) ** 2 * np.cos(t) * np.cos(2 * p) / top, 2.0, (16, 32))
        t1 = E(r"l=1,\ \alpha=-1/a", (-3.9, 2.4), 32, 5, GLD)
        t2 = E(r"l=2,\ \alpha=-2/a", (-3.9, 2.4), 32, 5, GLD)
        t3 = E(r"l=3,\ \alpha=-3/a", (-3.9, 2.4), 32, 5, GLD)
        t4 = E(r"l=3,\ m=2:\ \alpha=-3/a", (-3.9, 2.4), 32, 5, GLD)
        lc = self.fix(N("radius: size of u on a sphere; colour: sign (red +, blue −)", (-3.9, -3.45), GREY_B, 20, 6.4))
        eq = col([r"u=r^l\,Y_{lm}(\theta,\phi)",
                  r"\left.\frac{\partial u}{\partial r}\right|_a=\frac{l}{a}\,u",
                  r"\left(\frac{l}{a}+\alpha\right)u=0",
                  r"\alpha=-\frac{l}{a},\qquad l=1,2,3,\dots",
                  r"u=r^l\sum_{m=-l}^{l}c_{lm}Y_{lm}\quad(2l+1\ \text{solutions})",
                  ("Expanding any harmonic u in these shows there are no others.", WHITE),
                  ("Check: l = 1 gives u = z, with du/dr = u/a on the sphere.", GF),
                  ("Takeaway: the sign of α decides uniqueness.", GF)], x=3.4, top=2.95, w=6.6, fs=28, gap=0.17)
        bx = box(eq[3])
        self.pin(t1, t2, t3, t4, bx, *eq)
        self.nar("Inside a sphere of radius a, try the regular harmonic functions, r to the l times a spherical harmonic. On the surface their radial derivative is just l over a times the value. The boundary condition with f equal to zero then reads like this. So a nonzero solution exists exactly when alpha equals minus l over a. For l equal to one the solution is simply z, a uniform field. Higher values give more lobes. Each value has two l plus one independent solutions. Any of them can be added to a solution, so uniqueness fails there. For l equal to zero alpha would vanish, which is the Neumann case with its free constant. At a bad value a solution exists only if f has no component with that l.",
                 [FadeIn(h), Create(S), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), Create(bx)],
                 [FadeOut(S), FadeIn(m1), FadeIn(t1), FadeIn(lc), FadeIn(eq[6])],
                 [FadeOut(m1), FadeOut(t1), FadeIn(m2), FadeIn(t2)] + self.go(2.0, 68, -55),
                 [FadeOut(m2), FadeOut(t2), FadeIn(m3), FadeIn(t3), FadeIn(eq[4])],
                 [FadeOut(m3), FadeOut(t3), FadeIn(m32), FadeIn(t4), FadeIn(eq[5])] + self.go(3.0, 55, -40),
                 self.go(4.0, 72, -80),
                 FadeIn(eq[7]))

    # ================================================================ Q13
    def bodies(self, eps, n=46):
        """charges on two spheres; eps = 1 is a lopsided arrangement, 0 the equilibrium one (schematic)"""
        out = []
        for cx, R, sign in [(-1.5, 1.0, 1), (1.45, 0.75, -1)]:
            facing = V3(-np.sign(cx), 0, 0)
            axis = (1 - eps) * facing + eps * V3(0, 0, 1)
            axis /= np.linalg.norm(axis)
            for u in fib3(n):
                d = u + 0.75 * axis
                out.append((V3(cx, 0, 0) + 1.02 * R * d / np.linalg.norm(d), sign))
        return out

    def body_pic(self, eps):
        balls = VGroup(shell(1.0, c=(-1.5, 0, 0), col="#8a8f9c", op=0.35, res=(10, 20)),
                       shell(0.75, c=(1.45, 0, 0), col="#8a8f9c", op=0.35, res=(10, 20)))
        pts = self.bodies(eps)
        ch = dots3([p for p, _ in pts], [sign_col(s) for _, s in pts], 10)
        return keep(balls), keep(ch)

    def slide(self, ch, tracker):
        def f(m):
            for d, (p, _) in zip(m, self.bodies(tracker.get_value())):
                d.move_to(p)
        ch.add_updater(f)

    def sc13a_s(self):
        self.look(74, -90, at=(-3.8, -0.4))
        h = self.fix(ttl("Thomson's theorem"))
        balls, ch = self.body_pic(1.0)
        lab = self.fix(N("fixed bodies, fixed total charge on each", (-3.9, -2.5), GREY_B, 22, 6))
        st = col([("Surfaces are fixed in place and each is given a total charge.", WHITE),
                  ("Prove: the field energy is smallest when every surface is an equipotential.", GLD),
                  r"W=\frac{\epsilon_0}{2}\int_{\text{all space}}|\mathbf{E}|^2\,d^3x"], x=3.4, top=2.2, w=6.6, fs=36, gap=0.7)
        self.pin(*st)
        self.nar("Several surfaces are held in fixed positions, and each is given a total charge. The charge may be spread over its surface in any way. Thomson's theorem says the field energy is smallest when every surface is an equipotential. That is exactly what conductors do.",
                 [FadeIn(h), FadeIn(balls), FadeIn(ch), FadeIn(lab), FadeIn(st[0])],
                 self.go(3.0, 55, -90),
                 [FadeIn(st[1]), FadeIn(st[2])] + self.go(2.0, 72, -65),
                 self.go(3.0, 74, -105))

    def sc13b_s(self):
        self.look(74, -90, at=(-3.8, 0.4))
        h = self.fix(ttl("Compare with any other arrangement"))
        t = ValueTracker(1.0)
        balls, ch = self.body_pic(1.0)
        self.slide(ch, t)
        ax = Ax((-5.9, -3.5), 4.0, 1.5, -1.3, 1.3, 0, 2.0)
        par = ax.curve(lambda x: 0.45 + x * x * 0.9, GLD)
        fr = VGroup(arr(ax.P(-1.3, 0), ax.P(1.4, 0), GREY_B, 2.5, 0.12), E(r"W", (-6.2, -2.2), 28))
        d = Dot(ax.P(1.0, 1.35), radius=0.11, color=GF)
        d.add_updater(lambda m: m.move_to(ax.P(t.get_value(), 0.45 + 0.9 * t.get_value() ** 2)))
        sk = N("sketch", (-1.4, -2.4), GREY_B, 20, 2)
        self.pin(par, fr, d, sk)
        eq = col([r"\mathbf{E}=-\nabla\Phi,\quad\Phi=\Phi_i\ \text{on surface }i",
                  r"\mathbf{E}'=\mathbf{E}+\boldsymbol\delta,\qquad\oint_i\delta\sigma\,da=0",
                  r"W'=W+\epsilon_0\int\mathbf{E}\cdot\boldsymbol\delta\,d^3x+\frac{\epsilon_0}{2}\int\delta^2\,d^3x",
                  r"\epsilon_0\int\mathbf{E}\cdot\boldsymbol\delta=\oint\Phi\,\delta\sigma\,da",
                  r"=\sum_i\Phi_i\oint_i\delta\sigma\,da=0",
                  r"W'=W+\frac{\epsilon_0}{2}\int\delta^2\,d^3x\ \ge\ W",
                  ("Equality only if δ = 0.", GF)], x=3.4, top=2.85, w=6.6, fs=31, gap=0.32)
        bx = box(eq[5])
        self.pin(bx, *eq)
        self.nar("Let E be the field when every surface is an equipotential. Any other arrangement has a field equal to E plus a difference delta. Its extra surface charge integrates to zero on each surface, because the totals are fixed. Expanding the square gives the old energy, a cross term, and a term quadratic in delta. In the cross term, integrate by parts: it becomes the potential times the change in surface charge. On each surface the potential is a constant, which comes outside the integral. What remains is the change in total charge, which is zero. So the energy can only go up, by the energy of the difference field. It stays the same only if nothing changes. Watch the charges slide to equilibrium as the energy falls to its minimum.",
                 [FadeIn(h), FadeIn(balls), FadeIn(ch), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 self.go(3.0, 66, -70),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 self.go(3.0, 74, -90),
                 [FadeIn(eq[5]), Create(bx)],
                 [FadeIn(eq[6])],
                 [FadeIn(fr), Create(par), FadeIn(sk), FadeIn(d), cont(ApplyMethod(t.set_value, 0.0), 4.0)])
        ch.clear_updaters()
        d.clear_updaters()

    def sc13c_s(self):
        self.look(72, -75, at=(-3.9, -0.4))
        h = self.fix(ttl("A check on one sphere"))
        s = ValueTracker(1.0)
        Rr = 1.4
        ball = keep(shell(Rr, col="#8a8f9c", op=0.35, res=(10, 20)))
        dirs = fib3(70)

        def bars():
            g = VGroup()
            for u in dirs:
                p2 = 0.5 * (3 * u[2] ** 2 - 1)
                v = 0.4 + 0.34 * s.get_value() * p2
                m = Line(Rr * u, (Rr + v) * u)
                m.set_stroke(GLD, 5)
                m.shade_in_3d = True
                g.add(m)
            return g
        p = keep(bars())

        def upd(m):
            for a, b in zip(m, bars()):
                a.become(b)
        p.add_updater(upd)
        lb = self.fix(N("bar length: surface charge density", (-3.9, -3.2), GLD, 22, 6))
        eq = col([r"\sigma=\frac{Q}{4\pi a^2}+s\,P_l(\cos\theta),\quad l\ge1",
                  r"\oint s\,P_l\,da=0\quad(\text{total charge unchanged})",
                  r"\Phi_{\rm extra}(a)=\frac{s\,a}{\epsilon_0(2l+1)}\,P_l",
                  r"W=\frac{Q^2}{8\pi\epsilon_0a}+\frac{2\pi a^3s^2}{\epsilon_0(2l+1)^2}",
                  ("The cross term vanishes, and any s costs energy.", GF),
                  ("Takeaway: conductors settle into the lowest energy arrangement.", GF)], x=3.4, top=2.75, w=6.6, fs=31, gap=0.32)
        bx = box(eq[3])
        self.pin(bx, *eq)
        self.nar("Test this on a single sphere with total charge Q. Add a ripple in the density proportional to a Legendre polynomial. It carries no net charge. Its potential on the sphere follows from the multipole expansion. The energy is the uniform value plus a positive term in the ripple squared. As the ripple shrinks to zero, the sphere becomes an equipotential and the energy reaches its minimum.",
                 [FadeIn(h), FadeIn(ball), FadeIn(p), FadeIn(lb), FadeIn(eq[0])],
                 [FadeIn(eq[1])] + self.go(3.0, 66, -55),
                 FadeIn(eq[2]),
                 self.go(3.0, 78, -90),
                 [FadeIn(eq[3]), Create(bx), FadeIn(eq[4])],
                 [cont(ApplyMethod(s.set_value, 0.0), 4.0), FadeIn(eq[5])])
        p.clear_updaters()

    def sc99_end(self):
        self.end_card("Q03", "Practice problems: the Green function")
