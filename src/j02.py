"""J02: Boundary value problems, Dirichlet and Neumann. Jackson 3rd ed, sections 1.1 to 1.9."""
from jhelp_a import *


def efield(charges):
    def F(x, y):
        v = np.zeros(2)
        for (cx, cy), s in charges:
            d = np.array([x - cx, y - cy])
            r = np.linalg.norm(d)
            if r < 0.28:
                return np.zeros(2)
            v += s * d / r ** 3
        return v
    return F


class J02(PH):
    def sc00_title(self):
        self.title_card("J02", "Boundary value problems: Dirichlet and Neumann")

    def sc01_plan(self):
        h = sec("Ch. 1", "Electrostatics: the road to boundary problems")
        names = ["1.1 Coulomb", "1.2 Field", "1.3 Gauss", "1.4 Divergence", "1.5 Potential",
                 "1.6 Surface layers", "1.7 Poisson", "1.8 Green", "1.9 Uniqueness"]
        cards = VGroup(*[pill(n, c, 3.6, 0.9, 22) for n, c in zip(names, [RHO, EC, GF, GF, PHI, PUR, PHI, GLD, BC])])
        for i, c in enumerate(cards):
            c.move_to(P2(-4.3 + 4.3 * (i % 3), 1.8 - 1.5 * (i // 3)))
        t = N("goal: which data on a boundary fix the potential inside?", (0, -2.8), GLD, 24, 12)
        self.nar("This lecture is about boundary value problems in electrostatics. The question at the end is simple to state. What must we know on the walls of a region to fix the potential inside it? To get there we follow Jackson's first chapter. It runs from Coulomb's law, through Gauss and the potential, to Green's theorem and uniqueness.",
                 FadeIn(h),
                 FadeIn(t),
                 still(),
                 LaggedStart(*[FadeIn(c) for c in cards[:4]], lag_ratio=0.3),
                 LaggedStart(*[FadeIn(c) for c in cards[4:]], lag_ratio=0.3))

    # ------------------------------------------------------------ 1.1
    def sc10_coulomb(self):
        h = sec("1.1", "Coulomb's law")
        a, b = q((-5.6, 0.4), 1, 0.28), q((-2.2, 0.4), 1, 0.28)
        dl = DashedLine(P2(-5.3, 0.4), P2(-2.5, 0.4), color=GREY_B)
        f1 = vec((-6.0, 0.4), (-6.9, 0.4), GF, 5)
        f2 = vec((-1.8, 0.4), (-0.9, 0.4), GF, 5)
        qneg = q((-2.2, 0.4), -1, 0.28)
        g1 = vec((-5.2, 0.4), (-4.3, 0.4), GF, 5)
        g2 = vec((-2.6, 0.4), (-3.5, 0.4), GF, 5)
        c = q((-4.0, -2.3), 1, 0.25)
        s1 = vec((-2.2, 0.4), (-1.3, 0.4), GREY_B, 4)
        s2 = vec((-2.2, 0.4), (-1.7, 1.15), GREY_B, 4)
        s3 = vec((-2.2, 0.4), (-0.8, 1.15), GLD, 6)
        l1 = N("force grows with each charge", (3.4, 2.2), WHITE, 22, 6)
        l2 = N("falls as the inverse square of the distance", (3.4, 1.2), WHITE, 22, 6)
        l3 = N("acts along the line joining them", (3.4, 0.2), WHITE, 22, 6)
        l4 = N("like charges repel, unlike attract", (3.4, -0.8), WHITE, 22, 6)
        l5 = N("many charges: add the forces as vectors", (3.4, -1.8), GLD, 22, 6)
        l6 = N("stated for vacuum; dielectrics come in Chapter 4", (3.4, -3.0), GREY_B, 20, 6)
        self.nar("All of electrostatics grows from Coulomb's law for charges at rest. His experiments used two small charged bodies in air, far apart compared with their size. The force is proportional to the size of each charge. It falls off as the inverse square of the distance. It acts along the line joining them. It repels for charges of the same sign, and attracts for opposite signs. A further experimental fact concerns several charges. The force on one of them is the vector sum of the forces from each of the others. Strictly this holds in vacuum, or in media that are hardly polarisable.",
                 [FadeIn(h), FadeIn(a), FadeIn(b), Create(dl)],
                 still(),
                 [FadeIn(l1), a.animate.scale(1.3), b.animate.scale(1.3)],
                 [FadeIn(l2), Create(f1), Create(f2)],
                 FadeIn(l3),
                 [FadeIn(l4), FadeOut(f1), FadeOut(f2), ReplacementTransform(b, qneg), Create(g1), Create(g2)],
                 [FadeOut(g1), FadeOut(g2), ReplacementTransform(qneg, q((-2.2, 0.4), 1, 0.28)), FadeIn(c), FadeOut(dl)],
                 [FadeIn(l5), Create(s1), Create(s2), Create(s3)],
                 FadeIn(l6))

    # ------------------------------------------------------------ 1.2
    def sc20_field(self):
        h = sec("1.2", "The electric field")
        src = [q((-5.6, 1.4), 1, 0.22), q((-5.9, -0.2), -1, 0.2), q((-4.9, -1.3), 1, 0.2)]
        big = q((-2.3, 0.2), 1, 0.5)
        small = q((-2.3, 0.2), 1, 0.12)
        Ev = vec((-2.3, 0.2), (-0.7, 0.7), EC, 6, 0.25)
        a1 = E(r"\mathbf{F}=q\mathbf{E}\qquad(1.1)", (3.3, 2.3), 40)
        a2 = E(r"\mathbf{E}=\lim_{q\to0}\frac{\mathbf{F}}{q}", (3.3, 1.0), 40)
        a3 = E(r"\mathbf{F}=k\,q_1q_2\,\frac{\mathbf{x}_1-\mathbf{x}_2}{|\mathbf{x}_1-\mathbf{x}_2|^3}\qquad(1.2)", (3.3, -0.4), 34, 6.6)
        a4 = E(r"\mathbf{E}(\mathbf{x})=k\,q_1\,\frac{\mathbf{x}-\mathbf{x}_1}{|\mathbf{x}-\mathbf{x}_1|^3}\qquad(1.3)", (3.3, -1.8), 34, 6.6)
        a5 = N("q₁, q₂ carry their signs", (3.3, -2.9), GREY_B, 20, 6)
        t = N("large test charge disturbs the sources", (-3.2, -2.4), REDc, 20, 6)
        t2 = N("shrink it: the ratio F/q settles", (-3.2, -3.0), GF, 20, 6)
        self.nar("What we measure is a force, but it helps to introduce a quantity one step removed. The electric field is the force per unit charge at a given point. It is a vector function of position. The definition needs care. A large test charge would push around the very charges that make the field. So we take the ratio of force to charge for smaller and smaller test charges. Its limit defines the magnitude and direction of E, and then F equals q times E. Coulomb's law gives the force on a charge at x one due to a second charge at x two. Both charges are signed numbers, and k depends on the units. It follows that the field of one point charge points along the line from the charge, and falls as one over distance squared.",
                 [FadeIn(h)] + [FadeIn(s) for s in src],
                 still(),
                 [FadeIn(big), Create(Ev)],
                 still(),
                 [FadeIn(t), ApplyMethod(src[0].shift, LEFT * 0.4), ApplyMethod(src[2].shift, LEFT * 0.4)],
                 [ReplacementTransform(big, small), FadeIn(t2), ApplyMethod(src[0].shift, RIGHT * 0.4), ApplyMethod(src[2].shift, RIGHT * 0.4)],
                 [FadeIn(a2), FadeIn(a1)],
                 FadeIn(a3),
                 FadeIn(a5),
                 FadeIn(a4))

    def sc21_units(self):
        h = sec("1.2", "Units")
        a1 = E(r"k=\frac{1}{4\pi\epsilon_0}=10^{-7}c^2", (-3.0, 2.0), 40)
        a2 = E(r"\epsilon_0\approx 8.854\times10^{-12}\ \mathrm{F/m}", (-3.0, 0.6), 36)
        a3 = N("charge in coulomb (C), field in volt per metre (V/m)", (-3.0, -0.6), GREY_B, 22, 7)
        a4 = E(r"q=1\ \mathrm{C},\ r=1\ \mathrm{m}:\quad E\approx8.99\times10^{9}\ \mathrm{V/m}", (-3.0, -1.7), 32, 7)
        a5 = E(r"q=e,\ r=1\ \mathrm{m}:\quad E\approx1.44\times10^{-9}\ \mathrm{V/m}", (-3.0, -2.9), 32, 7)
        t = N("Gaussian (esu) units take k = 1", (3.9, 2.0), GLD, 22, 5)
        c = q((3.9, -1.1), 1, 0.3)
        ar = radial((3.9, -1.1), 0.5, 1.9, 12, EC)
        ring = Circle(radius=1.5, color=GREY_B, stroke_width=2).move_to(P2(3.9, -1.1))
        self.nar("The constant k differs between unit systems. In electrostatic units it is set to one. In SI, which we use, it is one over four pi epsilon zero. Epsilon zero, the permittivity of free space, is about eight point eight five times ten to the minus twelve farad per metre. Charge is measured in coulombs and field in volts per metre. One coulomb makes an enormous field, about nine billion volts per metre at one metre. A single electron makes only about one and a half nanovolts per metre at the same distance.",
                 FadeIn(h),
                 FadeIn(t),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(a4), FadeIn(c), Create(ar)],
                 [FadeIn(a5), Create(ring), ar.animate.set_opacity(0.25)])

    def sc22_superpose(self):
        h = sec("1.2", "Superposition: from charges to a density")
        chs = [((-5.4, 0.9), 1), ((-3.0, -0.4), -1), ((-5.0, -1.9), 1)]
        dots = VGroup(*[q(p, s, 0.22) for p, s in chs])
        fld = grid_field(efield(chs), (-6.6, -1.4), (-2.8, 2.2), 11, 11, EC, 0.4)
        a1 = E(r"\mathbf{E}(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\sum_{i=1}^{n}q_i\frac{\mathbf{x}-\mathbf{x}_i}{|\mathbf{x}-\mathbf{x}_i|^3}\qquad(1.4)", (3.2, 2.1), 34, 7)
        a2 = E(r"\Delta q=\rho(\mathbf{x}')\,\Delta x\,\Delta y\,\Delta z", (3.2, 0.5), 34, 7)
        a3 = E(r"\mathbf{E}(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\rho(\mathbf{x}')\,\frac{\mathbf{x}-\mathbf{x}'}{|\mathbf{x}-\mathbf{x}'|^3}\,d^3x'\qquad(1.5)", (3.2, -1.1), 34, 7)
        a4 = E(r"d^3x'=dx'\,dy'\,dz'", (3.2, -2.5), 34)
        rng = np.random.RandomState(2)
        cloud = VGroup(*[dot((-4.0 + 1.5 * r * np.cos(a), -0.3 + 1.2 * r * np.sin(a)), RHO, 0.05) for r, a in zip(np.sqrt(rng.rand(220)), rng.uniform(0, TAU, 220))])
        self.nar("Forces add linearly, so fields do too. For a set of point charges, the field at x is the vector sum of the individual Coulomb fields. The picture shows this sum computed for two positive charges and one negative charge. Now suppose the charges are so small and so many that they are better described by a charge density. The charge in a small box is the density times the volume of the box. The sum then turns into an integral over the source points x prime.",
                 [FadeIn(h), FadeIn(dots)],
                 [FadeIn(a1)],
                 Create(fld),
                 [FadeOut(dots), FadeOut(fld), FadeIn(cloud)],
                 FadeIn(a2),
                 [FadeIn(a3), Create(box(a3, EC)), FadeIn(a4)])

    def sc23_delta(self):
        h = sec("1.2", "The Dirac delta function")
        ax = axes2((-6.4, -2.2), 5.6, 4.4)
        def g(w, col):
            return plot(lambda t: (-3.6 + t, -2.2 + 0.56 / w * np.exp(-t * t / (2 * w * w))), -2.6, 2.6, col, 300, 4)
        g1, g2, g3 = g(0.7, EC), g(0.33, GF), g(0.15, GLD)
        an = N("x = a", (-3.6, -2.55), GREY_B, 20, 2)
        cap = N("narrower and taller, same area", (-3.6, -3.25), GLD, 20, 5)
        a1 = E(r"1.\ \ \delta(x-a)=0\ \text{ for }x\neq a", (3.0, 2.4), 32, 7)
        a2 = E(r"2.\ \ \int\delta(x-a)\,dx=1\ \text{ if }a\text{ is inside, else }0", (3.0, 1.4), 32, 7)
        a3 = E(r"3.\ \ \int f(x)\,\delta(x-a)\,dx=f(a)", (3.0, 0.3), 32, 7)
        a4 = E(r"4.\ \ \int f(x)\,\delta'(x-a)\,dx=-f'(a)", (3.0, -0.9), 32, 7)
        a5 = E(r"5.\ \ \delta(f(x))=\sum_i\frac{\delta(x-x_i)}{\left|\frac{df}{dx}(x_i)\right|}", (3.0, -2.4), 32, 7)
        t = N("x_i: simple zeros of f", (5.6, -3.45), GREY_B, 20, 3)
        self.nar("To treat point charges and densities together we need the Dirac delta function. It vanishes everywhere except at x equals a. Its integral is one if the range includes a, and zero otherwise. Picture a Gaussian peak that gets narrower and taller while its area stays fixed. From the first two properties, integrating a function against the delta function picks out its value at a. The derivative of the delta function is defined by moving the derivative onto f, with a minus sign. If the argument is itself a function f of x, each simple zero contributes a delta function. It is divided by the size of the slope there.",
                 [FadeIn(h), Create(ax), FadeIn(an)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(g1)],
                 [Transform(g1, g2), FadeIn(cap)],
                 [Transform(g1, g3), FadeIn(a3)],
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(t))

    def sc24_delta3(self):
        h = sec("1.2", "Delta functions in three dimensions")
        a1 = E(r"\delta(\mathbf{x}-\mathbf{X})=\delta(x_1-X_1)\,\delta(x_2-X_2)\,\delta(x_3-X_3)", (0, 2.4), 36, 11)
        a2 = E(r"\int_{\Delta V}\delta(\mathbf{x}-\mathbf{X})\,d^3x=\begin{cases}1&\Delta V\text{ contains }\mathbf{X}\\0&\text{otherwise}\end{cases}", (2.6, 0.7), 34, 8)
        t = N("dimension of δ: one over volume (in 3D)", (2.6, -0.6), GREY_B, 22, 7)
        a3 = E(r"\rho(\mathbf{x})=\sum_{i=1}^{n}q_i\,\delta(\mathbf{x}-\mathbf{x}_i)\qquad(1.6)", (2.6, -1.8), 38, 8)
        t2 = N("put (1.6) into (1.5): the integral returns the sum (1.4)", (2.6, -3.1), GF, 22, 8)
        v = blob((-4.3, -0.5), 1.5, 1.7, GF, 0.7, 4)
        X_ = dot((-4.3, -0.3), RHO, 0.13)
        Y_ = dot((-1.9, -2.6), GREY_B, 0.11)
        lv = N("ΔV", (-4.3, 1.55), GF, 22, 2)
        self.nar("In three dimensions we multiply one delta function for each coordinate. The product vanishes except at one point in space. Its integral over a volume is one if the point lies inside, and zero if not. So a delta function carries the dimension of inverse volume. With it, a set of point charges can be written as a charge density. Putting this density into the integral formula for the field gives back the discrete sum.",
                 [FadeIn(h), FadeIn(a1)],
                 [FadeIn(X_), FadeIn(Y_)],
                 [FadeIn(a2), Create(v), FadeIn(lv)],
                 FadeIn(t),
                 [FadeIn(a3), Create(box(a3, RHO))],
                 FadeIn(t2))

    # ------------------------------------------------------------ 1.3
    def sc30_gauss(self):
        h = sec("1.3", "Gauss's law for one point charge")
        c = (-4.6, -0.4)
        S = blob((-3.9, -0.3), 2.2, 2.0, GREY_B, 0.4, 4)
        ch = q(c, 1, 0.22)
        th = 0.55
        p = blob_pt((-3.9, -0.3), 2.2, 2.0, th, 0.4)
        p2 = blob_pt((-3.9, -0.3), 2.2, 2.0, th + 0.02, 0.4)
        tang = np.array(p2) - np.array(p)
        nrm = np.array([tang[1], -tang[0]]) / np.linalg.norm(tang)
        u = (np.array(p) - np.array(c)) / np.linalg.norm(np.array(p) - np.array(c))
        rl = DashedLine(P2(*c), P2(*p), color=GREY_B)
        Ev = vec(p, tuple(np.array(p) + 1.2 * u), EC, 5)
        nv = vec(p, tuple(np.array(p) + 1.1 * nrm), GLD, 5)
        cone = VGroup(Line(P2(*c), P2(*blob_pt((-3.9, -0.3), 2.2, 2.0, th - 0.13, 0.4)), color=GF),
                      Line(P2(*c), P2(*blob_pt((-3.9, -0.3), 2.2, 2.0, th + 0.13, 0.4)), color=GF))
        ln = N("n", tuple(np.array(p) + 1.35 * nrm), GLD, 22, 1)
        le = N("E", tuple(np.array(p) + 1.5 * u), EC, 22, 1)
        a1 = E(r"\mathbf{E}\cdot\mathbf{n}\,da=\frac{q}{4\pi\epsilon_0}\frac{\cos\theta}{r^2}\,da\qquad(1.7)", (3.4, 2.2), 34, 6.6)
        a2 = E(r"\cos\theta\,da=r^2\,d\Omega", (3.4, 0.9), 36, 6)
        a3 = E(r"\mathbf{E}\cdot\mathbf{n}\,da=\frac{q}{4\pi\epsilon_0}\,d\Omega\qquad(1.8)", (3.4, -0.4), 36, 6.6)
        a4 = E(r"\oint_S\mathbf{E}\cdot\mathbf{n}\,da=\begin{cases}q/\epsilon_0&q\text{ inside }S\\0&q\text{ outside }S\end{cases}\quad(1.9)", (3.4, -2.3), 34, 6.8)
        self.nar("The integral for E is not always the easiest route. Gauss's law is another integral statement, and it leads to a differential equation. Take a point charge q and a closed surface S. At a small patch of area da, let n be the outward unit normal. The field there points along the line from the charge, at an angle theta to n. So the normal component times the area is the charge factor, times cosine theta over r squared, times da. The patch projected along the line of sight, cosine theta da, equals r squared times the solid angle. The distances cancel, and the flux through the patch depends only on the solid angle it subtends. Integrate over the whole surface. A charge inside sees the full solid angle of four pi, giving q over epsilon zero. A charge outside gives zero.",
                 [FadeIn(h), FadeIn(ch)],
                 still(),
                 Create(S),
                 [Create(nv), FadeIn(ln), Create(rl)],
                 [Create(Ev), FadeIn(le)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(cone)],
                 [FadeIn(a3), Create(box(a3, GF))],
                 FadeIn(a4),
                 still(),
                 still())

    def sc31_outside(self):
        h = sec("1.3", "Why an outside charge gives zero")
        c = (-5.8, -0.2)
        S = Circle(radius=1.6, color=GREY_B, stroke_width=4).move_to(P2(-1.4, -0.2))
        ch = q(c, 1, 0.22)
        def cross(a):
            d = np.array([np.cos(a), np.sin(a)])
            o = np.array(c) - np.array([-1.4, -0.2])
            b = np.dot(o, d)
            disc = np.sqrt(b * b - np.dot(o, o) + 1.6 ** 2)
            return tuple(np.array(c) + (-b - disc) * d), tuple(np.array(c) + (-b + disc) * d)
        lines = VGroup(*[Line(P2(*c), P2(*(np.array(c) + 7.0 * np.array([np.cos(a), np.sin(a)]))), color=EC, stroke_width=3) for a in (-0.3, -0.16, 0.16, 0.3)])
        ins, outs = [], []
        for a in (-0.3, -0.16, 0.16, 0.3):
            p, r = cross(a)
            ins.append(dot(p, BLUEc, 0.11))
            outs.append(dot(r, REDc, 0.11))
        cone = Polygon(P2(*c), P2(*(np.array(c) + 6.8 * np.array([np.cos(0.16), np.sin(0.16)]))),
                       P2(*(np.array(c) + 6.8 * np.array([np.cos(0.3), np.sin(0.3)]))), color=GF, stroke_width=0).set_fill(GF, 0.35)
        t1 = N("enters: flux -q dΩ / 4πε₀", (4.0, 1.3), BLUEc, 22, 5.6)
        t2 = N("leaves: flux +q dΩ / 4πε₀", (4.0, 0.2), REDc, 22, 5.6)
        t3 = N("same cone, same solid angle: they cancel", (4.0, -1.2), GF, 22, 5.6)
        self.nar("Here is the reason an outside charge contributes nothing. Every cone from the charge that enters the surface must also leave it. Where it enters, the field points against the outward normal, so the flux is negative. Where it leaves, the flux is positive. Both patches subtend the same solid angle at the charge, so they cancel exactly.",
                 [FadeIn(h), FadeIn(ch), Create(S)],
                 Create(lines),
                 [FadeIn(cone)] + [FadeIn(d) for d in ins] + [FadeIn(t1)],
                 [FadeIn(d) for d in outs] + [FadeIn(t2)],
                 FadeIn(t3))

    def sc32_general(self):
        h = sec("1.3", "Many charges, and what Gauss rests on")
        a1 = E(r"\oint_S\mathbf{E}\cdot\mathbf{n}\,da=\frac{1}{\epsilon_0}\sum_i q_i\qquad(1.10)\quad\text{(charges inside)}", (0, 2.4), 34, 11)
        a2 = E(r"\oint_S\mathbf{E}\cdot\mathbf{n}\,da=\frac{1}{\epsilon_0}\int_V\rho(\mathbf{x})\,d^3x\qquad(1.11)", (0, 1.0), 38, 10)
        t = N("V: the volume enclosed by S", (0, 0.05), GREY_B, 22, 8)
        r1 = pill("inverse square law of force", EC, 5.4).move_to(P2(-3.2, -1.0))
        r2 = pill("central force", GF, 5.4).move_to(P2(-3.2, -2.1))
        r3 = pill("linear superposition", PHI, 5.4).move_to(P2(-3.2, -3.2))
        g1 = N("so Newtonian gravity obeys a Gauss law too, with mass density", (3.7, -1.3), WHITE, 22, 6)
        g2 = N("Priestley: no charge inside a metal cup, so he inferred an inverse square force (status of the law: Section I.2)", (3.7, -2.8), GREY_B, 20, 6.2)
        self.nar("For several charges, add their contributions. The total flux equals the sum of the charges inside, divided by epsilon zero. Charges outside do not count. For a continuous density, the sum becomes an integral over the volume enclosed. This is one of the basic equations of electrostatics. It rests on three things. The force obeys an inverse square law. The force is central. And the effects of different charges add linearly. So Newtonian gravity obeys a law of the same form, with mass density in place of charge density. Priestley had guessed the inverse square law from the absence of charge inside a metal cup, by analogy with gravity.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 [FadeIn(a2), FadeIn(t), Create(box(a2, GF))],
                 still(),
                 still(),
                 FadeIn(r1),
                 FadeIn(r2),
                 FadeIn(r3),
                 FadeIn(g1),
                 FadeIn(g2))

    # ------------------------------------------------------------ 1.4
    def sc40_diff(self):
        h = sec("1.4", "Differential form of Gauss's law")
        a0 = E(r"\oint_S\mathbf{A}\cdot\mathbf{n}\,da=\int_V\nabla\cdot\mathbf{A}\,d^3x", (2.8, 2.4), 36, 7)
        t0 = N("divergence theorem: any well behaved A", (2.8, 1.55), GREY_B, 20, 7)
        a1 = E(r"\oint_S\mathbf{E}\cdot\mathbf{n}\,da=\frac{1}{\epsilon_0}\int_V\rho\,d^3x", (2.8, 0.4), 36, 7)
        a2 = E(r"\int_V\left(\nabla\cdot\mathbf{E}-\rho/\epsilon_0\right)d^3x=0\qquad(1.12)", (2.8, -0.9), 36, 7)
        a3 = E(r"\nabla\cdot\mathbf{E}=\rho/\epsilon_0\qquad(1.13)", (2.8, -2.3), 44, 7)
        t3 = N("because V is arbitrary", (2.8, -3.2), GLD, 22, 6)
        cells = VGroup(*[Square(side_length=1.0, color=GREY_B, stroke_width=2).move_to(P2(-5.9 + i, 1.4 - j)) for i in range(4) for j in range(4)])
        flux = VGroup()
        for i in range(4):
            for j in range(4):
                c = (-5.9 + i, 1.4 - j)
                flux.add(radial(c, 0.1, 0.42, 4, EC))
        outer = Square(side_length=4.0, color=GLD, stroke_width=6).move_to(P2(-4.4, -0.1))
        cap = N("inner faces cancel: only the outer surface survives", (-4.4, -2.8), GLD, 20, 5)
        self.nar("Gauss's law is an integral statement. To get a local one we use the divergence theorem. It says the outward flux of a vector field through a closed surface equals the volume integral of its divergence. Picture the volume cut into small cells, each with its own outflow. Flux through a shared face leaves one cell and enters its neighbour, so it cancels. Only the outer surface remains. Now apply the theorem to E in Gauss's law. Both sides become volume integrals, which we bring together. This holds for every volume V, however small. So the integrand itself must vanish, and the divergence of E equals rho over epsilon zero. This equation could be used directly, but it is often simpler to work with a scalar function and get the vectors afterwards.",
                 FadeIn(h),
                 still(),
                 [FadeIn(a0), FadeIn(t0)],
                 [Create(cells), FadeIn(flux)],
                 cells.animate.set_stroke(opacity=0.4),
                 [Create(outer), flux.animate.set_opacity(0.3), FadeIn(cap)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(t3),
                 [FadeIn(a3), Create(box(a3, GF))],
                 still())

    # ------------------------------------------------------------ 1.5
    def sc50_curl(self):
        h = sec("1.5", "The other equation: curl E = 0")
        t0 = N("one scalar equation cannot fix three components; we also need the curl", (0, 2.6), WHITE, 22, 12)
        a1 = E(r"\frac{\mathbf{x}-\mathbf{x}'}{|\mathbf{x}-\mathbf{x}'|^3}=-\nabla\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)", (2.8, 1.4), 36, 7)
        a2 = E(r"\mathbf{E}(\mathbf{x})=-\frac{1}{4\pi\epsilon_0}\nabla\int\frac{\rho(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'\qquad(1.15)", (2.8, -0.1), 34, 7.2)
        a3 = E(r"\nabla\times\nabla\psi=0\ \Rightarrow\ \nabla\times\mathbf{E}=0\qquad(1.14)", (2.8, -1.6), 36, 7.2)
        t3 = N("needs only a central force depending on separation, not the inverse square", (2.8, -2.9), GLD, 22, 7)
        chs = [((-5.6, 0.2), 1), ((-3.2, -1.2), -1)]
        dots = VGroup(*[q(p, s, 0.22) for p, s in chs])
        fld = grid_field(efield(chs), (-6.6, -2.2), (-2.9, 1.8), 10, 11, EC, 0.4)
        loop = Circle(radius=0.8, color=GF, stroke_width=4).move_to(P2(-4.2, 0.9))
        self.nar("A single equation for the divergence does not determine all three components of E. A vector field is fixed, apart from a harmonic gradient, once its divergence and curl are given everywhere. So we need the curl of E. It follows from the integral form of Coulomb's law. The vector factor inside the integral is minus the gradient of one over the distance. The gradient acts on x and not on the integration variable, so it can be taken outside the integral. The field is then the gradient of something. The curl of a gradient is always zero, so the curl of E vanishes. This relies on the force being central and depending only on the separation. It does not need the inverse square.",
                 [FadeIn(h), FadeIn(t0), FadeIn(dots)],
                 Create(fld),
                 still(),
                 still(),
                 FadeIn(a1),
                 [FadeIn(a2)],
                 still(),
                 [FadeIn(a3), Create(box(a3, EC)), Create(loop)],
                 FadeIn(t3),
                 still())

    def sc51_potential(self):
        h = sec("1.5", "The scalar potential")
        a1 = E(r"\mathbf{E}=-\nabla\Phi\qquad(1.16)", (3.1, 2.4), 42)
        a2 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'\qquad(1.17)", (3.1, 1.0), 36, 7)
        t = N("over all charges; Φ is fixed up to an added constant", (3.1, -0.1), GREY_B, 20, 7)
        chs = [((-4.6, 0.6), 1), ((-3.2, -1.2), -1)]
        def phi(x, y):
            return sum(s / np.sqrt((x - p[0]) ** 2 + (y - p[1]) ** 2 + 1e-3) for p, s in chs)
        cs = contours(phi, [-1.6, -0.8, -0.45, -0.2, 0.0, 0.2, 0.45, 0.8, 1.6], (-6.8, -0.9), (-3.0, 2.3), col=PHI, w=2.5, n=200)
        fld = grid_field(efield(chs), (-6.4, -1.3), (-2.6, 2.0), 8, 8, EC, 0.38)
        dots = VGroup(*[q(p, s, 0.22) for p, s in chs])
        t2 = N("level lines of Φ, field arrows point downhill", (-3.85, -3.35), PHI, 20, 5.8)
        a3 = E(r"\Phi:\ \text{one function instead of three}", (3.1, -1.5), 32, 6.6)
        self.nar("Because a scalar is easier to handle than a vector, we give it a name. The scalar potential Phi is defined so that E is minus its gradient. Comparing with the previous result, Phi is the charge density divided by distance, integrated over all charges. Only its differences matter, so a constant may be added. The picture shows computed level lines for a positive and a negative charge. The field arrows cross them at right angles and point toward lower potential.",
                 [FadeIn(h), FadeIn(a3), FadeIn(dots)],
                 FadeIn(a1),
                 [FadeIn(a2), Create(box(a2, PHI))],
                 FadeIn(t),
                 [Create(cs), FadeIn(t2)],
                 Create(fld))

    def sc52_work(self):
        h = sec("1.5", "Work, path independence, and Stokes")
        A, B = (-1.2, -2.0), (-6.0, 1.3)
        def path(k, col):
            return plot(lambda s: (A[0] + (B[0] - A[0]) * s + k * np.sin(PI * s), A[1] + (B[1] - A[1]) * s + k * np.sin(PI * s)), 0, 1, col, 100, 4)
        p1, p2 = path(0.8, GF), path(-0.8, GLD)
        flds = VGroup(*[Arrow(P2(-0.7, y + 0.6), P2(-6.6, y - 0.6), buff=0, color=EC, stroke_width=2, max_tip_length_to_length_ratio=0.05).set_opacity(0.55) for y in np.linspace(-1.8, 1.8, 6)])
        da, db = dot(A), dot(B)
        la = N("A", (-0.85, -2.3), WHITE, 24, 1)
        lb = N("B", (-6.4, 1.6), WHITE, 24, 1)
        test = dot(A, RHO, 0.16)
        a1 = E(r"W=-\int_A^B\mathbf{F}\cdot d\mathbf{l}=-q\int_A^B\mathbf{E}\cdot d\mathbf{l}\qquad(1.18)", (3.4, 2.3), 32, 6.6)
        a2 = E(r"W=q\int_A^B\nabla\Phi\cdot d\mathbf{l}=q(\Phi_B-\Phi_A)\qquad(1.19)", (3.4, 1.0), 32, 6.6)
        t2 = N("qΦ: potential energy of the test charge", (3.4, 0.1), GF, 22, 6.4)
        a3 = E(r"\int_A^B\mathbf{E}\cdot d\mathbf{l}=-(\Phi_B-\Phi_A)\qquad(1.20)", (3.4, -0.9), 32, 6.6)
        a4 = E(r"\oint\mathbf{E}\cdot d\mathbf{l}=0\qquad(1.21)", (3.4, -2.0), 34)
        a5 = E(r"\oint_C\mathbf{A}\cdot d\mathbf{l}=\int_S(\nabla\times\mathbf{A})\cdot\mathbf{n}\,da", (3.4, -3.15), 32, 6.6)
        self.nar("The potential has a physical meaning. Carry a test charge q from point A to point B in the field. The work done on the charge is minus the line integral of the force, since we work against the field. Putting in minus the gradient of Phi, the integrand becomes an exact differential. So the work is q times the difference in Phi between the end points. That is why q times Phi is the potential energy of the test charge. The line integral of E does not depend on the path taken. Around any closed path it therefore vanishes, a result that also follows directly from Coulomb's law. Stokes's theorem turns this around. The line integral around a closed curve C equals the flux of the curl through any surface bounded by C. Since it vanishes for every curve, the curl of E must be zero.",
                 [FadeIn(h), Create(flds)],
                 [FadeIn(da), FadeIn(db), FadeIn(la), FadeIn(lb), Create(p1), FadeIn(test)],
                 [FadeIn(a1), cont(MoveAlongPath(test, p1), 3.0)],
                 FadeIn(a2),
                 a2.animate.set_color(GF),
                 FadeIn(t2),
                 [FadeIn(a3), Create(p2), cont(test.animate.move_to(P2(*A)), 1.5)],
                 [FadeIn(a4), cont(MoveAlongPath(test, p2), 3.0)],
                 still(),
                 FadeIn(a5),
                 Create(box(a4, EC)))

    # ------------------------------------------------------------ 1.6
    def sc60_surface(self):
        h = sec("1.6", "Across a charged surface")
        S = plot(lambda t: (-3.8 + t, -0.4 + 0.12 * t * t * 0.5 - 0.2), -2.8, 2.8, RHO, 100, 7)
        pm = VGroup(*[N("+", (-3.8 + t, -0.45 + 0.06 * t * t), RHO, 22, 1) for t in np.linspace(-2.5, 2.5, 11)])
        l1 = N("side 1", (-6.3, -1.6), GREY_B, 22, 2)
        l2 = N("side 2", (-6.3, 1.3), GREY_B, 22, 2)
        pill_ = Rectangle(width=1.5, height=1.2, color=GF, stroke_width=4).move_to(P2(-3.8, -0.6))
        e1 = vec((-4.6, -2.5), (-3.85, -1.0), EC, 5)
        e2 = vec((-3.75, -0.3), (-3.0, 2.1), EC, 5)
        le1 = N("E₁", (-5.0, -2.2), EC, 22, 1)
        le2 = N("E₂", (-3.45, 1.9), EC, 22, 1)
        nv = vec((-2.4, -0.55), (-2.4, 0.9), GLD, 4)
        ln = N("n", (-2.15, 0.8), GLD, 22, 1)
        a1 = E(r"(\mathbf{E}_2-\mathbf{E}_1)\cdot\mathbf{n}=\sigma/\epsilon_0\qquad(1.22)", (3.4, 2.3), 38, 6.4)
        t1 = N("pillbox with vanishing height: only the two faces contribute", (3.4, 1.2), GREY_B, 20, 6.4)
        rect = Rectangle(width=2.4, height=0.5, color=BC, stroke_width=4).move_to(P2(-3.8, -0.6))
        a2 = E(r"\oint\mathbf{E}\cdot d\mathbf{l}=0\ \Rightarrow\ \mathbf{E}_{\rm tang}\ \text{continuous}", (3.4, -0.1), 34, 6.6)
        a3 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_S\frac{\sigma(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,da'\qquad(1.23)", (3.4, -1.6), 34, 6.8)
        t3 = N("Φ is continuous everywhere, even across the sheet (not so for points, lines, dipole layers)", (3.4, -3.0), GLD, 20, 6.6)
        self.nar("A common problem is the field of charge spread on a surface, with density sigma in coulombs per square metre. Let the unit normal n point from side one to side two. Apply Gauss's law to a thin pillbox straddling the surface. Only the two flat faces count, so the normal component of E jumps by sigma over epsilon zero. This does not fix the two fields separately, except in very simple geometries. It only fixes their difference. For the tangential part, take a narrow rectangular path with one long side on each face. The line integral of E around it is zero, and the short ends contribute nothing. So the tangential component is continuous. The potential anywhere follows from the earlier integral, with rho d cubed x replaced by sigma da. For volume or surface charge, the potential is continuous everywhere, because E stays bounded. For point charges, line charges and dipole layers it is not.",
                 [FadeIn(h), Create(S), FadeIn(pm), FadeIn(l1), FadeIn(l2)],
                 [Create(nv), FadeIn(ln)],
                 [Create(pill_), Create(e1), Create(e2), FadeIn(le1), FadeIn(le2)],
                 [FadeIn(a1), FadeIn(t1)],
                 still(),
                 Create(box(a1, GF)),
                 [FadeOut(pill_), Create(rect)],
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeOut(rect), FadeIn(t3)],
                 still())

    def sc61_layer(self):
        h = sec("1.6", "The dipole layer")
        S = plot(lambda t: (-4.0 + t, 0.5 - 0.1 * t * t), -2.3, 2.3, REDc, 100, 6)
        S2 = plot(lambda t: (-4.0 + t, -0.9 - 0.1 * t * t), -2.3, 2.3, BLUEc, 100, 6)
        S2c = plot(lambda t: (-4.0 + t, 0.32 - 0.1 * t * t), -2.3, 2.3, BLUEc, 100, 6)
        plus = VGroup(*[N("+", (-4.0 + t, 0.82 - 0.1 * t * t), REDc, 22, 1) for t in np.linspace(-2, 2, 7)])
        minus = VGroup(*[N("-", (-4.0 + t, -1.25 - 0.1 * t * t), BLUEc, 22, 1) for t in np.linspace(-2, 2, 7)])
        ls, ls2 = N("S  (+σ)", (-1.0, 0.1), REDc, 22, 2), N("S'  (-σ)", (-1.0, -1.4), BLUEc, 22, 2)
        d = DoubleArrow(P2(-4.0, -0.85), P2(-4.0, 0.45), buff=0, color=GF, stroke_width=4)
        ld = N("d(x)", (-3.45, -0.2), GF, 22, 2)
        a1 = E(r"\lim_{d(\mathbf{x})\to0}\sigma(\mathbf{x})\,d(\mathbf{x})=D(\mathbf{x})", (3.4, 2.2), 40, 6)
        t1 = N("σ grows as d shrinks; the moment points from minus to plus", (3.4, 1.1), GREY_B, 20, 6.4)
        a2 = E(r"\Phi=\frac{1}{4\pi\epsilon_0}\int_S\frac{\sigma\,da'}{|\mathbf{x}-\mathbf{x}'|}-\frac{1}{4\pi\epsilon_0}\int_{S'}\frac{\sigma\,da''}{|\mathbf{x}-\mathbf{x}'+\mathbf{n}d|}", (3.0, -0.25), 30, 7.4)
        a3 = E(r"\frac{1}{|\mathbf{x}+\mathbf{a}|}=\frac{1}{x}+\mathbf{a}\cdot\nabla\left(\frac{1}{x}\right)+\cdots", (3.0, -1.75), 32, 7)
        a4 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_S D(\mathbf{x}')\,\mathbf{n}\cdot\nabla'\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)da'\quad(1.24)", (3.0, -3.15), 30, 7.4)
        self.nar("The second surface problem is a dipole layer. Think of the surface S carrying charge density sigma, with a second surface S prime very close by carrying the opposite density. Now bring the two together while increasing sigma, so that the product of sigma and the separation stays finite. That limit is the dipole moment per unit area, D, directed along the normal from negative to positive. We can superpose point dipoles, or carry out the limit directly. The second way is good vector calculus. Write the potential as the sum of the two sheets, the second one displaced by d along the normal. For small d, expand one over the distance in a Taylor series in three dimensions. The leading terms cancel between the sheets. What survives is D times the normal derivative, with respect to the source point, of one over the distance.",
                 [FadeIn(h), Create(S), Create(S2), FadeIn(plus), FadeIn(minus), FadeIn(ls), FadeIn(ls2), GrowFromCenter(d), FadeIn(ld)],
                 still(),
                 [FadeOut(d), FadeOut(ld), FadeOut(minus), cont(Transform(S2, S2c), 2.5), FadeOut(ls2)],
                 [FadeIn(a1), FadeIn(t1)],
                 still(),
                 still(),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 [FadeIn(a4), Create(box(a4, PHI))])

    def sc62_solid(self):
        h = sec("1.6", "Dipole layer and solid angle")
        a1 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\,\frac{\mathbf{p}\cdot(\mathbf{x}-\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|^3}\qquad(1.25)", (3.1, 2.4), 34, 7)
        t1 = N("the integrand of (1.24) is a point dipole p = n D da'", (3.1, 1.4), GREY_B, 20, 7)
        a2 = E(r"\mathbf{n}\cdot\nabla'\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)da'=-\frac{\cos\theta\,da'}{|\mathbf{x}-\mathbf{x}'|^2}=-d\Omega", (3.1, 0.2), 32, 7.2)
        a3 = E(r"\Phi(\mathbf{x})=-\frac{1}{4\pi\epsilon_0}\int_S D(\mathbf{x}')\,d\Omega\qquad(1.26)", (3.1, -1.3), 36, 7)
        t3 = N("dΩ positive when P sees the inner (negative) side", (3.1, -2.3), GLD, 20, 7)
        t4 = N("D constant: Φ = -D Ω / 4πε₀, whatever the shape of S", (3.1, -3.15), GF, 22, 7)
        arc = Arc(radius=3.4, start_angle=-0.42, angle=0.84, arc_center=P2(-6.2, -0.3), color=REDc, stroke_width=6)
        arc2 = VMobject(color=REDc, stroke_width=6).set_points_smoothly([arc.point_from_proportion(0), P2(-1.9, -0.8), P2(-3.6, -0.2), P2(-2.2, 0.6), arc.point_from_proportion(1)])
        P = dot((-6.2, -0.3))
        lp = N("P", (-6.55, -0.3), WHITE, 24, 1)
        r1 = Line(P2(-6.2, -0.3), arc.point_from_proportion(0), color=GF)
        r2 = Line(P2(-6.2, -0.3), arc.point_from_proportion(1), color=GF)
        om = Arc(radius=0.9, start_angle=-0.42, angle=0.84, arc_center=P2(-6.2, -0.3), color=GF, stroke_width=5)
        lo = N("Ω", (-5.0, -0.3), GF, 24, 1)
        self.nar("The integrand has a familiar meaning. It is the potential of a point dipole, with moment D times the area, along the normal. There is also a neat geometrical reading. The normal derivative of one over the distance, times the area, is minus the solid angle that the patch subtends at the observation point. The solid angle is counted positive when the observer sees the inner side of the layer, the negative side. So the potential is minus the integral of D over solid angle. If D is constant, the potential is D times the total solid angle, apart from the constant. The shape of the surface does not matter, only its rim.",
                 [FadeIn(h), FadeIn(a1)],
                 [FadeIn(t1), Create(arc), FadeIn(P), FadeIn(lp)],
                 still(),
                 [FadeIn(a2), Create(r1), Create(r2), Create(om), FadeIn(lo)],
                 FadeIn(t3),
                 [FadeIn(a3), Create(box(a3, PHI))],
                 FadeIn(t4),
                 cont(Transform(arc, arc2), 2.5))

    def sc63_jump(self):
        h = sec("1.6", "The jump in potential")
        o = (-3.4, -0.2)
        ax = VGroup(arr(P2(-6.6, -0.2), P2(-0.2, -0.2), GREY_B, 2.5, 0.14), arr(P2(-3.4, -3.0), P2(-3.4, 2.3), GREY_B, 2.5, 0.14))
        lz = N("z (axis of a disc)", (-1.0, -0.6), GREY_B, 20, 3)
        lP = N("Φ", (-3.1, 2.4), PHI, 24, 1)
        a, hgt = 1.0, 1.7
        def phi(z):
            return np.sign(z) * hgt * (1 - abs(z) / np.sqrt(z * z + a * a))
        right = plot(lambda z: (o[0] + z, o[1] + phi(z)), 0.001, 3.0, PHI, 200, 5)
        left = plot(lambda z: (o[0] + z, o[1] + phi(z)), -3.0, -0.001, PHI, 200, 5)
        jump = DashedLine(P2(-3.4, -0.2 - hgt), P2(-3.4, -0.2 + hgt), color=GLD, stroke_width=4)
        lu = N("+D/2ε₀", (-4.4, 1.55), PHI, 20, 2)
        ld = N("-D/2ε₀", (-2.4, -1.9), PHI, 20, 2)
        a1 = E(r"\text{small disc: }\ \Phi_{\rm disc}=\mp\frac{D}{2\epsilon_0}\ \text{ on the two sides}", (3.4, 2.2), 30, 6.4)
        a2 = E(r"\text{rest of the layer (with hole): continuous}", (3.4, 1.0), 30, 6.4)
        a3 = E(r"\Phi_2-\Phi_1=D/\epsilon_0\qquad(1.27)", (3.4, -0.3), 40, 6.4)
        t = N("like (1.22) for the normal field across a charge sheet", (3.4, -1.4), GREY_B, 20, 6.4)
        a4 = E(r"\text{inside: }\ E\,d=\frac{\sigma}{\epsilon_0}\,d\ \to\ \frac{D}{\epsilon_0}", (3.4, -2.6), 34, 6.4)
        self.nar("There is a jump in the potential on crossing a dipole layer. Let the observation point come very close to the layer. Split the layer into a small disc just under the point, and everything else. The disc is small enough to be flat with constant D. Seen from very close, it fills half of all directions. So on the inner side its potential is minus D over two epsilon zero, and on the outer side plus that. The curve shows the exact potential on the axis of a uniformly polarised disc. The remainder, with its hole, is continuous across the plane of the hole. So the total jump in potential is D over epsilon zero. It plays the role that the jump in normal field played for a charge sheet. Physically it is the potential drop inside the layer, the field between the two sheets times their separation, taken before the limit.",
                 [FadeIn(h), Create(ax), FadeIn(lz), FadeIn(lP)],
                 still(),
                 still(),
                 still(),
                 [FadeIn(a1), FadeIn(lu), FadeIn(ld)],
                 [Create(left), Create(right), Create(jump)],
                 FadeIn(a2),
                 [FadeIn(a3), Create(box(a3, PHI))],
                 FadeIn(t),
                 FadeIn(a4),
                 still())

    # ------------------------------------------------------------ 1.7
    def sc70_poisson(self):
        h = sec("1.7", "Poisson and Laplace equations")
        a1 = E(r"\nabla\cdot\mathbf{E}=\rho/\epsilon_0", (-3.4, 2.2), 38)
        a2 = E(r"\mathbf{E}=-\nabla\Phi", (3.4, 2.2), 38)
        a3 = E(r"\nabla^2\Phi=-\rho/\epsilon_0\qquad(1.28)", (0, 0.7), 46, 9)
        t3 = N("Poisson equation", (0, -0.2), GLD, 24, 6)
        a4 = E(r"\nabla^2\Phi=0\qquad(1.29)", (0, -1.4), 44, 9)
        t4 = N("Laplace equation: wherever there is no charge", (0, -2.3), GF, 24, 9)
        t5 = N("is the integral (1.17) really a solution of Poisson's equation? the integrand is singular", (0, -3.3), WHITE, 20, 12)
        self.nar("We now have two differential equations for the electrostatic field. The divergence of E equals rho over epsilon zero. The vanishing curl says that E is minus the gradient of Phi. Combine them, and a single equation for Phi appears. This is the Poisson equation. Where there is no charge, it becomes the Laplace equation. We already have a solution, the integral of the density over distance. Let us check directly that it solves Poisson's equation, which needs care because the integrand is singular.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 [FadeIn(t3), Create(box(a3, PHI))],
                 [FadeIn(a4), FadeIn(t4)],
                 still(),
                 FadeIn(t5))

    def sc71_apot(self):
        h = sec("1.7", "The a-potential")
        a1 = E(r"\Phi_a(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{x}')}{\sqrt{(\mathbf{x}-\mathbf{x}')^2+a^2}}\,d^3x'", (3.0, 2.3), 34, 7)
        a2 = E(r"\nabla^2\Phi_a=-\frac{1}{4\pi\epsilon_0}\int\rho(\mathbf{x}')\left[\frac{3a^2}{(r^2+a^2)^{5/2}}\right]d^3x'\quad(1.30)", (3.0, 0.8), 32, 7.4)
        a3 = E(r"4\pi\int_0^\infty\frac{3a^2\,r^2\,dr}{(r^2+a^2)^{5/2}}=4\pi\quad\text{for every }a", (3.0, -0.7), 32, 7)
        a4 = E(r"\nabla^2\Phi_a=-\frac{1}{\epsilon_0}\int_0^R\frac{3a^2}{(r^2+a^2)^{5/2}}\left[\rho(\mathbf{x})+\frac{r^2}{6}\nabla^2\rho+\cdots\right]r^2dr+O(a^2)", (0, -2.0), 30, 13)
        a5 = E(r"\nabla^2\Phi_a=-\frac{\rho(\mathbf{x})}{\epsilon_0}\left(1+O(a^2/R^2)\right)+O(a^2,a^2\log a)\,\nabla^2\rho+\cdots", (0, -3.2), 30, 13)
        ax = axes2((-6.6, -0.6), 5.0, 3.4)
        def f(a, col):
            return plot(lambda r: (-6.6 + 2.0 * r, -0.6 + 0.75 * 3 * a * a * r * r / (r * r + a * a) ** 2.5), 0.0, 2.3, col, 300, 4)
        c1, c2, c3 = f(1.0, EC), f(0.5, GF), f(0.25, GLD)
        cap = N("r² × bracket: same area, packed toward r = 0", (-4.2, -0.95), GLD, 20, 5)
        self.nar("The trick is to soften the singularity. Replace one over the distance by one over the square root of distance squared plus a squared. Call the result the a potential. The true potential is its limit as a goes to zero. Now the Laplacian can be taken inside safely. The bracket is well behaved for any nonzero a, and as a shrinks it piles up at r equals zero. Yet its volume integral stays equal to four pi for every a. Split space by a sphere of fixed radius R around the point x, with rho nearly constant inside and a much smaller than R. The outside contributes something that vanishes like a squared. Inside, expand rho in a Taylor series about x. Doing the radial integral gives minus rho over epsilon zero, plus terms that vanish with a. In the limit we recover the Poisson equation.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 still(),
                 still(),
                 FadeIn(a2),
                 [Create(ax), Create(c1), FadeIn(cap)],
                 [Create(c2), Create(c3), FadeIn(a3)],
                 still(),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 Create(box(a5, GF)))

    def sc72_delta(self):
        h = sec("1.7", "The delta function form")
        a1 = E(r"\nabla^2\left(\frac1r\right)=0\quad(r\neq0),\qquad\int\nabla^2\left(\frac1r\right)d^3x=-4\pi", (0, 2.0), 36, 12)
        a2 = E(r"\nabla^2\left(\frac{1}{r}\right)=-4\pi\,\delta(\mathbf{x})", (0, 0.5), 44, 9)
        a3 = E(r"\nabla^2\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)=-4\pi\,\delta(\mathbf{x}-\mathbf{x}')\qquad(1.31)", (0, -1.1), 44, 11)
        t = N("the potential of a unit point source", (0, -2.3), GLD, 24, 9)
        d = dot((-5.6, -3.0), RHO, 0.12)
        rings = VGroup(*[Circle(radius=r, color=PHI, stroke_width=2).move_to(P2(-5.6, -2.4)) for r in (0.25, 0.55, 0.9)])
        rings.move_to(P2(-5.6, -2.8))
        d.move_to(rings)
        self.nar("The same facts can be stated compactly. The Laplacian of one over r vanishes away from the origin. Its volume integral is minus four pi. Those are exactly the properties of minus four pi times a delta function. Moving the source to x prime gives the form we will use again and again. It says that one over the distance is the potential of a unit point source.",
                 FadeIn(h),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 [FadeIn(a3), Create(box(a3, GF))],
                 [FadeIn(t), FadeIn(d), Create(rings)])

    # ------------------------------------------------------------ 1.8
    def sc80_why(self):
        h = sec("1.8", "Green's theorem: why we need it")
        V = blob((-3.6, -0.4), 2.4, 2.0, RHO, 1.3, 5, 0.08)
        inside = VGroup(q((-4.3, 0.0), 1, 0.18), q((-3.0, -0.9), -1, 0.18))
        lv = N("V, bounded by S", (-3.6, -2.95), RHO, 22, 4)
        outside = VGroup(*[q(p, s, 0.14) for p, s in [((-6.5, 1.8), 1), ((-0.6, 1.3), -1), ((-6.4, -2.2), -1), ((-0.7, -2.0), 1)]])
        lb = N("prescribed conditions on S", (-3.6, 2.2), GLD, 22, 5)
        a1 = N("with no boundaries, (1.17) is all we need", (3.4, 2.0), WHITE, 22, 6)
        a2 = N("real problems: a finite region, with conditions on its surface", (3.4, 0.7), WHITE, 22, 6)
        a3 = N("charges outside could mimic them, but (1.17) is then awkward (except e.g. images)", (3.4, -0.9), GREY_B, 22, 6)
        a4 = N("tool: Green's identities (1824), from the divergence theorem", (3.4, -2.6), GF, 22, 6)
        self.nar("If charges were always given and there were no boundaries, the integral for Phi would settle every problem. We would not need Poisson or Laplace equations at all. In fact many problems concern a finite region, with or without charge inside, and prescribed conditions on its surface. Those conditions can be imagined as produced by suitable charges outside the region. But then the integral over all charges is an awkward way to compute, except in simple cases such as image charges. To handle boundaries we need new tools, the identities that George Green published in 1824. They follow from the divergence theorem.",
                 [FadeIn(h), FadeIn(a1), FadeIn(inside)],
                 still(),
                 [FadeIn(a2), Create(V), FadeIn(lv), FadeIn(lb)],
                 [FadeIn(outside)],
                 [FadeIn(a3)],
                 FadeIn(a4),
                 still())

    def sc81_identities(self):
        h = sec("1.8", "Green's first and second identities")
        a1 = E(r"\int_V\nabla\cdot\mathbf{A}\,d^3x=\oint_S\mathbf{A}\cdot\mathbf{n}\,da,\qquad\mathbf{A}=\phi\nabla\psi", (0, 2.45), 34, 11)
        a2 = E(r"\nabla\cdot(\phi\nabla\psi)=\phi\nabla^2\psi+\nabla\phi\cdot\nabla\psi\qquad(1.32)", (0, 1.35), 34, 11)
        a3 = E(r"\phi\nabla\psi\cdot\mathbf{n}=\phi\frac{\partial\psi}{\partial n}\qquad(1.33)", (0, 0.3), 34, 9)
        a4 = E(r"\int_V\left(\phi\nabla^2\psi+\nabla\phi\cdot\nabla\psi\right)d^3x=\oint_S\phi\frac{\partial\psi}{\partial n}\,da\qquad(1.34)", (0, -0.9), 34, 11)
        a5 = E(r"\int_V\left(\psi\nabla^2\phi+\nabla\psi\cdot\nabla\phi\right)d^3x=\oint_S\psi\frac{\partial\phi}{\partial n}\,da\qquad\text{(swapped)}", (0, -2.0), 32, 11)
        a6 = E(r"\int_V\left(\phi\nabla^2\psi-\psi\nabla^2\phi\right)d^3x=\oint_S\left[\phi\frac{\partial\psi}{\partial n}-\psi\frac{\partial\phi}{\partial n}\right]da\qquad(1.35)", (0, -3.25), 34, 11)
        t = N("∂/∂n: normal derivative, outward from V", (5.0, 0.3), GREY_B, 20, 3.6)
        self.nar("Apply the divergence theorem to a special vector field, phi times the gradient of psi, where both are arbitrary scalar fields. Its divergence has two terms, phi times the Laplacian of psi, and the dot product of the two gradients. On the surface, its normal component is phi times the normal derivative of psi, taken outward from the volume. Substituting gives Green's first identity. Now write the same identity with phi and psi exchanged. Subtract one from the other. The products of gradients cancel. What remains is Green's second identity, usually called Green's theorem.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(t)],
                 [FadeIn(a4), Create(box(a4, EC))],
                 FadeIn(a5),
                 a5.animate.set_color(GLD),
                 [a4[0].animate.set_color(WHITE)],
                 [FadeIn(a6), Create(box(a6, GF))])

    def sc82_integral(self):
        h = sec("1.8", "Poisson's equation as an integral equation")
        a1 = E(r"\psi=\frac{1}{R}=\frac{1}{|\mathbf{x}-\mathbf{x}'|},\quad\phi=\Phi,\quad\nabla^2\Phi=-\rho/\epsilon_0", (0, 2.45), 34, 11)
        a2 = E(r"\int_V\left[-4\pi\Phi(\mathbf{x}')\,\delta(\mathbf{x}-\mathbf{x}')+\frac{\rho(\mathbf{x}')}{\epsilon_0R}\right]d^3x'=\oint_S\left[\Phi\frac{\partial}{\partial n'}\left(\frac1R\right)-\frac1R\frac{\partial\Phi}{\partial n'}\right]da'", (0, 1.15), 32, 13)
        a3 = E(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int_V\frac{\rho(\mathbf{x}')}{R}\,d^3x'+\frac{1}{4\pi}\oint_S\left[\frac1R\frac{\partial\Phi}{\partial n'}-\Phi\frac{\partial}{\partial n'}\left(\frac1R\right)\right]da'\quad(1.36)", (0, -0.4), 34, 13)
        t = N("x inside V. x is the observation point, x' is integrated over", (0, -1.45), GREY_B, 22, 11)
        t2 = N("x outside V: the left side is zero", (-3.6, -2.4), GLD, 22, 6)
        t3 = E(r"\text{surface terms}=\ \sigma=\epsilon_0\frac{\partial\Phi}{\partial n'}\ \text{ and }\ D=-\epsilon_0\Phi", (3.1, -2.4), 30, 7)
        t4 = N("their jumps (1.22), (1.27) give zero field and zero potential outside", (0, -3.3), GF, 22, 12)
        self.nar("Choose psi to be one over R, the distance from the observation point x to the integration point x prime. Choose phi to be the potential itself. The Laplacian of one over R is minus four pi times a delta function, and the Laplacian of Phi is minus rho over epsilon zero. So Green's theorem takes this form. If x lies inside V, the delta function picks out Phi at x, and we can solve for it. The first term is the potential of the charge inside. The second is a surface integral of the potential and its normal derivative. If x lies outside, the left side is zero instead. The footnoted objection that one over R is singular can be met by cutting out a small sphere. The surface terms have a physical reading. One is the potential of a surface charge, epsilon zero times the normal derivative. The other is that of a dipole layer, minus epsilon zero times Phi. Their jumps across S produce exactly zero field and zero potential outside.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 still(),
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(t), Create(box(a3, PHI))],
                 still(),
                 still(),
                 FadeIn(t2),
                 still(),
                 FadeIn(t3),
                 still(),
                 still(),
                 FadeIn(t4))

    def sc83_remarks(self):
        h = sec("1.8", "Two remarks on the result")
        S = Circle(radius=0.8, color=GLD, stroke_width=5).move_to(P2(-4.6, 0.8))
        S2 = Circle(radius=2.0, color=GLD, stroke_width=2).move_to(P2(-4.6, 0.3))
        ch = q((-4.6, 0.8), 1, 0.2)
        a1 = E(r"S\to\infty\ \text{ and }\ E \text{ falls faster than }R^{-1}:\quad(1.36)\to(1.17)", (2.6, 2.1), 32, 8)
        V = blob((-4.6, -1.9), 1.5, 0.9, RHO, 0.3, 4, 0.1)
        a2 = E(r"\rho=0:\ \ \Phi\ \text{inside from}\ \Phi\ \text{and}\ \frac{\partial\Phi}{\partial n}\ \text{on}\ S", (2.6, 0.5), 32, 8)
        a3 = N("this is an integral statement, not yet a solution", (2.6, -0.9), WHITE, 24, 8)
        a4 = N("giving both Φ and ∂Φ/∂n arbitrarily (Cauchy conditions) over-specifies the problem", (2.6, -2.3), REDc, 22, 8)
        self.nar("Two remarks follow. First, push the surface out to infinity. If the field on it falls off faster than one over R, the surface integral vanishes, and we get back the familiar integral over charge. Second, take a region with no charge. Then the potential everywhere inside is expressed through its value and its normal derivative on the surface alone. This may look like the answer to any boundary problem, but it is not. We are not free to choose both of those freely. Prescribing both, called Cauchy conditions, over specifies the problem.",
                 [FadeIn(h)],
                 [FadeIn(ch), Create(S)],
                 [FadeIn(a1), cont(Transform(S, S2), 2.5)],
                 [FadeOut(S), FadeOut(ch), Create(V)],
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4))

    # ------------------------------------------------------------ 1.9
    def sc90_types(self):
        h = sec("1.9", "Dirichlet and Neumann conditions")
        def panel(cx, col):
            return blob((cx, -0.2), 2.2, 1.7, col, 0.9, 6, 0.06)
        d = panel(-3.5, PHI)
        n = panel(3.5, EC)
        dvals = VGroup(*[dot(blob_pt((-3.5, -0.2), 2.2, 1.7, t, 0.9), PHI, 0.12) for t in np.linspace(0, TAU, 14, endpoint=False)])
        narr = VGroup()
        for t in np.linspace(0, TAU, 14, endpoint=False):
            p = np.array(blob_pt((3.5, -0.2), 2.2, 1.7, t, 0.9))
            u = (p - np.array([3.5, -0.2]))
            u = u / np.linalg.norm(u)
            narr.add(vec(tuple(p), tuple(p + 0.55 * u), EC, 4, 0.14))
        t1 = N("Dirichlet: Φ given on S", (-3.5, 2.3), PHI, 26, 6)
        t2 = N("Neumann: ∂Φ/∂n given on S", (3.5, 2.3), EC, 26, 6)
        e1 = N("conductors held at chosen potentials", (-3.5, -2.75), GREY_B, 20, 5.6)
        e2 = N("same as a given surface charge density", (3.5, -2.75), GREY_B, 20, 5.6)
        q_ = N("does each give a unique solution?", (0, -3.45), GLD, 24, 9)
        self.nar("So which boundary conditions give a unique and sensible solution inside a bounded region? Physical experience suggests one answer. Fix the potential on a closed surface, for example with conductors held at chosen potentials. This is the Dirichlet problem. It is also plausible that fixing the normal derivative, which is the normal field or surface charge, everywhere on the surface determines the solution. This is the Neumann condition. We now prove both expectations with Green's first identity.",
                 [FadeIn(h), Create(d), Create(n)],
                 still(),
                 [FadeIn(t1), FadeIn(dvals), FadeIn(e1)],
                 still(),
                 [FadeIn(t2), Create(narr), FadeIn(e2)],
                 still(),
                 FadeIn(q_))

    def sc91_unique(self):
        h = sec("1.9", "Uniqueness proof")
        a1 = E(r"\text{suppose two solutions }\Phi_1,\Phi_2\text{ with the same data.}\quad U=\Phi_2-\Phi_1\quad(1.37)", (0, 2.45), 32, 12)
        a2 = E(r"\nabla^2U=0\ \text{in }V;\qquad U=0\ \text{ or }\ \frac{\partial U}{\partial n}=0\ \text{on }S", (0, 1.3), 34, 11)
        a3 = E(r"\int_V\left(U\nabla^2U+\nabla U\cdot\nabla U\right)d^3x=\oint_SU\frac{\partial U}{\partial n}\,da\qquad(1.38)", (0, 0.1), 34, 11)
        a4 = E(r"\int_V|\nabla U|^2\,d^3x=0\ \Rightarrow\ \nabla U=0\ \Rightarrow\ U=\text{const}", (0, -1.2), 38, 11)
        a5 = E(r"\text{Dirichlet: }U=0,\ \ \Phi_1=\Phi_2", (-3.4, -2.5), 36, 6.4)
        a6 = E(r"\text{Neumann: unique up to a constant}", (3.4, -2.5), 34, 6.4)
        t = N("an integral of a square is zero only if the integrand is zero everywhere", (0, -3.35), GLD, 22, 12)
        self.nar("Suppose, on the contrary, that there are two solutions of Poisson's equation with the same boundary data. Let U be their difference. The charge cancels, so U satisfies Laplace's equation inside. On the surface, either U vanishes or its normal derivative does. Put U in both places in Green's first identity. On the right side, one factor in the integrand is zero, so the surface term vanishes. On the left, the Laplacian term vanishes too. What is left is the integral of the square of the gradient of U. A square is never negative, so the gradient must vanish everywhere, and U is constant. With Dirichlet data U is zero on the surface, so the constant is zero and the solutions coincide. With Neumann data the solution is unique apart from an unimportant additive constant.",
                 [FadeIn(h)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 still(),
                 still(),
                 [FadeIn(a4), Create(box(a4, GF))],
                 [FadeIn(t)],
                 FadeIn(a5),
                 FadeIn(a6))

    def sc92_mixed(self):
        h = sec("1.9", "Mixed, Cauchy, open surfaces")
        c = (-3.8, -0.2)
        top = Arc(radius=2.0, start_angle=0, angle=PI, arc_center=P2(*c), color=PHI, stroke_width=8)
        bot = Arc(radius=2.0, start_angle=PI, angle=PI, arc_center=P2(*c), color=EC, stroke_width=8)
        l1 = N("Φ given here", (-3.8, 2.25), PHI, 22, 5)
        l2 = N("∂Φ/∂n given here", (-3.8, -2.65), EC, 22, 5)
        a1 = N("mixed conditions: still a unique solution", (3.2, 2.1), GF, 24, 7)
        a2 = N("both Φ and ∂Φ/∂n on a closed surface: in general no solution", (3.2, 0.7), REDc, 22, 7)
        a3 = N("the two separate problems are each already unique, and need not agree (check with (1.36))", (3.2, -0.8), GREY_B, 20, 7)
        a4 = N("open surfaces with Cauchy data need more care (not treated here)", (3.2, -2.0), GREY_B, 20, 7)
        a5 = N("electrostatics: Dirichlet or Neumann on a closed surface, part or all of it possibly at infinity", (3.2, -3.3), GLD, 20, 7.6)
        self.nar("The same identity gives a further result. The right side still vanishes if we fix the potential on part of the surface and the normal derivative on the rest. So mixed boundary conditions also give a unique solution. Cauchy conditions, with both fixed on a closed surface, generally give no solution. The reason is that each kind of data alone already fixes a solution, and the two will usually disagree. One can also check that such values, put into the integral relation, do not come back at the surface. The case of Cauchy data on an open surface needs a longer discussion. The conclusion is that an electrostatic problem is specified by Dirichlet or Neumann conditions on a closed surface.",
                 [FadeIn(h), Create(top), Create(bot)],
                 [FadeIn(l1), FadeIn(l2)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5))

    def sc95_summary(self):
        h = sec("Recap", "What we built")
        ps = VGroup(pill("Coulomb, superposition and Gauss: div E = ρ/ε₀", EC, 9.8, 0.75, 22),
                    pill("curl E = 0, so E = -grad Φ, and Poisson's equation", PHI, 9.8, 0.75, 22),
                    pill("charge sheet: field jumps. dipole layer: potential jumps", PUR, 9.8, 0.75, 22),
                    pill("Green's theorem gives the integral relation (1.36)", GF, 9.8, 0.75, 22),
                    pill("Dirichlet or Neumann data give a unique solution", GLD, 9.8, 0.75, 22)).arrange(DOWN, buff=0.35).move_to(P2(0, -0.3))
        ps = with_icons(ps, ["charge", "pot", "capacitor", "region", "one"])
        self.nar("To summarise, Coulomb's law and superposition give Gauss's law. The curl free field has a potential, which obeys Poisson's equation. Surface charge makes the normal field jump, and a dipole layer makes the potential jump. Green's theorem turns Poisson's equation into an integral relation with surface terms. And Dirichlet or Neumann data fix the solution. Next we find that solution formally, using Green functions.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(ps[4]))

    def sc99_end(self):
        self.end_card("J03", "Formal solution with the Green function")
