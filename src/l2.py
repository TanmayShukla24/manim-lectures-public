from ph import *


def charge(pos, q=1, r=0.22):
    return chg(np.array([pos[0], pos[1], 0.0]), q, r)


def row(*m, buff=0.16):
    return VGroup(*m).arrange(RIGHT, buff=buff)


def blob(c, a=3.0, b=2.0, col=GLD, w=5):
    pts = []
    for t in np.linspace(0, TAU, 60, endpoint=False):
        r = 1 + 0.10 * np.cos(3 * t) + 0.07 * np.sin(2 * t)
        pts.append(np.array([c[0] + a * r * np.cos(t), c[1] + b * r * np.sin(t), 0.0]))
    m = VMobject(color=col, stroke_width=w)
    m.set_points_smoothly(pts + [pts[0]])
    return m


def sheetG(x, x0):
    return np.where(x < x0, (x + 5) * (5 - x0) / 10.0, (x0 + 5) * (5 - x) / 10.0)


def string_curve(xs_f, base_y, col=PHI):
    def y(x):
        return base_y - 0.4 * sum(f * float(sheetG(np.array(x), x0)) for x0, f in xs_f)
    m = ParametricFunction(lambda t: np.array([t, y(t), 0.0]), t_range=[-5, 5, 0.1], color=col, stroke_width=5)
    return m


class Lecture2(PH):
    def sc00_title(self):
        self.title_card("Lecture 2", "Boundary value problems and the Green function")

    def sc00b_recap(self):
        h = ttl("Last time")
        l1 = X(r"\mathbf{E}=-\nabla\Phi-\frac{\partial\mathbf{A}}{\partial t}", 40).move_to(P2(0, 1.4))
        l2 = X(r"\nabla^2\Phi=-\frac{\rho}{\epsilon_0}", 46).move_to(P2(0, -0.3))
        p = pill("today: what if there are boundaries?", GLD, 7.2).move_to(P2(0, -2.0))
        wall = Line(P2(4.6, -0.9), P2(4.6, 1.5), color=GREY_B, stroke_width=8)
        q = charge((3.5, 0.3), 1, 0.2)
        free = X(r"\Phi=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}d^3r'", 32).move_to(P2(-1.0, -0.3))
        self.nar("Last time we met Maxwell's equations and the potentials. They trade the two fields for a scalar potential and a vector potential. For static charges the scalar potential obeys Poisson's equation. In empty space its solution is a sum of Coulomb terms, one for every piece of charge. Today we ask what changes when a boundary is in the way.",
                 FadeIn(h),
                 FadeIn(l1),
                 FadeIn(l2),
                 [FadeOut(l2), FadeIn(free)],
                 [FadeIn(wall), FadeIn(q), FadeIn(p)])

    def sc01_problem(self):
        h = ttl("Real problems have edges")
        c = P2(-2.8, -0.2)
        bl = blob(c)
        qs = VGroup(charge((-3.7, 0.6), 1), charge((-2.0, -0.5), -1), charge((-3.1, -0.9), 1))
        lv = Text("V", font_size=34, color=GREY_B).move_to(P2(-4.6, 1.2))
        ls = Text("S", font_size=34, color=GLD).move_to(P2(0.9, 0.3))
        e1 = X(r"\nabla^2\Phi=-\frac{\rho}{\epsilon_0}", 40).move_to(P2(3.6, 1.2))
        t1 = tg("only inside V", P2(3.6, 0.3), GREY_B, 24, 4.5)
        t2 = tg("on S we are told Φ, or its normal derivative", P2(3.6, -1.1), GLD, 26, 5.2)
        self.nar("Real problems have edges. A region of space V is bounded by a surface S, perhaps a metal plate or the walls of a box. Inside there are charges, and we want the potential everywhere in V. The equation is still Poisson's equation, but it only holds inside V. What happens at the surface must be given to us as extra information, a boundary condition.",
                 FadeIn(h),
                 [Create(bl), FadeIn(lv), FadeIn(ls)],
                 FadeIn(qs),
                 [FadeIn(e1), FadeIn(t1)],
                 FadeIn(t2))

    def sc02_bc(self):
        h = ttl("Two kinds of boundary condition")
        d_t = Text("Dirichlet: Φ given", font_size=28, color=PHI).move_to(P2(-3.2, 2.3))
        n_t = Text("Neumann: ∂Φ/∂n given", font_size=28, color=EC).move_to(P2(3.2, 2.3))
        pa = Line(P2(-5.6, -1.6), P2(-5.6, 1.4), color=WHITE, stroke_width=8)
        pb = Line(P2(-0.8, -1.6), P2(-0.8, 1.4), color=WHITE, stroke_width=8)
        la = X(r"\Phi=0", 32).move_to(P2(-5.6, -2.2))
        lb = X(r"\Phi=V_0", 32).move_to(P2(-0.8, -2.2))
        eqp = VGroup(*[Line(P2(x, -1.6), P2(x, 1.4), color=PHI, stroke_width=2.5) for x in np.linspace(-4.8, -1.6, 5)])
        wall = Line(P2(0.9, -1.6), P2(0.9, 1.4), color=WHITE, stroke_width=8)
        En = VGroup(*[arr(P2(4.8, y), P2(1.3, y), EC, 4, 0.2) for y in (-1.1, -0.3, 0.5, 1.2)])
        nl = tg("normal field known, so surface charge known", P2(3.4, -2.3), GREY_B, 22, 5.6)
        pl = pill("either one, on the whole surface, fixes the field", GLD, 8.8, 0.7, 24).move_to(P2(0, -3.2))
        self.nar("There are two standard ways to give boundary information. In a Dirichlet condition we specify the potential itself on the surface, like an electrode held at a fixed voltage. In a Neumann condition we specify the normal derivative of the potential, which is the normal component of the electric field, and so the surface charge. Either one, given on the whole surface, is enough to fix the field.",
                 [FadeIn(h), FadeIn(d_t), FadeIn(n_t)],
                 [FadeIn(pa), FadeIn(pb), FadeIn(la), FadeIn(lb), Create(eqp)],
                 [FadeIn(wall), Create(En), FadeIn(nl)],
                 FadeIn(pl))

    def sc03_unique(self):
        h = ttl("One condition is enough")
        L = -6.2
        q = pill("could two different answers exist?", GREY_B, 6.4).move_to(P2(-3.0, 2.3))
        l0 = X(r"\nabla^2\Phi_1=\nabla^2\Phi_2=-\frac{\rho}{\epsilon_0},\qquad \Phi_1=\Phi_2\ \text{on}\ S", 32).move_to(P2(L, 1.2), aligned_edge=LEFT)
        l1 = X(r"\psi=\Phi_1-\Phi_2:\qquad \nabla^2\psi=0\ \text{in}\ V,\qquad \psi=0\ \text{on}\ S", 32).move_to(P2(L, 0.1), aligned_edge=LEFT)
        l2 = X(r"\int_V|\nabla\psi|^2\,dV=\oint_S\psi\,\frac{\partial\psi}{\partial n}\,dS", 34).move_to(P2(L, -1.1), aligned_edge=LEFT)
        l3 = X(r"=0", 34).next_to(l2, RIGHT, buff=0.2)
        l4 = X(r"\nabla\psi=0\ \Rightarrow\ \psi=\text{const}=0", 34).move_to(P2(L, -2.3), aligned_edge=LEFT)
        pu = pill("the solution is unique", GRNc, 5.2).move_to(P2(3.8, -2.3))
        self.nar("Is one boundary condition really enough? Suppose two different solutions, phi one and phi two, share the same charges and the same boundary values. Their difference, psi, obeys Laplace's equation inside and is zero on the surface. Green's first identity turns the volume integral of the gradient of psi squared into a surface integral of psi times its normal derivative. That surface integral vanishes, because psi is zero on S. A non negative integrand with zero integral must be zero everywhere, so psi is a constant, and the constant is zero. Therefore the two solutions are the same.",
                 [FadeIn(h), FadeIn(q)],
                 FadeIn(l0),
                 FadeIn(l1),
                 FadeIn(l2),
                 FadeIn(l3),
                 FadeIn(l4),
                 FadeIn(pu))

    def sc04_poke(self):
        h = ttl("The idea: one poke tells everything")
        base = 0.4
        line0 = Line(P2(-5, base), P2(5, base), color=GREY_B, stroke_width=4)
        pins = VGroup(Dot(P2(-5, base), color=WHITE, radius=0.1), Dot(P2(5, base), color=WHITE, radius=0.1))
        lab = tg("a stretched string, side view", P2(0, 2.4), GREY_B, 24, 8)
        c1 = string_curve([(-1.5, 1.0)], base)
        f1 = arr(P2(-1.5, base + 1.3), P2(-1.5, base - 0.05), GLD, 6, 0.25)
        pokes = [(-3.5, 0.5), (-2.0, 0.8), (-0.5, 0.4), (1.0, 1.0), (2.5, 0.6), (3.8, 0.5)]
        c2 = string_curve(pokes, base)
        fs = VGroup(*[arr(P2(x, base + 0.9 * f + 0.15), P2(x, base + 0.15), GLD, 4, 0.18) for x, f in pokes])
        g = pill("the single-poke response is the Green function", GRNc, 8.4, 0.75, 24).move_to(P2(0, -2.9))
        self.nar("Here is the idea that organises this whole lecture. Imagine a stretched string pinned at both ends. Poke it at one point, and the string takes a definite shape, the response to that poke. Any pattern of pushing is just many pokes added together, so if we know the response to a single poke, we know the response to everything. That single poke response is called a Green function.",
                 FadeIn(h),
                 [Create(line0), FadeIn(pins), FadeIn(lab)],
                 [Transform(line0, c1), FadeIn(f1)],
                 [FadeOut(f1), Transform(line0, c2), FadeIn(fs)],
                 FadeIn(g))

    def sc05_delta(self):
        h = ttl("An ideal point source: the delta function")
        ax = Axes(x_range=[-3, 3, 1], y_range=[0, 3, 1], x_length=6.4, y_length=3.4, axis_config={"color": GREY_B, "include_ticks": False, "include_tip": False}).move_to(P2(-3.0, -0.3))
        w = ValueTracker(1.0)

        def spike():
            ww = w.get_value()
            return ax.plot(lambda x: np.exp(-(x / ww) ** 2) / (ww * np.sqrt(PI)), x_range=[-3, 3, 0.02], color=GLD, stroke_width=5)

        sp = always_redraw(spike)
        a_t = tg("area under the spike stays 1", P2(-3.0, 2.2), GREY_B, 24, 6)
        e1 = X(r"\delta(x)=0\ \ (x\neq 0)", 36).move_to(P2(3.6, 1.4))
        e2 = X(r"\int\delta(x)\,dx=1", 36).move_to(P2(3.6, 0.3))
        e3 = X(r"\int f(x)\,\delta(x-a)\,dx=f(a)", 36).move_to(P2(3.6, -1.1))
        t3 = tg("picks out the value at the spike", P2(3.6, -2.35), GRNc, 24, 5)
        self.nar("To write the poke in equations we need an idealised point source, the Dirac delta function. Picture a tall narrow spike whose area is one. Squeeze it narrower and make it taller, keeping the area fixed. In the limit it is zero everywhere except one point, yet its integral is still one. Its key property is that integrating it against any smooth function picks out the value of that function at the spike.",
                 [FadeIn(h), Create(ax)],
                 [FadeIn(sp), FadeIn(a_t)],
                 cont(w.animate.set_value(0.2), 4.0),
                 [FadeIn(e1), FadeIn(e2)],
                 [FadeIn(e3), FadeIn(t3)])

    def sc06_green(self):
        h = ttl("The Green function")
        c0 = P2(-3.6, 0.0)
        uq = charge(c0, 1, 0.2)
        ul = X(r"\mathbf{r}'", 30).next_to(uq, DOWN, buff=0.15)
        cs = contours(lambda x, y: 1.0 / np.sqrt((x - c0[0]) ** 2 + (y - c0[1]) ** 2 + 1e-4), [0.4, 0.6, 0.9, 1.5, 3.0], (-6.3, -0.9), (-2.8, 2.8), col=GF, w=2.5, n=140)
        defn = tg("G(r, r′): the potential at r from a unit source at r′", P2(3.4, 2.1), GREY_B, 24, 5.6)
        l1 = X(r"\nabla^2G(\mathbf{r},\mathbf{r}')=-\frac{\delta(\mathbf{r}-\mathbf{r}')}{\epsilon_0}", 34).move_to(P2(3.4, 0.7))
        l2 = X(r"G_0=\frac{1}{4\pi\epsilon_0|\mathbf{r}-\mathbf{r}'|}", 38).move_to(P2(3.4, -0.7))
        cloud = VGroup(*[charge(p, 1, 0.12) for p in [(-4.6, 1.8), (-3.2, 1.2), (-4.2, 0.4), (-2.6, -0.4), (-3.6, -1.2), (-5.0, -1.6), (-2.2, -1.8)]])
        l3 = X(r"\Phi(\mathbf{r})=\int G(\mathbf{r},\mathbf{r}')\,\rho(\mathbf{r}')\,d^3r'", 36).move_to(P2(3.4, -2.2))
        self.nar("Now let the poke be a unit point charge. The Green function G of r and r prime is the potential at r from a unit source at r prime. It obeys Poisson's equation with a delta function as the source. In free space the answer is the Coulomb potential, one over four pi epsilon zero times the distance between the two points. Because the equations are linear, a charge distribution is a sum of points, and its potential is the sum of Green functions weighted by rho.",
                 [FadeIn(h), FadeIn(uq), FadeIn(ul)],
                 FadeIn(defn),
                 FadeIn(l1),
                 [FadeIn(l2), Create(cs)],
                 [FadeOut(cs), FadeOut(uq), FadeOut(ul), FadeIn(cloud), FadeIn(l3)])

    def sc07_identity(self):
        h = ttl("Green's second identity")
        l1 = X(r"\int_V\left(\varphi\nabla^2\psi-\psi\nabla^2\varphi\right)dV=\oint_S\left(\varphi\frac{\partial\psi}{\partial n}-\psi\frac{\partial\varphi}{\partial n}\right)dS", 32).move_to(P2(0, 2.0))
        p1 = pill("choose ψ = G(r, r′) and φ = Φ(r′)", GLD, 7.4, 0.7, 24).move_to(P2(0, 0.7))
        t1 = X(r"\nabla'^2\Phi=-\frac{\rho}{\epsilon_0},\qquad \nabla'^2G=-\frac{\delta(\mathbf{r}-\mathbf{r}')}{\epsilon_0}", 32).move_to(P2(0, -0.45))
        l4 = X(r"\Phi(\mathbf{r})=\int_V\rho\,G\,d^3r'+\epsilon_0\oint_S\left(G\frac{\partial\Phi}{\partial n'}-\Phi\frac{\partial G}{\partial n'}\right)dS'", 32).move_to(P2(0, -1.8))
        bx = SurroundingRectangle(l4, color=GRNc, buff=0.2, stroke_width=3)
        t4 = tg("charges inside, plus two boundary integrals", P2(0, -3.0), GREY_B, 24, 8)
        self.nar("To use G on a real region we need Green's second identity, which relates a volume integral to a surface integral for any two smooth functions. Choose psi to be G, and phi to be the unknown potential. Use the two Poisson equations and the sifting property of the delta function. What comes out is the potential at r as an integral over the charges, plus two integrals over the boundary.",
                 [FadeIn(h), FadeIn(l1)],
                 FadeIn(p1),
                 FadeIn(t1),
                 [FadeIn(l4), Create(bx), FadeIn(t4)])

    def sc08_dirichlet(self):
        h = ttl("Choosing G to remove the unknown")
        l1 = X(r"\Phi(\mathbf{r})=\int_V\rho\,G\,d^3r'+\epsilon_0\oint_S\left(G\frac{\partial\Phi}{\partial n'}-\Phi\frac{\partial G}{\partial n'}\right)dS'", 30).move_to(P2(0, 2.15))
        un = tg("∂Φ/∂n′ is not given to us", P2(-2.3, 1.0), RHO, 24, 4.2)
        l2 = X(r"G_D=\frac{1}{4\pi\epsilon_0|\mathbf{r}-\mathbf{r}'|}+F,\qquad \nabla'^2F=0", 34).move_to(P2(0, 0.0))
        l3 = X(r"G_D=0\ \text{on}\ S", 34).move_to(P2(0, -0.95))
        l4 = X(r"\Phi(\mathbf{r})=\int_V\rho\,G_D\,d^3r'-\epsilon_0\oint_S\Phi\,\frac{\partial G_D}{\partial n'}\,dS'", 32).move_to(P2(0, -2.0))
        bx = SurroundingRectangle(l4, color=GRNc, buff=0.2, stroke_width=3)
        pl = pill("one Dirichlet Green function solves every Dirichlet problem on a surface", GLD, 10.6, 0.7, 24).move_to(P2(0, -3.1))
        self.nar("Both boundary terms contain unknowns, but we are only told the potential on the surface. The trick is to add to G a solution F of Laplace's equation, which does not change its source. Choose F so that G vanishes on the surface, and call the result the Dirichlet Green function. Then the awkward term drops out. The potential becomes the charge integral plus an integral of the given boundary values, weighted by the normal derivative of G. Once we know G for a surface, every Dirichlet problem on it becomes an integral.",
                 [FadeIn(h), FadeIn(l1), FadeIn(un)],
                 FadeIn(l2),
                 FadeIn(l3),
                 [FadeOut(l1), FadeOut(un)],
                 [FadeIn(l4), Create(bx)],
                 FadeIn(pl))

    def sc09_neumann(self):
        h = ttl("The Neumann case has a catch")
        l1 = X(r"\oint_S\frac{\partial G_N}{\partial n'}\,dS'=-\frac{1}{\epsilon_0}", 44).move_to(P2(0, 1.2))
        t1 = tg("from integrating Poisson's equation for G over V", P2(0, 0.0), GREY_B, 24, 8)
        l2 = X(r"\frac{\partial G_N}{\partial n'}=-\frac{1}{\epsilon_0 S}\ \text{on}\ S", 40).move_to(P2(0, -1.3))
        pl = pill("the potential is fixed only up to a constant", GLD, 7.8, 0.75, 24).move_to(P2(0, -2.8))
        self.nar("The Neumann case has a catch. Integrating Poisson's equation for G over the region shows that the surface integral of its normal derivative equals minus one over epsilon zero, so it cannot vanish everywhere. The simplest choice makes it a constant over the surface, and then the potential is fixed only up to an additive constant, which has no physical effect.",
                 FadeIn(h),
                 [FadeIn(l1), FadeIn(t1)],
                 FadeIn(l2),
                 FadeIn(pl))

    def sc10_symmetry(self):
        h = ttl("Reciprocity")
        bl = blob(P2(0, -0.2), 4.6, 2.0, GLD, 4)
        A = P2(-2.5, 0.2)
        B = P2(1.8, -0.7)
        src = charge(A, 1, 0.2)
        ob = Circle(radius=0.16, color=WHITE, stroke_width=4).move_to(B)
        ln = DashedLine(A, B, color=GREY_B, stroke_width=2)
        la = X(r"G(\mathbf{r}_B,\mathbf{r}_A)", 36).move_to(P2(0, 2.55))
        lb = X(r"G(\mathbf{r}_A,\mathbf{r}_B)", 36).move_to(P2(0, 2.55))
        tA = Text("A", font_size=26, color=GREY_B).move_to(A + DOWN * 0.5)
        tB = Text("B", font_size=26, color=GREY_B).move_to(B + DOWN * 0.5)
        eq = X(r"G(\mathbf{r},\mathbf{r}')=G(\mathbf{r}',\mathbf{r})", 42).move_to(P2(0, -3.0))
        self.nar("One more property will matter later. The potential at B from a unit source at A is the Green function of r B and r A. Swap source and observer, and the value does not change. That is reciprocity, and it makes a good check on any Green function we construct.",
                 [FadeIn(h), Create(bl)],
                 [FadeIn(src), FadeIn(ob), FadeIn(tA), FadeIn(tB), Create(ln), FadeIn(la)],
                 [Swap(src, ob), Transform(la, lb)],
                 FadeIn(eq))

    def sc11_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("Poisson's equation inside V, plus a condition on S", GLD, 9.6, 0.8, 24),
                    pill("Dirichlet or Neumann data on all of S: the answer is unique", EC, 9.6, 0.8, 24),
                    pill("G is the response to a unit point source", GRNc, 9.6, 0.8, 24),
                    pill("Dirichlet G = Coulomb + F, and it is zero on S", PHI, 9.6, 0.8, 24)).arrange(DOWN, buff=0.4).move_to(P2(0, 0.1))
        ps = with_icons(ps, ['region', 'one', 'spike', 'grounded'])
        nx = pill("next: finding F with the method of images", GLD, 8.0, 0.8, 24).move_to(P2(0, -3.0))
        self.nar("Here is what to keep. Poisson's equation inside the region, together with a condition on the surface, defines the problem. Data on the whole surface gives a unique answer. The Green function is the response to a unit point source. For a Dirichlet problem it is the Coulomb potential plus a correction F that makes it vanish on the surface. Next time we find F by the method of images.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(nx))

    def sc99_end(self):
        self.end_card("Lecture 3", "The method of images")
