"""Q02: Topic 2 practice questions 11 to 13, Dirichlet and Neumann boundary value problems."""
from qhelp_d import *


class Q02(PH):
    def sc00_title(self):
        self.title_card("Q02", "Practice problems: boundary value problems")

    # ================================================================ Q11
    def sc11a_s(self):
        h = head("Q11", "Averages, equilibrium and Neumann data")
        c = (-3.9, -0.5)
        sph = Circle(radius=1.6, color=GREY_B, stroke_width=4).move_to(P2(*c))
        ctr = dot(c, GLD, 0.11)
        src = q((-1.3, 2.0), 1, 0.25)
        st = col([("(a) With no charge inside, the potential at a point equals its average over any sphere around it.", WHITE),
                  ("(b) Hence no electrostatic field can hold a point charge in stable equilibrium.", WHITE),
                  ("(c) Find the condition linking the charge and the Neumann data, and what fails without it.", WHITE)], x=3.4, top=2.3, w=6.6, gap=0.7)
        self.nar("This question has three parts about potentials in empty space and on boundaries. First we prove the mean value theorem: the potential at a point is its average over any surrounding sphere. Second we deduce that a static field cannot trap a point charge. Third, for the Neumann problem, we find the condition the boundary data must satisfy.",
                 [FadeIn(h), FadeIn(src)],
                 [Create(sph), FadeIn(ctr), FadeIn(st[0])],
                 FadeIn(st[1]),
                 FadeIn(st[2]))

    def sc11b_s(self):
        h = head("Q11", "(a) The mean value theorem")
        c = np.array([-4.3, -0.6])
        s = np.array([-1.7, 1.6])
        ctr = dot(tuple(c), GLD, 0.11)
        src = q(tuple(s), 1, 0.25)
        R = ValueTracker(0.4)
        sph = always_redraw(lambda: Circle(radius=R.get_value(), color=EC, stroke_width=5).move_to(P2(*c)))

        def pts():
            g = VGroup()
            for a in np.linspace(0, TAU, 24, endpoint=False):
                p = c + R.get_value() * np.array([np.cos(a), np.sin(a)])
                v = 1.0 / np.linalg.norm(p - s)
                g.add(Dot(P2(*p), radius=0.03 + 0.14 * v, color=PHI))
            return g
        dp = always_redraw(pts)
        lc = N("dot size: value of the potential on the sphere", (-3.9, -3.55), PHI, 20, 6.4).shift(UP * 0.12)
        eq = col([r"\bar\Phi(R)=\frac{1}{4\pi}\oint\Phi(\mathbf{x}_0+R\,\mathbf{n})\,d\Omega",
                  r"\frac{d\bar\Phi}{dR}=\frac{1}{4\pi}\oint\mathbf{n}\cdot\nabla\Phi\,d\Omega",
                  r"=\frac{1}{4\pi R^2}\oint_S\nabla\Phi\cdot d\mathbf{a}",
                  r"=\frac{1}{4\pi R^2}\int_V\nabla^2\Phi\,d^3x=0",
                  r"R\to0:\ \bar\Phi\to\Phi(\mathbf{x}_0)",
                  r"\bar\Phi(R)=\Phi(\mathbf{x}_0)",
                  ("Check: a point charge outside, at distance d, averages to q/4πε₀d.", GF)], x=3.4, top=2.8, w=6.6, fs=32, gap=0.3)
        self.nar("Take the average of the potential over a sphere of radius R about the point. Differentiate it with respect to the radius. Only the radial derivative of Phi appears under the angular integral. Write the solid angle as area over R squared, and this is the flux of the gradient. By the divergence theorem it equals the volume integral of the Laplacian, which is zero in empty space. So the average does not depend on the radius. As the sphere shrinks to the point, the average becomes the value there. Hence they are equal for every radius. A point charge outside gives an example: near side values are larger, far side smaller, and the average stays put.",
                 [FadeIn(h), FadeIn(ctr), FadeIn(src), FadeIn(sph), FadeIn(eq[0])],
                 [cont(ApplyMethod(R.set_value, 1.0), 2.0), FadeIn(eq[1])],
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [cont(ApplyMethod(R.set_value, 1.9), 3.0)],
                 [cont(ApplyMethod(R.set_value, 0.08), 3.0), FadeIn(eq[4])],
                 [FadeIn(eq[5]), Create(box(eq[5]))],
                 [FadeIn(dp), FadeIn(lc), cont(ApplyMethod(R.set_value, 2.2), 4.0), FadeIn(eq[6])])

    def sc11c_s(self):
        h = head("Q11", "(b) No stable equilibrium")
        fixed = [((-6.0, -0.5), 1.0), ((-1.8, -0.5), 1.0)]
        dots = VGroup(*[q(p, 1, 0.25) for p, _ in fixed])

        def phi(X_, Y_):
            v = 0
            for p, s in fixed:
                v = v + s / np.sqrt((X_ - p[0]) ** 2 + (Y_ - p[1]) ** 2 + 1e-3)
            return v
        cs = contours(phi, [0.62, 0.75, 0.88, 0.952, 1.05, 1.25, 1.6, 2.4], (-6.85, -0.8), (-3.2, 2.2), PHI, 2.5, 0.8, 220)
        t = q((-3.9, -0.5), 1, 0.16)
        t.set_z_index(2)
        cir = DashedVMobject(Circle(radius=0.55, color=GLD).move_to(P2(-3.9, -0.5)), num_dashes=24)
        down = VGroup(vec((-3.9, -0.3), (-3.9, 0.8), GF, 6), vec((-3.9, -0.7), (-3.9, -1.8), GF, 6))
        up = VGroup(vec((-4.9, -0.5), (-4.2, -0.5), REDc, 6), vec((-2.9, -0.5), (-3.6, -0.5), REDc, 6))
        lb = N("midpoint: a saddle of Φ", (-3.9, -3.55), GLD, 22, 6)
        eq = col([r"U(\mathbf{x})=q\,\Phi_{\rm ext}(\mathbf{x})",
                  ("Stable would need U larger everywhere on a small sphere around the point.", WHITE),
                  r"\Rightarrow\ \overline{U}_{\rm sphere}>U(\mathbf{x}_0)",
                  r"\text{but}\ \ \overline{\Phi}=\Phi(\mathbf{x}_0)\quad\text{contradiction}",
                  ("So in some directions the energy falls: every such point is a saddle.", GF),
                  ("Scope: this argument is for fields of fixed external charges. Moving induced charges need more.", GLD)], x=3.4, top=2.7, w=6.6, fs=34, gap=0.4)
        self.nar("A charge q placed in the field of other fixed charges has potential energy q times Phi. Stable equilibrium would need the energy to rise in every direction from that point. Then its average over a small sphere would exceed the value at the centre. The mean value theorem says they are equal, so that cannot happen. Look at two equal positive charges. At the midpoint a positive test charge is pushed back along the axis. But sideways it is pushed away. So the point is a saddle, not a minimum. This proof covers fields from fixed charges; conductors whose charges move with q need a further argument.",
                 [FadeIn(h), FadeIn(dots), Create(cs), FadeIn(t), FadeIn(eq[0])],
                 [Create(cir), FadeIn(eq[1])],
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), Create(box(eq[3], REDc))],
                 [FadeIn(lb)],
                 [Create(up), ApplyMethod(t.move_to, P2(-3.45, -0.5))],
                 [FadeOut(up), Create(down), ApplyMethod(t.move_to, P2(-3.9, 0.8)), FadeIn(eq[4])],
                 still(),
                 FadeIn(eq[5]))

    def sc11d_s(self):
        h = head("Q11", "(c) The Neumann consistency condition")
        c = (-3.9, -0.4)
        S = Circle(radius=1.9, color=WHITE, stroke_width=5).move_to(P2(*c))
        chs = VGroup(q((-4.4, -0.1), 1, 0.2), q((-3.4, -0.8), 1, 0.2))
        out = radial(c, 1.95, 2.85, 12, EC)
        inw = radial(c, 1.95, 2.45, 12, REDc, inward=True)
        ls = N("outward flux of E through the wall", (-3.9, -3.5), EC, 22, 6)
        lw = N("wrong data: flux does not match the charge", (-3.9, -3.5), REDc, 22, 6)
        eq = col([r"\nabla^2\Phi=-\rho/\epsilon_0,\qquad\frac{\partial\Phi}{\partial n}=g\ \text{on }S",
                  r"\oint_Sg\,da=\oint_S\nabla\Phi\cdot\mathbf{n}\,da=\int_V\nabla^2\Phi\,d^3x",
                  r"\oint_S\frac{\partial\Phi}{\partial n}\,da=-\frac{1}{\epsilon_0}\int_V\rho\,d^3x",
                  ("This is Gauss's law: the wall flux of E must equal the enclosed charge over ε₀.", WHITE),
                  ("If violated, no potential exists that meets both conditions.", REDc),
                  ("If satisfied, the solution is unique up to an added constant.", WHITE),
                  ("Takeaway: in a Neumann problem the data are not free.", GF)], x=3.4, top=2.85, w=6.6, fs=30, gap=0.22)
        self.nar("In a Neumann problem we prescribe the normal derivative g on the boundary. Integrate it over the surface and use the divergence theorem. Poisson's equation turns the result into minus the total charge over epsilon zero. This is just Gauss's law in disguise. The outward flux of the electric field must equal the enclosed charge over epsilon zero. If the prescribed data say otherwise, the two requirements contradict each other and no solution exists. When the condition holds, the solution is fixed only up to a constant.",
                 [FadeIn(h), Create(S), FadeIn(chs), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), Create(box(eq[2]))],
                 FadeIn(eq[3]),
                 [Create(out), FadeIn(ls)],
                 [FadeOut(out), FadeOut(ls), Create(inw), FadeIn(lw), FadeIn(eq[4])],
                 [FadeOut(inw), FadeOut(lw), Create(out), FadeIn(eq[5]), FadeIn(eq[6])])

    # ================================================================ Q12
    def mode(self, l, c=(-3.9, -0.5), a=2.0):
        def fn(X_, Y_):
            x, y = (X_ - c[0]) / a, (Y_ - c[1]) / a
            r = np.sqrt(x * x + y * y)
            ct = np.divide(y, r, out=np.zeros_like(r), where=r > 1e-9)
            P = [ct, 0.5 * (3 * ct * ct - 1), 0.5 * (5 * ct ** 3 - 3 * ct)][l - 1]
            return np.ma.masked_where(r > 1.0, r ** l * P)
        lv = [-0.6, -0.4, -0.2, -0.05, 0.05, 0.2, 0.4, 0.6]
        cs = contours(fn, lv, (c[0] - a, c[0] + a), (c[1] - a, c[1] + a), PHI, 3, 1.0, 220,
                      cols=[BLUEc] * 3 + [GREY_B, GREY_B] + [REDc] * 3)
        return cs

    def sc12a_s(self):
        h = head("Q12", "Uniqueness with a mixed condition")
        S = blob = Ellipse(width=4.4, height=3.4, color=WHITE, stroke_width=5).move_to(P2(-3.9, -0.5))
        ar = radial((-3.9, -0.5), 1.75, 2.35, 8, GLD)
        ls = N("surface S: Φ and its normal slope are tied", (-3.9, -3.3), GLD, 22, 6)
        st = col([r"\nabla^2\Phi=-\rho/\epsilon_0\ \text{ inside}",
                  r"\frac{\partial\Phi}{\partial n}+\alpha\,\Phi=f\ \text{ on }S",
                  ("Prove uniqueness when α is positive.", WHITE),
                  ("For a sphere with constant negative α, find where uniqueness fails and the nonzero solutions.", WHITE)], x=3.4, top=2.4, w=6.6, fs=36, gap=0.6)
        self.nar("Here neither the value nor the slope is prescribed alone. The boundary condition ties the normal derivative to the value of the potential itself. We prove the solution is unique when the coefficient alpha is positive. Then we find negative values for a sphere where uniqueness breaks down.",
                 [FadeIn(h), Create(S), FadeIn(st[0])],
                 [Create(ar), FadeIn(ls), FadeIn(st[1])],
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc12b_s(self):
        h = head("Q12", "Proof for positive alpha")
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
        h = head("Q12", "Negative alpha on a sphere: uniqueness fails")
        S = Circle(radius=2.0, color=WHITE, stroke_width=5).move_to(P2(-3.9, -0.5))
        m1, m2, m3 = self.mode(1), self.mode(2), self.mode(3)
        t1 = E(r"l=1,\ \alpha=-1/a", (-3.9, 2.0), 32, 5, GLD)
        t2 = E(r"l=2,\ \alpha=-2/a", (-3.9, 2.0), 32, 5, GLD)
        t3 = E(r"l=3,\ \alpha=-3/a", (-3.9, 2.0), 32, 5, GLD)
        lc = N("red: positive, blue: negative", (-3.9, -3.3), GREY_B, 22, 6)
        eq = col([r"u=r^l\,Y_{lm}(\theta,\phi)",
                  r"\left.\frac{\partial u}{\partial r}\right|_a=\frac{l}{a}\,u",
                  r"\left(\frac{l}{a}+\alpha\right)u=0",
                  r"\alpha=-\frac{l}{a},\qquad l=1,2,3,\dots",
                  r"u=r^l\sum_{m=-l}^{l}c_{lm}Y_{lm}\quad(2l+1\ \text{solutions})",
                  ("Expanding any harmonic u in these shows there are no others.", WHITE),
                  ("Check: l = 1 gives u = z, with du/dr = u/a on the sphere.", GF),
                  ("Takeaway: the sign of α decides uniqueness.", GF)], x=3.4, top=2.95, w=6.6, fs=28, gap=0.17)
        self.nar("Inside a sphere of radius a, try the regular harmonic functions, r to the l times a spherical harmonic. On the surface their radial derivative is just l over a times the value. The boundary condition with f equal to zero then reads like this. So a nonzero solution exists exactly when alpha equals minus l over a. For l equal to one the solution is simply z, a uniform field. Higher values give more lobes. Each value has two l plus one independent solutions. Any of them can be added to a solution, so uniqueness fails there. For l equal to zero alpha would vanish, which is the Neumann case with its free constant. At a bad value a solution exists only if f has no component with that l.",
                 [FadeIn(h), Create(S), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 [Create(m1), FadeIn(t1), FadeIn(lc), FadeIn(eq[6])],
                 [FadeOut(m1), FadeOut(t1), Create(m2), FadeIn(t2)],
                 [FadeOut(m2), FadeOut(t2), Create(m3), FadeIn(t3), FadeIn(eq[4])],
                 FadeIn(eq[5]),
                 still(),
                 FadeIn(eq[7]))

    # ================================================================ Q13
    def bodies(self, eps):
        """two conductors; eps = 1 is a lopsided arrangement, 0 the equilibrium one (schematic)"""
        g = VGroup()
        for cx, cy, R, sign, col_ in [(-5.4, -0.3, 1.0, 1, REDc), (-2.3, -0.3, 0.75, -1, BLUEc)]:
            g.add(Circle(radius=R, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.45).move_to(P2(cx, cy)))
            face = 0.0 if cx < -4 else PI
            n = 20
            for i in range(n):
                u = (i + 0.5) / n * TAU - PI
                # equilibrium: charge crowds toward the other body; lopsided: crowds at the top
                a_eq = face + u - 0.45 * np.sin(u)
                a_bad = PI / 2 + u - 0.75 * np.sin(u)
                da = np.angle(np.exp(1j * (a_bad - a_eq)))
                a = a_eq + eps * da
                g.add(chg(P2(cx + R * np.cos(a), cy + R * np.sin(a)), sign, 0.09))
        return g

    def sc13a_s(self):
        h = head("Q13", "Thomson's theorem")
        b = self.bodies(1.0)
        lab = N("fixed bodies, fixed total charge on each", (-3.9, -2.5), GREY_B, 22, 6)
        st = col([("Surfaces are fixed in place and each is given a total charge.", WHITE),
                  ("Prove: the field energy is smallest when every surface is an equipotential.", GLD),
                  r"W=\frac{\epsilon_0}{2}\int_{\text{all space}}|\mathbf{E}|^2\,d^3x"], x=3.4, top=2.2, w=6.6, fs=36, gap=0.7)
        self.nar("Several surfaces are held in fixed positions, and each is given a total charge. The charge may be spread over its surface in any way. Thomson's theorem says the field energy is smallest when every surface is an equipotential. That is exactly what conductors do.",
                 [FadeIn(h), FadeIn(b), FadeIn(lab), FadeIn(st[0])],
                 still(),
                 [FadeIn(st[1]), FadeIn(st[2])],
                 still())

    def sc13b_s(self):
        h = head("Q13", "Compare with any other arrangement")
        t = ValueTracker(1.0)
        b = always_redraw(lambda: self.bodies(t.get_value()))
        ax = Ax((-5.9, -3.5), 4.0, 1.5, -1.3, 1.3, 0, 2.0)
        par = ax.curve(lambda x: 0.45 + x * x * 0.9, GLD)
        fr = VGroup(arr(ax.P(-1.3, 0), ax.P(1.4, 0), GREY_B, 2.5, 0.12), E(r"W", (-6.2, -2.2), 28))
        d = always_redraw(lambda: Dot(ax.P(t.get_value(), 0.45 + 0.9 * t.get_value() ** 2), radius=0.11, color=GF))
        sk = N("sketch", (-1.4, -2.4), GREY_B, 20, 2)
        eq = col([r"\mathbf{E}=-\nabla\Phi,\quad\Phi=\Phi_i\ \text{on surface }i",
                  r"\mathbf{E}'=\mathbf{E}+\boldsymbol\delta,\qquad\oint_i\delta\sigma\,da=0",
                  r"W'=W+\epsilon_0\int\mathbf{E}\cdot\boldsymbol\delta\,d^3x+\frac{\epsilon_0}{2}\int\delta^2\,d^3x",
                  r"\epsilon_0\int\mathbf{E}\cdot\boldsymbol\delta=\oint\Phi\,\delta\sigma\,da",
                  r"=\sum_i\Phi_i\oint_i\delta\sigma\,da=0",
                  r"W'=W+\frac{\epsilon_0}{2}\int\delta^2\,d^3x\ \ge\ W",
                  ("Equality only if δ = 0.", GF)], x=3.4, top=2.85, w=6.6, fs=31, gap=0.32)
        self.nar("Let E be the field when every surface is an equipotential. Any other arrangement has a field equal to E plus a difference delta. Its extra surface charge integrates to zero on each surface, because the totals are fixed. Expanding the square gives the old energy, a cross term, and a term quadratic in delta. In the cross term, integrate by parts: it becomes the potential times the change in surface charge. On each surface the potential is a constant, which comes outside the integral. What remains is the change in total charge, which is zero. So the energy can only go up, by the energy of the difference field. It stays the same only if nothing changes. Watch the charges slide to equilibrium as the energy falls to its minimum.",
                 [FadeIn(h), FadeIn(b), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 still(),
                 [FadeIn(eq[5]), Create(box(eq[5]))],
                 [FadeIn(eq[6])],
                 [FadeIn(fr), Create(par), FadeIn(sk), FadeIn(d), cont(ApplyMethod(t.set_value, 0.0), 4.0)])

    def sc13c_s(self):
        h = head("Q13", "A check on one sphere")
        c = np.array([-3.9, -0.4])
        s = ValueTracker(1.0)

        def pic():
            g = VGroup(Circle(radius=1.6, color=GREY_B, stroke_width=3).move_to(P2(*c)))
            for a in np.linspace(0, TAU, 36, endpoint=False):
                v = 0.3 + 0.24 * s.get_value() * np.cos(2 * a)
                u = np.array([np.cos(a), np.sin(a)])
                g.add(Line(P2(*(c + 1.65 * u)), P2(*(c + (1.65 + v) * u)), color=GLD, stroke_width=6))
            return g
        p = always_redraw(pic)
        lb = N("bar length: surface charge density", (-3.9, -3.0), GLD, 22, 6)
        eq = col([r"\sigma=\frac{Q}{4\pi a^2}+s\,P_l(\cos\theta),\quad l\ge1",
                  r"\oint s\,P_l\,da=0\quad(\text{total charge unchanged})",
                  r"\Phi_{\rm extra}(a)=\frac{s\,a}{\epsilon_0(2l+1)}\,P_l",
                  r"W=\frac{Q^2}{8\pi\epsilon_0a}+\frac{2\pi a^3s^2}{\epsilon_0(2l+1)^2}",
                  ("The cross term vanishes, and any s costs energy.", GF),
                  ("Takeaway: conductors settle into the lowest energy arrangement.", GF)], x=3.4, top=2.75, w=6.6, fs=31, gap=0.32)
        self.nar("Test this on a single sphere with total charge Q. Add a ripple in the density proportional to a Legendre polynomial. It carries no net charge. Its potential on the sphere follows from the multipole expansion. The energy is the uniform value plus a positive term in the ripple squared. As the ripple shrinks to zero, the sphere becomes an equipotential and the energy reaches its minimum.",
                 [FadeIn(h), FadeIn(p), FadeIn(lb), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3]), Create(box(eq[3])), FadeIn(eq[4])],
                 [cont(ApplyMethod(s.set_value, 0.0), 4.0), FadeIn(eq[5])])

    def sc99_end(self):
        self.end_card("Q03", "Practice problems: the Green function")
