from ph import *
from jhelp_c import *


def loop_flux(a, R, Z, n=240):
    """flux function rho*A_phi of a circular loop of radius a in the z = 0 plane (mu0 I = 1), from (5.36)"""
    rho = np.abs(R)
    out = np.zeros_like(rho)
    for ph_ in (np.arange(n) + 0.5) * TAU / n:
        out += np.cos(ph_) / np.sqrt(a * a + rho ** 2 + Z ** 2 - 2 * a * rho * np.cos(ph_) + 2e-3)
    return rho * out * a / (4 * PI) * TAU / n


def shell_coeffs(mu, a, b, H0=1.0):
    """solve the four equations (5.120) for alpha1, beta1, gamma1, delta1"""
    M = np.array([[1, -b ** 3, -1, 0], [2, mu * b ** 3, -2 * mu, 0], [0, a ** 3, 1, -a ** 3], [0, mu * a ** 3, -2 * mu, -a ** 3]], dtype=float)
    return np.linalg.solve(M, np.array([b ** 3 * H0, -b ** 3 * H0, 0, 0], dtype=float))


def hole_phi(a, y, z):
    """total magnetic scalar potential in the plane x = 0 for the hole problem, H0 = 1 along y"""
    rho = np.abs(y)
    lam = 0.5 * (np.sqrt((rho - a) ** 2 + z ** 2) + np.sqrt((rho + a) ** 2 + z ** 2))
    lam = max(lam, a)
    phi1 = y / PI * (np.arcsin(min(a / lam, 1.0)) - a * np.sqrt(max(lam * lam - a * a, 0.0)) / lam ** 2)
    return -y + phi1 if z > 0 else -phi1


class J08(PH):
    def sc00_title(self):
        self.title_card("Lecture J08", "Boundary value problems in magnetostatics (Jackson chapter 5)")

    # ------------------------------------------------------------------ 5.1
    def sc01_intro(self):
        h = ttl("5.1  Magnetostatics")
        earth = Circle(radius=1.1, color=EC, stroke_width=3).set_fill(EC, 0.15).move_to(P2(-4.0, 0.1))
        flds = dipole_lines(P2(-4.0, 0.1), (2.0, 2.8), BC, 2.8, 2.5, rmin=1.12)
        mono = VGroup(chg(P2(1.0, 0.8), 1, 0.3), N("electric charge: exists", 3.7, 0.8, WHITE, 24, 4.6))
        mg = VGroup(Rectangle(width=0.55, height=0.55, stroke_width=2, color=WHITE).set_fill(REDc, 0.8).move_to(P2(0.75, -0.6)),
                    Rectangle(width=0.55, height=0.55, stroke_width=2, color=WHITE).set_fill(EC, 0.8).move_to(P2(1.3, -0.6)),
                    N("magnetic charge: none found", 4.3, -0.6, WHITE, 24, 5))
        t = N("lodestones, the compass, Gilbert on the earth as a magnet (up to 1600)", 0, 2.4, GREY_B, 23, 12)
        end = N("the basic magnetic object is the dipole", 2.8, -2.2, GLD, 26, 7)
        self.nar("Chapter five turns to steady magnetic fields. Magnetism was known in ancient times, as lodestones, the compass, and Gilbert's study of the earth.",
                 FadeIn(h),
                 [FadeIn(t), FadeIn(earth), Create(flds)])
        self.nar("Yet its basic laws came much later than electrostatics. The root reason is that there are no free magnetic charges.",
                 FadeIn(mono),
                 FadeIn(mg))
        self.nar("So magnetic phenomena look quite different from electric ones, and the basic object in early studies was the magnetic dipole.",
                 still(),
                 FadeIn(end))

    def sc02_defs(self):
        h = ttl("5.1  Flux density and current")
        c = P2(-4.2, 0.4)
        fld = VGroup(*[vec(P2(-6.5, y), P2(-2.0, y), BC, 2.5, 0.14) for y in (-0.8, 0.4, 1.6)])
        th = ValueTracker(1.1)
        needle = always_redraw(lambda: vec(c - 0.75 * P2(np.cos(th.get_value()), np.sin(th.get_value())), c + 0.75 * P2(np.cos(th.get_value()), np.sin(th.get_value())), WHITE, 8, 0.25))
        mu = Q(r"\boldsymbol\mu", -3.55, 1.25, 32)
        bl = Q(r"\mathbf{B}", -1.6, 1.6, 32, BC)
        a = Q(r"\mathbf{N}=\boldsymbol\mu\times\mathbf{B}", 3.0, 2.0, 44, GLD)
        na = N("(5.1) torque on a small, weak test dipole", 3.0, 1.1, GREY_B, 22, 7)
        j = N("J: charge crossing unit area per unit time (A/m²); for thin wires use the current I", 3.0, 0.0, GREY_B, 22, 6.6)
        b = Q(r"\frac{\partial\rho}{\partial t}+\nabla\cdot\mathbf{J}=0", 3.0, -1.4, 40, EC)
        nb = N("(5.2) charge is conserved", 3.0, -2.4, GREY_B, 22, 7)
        d = Q(r"\nabla\cdot\mathbf{J}=0", -3.6, -2.4, 46, RHO)
        bd = box(d)
        nd = N("(5.3) steady state: magnetostatics", -3.6, -3.4, GLD, 23, 6)
        self.nar("The direction of the magnetic flux density B is defined as the direction in which a small test dipole tends to point.",
                 [FadeIn(h), FadeIn(fld), FadeIn(bl), FadeIn(needle), FadeIn(mu)],
                 [FadeOut(mu), cont(th.animate.set_value(0.0), 2.0)])
        self.nar("Its magnitude is defined through the torque on that dipole, moment cross B.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("The quantitative theory had to wait for the link with currents. A current is charge in motion, described by the current density J.",
                 still(),
                 FadeIn(j))
        self.nar("Charge conservation ties charge density and current through the continuity equation.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Steady magnetic phenomena are those with no change in charge density anywhere, so the divergence of J vanishes.",
                 [FadeIn(d), Create(bd), FadeIn(nd)])

    # ------------------------------------------------------------------ 5.2
    def sc03_biot(self):
        h = ttl("5.2  The Biot and Savart law")
        wire = ParametricFunction(lambda t: P2(-6.3 + 4.6 * t, 0.2 + 1.7 * np.sin(1.7 * t)), t_range=[0, 1, 0.02], color=GREY_B, stroke_width=5)
        p0 = P2(-6.3 + 4.6 * 0.3, 0.2 + 1.7 * np.sin(0.51))
        t_ = P2(4.6, 1.7 * 1.7 * np.cos(0.51))
        t_ = t_ / np.linalg.norm(t_)
        dl = vec(p0 - 0.3 * t_, p0 + 0.45 * t_, RHO, 8, 0.2)
        dll = Q(r"d\mathbf{l}", -5.2, 1.75, 30, RHO)
        P = P2(-2.6, -1.6)
        pd = Dot(P, color=WHITE)
        pl = Q("P", -2.6, -2.0, 30)
        xv = vec(p0, P, EC, 3, 0.16)
        xl = Q(r"\mathbf{x}", -3.7, -0.3, 30, EC)
        ring = VGroup(Circle(radius=0.28, color=BC, stroke_width=4).move_to(P), Cross(stroke_color=BC, stroke_width=3).scale(0.13).move_to(P))
        hist = VGroup(N("1819: Oersted, currents deflect magnets", 3.1, 2.3, GREY_B, 22, 7),
                      N("1820: Biot and Savart", 3.1, 1.6, GREY_B, 22, 7),
                      N("1820 to 1825: Ampère, forces between currents", 3.1, 0.9, GREY_B, 22, 7))
        a = Q(r"d\mathbf{B}=kI\,\frac{d\mathbf{l}\times\mathbf{x}}{|\mathbf{x}|^3}", 3.1, -0.7, 46, BC)
        bx = box(a)
        na = N("(5.4) inverse square, like Coulomb, but a vector product", 3.1, -2.0, GREY_B, 22, 7)
        note = N("dB points into the screen here", -3.6, -3.0, BC, 21, 5)
        self.nar("The experimental story starts in eighteen nineteen, when Oersted saw currents deflect compass needles.",
                 [FadeIn(h), Create(wire)],
                 FadeIn(hist[0]))
        self.nar("Biot and Savart, and then Ampère much more thoroughly, established how currents make fields and push on each other.",
                 FadeIn(hist[1]),
                 FadeIn(hist[2]))
        self.nar("The basic relation concerns a small element d l of a thin wire carrying a current I.",
                 [Create(dl), FadeIn(dll)])
        self.nar("Let x run from that element to the observation point P.",
                 [FadeIn(pd), FadeIn(pl), Create(xv), FadeIn(xl)])
        self.nar("Its contribution to B is proportional to d l cross x, over the cube of the distance.",
                 [FadeIn(a), Create(bx), FadeIn(na)])
        self.nar("So the field is perpendicular to both the element and the line to P.",
                 [Create(ring), FadeIn(note)])

    def sc04_caution(self):
        h = ttl("5.2  A word of caution")
        seg = vec(P2(-5.4, 0.8), P2(-2.6, 0.8), RHO, 9, 0.3)
        sl = Q(r"I\,d\mathbf{l}", -4.0, 1.4, 34, RHO)
        a1 = N("current appears from nothing", -5.6, 0.1, REDc, 21, 2.8)
        a2 = N("and vanishes again", -2.3, 0.1, REDc, 21, 2.8)
        warn = N("∇·J = 0 is violated by a lone element", -4.0, -1.0, GLD, 23, 6)
        mv = VGroup(chg(P2(-4.6, -2.3), 1, 0.24), vec(P2(-4.3, -2.3), P2(-2.8, -2.3), WHITE, 5), Q(r"q,\ \mathbf{v}", -3.6, -2.9, 32))
        b = Q(r"\mathbf{B}=kq\,\frac{\mathbf{v}\times\mathbf{x}}{|\mathbf{x}|^3}", 3.1, 1.6, 46, BC)
        nb = N("(5.5)", 6.0, 1.6)
        c = N("only for v much less than c, negligible acceleration, and it depends on time", 3.1, 0.2, GREY_B, 23, 6.6)
        d = N("so: use (5.4) only as an element of a sum over a whole circuit", 3.1, -1.4, GRNc, 24, 6.6)
        e = N("many charges in the limit of a steady flow do reproduce the integral of (5.4)", 3.1, -2.8, GREY_B, 21, 6.6)
        self.nar("It is tempting to read this as Coulomb's law for magnetism, with I d l playing the part of a point charge. That is not right.",
                 [FadeIn(h), Create(seg), FadeIn(sl)],
                 still())
        self.nar("A current element alone cannot exist. Current would appear at one end and disappear at the other, breaking continuity.",
                 FadeIn(a1),
                 [FadeIn(a2), FadeIn(warn)])
        self.nar("One way out is to remember that current is moving charge, and replace I d l by q times v.",
                 FadeIn(mv),
                 [FadeIn(b), FadeIn(nb)])
        self.nar("But that formula is time dependent, and valid only for slow charges with negligible acceleration.",
                 FadeIn(c))
        self.nar("For steady fields we therefore keep the element form, and always integrate over complete circuits.",
                 FadeIn(d))
        self.nar("Exact fields of many moving charges do add up to the circuit result for a steady flow, a subtle point treated much later.",
                 FadeIn(e))

    def sc05_units(self):
        h = ttl("5.2  The constant k")
        g1 = N("Gaussian units", -3.5, 2.1, GLD, 26, 5)
        a = Q(r"k=\frac1c", -3.5, 1.0, 48, GLD)
        t1 = N("E and B have the same dimensions", -3.5, -0.2, GREY_B, 23, 6)
        g2 = N("SI units (used here)", 3.5, 2.1, EC, 26, 5)
        b = Q(r"k=\frac{\mu_0}{4\pi}=10^{-7}\ \text{N/A}^2\ \text{(or H/m)}", 3.5, 1.0, 36, EC, 6.4)
        t2 = N("B in N/(A m), E in N/C", 3.5, -0.2, GREY_B, 23, 6)
        t3 = N("B times a speed has the dimensions of E", 3.5, -1.2, GREY_B, 23, 6.4)
        c = Q(r"E\ \text{and}\ cB\ \text{form}\ F^{\mu\nu}\quad(\text{chapter 11})", 0, -2.6, 36, PHI)
        self.nar("The size of the constant k depends on the system of units.",
                 [FadeIn(h), FadeIn(g1), FadeIn(g2)])
        self.nar("In Gaussian units it turns out to be one over the speed of light, which was a puzzle before relativity.",
                 FadeIn(a),
                 FadeIn(t1))
        self.nar("In SI units it is mu zero over four pi, ten to the minus seven newtons per square ampere.",
                 [FadeIn(b), FadeIn(t2)])
        self.nar("Here B times a speed has the dimensions of E.",
                 FadeIn(t3))
        self.nar("Since c is the natural speed of electromagnetism, E and c B combine into one relativistic field tensor.",
                 FadeIn(c))

    def sc06_wire(self):
        h = ttl("5.2  The long straight wire")
        x0 = -4.6
        wire = Line(P2(x0, -3.0), P2(x0, 2.6), color=GREY_B, stroke_width=6)
        cur = vec(P2(x0 - 0.35, 0.9), P2(x0 - 0.35, -0.2), RHO, 4)
        il = Q("I", x0 - 0.7, 0.35, 32, RHO)
        P = P2(x0 + 3.0, -1.0)
        el = Line(P2(x0, 0.9), P2(x0, 1.35), color=RHO, stroke_width=10)
        xv = vec(P2(x0, 1.1), P, EC, 3, 0.16)
        rv = DashedLine(P2(x0, -1.0), P, color=GREY_B)
        rl = Q("R", x0 + 1.5, -1.35, 30, GREY_B)
        pl = Q("P", P[0] + 0.3, P[1], 30)
        ll = Q("l", x0 + 0.3, 0.1, 30, GREY_B)
        a = Q(r"|d\mathbf{l}\times\mathbf{x}|=R\,dl,\qquad|\mathbf{x}|=\sqrt{R^2+l^2}", 2.9, 2.0, 32, WHITE, 7.2)
        b = Q(r"|\mathbf{B}|=\frac{\mu_0}{4\pi}IR\int_{-\infty}^{\infty}\frac{dl}{(R^2+l^2)^{3/2}}", 2.9, 0.6, 36, BC)
        c = Q(r"\int_{-\infty}^{\infty}\frac{dl}{(R^2+l^2)^{3/2}}=\left[\frac{l}{R^2\sqrt{R^2+l^2}}\right]_{-\infty}^{\infty}=\frac{2}{R^2}", 2.9, -0.9, 32, GREY_A, 7)
        d = Q(r"|\mathbf{B}|=\frac{\mu_0}{2\pi}\,\frac{I}{R}", 2.9, -2.3, 46, BC)
        bd = box(d)
        nd = N("(5.6)", 5.8, -2.3)
        rings = VGroup(*[Ellipse(width=w, height=w * 0.28, color=BC, stroke_width=3).move_to(P2(x0, -2.3)) for w in (1.0, 2.0, 3.2)])
        e = N("same 1/R as the electric field of a line charge", 2.9, -3.4, GREY_B, 22, 7)
        self.nar("Superpose these elements for an infinitely long straight wire.",
                 [FadeIn(h), Create(wire), FadeIn(cur), FadeIn(il)])
        self.nar("Take P at distance R from the wire, and an element at height l from the foot of the perpendicular.",
                 [Create(rv), FadeIn(rl), FadeIn(pl)],
                 [FadeIn(el), Create(xv), FadeIn(ll)])
        self.nar("The cross product has magnitude R d l, and every element points the same way, normal to the plane of the wire and P.",
                 FadeIn(a),
                 still())
        self.nar("So the magnitudes simply add.",
                 FadeIn(b))
        self.nar("The integral is elementary and equals two over R squared.",
                 FadeIn(c))
        self.nar("The result is mu zero I over two pi R, the experimental law of Biot and Savart.",
                 [FadeIn(d), Create(bd), FadeIn(nd)])
        self.nar("The lines of B are circles around the wire. The fall off matches the electric field of a line charge, though the directions differ.",
                 Create(rings),
                 FadeIn(e))

    def sc07_force(self):
        h = ttl("5.2  The force between circuits")
        l1 = ParametricFunction(lambda t: P2(-5.0 + 1.1 * np.cos(t) + 0.15 * np.cos(3 * t), 0.4 + 1.3 * np.sin(t)), t_range=[0, TAU, 0.05], color=RHO, stroke_width=4)
        l2 = ParametricFunction(lambda t: P2(-1.8 + 0.9 * np.cos(t), -0.9 + 1.2 * np.sin(t) + 0.15 * np.sin(2 * t)), t_range=[0, TAU, 0.05], color=EC, stroke_width=4)
        i1 = Q(r"I_1", -5.0, 2.1, 30, RHO)
        i2 = Q(r"I_2", -1.0, -2.35, 30, EC)
        p1 = P2(-5.0 + 1.25, 0.4)
        p2 = P2(-2.7, -0.9)
        d1 = vec(p1 + P2(0, -0.35), p1 + P2(0, 0.4), WHITE, 6, 0.18)
        d2 = vec(p2 + P2(0, 0.35), p2 + P2(0, -0.4), WHITE, 6, 0.18)
        x12 = vec(p2, p1, GRNc, 3, 0.16)
        xl = Q(r"\mathbf{x}_{12}", -3.4, 0.05, 30, GRNc)
        a = Q(r"d\mathbf{F}=I_1\,(d\mathbf{l}_1\times\mathbf{B})", 3.2, 1.7, 42, GLD)
        na = N("(5.7)", 6.2, 1.7)
        b = Q(r"\mathbf{F}_{12}=\frac{\mu_0}{4\pi}\,I_1I_2\oint\oint\frac{d\mathbf{l}_1\times(d\mathbf{l}_2\times\mathbf{x}_{12})}{|\mathbf{x}_{12}|^3}", 3.0, -0.3, 34, EC, 7.0)
        nb = N("(5.8)  x₁₂ points from dl₂ to dl₁", 3.0, -1.7, GREY_B, 22, 6)
        self.nar("Ampère's experiments actually measured the force of one current carrying wire on another.",
                 [FadeIn(h), Create(l1), Create(l2), FadeIn(i1), FadeIn(i2)])
        self.nar("Phrase it in terms of the field: an element of current one in a field B feels this force.",
                 [Create(d1), FadeIn(a), FadeIn(na)])
        self.nar("Let the field come from a second closed loop, using the Biot and Savart expression.",
                 [Create(d2), Create(x12), FadeIn(xl)])
        self.nar("Integrating around both loops gives the total force, the mathematical statement of Ampère's observations.",
                 [FadeIn(b), FadeIn(nb)])

    def sc08_symmetric(self):
        h = ttl("5.2  A symmetric form")
        a = Q(r"\frac{d\mathbf{l}_1\times(d\mathbf{l}_2\times\mathbf{x}_{12})}{|\mathbf{x}_{12}|^3}=-(d\mathbf{l}_1\cdot d\mathbf{l}_2)\,\frac{\mathbf{x}_{12}}{|\mathbf{x}_{12}|^3}+d\mathbf{l}_2\left(\frac{d\mathbf{l}_1\cdot\mathbf{x}_{12}}{|\mathbf{x}_{12}|^3}\right)", 0, 2.0, 36, WHITE, 12)
        na = N("(5.9)", 6.4, 0.9)
        b = Q(r"\frac{d\mathbf{l}_1\cdot\mathbf{x}_{12}}{|\mathbf{x}_{12}|^3}=-d\mathbf{l}_1\cdot\nabla_1\frac{1}{|\mathbf{x}_{12}|}\quad\Rightarrow\quad\oint(\ldots)=0", 0, 0.4, 34, PHI, 11)
        t = N("a perfect differential: zero around a closed path (or one reaching to infinity)", 0, -0.6, GREY_B, 23, 12)
        c = Q(r"\mathbf{F}_{12}=-\frac{\mu_0}{4\pi}\,I_1I_2\oint\oint\frac{(d\mathbf{l}_1\cdot d\mathbf{l}_2)\,\mathbf{x}_{12}}{|\mathbf{x}_{12}|^3}", 0, -2.0, 42, EC)
        bx = box(c)
        nc = N("(5.10): swapping 1 and 2 only reverses x₁₂, so F₂₁ = −F₁₂", 0, -3.3, GRNc, 24, 12)
        self.nar("The integrand does not look symmetric between the two loops, so it hides Newton's third law.",
                 FadeIn(h),
                 still())
        self.nar("Expand the double cross product into two terms.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("In the second term, the bracket is a directional derivative of one over the distance, taken along d l one.",
                 FadeIn(b))
        self.nar("Such a perfect differential integrates to zero around a closed loop, so the term drops out.",
                 FadeIn(t))
        self.nar("What remains depends on the dot product of the two elements, times the separation vector.",
                 [FadeIn(c), Create(bx)])
        self.nar("Now the forces on the two loops are manifestly equal and opposite.",
                 FadeIn(nc))

    def sc09_parallel(self):
        h = ttl("5.2  Parallel wires, and current densities")
        def pair(cx, same):
            g = VGroup()
            for s, up in ((-0.9, True), (0.9, same)):
                x = cx + s
                g.add(Line(P2(x, -0.3), P2(x, 2.1), color=GREY_B, stroke_width=5))
                g.add(vec(P2(x - 0.3, 0.4 if up else 1.4), P2(x - 0.3, 1.4 if up else 0.4), RHO, 4, 0.16))
                out = (1 if s < 0 else -1) if same else (-1 if s < 0 else 1)
                g.add(vec(P2(x + 0.05 * out, 1.75), P2(x + 0.6 * out, 1.75), WHITE, 6, 0.18))
            return g
        p1 = pair(-4.6, True)
        p2 = pair(-1.4, False)
        t1 = N("same direction: attract", -4.6, -0.75, GRNc, 22, 3.2)
        t2 = N("opposite: repel", -1.4, -0.75, REDc, 22, 3)
        a = Q(r"\frac{dF}{dl}=\frac{\mu_0}{2\pi}\,\frac{I_1I_2}{d}", 3.3, 1.2, 46, GLD)
        na = N("(5.11) force per unit length; this long defined the ampere", 3.3, 0.0, GREY_B, 22, 6.4)
        b = Q(r"\mathbf{F}=\int\mathbf{J}(\mathbf{x})\times\mathbf{B}(\mathbf{x})\,d^3x", -3.2, -2.2, 42, EC)
        nb = N("(5.12) total force", -3.2, -3.3, GREY_B, 22, 5)
        c = Q(r"\mathbf{N}=\int\mathbf{x}\times(\mathbf{J}\times\mathbf{B})\,d^3x", 3.4, -2.2, 42, EC)
        nc = N("(5.13) total torque, used in section 5.7", 3.4, -3.3, GREY_B, 22, 6)
        self.nar("For two long parallel wires a distance d apart, the force per unit length is perpendicular to the wires.",
                 [FadeIn(h), FadeIn(p1), FadeIn(p2)],
                 [FadeIn(a), FadeIn(na)])
        self.nar("Currents in the same direction attract, and opposite currents repel.",
                 FadeIn(t1),
                 FadeIn(t2))
        self.nar("Such forces define B without any permanent magnet, and we shall see that they agree with the torque definition.",
                 still(),
                 still())
        self.nar("For a continuous current density in an external field, the total force is the integral of J cross B.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("And the total torque is the integral of x cross that force density.",
                 [FadeIn(c), FadeIn(nc)])

    # ------------------------------------------------------------------ 5.3
    def sc10_divB(self):
        h = ttl("5.3  The differential equations")
        a = Q(r"\mathbf{B}(\mathbf{x})=\frac{\mu_0}{4\pi}\int\mathbf{J}(\mathbf{x}')\times\frac{\mathbf{x}-\mathbf{x}'}{|\mathbf{x}-\mathbf{x}'|^3}\,d^3x'", -0.8, 2.2, 36, BC)
        na = N("(5.14)", 5.6, 2.2)
        b = Q(r"\mathbf{E}(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int\rho(\mathbf{x}')\,\frac{\mathbf{x}-\mathbf{x}'}{|\mathbf{x}-\mathbf{x}'|^3}\,d^3x'", -0.8, 0.85, 32, GREY_A)
        nb = N("(5.15) its electric analogue", 5.0, 0.85, GREY_B, 22, 3.6)
        c = Q(r"\frac{\mathbf{x}-\mathbf{x}'}{|\mathbf{x}-\mathbf{x}'|^3}=-\nabla\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right),\qquad\nabla\times(f\,\mathbf{J}(\mathbf{x}'))=-\mathbf{J}(\mathbf{x}')\times\nabla f", 0, -0.45, 30, GREY_A, 12)
        d = Q(r"\mathbf{B}(\mathbf{x})=\frac{\mu_0}{4\pi}\,\nabla\times\int\frac{\mathbf{J}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", -0.8, -1.7, 38, EC)
        nd = N("(5.16)", 5.6, -1.7)
        e = Q(r"\nabla\cdot\mathbf{B}=0", -0.8, -3.1, 46, GLD)
        be = box(e)
        ne = N("(5.17) analogue of curl E = 0", 4.4, -3.1, GREY_B, 22, 4.6)
        self.nar("For a general current density, the basic law becomes an integral over all the sources.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("It is the magnetic analogue of Coulomb's integral for the electric field.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("As in electrostatics, differential equations are often more convenient. Use the gradient identity from chapter one.",
                 still(),
                 FadeIn(c))
        self.nar("The current depends only on the source point, so the derivative can be pulled outside as a curl.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("The divergence of a curl vanishes. So the divergence of B is zero, the first equation of magnetostatics.",
                 still(),
                 [FadeIn(e), Create(be), FadeIn(ne)])

    def sc11_curlB(self):
        h = ttl("5.3  The curl of B")
        a = Q(r"\nabla\times\mathbf{B}=\frac{\mu_0}{4\pi}\,\nabla\times\nabla\times\int\frac{\mathbf{J}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", -0.6, 2.35, 32)
        na = N("(5.18)", 6.2, 2.35)
        b = Q(r"\nabla\times\mathbf{B}=\frac{\mu_0}{4\pi}\nabla\int\mathbf{J}(\mathbf{x}')\cdot\nabla\frac{1}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'-\frac{\mu_0}{4\pi}\int\mathbf{J}(\mathbf{x}')\,\nabla^2\frac{1}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", -0.3, 1.1, 30, WHITE, 11.8)
        nb = N("(5.19)", 6.4, 1.1)
        c = Q(r"\nabla\frac{1}{|\mathbf{x}-\mathbf{x}'|}=-\nabla'\frac{1}{|\mathbf{x}-\mathbf{x}'|},\qquad\nabla^2\frac{1}{|\mathbf{x}-\mathbf{x}'|}=-4\pi\,\delta(\mathbf{x}-\mathbf{x}')", 0, -0.1, 30, PHI, 11)
        d = Q(r"\nabla\times\mathbf{B}=-\frac{\mu_0}{4\pi}\nabla\int\mathbf{J}(\mathbf{x}')\cdot\nabla'\frac{1}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'+\mu_0\mathbf{J}(\mathbf{x})", -0.3, -1.25, 30, EC, 11.5)
        nd = N("(5.20)", 6.4, -1.25)
        e = Q(r"\nabla\times\mathbf{B}=\mu_0\mathbf{J}+\frac{\mu_0}{4\pi}\nabla\int\frac{\nabla'\cdot\mathbf{J}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", -0.3, -2.45, 30, EC)
        ne = N("(5.21)", 6.4, -2.45)
        f = Q(r"\nabla\times\mathbf{B}=\mu_0\mathbf{J}", -0.3, -3.45, 40, GLD)
        bf = box(f)
        nf = N("(5.22) steady currents", 4.2, -3.45, GREY_B, 22, 4)
        self.nar("For the second equation, take the curl of this expression.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("Use the identity: curl of curl equals gradient of divergence minus the Laplacian.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Then trade the derivative on the field point for one on the source point, and recall the delta function.",
                 FadeIn(c))
        self.nar("The Laplacian term collapses to mu zero times the local current density.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("Integrate the remaining term by parts, which moves the derivative onto J.",
                 [FadeIn(e), FadeIn(ne)])
        self.nar("For steady currents that divergence is zero. So the curl of B equals mu zero J, the analogue of Gauss's law.",
                 [FadeIn(f), Create(bf), FadeIn(nf)],
                 still())

    def sc12_ampere(self):
        h = ttl("5.3  Ampère's law")
        c = P2(-4.0, -0.2)
        rim = Ellipse(width=4.2, height=1.6, color=GLD, stroke_width=5).move_to(c)
        cap = VGroup(*[ArcBetweenPoints(c + P2(2.1 * np.cos(t), 0.8 * np.sin(t)), c + P2(0, 1.6), angle=0.5 if np.cos(t) > 0 else -0.5, color=GREY_B, stroke_width=2) for t in np.linspace(0, TAU, 9, endpoint=False)])
        cur = VGroup(*[vec(c + P2(x, -2.3), c + P2(x, 2.5), RHO, 4, 0.18) for x in (-0.6, 0.5)])
        lab = VGroup(Q("C", c[0] + 2.45, c[1], 30, GLD), Q("S", c[0] - 1.6, c[1] + 1.2, 30, GREY_B), Q("I", c[0] + 0.9, c[1] + 2.3, 30, RHO))
        a = Q(r"\int_S(\nabla\times\mathbf{B})\cdot\mathbf{n}\,da=\mu_0\int_S\mathbf{J}\cdot\mathbf{n}\,da", 2.8, 1.8, 34, WHITE, 7.4)
        na = N("(5.23)", 6.2, 0.9)
        b = Q(r"\oint_C\mathbf{B}\cdot d\mathbf{l}=\mu_0\int_S\mathbf{J}\cdot\mathbf{n}\,da", 2.8, 0.0, 38, EC)
        nb = N("(5.24) Stokes's theorem", 2.8, -0.9, GREY_B, 22, 5)
        d = Q(r"\oint_C\mathbf{B}\cdot d\mathbf{l}=\mu_0I", 2.8, -2.0, 46, GLD)
        bd = box(d)
        nd = N("(5.25) useful when symmetry is high, like Gauss's law", 2.8, -3.2, GREY_B, 22, 7)
        self.nar("The integral form follows by taking any open surface S bounded by a closed curve C.",
                 [FadeIn(h), Create(rim), Create(cap), FadeIn(lab[0]), FadeIn(lab[1])])
        self.nar("Integrate the normal component of the curl equation over the surface.",
                 [Create(cur), FadeIn(lab[2]), FadeIn(a), FadeIn(na)])
        self.nar("Stokes's theorem turns the left side into the circulation of B around the rim.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("The right side is mu zero times the total current passing through the curve.",
                 [FadeIn(d), Create(bd)])
        self.nar("This is Ampère's law. In symmetric cases, such as the straight wire, it gives the field in one line.",
                 still(),
                 FadeIn(nd))

    # ------------------------------------------------------------------ 5.4
    def sc13_potentials(self):
        h = ttl("5.4  The vector potential")
        a = Q(r"\nabla\times\mathbf{B}=\mu_0\mathbf{J},\qquad\nabla\cdot\mathbf{B}=0", 0, 2.2, 40, GLD)
        na = N("(5.26)", 5.4, 2.2)
        s = pill("where J = 0: B = −∇Φ_M, and Laplace's equation", PHI, 9.5, 0.75, 23).move_to(P2(0, 0.9))
        s2 = N("deferred: the boundary conditions differ, and magnetic media are usually involved", 0, 0.1, GREY_B, 21, 12)
        b = Q(r"\mathbf{B}(\mathbf{x})=\nabla\times\mathbf{A}(\mathbf{x})", 0, -0.95, 42, EC)
        nb = N("(5.27) always possible since ∇·B = 0", 4.9, -0.95, GREY_B, 21, 3.8)
        c = Q(r"\mathbf{A}(\mathbf{x})=\frac{\mu_0}{4\pi}\int\frac{\mathbf{J}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'+\nabla\Psi(\mathbf{x})", -0.3, -2.25, 38, EC)
        nc = N("(5.28)", 5.6, -2.25)
        d = Q(r"\mathbf{A}\ \to\ \mathbf{A}+\nabla\Psi", -0.3, -3.4, 36, PHI)
        nd = N("(5.29) gauge transformation", 4.4, -3.4, GREY_B, 22, 4.6)
        self.nar("The problem of magnetostatics is to solve these two equations.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("In a region free of current, B is a gradient of a magnetic scalar potential, and all the electrostatic techniques apply.",
                 FadeIn(s))
        self.nar("We postpone that route until later in the chapter.",
                 FadeIn(s2))
        self.nar("The general method exploits the second equation. A field with zero divergence is the curl of a vector potential.",
                 still(),
                 [FadeIn(b), FadeIn(nb)])
        self.nar("We have in fact already written B as a curl, so we can read off the general form of A.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("The gradient of an arbitrary function may be added without changing B. That is the gauge freedom.",
                 [FadeIn(d), FadeIn(nd)],
                 still())

    def sc14_gauge(self):
        h = ttl("5.4  Choosing the gauge")
        a = Q(r"\nabla\times(\nabla\times\mathbf{A})=\mu_0\mathbf{J}", 0, 2.25, 40)
        b = Q(r"\nabla(\nabla\cdot\mathbf{A})-\nabla^2\mathbf{A}=\mu_0\mathbf{J}", 0, 1.15, 40)
        nb = N("(5.30)", 4.8, 1.15)
        c = Q(r"\nabla\cdot\mathbf{A}=0\quad\Rightarrow\quad\nabla^2\mathbf{A}=-\mu_0\mathbf{J}", 0, -0.15, 42, GLD)
        nc = N("(5.31) Coulomb gauge: each Cartesian component obeys Poisson's equation", 0, -0.95, GREY_B, 22, 12)
        d = Q(r"\mathbf{A}(\mathbf{x})=\frac{\mu_0}{4\pi}\int\frac{\mathbf{J}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", 0, -2.05, 44, EC)
        bd = box(d)
        nd = N("(5.32)", 4.6, -2.05)
        e = N("why Ψ = const: ∇'·J = 0 makes the integral divergence free, so ∇²Ψ = 0 everywhere; no sources at infinity", 0, -3.35, GREY_B, 22, 12.5)
        self.nar("Substitute the curl of A into the first equation.",
                 [FadeIn(h), FadeIn(a)])
        self.nar("Expand the double curl.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("The gauge freedom lets us give the divergence of A any convenient form. Choose it to be zero.",
                 still(),
                 [FadeIn(c), FadeIn(nc)])
        self.nar("Then we know the solution in unbounded space from electrostatics, one component at a time.",
                 [FadeIn(d), Create(bd), FadeIn(nd)])
        self.nar("The extra gradient must be constant here. The integral already has zero divergence, so Psi solves Laplace's equation everywhere.",
                 still(),
                 FadeIn(e))

    # ------------------------------------------------------------------ 5.5
    def _loop3d(self, c, a=1.7):
        ax = VGroup(vec(c, c + P2(0, 2.6), GREY_B, 2.5), vec(c, c + P2(2.7, 0), GREY_B, 2.5), vec(c, c + P2(-1.7, -1.2), GREY_B, 2.5))
        lab = VGroup(Q("z", c[0] + 0.25, c[1] + 2.5, 28, GREY_B), Q("y", c[0] + 2.85, c[1] - 0.25, 28, GREY_B), Q("x", c[0] - 1.9, c[1] - 1.45, 28, GREY_B))
        loop = Ellipse(width=2 * a, height=0.75 * a, color=RHO, stroke_width=5).move_to(c)
        return ax, lab, loop

    def sc15_loop(self):
        h = ttl("5.5  A circular current loop")
        c = P2(-4.0, -0.6)
        ax, lab, loop = self._loop3d(c, 1.6)
        arrh = vec(c + P2(0.2, -0.6), c + P2(0.9, -0.52), RHO, 5, 0.18)
        il = Q(r"I,\ \text{radius }a", -3.6, -2.0, 28, RHO)
        P = c + P2(-1.2, 2.2)
        pv = vec(c, P, EC, 4)
        pl = Q("P(r,\\theta)", P[0] + 0.1, P[1] + 0.4, 28, EC)
        a = Q(r"J_\phi=I\sin\theta'\,\delta(\cos\theta')\,\frac{\delta(r'-a)}{a}", 2.9, 2.0, 36, GLD)
        na = N("(5.33) delta functions confine the current to the ring", 2.9, 1.0, GREY_B, 21, 7)
        b = Q(r"\mathbf{J}=-J_\phi\sin\phi'\,\mathbf{i}+J_\phi\cos\phi'\,\mathbf{j}", 2.9, -0.1, 36, WHITE)
        nb = N("(5.34)", 6.2, -0.9)
        t = N("cylindrical symmetry: put P in the x-z plane, φ = 0", 2.9, -1.65, GREY_B, 21, 7)
        t2 = N("contributions at ±φ' cancel in the x component; only the y component, which is A_φ, survives", 2.9, -2.9, GRNc, 21, 6.8)
        self.nar("As an illustration, take a circular loop of radius a in the x y plane, carrying a current I.",
                 [FadeIn(h), FadeIn(ax), FadeIn(lab), Create(loop), FadeIn(arrh), FadeIn(il)])
        self.nar("We want the field at a point P with spherical coordinates r and theta.",
                 [Create(pv), FadeIn(pl)])
        self.nar("The current density has only an azimuthal component, written with two delta functions.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("Because the direction of the current changes around the ring, resolve it into Cartesian components before integrating.",
                 [FadeIn(b), FadeIn(nb)],
                 still())
        self.nar("The geometry is symmetric about the z axis, so we may place P in the x z plane.",
                 FadeIn(t))
        self.nar("Then the x component cancels in pairs, and only the y component survives, which is the azimuthal component of A.",
                 FadeIn(t2),
                 still())

    def sc16_integral(self):
        h = ttl("5.5  The vector potential of the loop")
        a = Q(r"A_\phi(r,\theta)=\frac{\mu_0I}{4\pi a}\int r'^2dr'\,d\Omega'\,\frac{\sin\theta'\cos\phi'\,\delta(\cos\theta')\,\delta(r'-a)}{|\mathbf{x}-\mathbf{x}'|}", 0, 2.2, 34, WHITE, 12)
        na = N("(5.35)", 6.4, 1.2)
        b = Q(r"|\mathbf{x}-\mathbf{x}'|=\left[r^2+r'^2-2rr'(\cos\theta\cos\theta'+\sin\theta\sin\theta'\cos\phi')\right]^{1/2}", 0, 0.85, 30, GREY_A, 11.5)
        c = Q(r"A_\phi(r,\theta)=\frac{\mu_0Ia}{4\pi}\int_0^{2\pi}\frac{\cos\phi'\,d\phi'}{(a^2+r^2-2ar\sin\theta\cos\phi')^{1/2}}", 0, -0.6, 38, EC)
        nc = N("(5.36)", 5.6, -0.6)
        d = Q(r"A_\phi=\frac{\mu_0}{4\pi}\,\frac{4Ia}{\sqrt{a^2+r^2+2ar\sin\theta}}\left[\frac{(2-k^2)K(k)-2E(k)}{k^2}\right]", 0, -2.1, 34, GLD, 11)
        nd = N("(5.37)", 5.9, -2.1)
        e = Q(r"k^2=\frac{4ar\sin\theta}{a^2+r^2+2ar\sin\theta}\qquad K,E:\ \text{complete elliptic integrals}", 0, -3.35, 30, GREY_A, 11)
        self.nar("Put this current into the integral for the vector potential.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("The distance depends on both the polar and azimuthal angles of the source point.",
                 FadeIn(b))
        self.nar("The delta functions do the integrals over r prime and theta prime, leaving one integral around the ring.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("It can be expressed exactly through the complete elliptic integrals K and E.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("Their argument k is a single combination of the loop radius and the position.",
                 FadeIn(e))

    def sc17_field(self):
        h = ttl("5.5  The field of the loop")
        c = P2(-3.4, -0.4)
        a0 = 1.1
        fn = lambda X, Y: loop_flux(a0, X - c[0], Y - c[1])
        lv = [0.03, 0.08, 0.15, 0.24, 0.36, 0.52]
        lines = contours(fn, lv, (-6.8, -0.1), (-3.4, 2.6), col=BC, w=2.5, n=180)
        axis = Line(c + P2(0, -3.0), c + P2(0, 3.0), color=BC, stroke_width=2.5)
        w1 = VGroup(Circle(radius=0.16, color=RHO, stroke_width=4).move_to(c + P2(a0, 0)).set_fill(BG, 1), Cross(stroke_color=RHO, stroke_width=3).scale(0.08).move_to(c + P2(a0, 0)))
        w2 = VGroup(Circle(radius=0.16, color=RHO, stroke_width=4).move_to(c + P2(-a0, 0)).set_fill(BG, 1), Dot(c + P2(-a0, 0), radius=0.05, color=RHO))
        up = vec(c + P2(0, -0.45), c + P2(0, 0.45), BC, 5, 0.18)
        a = Q(r"B_r=\frac{1}{r\sin\theta}\frac{\partial}{\partial\theta}(\sin\theta\,A_\phi)", 3.4, 1.9, 36, EC)
        b = Q(r"B_\theta=-\frac1r\frac{\partial}{\partial r}(rA_\phi)", 3.4, 0.5, 36, EC)
        d = Q(r"B_\phi=0", 3.4, -0.7, 36, EC)
        n = N("(5.38)", 6.3, 0.5)
        t = N("in elliptic integrals: useful for computing, not very illuminating", 3.4, -1.9, GREY_B, 22, 6.5)
        t2 = N("left: field lines computed from (5.36), in a plane through the axis", 3.4, -3.0, GRNc, 22, 6.5)
        self.nar("The components of B follow from the curl in spherical coordinates.",
                 [FadeIn(h), FadeIn(a)],
                 )
        self.nar("There is a radial and a polar component, and no azimuthal one.",
                 [FadeIn(b), FadeIn(d), FadeIn(n)])
        self.nar("They too involve elliptic integrals, which is good for numerics but hides the structure.",
                 FadeIn(t))
        self.nar("Here is the exact field, computed from the integral. Current comes out of the screen on the left and goes in on the right.",
                 [FadeIn(w1), FadeIn(w2), FadeIn(t2)],
                 [cont(Create(lines), 4.5), Create(axis), FadeIn(up)])

    def sc18_approx(self):
        h = ttl("5.5  An approximate form, and the far field")
        a = Q(r"A_\phi=\frac{\mu_0Ia^2r\sin\theta}{4(a^2+r^2)^{3/2}}\left[1+\frac{15a^2r^2\sin^2\theta}{8(a^2+r^2)^2}+\cdots\right]", -0.4, 2.25, 34, EC)
        na = N("(5.39)", 6.1, 2.25)
        t = N("valid for r much less than a, much more than a, or small θ", 0, 1.3, GREY_B, 22, 10)
        br = Q(r"B_r=\frac{\mu_0Ia^2\cos\theta}{2(a^2+r^2)^{3/2}}\left[1+\frac{15a^2r^2\sin^2\theta}{4(a^2+r^2)^2}+\cdots\right]", -0.4, 0.3, 32, WHITE)
        bt = Q(r"B_\theta=-\frac{\mu_0Ia^2\sin\theta}{4(a^2+r^2)^{5/2}}\left[2a^2-r^2+\frac{15a^2r^2\sin^2\theta\,(4a^2-3r^2)}{8(a^2+r^2)^2}+\cdots\right]", -0.4, -0.9, 30, WHITE, 11)
        nb = N("(5.40)", 6.1, -0.3)
        f = Q(r"r\gg a:\quad B_r=\frac{\mu_0}{2\pi}(I\pi a^2)\frac{\cos\theta}{r^3},\quad B_\theta=\frac{\mu_0}{4\pi}(I\pi a^2)\frac{\sin\theta}{r^3}", -0.4, -2.3, 34, GLD, 11)
        nf = N("(5.41)", 6.1, -2.3)
        m = Q(r"m=\pi Ia^2", -3.2, -3.4, 42, BC)
        bm = box(m)
        nm = N("(5.42) current times area", 0.6, -3.4, GREY_B, 22, 4)
        self.nar("For a far point, a point near the centre, or a point near the axis, we can expand the integral instead.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)],
                 )
        self.nar("The leading term is simple, and corrections come in powers of a small ratio.",
                 FadeIn(t))
        self.nar("To the same order, differentiation gives both field components.",
                 [FadeIn(br), FadeIn(bt), FadeIn(nb)])
        self.nar("Far from the loop, they fall off as one over r cubed, with these angular factors.",
                 [FadeIn(f), FadeIn(nf)])
        self.nar("Compare with the electric dipole field of chapter four. The angular pattern is exactly that of a dipole.",
                 still(),
                 still())
        self.nar("So we define the magnetic dipole moment of the loop as its current times its area.",
                 [FadeIn(m), Create(bm), FadeIn(nm)])
        self.nar("The next lecture shows this is a general result for any localized current.",
                 still())

    def sc19_harmonics(self):
        h = ttl("5.5  The same problem with spherical harmonics")
        a = Q(r"A_\phi=\frac{\mu_0I}{a}\,\text{Re}\sum_{l,m}\frac{Y_{lm}(\theta,0)}{2l+1}\int r'^2dr'\,d\Omega'\,\delta(\cos\theta')\,\delta(r'-a)\,e^{i\phi'}\,\frac{r_<^l}{r_>^{l+1}}\,Y^*_{lm}(\theta',\phi')", 0, 2.25, 30, WHITE, 12.6)
        na = N("(5.43) from (5.35) and the expansion (3.70)", 0, 1.3, GREY_B, 22, 10)
        b = Q(r"e^{i\phi'}\ \Rightarrow\ \text{only }m=+1:\quad A_\phi=2\pi\mu_0Ia\sum_{l=1}^{\infty}\frac{Y_{l1}(\theta,0)}{2l+1}\,\frac{r_<^l}{r_>^{l+1}}\left[Y_{l1}\!\left(\tfrac{\pi}{2},0\right)\right]", 0, 0.1, 32, EC, 12.4)
        nb = N("(5.44) r<, r> are the smaller and larger of a and r", 0, -0.9, GREY_B, 22, 10)
        c = Q(r"\left[\ \cdots\ \right]=\sqrt{\frac{2l+1}{4\pi l(l+1)}}\,P_l^1(0)", 0, -1.9, 34, GLD)
        d = Q(r"=\begin{cases}0 & l\ \text{even}\\ \sqrt{\dfrac{2l+1}{4\pi l(l+1)}}\left[\dfrac{(-1)^{n+1}\,\Gamma(n+\frac32)}{\Gamma(n+1)\,\Gamma(\frac32)}\right] & l=2n+1\end{cases}", 0, -3.1, 30, GLD)
        nd = N("(5.45)", 5.8, -3.1)
        self.nar("There is a second route, which shows the similarities and differences with electrostatics. Return to the integral and expand the inverse distance.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)],
                 still())
        self.nar("The factor e to the i phi prime means that only m equal to one survives the azimuthal integral.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("The bracket is just a number for each l, the associated Legendre function at the equator.",
                 FadeIn(c))
        self.nar("It vanishes for even l. For odd l it has this closed form in gamma functions.",
                 [FadeIn(d), FadeIn(nd)],
                 still())

    def sc20_series(self):
        h = ttl("5.5  The series solution")
        a = Q(r"A_\phi=-\frac{\mu_0Ia}{4}\sum_{n=0}^{\infty}\frac{(-1)^n(2n-1)!!}{2^n(n+1)!}\,\frac{r_<^{2n+1}}{r_>^{2n+2}}\,P^1_{2n+1}(\cos\theta)", 0, 2.2, 34, EC)
        na = N("(5.46), with the n = 0 coefficient equal to one", 0, 1.15, GREY_B, 22, 10)
        b = Q(r"\frac{d}{dx}\left[\sqrt{1-x^2}\,P^1_l(x)\right]=l(l+1)\,P_l(x)", 0, 0.2, 32, GREY_A)
        nb = N("(5.47)", 5.0, 0.2)
        c = Q(r"B_r=\frac{\mu_0Ia}{2r}\sum_{n=0}^{\infty}\frac{(-1)^n(2n+1)!!}{2^n\,n!}\,\frac{r_<^{2n+1}}{r_>^{2n+2}}\,P_{2n+1}(\cos\theta)", 0, -1.0, 34, GLD)
        nc = N("(5.48)", 5.9, -1.0)
        d = Q(r"B_\theta=-\frac{\mu_0Ia^2}{4}\sum_{n=0}^{\infty}\frac{(-1)^n(2n+1)!!}{2^n(n+1)!}\left\{\begin{array}{ll}-\left(\dfrac{2n+2}{2n+1}\right)\dfrac{1}{a^3}\left(\dfrac{r}{a}\right)^{2n}&r<a\\[3mm]\dfrac{1}{r^3}\left(\dfrac{a}{r}\right)^{2n}&r>a\end{array}\right\}P^1_{2n+1}(\cos\theta)", 0, -2.75, 30, GLD, 12)
        nd = N("(5.49)", 6.4, -1.9)
        self.nar("Inserting those numbers gives the vector potential as a series in odd associated Legendre functions.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("For the radial field we need one derivative identity, which turns them back into ordinary Legendre polynomials.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("The radial component then follows term by term.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("The polar component has one form inside the radius a, and another outside it.",
                 [FadeIn(d), FadeIn(nd)])

    def sc21_limits(self):
        h = ttl("5.5  Limits and remarks")
        a = Q(r"r\gg a:\ n=0,\ P^1_1=-\sin\theta\ \Rightarrow\ \text{(5.41)}", 0, 2.25, 36, GLD)
        b = Q(r"r\ll a:\ n=0\ \Rightarrow\ \mathbf{B}=\frac{\mu_0I}{2a}\,\hat{\mathbf z}", 0, 1.0, 38, EC)
        ax = Axes(x_range=[0, 3, 1], y_range=[0, 1.1, 0.5], x_length=7.0, y_length=2.7, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 2}).move_to(P2(-2.2, -1.6))
        ex = ax.plot(lambda z: (1 + z * z) ** -1.5, x_range=[0, 3], color=BC, stroke_width=5)
        fa = ax.plot(lambda z: z ** -3, x_range=[1.0, 3], color=GLD, stroke_width=3)
        lx = N("on-axis field, in units of μ₀I/2a, against z/a", -2.2, -3.45, GREY_B, 21, 8)
        le = N("exact", -4.9, -0.2, BC, 22, 1.5)
        lf = N("dipole term", -1.9, -0.45, GLD, 22, 2.5)
        t = N("associated Legendre functions appear because J and A are vectors, unlike the scalar electrostatic case", 4.3, -0.9, GREY_B, 22, 4.6)
        t2 = N("cylindrical expansions also work: left to the problems", 4.3, -2.6, GREY_B, 21, 4.6)
        self.nar("For large r only the first term matters, and it reproduces the far dipole field.",
                 [FadeIn(h), FadeIn(a)])
        self.nar("Near the centre the first term is again the leading one. It is a uniform field along z, mu zero I over two a.",
                 FadeIn(b),
                 still())
        self.nar("On the axis, the exact field starts at that value and merges into the dipole law far away.",
                 [Create(ax), FadeIn(lx), Create(ex), FadeIn(le)],
                 [Create(fa), FadeIn(lf)])
        self.nar("Notice a characteristic difference from electrostatics. Associated Legendre functions appear, because current and potential are vectors.",
                 still(),
                 FadeIn(t))
        self.nar("One could also expand in cylindrical waves, which Jackson leaves as an exercise.",
                 FadeIn(t2))

    # ------------------------------------------------------------------ 5.8
    def sc22_M(self):
        h = ttl("5.8  Magnetic fields in matter")
        note = N("sections 5.6 and 5.7 (magnetic moments) form the next lecture; one result is borrowed here", 0, 2.6, GLD, 21, 12.5)
        rng = np.random.RandomState(5)
        loops = VGroup()
        for i in range(6):
            for j in range(4):
                c = P2(-6.2 + 0.75 * i, -1.6 + 0.8 * j)
                t = rng.uniform(0, TAU)
                loops.add(VGroup(Ellipse(width=0.2, height=0.5, color=RHO, stroke_width=3).rotate(t).move_to(c), vec(c - 0.3 * P2(np.cos(t), np.sin(t)), c + 0.3 * P2(np.cos(t), np.sin(t)), BC, 4, 0.12)))
        a = Q(r"\nabla\cdot\mathbf{B}=0", 3.0, 1.5, 46, BC)
        na = N("(5.75) survives averaging", 3.0, 0.65, GREY_B, 22, 6)
        b = Q(r"\mathbf{M}(\mathbf{x})=\sum_iN_i\,\langle\mathbf{m}_i\rangle", 3.0, -0.5, 42, GLD)
        bb = box(b)
        nb = N("(5.76) magnetization: magnetic moment per unit volume", 3.0, -1.6, GREY_B, 22, 7)
        d = Q(r"\text{next lecture:}\quad\mathbf{A}_{\text{dipole}}=\frac{\mu_0}{4\pi}\,\frac{\mathbf{m}\times\mathbf{x}}{|\mathbf{x}|^3}\quad(5.55)", 2.9, -2.9, 30, PHI, 7.6)
        self.nar("In matter, atomic electrons form tiny currents, and particles also carry intrinsic magnetic moments.",
                 [FadeIn(h), FadeIn(loops)],
                 FadeIn(note))
        self.nar("These vary wildly on the atomic scale, so only averages over macroscopic volumes are useful.",
                 still())
        self.nar("Averaging the equation div B equals zero gives the same equation, so a vector potential still exists.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("The molecular moments give a macroscopic magnetization M, the average moment per unit volume.",
                 [FadeIn(b), Create(bb), FadeIn(nb)])
        self.nar("We need the potential of a magnetic dipole. It is derived in the next lecture, so for now accept it.",
                 FadeIn(d),
                 still())

    def sc23_JM(self):
        h = ttl("5.8  The magnetization current")
        a = Q(r"\Delta\mathbf{A}(\mathbf{x})=\frac{\mu_0}{4\pi}\left[\frac{\mathbf{J}(\mathbf{x}')\,\Delta V}{|\mathbf{x}-\mathbf{x}'|}+\frac{\mathbf{M}(\mathbf{x}')\times(\mathbf{x}-\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|^3}\,\Delta V\right]", 0, 2.25, 34, WHITE, 11.5)
        b = Q(r"\mathbf{A}(\mathbf{x})=\frac{\mu_0}{4\pi}\int\left[\frac{\mathbf{J}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}+\frac{\mathbf{M}(\mathbf{x}')\times(\mathbf{x}-\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|^3}\right]d^3x'", 0, 0.9, 34, WHITE, 11.5)
        nb = N("(5.77)", 6.4, 0.9)
        c = Q(r"\int\frac{\mathbf{M}(\mathbf{x}')\times(\mathbf{x}-\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|^3}\,d^3x'=\int\mathbf{M}(\mathbf{x}')\times\nabla'\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)d^3x'", 0, -0.45, 32, GREY_A, 11.5)
        d = Q(r"\mathbf{A}(\mathbf{x})=\frac{\mu_0}{4\pi}\int\frac{\mathbf{J}(\mathbf{x}')+\nabla'\times\mathbf{M}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", -0.4, -1.85, 38, EC)
        nd = N("(5.78) surface term vanishes for localized M", 4.9, -1.85, GREY_B, 21, 4)
        e = Q(r"\mathbf{J}_M=\nabla\times\mathbf{M}", -0.4, -3.25, 46, GLD)
        be = box(e)
        ne = N("(5.79) effective current density", 4.4, -3.25, GREY_B, 22, 4.6)
        self.nar("Suppose there is also a current J of free charge. A small volume then contributes a current term and a dipole term.",
                 [FadeIn(h), FadeIn(a)],
                 still())
        self.nar("Summing over all volumes gives the potential as an integral over space. This mirrors the polarization case.",
                 [FadeIn(b), FadeIn(nb)],
                 still())
        self.nar("Write the dipole kernel as a gradient with respect to the source point.",
                 FadeIn(c))
        self.nar("Integrate by parts, moving the derivative onto M, and drop the surface term.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("So magnetization acts like an extra current density, the curl of M.",
                 [FadeIn(e), Create(be), FadeIn(ne)])

    def sc24_H(self):
        h = ttl("5.8  The magnetic field H")
        body = Rectangle(width=4.0, height=3.4, color=GREY_B, stroke_width=2).set_fill(GREY_D, 0.35).move_to(P2(-4.3, -0.2))
        cells = VGroup()
        for i in range(4):
            for j in range(3):
                c = P2(-5.8 + 1.0 * i, -1.3 + 1.1 * j)
                cells.add(VGroup(Circle(radius=0.34, color=RHO, stroke_width=3).move_to(c), vec(c + P2(-0.05, 0.34), c + P2(0.08, 0.34), RHO, 3, 0.14)))
        rim = VGroup(Rectangle(width=4.0, height=3.4, color=RHO, stroke_width=6).move_to(P2(-4.3, -0.2)), vec(P2(-4.6, 1.5), P2(-4.0, 1.5), RHO, 6, 0.22))
        t = N("uniform M: inner currents cancel, a surface current remains", -4.3, -2.6, GREY_B, 21, 5.6)
        a = Q(r"\nabla\times\mathbf{B}=\mu_0\,[\mathbf{J}+\nabla\times\mathbf{M}]", 2.7, 2.1, 40, EC)
        na = N("(5.80)", 6.2, 2.1)
        b = Q(r"\mathbf{H}=\frac{1}{\mu_0}\mathbf{B}-\mathbf{M}", 2.7, 0.8, 44, GLD)
        nb = N("(5.81)", 6.2, 0.8)
        c = Q(r"\nabla\times\mathbf{H}=\mathbf{J},\qquad\nabla\cdot\mathbf{B}=0", 2.7, -0.6, 40, WHITE, 7.4)
        bc = box(c)
        nc = N("(5.82)", 6.3, -1.3)
        d = Q(r"\text{compare:}\quad\nabla\cdot\mathbf{D}=\rho,\qquad\nabla\times\mathbf{E}=0", 2.7, -2.1, 32, GREY_A, 7.4)
        nd = N("(5.83)", 6.3, -2.1)
        e = N("E and B are fundamental; D and H are bookkeeping for atomic charges and currents", 2.7, -3.3, GRNc, 22, 7.4)
        self.nar("The macroscopic curl equation now has both the free current and the magnetization current.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("A picture helps. Line up little current loops, and neighbouring currents cancel inside the material.",
                 [FadeIn(body), FadeIn(cells)],
                 still())
        self.nar("What survives for uniform magnetization is a current around the surface.",
                 [FadeOut(cells), Create(rim), FadeIn(t)])
        self.nar("Combine the curl of M with B to define the magnetic field H.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Then the macroscopic equations involve only the free current.",
                 [FadeIn(c), Create(bc), FadeIn(nc)])
        self.nar("This is completely analogous to introducing D in electrostatics.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("The fundamental fields are still E and B. D and H are conveniences that account for atomic sources on average.",
                 still(),
                 FadeIn(e))

    def sc25_constitutive(self):
        h = ttl("5.8  Relating B and H")
        a = Q(r"\mathbf{B}=\mu\,\mathbf{H}", -3.6, 2.0, 48, GLD)
        na = N("(5.84) isotropic dia- and paramagnetic media", -3.6, 1.1, GREY_B, 22, 6.4)
        t = N("μ/μ₀ − 1 is a few parts in 100,000: paramagnetic μ > μ₀, diamagnetic μ < μ₀", -3.6, 0.0, GREY_B, 22, 6.2)
        b = Q(r"\mathbf{B}=\mathbf{F}(\mathbf{H})", -3.6, -1.3, 46, EC)
        nb = N("(5.85) ferromagnets: nonlinear, depends on history", -3.6, -2.2, GREY_B, 22, 6.4)
        c = N("incremental permeability dB/dH: up to 10⁶ μ₀; initial values 10 to 10⁴ μ₀", -3.6, -3.25, GRNc, 21, 6.4)
        o = P2(3.6, -0.4)
        ax = VGroup(vec(o + P2(-3.0, 0), o + P2(3.0, 0), GREY_B, 2.5), vec(o + P2(0, -2.6), o + P2(0, 2.7), GREY_B, 2.5))
        al = VGroup(Q("H", o[0] + 3.1, o[1] - 0.35, 30), Q("B", o[0] - 0.35, o[1] + 2.6, 30))
        up = ParametricFunction(lambda x: o + P2(x, 2.0 * np.tanh(1.5 * (x - 0.8))), t_range=[-2.5, 2.5, 0.05], color=GLD, stroke_width=4)
        dn = ParametricFunction(lambda x: o + P2(x, 2.0 * np.tanh(1.5 * (x + 0.8))), t_range=[-2.5, 2.5, 0.05], color=REDc, stroke_width=4)
        hl = N("hysteresis loop (schematic)", 3.6, -3.45, GREY_B, 22, 5)
        self.nar("To close the equations we need a relation between B and H.",
                 [FadeIn(h)])
        self.nar("For ordinary isotropic materials it is linear, with a constant called the magnetic permeability.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("It differs from the vacuum value only very slightly, upward for paramagnets and downward for diamagnets.",
                 FadeIn(t))
        self.nar("For ferromagnets the relation is a nonlinear function.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("B is not even single valued in H. It traces a hysteresis loop that depends on how the sample was prepared.",
                 [FadeIn(ax), FadeIn(al), Create(up)],
                 [Create(dn), FadeIn(hl)])
        self.nar("Its slope defines an incremental permeability, which can be enormous.",
                 FadeIn(c))

    def sc26_bc(self):
        h = ttl("5.8  Boundary conditions")
        y0 = 1.6
        line = Line(P2(-6.5, y0), P2(-0.5, y0), color=WHITE, stroke_width=4)
        up = Rectangle(width=6.0, height=1.1, stroke_width=0).set_fill(EC, 0.1).move_to(P2(-3.5, y0 + 0.55))
        dn = Rectangle(width=6.0, height=1.1, stroke_width=0).set_fill(GLD, 0.16).move_to(P2(-3.5, y0 - 0.55))
        n = vec(P2(-3.5, y0), P2(-3.5, y0 + 0.95), WHITE, 5)
        lab = VGroup(Q(r"\mathbf{n}", -3.1, y0 + 0.8, 28), N("2", -6.1, y0 + 0.6, EC, 24, 1), N("1", -6.1, y0 - 0.6, GLD, 24, 1))
        a = Q(r"(\mathbf{B}_2-\mathbf{B}_1)\cdot\mathbf{n}=0", 3.2, 2.2, 40, BC)
        na = N("(5.86)", 6.3, 2.2)
        b = Q(r"\mathbf{n}\times(\mathbf{H}_2-\mathbf{H}_1)=\mathbf{K}", 3.2, 1.0, 40, GLD)
        nb = N("(5.87)", 6.3, 1.0)
        kk = N("K: idealized surface current density", -3.5, 0.1, GREY_B, 21, 6)
        c = Q(r"\mathbf{B}_2\cdot\mathbf{n}=\mathbf{B}_1\cdot\mathbf{n},\qquad\mathbf{B}_2\times\mathbf{n}=\frac{\mu_2}{\mu_1}\mathbf{B}_1\times\mathbf{n}", 0, -1.2, 36, EC)
        nc = N("(5.88) linear media, K = 0", 5.0, -1.2, GREY_B, 22, 3.4)
        d = Q(r"\mathbf{H}_2\cdot\mathbf{n}=\frac{\mu_1}{\mu_2}\mathbf{H}_1\cdot\mathbf{n},\qquad\mathbf{H}_2\times\mathbf{n}=\mathbf{H}_1\times\mathbf{n}", 0, -2.8, 36, PHI)
        nd = N("(5.89) the same, in terms of H", 5.0, -2.8, GREY_B, 22, 3.4)
        self.nar("At an interface between two media, Gauss's and Stokes's theorems give the conditions. The normal n points from region one into two.",
                 [FadeIn(h), FadeIn(up), FadeIn(dn), Create(line)],
                 [Create(n), FadeIn(lab)])
        self.nar("The normal component of B is continuous.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("The tangential component of H jumps by the surface current density K.",
                 [FadeIn(b), FadeIn(nb), FadeIn(kk)])
        self.nar("For linear media with no surface current, everything can be written using B alone.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("Or using H alone.",
                 [FadeIn(d), FadeIn(nd)])

    def sc27_highmu(self):
        h = ttl("5.8  Very high permeability")
        xi = -3.2
        m1 = Rectangle(width=2.8, height=4.6, stroke_width=0).set_fill(GREY_D, 0.8).move_to(P2(xi - 1.4, -0.4))
        m2 = Rectangle(width=3.4, height=4.6, stroke_width=0).set_fill(GREY_E, 0.35).move_to(P2(xi + 1.7, -0.4))
        lab = VGroup(N("μ₁ much larger than μ₂", -4.8, 2.3, GLD, 24, 5), N("μ₂", -1.4, 2.3, WHITE, 24, 1.5))
        t = ValueTracker(1.0)
        o1 = P2(xi - 1.3, 0.4)
        o2 = P2(xi + 0.25, 0.4)
        h1 = vec(o1, o1 + P2(0.35, -0.8), EC, 5)
        h1l = Q(r"\mathbf{H}_1", -4.5, -0.8, 30, EC)
        h2 = always_redraw(lambda: vec(o2, o2 + P2(0.35 * t.get_value(), -0.8), GLD, 5))
        h2l = Q(r"\mathbf{H}_2", -1.3, -0.8, 30, GLD)
        a = Q(r"\frac{\mu_1}{\mu_2}\to\infty:\quad\mathbf{H}_2\ \perp\ \text{surface}", 3.6, 1.6, 40, GLD)
        b = N("unless H₁ is exactly parallel to the interface", 3.6, 0.6, GREY_B, 22, 6)
        c = N("same condition as E at a conductor: surfaces of high-μ material are nearly equipotentials", 3.6, -0.8, WHITE, 23, 6.2)
        d = N("magnet design: shape the pole faces as the wanted equipotentials (section 5.14)", 3.6, -2.4, GRNc, 23, 6.2)
        self.nar("Ferromagnets make boundary value problems harder, but very large permeability allows a useful simplification.",
                 [FadeIn(h), FadeIn(m1), FadeIn(m2), FadeIn(lab)])
        self.nar("The normal component of H just outside is mu one over mu two times the one inside, while the tangential one is unchanged.",
                 [Create(h1), FadeIn(h1l), FadeIn(h2), FadeIn(h2l)],
                 cont(t.animate.set_value(8.0), 3.0))
        self.nar("In the limit, H outside leaves the surface at right angles, whatever its direction inside.",
                 [FadeIn(a), FadeIn(b)])
        self.nar("That is the boundary condition on the electric field at a conductor, so electrostatic potential theory can be borrowed.",
                 FadeIn(c))
        self.nar("This analogy is used in designing magnets, where the pole faces are shaped as equipotential surfaces.",
                 FadeIn(d))

    # ------------------------------------------------------------------ 5.9
    def sc28_methodA(self):
        h = ttl("5.9  Method A: the vector potential")
        a = Q(r"\nabla\cdot\mathbf{B}=0,\qquad\nabla\times\mathbf{H}=\mathbf{J}", 0, 2.2, 40, GLD)
        na = N("(5.90) plus a relation between B and H", 0, 1.35, GREY_B, 22, 10)
        b = Q(r"\mathbf{B}=\nabla\times\mathbf{A}\quad\Rightarrow\quad\nabla\times\mathbf{H}[\nabla\times\mathbf{A}]=\mathbf{J}", 0, 0.4, 36, WHITE)
        c = Q(r"\text{linear:}\quad\nabla\times\left(\frac1\mu\nabla\times\mathbf{A}\right)=\mathbf{J}", 0, -0.8, 38, EC)
        nc = N("(5.91)", 5.0, -0.8)
        d = Q(r"\mu\ \text{constant:}\quad\nabla(\nabla\cdot\mathbf{A})-\nabla^2\mathbf{A}=\mu\mathbf{J}", 0, -2.05, 38, EC)
        nd = N("(5.92)", 5.0, -2.05)
        e = N("Coulomb gauge: (5.31) with current (μ/μ₀)J, like ε₀ρ/ε in a uniform dielectric; match regions with (5.88) or (5.89)", 0, -3.3, GRNc, 22, 12.5)
        self.nar("Next we survey the techniques for magnetostatic boundary value problems, starting from these two equations.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("The first method works generally. Introduce a vector potential, and use the constitutive relation to express H.",
                 still(),
                 FadeIn(b))
        self.nar("In general this is a very complicated equation. For linear media it becomes this one.",
                 still(),
                 [FadeIn(c), FadeIn(nc)])
        self.nar("Where the permeability is constant, it can be expanded as before.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("In the Coulomb gauge it is Poisson's equation again, with a rescaled current, and solutions are matched across boundaries.",
                 FadeIn(e))

    def sc29_methodB(self):
        h = ttl("5.9  Method B: no currents, a scalar potential")
        a = Q(r"\mathbf{J}=0\ \Rightarrow\ \nabla\times\mathbf{H}=0\ \Rightarrow\ \mathbf{H}=-\nabla\Phi_M", 0, 2.2, 40, GLD)
        na = N("(5.93)", 5.4, 2.2)
        b = Q(r"\nabla\cdot\mathbf{B}[-\nabla\Phi_M]=0", 0, 0.95, 38, WHITE)
        c = Q(r"\text{linear:}\quad\nabla\cdot(\mu\,\nabla\Phi_M)=0", 0, -0.3, 40, EC)
        nc = N("(5.94)", 4.6, -0.3)
        d = Q(r"\mu\ \text{piecewise constant:}\quad\nabla^2\Phi_M=0\ \ \text{in each region}", 0, -1.55, 36, EC)
        e = N("or B = −∇Ψ_M with ∇²Ψ_M = 0, then match with (5.88)", 0, -2.5, GREY_B, 23, 12)
        f = N("for a current loop Φ_M is proportional to the solid angle the loop subtends: it is multiple valued", 0, -3.4, GRNc, 22, 12.5)
        self.nar("If the current vanishes in some region, H has zero curl there, so it is the gradient of a magnetic scalar potential.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("With a known constitutive relation, the divergence equation determines that potential.",
                 FadeIn(b))
        self.nar("For linear media it takes this form.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("If the permeability is piecewise constant, we are back to Laplace's equation, matched at the boundaries.",
                 FadeIn(d))
        self.nar("One may equally use a potential for B itself in that case.",
                 FadeIn(e))
        self.nar("Scalar potentials also work outside closed current loops, but then they are not single valued.",
                 FadeIn(f))

    def sc30_hard(self):
        h = ttl("5.9  Method C(a): hard ferromagnets, scalar potential")
        a = N("M(x) fixed and given, J = 0", 0, 2.55, GLD, 25, 10)
        b = Q(r"\nabla\cdot\mathbf{B}=\mu_0\nabla\cdot(\mathbf{H}+\mathbf{M})=0", 0, 1.8, 36, WHITE)
        c = Q(r"\nabla^2\Phi_M=-\rho_M,\qquad\rho_M=-\nabla\cdot\mathbf{M}", 0, 0.65, 40, EC)
        nc = N("(5.95), (5.96) effective magnetic charge", 0, -0.15, GREY_B, 22, 10)
        d = Q(r"\Phi_M(\mathbf{x})=-\frac{1}{4\pi}\int\frac{\nabla'\cdot\mathbf{M}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", -3.3, -1.3, 32, WHITE, 6.4)
        nd = N("(5.97)", -3.3, -2.2)
        e = Q(r"\Phi_M(\mathbf{x})=-\frac{1}{4\pi}\,\nabla\cdot\int\frac{\mathbf{M}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", 3.3, -1.3, 32, GLD, 6.4)
        ne = N("(5.98), by parts and ∇' = −∇", 3.3, -2.2, GREY_B, 21, 6)
        f = Q(r"r\ \text{large:}\quad\Phi_M\simeq\frac{\mathbf{m}\cdot\mathbf{x}}{4\pi r^3},\qquad\mathbf{m}=\int\mathbf{M}\,d^3x", 0, -3.2, 34, PHI)
        self.nar("The third situation is a hard ferromagnet, whose magnetization barely changes in moderate fields. Treat M as given.",
                 [FadeIn(h), FadeIn(a)],
                 still())
        self.nar("With no currents, the divergence equation involves H and M.",
                 FadeIn(b))
        self.nar("It becomes a magnetostatic Poisson equation, with an effective magnetic charge density, minus the divergence of M.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("Without boundaries the solution is the familiar integral.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("For localized magnetization, integrate by parts to get a form that needs no derivative of M.",
                 [FadeIn(e), FadeIn(ne)])
        self.nar("Far away, this is the potential of a dipole whose moment is the total magnetization.",
                 FadeIn(f))

    def sc31_surface(self):
        h = ttl("5.9  Magnetization that stops at a surface")
        body = blob(P2(-4.3, 0.1), 1.5, 1.25, GREY_B, 0.3)
        ms = VGroup(*[vec(P2(x - 0.3, y), P2(x + 0.3, y), WHITE, 4, 0.14) for x in (-5.0, -3.8) for y in (-0.5, 0.2, 0.9)])
        sg = VGroup(*[chg(P2(-2.75 - 0.1 * abs(y), y), 1, 0.12) for y in (-0.5, 0.15, 0.8)], *[chg(P2(-5.8 + 0.1 * abs(y), y), -1, 0.12) for y in (-0.5, 0.15, 0.8)])
        a = Q(r"\sigma_M=\mathbf{n}\cdot\mathbf{M}", 2.9, 2.1, 46, GLD)
        ba = box(a)
        na = N("(5.99) n outward; from a Gaussian pillbox", 2.9, 1.1, GREY_B, 22, 7)
        b = Q(r"\Phi_M=-\frac{1}{4\pi}\int_V\frac{\nabla'\cdot\mathbf{M}}{|\mathbf{x}-\mathbf{x}'|}d^3x'+\frac{1}{4\pi}\oint_S\frac{\mathbf{n}'\cdot\mathbf{M}\,da'}{|\mathbf{x}-\mathbf{x}'|}", 2.7, -0.3, 34, EC, 7.8)
        nb = N("(5.100)   uniform M: only the surface term", 2.9, -1.5, GREY_B, 22, 7)
        w = N("(5.98) already covers the discontinuity: never add the σ_M surface integral to it", 0, -3.0, REDc, 24, 12)
        self.nar("Real magnetizations vary smoothly, but it is often convenient to let M drop to zero abruptly at the surface.",
                 [FadeIn(h), FadeIn(body), FadeIn(ms)],
                 still())
        self.nar("A pillbox across the surface then shows an effective magnetic surface charge, the normal component of M.",
                 [FadeIn(sg), FadeIn(a), Create(ba), FadeIn(na)])
        self.nar("The potential has a volume integral and a surface integral.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("For uniform magnetization, only the surface charge contributes.",
                 still())
        self.nar("One warning. The other form, with the divergence outside the integral, already includes the jump, so never add this surface term to it.",
                 still(),
                 FadeIn(w))

    def sc32_hardA(self):
        h = ttl("5.9  Method C(b): vector potential")
        a = Q(r"\nabla\times\mathbf{H}=\nabla\times\left(\frac{\mathbf{B}}{\mu_0}-\mathbf{M}\right)=0", 0, 2.2, 38, WHITE)
        b = Q(r"\nabla^2\mathbf{A}=-\mu_0\mathbf{J}_M", 0, 0.95, 42, EC)
        nb = N("(5.101) Coulomb gauge", 4.4, 0.95, GREY_B, 22, 4)
        c = Q(r"\mathbf{A}=\frac{\mu_0}{4\pi}\int\frac{\nabla'\times\mathbf{M}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", 0, -0.45, 38, EC)
        nc = N("(5.102), as in (5.78)", 4.8, -0.45, GREY_B, 22, 3.6)
        d = Q(r"\mathbf{A}=\frac{\mu_0}{4\pi}\int_V\frac{\nabla'\times\mathbf{M}}{|\mathbf{x}-\mathbf{x}'|}d^3x'+\frac{\mu_0}{4\pi}\oint_S\frac{\mathbf{M}\times\mathbf{n}'}{|\mathbf{x}-\mathbf{x}'|}da'", 0, -2.0, 38, GLD, 11.5)
        nd = N("(5.103) M falls to zero at S", 0, -2.9, GREY_B, 22, 10)
        e = N("M × n is an effective surface current; it also follows from the H condition (5.87) rewritten with B and M", 0, -3.55, GRNc, 21, 13)
        self.nar("Alternatively, satisfy the divergence equation with a vector potential. Then the curl equation for H gives this.",
                 [FadeIn(h)],
                 FadeIn(a))
        self.nar("In the Coulomb gauge it is Poisson's equation with the magnetization current as source.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Without boundaries, the solution is the integral we already met.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("For magnetization that stops at a surface, add a surface integral of M cross n.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("It is an effective surface current. For uniform M it is the only source.",
                 FadeIn(e),
                 still())

    # ------------------------------------------------------------------ 5.10
    def sc33_sphere(self):
        h = ttl("5.10  The uniformly magnetized sphere")
        c = P2(-4.4, 0.2)
        a0 = 1.4
        sph = Circle(radius=a0, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.45).move_to(c)
        ms = VGroup(*[vec(c + P2(-np.sqrt(a0 ** 2 - y * y) * 0.75, y), c + P2(np.sqrt(a0 ** 2 - y * y) * 0.75, y), WHITE, 4, 0.14) for y in (-0.8, -0.27, 0.27, 0.8)])
        ml = Q(r"\mathbf{M}=M_0\,\boldsymbol\epsilon_3", -4.4, -1.8, 30)
        sg = VGroup(*[chg(c + 1.58 * P2(np.cos(t), np.sin(t)), 1 if np.cos(t) > 0 else -1, 0.11) for t in (-1.0, -0.5, 0.0, 0.5, 1.0, PI - 1.0, PI - 0.5, PI, PI + 0.5, PI + 1.0)])
        sl = Q(r"\sigma_M=M_0\cos\theta", -4.4, 2.3, 32, GLD)
        a = Q(r"\Phi_M(r,\theta)=\frac{M_0a^2}{4\pi}\int d\Omega'\,\frac{\cos\theta'}{|\mathbf{x}-\mathbf{x}'|}", 2.4, 2.2, 34, WHITE, 8)
        b = Q(r"\Phi_M=\tfrac13M_0a^2\,\frac{r_<}{r_>^2}\cos\theta", 2.4, 0.95, 38, EC)
        nb = N("(5.104) only l = 1 survives; r<, r> from r and a", 2.4, 0.05, GREY_B, 21, 7.6)
        c1 = Q(r"r<a:\ \Phi_M=\tfrac13M_0z\quad\Rightarrow\quad\mathbf{H}_{\text{in}}=-\tfrac13\mathbf{M},\quad\mathbf{B}_{\text{in}}=\frac{2\mu_0}{3}\mathbf{M}", 2.4, -0.9, 32, GLD, 8.4)
        n5 = N("(5.105)", 2.4, -1.65)
        d = Q(r"r>a:\ \Phi_M=\tfrac13M_0a^3\,\frac{\cos\theta}{r^2},\qquad\mathbf{m}=\frac{4\pi a^3}{3}\mathbf{M}", 2.4, -2.5, 34, PHI, 8.2)
        n6 = N("(5.106), (5.107): a pure dipole, no higher multipoles", 2.4, -3.45, GRNc, 22, 8)
        self.nar("To illustrate the methods, take a sphere of radius a with uniform permanent magnetization, in a nonmagnetic surrounding.",
                 [FadeIn(h), FadeIn(sph), FadeIn(ms), FadeIn(ml)])
        self.nar("The simplest route uses the scalar potential. The only source is the surface charge, proportional to cosine theta.",
                 still(),
                 [FadeIn(sg), FadeIn(sl)])
        self.nar("So the potential is a surface integral over the sphere.",
                 FadeIn(a))
        self.nar("Expanding the inverse distance, only the l equal to one term survives.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Inside, the potential is linear in z. So H is uniform and opposite to M, while B is uniform and parallel to it.",
                 [FadeIn(c1), FadeIn(n5)],
                 still())
        self.nar("Outside it is the potential of a dipole, whose moment is the magnetization times the volume.",
                 [FadeIn(d), FadeIn(n6)])
        self.nar("For this special shape the field is purely dipolar, right up to the surface.",
                 still())

    def sc34_BH(self):
        h = ttl("5.10  Lines of B and lines of H")
        a0 = 1.0
        figs = []
        for cx, which in ((-3.5, "B"), (3.5, "H")):
            c = P2(cx, -0.3)

            def fn(X, Y, c=c, which=which):
                x, y = X - c[0], Y - c[1]
                r = np.sqrt(x * x + y * y) + 1e-6
                st2 = (y / r) ** 2
                out = a0 ** 3 * st2 / (3 * r)
                inn = r * r * st2 / 3 if which == "B" else np.full_like(r, np.nan)
                return np.where(r >= a0, out, inn) if which == "B" else np.where(r >= a0, out, out)

            lv = [0.04, 0.08, 0.13, 0.2, 0.28]
            if which == "B":
                lines = contours(fn, lv, (cx - 3.2, cx + 3.2), (-3.0, 2.4), col=BC, w=2.5, n=200)
            else:
                raw = contours(fn, lv, (cx - 3.2, cx + 3.2), (-3.0, 2.4), col=EC, w=2.5, n=200)
                lines = VGroup()
                for ln in raw:
                    run = []
                    for k in np.linspace(0, 1, 200):
                        p = ln.point_from_proportion(k)
                        if np.linalg.norm(p - c) >= a0:
                            run.append(p)
                        else:
                            if len(run) > 3:
                                lines.add(polyline(run, EC, 2.5))
                            run = []
                    if len(run) > 3:
                        lines.add(polyline(run, EC, 2.5))
            circ = Circle(radius=a0, color=GREY_B, stroke_width=3).move_to(c).set_fill(GREY_D, 0.25)
            ys = (-0.55, 0.0, 0.55)
            if which == "B":
                inside = VGroup(vec(c + P2(-0.4, 0), c + P2(0.4, 0), BC, 4, 0.16))
            else:
                inside = VGroup(*[vec(c + P2(np.sqrt(a0 ** 2 - y * y), y), c + P2(-np.sqrt(a0 ** 2 - y * y), y), EC, 3, 0.16) for y in ys])
            figs.append((circ, lines, inside, N(which, cx, 2.6, BC if which == "B" else EC, 30, 1)))
        t1 = N("continuous closed curves", -3.5, -3.45, BC, 22, 5)
        t2 = N("start and end on the surface charge σ_M", 3.5, -3.45, EC, 22, 6)
        self.nar("Compare the two fields. On the left are the lines of B, computed from these potentials.",
                 [FadeIn(h), FadeIn(figs[0][0]), FadeIn(figs[0][3])],
                 cont(Create(figs[0][1]), 3.5))
        self.nar("Inside they run along the magnetization, and every line closes on itself.",
                 [FadeIn(figs[0][2]), FadeIn(t1)])
        self.nar("On the right are the lines of H. Outside, they are identical to those of B.",
                 [FadeIn(figs[1][0]), FadeIn(figs[1][3])],
                 cont(Create(figs[1][1]), 3.5))
        self.nar("Inside, H points backwards. Its lines begin and end on the surface, where the effective magnetic charge sits.",
                 FadeIn(figs[1][2]),
                 FadeIn(t2))

    def sc35_routes(self):
        h = ttl("5.10  Two other routes to the same answer")
        a = Q(r"\Phi_M=-\frac{M_0}{4\pi}\,\frac{\partial}{\partial z}\int_0^a r'^2dr'\int d\Omega'\,\frac{1}{|\mathbf{x}-\mathbf{x}'|}", 0, 2.3, 32)
        na = N("(5.108) using (5.98)", 5.3, 2.3, GREY_B, 21, 3)
        b = Q(r"\text{only }l=0:\quad\Phi_M=-M_0\cos\theta\,\frac{\partial}{\partial r}\int_0^a\frac{r'^2\,dr'}{r_>}\quad\Rightarrow\quad(5.104)", 0, 1.2, 32, EC, 11.5)
        t = N("or the vector potential with (5.103): no volume current, but a surface term", 0, 0.3, GLD, 23, 12)
        c = Q(r"\mathbf{M}\times\mathbf{n}'=M_0\sin\theta'\,\boldsymbol\epsilon_\phi=M_0\sin\theta'(-\sin\phi'\,\boldsymbol\epsilon_1+\cos\phi'\,\boldsymbol\epsilon_2)", 0, -0.55, 30, WHITE, 11.5)
        d = Q(r"A_\phi=\frac{\mu_0}{4\pi}M_0a^2\int d\Omega'\,\frac{\sin\theta'\cos\phi'}{|\mathbf{x}-\mathbf{x}'|},\qquad\sin\theta'\cos\phi'=-\sqrt{\frac{8\pi}{3}}\,\text{Re}\,Y_{11}(\theta',\phi')", 0, -1.7, 30, WHITE, 12.5)
        nd = N("(5.109), (5.110)", 0, -2.5)
        e = Q(r"A_\phi=\frac{\mu_0}{3}M_0a^2\left(\frac{r_<}{r_>^2}\right)\sin\theta", -0.5, -3.2, 38, GLD)
        ne = N("(5.111), then (5.38)", 4.6, -3.2, GREY_B, 22, 4)
        self.nar("The other form of the scalar potential works too. The derivative with respect to z stands outside the volume integral.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)],
                 still())
        self.nar("Now only the l equal to zero term survives the angular integration, and the radial integral reproduces our result.",
                 FadeIn(b))
        self.nar("A third route uses the vector potential. The volume current vanishes, but there is a surface current.",
                 still(),
                 FadeIn(t))
        self.nar("It circles the sphere with a strength proportional to sine theta.",
                 FadeIn(c))
        self.nar("Choose the observation point in the x z plane, exactly as for the loop.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("Only the l equal one, m equal one term survives, giving a uniform B inside and a dipole field outside, as before.",
                 [FadeIn(e), FadeIn(ne)])

    # ------------------------------------------------------------------ 5.11
    def sc36_external(self):
        h = ttl("5.11  The magnetized sphere in an external field")
        c = P2(-4.4, 0.0)
        sph = Circle(radius=1.3, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.45).move_to(c)
        fld = VGroup(*[vec(P2(x, y), P2(x + 0.8, y), BC, 3, 0.14) for x in (-6.8, -3.0) for y in (-1.6, -0.6, 0.6, 1.6)])
        ml = vec(c + P2(-0.6, 0), c + P2(0.6, 0), WHITE, 6, 0.2)
        b0 = Q(r"\mathbf{B}_0=\mu_0\mathbf{H}_0", -4.4, 2.4, 30, BC)
        a = Q(r"\mathbf{B}_{\text{in}}=\mathbf{B}_0+\frac{2\mu_0}{3}\mathbf{M},\qquad\mathbf{H}_{\text{in}}=\frac{1}{\mu_0}\mathbf{B}_0-\frac13\mathbf{M}", 2.4, 2.1, 34, EC, 8.4)
        na = N("(5.112) superposition", 2.4, 1.2, GREY_B, 22, 6)
        b = Q(r"\text{now not permanent:}\quad\mathbf{B}_{\text{in}}=\mu\,\mathbf{H}_{\text{in}}", 2.4, 0.2, 34, WHITE)
        nb = N("(5.113)", 5.9, 0.2)
        d = Q(r"\mathbf{B}_0+\frac{2\mu_0}{3}\mathbf{M}=\mu\left(\frac{1}{\mu_0}\mathbf{B}_0-\frac13\mathbf{M}\right)", 2.4, -0.9, 34, GREY_A)
        nd = N("(5.114)", 5.9, -0.9)
        e = Q(r"\mathbf{M}=\frac{3}{\mu_0}\left(\frac{\mu-\mu_0}{\mu+2\mu_0}\right)\mathbf{B}_0", 2.4, -2.25, 42, GLD)
        be = box(e)
        ne = N("(5.115) compare P of the dielectric sphere (4.57)", 2.4, -3.5, GREY_B, 22, 7)
        self.nar("The field equations are linear, so we can add a uniform external field to the solution just found.",
                 [FadeIn(h), FadeIn(sph), FadeIn(ml), FadeIn(fld), FadeIn(b0)])
        self.nar("Inside the sphere, B and H become these sums.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("Now suppose the sphere is not a permanent magnet, but a paramagnetic or diamagnetic material.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Then the magnetization is induced by the field, and the linear relation must hold inside.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("Solving gives the magnetization in terms of the applied field.",
                 [FadeIn(e), Create(be)])
        self.nar("It is the exact analogue of the polarization of a dielectric sphere.",
                 FadeIn(ne))

    def sc37_permanent(self):
        h = ttl("5.11  Permanent magnets")
        o = P2(-2.9, -0.5)
        sx, sy = 1.0, 0.85
        ax = VGroup(vec(o + P2(-3.6, 0), o + P2(3.2, 0), GREY_B, 2.5), vec(o + P2(0, -3.0), o + P2(0, 3.0), GREY_B, 2.5))
        al = VGroup(Q(r"\mu_0H", o[0] + 3.3, o[1] - 0.35, 28), Q("B", o[0] - 0.35, o[1] + 2.9, 28))
        upb = lambda x: 2.2 * np.tanh(4.0 * (x - 0.45))
        dnb = lambda x: 2.2 * np.tanh(4.0 * (x + 0.45))
        up = ParametricFunction(lambda x: o + P2(sx * x, sy * upb(x)), t_range=[-1.6, 1.6, 0.02], color=GLD, stroke_width=4)
        dn = ParametricFunction(lambda x: o + P2(sx * x, sy * dnb(x)), t_range=[-1.6, 1.6, 0.02], color=GLD, stroke_width=4)
        fam = VGroup(*[Line(o + P2(sx * ((k - 2.6) / 2), sy * 2.6), o + P2(sx * ((k + 2.6) / 2), -sy * 2.6), color=GREY_D, stroke_width=1.5) for k in (-2.4, -1.2, 1.2, 2.4)])
        l0 = Line(o + P2(sx * -1.35, sy * 2.7), o + P2(sx * 1.35, sy * -2.7), color=EC, stroke_width=3)
        xs = np.linspace(-0.9, 0.0, 901)
        xp = xs[np.argmin(np.abs(dnb(xs) + 2 * xs))]
        P = Dot(o + P2(sx * xp, sy * dnb(xp)), color=REDc, radius=0.12)
        pl = Q("P", P.get_center()[0] - 0.35, P.get_center()[1] + 0.1, 30, REDc)
        a = Q(r"\mathbf{B}_{\text{in}}+2\mu_0\mathbf{H}_{\text{in}}=3\mathbf{B}_0", 3.6, 2.1, 40, GLD)
        ba = box(a)
        na = N("(5.116): from (5.112), eliminating M", 3.6, 1.1, GREY_B, 22, 6)
        t1 = N("a line of slope −2, intercept 3B₀", 3.6, 0.2, EC, 23, 6)
        t2 = N("magnetize to saturation, then set B₀ = 0: the state is P, and M follows from (5.112)", 3.6, -1.0, WHITE, 22, 6)
        t3 = N("other shapes: slope from 0 (flat disc) to −∞ (long needle)", 3.6, -2.3, GREY_B, 22, 6)
        t4 = N("so a rod keeps a larger B than a sphere or a flat body", 3.6, -3.3, GRNc, 22, 6)
        self.nar("For a ferromagnet this argument fails. It would give zero magnetization when the external field is removed.",
                 FadeIn(h),
                 still())
        self.nar("Permanent magnets show otherwise, thanks to hysteresis.",
                 [FadeIn(ax), FadeIn(al), Create(up), Create(dn)])
        self.nar("Instead, eliminate M from the two inside equations. This gives one linear relation between B and H inside.",
                 still(),
                 [FadeIn(a), Create(ba), FadeIn(na)])
        self.nar("The hysteresis curve supplies the second relation. Each external field gives a line of slope minus two across the loop.",
                 Create(fam),
                 FadeIn(t1))
        self.nar("Raise the field until the sphere saturates, then reduce it to zero. The state sits where the line through the origin meets the loop.",
                 [Create(l0)],
                 [FadeIn(P), FadeIn(pl), FadeIn(t2)])
        self.nar("The slope two belongs to the sphere. For ellipsoids it ranges from zero for a flat disc to infinity for a needle.",
                 still(),
                 FadeIn(t3))
        self.nar("That is why bar magnets are long.",
                 FadeIn(t4))

    # ------------------------------------------------------------------ 5.12
    def sc38_shield(self):
        h = ttl("5.12  Magnetic shielding")
        c = P2(-4.1, 0.0)
        ring = Annulus(inner_radius=0.95, outer_radius=1.5, color=GREY_B, fill_opacity=0.6).move_to(c)
        fld = VGroup(*[vec(P2(x, y), P2(x + 0.7, y), BC, 3, 0.14) for x in (-6.8, -2.1) for y in (-1.8, -0.8, 0.8, 1.8)])
        lab = VGroup(Q("a", c[0] + 0.25, c[1] + 0.45, 28), Q("b", c[0] + 0.45, c[1] - 0.8, 28), vec(c, c + P2(0.95 * np.cos(2.0), 0.95 * np.sin(2.0)), WHITE, 3, 0.12), vec(c, c + P2(1.5 * np.cos(-0.7), 1.5 * np.sin(-0.7)), WHITE, 3, 0.12), Q(r"\mu", c[0] + 1.2, c[1] + 0.25, 28))
        t = N("empty region with B₀ = μ₀H₀, then a hollow permeable body is added", 0.2, 2.6, GREY_B, 22, 12)
        a = Q(r"r>b:\quad\Phi_M=-H_0r\cos\theta+\sum_{l=0}^{\infty}\frac{\alpha_l}{r^{l+1}}P_l(\cos\theta)", 2.6, 1.5, 32, EC, 8)
        na = N("(5.117)", 2.6, 0.65)
        b = Q(r"a<r<b:\quad\Phi_M=\sum_{l}\left(\beta_lr^l+\gamma_l\,\frac{1}{r^{l+1}}\right)P_l(\cos\theta)", 2.6, -0.25, 32, GLD, 8)
        d = Q(r"r<a:\quad\Phi_M=\sum_{l}\delta_l\,r^lP_l(\cos\theta)", 2.6, -1.5, 32, PHI)
        nd = N("(5.118)", 2.6, -2.3)
        e = Q(r"\text{at }r=a,b:\ H_\theta\ \text{and}\ B_r\ \text{continuous}", 2.6, -3.2, 34, WHITE)
        self.nar("From the last section on boundary conditions, field lines should prefer to run through highly permeable material.",
                 [FadeIn(h), FadeIn(fld), FadeIn(t)],
                 still())
        self.nar("So a hollow permeable body should have a weakened field in its cavity. This is magnetic shielding, important for sensitive apparatus.",
                 FadeIn(ring),
                 still())
        self.nar("Take a spherical shell, inner radius a and outer radius b, in a uniform field.",
                 FadeIn(lab))
        self.nar("There are no currents, so the scalar potential solves Laplace's equation in all three regions.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("The shell region has both kinds of radial power. The cavity has only the regular ones.",
                 FadeIn(b),
                 [FadeIn(d), FadeIn(nd)])
        self.nar("At both surfaces, the tangential H and the normal B must be continuous.",
                 FadeIn(e))

    def sc39_solve(self):
        h = ttl("5.12  Solving the shell")
        a = Q(r"\frac{\partial\Phi_M}{\partial\theta}(b_+)=\frac{\partial\Phi_M}{\partial\theta}(b_-),\qquad\frac{\partial\Phi_M}{\partial\theta}(a_+)=\frac{\partial\Phi_M}{\partial\theta}(a_-)", 0, 2.35, 28, WHITE, 11)
        b = Q(r"\mu_0\frac{\partial\Phi_M}{\partial r}(b_+)=\mu\frac{\partial\Phi_M}{\partial r}(b_-),\qquad\mu\frac{\partial\Phi_M}{\partial r}(a_+)=\mu_0\frac{\partial\Phi_M}{\partial r}(a_-)", 0, 1.45, 28, WHITE, 11)
        nb = N("(5.119)  all coefficients with l ≠ 1 vanish", 0, 0.75, GREY_B, 22, 10)
        sy = VGroup(Q(r"\alpha_1-b^3\beta_1-\gamma_1=b^3H_0", 0, 0.05, 30, EC),
                    Q(r"2\alpha_1+\mu'b^3\beta_1-2\mu'\gamma_1=-b^3H_0", 0, -0.55, 30, EC),
                    Q(r"a^3\beta_1+\gamma_1-a^3\delta_1=0", 0, -1.15, 30, EC),
                    Q(r"\mu'a^3\beta_1-2\mu'\gamma_1-a^3\delta_1=0", 0, -1.75, 30, EC))
        ns = N("(5.120)  μ' = μ/μ₀", 4.7, -0.9, GREY_B, 22, 4)
        al = Q(r"\alpha_1=\left[\frac{(2\mu'+1)(\mu'-1)}{(2\mu'+1)(\mu'+2)-2\frac{a^3}{b^3}(\mu'-1)^2}\right](b^3-a^3)H_0", -3.2, -3.0, 28, GLD, 6.6)
        de = Q(r"\delta_1=-\left[\frac{9\mu'}{(2\mu'+1)(\mu'+2)-2\frac{a^3}{b^3}(\mu'-1)^2}\right]H_0", 3.6, -3.0, 28, GLD, 6.0)
        n2 = N("(5.121)", 0, -3.75, GREY_B, 20, 2)
        self.nar("Write the four conditions in terms of the potential, two at each radius.",
                 [FadeIn(h), FadeIn(a), FadeIn(b)])
        self.nar("They hold for every angle. Only l equal to one is driven by the applied field, and all other coefficients vanish.",
                 still(),
                 FadeIn(nb))
        self.nar("The outer surface gives two equations.",
                 [FadeIn(sy[0]), FadeIn(sy[1]), FadeIn(ns)])
        self.nar("The inner surface gives two more.",
                 [FadeIn(sy[2]), FadeIn(sy[3])])
        self.nar("Solving them, alpha one gives the strength of the exterior dipole.",
                 FadeIn(al))
        self.nar("And delta one fixes the field in the cavity.",
                 [FadeIn(de), FadeIn(n2)])

    def sc40_result(self):
        h = ttl("5.12  How well does it shield?")
        c = P2(-3.5, -0.2)
        a0, b0, mu = 1.0, 1.5, 20.0
        al, be, ga, de = shell_coeffs(mu, a0, b0)

        def psi(X, Y):
            x, y = X - c[0], Y - c[1]
            r = np.sqrt(x * x + y * y) + 1e-6
            st2 = (y / r) ** 2
            out = (r * r / 2 + al / r) * st2
            mid = mu * (-be * r * r / 2 + ga / r) * st2
            inn = -de * r * r / 2 * st2
            v = np.where(r > b0, out, np.where(r > a0, mid, inn))
            return np.where(y >= 0, v, -v)

        lv = [s * y0 ** 2 / 2 for y0 in (0.35, 0.7, 1.05, 1.4, 1.75, 2.15, 2.55) for s in (1, -1)]
        ring = Annulus(inner_radius=a0, outer_radius=b0, color=GREY_B, fill_opacity=0.35).move_to(c)
        lines = contours(psi, lv, (-6.9, -0.1), (-3.3, 2.9), col=BC, w=2.5, n=260)
        axis = Line(P2(-6.9, c[1]), P2(c[0] - b0, c[1]), color=BC, stroke_width=2.5)
        axis2 = Line(P2(c[0] + b0, c[1]), P2(-0.1, c[1]), color=BC, stroke_width=2.5)
        lab = N("lines of B, μ' = 20, a/b = 2/3 (illustrative)", -3.5, -3.5, GREY_B, 21, 6.4)
        f = Q(r"\mu\gg\mu_0:\quad\alpha_1\to b^3H_0,\qquad-\delta_1\to\frac{9\mu_0}{2\mu\left(1-\frac{a^3}{b^3}\right)}H_0", 3.4, 1.6, 32, GLD, 6.8)
        nf = N("(5.122)", 6.0, 0.7)
        t = N("inner field proportional to 1/μ", 3.4, -0.1, WHITE, 24, 6)
        val = -shell_coeffs(1000.0, 0.9, 1.0)[3]
        t2 = N("example: μ' = 1000, a/b = 0.9 gives H_inside = %.3f H₀ (illustrative)" % val, 3.4, -1.3, EC, 23, 6.4)
        t3 = N("shields use μ/μ₀ of 10³ to 10⁶, even as thin shells", 3.4, -2.7, GRNc, 23, 6.4)
        self.nar("Outside the shell, the result is the uniform field plus a dipole field. In the cavity the field is uniform and parallel to the applied one.",
                 [FadeIn(h), FadeIn(ring)],
                 still())
        self.nar("Here are the lines of B from the exact solution. They crowd into the shell and largely avoid the cavity.",
                 [cont(Create(lines), 4.5), Create(axis), Create(axis2), FadeIn(lab)],
                 still())
        self.nar("When the permeability is very large, the exterior dipole saturates, and the inner field has this simple limit.",
                 [FadeIn(f), FadeIn(nf)])
        self.nar("The field inside falls off inversely with the permeability.",
                 FadeIn(t))
        self.nar("For example, with relative permeability one thousand, a shell a tenth of its radius thick reduces the field about sixty fold.",
                 FadeIn(t2))
        self.nar("So with high permeability materials, even a relatively thin shell gives a large reduction.",
                 FadeIn(t3))

    # ------------------------------------------------------------------ 5.13
    def sc41_conductor(self):
        h = ttl("5.13  A hole in a perfectly conducting plane")
        a = N("magnetic counterpart of the electric problem of section 3.13; useful for small holes in waveguides and cavities", 0, 2.5, GREY_B, 22, 12.5)
        b = Q(r"\delta=\left(\frac{2}{\mu\omega\sigma}\right)^{1/2}\to0\quad\text{as}\quad\sigma\to\infty", 0, 1.3, 38, EC)
        nb = N("skin depth (section 5.18); here σ is the conductivity", 0, 0.45, GREY_B, 22, 10)
        c = N("perfect conductor in magnetostatics: the limit ω → 0 with ωσ → ∞, so fields stay outside", 0, -0.5, GLD, 23, 12)
        d = Q(r"\mathbf{B}\cdot\mathbf{n}=0,\qquad\mathbf{n}\times\mathbf{H}=\mathbf{K}", -3.1, -1.9, 40, BC)
        nd = N("magnetic, at the surface", -3.1, -2.8, BC, 22, 5)
        e = Q(r"\mathbf{E}_{\text{tan}}=0,\qquad\mathbf{D}\cdot\mathbf{n}=\sigma", 3.4, -1.9, 40, GREY_A)
        ne = N("electrostatic counterpart; σ = surface charge", 3.4, -2.8, GREY_B, 22, 6)
        self.nar("The last problem is the magnetic twin of a circular hole in a charged conducting plane, solved in chapter three.",
                 [FadeIn(h), FadeIn(a)])
        self.nar("First, what is a perfect conductor for magnetic fields? Static magnetic fields penetrate even excellent conductors.",
                 still(),
                 still())
        self.nar("Oscillating fields, however, penetrate only a skin depth, which vanishes as the conductivity grows.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("So define the static problem as the limit of slowly oscillating fields, with the conductivity large enough to keep them out.",
                 FadeIn(c))
        self.nar("At the surface, the normal B is zero and the tangential H equals a surface current.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("These mirror the electrostatic conditions on a conductor.",
                 [FadeIn(e), FadeIn(ne)])

    def sc42_setup(self):
        h = ttl("5.13  Setting up the potential")
        c = P2(-4.0, 0.0)
        pl = VGroup(Line(c + P2(-2.8, 0), c + P2(-1.0, 0), color=GREY_B, stroke_width=8), Line(c + P2(1.0, 0), c + P2(2.8, 0), color=GREY_B, stroke_width=8))
        h0 = VGroup(*[vec(c + P2(x, 1.6), c + P2(x + 1.0, 1.6), BC, 4) for x in (-2.4, 1.2)])
        lab = VGroup(Q(r"\mathbf{H}_0\ (\text{along }y)", c[0], c[1] + 2.2, 30, BC), Q("z>0", c[0] + 2.4, c[1] + 0.7, 28), Q(r"z<0:\ \text{no field far away}", c[0], c[1] - 1.5, 28, GREY_B), Q("2a", c[0], c[1] - 0.4, 28, GLD))
        a = Q(r"\Phi_M(\mathbf{x})=\begin{cases}-H_0y+\Phi^{(1)}&z>0\\-\Phi^{(1)}&z<0\end{cases}", 2.9, 1.8, 36, EC)
        na = N("(5.123)", 6.3, 1.8)
        t = N("the only sources of Φ⁽¹⁾ sit on z = 0: Φ⁽¹⁾ and H_z⁽¹⁾ even in z, H_x⁽¹⁾ and H_y⁽¹⁾ odd", 2.9, 0.2, GREY_B, 22, 6.8)
        b = Q(r"\Phi^{(1)}=\int_0^\infty dk\,A(k)\,e^{-k|z|}\,J_1(k\rho)\sin\phi", 2.9, -1.2, 36, GLD)
        nb = N("(5.124), from (3.106); only m = 1, since y = ρ sin φ", 2.9, -2.2, GREY_B, 22, 7)
        d = N("zero thickness plane, uniform linear medium on both sides", 0, -3.4, GREY_B, 21, 12)
        self.nar("Let the plane z equals zero be perfectly conducting, with a hole of radius a centred at the origin.",
                 [FadeIn(h), Create(pl), FadeIn(lab[3]), FadeIn(d)])
        self.nar("Far from the hole there is a uniform tangential field H zero above the plane, and no field below.",
                 [FadeIn(h0), FadeIn(lab[0]), FadeIn(lab[1]), FadeIn(lab[2])])
        self.nar("Currents flow only in the plane, so away from it we can use a scalar potential with mixed boundary conditions.",
                 still())
        self.nar("Write it as the unperturbed part plus an added potential, with opposite sign below the plane.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("The sign reversal reflects the symmetry of the added fields, whose sources lie in the plane.",
                 FadeIn(t))
        self.nar("In cylindrical coordinates the added potential is a Bessel integral with only m equal to one.",
                 [FadeIn(b), FadeIn(nb)])

    def sc43_dual(self):
        h = ttl("5.13  Dual integral equations")
        a = N("Φ_M continuous across z = 0 for ρ < a;   ∂Φ_M/∂z = 0 at z = 0 for ρ > a", 0, 2.55, GLD, 23, 12.5)
        b = Q(r"\int_0^\infty dk\,A(k)J_1(k\rho)=\frac{H_0\rho}{2}\ \ (\rho<a),\qquad\int_0^\infty dk\,k\,A(k)J_1(k\rho)=0\ \ (\rho>a)", 0, 1.65, 30, EC, 12.5)
        nb = N("(5.125)", 0, 1.0)
        c = Q(r"\int_0^\infty dy\,g(y)J_n(yx)=x^n\ (x<1),\qquad\int_0^\infty dy\,y\,g(y)J_n(yx)=0\ (x>1)", 0, 0.25, 30, WHITE, 12)
        nc = N("(5.126)", 0, -0.4)
        d = Q(r"g(y)=\frac{2\,\Gamma(n+1)}{\sqrt\pi\,\Gamma(n+\frac12)}\,j_n(y)=\frac{\Gamma(n+1)}{\Gamma(n+\frac12)}\left(\frac2y\right)^{1/2}J_{n+1/2}(y)", 0, -1.15, 30, PHI)
        nd = N("(5.127)", 5.6, -1.15)
        e = Q(r"g=\frac{2A}{H_0a^2},\ n=1,\ x=\frac\rho a,\ y=ka\quad\Rightarrow\quad A(k)=\frac{2H_0a^2}{\pi}\,j_1(ka)", 0, -2.2, 32, GLD, 11.5)
        ne = N("(5.128)", 6.4, -2.2)
        f = Q(r"\Phi^{(1)}=\frac{2H_0a^2}{\pi}\int_0^\infty dk\,j_1(ka)\,e^{-k|z|}J_1(k\rho)\sin\phi", -0.4, -3.25, 32, EC)
        nf = N("(5.129)", 5.6, -3.25)
        self.nar("Continuity of the potential across the opening, and zero normal B on the metal, give the two conditions.",
                 [FadeIn(h), FadeIn(a)])
        self.nar("They become a pair of dual integral equations for the unknown function A of k.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("These resemble the electrostatic pair of chapter three, but are different. The needed standard form is this.",
                 still(),
                 [FadeIn(c), FadeIn(nc)])
        self.nar("Its solution is a spherical Bessel function.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("With n equal to one and the right scaling, A is proportional to j one of k a.",
                 [FadeIn(e), FadeIn(ne)])
        self.nar("That gives the added potential everywhere.",
                 [FadeIn(f), FadeIn(nf)])

    def sc44_far(self):
        h = ttl("5.13  Far from the hole, and in the opening")
        c = P2(-3.6, -0.3)
        a0 = 1.2

        def F(p):
            y, z = p[0] - c[0], p[1] - c[1]
            e = 1e-4
            sz = 1 if z >= 0 else -1
            z = sz * max(abs(z), 3e-4)
            gy = (hole_phi(a0, y + e, z) - hole_phi(a0, y - e, z)) / (2 * e)
            gz = (hole_phi(a0, y, z + e) - hole_phi(a0, y, z - e)) / (2 * e)
            return P2(-gy, -gz)

        lines = VGroup()
        for z0 in (0.15, 0.45, 0.8, 1.2, 1.7, 2.3):
            pts = stream(F, c + P2(-3.0, z0), 0.04, 420, box=(c[0] - 3.05, c[0] + 3.0, c[1] - 2.0, c[1] + 2.5))
            lines.add(poly_line(pts, BC, 2.5, every=3))
            if pts[-1][1] < c[1] - 1.5:  # left the box below: draw the mirror branch that returns through the hole
                lines.add(poly_line([P2(2 * c[0] - q[0], q[1]) for q in pts], BC, 2.5, every=3))
        for y0 in (-1.0, -0.9):  # loops that pass through the opening and return inside the frame
            frame = (c[0] - 3.05, c[0] + 3.0, c[1] - 2.0, c[1] + 2.5)
            under = stream(F, c + P2(y0, -0.002), 0.02, 600, box=frame, stop=lambda p: p[0] >= c[0])
            before = stream(lambda p: -F(p), c + P2(y0, 0.002), 0.02, 600, box=frame)
            half = before[::-1] + under
            lines.add(poly_line(half + [P2(2 * c[0] - q[0], q[1]) for q in half[::-1]], BC, 2.5, every=3))
        pl = VGroup(Line(c + P2(-3.0, 0), c + P2(-a0, 0), color=GREY_B, stroke_width=7), Line(c + P2(a0, 0), c + P2(3.0, 0), color=GREY_B, stroke_width=7))
        lab = N("H in the plane x = 0, from the exact solution", -3.6, -2.9, GREY_B, 21, 6.4)
        a = Q(r"\Phi^{(1)}\to\frac{2H_0a^3}{3\pi}\,\frac{y}{r^3}", 3.4, 2.2, 36, EC)
        na = N("(5.130) a dipole along H₀", 3.4, 1.3, GREY_B, 22, 6)
        b = Q(r"\mathbf{m}=\pm\frac{8a^3}{3}\,\mathbf{H}_0\quad(z\gtrless0)", 3.4, 0.35, 40, GLD)
        bb = box(b)
        nb = N("(5.131)", 6.2, -0.45)
        d = Q(r"\text{opening:}\quad\mathbf{H}_{\text{tan}}=\tfrac12\mathbf{H}_0", 3.4, -1.35, 36, BC)
        e = Q(r"H_z(\rho,0)=\frac{2H_0}{\pi}\,\frac{\rho}{\sqrt{a^2-\rho^2}}\,\sin\phi", 3.4, -2.5, 36, BC)
        ne = N("(5.132)", 3.4, -3.45)
        self.nar("Far from the opening, the added potential looks like that of a dipole aligned with the applied field.",
                 [FadeIn(h), Create(pl), FadeIn(a), FadeIn(na)])
        self.nar("So the hole acts as a magnetic dipole, of one sign seen from above and the opposite sign seen from below.",
                 [FadeIn(b), Create(bb), FadeIn(nb)])
        self.nar("Here are the field lines. Some dip through the hole and come back.",
                 [FadeIn(lab)],
                 cont(Create(lines), 4.5))
        self.nar("In the opening itself, the tangential field is exactly half of H zero.",
                 FadeIn(d))
        self.nar("The normal component has opposite signs on opposite sides of the centre, and grows towards the edge.",
                 [FadeIn(e), FadeIn(ne)])

    def sc45_compare(self):
        h = ttl("5.13  Electric and magnetic holes compared")
        hd = VGroup(N("electric (3.13)", -1.0, 2.2, EC, 26, 4), N("magnetic (5.13)", 3.6, 2.2, BC, 26, 4))
        rows = []
        for y, k, e, m in [(1.1, "applied field", "normal to the plane", "tangential"),
                           (0.0, "effective dipole", "along that field", "along that field"),
                           (-1.1, "size, same field strength", "p from (3.183)", "m twice as large"),
                           (-2.2, "any hole shape", "dipole stays normal", "in the plane, depends on shape")]:
            rows.append(VGroup(N(k, -4.9, y, GREY_B, 22, 3.4), N(e, -1.0, y, WHITE, 22, 4.2), N(m, 3.8, y, WHITE, 22, 5.6)))
        end = N("an irregular hole behaves like an anisotropic magnetic susceptibility", 0, -3.4, GRNc, 21, 13)
        self.nar("Compare with the electric problem. Roughly speaking, the roles of tangential and normal fields are interchanged.",
                 [FadeIn(h), FadeIn(hd)],
                 FadeIn(rows[0]))
        self.nar("In both cases the effective dipole points along the asymptotic field.",
                 FadeIn(rows[1]))
        self.nar("For equal field strengths, the magnetic moment is twice the electric one.",
                 FadeIn(rows[2]))
        self.nar("For holes of other shapes, the electric dipole is still normal to the plane.",
                 FadeIn(rows[3]))
        self.nar("The magnetic dipole lies in the plane, with a direction set by both the field and the orientation of the hole.",
                 FadeIn(end))

    def sc46_summary(self):
        h = ttl("What to keep from chapter 5, so far")
        ps = VGroup(pill("steady currents: ∇·B = 0 and ∇×B = μ₀J, with B = ∇×A", BC, 10.4, 0.75, 23),
                    pill("a current loop looks like a dipole from far away: m = current × area", GLD, 10.4, 0.75, 23),
                    pill("in matter: H = B/μ₀ − M, so ∇×H = J", PHI, 10.4, 0.75, 23),
                    pill("tools: A, scalar potential, effective charge σ_M, surface current M × n", EC, 10.4, 0.75, 23),
                    pill("applications: magnetized sphere, permanent magnets, shielding, holes", GRNc, 10.4, 0.75, 23)).arrange(DOWN, buff=0.35).move_to(P2(0, -0.2))
        ps = with_icons(ps, ['surfcurrent', 'loop', 'polar', 'laplace', 'sphere'])
        self.nar("Here is the picture to keep. Steady currents give a divergence free field whose curl is set by the current.",
                 FadeIn(h),
                 FadeIn(ps[0]))
        self.nar("A small loop looks like a dipole from far away. In matter, H keeps track of the free current alone.",
                 FadeIn(ps[1]),
                 FadeIn(ps[2]))
        self.nar("We have a toolbox of potentials and effective sources. And we have seen it solve real problems, from shielding to holes.",
                 FadeIn(ps[3]),
                 FadeIn(ps[4]))

    def sc99_end(self):
        self.end_card("Lecture J09", "Magnetic multipole moments (Jackson 5.6 and 5.7)")
