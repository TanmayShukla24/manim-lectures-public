"""J03: Formal solution of the Poisson equation with the Green function. Jackson 3rd ed, recap of 1.8, then 1.10, then worked uses."""
from jhelp_a import *


class J03(PH):
    def sc00_title(self):
        self.title_card("J03", "Formal solution of the Poisson equation with the Green function")

    def sc01_recap(self):
        h = sec("1.8", "Recap: where we stand")
        V = blob((-4.0, -0.3), 2.0, 1.8, RHO, 1.3, 5, 0.08)
        ch = VGroup(q((-4.6, 0.1), 1, 0.17), q((-3.3, -0.8), -1, 0.17))
        P = dot((-3.3, 0.6))
        lp = N("x", (-3.0, 0.8), WHITE, 22, 1)
        lv = N("V with surface S", (-4.0, -2.8), RHO, 22, 4)
        a0 = E(r"\nabla^2\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)=-4\pi\delta(\mathbf{x}-\mathbf{x}')\qquad(1.31)", (2.8, 2.3), 32, 7.4)
        a1 = E(r"\int_V(\phi\nabla^2\psi-\psi\nabla^2\phi)\,d^3x=\oint_S\left[\phi\frac{\partial\psi}{\partial n}-\psi\frac{\partial\phi}{\partial n}\right]da\qquad(1.35)", (2.8, 0.9), 30, 7.6)
        a2 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_V\frac{\rho}{R}\,d^3x'+\frac{1}{4\pi}\oint_S\left[\frac1R\frac{\partial\Phi}{\partial n'}-\Phi\frac{\partial}{\partial n'}\frac1R\right]da'\quad(1.36)", (2.8, -0.7), 30, 7.6)
        t = N("needs both Φ and ∂Φ/∂n on S: not yet a solution", (2.8, -2.0), REDc, 22, 7.4)
        t2 = N("uniqueness (1.9): one of the two is enough", (2.8, -3.0), GF, 22, 7.4)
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
        h = sec("1.10", "Green functions")
        a1 = E(r"\nabla'^2G(\mathbf{x},\mathbf{x}')=-4\pi\,\delta(\mathbf{x}-\mathbf{x}')\qquad(1.39)", (2.7, 2.2), 38, 7.4)
        a2 = E(r"G(\mathbf{x},\mathbf{x}')=\frac{1}{|\mathbf{x}-\mathbf{x}'|}+F(\mathbf{x},\mathbf{x}')\qquad(1.40)", (2.7, 0.6), 38, 7.4)
        a3 = E(r"\nabla'^2F(\mathbf{x},\mathbf{x}')=0\quad\text{inside }V\qquad(1.41)", (2.7, -1.0), 36, 7.4)
        t1 = N("one source function among many: F is free", (2.7, -2.2), GLD, 22, 7)
        t2 = N("choose F to remove one surface integral", (2.7, -3.1), GF, 22, 7)
        V = blob((-4.3, -0.3), 1.8, 1.7, RHO, 1.3, 5, 0.08)
        src = dot((-4.7, 0.2), RHO, 0.14)
        ls = N("x'", (-4.35, 0.35), RHO, 22, 1)
        rings = VGroup(*[Circle(radius=r, color=PHI, stroke_width=2.5).move_to(src) for r in (0.25, 0.55, 0.9)])
        ext = q((-6.4, 2.2), -1, 0.18)
        le = N("source of F: outside V", (-4.2, -2.7), GREY_B, 20, 5)
        self.nar("The formal solution uses a more general kind of function. In the last result we took one over the distance, the potential of a unit point source. It is only one member of a family. A Green function is any function whose Laplacian in x prime is minus four pi times the delta function. In general it equals one over the distance plus another function F. F must satisfy Laplace's equation everywhere inside V. That freedom is the whole point. We may choose F to suit the boundary, so that one of the two surface integrals disappears. F is the potential of charges that lie outside the region, so it adds no new source inside.",
                 [FadeIn(h), Create(V)],
                 [FadeIn(src), FadeIn(ls), Create(rings)],
                 still(),
                 FadeIn(a1),
                 [FadeIn(a2), Create(box(a2, GF))],
                 FadeIn(a3),
                 FadeIn(t1),
                 FadeIn(t2),
                 [FadeIn(ext), FadeIn(le)])

    def sc11_general(self):
        h = sec("1.10", "The general formula")
        a1 = E(r"\phi=\Phi,\qquad\psi=G(\mathbf{x},\mathbf{x}')", (0, 2.45), 38, 10)
        a2 = E(r"\int_V\left[\Phi\nabla'^2G-G\nabla'^2\Phi\right]d^3x'=\oint_S\left[\Phi\frac{\partial G}{\partial n'}-G\frac{\partial\Phi}{\partial n'}\right]da'", (0, 1.25), 34, 11.5)
        a3 = E(r"-4\pi\,\Phi(\mathbf{x})+\frac{1}{\epsilon_0}\int_VG\,\rho(\mathbf{x}')\,d^3x'=\oint_S\left[\Phi\frac{\partial G}{\partial n'}-G\frac{\partial\Phi}{\partial n'}\right]da'", (0, -0.15), 34, 11.5)
        a4 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_V\rho(\mathbf{x}')\,G\,d^3x'+\frac{1}{4\pi}\oint_S\left[G\frac{\partial\Phi}{\partial n'}-\Phi\frac{\partial G}{\partial n'}\right]da'\qquad(1.42)", (0, -1.85), 36, 12.5)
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
        h = sec("1.10", "Dirichlet Green function")
        a1 = E(r"G_D(\mathbf{x},\mathbf{x}')=0\quad\text{for }\mathbf{x}'\text{ on }S\qquad(1.43)", (2.8, 2.3), 36, 7.4)
        a2 = E(r"\oint_S G_D\frac{\partial\Phi}{\partial n'}\,da'=0", (2.8, 1.0), 36, 7)
        a3 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_V\rho(\mathbf{x}')\,G_D\,d^3x'-\frac{1}{4\pi}\oint_S\Phi(\mathbf{x}')\,\frac{\partial G_D}{\partial n'}\,da'\qquad(1.44)", (2.8, -0.7), 32, 8)
        t1 = N("charge inside", (1.0, -1.9), RHO, 22, 4)
        t2 = N("potential given on S", (5.0, -1.9), PHI, 22, 4)
        t3 = N("∂Φ/∂n on S is never needed", (2.8, -3.0), GF, 24, 7)
        V = blob((-4.3, -0.3), 1.8, 1.7, PHI, 1.3, 7, 0.06)
        src = dot((-4.6, 0.2), RHO, 0.13)
        zeros = VGroup(*[dot(blob_pt((-4.3, -0.3), 1.8, 1.7, t, 1.3), WHITE, 0.08) for t in np.linspace(0, TAU, 18, endpoint=False)])
        lz = N("G = 0 on the whole boundary", (-4.3, -2.8), WHITE, 20, 5)
        self.nar("For the Dirichlet problem we know the potential on S but not its normal derivative. So demand that the Green function vanishes when x prime lies on the surface. Then the term with the unknown normal derivative drops out. The solution is a volume integral over the charge, plus a surface integral of the given potential. The surface integral is weighted by the normal derivative of the Green function. Everything on the right is now known. We never need the normal derivative of the potential on the boundary.",
                 [FadeIn(h), Create(V), FadeIn(src)],
                 [FadeIn(a1), FadeIn(zeros), FadeIn(lz)],
                 FadeIn(a2),
                 [FadeIn(a3), Create(box(a3, PHI)), FadeIn(t1)],
                 FadeIn(t2),
                 still(),
                 FadeIn(t3))

    def sc13_neumann(self):
        h = sec("1.10", "Neumann: the obvious choice fails")
        a0 = E(r"\text{tempting: }\ \frac{\partial G_N}{\partial n'}=0\ \text{ on }S", (2.9, 2.3), 36, 7)
        a1 = E(r"\int_V\nabla'^2G\,d^3x'=-4\pi", (2.9, 1.1), 36, 7)
        a2 = E(r"\oint_S\frac{\partial G}{\partial n'}\,da'=-4\pi", (2.9, -0.1), 40, 7)
        a3 = E(r"\frac{\partial G_N}{\partial n'}=-\frac{4\pi}{S}\ \text{ for }\mathbf{x}'\text{ on }S\qquad(1.45)", (2.9, -1.6), 38, 7.4)
        t = N("S: total area of the boundary", (2.9, -2.6), GREY_B, 22, 7)
        cross = VGroup(Line(P2(0.3, 2.0), P2(5.5, 2.6), color=REDc, stroke_width=5))
        S = Circle(radius=1.8, color=EC, stroke_width=5).move_to(P2(-4.2, -0.2))
        src = dot((-4.2, -0.2), RHO, 0.15)
        flux = VGroup(*[vec((-4.2 + 2.6 * np.cos(a), -0.2 + 2.6 * np.sin(a)), (-4.2 + 1.8 * np.cos(a), -0.2 + 1.8 * np.sin(a)), GF, 4) for a in np.linspace(0, TAU, 12, endpoint=False)])
        gl = N("arrows: ∇G, pointing inward", (-4.2, 2.7), GF, 20, 5)
        chk = E(r"\text{sphere, source at centre: }\ \frac{\partial}{\partial n'}\frac{1}{r'}=-\frac{1}{a^2}=-\frac{4\pi}{4\pi a^2}", (0, -3.4), 30, 11)
        self.nar("For the Neumann problem we know the normal derivative and not the potential. The natural guess is to demand that the normal derivative of G vanishes on S. That would remove the unwanted term. But Gauss's theorem forbids it. Integrate the defining equation over the volume and you get minus four pi. By the divergence theorem, this is the flux of the gradient of G out through the surface. So the normal derivative cannot be zero everywhere. The simplest allowed choice is a constant, minus four pi divided by the total area S. A point source at the centre of a sphere shows it directly.",
                 [FadeIn(h), Create(S), FadeIn(src)],
                 FadeIn(a0),
                 still(),
                 [Create(cross)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(flux), FadeIn(gl)],
                 still(),
                 [FadeIn(a3), FadeIn(t), Create(box(a3, EC))],
                 FadeIn(chk))

    def sc14_neumsol(self):
        h = sec("1.10", "The Neumann solution")
        a1 = E(r"-\frac{1}{4\pi}\oint_S\Phi\frac{\partial G_N}{\partial n'}\,da'=\frac{1}{S}\oint_S\Phi\,da'=\langle\Phi\rangle_S", (0, 2.3), 36, 11)
        a2 = E(r"\Phi(\mathbf{x})=\langle\Phi\rangle_S+\frac{1}{4\pi\epsilon_0}\int_V\rho\,G_N\,d^3x'+\frac{1}{4\pi}\oint_S\frac{\partial\Phi}{\partial n'}\,G_N\,da'\qquad(1.46)", (0, 0.7), 34, 12.5)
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
        h = sec("1.10", "Simple conditions, hard functions")
        shapes = VGroup(Circle(radius=0.9, color=PHI, stroke_width=4).move_to(P2(-4.8, 0.3)),
                        Line(P2(-1.3, -0.5), P2(1.3, -0.5), color=PHI, stroke_width=6),
                        blob((4.6, 0.3), 1.0, 0.9, PHI, 2.0, 4))
        l = VGroup(N("sphere", (-4.8, -1.1), GREY_B, 22, 3), N("plane", (0, -1.1), GREY_B, 22, 3), N("odd shape", (4.6, -1.1), GREY_B, 22, 3))
        a1 = N("the boundary condition on G is the same for any boundary values", (0, 2.4), GF, 24, 12)
        a2 = N("but G depends on the shape of S", (0, 1.6), GLD, 24, 12)
        a3 = N("often involved, sometimes impossible to find; examples in Chapters 2 and 3", (0, -2.4), WHITE, 22, 12)
        self.nar("Notice how simple the conditions on the Green functions are. They do not depend on the particular boundary values we are given. So one Green function solves every problem with the same geometry. But it does depend on the shape of the surface. Finding it can be quite involved, or even impossible in closed form. The next chapters meet such problems for planes, spheres and cylinders.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 LaggedStart(*[Create(s) for s in shapes], lag_ratio=0.4),
                 [FadeIn(a2), FadeIn(l)],
                 FadeIn(a3),
                 still())

    def sc16_symmetry(self):
        h = sec("1.10", "Symmetry of the Green function")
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
        h = sec("1.10", "What F means")
        pl = Line(P2(-6.6, -0.5), P2(-0.8, -0.5), color=GREY_B, stroke_width=7)
        src = q((-3.7, 1.1), 1, 0.24)
        img = q((-3.7, -2.1), -1, 0.24).set_opacity(0.75)
        ls = N("unit source at x'", (-1.9, 1.3), REDc, 20, 3)
        li = N("charges outside V", (-1.9, -2.3), BLUEc, 20, 3)
        ind = VGroup(*[N("-", (-4.7 + d, -0.75), BLUEc, 26, 1) for d in (-1.8, -1.2, -0.7, -0.35, 0.0, 0.35, 0.7, 1.2, 1.8)])
        a1 = E(r"\frac{F(\mathbf{x},\mathbf{x}')}{4\pi\epsilon_0}:\ \text{solves Laplace inside }V", (3.2, 2.3), 32, 6.8)
        t1 = N("so it is the potential of charges outside V", (3.2, 1.2), WHITE, 22, 6.6)
        t2 = N("chosen so that, with the point charge, Φ = 0 (or ∂Φ/∂n = 0) on S", (3.2, 0.0), WHITE, 22, 6.6)
        t3 = N("they depend on where the source x' is: x' is a parameter of F", (3.2, -1.3), GREY_B, 22, 6.6)
        t4 = N("method of images: find F by placing such charges (Chapter 2)", (3.2, -2.5), GF, 22, 6.6)
        t5 = N("conductors: F is the potential of the induced surface charge", (3.2, -3.4), GLD, 22, 6.6)
        self.nar("Finally, what is F physically? Divided by four pi epsilon zero, it solves Laplace's equation inside V. So it is the potential of some system of charges lying outside V. These charges are chosen so that, together with a point charge at x prime, the potential or its normal derivative vanishes on the surface. The potential at the surface due to the point charge depends on where that charge sits. So the outside charges, and F, must depend on x prime as well. From this point of view, the method of images of the next chapter is a way of finding F. And when the boundary is a conductor, F is the potential of the surface charge induced by the point charge.",
                 [FadeIn(h), Create(pl), FadeIn(src), FadeIn(ls)],
                 FadeIn(a1),
                 [FadeIn(img), FadeIn(li), FadeIn(t1)],
                 FadeIn(t2),
                 still(),
                 [FadeIn(t3), cont(src.animate.shift(LEFT * 1.0), 2.0)],
                 [FadeIn(t4), cont(img.animate.shift(LEFT * 1.0), 2.0)],
                 [FadeOut(img), FadeOut(li), FadeIn(ind), FadeIn(t5)])

    # ------------------------------------------------------------ worked uses
    def sc20_free(self):
        h = sec("Use 1", "No boundaries")
        a1 = E(r"S\to\infty,\qquad F=0,\qquad G=\frac{1}{|\mathbf{x}-\mathbf{x}'|}", (0, 2.1), 40, 10)
        a2 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", (0, 0.4), 44, 10)
        t = N("(1.17) is the simplest case of (1.44)", (0, -0.8), GLD, 24, 10)
        ch = q((-2.0, -2.4), 1, 0.25)
        rings = VGroup(*[Circle(radius=r, color=PHI, stroke_width=2.5).move_to(P2(-2.0, -2.4)) for r in (0.45, 0.8, 1.15)])
        self.nar("Let us see the machinery work. First, take no boundaries at all, with a field that dies away at infinity. Then nothing is needed outside, and F is zero. The formula reduces to the familiar integral of the charge over distance. So Coulomb's potential is the simplest Green function solution.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 [FadeIn(ch), Create(rings)],
                 [FadeIn(a2), Create(box(a2, PHI))],
                 FadeIn(t))

    def sc21_plane(self):
        h = sec("Use 2", "A plane boundary: G by construction")
        y0, cx = -1.9, -3.8
        xs_, zs_ = 0.0, 1.3
        def G(x, y):
            r1 = np.sqrt((x - cx - xs_) ** 2 + (y - y0 - zs_) ** 2 + 0.004)
            r2 = np.sqrt((x - cx - xs_) ** 2 + (y - y0 + zs_) ** 2 + 0.004)
            return 1 / r1 - 1 / r2
        cs = contours(G, [0.08, 0.16, 0.3, 0.5, 0.85, 1.5, 3.0], (-6.8, -0.8), (y0 + 0.001, 2.6), col=PHI, w=2.5, n=200)
        cs = VGroup(*[m for m in cs if m.width > 1.0])  # drop corner stubs
        pl = Line(P2(-6.8, y0), P2(-0.8, y0), color=WHITE, stroke_width=7)
        src = q((cx, y0 + zs_), 1, 0.22)
        img = q((cx, y0 - zs_), -1, 0.22).set_opacity(0.6)
        lv = N("V: z > 0", (-6.0, 2.1), GREY_B, 20, 2)
        a1 = E(r"V:\ z>0,\qquad S:\ \text{the plane }z=0", (3.2, 2.4), 32, 6.6)
        a2 = E(r"R_1^2=(x-x')^2+(y-y')^2+(z-z')^2", (3.2, 1.35), 30, 6.6)
        a3 = E(r"R_2^2=(x-x')^2+(y-y')^2+(z+z')^2", (3.2, 0.4), 30, 6.6)
        a4 = E(r"G_D=\frac{1}{R_1}-\frac{1}{R_2}", (3.2, -0.9), 42, 6.6)
        t1 = N("∇'²F = 0 in V: the image lies at z < 0", (3.2, -2.0), GREY_B, 22, 6.6)
        t2 = N("at z' = 0: R₁ = R₂, so G = 0", (3.2, -2.8), GF, 24, 6.6)
        t3 = N("x ↔ x' leaves R₁ and R₂ unchanged: symmetric", (3.2, -3.5), GLD, 20, 6.6)
        self.nar("Second, take the region above an infinite plane. We need a Green function that vanishes on the plane. Put the source at height z prime. Add an opposite unit charge at its mirror point, below the plane. The mirror charge lies outside V, so its potential satisfies Laplace's equation inside. The Green function is one over the distance to the source, minus one over the distance to the image. On the plane the two distances are equal, so G vanishes there. The curves are its computed level lines, which flatten onto the plane. It is also unchanged when x and x prime are exchanged, as the symmetry theorem requires.",
                 [FadeIn(h), Create(pl), FadeIn(lv), FadeIn(a1)],
                 still(),
                 [FadeIn(src), FadeIn(a2)],
                 [FadeIn(img), FadeIn(a3)],
                 FadeIn(t1),
                 [FadeIn(a4), Create(box(a4, GF))],
                 FadeIn(t2),
                 Create(cs),
                 FadeIn(t3))

    def sc22_disc_setup(self):
        h = sec("Use 3", "Given potential on a plane")
        base = Line(P2(-6.8, -2.2), P2(-0.8, -2.2), color=GREY_B, stroke_width=5)
        disc = Line(P2(-5.0, -2.2), P2(-2.6, -2.2), color=PHI, stroke_width=12)
        lV = N("disc radius a held at V, rest at 0, no charge above", (-3.8, -2.9), PHI, 20, 5.8)
        P = dot((-3.8, 0.8))
        lp = N("point at height z on the axis", (-3.8, 1.3), WHITE, 20, 5)
        nv = vec((-0.9, -2.2), (-0.9, -3.0), GLD, 4)
        ln = N("n'", (-0.65, -2.8), GLD, 22, 1)
        a1 = E(r"\mathbf{n}'\ \text{points out of }V:\ \ \frac{\partial}{\partial n'}=-\frac{\partial}{\partial z'}", (3.2, 2.3), 32, 6.8)
        a2 = E(r"\frac{\partial G_D}{\partial n'}\Big|_{z'=0}=-\frac{2z}{\left(s^2+z^2\right)^{3/2}}", (3.2, 0.9), 36, 6.8)
        t = N("s: distance in the plane between the foot of x and x'", (3.2, -0.2), GREY_B, 20, 6.8)
        a3 = E(r"\Phi(\mathbf{x})=-\frac{1}{4\pi}\oint\Phi\,\frac{\partial G_D}{\partial n'}\,da'=\frac{z}{2\pi}\int\frac{\Phi(x',y')}{R^3}\,da'", (3.2, -1.6), 32, 7)
        a4 = N("no charge, so only the surface term of (1.44) remains", (3.2, -2.9), GF, 22, 6.6)
        self.nar("Now use that Green function on a boundary value problem. A disc of radius a in a conducting plane is held at potential V, and the rest of the plane is at zero. There is no charge above the plane, so only the surface term remains. The outward normal of the region points downward, toward negative z. So the normal derivative is minus the derivative with respect to z prime. Differentiating both terms and setting z prime to zero, the two contributions add. The surface integral then weighs each boundary point by the height over the cube of the distance.",
                 [FadeIn(h), Create(base), Create(disc)],
                 [FadeIn(lV), FadeIn(P), FadeIn(lp)],
                 FadeIn(a4),
                 [FadeIn(nv), FadeIn(ln)],
                 FadeIn(a1),
                 [FadeIn(a2), FadeIn(t)],
                 [FadeIn(a3), Create(box(a3, PHI))])

    def sc23_disc_result(self):
        h = sec("Use 3", "The disc: result on the axis and off it")
        a1 = E(r"\Phi(0,0,z)=\frac{Vz}{2\pi}\int_0^a\frac{2\pi s\,ds}{(s^2+z^2)^{3/2}}", (-3.4, 2.3), 34, 6.4)
        a2 = E(r"\Phi(0,0,z)=V\left(1-\frac{z}{\sqrt{a^2+z^2}}\right)", (-3.4, 0.9), 38, 6.4)
        t1 = N("z → 0: Φ → V, the given boundary value", (-3.4, -0.2), GF, 22, 6)
        a3 = E(r"z\gg a:\quad\Phi\approx\frac{Va^2}{2z^2}", (-3.4, -1.3), 36, 6)
        t3 = N("falls like a dipole: charge plus its image", (-3.4, -2.3), GREY_B, 22, 6)
        # numerical potential above the disc, from the surface integral
        a = 1.0
        xs = np.linspace(-3.0, 3.0, 121)
        zs = np.linspace(0.04, 3.2, 70)
        rr, th = np.meshgrid((np.arange(120) + 0.5) / 120 * a, (np.arange(160) + 0.5) / 160 * TAU)
        px, py = rr * np.cos(th), rr * np.sin(th)
        wt = rr * (a / 120) * (TAU / 160)
        Z = np.array([[z / TAU * np.sum(wt / ((x - px) ** 2 + py ** 2 + z * z) ** 1.5) for x in xs] for z in zs])
        ox, oy, sc = 3.4, -2.3, 0.95
        gen = contourpy.contour_generator(ox + sc * xs, oy + sc * zs, Z)
        cs = VGroup()
        for lv in (0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.9):
            for line in gen.lines(lv):
                if len(line) > 3:
                    m = VMobject(color=PHI, stroke_width=2.5)
                    m.set_points_as_corners([P2(x, y) for x, y in line])
                    cs.add(m)
        base = Line(P2(ox - 3.0, oy), P2(ox + 3.0, oy), color=GREY_B, stroke_width=4)
        disc = Line(P2(ox - sc * a, oy), P2(ox + sc * a, oy), color=GLD, stroke_width=10)
        lc = N("computed level lines of Φ/V", (3.4, -3.1), PHI, 20, 5.5)
        self.nar("On the axis the integral is elementary. In polar coordinates on the disc, the element of area is two pi s d s. The result is V times one minus z over the square root of a squared plus z squared. Right at the plane it equals V, matching the data we put in. Far away it falls off as one over z squared, like a dipole, which is what a charge and its image look like. Off the axis there is no such simple formula, but the same integral still works. Here it has been evaluated numerically, and the level lines show the potential leaking out of the disc.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 [FadeIn(a2), Create(box(a2, PHI))],
                 FadeIn(t1),
                 [FadeIn(a3), FadeIn(t3)],
                 [Create(base), Create(disc)],
                 [Create(cs), FadeIn(lc)])

    def sc24_neumann_use(self):
        h = sec("Use 4", "A Neumann example")
        a1 = E(r"G_N=\frac{1}{R_1}+\frac{1}{R_2},\qquad\frac{\partial G_N}{\partial n'}=0\ \text{ on }z'=0", (2.9, 2.35), 32, 7.2)
        t0 = N("half space: S is infinite, so zero is the right condition", (2.9, 1.45), GREY_B, 20, 7)
        a2 = E(r"\frac{\partial\Phi}{\partial n'}=-\frac{\partial\Phi}{\partial z'}=E_z=E_0\ \text{ on the disc, }0\text{ outside}", (2.9, 0.45), 30, 7.2)
        a3 = E(r"\Phi(0,0,z)=\frac{1}{4\pi}\int_0^a E_0\,\frac{2}{\sqrt{s^2+z^2}}\,2\pi s\,ds", (2.9, -0.8), 34, 7.2)
        a4 = E(r"\Phi(0,0,z)=E_0\left(\sqrt{a^2+z^2}-z\right)", (2.9, -2.1), 40, 7)
        t = N("far away (z much larger than a):  Φ ≈ E₀a²/2z, a point source", (2.9, -3.2), GF, 22, 7)
        base = Line(P2(-6.8, -2.2), P2(-1.4, -2.2), color=GREY_B, stroke_width=5)
        disc = Line(P2(-5.1, -2.2), P2(-3.1, -2.2), color=EC, stroke_width=12)
        arrs = VGroup(*[vec((x, -2.1), (x, -1.1), EC, 4) for x in (-4.9, -4.5, -4.1, -3.7, -3.3)])
        P = dot((-4.1, 0.9))
        lb = N("normal field E₀ on a disc", (-4.1, -2.8), EC, 20, 4.6)
        self.nar("The Neumann case works the same way. Over the plane, add the image with the same sign, so the normal derivative of G vanishes. The surface is infinite here, so zero is the correct condition and the average drops out. Suppose the normal field equals E zero on a disc and zero elsewhere. On the plane both distances are equal, so G is two over the distance. The integral on the axis is again elementary. The potential is E zero times the square root of a squared plus z squared, minus z. Far away it falls off as one over z, like a single point source.",
                 [FadeIn(h), Create(base)],
                 [FadeIn(a1)],
                 FadeIn(t0),
                 [Create(disc), Create(arrs), FadeIn(lb), FadeIn(a2)],
                 [FadeIn(P), FadeIn(a3)],
                 still(),
                 [FadeIn(a4), Create(box(a4, EC))],
                 FadeIn(t))

    def sc30_summary(self):
        h = sec("Recap", "The formal solution")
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
        self.end_card("J04", "Method of images, Green function from images")
