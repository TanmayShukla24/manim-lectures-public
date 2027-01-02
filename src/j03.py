"""J03: Formal solution of the Poisson equation with the Green function. Jackson 3rd ed, recap of 1.8, then 1.10, then worked uses."""
from up3d_F import *
from three_d import ThreeD
from jhelp_a import *


class J03(Up3F, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Lecture J03", "Formal solution of the Poisson equation with the Green function")

    def sc01_recap(self):
        h = ttl("Recap: where we stand")
        V = blob((-4.0, -0.3), 2.0, 1.8, RHO, 1.3, 5, 0.08)
        ch = VGroup(q((-4.6, 0.1), 1, 0.17), q((-3.3, -0.8), -1, 0.17))
        P = dot((-3.3, 0.6))
        lp = N("x", (-3.0, 0.8), WHITE, 22, 1)
        lv = N("V with surface S", (-4.0, -2.8), RHO, 22, 4)
        a0 = E(r"\nabla^2\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)=-4\pi\delta(\mathbf{x}-\mathbf{x}')", (2.8, 2.3), 32, 7.4)
        a1 = E(r"\int_V(\phi\nabla^2\psi-\psi\nabla^2\phi)\,d^3x=\oint_S\left[\phi\frac{\partial\psi}{\partial n}-\psi\frac{\partial\phi}{\partial n}\right]da", (2.8, 0.9), 30, 7.6)
        a2 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_V\frac{\rho}{R}\,d^3x'+\frac{1}{4\pi}\oint_S\left[\frac1R\frac{\partial\Phi}{\partial n'}-\Phi\frac{\partial}{\partial n'}\frac1R\right]da'", (2.8, -0.7), 30, 7.6)
        t = N("needs both Φ and ∂Φ/∂n on S: not yet a solution", (2.8, -2.0), REDc, 22, 7.4)
        t2 = N("uniqueness: one of the two is enough", (2.8, -3.0), GF, 22, 7.4)
        self.nar("Last time we reached Green's theorem and the uniqueness proof. The key facts are these. The Laplacian of one over the distance is a delta function, times minus four pi. Green's theorem relates a volume integral of two functions to a surface integral. With one function equal to one over R, it expresses the potential inside V through the charge and the surface values. But both the potential and its normal derivative appear on the surface. The uniqueness theorem says only one of them may be prescribed. So the integral relation is not yet a solution. Removing the unwanted term is the aim of today.",
                 [FadeIn(h), Create(V), FadeIn(ch), FadeIn(lv)],
                 still(),
                 FadeIn(a0),
                 FadeIn(a1),
                 [FadeIn(a2), FadeIn(P), FadeIn(lp)],
                 Create(box(a2, PHI)),
                 [FadeIn(t2)],
                 FadeIn(t),
                 still())

    # ------------------------------------------------------------ 1.10
    def sc10_green(self):
        self.look(68, -70, at=(-4.2, -0.9))
        h = ttl("Green functions")
        a1 = E(r"\nabla'^2G(\mathbf{x},\mathbf{x}')=-4\pi\,\delta(\mathbf{x}-\mathbf{x}')", (2.7, 2.2), 38, 7.4)
        a2 = E(r"G(\mathbf{x},\mathbf{x}')=\frac{1}{|\mathbf{x}-\mathbf{x}'|}+F(\mathbf{x},\mathbf{x}')", (2.7, 0.6), 38, 7.4)
        a3 = E(r"\nabla'^2F(\mathbf{x},\mathbf{x}')=0\quad\text{inside }V", (2.7, -1.0), 36, 7.4)
        t1 = N("one source function among many: F is free", (2.7, -2.2), GLD, 22, 7)
        t2 = N("choose F to remove one surface integral", (2.7, -3.1), GF, 22, 7)
        cap = N("height: value on a flat slice through V", (-4.2, -3.5), GREY_B, 20, 5.4)
        bx = box(a2, GF)
        self.flat(h, a1, a2, a3, t1, t2, cap, bx)
        u, R, hz = 0.85, 2.0, 0.55
        sx, sy = -0.4, 0.2
        ex, ey = 3.0, 1.2

        def rim(th):
            d = np.array([np.cos(th), np.sin(th)])
            b = sx * d[0] + sy * d[1]
            return -b + np.sqrt(b * b - (sx * sx + sy * sy) + R * R)

        def F(x, y):
            return -1.6 / np.hypot(x - ex, y - ey)

        def sheet(fn, col, op):
            def P(t, th):
                L = rim(th)
                r = 0.3 * (L / 0.3) ** t
                x, y = sx + r * np.cos(th), sy + r * np.sin(th)
                return (u * x, u * y, u * hz * fn(x, y, r))
            return key(surf(P, (0.0, 1.0), (0, TAU), col, op, (8, 24)))

        g0 = sheet(lambda x, y, r: 1 / r, PHI, 0.45)
        gF = sheet(lambda x, y, r: F(x, y), GF, 0.4)
        gs = sheet(lambda x, y, r: 1 / r + F(x, y), PHI, 0.45)
        V_ = ring3((0, 0, 0), u * R, RHO, 4)
        src = dot3((u * sx, u * sy, 0), RHO, 18)
        ext = dot3((u * ex, u * ey, 0), BLUEc, 22)
        le = N("source of F: outside V", (-1.7, -1.75), BLUEc, 20, 5)
        self.flat(le)
        om, b = self.narrator("curious", "Why may we add F?", (-6.3, 1.5), RIGHT)
        self.nar("The formal solution uses a more general kind of function. In the last result we took one over the distance, the potential of a unit point source. It is only one member of a family. A Green function is any function whose Laplacian in x prime is minus four pi times the delta function. In general it equals one over the distance plus another function F. F must satisfy Laplace's equation everywhere inside V. That freedom is the whole point. We may choose F to suit the boundary, so that one of the two surface integrals disappears. F is the potential of charges that lie outside the region, so it adds no new source inside.",
                 [FadeIn(h), Create(V_)],
                 [FadeIn(src), FadeIn(g0), FadeIn(cap)],
                 [FadeIn(gF)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(bx), Transform(g0, gs)],
                 [FadeIn(a3), FadeIn(om), FadeIn(b)],
                 [FadeIn(t1)] + self.go(3.0, 72, -95),
                 [FadeIn(t2), FadeOut(b), FadeOut(om)],
                 [FadeIn(ext), FadeIn(le)])

    def sc11_general(self):
        h = ttl("The general formula")
        a1 = E(r"\phi=\Phi,\qquad\psi=G(\mathbf{x},\mathbf{x}')", (0, 2.45), 38, 10)
        a2 = E(r"\int_V\left[\Phi\nabla'^2G-G\nabla'^2\Phi\right]d^3x'=\oint_S\left[\Phi\frac{\partial G}{\partial n'}-G\frac{\partial\Phi}{\partial n'}\right]da'", (0, 1.25), 34, 11.5)
        a3 = E(r"-4\pi\,\Phi(\mathbf{x})+\frac{1}{\epsilon_0}\int_VG\,\rho(\mathbf{x}')\,d^3x'=\oint_S\left[\Phi\frac{\partial G}{\partial n'}-G\frac{\partial\Phi}{\partial n'}\right]da'", (0, -0.15), 34, 11.5)
        a4 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_V\rho(\mathbf{x}')\,G\,d^3x'+\frac{1}{4\pi}\oint_S\left[G\frac{\partial\Phi}{\partial n'}-\Phi\frac{\partial G}{\partial n'}\right]da'", (0, -1.85), 36, 12.5)
        t = N("F still free: the surface term can be made to use only the data we are given", (0, -3.25), GLD, 22, 12)
        self.nar("Now repeat the earlier derivation with this general function. In Green's theorem put phi equal to the potential and psi equal to G. The first term on the left involves the Laplacian of G, which is a delta function. It returns minus four pi times the potential at x. The second term involves the Laplacian of the potential, which is minus rho over epsilon zero. Solving for the potential gives the generalisation of the earlier formula. There is a volume integral of the charge weighted by G, and a surface integral with G and its normal derivative.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(t),
                 [FadeIn(a4), Create(box(a4, PHI))])

    def sc12_dirichlet(self):
        self.look(66, -65, at=(-4.3, -1.0))
        h = ttl("Dirichlet Green function")
        a1 = E(r"G_D(\mathbf{x},\mathbf{x}')=0\quad\text{for }\mathbf{x}'\text{ on }S", (2.8, 2.3), 36, 7.4)
        a2 = E(r"\oint_S G_D\frac{\partial\Phi}{\partial n'}\,da'=0", (2.8, 1.0), 36, 7)
        a3 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_V\rho(\mathbf{x}')\,G_D\,d^3x'-\frac{1}{4\pi}\oint_S\Phi(\mathbf{x}')\,\frac{\partial G_D}{\partial n'}\,da'", (2.8, -0.7), 32, 8)
        t1 = N("charge inside", (1.0, -1.9), RHO, 22, 4)
        t2 = N("potential given on S", (5.0, -1.9), PHI, 22, 4)
        t3 = N("∂Φ/∂n on S is never needed", (2.8, -3.0), GF, 24, 7)
        lz = N("G = 0 on the whole boundary", (-4.3, -3.0), WHITE, 20, 5)
        cap = N("example: ball, slice through the source", (-4.3, -3.55), GREY_B, 20, 5.4)
        bx = box(a3, PHI)
        self.flat(h, a1, a2, a3, t1, t2, t3, lz, cap, bx)
        u, R, hz = 0.85, 2.0, 0.6
        pos = ValueTracker(0.0)

        def source():
            p = pos.get_value()
            return -0.8 + 1.6 * p, 0.4 - 0.9 * p

        def sheet():
            sx, sy = source()
            s2 = sx * sx + sy * sy
            ix, iy, qi = sx * R * R / s2, sy * R * R / s2, R / np.sqrt(s2)

            def P(t, th):
                d = np.array([np.cos(th), np.sin(th)])
                b = sx * d[0] + sy * d[1]
                L = -b + np.sqrt(b * b - s2 + R * R)
                r = 0.3 * (L / 0.3) ** t
                x, y = sx + r * d[0], sy + r * d[1]
                return (u * x, u * y, u * hz * (1 / r - qi / np.hypot(x - ix, y - iy)))
            return key(surf(P, (0.0, 1.0), (0, TAU), PHI, 0.45, (8, 24)))

        g = always_redraw(sheet)
        src = always_redraw(lambda: dot3((u * source()[0], u * source()[1], 0), RHO, 18))
        rimg = ring3((0, 0, 0), u * R, WHITE, 5)
        self.nar("For the Dirichlet problem we know the potential on S but not its normal derivative. So demand that the Green function vanishes when x prime lies on the surface. Then the term with the unknown normal derivative drops out. The solution is a volume integral over the charge, plus a surface integral of the given potential. The surface integral is weighted by the normal derivative of the Green function. Everything on the right is now known. We never need the normal derivative of the potential on the boundary.",
                 [FadeIn(h), FadeIn(g), FadeIn(src), FadeIn(cap)],
                 [FadeIn(a1), Create(rimg), FadeIn(lz)],
                 [FadeIn(a2)] + self.go(3.0, 74, -90),
                 [FadeIn(a3), Create(bx), FadeIn(t1)],
                 FadeIn(t2),
                 cont(ApplyMethod(pos.set_value, 1.0), 4.0),
                 [FadeIn(t3), cont(ApplyMethod(pos.set_value, 0.35), 3.0)])

    def sc13_neumann(self):
        self.look(70, -60, at=(-4.2, -0.3))
        h = ttl("Neumann: the obvious choice fails")
        a0 = E(r"\text{tempting: }\ \frac{\partial G_N}{\partial n'}=0\ \text{ on }S", (2.9, 2.3), 36, 7)
        a1 = E(r"\int_V\nabla'^2G\,d^3x'=-4\pi", (2.9, 1.1), 36, 7)
        a2 = E(r"\oint_S\frac{\partial G}{\partial n'}\,da'=-4\pi", (2.9, -0.1), 40, 7)
        a3 = E(r"\frac{\partial G_N}{\partial n'}=-\frac{4\pi}{S}\ \text{ for }\mathbf{x}'\text{ on }S", (2.9, -1.6), 38, 7.4)
        t = N("S: total area of the boundary", (2.9, -2.6), GREY_B, 22, 7)
        cross = VGroup(Line(P2(0.3, 2.0), P2(5.5, 2.6), color=REDc, stroke_width=5))
        gl = N("arrows: ∇G, pointing inward", (-4.2, 2.65), GF, 20, 5)
        chk = E(r"\text{sphere, source at centre: }\ \frac{\partial}{\partial n'}\frac{1}{r'}=-\frac{1}{a^2}=-\frac{4\pi}{4\pi a^2}", (0, -3.4), 30, 11)
        bx = box(a3, EC)
        self.flat(h, a0, a1, a2, a3, t, cross, gl, chk, bx)
        S = key(ball_surf((0, 0, 0), 1.75, EC, 0.16))
        src = dot3((0, 0, 0), RHO, 22)
        flux = VGroup(*[arrow3(2.5 * d, 1.83 * d, GF, 4, 0.2) for d in fib(16)])
        om, b = self.narrator("doubtful", "So why not set it to zero?", (-0.5, -3.1), RIGHT)
        self.nar("For the Neumann problem we know the normal derivative and not the potential. The natural guess is to demand that the normal derivative of G vanishes on S. That would remove the unwanted term. But Gauss's theorem forbids it. Integrate the defining equation over the volume and you get minus four pi. By the divergence theorem, this is the flux of the gradient of G out through the surface. So the normal derivative cannot be zero everywhere. The simplest allowed choice is a constant, minus four pi divided by the total area S. A point source at the centre of a sphere shows it directly.",
                 [FadeIn(h), FadeIn(S), FadeIn(src)],
                 FadeIn(a0),
                 [FadeIn(om), FadeIn(b)],
                 [Create(cross)],
                 [FadeIn(a1)],
                 [FadeIn(a2), FadeIn(flux), FadeIn(gl)],
                 [FadeOut(b), FadeOut(om)] + self.go(4.0, 70, -10),
                 [FadeIn(a3), FadeIn(t), Create(bx)],
                 [FadeIn(chk)])

    def sc14_neumsol(self):
        h = ttl("The Neumann solution")
        a1 = E(r"-\frac{1}{4\pi}\oint_S\Phi\frac{\partial G_N}{\partial n'}\,da'=\frac{1}{S}\oint_S\Phi\,da'=\langle\Phi\rangle_S", (0, 2.3), 36, 11)
        a2 = E(r"\Phi(\mathbf{x})=\langle\Phi\rangle_S+\frac{1}{4\pi\epsilon_0}\int_V\rho\,G_N\,d^3x'+\frac{1}{4\pi}\oint_S\frac{\partial\Phi}{\partial n'}\,G_N\,da'", (0, 0.7), 34, 12.5)
        t1 = N("the average over the surface: the free constant of the Neumann problem", (0, -0.4), GLD, 22, 12)
        inner = Circle(radius=0.7, color=EC, stroke_width=5).move_to(P2(-4.2, -2.2))
        outer = DashedVMobject(Circle(radius=1.45, color=GREY_B, stroke_width=3).move_to(P2(-4.2, -2.2)), num_dashes=40)
        t2 = N("customary case, the exterior problem: a finite closed surface plus one at infinity", (2.2, -1.7), WHITE, 22, 8.6)
        t3 = N("S is infinite, so the condition on G_N becomes homogeneous and ⟨Φ⟩ vanishes", (2.2, -3.0), GF, 22, 8.6)
        self.nar("Put this choice into the general formula. The surface term with the potential becomes the potential averaged over the whole boundary. The solution is that average, plus the volume integral with G, plus the surface integral of the given normal derivative. The average is the arbitrary constant we expected from uniqueness. The most common Neumann problem is the exterior one. The volume lies between a finite closed surface and a surface at infinity. Then the total area is infinite, the condition on G becomes simply zero, and the average vanishes.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 [FadeIn(a2), Create(box(a2, EC))],
                 FadeIn(t1),
                 [FadeIn(t2), Create(inner)],
                 Create(outer),
                 FadeIn(t3))

    def sc15_shape(self):
        self.look(70, -90, at=(0.0, 0.1))
        h = ttl("Simple conditions, hard functions")
        c1, c2, c3 = V(-4.6, 0, 0), V(0, 0, 0), V(4.6, 0, 0)
        shapes = [key(ball_surf(c1, 1.1, PHI, 0.35, (8, 14))),
                  key(surf(lambda x, y: (x, y, 0.0), (-1.3, 1.3), (-1.3, 1.3), PHI, 0.35, (6, 6))),
                  key(ball_surf(c3, 1.0, PHI, 0.35, (10, 18), lambda t, p: 1 + 0.35 * np.sin(t) ** 3 * np.cos(3 * p) + 0.12 * np.cos(2 * t)))]
        l = VGroup(N("sphere", (-4.6, -1.65), GREY_B, 22, 3), N("plane", (0, -1.65), GREY_B, 22, 3), N("odd shape", (4.6, -1.65), GREY_B, 22, 3))
        a1 = N("the boundary condition on G is the same for any boundary values", (0, 2.45), GF, 24, 12)
        a2 = N("but G depends on the shape of S", (0, 1.7), GLD, 24, 12)
        a3 = N("often involved, sometimes impossible to find; planes, spheres and cylinders come next", (0, -2.7), WHITE, 22, 12)
        self.flat(h, l, a1, a2, a3)
        turn = lambda m, c, ang: cont(Rotate(m, angle=ang, axis=OUT, about_point=c), 4.0)
        self.nar("Notice how simple the conditions on the Green functions are. They do not depend on the particular boundary values we are given. So one Green function solves every problem with the same geometry. But it does depend on the shape of the surface. Finding it can be quite involved, or even impossible in closed form. Later lectures meet such problems for planes, spheres and cylinders.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 LaggedStart(*[FadeIn(m) for m in shapes], lag_ratio=0.4),
                 [FadeIn(a2), FadeIn(l)],
                 [FadeIn(a3), turn(shapes[1], c2, PI / 3), turn(shapes[2], c3, 2 * PI / 3)],
                 self.go(4.0, 55, -90))

    def sc16_symmetry(self):
        h = ttl("Symmetry of the Green function")
        a0 = E(r"G_D(\mathbf{x},\mathbf{x}')=G_D(\mathbf{x}',\mathbf{x})", (0, 2.45), 42, 9)
        a1 = E(r"\text{Green's theorem with }\ \phi=G(\mathbf{x},\mathbf{y}),\ \ \psi=G(\mathbf{x}',\mathbf{y}),\ \ \mathbf{y}\ \text{integrated}", (0, 1.35), 32, 12)
        a2 = E(r"\int_V\left[\phi\nabla_y^2\psi-\psi\nabla_y^2\phi\right]d^3y=-4\pi\left[G(\mathbf{x},\mathbf{x}')-G(\mathbf{x}',\mathbf{x})\right]", (0, 0.1), 34, 12)
        a3 = E(r"\oint_S\left[\phi\frac{\partial\psi}{\partial n}-\psi\frac{\partial\phi}{\partial n}\right]da_y=0\quad(\phi=\psi=0\ \text{on }S)", (0, -1.25), 34, 12)
        t = N("meaning: source and observation points can be swapped", (-2.2, -2.6), GF, 24, 8)
        t2 = N("Neumann: not automatic, but may be imposed as an extra condition", (0, -3.35), GLD, 22, 12)
        s1, s2 = dot((3.7, -2.6), RHO, 0.15), dot((5.9, -2.6), EC, 0.15)
        sw = DoubleArrow(P2(3.9, -2.6), P2(5.7, -2.6), buff=0, color=GF)
        self.nar("The Dirichlet Green function has a useful symmetry. Exchanging x and x prime leaves it unchanged. To prove it, apply Green's theorem with y as the integration variable. Take phi as the Green function with source x, and psi as the one with source x prime. The volume integral gives minus four pi times the difference of the two values. The surface integral vanishes, because both functions are zero on the boundary. So the two values are equal. Physically, a unit source at one point produces at another the same potential as with the two swapped. For the Neumann function the symmetry is not automatic, but it can be imposed as a separate requirement.",
                 [FadeIn(h)],
                 [FadeIn(a0), Create(box(a0, GF))],
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 [FadeIn(t), FadeIn(s1), FadeIn(s2), Create(sw)],
                 FadeIn(t2))

    def sc17_meaning(self):
        self.look(72, -80, at=(-3.8, 0.1))
        h = ttl("What F means")
        ls = N("unit source at x'", (-3.8, 2.4), REDc, 20, 4)
        li = N("charges outside V", (-3.8, -2.4), BLUEc, 20, 4)
        a1 = E(r"\frac{F(\mathbf{x},\mathbf{x}')}{4\pi\epsilon_0}:\ \text{solves Laplace inside }V", (3.2, 2.3), 32, 6.8)
        t1 = N("so it is the potential of charges outside V", (3.2, 1.2), WHITE, 22, 6.6)
        t2 = N("chosen so that, with the point charge, the surface condition holds", (3.2, 0.0), WHITE, 22, 6.6)
        t3 = N("they depend on where the source x' is: x' is a parameter of F", (3.2, -1.3), GREY_B, 22, 6.6)
        t4 = N("method of images: find F by placing such charges", (3.2, -2.5), GF, 22, 6.6)
        t5 = N("conductors: F is the potential of the induced surface charge", (3.2, -3.4), GLD, 22, 6.6)
        cap = N("dip depth: drawn in proportion to the induced charge", (-3.6, -3.45), GREY_B, 20, 6.4)
        self.flat(h, ls, li, a1, t1, t2, t3, t4, t5, cap)
        u, hh = 0.9, 1.2
        x0 = ValueTracker(0.6)
        pl = plane3(0.0, (-2.4, 2.4), (-1.5, 1.5), GREY_B, 0.22)
        src = always_redraw(lambda: dot3((u * x0.get_value(), 0, u * hh), REDc, 24))
        img = always_redraw(lambda: dot3((u * x0.get_value(), 0, -u * hh), BLUEc, 24).set_stroke(opacity=0.7))
        drop = always_redraw(lambda: dash3((u * x0.get_value(), 0, -u * hh), (u * x0.get_value(), 0, u * hh), GREY_B, 2, 14))

        def sig():
            c = x0.get_value()
            return key(surf(lambda x, y: (u * x, u * y, -u * 7.0 * hh / (TAU * ((x - c) ** 2 + y * y + hh * hh) ** 1.5)),
                            (-2.4, 2.4), (-1.5, 1.5), BLUEc, 0.4, (16, 10)))

        ind = always_redraw(sig)
        om, b = self.narrator("curious", "But what is F, physically?", (-6.3, -2.9), RIGHT)
        self.nar("Finally, what is F physically? Divided by four pi epsilon zero, it solves Laplace's equation inside V. So it is the potential of some system of charges lying outside V. These charges are chosen so that, together with a point charge at x prime, the required condition holds on the surface. The potential at the surface due to the point charge depends on where that charge sits. So the outside charges, and F, must depend on x prime as well. From this point of view, the method of images, coming next, is a way of finding F. And when the boundary is a conductor, F is the potential of the surface charge induced by the point charge.",
                 [FadeIn(h), FadeIn(pl), FadeIn(src), FadeIn(ls), FadeIn(om), FadeIn(b)],
                 [FadeIn(a1), FadeOut(b), FadeOut(om)],
                 [FadeIn(img), FadeIn(drop), FadeIn(li), FadeIn(t1)],
                 [FadeIn(t2)] + self.go(3.0, 74, -95),
                 cont(ApplyMethod(x0.set_value, -1.0), 3.0),
                 [FadeIn(t3), cont(ApplyMethod(x0.set_value, 0.8), 3.0)],
                 [FadeIn(t4)] + self.go(3.0, 70, -65),
                 [FadeOut(img), FadeOut(drop), FadeOut(li), FadeIn(ind), FadeIn(t5), FadeIn(cap)],
                 )
        self.play(ApplyMethod(x0.set_value, -0.8), *self.go(3.0, 83, -75), run_time=3.0)

    # ------------------------------------------------------------ worked uses
    def sc20_free(self):
        h = ttl("First use: no boundaries")
        a1 = E(r"S\to\infty,\qquad F=0,\qquad G=\frac{1}{|\mathbf{x}-\mathbf{x}'|}", (0, 2.1), 40, 10)
        a2 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", (0, 0.4), 44, 10)
        t = N("Coulomb's integral is the simplest Green function solution", (0, -0.8), GLD, 24, 10)
        ch = q((-2.0, -2.4), 1, 0.25)
        rings = VGroup(*[Circle(radius=r, color=PHI, stroke_width=2.5).move_to(P2(-2.0, -2.4)) for r in (0.45, 0.8, 1.15)])
        self.nar("Let us see the machinery work. First, take no boundaries at all, with a field that dies away at infinity. Then nothing is needed outside, and F is zero. The formula reduces to the familiar integral of the charge over distance. So Coulomb's potential is the simplest Green function solution.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 [FadeIn(ch), Create(rings)],
                 [FadeIn(a2), Create(box(a2, PHI))],
                 FadeIn(t))

    def sc21_plane(self):
        self.look(76, -75, at=(-3.9, -1.7))
        h = ttl("A plane boundary: G by construction")
        lv = N("V: z > 0", (-6.0, 2.1), GREY_B, 20, 2)
        a1 = E(r"V:\ z>0,\qquad S:\ \text{the plane }z=0", (3.2, 2.4), 32, 6.6)
        a2 = E(r"R_1^2=(x-x')^2+(y-y')^2+(z-z')^2", (3.2, 1.35), 30, 6.6)
        a3 = E(r"R_2^2=(x-x')^2+(y-y')^2+(z+z')^2", (3.2, 0.4), 30, 6.6)
        a4 = E(r"G_D=\frac{1}{R_1}-\frac{1}{R_2}", (3.2, -0.9), 42, 6.6)
        t1 = N("∇'²F = 0 in V: the image lies at z < 0", (3.2, -2.0), GREY_B, 22, 6.6)
        t2 = N("at z' = 0: R₁ = R₂, so G = 0", (3.2, -2.8), GF, 24, 6.6)
        t3 = N("x ↔ x' leaves R₁ and R₂ unchanged: symmetric", (3.2, -3.5), GLD, 20, 6.6)
        cap = N("shells of constant G, cut open", (-3.9, -3.4), PHI, 20, 5)
        bx = box(a4, GF)
        self.flat(h, lv, a1, a2, a3, a4, t1, t2, t3, cap, bx)
        u, hh = 0.78, 1.2
        pl = plane3(0.0, (-2.2, 2.2), (-1.8, 1.8), GREY_B, 0.25)
        src = dot3((0, 0, u * hh), REDc, 24)
        img = dot3((0, 0, -u * hh), BLUEc, 24).set_stroke(opacity=0.65)

        def shell(c, col, op):
            def r_of(th):
                return root(lambda r: 1 / r - 1 / np.hypot(r * np.sin(th), 2 * hh + r * np.cos(th)) - c, 1e-3, 40.0, 40)
            ths = np.linspace(0.001, PI - 0.001, 60)
            rs = np.array([r_of(t) for t in ths])

            def P(t, p):
                r = np.interp(t, ths, rs)
                return (u * r * np.sin(t) * np.cos(p), u * r * np.sin(t) * np.sin(p), u * (hh + r * np.cos(t)))
            return key(surf(P, (0.001, PI - 0.001), (-20 * DEGREES, 230 * DEGREES), col, op, (10, 18), 0.8, 0.6))

        shells = [shell(1.5, GLD, 0.55), shell(0.6, PHI, 0.35), shell(0.25, EC, 0.2)]
        self.nar("Second, take the region above an infinite plane. We need a Green function that vanishes on the plane. Put the source at height z prime. Add an opposite unit charge at its mirror point, below the plane. The mirror charge lies outside V, so its potential satisfies Laplace's equation inside. The Green function is one over the distance to the source, minus one over the distance to the image. On the plane the two distances are equal, so G vanishes there. These shells are its computed surfaces of constant value, and the outer ones flatten against the plane. It is also unchanged when x and x prime are exchanged, as the symmetry theorem requires.",
                 [FadeIn(h), FadeIn(pl), FadeIn(lv), FadeIn(a1)],
                 still(),
                 [FadeIn(src), FadeIn(a2)],
                 [FadeIn(img), FadeIn(a3)],
                 FadeIn(t1),
                 [FadeIn(a4), Create(bx)],
                 FadeIn(t2),
                 [LaggedStart(*[FadeIn(m) for m in shells], lag_ratio=0.35), FadeIn(cap)],
                 [FadeIn(t3)] + self.go(4.0, 83, -75))

    def sc22_disc_setup(self):
        self.look(68, -65, at=(-3.9, -1.3))
        h = ttl("Given potential on a plane")
        lV = N("disc of radius a held at V, rest at 0, no charge above", (-3.8, -3.35), PHI, 20, 6.2)
        lp = N("point at height z on the axis", (-3.8, 1.7), WHITE, 20, 5)
        a1 = E(r"\mathbf{n}'\ \text{points out of }V:\ \ \frac{\partial}{\partial n'}=-\frac{\partial}{\partial z'}", (3.2, 2.3), 32, 6.8)
        a2 = E(r"\frac{\partial G_D}{\partial n'}\Big|_{z'=0}=-\frac{2z}{\left(s^2+z^2\right)^{3/2}}", (3.2, 0.9), 36, 6.8)
        t = N("s: distance in the plane between the foot of x and x'", (3.2, -0.2), GREY_B, 20, 6.8)
        a3 = E(r"\Phi(\mathbf{x})=-\frac{1}{4\pi}\oint\Phi\,\frac{\partial G_D}{\partial n'}\,da'=\frac{z}{2\pi}\int\frac{\Phi(x',y')}{R^3}\,da'", (3.2, -1.6), 32, 7)
        a4 = N("no charge, so only the surface term remains", (3.2, -2.9), GF, 22, 6.6)
        bx = box(a3, PHI)
        self.flat(h, lV, lp, a1, a2, t, a3, a4, bx)
        base = plane3(0.0, (-2.2, 2.2), (-1.7, 1.7), GREY_B, 0.16)
        disc = key(surf(lambda r, p: (r * np.cos(p), r * np.sin(p), 0.01), (0.001, 1.1), (0, TAU), PHI, 0.7, (3, 24)))
        ax = dash3((0, 0, 0), (0, 0, 2.6), GREY_B, 3, 14)
        P = dot3((0, 0, 2.2), WHITE, 20)
        nv = arrow3((1.9, 0, 0), (1.9, 0, -1.0), GLD, 5, 0.25)
        ln = self.face(N("n'", (0, 0), GLD, 24, 1).move_to(V(2.25, 0, -0.9)))
        ang = ValueTracker(-1.2)

        def el():
            a = ang.get_value()
            p = V(0.75 * np.cos(a), 0.75 * np.sin(a), 0.03)
            return VGroup(line3(p, (0, 0, 2.2), GLD, 4), dot3(p, GLD, 18))

        elem = always_redraw(el)
        self.nar("Now use that Green function on a boundary value problem. A disc of radius a in a conducting plane is held at potential V, and the rest of the plane is at zero. There is no charge above the plane, so only the surface term remains. The outward normal of the region points downward, toward negative z. So the normal derivative is minus the derivative with respect to z prime. Differentiating both terms and setting z prime to zero, the two contributions add. The surface integral then weighs each boundary point by the height over the cube of the distance.",
                 [FadeIn(h), FadeIn(base), FadeIn(disc)],
                 [FadeIn(lV), FadeIn(ax), FadeIn(P), FadeIn(lp)],
                 FadeIn(a4),
                 [FadeIn(nv), FadeIn(ln)],
                 [FadeIn(a1)] + self.go(3.0, 82, -65),
                 [FadeIn(a2), FadeIn(t), FadeIn(elem)] + self.go(3.0, 65, -55),
                 [FadeIn(a3), Create(bx), cont(ApplyMethod(ang.set_value, 4.4), 5.0)])

    def sc23_disc_result(self):
        self.look(68, -60, at=(3.5, -1.9))
        h = ttl("The disc: on the axis and off it")
        a1 = E(r"\Phi(0,0,z)=\frac{Vz}{2\pi}\int_0^a\frac{2\pi s\,ds}{(s^2+z^2)^{3/2}}", (-3.4, 2.3), 34, 6.4)
        a2 = E(r"\Phi(0,0,z)=V\left(1-\frac{z}{\sqrt{a^2+z^2}}\right)", (-3.4, 0.9), 38, 6.4)
        t1 = N("z → 0: Φ → V, the given boundary value", (-3.4, -0.2), GF, 22, 6)
        a3 = E(r"z\gg a:\quad\Phi\approx\frac{Va^2}{2z^2}", (-3.4, -1.3), 36, 6)
        t3 = N("falls like a dipole: charge plus its image", (-3.4, -2.3), GREY_B, 22, 6)
        lc = N("height of surface: computed Φ/V", (3.5, -3.45), PHI, 20, 5.5)
        z1 = N("on the plane z = 0.08 a", (3.5, 1.9), WHITE, 22, 5)
        z2 = N("on the plane z = a", (3.5, 1.9), WHITE, 22, 5)
        bx = box(a2, PHI)
        self.flat(h, a1, a2, t1, a3, t3, lc, z1, z2, bx)
        u = 1.15
        zt = ValueTracker(0.08)
        rho = np.unique(np.concatenate([np.linspace(0, 2.4, 25), np.linspace(0.75, 1.25, 11)]))

        def hill():
            vals = np.array([disc_pot(r, zt.get_value()) for r in rho])

            def P(t, p):
                r = t
                return (u * r * np.cos(p), u * r * np.sin(p), 2.3 * np.interp(r, rho, vals))
            return key(surf(P, (0.001, 2.4), (0, TAU), PHI, 0.5, (16, 24)))

        s = always_redraw(hill)
        floor = VGroup(ring3((0, 0, 0), u * 1.0, GLD, 6), ring3((0, 0, 0), u * 2.4, GREY_B, 2))
        om, b = self.narrator("thinking", "Does it return V on the disc?", (5.9, -2.6), LEFT)
        self.nar("On the axis the integral is elementary. In polar coordinates on the disc, the element of area is two pi s d s. The result is V times one minus z over the square root of a squared plus z squared. Right at the plane it equals V, matching the data we put in. Far away it falls off as one over z squared, like a dipole, which is what a charge and its image look like. Off the axis there is no such simple formula, but the same integral still works. Here it has been evaluated numerically, as a height over a plane just above the disc. Climb away from the disc, and the flat top melts into a low, broad hill.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 [FadeIn(a2), Create(bx), FadeIn(om), FadeIn(b)],
                 FadeIn(t1),
                 [FadeIn(a3), FadeIn(t3), FadeOut(b), FadeOut(om)],
                 [FadeIn(floor), FadeIn(lc)],
                 [FadeIn(s), FadeIn(z1)],
                 [cont(ApplyMethod(zt.set_value, 1.0), 5.0), FadeOut(z1), FadeIn(z2)] + self.go(4.0, 72, -30))

    def sc24_neumann_use(self):
        self.look(70, -65, at=(-4.1, -1.5))
        h = ttl("A Neumann example")
        a1 = E(r"G_N=\frac{1}{R_1}+\frac{1}{R_2},\qquad\frac{\partial G_N}{\partial n'}=0\ \text{ on }z'=0", (2.9, 2.35), 32, 7.2)
        t0 = N("half space: S is infinite, so zero is the right condition", (2.9, 1.45), GREY_B, 20, 7)
        a2 = E(r"\frac{\partial\Phi}{\partial n'}=-\frac{\partial\Phi}{\partial z'}=E_z=E_0\ \text{ on the disc, }0\text{ outside}", (2.9, 0.45), 30, 7.2)
        a3 = E(r"\Phi(0,0,z)=\frac{1}{4\pi}\int_0^a E_0\,\frac{2}{\sqrt{s^2+z^2}}\,2\pi s\,ds", (2.9, -0.8), 34, 7.2)
        a4 = E(r"\Phi(0,0,z)=E_0\left(\sqrt{a^2+z^2}-z\right)", (2.9, -2.1), 40, 7)
        t = N("far away (z much larger than a):  Φ ≈ E₀a²/2z, a point source", (2.9, -3.2), GF, 22, 7)
        lb = N("normal field E₀ on a disc", (-4.1, -3.4), EC, 20, 4.6)
        bx = box(a4, EC)
        self.flat(h, a1, t0, a2, a3, a4, t, lb, bx)
        base = plane3(0.0, (-2.1, 2.1), (-1.7, 1.7), GREY_B, 0.16)
        disc = key(surf(lambda r, p: (r * np.cos(p), r * np.sin(p), 0.01), (0.001, 1.1), (0, TAU), EC, 0.6, (3, 24)))
        arrs = VGroup(arrow3((0, 0, 0.02), (0, 0, 1.0), EC, 4),
                      *[arrow3((0.75 * np.cos(a), 0.75 * np.sin(a), 0.02), (0.75 * np.cos(a), 0.75 * np.sin(a), 1.0), EC, 4)
                        for a in np.linspace(0, TAU, 8, endpoint=False)])
        ax = dash3((0, 0, 1.05), (0, 0, 2.6), GREY_B, 3, 9)
        P = dot3((0, 0, 2.4), WHITE, 20)
        self.nar("The Neumann case works the same way. Over the plane, add the image with the same sign, so the normal derivative of G vanishes. The surface is infinite here, so zero is the correct condition and the average drops out. Suppose the normal field equals E zero on a disc and zero elsewhere. On the plane both distances are equal, so G is two over the distance. The integral on the axis is again elementary. The potential is E zero times the square root of a squared plus z squared, minus z. Far away it falls off as one over z, like a single point source.",
                 [FadeIn(h), FadeIn(base)],
                 [FadeIn(a1)],
                 FadeIn(t0),
                 [FadeIn(disc), FadeIn(arrs), FadeIn(lb), FadeIn(a2)],
                 [FadeIn(ax), FadeIn(P), FadeIn(a3)],
                 self.go(3.0, 72, -30),
                 [FadeIn(a4), Create(bx)],
                 FadeIn(t))

    def sc30_summary(self):
        h = ttl("Recap: the formal solution")
        ps = VGroup(pill("G = 1/R + F, with F harmonic inside V", GF, 9.6, 0.8, 22),
                    pill("Dirichlet: G = 0 on S, data Φ on S", PHI, 9.6, 0.8, 22),
                    pill("Neumann: ∂G/∂n' = -4π/S, data ∂Φ/∂n", EC, 9.6, 0.8, 22),
                    pill("G_D is symmetric; F comes from charges outside V", GLD, 9.6, 0.8, 22)).arrange(DOWN, buff=0.4).move_to(P2(0, -0.1))
        ps = with_icons(ps, ["spike", "grounded", "surfcurrent", "mirror"])
        self.nar("Here is the whole method. Write the Green function as one over R plus a harmonic F. For Dirichlet data make it vanish on the boundary. For Neumann data give it the constant normal derivative fixed by Gauss. The Dirichlet function is symmetric, and F can be pictured as charges outside the region. Next we find such charges explicitly, with the method of images.",
                 [FadeIn(h)],
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 still())

    def sc99_end(self):
        self.end_card("Lecture J04", "Method of images, Green function from images")
