"""J01: Basic laws. Jackson 3rd ed, section I.1, then 6.1 to 6.5."""
from jhelp_a import *
from up3d_D import *
from three_d import ThreeD


class J01(Up3D, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("J01", "Maxwell's equations, scalar and vector potentials")

    # ---------------------------------------------------------------- I.1
    def sc01_eqs(self):
        h = ttl("Maxwell equations, fields and sources")
        a1 = E(r"\nabla\cdot\mathbf{D}=\rho", (-3.6, 2.0), 38)
        a2 = E(r"\nabla\times\mathbf{H}-\frac{\partial\mathbf{D}}{\partial t}=\mathbf{J}", (-3.6, 0.75), 38)
        a3 = E(r"\nabla\times\mathbf{E}+\frac{\partial\mathbf{B}}{\partial t}=0", (-3.6, -0.6), 38)
        a4 = E(r"\nabla\cdot\mathbf{B}=0", (-3.6, -1.85), 38)
        t0 = N("the general form", (-3.6, -2.8), GLD, 24)
        v1 = E(r"\mathbf{D}=\epsilon_0\mathbf{E},\qquad\mathbf{B}=\mu_0\mathbf{H}", (3.3, 1.9), 34, 6.2)
        b1 = E(r"\nabla\cdot\mathbf{E}=\frac{\rho}{\epsilon_0}", (3.3, 0.45), 38)
        b2 = E(r"\nabla\times\mathbf{B}-\frac{1}{c^2}\frac{\partial\mathbf{E}}{\partial t}=\mu_0\mathbf{J}", (3.3, -1.0), 38)
        t1 = N("external sources in vacuum", (3.3, -2.3), GLD, 24, 6.4)
        br = VGroup(box(b1, PHI), box(b2, PHI))
        self.nar("Everything in electromagnetism starts from the four Maxwell equations. The first says that the divergence of the field D equals the charge density rho. The second ties the curl of H, and the rate of change of D, to the current density J. The third says that a changing B comes with a curl of E. The fourth says that B has no divergence. For external sources in vacuum, D is epsilon zero times E, and B is mu zero times H. Then the first equation reads, divergence of E equals rho over epsilon zero. The second becomes an equation for the curl of B, with one over c squared in front of the rate of change of E. These two forms are the working equations in vacuum.",
                 [FadeIn(h), FadeIn(t0)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(v1),
                 FadeIn(b1),
                 FadeIn(b2),
                 [Create(br), FadeIn(t1)])

    def sc02_continuity(self):
        self.look(68, -75, at=(-3.9, -0.4))
        h = self.fix(ttl("Continuity and the Lorentz force"))
        vol = key(sphere3(1.6, GLD, 0.07))
        rng = np.random.RandomState(3)
        pts = [1.15 * rng.rand() ** (1 / 3) * u for u in fib(44)]
        ds = key(cloud3(pts, RHO, 9, 0.9))
        ds2 = cloud3([1.9 * p for p in pts], RHO, 9, 0.9)
        out = key(radial3(1.7, 2.35, 16, RHO))
        l1 = E(r"\frac{\partial}{\partial t}\,\nabla\cdot\mathbf{D}=\frac{\partial\rho}{\partial t}", (2.9, 2.2), 32)
        l2 = E(r"\nabla\cdot(\nabla\times\mathbf{H})-\nabla\cdot\frac{\partial\mathbf{D}}{\partial t}=\nabla\cdot\mathbf{J}", (2.9, 1.0), 32)
        l3 = E(r"\frac{\partial\rho}{\partial t}+\nabla\cdot\mathbf{J}=0", (2.9, -0.3), 40)
        b3 = box(l3, GF)
        t3 = N("continuity equation", (2.9, -1.2), GF, 22)
        f = E(r"\mathbf{F}=q\,(\mathbf{E}+\mathbf{v}\times\mathbf{B})", (2.9, -2.2), 40)
        t4 = N("Lorentz force", (2.9, -3.0), GLD, 22)
        bf = box(f, GLD)
        self.flat(l1, l2, l3, b3, t3, f, t4, bf)
        self.nar("These equations already contain charge conservation. Take the time derivative of the first equation. Then take the divergence of the second, where the divergence of a curl vanishes. Adding the two gives the continuity equation. It says that charge leaves a region only as a current through its boundary. To describe how charged particles move, one more law is needed, the Lorentz force. A point charge q with velocity v feels q times the sum of E and v cross B.",
                 [FadeIn(h), FadeIn(vol), FadeIn(ds)],
                 [FadeIn(l1)],
                 [FadeIn(l2)] + self.go(3.0, 68, -55),
                 [FadeIn(l3), Create(b3), FadeIn(t3)],
                 [cont(Transform(ds, ds2), 3.5), Create(out)] + self.go(3.5, 72, -25),
                 [FadeIn(f)],
                 [FadeIn(t4), Create(bf)])

    def sc03_units(self):
        h = ttl("SI units and the speed of light")
        c1 = E(r"c=(\mu_0\epsilon_0)^{-1/2}", (-3.3, 1.7), 44)
        c2 = E(r"c=299\,792\,458\ \mathrm{m/s}\quad\text{(exact)}", (-3.3, 0.3), 34, 6.2)
        c3 = E(r"c\simeq 2.998\times 10^{8}\ \mathrm{m/s}", (-3.3, -1.0), 34)
        t1 = N("the metre is defined through the second and c", (3.4, 1.7), GREY_B, 22, 5.6)
        ax = axes2((0.8, -2.5), 5.6, 3.0)
        line = Line(P2(0.9, -0.9), P2(6.2, -0.9), color=GF, stroke_width=5)
        lx = N("frequency", (3.6, -2.9), GREY_B, 20)
        ly = N("speed of light", (2.0, 0.85), GREY_B, 20)
        lf = N("flat, from very low frequency up to 4 GeV photons", (3.6, -0.3), GF, 20, 5.6)
        self.nar("All of this is written in SI units, which Jackson keeps through the first part of his book. One constant is central, the speed of light in vacuum, the inverse square root of mu zero epsilon zero. Its value is fixed exactly, because the metre is defined through the second and c. For most purposes, about three times ten to the eight metres per second is enough. This assumes that c is one universal constant. Evidence shows it does not depend on frequency, from very low frequencies up to photons of four giga electron volts.",
                 FadeIn(h),
                 FadeIn(c1),
                 [FadeIn(c2), FadeIn(t1)],
                 FadeIn(c3),
                 [Create(ax), FadeIn(lx), FadeIn(ly)],
                 [cont(Create(line), 3.0), FadeIn(lf)])

    def sc04_fields(self):
        h = ttl("Why fields?")
        def src_a():
            return VGroup(q((-5.4, 0.3), 1, 0.3))
        sa = src_a()
        src3 = [(-5.9, 0.9), (-5.9, -0.3), (-4.9, 0.3)]
        unit = sum((-2.6 - x) / ((-2.6 - x) ** 2 + (0.3 - y) ** 2) ** 1.5 for x, y in src3)
        frac = (1 / 2.8 ** 2) / unit  # each of the three charges, so that E at P matches the single charge q
        sb = VGroup(*[q(p, 1, 0.17) for p in src3])
        P = dot((-2.6, 0.3), WHITE, 0.11)
        Ev = vec((-2.6, 0.3), (-1.3, 0.3), EC, 6, 0.24)
        tp = N("test charge: F = qE", (-2.6, -0.6), GREY_B, 20, 4.0)
        t_same = N("one charge q, or three of %.2f q: same E here" % frac, (-3.8, -1.7), GLD, 22, 5.6)
        a1 = E(r"\text{Coulomb: }\ \mathbf{E}=\text{force per unit charge}", (3.2, 2.1), 30, 6.6)
        a2 = E(r"\text{Ampere: }\ \mathbf{B}=\text{force per unit current}", (3.2, 1.0), 30, 6.6)
        a3 = E(r"\text{current}\leftrightarrow NAqv", (3.2, -0.1), 32)
        rings = VGroup(*[Circle(radius=r, color=GF, stroke_width=4).move_to(P2(3.2, -1.65)) for r in (0.2, 0.45, 0.7)])
        te = N("fields carry energy, momentum, angular momentum", (3.2, -3.45), GF, 20, 6.4)
        self.nar("Where do the fields E and B come from? They were introduced through forces. Coulomb measured forces between charged bodies, which suggests E as the force per unit charge. Ampere measured forces between current loops, which suggests B as a force per unit current. Here N carriers per unit volume, moving with velocity v through an area A, make the current. But fields are more than a convenient replacement for forces. First, they separate the sources from the body that tests them. Two quite different sources can give the same E and B at one point, and then a test charge there cannot tell them apart. So the fields have a meaning of their own. Second, fields exist where there are no sources at all. They can carry energy, momentum and angular momentum, entirely apart from charges and currents.",
                 [FadeIn(h), FadeIn(P)],
                 [FadeIn(sa)],
                 [FadeIn(a1), FadeIn(Ev), FadeIn(tp)],
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 P.animate.set_color(GLD),
                 [ReplacementTransform(sa, sb), FadeIn(t_same)],
                 still(),
                 Create(rings),
                 [cont(rings.animate.scale(1.25), 2.5), FadeIn(te)])

    def sc05_classical(self):
        h = ttl("When is a classical field enough?")
        bulb = VGroup(Circle(radius=0.38, color=GLD, stroke_width=4).set_fill(GLD, 0.35), Rectangle(width=0.3, height=0.3, color=GREY_B).shift(DOWN * 0.5)).move_to(P2(-6.0, 1.6))
        rng = np.random.RandomState(5)
        ph = VGroup(*[dot((-6.0 + r * np.cos(a), 1.75 + r * np.sin(a)), GLD, 0.035) for r, a in zip(rng.uniform(0.6, 1.4, 90), rng.uniform(-0.9, 0.9, 90))])
        b1 = N("100 W bulb at 1 m", (-2.8, 2.35), WHITE, 22, 4.2)
        b2 = E(r"E_{\rm rms}\sim 50\ \mathrm{V/m}", (-2.8, 1.75), 28)
        b3 = E(r"\sim 10^{15}\ \text{photons}/\mathrm{cm^2\,s}", (-2.8, 1.1), 28)
        mast = VGroup(Line(P2(-6.0, -2.0), P2(-6.0, -0.6), color=GREY_B, stroke_width=5), *[Arc(radius=r, start_angle=-PI / 4, angle=PI / 2, arc_center=P2(-6.0, -0.6), color=EC, stroke_width=3) for r in (0.25, 0.5, 0.75)])
        c1 = N("100 W FM antenna, 100 MHz, at 100 km", (-2.0, -0.4), WHITE, 22, 5.0)
        c2 = E(r"E_{\rm rms}\sim 0.5\ \mathrm{mV/m}", (-2.6, -1.1), 28)
        c3 = E(r"\sim 10^{12}\ \text{photons}/\mathrm{cm^2\,s}", (-2.6, -1.75), 28)
        c4 = E(r"\sim 10^{9}\ \text{photons in one }\lambda^3=27\ \mathrm{m^3}", (-2.6, -2.45), 28, 5.6)
        r1 = N("classical field fine if:", (3.9, 2.3), GLD, 24, 5.0)
        r2 = N("1. very many photons", (3.9, 1.6), WHITE, 22, 5.0)
        r3 = N("2. each photon's momentum is tiny for the matter", (3.9, 0.7), WHITE, 22, 5.0)
        r4 = E(r"\text{FM photon: }\ \Delta p=2.2\times10^{-34}\ \mathrm{N\,s}", (3.9, -0.4), 28, 5.4)
        r5 = E(r"\text{Thomson}\ \to\ \text{Compton when }\ \frac{\hbar\omega}{c}\sim mc", (3.9, -1.5), 28, 5.4)
        r6 = N("photoelectric effect: matter needs quantum theory, the field can stay classical", (3.9, -2.8), GREY_B, 20, 5.2)
        om, say = self.ask("But light is made of photons!", "doubtful", at=(4.6, -2.4))
        self.nar("The fields here are classical, smooth functions of space and time. In reality they are made of photons, so when is that safe to ignore? Stand one metre from a hundred watt light bulb. The electric field is of order fifty volts per metre. About ten to the fifteen visible photons cross each square centimetre every second. Now take a hundred watt FM antenna at a hundred megahertz, a hundred kilometres away. The field there is only half a millivolt per metre. Yet the flux is still about ten to the twelve photons per square centimetre per second. A cube one wavelength on a side holds about a billion of them. A detector sees only their combined effect, so a classical description works. A useful rule has two parts. The number of photons involved must be large. And the momentum of one photon must be small compared with that of the material system. Each FM photon gives an impulse of about two times ten to the minus thirty four newton seconds. For light scattering off a free electron, the classical Thomson formula holds at low frequency. When the photon momentum becomes comparable with m c, the Compton law takes over. In the photoelectric effect the electrons behave quantum mechanically, but the field can still be treated classically.",
                 FadeIn(h),
                 [FadeIn(bulb), FadeIn(b1), FadeIn(om), FadeIn(say)],
                 still(),
                 FadeIn(b2),
                 [FadeIn(ph), FadeIn(b3)],
                 [FadeIn(mast), FadeIn(c1), FadeOut(om), FadeOut(say)],
                 FadeIn(c2),
                 FadeIn(c3),
                 FadeIn(c4),
                 still(),
                 FadeIn(r1),
                 FadeIn(r2),
                 FadeIn(r3),
                 FadeIn(r4),
                 FadeIn(r5),
                 still(),
                 FadeIn(r6))

    def sc06_quantum(self):
        h = ttl("Where quantum fields are needed")
        nuc = dot((-3.8, -0.1), REDc, 0.22)
        orbs = VGroup(*[Circle(radius=r, color=GREY_B, stroke_width=2).move_to(nuc) for r in (0.8, 1.5, 2.3)])
        e = dot((-3.8 + 2.3, -0.1), EC, 0.13)
        photons = VGroup(*[plot(lambda t, a=a: (-3.8 + t * np.cos(a) - 0.1 * np.sin(14 * t) * np.sin(a), -0.1 + t * np.sin(a) + 0.1 * np.sin(14 * t) * np.cos(a)), 2.4, 3.2, GLD, 80, 3) for a in (0.6, 2.2, 3.9)])
        t1 = N("atom starting with no photons: spontaneous emission needs a quantum field", (3.3, 1.8), WHITE, 22, 6.0)
        t2 = N("average behaviour still follows energy and momentum conservation", (3.3, 0.3), GREY_B, 22, 6.0)
        t3 = N("high quantum numbers: the particle moves classically, losing energy in small steps", (3.3, -1.3), GF, 22, 6.0)
        t4 = N("radiation reaction computed classically, as in a cascade", (3.3, -2.8), GREY_B, 20, 6.0)
        self.nar("There are cases where the quantum nature of the field cannot be avoided. Spontaneous emission by an atom is one, since the system starts with no photons and ends with only a few. Even then, the average behaviour can often be described classically, because energy and momentum are conserved. A charged particle cascading down the orbits of an attracting potential is an example. At high quantum numbers its motion is classical. Each emitted photon carries little energy compared with the orbit, so the slow loss of energy and angular momentum follows from radiation reaction.",
                 [FadeIn(h), FadeIn(nuc), FadeIn(orbs), FadeIn(e)],
                 [FadeIn(t1), Create(photons[0])],
                 [FadeIn(t2), Create(photons[1])],
                 [cont(ApplyMethod(e.move_to, P2(-3.8, 1.4)), 2.0)],
                 [FadeIn(t3), cont(ApplyMethod(e.move_to, P2(-4.6, -0.1)), 2.0)],
                 [FadeIn(t4), Create(photons[2])])

    def sc07_sources(self):
        h = ttl("The sources, and the discreteness of charge")
        s1 = E(r"\rho(\mathbf{x},t),\qquad \mathbf{J}(\mathbf{x},t)", (-3.5, 2.3), 40)
        s2 = N("treated as continuous, sometimes as points", (-3.5, 1.5), GREY_B, 22, 6)
        s3 = E(r"|q_e|=1.602\,177\times10^{-19}\ \mathrm{C}", (-3.5, 0.4), 34, 6)
        s4 = N("every known particle: an integer multiple, tested to 1 part in 10²⁰", (-3.5, -0.8), WHITE, 22, 6)
        s5 = N("quarks carry 2/3 and -1/3, never seen alone", (-3.5, -2.0), GREY_B, 20, 6)
        p1 = Line(P2(1.5, 2.3), P2(4.0, 2.3), color=REDc, stroke_width=8)
        p2 = Line(P2(1.5, 1.3), P2(4.0, 1.3), color=BLUEc, stroke_width=8)
        c1 = N("1 μF at 150 V", (5.5, 2.3), WHITE, 22, 2.6)
        c2 = E(r"\sim10^{15}\ e", (5.5, 1.4), 32)
        w = Line(P2(1.2, -0.2), P2(6.0, -0.2), color=GREY_B, stroke_width=10)
        es = VGroup(*[dot((1.3 + 0.55 * k, -0.2), EC, 0.09) for k in range(8)])
        a1 = E(r"1\ \mu\mathrm{A}=6.2\times10^{12}\ e/\mathrm{s}", (3.6, -0.9), 30)
        drop = Circle(radius=0.55, color=GF, stroke_width=4).set_fill(GF, 0.15).move_to(P2(2.4, -2.4))
        m1 = N("Millikan drop, radius 10⁻⁴ cm: a few tens of charges", (4.9, -2.4), GF, 20, 3.4)
        self.nar("The sources are the charge density rho and the current density J. In classical theory they are continuous distributions, which we sometimes idealise as points. Point charges could in principle have any size, but nature restricts them. The basic unit is the charge of the electron, about one point six times ten to the minus nineteen coulomb. All known particles carry integer multiples of it, tested to one part in ten to the twenty. Quarks carry fractions, but they are never seen on their own. In most large scale work this graininess does not matter. A one microfarad capacitor at a hundred and fifty volts holds about ten to the fifteen elementary charges on each plate. A few thousand more or less would go unnoticed. A current of one microampere is about six times ten to the twelve charges every second. Some delicate experiments do feel it. In the Millikan oil drop experiment, tiny drops carried only a few tens of elementary charges.",
                 [FadeIn(h), FadeIn(s1)],
                 FadeIn(s2),
                 still(),
                 FadeIn(s3),
                 FadeIn(s4),
                 FadeIn(s5),
                 [Create(p1), Create(p2)],
                 [FadeIn(c1), FadeIn(c2)],
                 still(),
                 [Create(w), FadeIn(es), FadeIn(a1), cont(es.animate.shift(RIGHT * 0.8), 2.5)],
                 FadeIn(drop),
                 [FadeIn(m1), cont(drop.animate.shift(DOWN * 0.45), 2.0)])

    def sc08_magnetic(self):
        h = ttl("No magnetic charges")
        l1 = E(r"\nabla\cdot\mathbf{D}=\rho", (-3.5, 1.9), 36)
        l2 = E(r"\nabla\times\mathbf{H}-\frac{\partial\mathbf{D}}{\partial t}=\mathbf{J}", (-3.5, 0.6), 36)
        l3 = E(r"\nabla\times\mathbf{E}+\frac{\partial\mathbf{B}}{\partial t}=0", (-3.5, -1.0), 36)
        l4 = E(r"\nabla\cdot\mathbf{B}=0", (-3.5, -2.3), 36)
        g1 = SurroundingRectangle(VGroup(l1, l2), color=RHO, buff=0.15)
        g2 = SurroundingRectangle(VGroup(l3, l4), color=GREY_B, buff=0.15)
        n1 = N("with sources", (-0.4, 1.2), RHO, 22, 2.6)
        n2 = N("no sources", (-0.4, -1.6), GREY_B, 22, 2.6)
        t1 = N("experiment: no magnetic charges, no magnetic currents", (3.8, 2.0), WHITE, 22, 5.4)
        ratio = E(r"\frac{q_m}{q_e}\ \text{same for all particles}", (3.8, 0.4), 34, 5.4)
        t2 = N("then fields can be redefined to give the usual equations", (3.8, -0.9), GF, 22, 5.4)
        t3 = N("a different ratio would mean a real magnetic monopole", (3.8, -2.4), GLD, 22, 5.4)
        self.nar("Notice an asymmetry in the four equations. Two of them have sources on the right hand side, and two do not. This reflects an experimental fact, that no magnetic charges or magnetic currents have been seen. Strictly, particles could carry both electric and magnetic charge. Suppose every particle had the same ratio of magnetic to electric charge. Then the fields and sources could be redefined so that the usual equations come out. In that sense, saying there is no magnetic charge is partly a convention. A particle with a different ratio would be a genuine magnetic monopole, taken up later in the chapter on these equations. Everywhere else, only electric charges and currents act.",
                 [FadeIn(h), FadeIn(l1), FadeIn(l2), FadeIn(l3), FadeIn(l4)],
                 [Create(g1), FadeIn(n1), Create(g2), FadeIn(n2)],
                 FadeIn(t1),
                 still(),
                 FadeIn(ratio),
                 FadeIn(t2),
                 still(),
                 FadeIn(t3),
                 still())

    # ---------------------------------------------------------------- 6.1
    def sc10_four(self):
        h = ttl("Displacement current: the laws so far")
        items = [(r"\nabla\cdot\mathbf{D}=\rho", "Coulomb's law"),
                 (r"\nabla\times\mathbf{H}=\mathbf{J}", "Ampere's law"),
                 (r"\nabla\times\mathbf{E}+\frac{\partial\mathbf{B}}{\partial t}=0", "Faraday's law"),
                 (r"\nabla\cdot\mathbf{B}=0", "no free magnetic poles")]
        eqs, labs, tags = [], [], []
        for i, (s, n) in enumerate(items):
            y = 2.1 - 1.35 * i
            labs.append(N(n, (-4.4, y), GLD, 24, 4.4))
            eqs.append(E(s, (0.0, y), 36, 4.4))
        for i in (0, 1, 3):
            tags.append(N("found from steady observations", (4.6, 2.1 - 1.35 * i), GREY_B, 20, 4.0))
        tf = N("from time changing fields", (4.6, 2.1 - 2.7), GF, 20, 4.0)
        t61 = N("not yet Maxwell's equations", (0.0, -3.1), WHITE, 24, 8)
        self.nar("We now turn to fields that change in time. So far the basic laws can be summarised by four equations. They are Coulomb's law, Ampere's law, Faraday's law, and the absence of free magnetic poles. All except Faraday's law were found from steady state observations. So there is no reason to expect the static forms to survive for time dependent fields. In fact, as they stand, the set is inconsistent. Maxwell saw this in 1865 and repaired it.",
                 FadeIn(h),
                 still(),
                 LaggedStart(*[FadeIn(VGroup(a, b)) for a, b in zip(labs, eqs)], lag_ratio=0.5),
                 [FadeIn(t) for t in tags] + [FadeIn(tf)],
                 FadeIn(t61),
                 eqs[1].animate.set_color(REDc),
                 Create(box(VGroup(labs[1], eqs[1]), REDc)))

    def sc11_fault(self):
        h = ttl("The faulty equation, and the repair")
        l1 = E(r"\nabla\cdot\mathbf{J}=\nabla\cdot(\nabla\times\mathbf{H})=0", (-3.4, 2.2), 34, 6.2)
        t1 = N("true only for steady currents", (-3.4, 1.35), REDc, 22, 6)
        l2 = E(r"\nabla\cdot\mathbf{J}+\frac{\partial\rho}{\partial t}=0", (-3.4, 0.2), 36)
        t2 = N("the general law", (-3.4, -0.65), GF, 22, 6)
        l3 = E(r"\rho=\nabla\cdot\mathbf{D}", (-3.4, -1.7), 36)
        l4 = E(r"\nabla\cdot\mathbf{J}+\frac{\partial\rho}{\partial t}=\nabla\cdot\left(\mathbf{J}+\frac{\partial\mathbf{D}}{\partial t}\right)=0", (3.3, 2.0), 34, 6.6)
        l5 = E(r"\mathbf{J}\ \to\ \mathbf{J}+\frac{\partial\mathbf{D}}{\partial t}", (3.3, 0.5), 38)
        l6 = E(r"\nabla\times\mathbf{H}=\mathbf{J}+\frac{\partial\mathbf{D}}{\partial t}", (3.3, -1.0), 42)
        bx = box(l6, GLD)
        t6 = N("the displacement current term", (3.3, -2.15), GLD, 22, 6.4)
        t7 = N("a changing electric field makes a magnetic field", (3.3, -3.0), WHITE, 22, 6.6)
        om, say = self.ask("So Ampère was wrong?", "surprised", at=(4.4, -2.3))
        self.nar("The faulty one is Ampere's law. Take the divergence of both sides. The divergence of a curl is zero, so the law forces the divergence of J to vanish. That is right only for steady currents. The general statement is the continuity equation, with a rate of change of rho. Maxwell's insight was to use Coulomb's law to rewrite that rate. Put rho equal to the divergence of D, and continuity becomes the vanishing of a single divergence. So the combination J plus the rate of change of D always has zero divergence. Replace J by that combination in Ampere's law. The result agrees with every steady state experiment, and it is now consistent with continuity. Maxwell called the added term the displacement current. It means that a changing electric field makes a magnetic field, even where no current flows. This is the converse of Faraday's law.",
                 FadeIn(h),
                 [FadeIn(l1)],
                 [FadeIn(om), FadeIn(say)],
                 FadeIn(t1),
                 [FadeIn(l2), FadeIn(t2)],
                 FadeIn(l3),
                 [FadeIn(l4), FadeOut(om), FadeOut(say)],
                 l4.animate.set_color(GF),
                 FadeIn(l5),
                 [FadeIn(l6), Create(bx)],
                 FadeIn(t6),
                 FadeIn(t7),
                 still())

    def sc12_capacitor(self):
        self.look(72, -68, at=(-3.5, -0.4))
        h = self.fix(ttl("Picture: a charging capacitor"))
        wl = line3((-2.9, 0, 0), (-0.9, 0, 0), RHO, 6)
        wr = line3((0.9, 0, 0), (2.9, 0, 0), RHO, 6)
        p1 = key(disc3(1.3, -0.9, REDc, 0.45, axis="x"))
        p2 = key(disc3(1.3, 0.9, BLUEc, 0.45, axis="x"))
        J = arrow3((-2.85, 0, 0.3), (-1.95, 0, 0.3), RHO, 5)
        x0, r0 = -1.9, 1.0
        loop = VGroup(ring3((x0, 0, 0), r0, (0, 1, 0), (0, 0, 1), BC, 5))
        for t in (0.35, 2.45, 4.55):
            d = V(0, -np.sin(t), np.cos(t))
            loop.add(head3(V(x0, r0 * np.cos(t), r0 * np.sin(t)) + 0.12 * d, d, BC, 0.26))
        key(loop)
        flat = disc3(r0, x0, GF, 0.5, axis="x")

        def prof(u):  # x and radius of the bulging surface: it passes outside the left plate and closes in the gap
            P = [V(x0, r0, 0), V(-1.2, 2.3, 0), V(0.1, 1.9, 0), V(0.0, 0.0, 0)]
            return (1 - u) ** 3 * P[0] + 3 * u * (1 - u) ** 2 * P[1] + 3 * u * u * (1 - u) * P[2] + u ** 3 * P[3]

        bag = key(surf(lambda u, p: (prof(u)[0], prof(u)[1] * np.cos(p), prof(u)[1] * np.sin(p)),
                       (0, 0.999), (0, TAU), GF, 0.16, (9, 18), 0.9, 0.55))
        spots = [(0, 0), (0.75, 0), (-0.75, 0), (0, 0.75), (0, -0.75)]
        Es = VGroup(*[arrow3((-0.85, y, z), (0.85, y, z), EC, 4) for y, z in spots])
        g1 = E(r"\oint_C\mathbf{H}\cdot d\mathbf{l}=\int_{S}\left(\mathbf{J}+\frac{\partial\mathbf{D}}{\partial t}\right)\cdot\mathbf{n}\,da", (3.6, 1.9), 30, 6.2)
        s1 = N("flat surface: the current I pierces it", (3.6, 0.5), GF, 22, 5.6)
        s2 = N("bulging surface: no charge crosses it", (3.6, -0.5), REDc, 22, 5.6)
        s3 = N("but D changes there, and supplies the same I", (3.6, -1.6), EC, 22, 5.6)
        ans = E(r"\int\frac{\partial\mathbf{D}}{\partial t}\cdot\mathbf{n}\,da=\frac{dQ}{dt}=I", (3.6, -2.7), 34, 6)
        ba = box(ans, GF)
        self.flat(g1, s1, s2, s3, ans, ba)
        self.nar("A charging capacitor shows why the new term is needed. A current flows in the wires and charge builds up on the plates. Draw a loop around the wire, where the magnetic field circles. Stretch a flat surface across the loop, and the current pierces it. Stretch a bulging surface instead, passing between the plates, and no charge crosses it. The loop integral of H cannot depend on which surface we pick. Between the plates the field D is growing. Its rate of change, integrated over the bulging surface, equals the rate of change of the plate charge. That is exactly the current, so both surfaces agree.",
                 [FadeIn(h), Create(wl), Create(wr), FadeIn(p1), FadeIn(p2)],
                 [FadeIn(J), Create(Es[0])],
                 [Create(loop), FadeIn(g1)],
                 [FadeIn(flat), FadeIn(s1)],
                 [FadeOut(flat), FadeIn(bag), FadeIn(s2)] + self.go(3.5, 70, -40),
                 self.go(4.0, 75, -105),
                 [Create(Es[1]), Create(Es[2]), Create(Es[3]), Create(Es[4])] + self.go(2.5, 70, -62),
                 [FadeIn(s3), FadeIn(ans)],
                 Create(ba))

    def sc13_set(self):
        h = ttl("The Maxwell equations")
        a = E(r"\nabla\cdot\mathbf{D}=\rho", (-4.0, 1.7), 40)
        b = E(r"\nabla\times\mathbf{H}=\mathbf{J}+\frac{\partial\mathbf{D}}{\partial t}", (0.8, 1.7), 40)
        c = E(r"\nabla\cdot\mathbf{B}=0", (-4.0, 0.1), 40)
        d = E(r"\nabla\times\mathbf{E}+\frac{\partial\mathbf{B}}{\partial t}=0", (0.8, 0.1), 40)
        bx = box(VGroup(a, b, c, d), GLD)
        t = N("Maxwell, 1865", (5.0, 0.9), GLD, 22, 3)
        f = E(r"+\quad\mathbf{F}=q(\mathbf{E}+\mathbf{v}\times\mathbf{B})\quad+\quad\text{Newton's second law}", (0.0, -1.5), 30, 11)
        t1 = N("a complete classical description of charged particles and fields", (0.0, -2.35), GF, 22, 13)
        t2 = N("without the displacement current: no radiation, no light waves", (0.0, -3.25), GLD, 22, 13)
        self.nar("With this change, here is the full set. The divergence of D equals rho, and the curl of H equals J plus the rate of change of D. The divergence of B is zero, and the curl of E plus the rate of change of B is zero. These four are the Maxwell equations. Add the Lorentz force and Newton's second law, and we have a complete classical account of charged particles and fields. The new term matters most for rapidly changing fields. Without it there would be no electromagnetic radiation. Maxwell's prediction that light is an electromagnetic wave drove much of the research of the late nineteenth century.",
                 FadeIn(h),
                 [FadeIn(a), FadeIn(b)],
                 [FadeIn(c), FadeIn(d)],
                 [Create(bx), FadeIn(t)],
                 FadeIn(f),
                 FadeIn(t1),
                 b.animate.set_color(GLD),
                 FadeIn(t2),
                 still())

    # ---------------------------------------------------------------- 6.2
    def sc20_potentials(self):
        self.look(62, -80, at=(-4.2, -1.1))
        h = self.fix(ttl("Vector and scalar potentials"))
        t0 = N("8 coupled first order equations for the components of E and B", (0, 2.6), WHITE, 22, 12)
        l1 = E(r"\nabla\cdot\mathbf{B}=0\ \Rightarrow\ \mathbf{B}=\nabla\times\mathbf{A}", (2.8, 1.6), 36, 7)
        l2 = E(r"\nabla\times\mathbf{E}+\frac{\partial}{\partial t}(\nabla\times\mathbf{A})=0", (2.8, 0.4), 34, 7)
        l3 = E(r"\nabla\times\left(\mathbf{E}+\frac{\partial\mathbf{A}}{\partial t}\right)=0", (2.8, -0.75), 36, 7)
        l4 = E(r"\mathbf{E}+\frac{\partial\mathbf{A}}{\partial t}=-\nabla\Phi", (2.8, -1.9), 36, 7)
        l5 = E(r"\mathbf{E}=-\nabla\Phi-\frac{\partial\mathbf{A}}{\partial t}", (2.8, -3.0), 38, 7)
        s, A0 = 0.7, 1.5
        Az = lambda r: A0 * np.exp(-r * r / (2 * s * s))
        hill = key(surf(lambda r, p: (r * np.cos(p), r * np.sin(p), Az(r)), (0.001, 2.0), (0, TAU), PUR, 0.35, (10, 24), 0.8, 0.6))
        Bm = lambda r: r / s ** 2 * Az(r)  # B_phi = -dA_z/drho
        top = Bm(s)
        swirl = VGroup()
        for r, n in ((0.5, 6), (1.05, 10), (1.65, 12)):
            L = 0.75 * Bm(r) / top
            swirl.add(ring3((0, 0, 0), r, col=BC, w=1.5, op=0.45))
            for a in np.linspace(0, TAU, n, endpoint=False):
                p, u = V(r * np.cos(a), r * np.sin(a), 0), V(-np.sin(a), np.cos(a), 0)
                swirl.add(arrow3(p - u * L / 2, p + u * L / 2, BC, 4, 0.15))
        key(swirl)
        lab = N("height: A out of the plane; arrows: B, computed from its slope", (-4.1, -3.4), GREY_B, 20, 5.2)
        b5, b1 = box(l5, PHI), box(l1, PUR)
        self.flat(t0, l1, l2, l3, l4, l5, lab, b5, b1)
        self.nar("As they stand, the Maxwell equations couple the components of E and B through first order derivatives. In simple cases they can be solved directly. Often it is better to introduce potentials, which give fewer equations of second order and satisfy some Maxwell equations automatically. Since the divergence of B is zero, B can be written as the curl of a vector potential A. Put this into Faraday's law. Space and time derivatives commute, so the whole left side is one curl. A field with zero curl is the gradient of a scalar. So E plus the rate of change of A equals minus the gradient of the scalar potential Phi. In other words, E is minus the gradient of Phi, minus the time derivative of A. With B and E defined this way, the two equations without sources hold identically. What Phi and A actually do is decided by the two equations with sources.",
                 [FadeIn(h), FadeIn(t0)],
                 still(),
                 [Create(hill)],
                 [FadeIn(l1), Create(swirl), FadeIn(lab)],
                 [FadeIn(l2)] + self.go(3.0, 50, -60),
                 [FadeIn(l3)],
                 self.go(4.0, 25, -90),
                 [FadeIn(l4)] + self.go(2.0, 62, -100),
                 [FadeIn(l5), Create(b5)],
                 Create(b1),
                 still())

    def sc21_inhom(self):
        h = ttl("The equations with sources, in vacuum")
        a0 = E(r"\nabla\cdot\mathbf{E}=\frac{\rho}{\epsilon_0}", (-4.3, 2.3), 34)
        a1 = E(r"-\nabla^2\Phi-\frac{\partial}{\partial t}(\nabla\cdot\mathbf{A})=\frac{\rho}{\epsilon_0}", (2.0, 2.3), 34)
        r1 = E(r"\nabla^2\Phi+\frac{\partial}{\partial t}(\nabla\cdot\mathbf{A})=-\rho/\epsilon_0", (0, 1.15), 34, 11)
        b0 = E(r"\nabla\times(\nabla\times\mathbf{A})=\mu_0\mathbf{J}+\frac{1}{c^2}\frac{\partial}{\partial t}\left(-\nabla\Phi-\frac{\partial\mathbf{A}}{\partial t}\right)", (0, -0.1), 34, 11)
        b1 = E(r"\nabla\times(\nabla\times\mathbf{A})=\nabla(\nabla\cdot\mathbf{A})-\nabla^2\mathbf{A}", (0, -1.35), 32, 11)
        r2 = E(r"\nabla^2\mathbf{A}-\frac{1}{c^2}\frac{\partial^2\mathbf{A}}{\partial t^2}-\nabla\left(\nabla\cdot\mathbf{A}+\frac{1}{c^2}\frac{\partial\Phi}{\partial t}\right)=-\mu_0\mathbf{J}", (0, -2.55), 34, 11.5)
        t = N("four Maxwell equations have become two, still coupled", (0, -3.5), GLD, 22, 11)
        self.nar("Restrict attention to the vacuum form. Start with Gauss's law. Substituting E in terms of the potentials gives the Laplacian of Phi and the time derivative of the divergence of A. Rearranged, this is one scalar equation. Next take the curl of B equation. The left side is the curl of the curl of A, and the right side has J and the rate of change of E. Use the identity for a double curl, a gradient of the divergence minus the Laplacian. Collect the terms, and group the two pieces inside a single gradient. The four Maxwell equations have become two equations. But Phi and A still appear in both.",
                 [FadeIn(h), FadeIn(a0)],
                 still(),
                 FadeIn(a1),
                 [FadeIn(r1), Create(box(r1, PHI))],
                 FadeIn(b0),
                 still(),
                 FadeIn(b1),
                 [FadeIn(r2), Create(box(r2, PUR))],
                 FadeIn(t),
                 still())

    def sc22_gauge(self):
        self.look(64, -65, at=(-4.2, 0.0), zoom=0.86)
        h = self.fix(ttl("Gauge freedom and the Lorenz condition"))
        chi = lambda x, y: np.sin(1.3 * x) * np.cos(1.1 * y) + 0.2 * x
        k, z0 = 0.75, -1.7
        sheet = key(surf(lambda x, y: (x, y, k * chi(x, y)), (-1.9, 1.9), (-1.9, 1.9), GF, 0.25, (16, 16), 0.5, 0.35))
        xs = np.linspace(-1.9, 1.9, 90)
        gen = contourpy.contour_generator(xs, xs, chi(*np.meshgrid(xs, xs)))
        cs = VGroup()
        for lv in np.linspace(-0.9, 0.9, 7):
            for ln in gen.lines(lv):
                if len(ln) > 4:
                    cs.add(path3([(x, y, k * lv + 0.02) for x, y in ln[::3]] + [(ln[-1][0], ln[-1][1], k * lv + 0.02)], WHITE, 2.5))
        ar = VGroup()
        for x in np.linspace(-1.6, 1.6, 6):
            for y in np.linspace(-1.6, 1.6, 6):
                g = V(1.3 * np.cos(1.3 * x) * np.cos(1.1 * y) + 0.2, -1.1 * np.sin(1.3 * x) * np.sin(1.1 * y), 0)
                m = np.linalg.norm(g)
                if m > 0.15:
                    d = g / m * 0.52 * min(1.0, (m / 1.5) ** 0.5)
                    ar.add(arrow3(V(x, y, z0) - d / 2, V(x, y, z0) + d / 2, PUR, 3.5, 0.14))
        key(ar)
        lab = N("height: Λ; below: its gradient", (-4.4, -3.2), GF, 20, 4.6)
        a1 = E(r"\mathbf{A}\to\mathbf{A}'=\mathbf{A}+\nabla\Lambda", (2.6, 2.4), 36)
        t1 = N("B unchanged: curl of a gradient is zero", (2.6, 1.65), GREY_B, 20, 7)
        a2 = E(r"\Phi\to\Phi'=\Phi-\frac{\partial\Lambda}{\partial t}", (2.6, 0.75), 36)
        a3 = E(r"\nabla\cdot\mathbf{A}+\frac{1}{c^2}\frac{\partial\Phi}{\partial t}=0", (2.6, -0.45), 36)
        t3 = N("Lorenz condition (1867)", (2.6, -1.2), GLD, 22)
        w1 = E(r"\nabla^2\Phi-\frac{1}{c^2}\frac{\partial^2\Phi}{\partial t^2}=-\rho/\epsilon_0", (2.6, -2.05), 34)
        w2 = E(r"\nabla^2\mathbf{A}-\frac{1}{c^2}\frac{\partial^2\mathbf{A}}{\partial t^2}=-\mu_0\mathbf{J}", (2.6, -3.15), 34)
        b3, bw = box(a3, GLD), box(VGroup(w1, w2), GF)
        self.flat(lab, a1, t1, a2, a3, t3, w1, w2, b3, bw)
        self.nar("The way out is to use the freedom in the potentials. Since B is a curl, we may add the gradient of any scalar function Lambda to A. The magnetic field does not change. For E to stay the same as well, Phi must lose the time derivative of Lambda at the same moment. With this freedom we may choose potentials that obey the Lorenz condition. It links the divergence of A to the time derivative of Phi. Then the coupled pair splits apart. Phi obeys a wave equation whose source is the charge density. A obeys a wave equation whose source is the current density. These two, together with the Lorenz condition, are equivalent to the Maxwell equations in vacuum.",
                 [FadeIn(h), FadeIn(sheet), Create(cs)],
                 [FadeIn(a1), FadeIn(ar), FadeIn(lab)],
                 [FadeIn(t1)] + self.go(3.0, 55, -95),
                 [FadeIn(a2)],
                 [FadeIn(a3)] + self.go(3.0, 70, -50),
                 FadeIn(t3),
                 Create(b3),
                 [FadeIn(w1)],
                 [FadeIn(w2)],
                 Create(bw))

    # ---------------------------------------------------------------- 6.3
    def sc30_lorenz(self):
        h = ttl("Can the Lorenz condition always be met?")
        a1 = E(r"\nabla\cdot\mathbf{A}+\frac{1}{c^2}\frac{\partial\Phi}{\partial t}\neq0\quad\text{(suppose)}", (0, 2.4), 34, 9)
        a2 = E(r"\nabla\cdot\mathbf{A}'+\frac{1}{c^2}\frac{\partial\Phi'}{\partial t}=0=\nabla\cdot\mathbf{A}+\frac{1}{c^2}\frac{\partial\Phi}{\partial t}+\nabla^2\Lambda-\frac{1}{c^2}\frac{\partial^2\Lambda}{\partial t^2}", (0, 1.1), 34, 12)
        a3 = E(r"\nabla^2\Lambda-\frac{1}{c^2}\frac{\partial^2\Lambda}{\partial t^2}=-\left(\nabla\cdot\mathbf{A}+\frac{1}{c^2}\frac{\partial\Phi}{\partial t}\right)", (0, -0.3), 36, 11.5)
        t1 = N("a wave equation with a known source: it has a solution", (0, -1.3), GF, 24, 11)
        a4 = E(r"\text{restricted gauge: }\ \nabla^2\Lambda-\frac{1}{c^2}\frac{\partial^2\Lambda}{\partial t^2}=0", (0, -2.3), 34, 11)
        t2 = N("Lorenz gauge: treats Φ and A alike, and is independent of the coordinate system (relativity)", (0, -3.3), GLD, 20, 12)
        om, say = self.ask("Can we always do that?", "thinking", at=(5.9, -2.9))
        self.nar("The change of potentials is called a gauge transformation, and the fields being unchanged is gauge invariance. But can we always satisfy the Lorenz condition? Suppose some potentials obey the two coupled equations but do not satisfy it. Transform them, and demand that the new pair does. This asks that Lambda obey a wave equation whose source is the old violation. Such an equation can be solved, so a suitable Lambda exists. There is still some freedom left. If Lambda obeys the wave equation with no source, the transformation keeps the Lorenz condition. All potentials related in this restricted way belong to the Lorenz gauge. It is popular because it gives wave equations that treat Phi and A alike. It also does not depend on the choice of coordinates, so it fits naturally into special relativity.",
                 [FadeIn(h)],
                 [FadeIn(om), FadeIn(say)],
                 FadeIn(a1),
                 FadeIn(a2),
                 [FadeIn(a3), Create(box(a3, GLD)), FadeOut(om), FadeOut(say)],
                 FadeIn(t1),
                 still(),
                 FadeIn(a4),
                 Create(box(a4, GF)),
                 FadeIn(t2),
                 still())

    def sc31_coulomb(self):
        self.look(68, -75, at=(3.6, -0.8))
        h = self.fix(ttl("Coulomb gauge"))
        a1 = E(r"\nabla\cdot\mathbf{A}=0", (-3.3, 2.3), 40)
        a2 = E(r"\nabla^2\Phi=-\rho/\epsilon_0", (-3.3, 1.2), 40)
        a3 = E(r"\Phi(\mathbf{x},t)=\frac{1}{4\pi\epsilon_0}\int\frac{\rho(\mathbf{x}',t)}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", (-3.3, -0.25), 36, 6.4)
        t3 = N("instantaneous Coulomb potential: same time t", (-3.3, -1.5), GLD, 22, 6)
        a4 = E(r"\nabla^2\mathbf{A}-\frac{1}{c^2}\frac{\partial^2\mathbf{A}}{\partial t^2}=-\mu_0\mathbf{J}+\frac{1}{c^2}\nabla\frac{\partial\Phi}{\partial t}", (-3.3, -2.8), 34, 6.6)
        Y = ValueTracker(-0.8)
        phi = lambda x, y: 0.75 / np.sqrt(x * x + (y - Y.get_value()) ** 2 + 0.16)  # core rounded off

        def sheet():
            return surf(lambda x, y: (x, y, phi(x, y)), (-2.2, 2.2), (-2.2, 2.2), PHI, 0.3, (16, 16), 0.6, 0.55)

        sf = key(always_redraw(sheet))
        s = always_redraw(lambda: Dot3D(V(0, Y.get_value(), 0), radius=0.14, color=REDc, resolution=(6, 8)))
        P = V(1.7, -1.5, 0)
        pin = always_redraw(lambda: VGroup(line3(P, P + V(0, 0, phi(P[0], P[1])), WHITE, 4),
                                           cloud3([P + V(0, 0, phi(P[0], P[1]))], WHITE, 14, 1.0)))
        tp = N("white post: Φ at one far point", (5.4, -3.0), GREY_B, 20, 3.4)
        tm = N("move the charge: Φ changes everywhere at once", (3.5, 2.3), PHI, 20, 6)
        self.flat(a1, a2, a3, t3, a4, tp, tm)
        self.nar("A second useful choice is the Coulomb gauge, also called the radiation or transverse gauge. Here the divergence of A is zero. Then the first coupled equation becomes Poisson's equation for Phi. Its solution is the Coulomb integral over the charge density at the very same time. So the scalar potential is just the instantaneous Coulomb potential, which explains the name. Move the charge, and Phi changes at every distance at once. The vector potential still obeys a wave equation, but with an extra source term containing Phi.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(s), FadeIn(sf), FadeIn(pin), FadeIn(tp)],
                 FadeIn(t3),
                 [cont(ApplyMethod(Y.set_value, 1.0), 3.5), FadeIn(tm)],
                 [FadeIn(a4), cont(ApplyMethod(Y.set_value, -0.3), 3.0)])
        for m in (sf, s, pin):
            m.clear_updaters()

    def sc32_split(self):
        h = ttl("Splitting the current")
        a0 = E(r"\mathbf{J}=\mathbf{J}_l+\mathbf{J}_t,\quad\nabla\times\mathbf{J}_l=0,\quad\nabla\cdot\mathbf{J}_t=0", (0, 2.45), 34, 12)
        a1 = E(r"\nabla^2\frac{1}{|\mathbf{x}-\mathbf{x}'|}=-4\pi\delta(\mathbf{x}-\mathbf{x}')\ \Rightarrow\ \mathbf{J}=-\frac{1}{4\pi}\nabla^2\int\frac{\mathbf{J}'}{R}\,d^3x'", (0, 1.25), 32, 12)
        a2 = E(r"\nabla\times(\nabla\times\mathbf{V})=\nabla(\nabla\cdot\mathbf{V})-\nabla^2\mathbf{V}", (0, 0.1), 32, 10)
        a3 = E(r"\mathbf{J}_l=-\frac{1}{4\pi}\nabla\int\frac{\nabla'\cdot\mathbf{J}'}{R}\,d^3x'", (-3.4, -1.3), 34, 6.4)
        a4 = E(r"\mathbf{J}_t=\frac{1}{4\pi}\nabla\times\nabla\times\int\frac{\mathbf{J}'}{R}\,d^3x'", (3.4, -1.3), 34, 6.4)
        t1 = N("longitudinal (irrotational)", (-3.4, -2.6), RHO, 22)
        t2 = N("transverse (solenoidal)", (3.4, -2.6), GF, 22)
        t3 = N("R = |x - x'|,  J' = J(x')", (0, -3.35), GREY_B, 20, 9)
        self.nar("That extra term has a neat interpretation. Any vector field can be written as a sum of two parts. The longitudinal part has no curl, and the transverse part has no divergence. To build them for J, start from the fact that the Laplacian of one over R is a delta function. So J equals minus one over four pi times the Laplacian of the integral of J over R. Now use the double curl identity to trade the Laplacian for a curl of a curl and a gradient of a divergence. The gradient piece, after moving the derivative onto J inside the integral, is the longitudinal current. The curl piece is the transverse current.",
                 [FadeIn(h)],
                 FadeIn(a0),
                 still(),
                 [FadeIn(a1), FadeIn(t3)],
                 still(),
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(t1)],
                 [FadeIn(a4), FadeIn(t2)])

    def sc33_splitpic(self):
        h = ttl("Only the transverse current drives A")
        e1 = E(r"\frac{1}{c^2}\nabla\frac{\partial\Phi}{\partial t}=\mu_0\mathbf{J}_l", (0, 2.45), 34, 9)
        e2 = E(r"\nabla^2\mathbf{A}-\frac{1}{c^2}\frac{\partial^2\mathbf{A}}{\partial t^2}=-\mu_0\mathbf{J}_t", (0, 1.4), 34, 10)
        # localised current J = x-hat * gaussian ; J_l computed from the Coulomb field of its divergence
        s2 = 0.35
        def J(x, y):
            return np.array([np.exp(-(x * x + y * y) / (2 * s2 ** 2)), 0.0])
        xs = np.linspace(-2.0, 2.0, 81)
        XX, YY = np.meshgrid(xs, xs)
        dA = (xs[1] - xs[0]) ** 2
        div = -XX / s2 ** 2 * np.exp(-(XX ** 2 + YY ** 2) / (2 * s2 ** 2))
        def Jl(x, y):
            dx, dy = x - XX, y - YY
            r2 = dx * dx + dy * dy + 0.01
            return np.array([np.sum(div * dx / r2), np.sum(div * dy / r2)]) * dA / (2 * np.pi)
        def panel(cx, F, col):
            return grid_field(lambda x, y: F(x - cx, y + 1.25), (cx - 1.65, cx + 1.65), (-2.65, 0.15), 9, 8, col, 0.36, scale=0.8)
        p1 = panel(-4.6, J, WHITE)
        p2 = panel(0.0, Jl, RHO)
        p3 = panel(4.6, lambda x, y: J(x, y) - Jl(x, y), GF)
        l1 = N("J, localised", (-4.6, -3.2), WHITE, 20, 3)
        l2 = N("longitudinal part", (0.0, -3.2), RHO, 20, 3.6)
        l3 = N("transverse part", (4.6, -3.2), GF, 20, 3.6)
        self.nar("Now use continuity and the Coulomb integral for Phi. The extra term is exactly mu zero times the longitudinal current. It cancels that part of J, so A is driven by the transverse current alone. Here is a computed example in a plane. Take a current in a small blob, all pointing to the right. Its longitudinal part is a dipole pattern that reaches far outside the blob. The transverse part is what remains. So even when J is confined to a small region, the transverse current extends over all space.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 [FadeIn(e2), Create(box(e2, GF))],
                 still(),
                 [FadeIn(p1), FadeIn(l1)],
                 [FadeIn(p2), FadeIn(l2)],
                 [FadeIn(p3), FadeIn(l3)],
                 still())

    def sc34_causal(self):
        h = ttl("Radiation gauge, and a puzzle about speed")
        a1 = E(r"\text{no sources: }\ \Phi=0,\quad\nabla^2\mathbf{A}-\frac{1}{c^2}\frac{\partial^2\mathbf{A}}{\partial t^2}=0", (0, 2.4), 34, 11)
        a2 = E(r"\mathbf{E}=-\frac{\partial\mathbf{A}}{\partial t},\qquad\mathbf{B}=\nabla\times\mathbf{A}", (0, 1.25), 36, 10)
        s = q((-4.6, -1.4), 1, 0.2)
        c1 = VGroup(*[Circle(radius=r, color=PHI, stroke_width=4).move_to(P2(-4.6, -1.4)) for r in (0.6, 1.25, 1.9)])
        c2 = Circle(radius=0.3, color=EC, stroke_width=4).move_to(P2(-4.6, -1.4))
        t1 = N("Φ: responds at once, everywhere", (1.6, -0.2), PHI, 22, 7)
        t2 = N("A: obeys a wave equation, speed c", (1.6, -1.1), EC, 22, 7)
        t3 = N("only E and B are observable, and together they arrive with speed c", (1.6, -2.2), GLD, 22, 7.6)
        t4 = N("transverse current is itself spread over all space", (1.6, -3.3), GREY_B, 20, 8)
        om, say = self.ask("Wait!", "surprised", at=(6.15, -3.2), size=0.45)
        self.nar("The radiation fields far from the sources come from A alone, while the instantaneous Coulomb potential matters only near the charges. This gauge is very useful in quantum electrodynamics, where only the vector potential needs to be quantised. It is also common when there are no sources. Then Phi is zero, A obeys the wave equation with no source, and the fields follow from A alone. But there is a puzzle. Disturbances travel at a finite speed, yet Phi here responds everywhere instantly. The vector potential, in contrast, travels with speed c. The first answer is that potentials are not what we measure, only the fields. A second point is that the transverse current driving A is itself spread over all space.",
                 [FadeIn(h), FadeIn(s)],
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 [FadeIn(t1), FadeIn(c1), FadeIn(om), FadeIn(say)],
                 still(),
                 [FadeIn(t2), cont(c2.animate.scale(5), 3.5)],
                 [FadeIn(t3), FadeOut(om), FadeOut(say)],
                 FadeIn(t4))

    # ---------------------------------------------------------------- 6.4
    def sc40_structure(self):
        h = ttl("Green functions for the wave equation")
        a0 = E(r"\nabla^2\Psi-\frac{1}{c^2}\frac{\partial^2\Psi}{\partial t^2}=-4\pi f(\mathbf{x},t)", (0, 2.4), 36, 11)
        t0 = N("f: known source. c: wave speed in a medium without dispersion", (0, 1.55), GREY_B, 22, 11)
        a1 = E(r"\Psi(\mathbf{x},t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\Psi(\mathbf{x},\omega)\,e^{-i\omega t}\,d\omega", (-3.4, 0.4), 34, 6.4)
        a2 = E(r"\Psi(\mathbf{x},\omega)=\int_{-\infty}^{\infty}\Psi(\mathbf{x},t)\,e^{i\omega t}\,dt", (3.4, 0.4), 34, 6.4)
        t1 = N("same pair for f", (0, -0.6), GREY_B, 20, 4)
        a3 = E(r"\frac{\partial^2}{\partial t^2}\ \to\ -\omega^2", (-3.6, -1.7), 36)
        a4 = E(r"(\nabla^2+k^2)\,\Psi(\mathbf{x},\omega)=-4\pi f(\mathbf{x},\omega)", (2.7, -1.7), 36, 7)
        a5 = E(r"k=\omega/c", (-3.6, -2.9), 36)
        t5 = N("inhomogeneous Helmholtz equation; Poisson when k = 0", (2.7, -2.9), GLD, 22, 7.4)
        self.nar("The wave equations for Phi, for A, and for the transverse case all share one structure. There is a wave operator on the left and a known source f on the right. To solve it we look for a Green function, just as in electrostatics. Take the simple case with no boundary surfaces. The time dependence is removed by a Fourier transform in frequency. Each function is a superposition of e to the minus i omega t, with an inverse transform that gives its frequency components. Two time derivatives then become a factor of minus omega squared. So for each frequency we get the inhomogeneous Helmholtz equation. Here k is omega over c, the wave number. In this form we could even let k depend on omega in a dispersive way, although causality restricts how. When k is zero it is the Poisson equation again.",
                 [FadeIn(h), FadeIn(a0)],
                 FadeIn(t0),
                 still(),
                 still(),
                 FadeIn(a1),
                 [FadeIn(a2), FadeIn(t1)],
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 still(),
                 FadeIn(t5))

    def sc41_helmholtz(self):
        h = ttl("The Green function at one frequency")
        a0 = E(r"(\nabla^2+k^2)\,G_k(\mathbf{x},\mathbf{x}')=-4\pi\,\delta(\mathbf{x}-\mathbf{x}')", (0, 2.45), 36, 10)
        t0 = N("no boundaries: G depends only on R = |x - x'|", (0, 1.65), GREY_B, 22, 11)
        a1 = E(r"\frac{1}{R}\frac{d^2}{dR^2}(RG_k)+k^2G_k=-4\pi\delta(\mathbf{R})", (-3.4, 0.55), 34, 6.6)
        a2 = E(r"R>0:\quad\frac{d^2}{dR^2}(RG_k)+k^2(RG_k)=0", (-3.4, -0.65), 34, 6.6)
        a3 = E(r"RG_k=Ae^{ikR}+Be^{-ikR}", (-3.4, -1.8), 36)
        a4 = E(r"\lim_{kR\to0}G_k=\frac{1}{R}\ \Rightarrow\ A+B=1", (-3.4, -3.0), 34, 6.4)
        a5 = E(r"G_k=A\,G_k^{(+)}+B\,G_k^{(-)}", (3.6, 0.4), 36, 6)
        a6 = E(r"G_k^{(\pm)}=\frac{e^{\pm ikR}}{R}", (3.6, -1.1), 44)
        t6 = N("two basic solutions", (3.6, -2.3), GLD, 22, 4)
        self.nar("So we need the Green function of the Helmholtz operator, whose source is a single point. With no boundaries, it can depend only on the separation, and by symmetry only on the distance R. Writing the Laplacian in spherical coordinates gives an ordinary differential equation in R. Away from the origin, R times G obeys the equation of a simple oscillator. So R times G is a mix of e to the plus i k R and e to the minus i k R. The delta function acts only at the origin. There k R is tiny, the equation reduces to Poisson's, and G must behave as one over R. That normalisation requires A plus B to equal one. So the general solution combines two basic ones. They are e to the plus or minus i k R, divided by R.",
                 [FadeIn(h), FadeIn(a0)],
                 FadeIn(t0),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 [FadeIn(a6), FadeIn(t6), Create(box(a6, GF))])

    def sc42_waves(self):
        self.look(58, -90, at=(0.0, -0.7))
        h = self.fix(ttl("Outgoing and incoming spherical waves"))
        T = ValueTracker(0.0)
        lam = 1.1

        def wave(cx, sgn, col):
            def make():
                t = T.get_value()

                def f(R, p):  # Re of exp(+-ikR - i omega t)/R on a plane through the source
                    z = 0.42 * np.cos(TAU / lam * (R - sgn * t)) / R
                    return (cx + R * np.cos(p), R * np.sin(p), z)

                return surf(f, (0.4, 2.7), (0, TAU), col, 0.4, (16, 22), 0.5, 0.5)
            return always_redraw(make)

        r1, r2 = wave(-3.5, 1, GF), wave(3.5, -1, REDc)
        t1 = E(r"\frac{e^{i(kR-\omega t)}}{R}", (-3.5, 2.25), 36)
        t2 = E(r"\frac{e^{-i(kR+\omega t)}}{R}", (3.5, 2.25), 36)
        l1 = N("diverging wave, leaves the source", (-3.5, -3.15), GF, 22, 6)
        l2 = N("converging wave, closes on the source", (3.5, -3.15), REDc, 20, 6.6)
        note = N("height: the wave on a plane through the source, centre cut out", (0, -3.65), GREY_B, 20, 12)
        d1 = Dot3D(V(-3.5, 0, 0), radius=0.12, color=WHITE, resolution=(6, 8))
        d2 = Dot3D(V(3.5, 0, 0), radius=0.12, color=WHITE, resolution=(6, 8))
        self.flat(t1, t2, l1, l2, note)
        self.add(r1, r2)
        self.nar("Attach the time factor e to the minus i omega t. The first solution is a spherical wave that spreads outward from the origin. The second is a spherical wave that converges on it. Which mix we need depends on conditions in time, not in space. If the source is silent until some moment and then starts, the outgoing wave is the natural choice. That choice is correct and convenient, but not the only one. With suitable conditions on the wave at boundary times, the incoming solution can describe the same source. To see the difference in time, we rebuild the time dependent Green functions.",
                 [FadeIn(h), FadeIn(d1), FadeIn(d2), FadeIn(t1), FadeIn(t2), FadeIn(note)],
                 [FadeIn(l1), cont(ApplyMethod(T.increment_value, 2.2), 4.0)],
                 [FadeIn(l2), cont(ApplyMethod(T.increment_value, 2.2), 4.0)],
                 cont(ApplyMethod(T.increment_value, 2.2), 4.0),
                 [cont(ApplyMethod(T.increment_value, 1.6), 3.0)] + self.go(3.0, 70, -90),
                 still(),
                 [cont(ApplyMethod(T.increment_value, 1.6), 3.0)] + self.go(3.0, 50, -90),
                 still())
        r1.clear_updaters()
        r2.clear_updaters()

    def sc43_time(self):
        h = ttl("Time dependent Green functions")
        a0 = E(r"\left(\nabla_x^2-\frac{1}{c^2}\frac{\partial^2}{\partial t^2}\right)G^{(\pm)}=-4\pi\,\delta(\mathbf{x}-\mathbf{x}')\,\delta(t-t')", (0, 2.4), 34, 11)
        a1 = E(r"\text{Fourier transform of the source: }\ -4\pi\,\delta(\mathbf{x}-\mathbf{x}')\,e^{i\omega t'}", (0, 1.25), 30, 11)
        a2 = E(r"\text{solution: }\ G_k^{(\pm)}(R)\,e^{i\omega t'}", (0, 0.35), 32, 9)
        a3 = E(r"G^{(\pm)}(R,\tau)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\frac{e^{\pm ikR}}{R}\,e^{-i\omega\tau}\,d\omega,\qquad\tau=t-t'", (0, -0.75), 32, 11)
        a4 = E(r"k=\frac{\omega}{c}:\qquad G^{(\pm)}=\frac{1}{R}\,\delta\left(\tau\mp\frac{R}{c}\right)", (0, -2.0), 36, 10)
        a5 = E(r"G^{(\pm)}(\mathbf{x},t;\mathbf{x}',t')=\frac{\delta\left(t'-\left[t\mp\frac{|\mathbf{x}-\mathbf{x}'|}{c}\right]\right)}{|\mathbf{x}-\mathbf{x}'|}", (0, -3.25), 32, 10)
        self.nar("The time dependent Green function has a source that is a point in space and an instant in time. Its Fourier transform in time is a delta function in space, times e to the i omega t prime. So the solution at each frequency is the Helmholtz Green function times the same phase. Transforming back gives an integral over frequency that depends only on R and on tau, the time difference. So in infinite space only the separation and the elapsed time matter. Without dispersion, k is omega over c, and the integral is just a delta function. Written out in full, it picks a single source time.",
                 [FadeIn(h), FadeIn(a0)],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 [FadeIn(a4), Create(box(a4, GF))],
                 FadeIn(a5))

    def sc44_cone(self):
        self.look(75, -80, at=(-3.6, -0.5))
        h = self.fix(ttl("Retarded and advanced"))
        H = 2.1
        ax = VGroup(arrow3((-2.6, 0, 0), (2.7, 0, 0), GREY_B, 2.5), arrow3((0, -2.6, 0), (0, 2.7, 0), GREY_B, 2.5),
                    arrow3((0, 0, -2.5), (0, 0, 2.7), GREY_B, 2.5))
        lx = self.face(Text("x'", font_size=28, color=GREY_B).move_to(V(2.95, 0, 0)))
        ly = self.face(Text("y'", font_size=28, color=GREY_B).move_to(V(0, 3.1, 0)))
        lt = self.face(Text("t'", font_size=28, color=GREY_B).move_to(V(0.3, 0, 2.65)))
        obs = Dot3D(ORIGIN, radius=0.12, color=WHITE, resolution=(6, 8))
        lo = N("apex: observer (x, t)", (-5.2, 2.3), WHITE, 20, 4.4)
        ret = key(surf(lambda r, p: (r * np.cos(p), r * np.sin(p), -r), (0.001, H), (0, TAU), GF, 0.22, (6, 20), 0.8, 0.6))
        adv = key(surf(lambda r, p: (r * np.cos(p), r * np.sin(p), r), (0.001, H), (0, TAU), REDc, 0.18, (6, 20), 0.8, 0.5))
        p0 = V(1.5 * np.cos(-1.0), 1.5 * np.sin(-1.0), -1.5)
        src = Dot3D(p0, radius=0.13, color=RHO, resolution=(6, 8))
        sig = arrow3(p0, p0 * 0.07, RHO, 5)
        a1 = E(r"t'=t-\frac{R}{c}", (3.4, 1.9), 40)
        t1 = N("retarded: cause at an earlier time, R/c for travel", (3.4, 0.9), GF, 22, 6.2)
        a2 = E(r"t'=t+\frac{R}{c}", (3.4, -0.5), 40)
        t2 = N("advanced: source time later than the observation", (3.4, -1.5), REDc, 22, 6.2)
        t3 = E(r"\Psi^{(\pm)}(\mathbf{x},t)=\iint G^{(\pm)}f(\mathbf{x}',t')\,d^3x'\,dt'", (3.4, -2.8), 32, 6.4)
        b1 = box(a1, GF)
        self.flat(lo, a1, t1, a2, t2, t3, b1)
        self.nar("The delta function shows which source events reach an observer. Draw two space directions flat and source time upward, with the observer at the apex. For the plus sign, the source time is the observation time minus R over c. So an effect seen at x and t is caused by the source a distance R away at an earlier, retarded time. The delay is exactly the travel time of the disturbance. This is the retarded Green function, which expresses causality. The minus sign gives the advanced Green function, which looks to the future of the observer. Either one, integrated against the source, gives a particular solution of the wave equation.",
                 [FadeIn(h), Create(ax), FadeIn(lx), FadeIn(ly), FadeIn(lt), FadeIn(obs), FadeIn(lo)],
                 [FadeIn(a1), FadeIn(ret)],
                 [FadeIn(src), cont(Create(sig), 2.0)],
                 [FadeIn(t1)] + self.go(4.0, 72, -40),
                 Create(b1),
                 [FadeIn(a2), FadeIn(adv)] + self.go(3.0, 70, -65),
                 [FadeIn(t2)] + self.go(4.0, 82, -90),
                 FadeIn(t3))

    def sc45_inout(self):
        h = ttl("Adding the free waves: in and out")
        a1 = E(r"\Psi=\Psi_{\rm in}+\iint G^{(+)}f\,d^3x'\,dt'", (0, 2.4), 36, 10)
        a2 = E(r"\Psi=\Psi_{\rm out}+\iint G^{(-)}f\,d^3x'\,dt'", (0, 1.25), 36, 10)
        ax = arr(P2(-6.3, -1.2), P2(6.3, -1.2), GREY_B, 3, 0.16)
        on = Rectangle(width=1.8, height=0.5, color=RHO, stroke_width=3).set_fill(RHO, 0.4).move_to(P2(0, -0.95))
        ton = N("source on, finite interval near t' = 0", (0, -0.2), RHO, 20, 6)
        win = plot(lambda t: (t, -1.2 + 0.45 * np.exp(-((t + 3.8) / 1.0) ** 2) * np.sin(7 * t)), -6.0, -1.6, GF, 200, 4)
        wout = plot(lambda t: (t, -1.2 + 0.45 * np.exp(-((t - 3.8) / 1.0) ** 2) * np.sin(7 * t)), 1.6, 6.0, REDc, 200, 4)
        li = N("given wave at very early times", (-3.8, -2.0), GF, 20, 4.8)
        lo = N("known wave at very late times", (3.8, -2.0), REDc, 20, 4.8)
        a3 = E(r"\Psi_{\rm in}=0:\qquad\Psi(\mathbf{x},t)=\int\frac{[f(\mathbf{x}',t')]_{\rm ret}}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'", (0, -3.0), 34, 10)
        self.nar("To describe a definite physical problem we may add any solution of the equation without source. Take a source that acts only during a finite time interval. In the first situation, a free wave is given far in the past. The source then switches on and adds waves of its own, and we use the retarded Green function. At very early times the integral contributes nothing, leaving only the given wave. In the second situation, the wave is known far in the future. Then we use the advanced Green function, which ensures that no explicit signal from the source appears after it shuts off. The commonest case has no incoming wave. The solution is then an integral of the source over space, evaluated at the retarded time, written with a square bracket. Problems with initial values at a finite time are a separate, well studied subject.",
                 [FadeIn(h), Create(ax)],
                 [FadeIn(on), FadeIn(ton)],
                 [Create(win), FadeIn(li)],
                 FadeIn(a1),
                 still(),
                 [Create(wout), FadeIn(lo)],
                 FadeIn(a2),
                 still(),
                 [FadeIn(a3), Create(box(a3, GF))],
                 still())

    # ---------------------------------------------------------------- 6.5
    def sc50_retpot(self):
        h = ttl("Retarded potentials and field equations")
        a1 = E(r"\Phi(\mathbf{x},t)=\frac{1}{4\pi\epsilon_0}\int d^3x'\,\frac{1}{R}\,[\rho(\mathbf{x}',t')]_{\rm ret}", (0, 2.4), 36, 10)
        a2 = E(r"\mathbf{A}(\mathbf{x},t)=\frac{\mu_0}{4\pi}\int d^3x'\,\frac{1}{R}\,[\mathbf{J}(\mathbf{x}',t')]_{\rm ret}", (0, 1.15), 36, 10)
        t = N("R = x - x',  R̂ = R/R,  [ ]ret means t' = t - R/c", (0, 0.3), GREY_B, 22, 11)
        a3 = E(r"\nabla^2\mathbf{E}-\frac{1}{c^2}\frac{\partial^2\mathbf{E}}{\partial t^2}=-\frac{1}{\epsilon_0}\left(-\nabla\rho-\frac{1}{c^2}\frac{\partial\mathbf{J}}{\partial t}\right)", (0, -0.9), 34, 10)
        a4 = E(r"\nabla^2\mathbf{B}-\frac{1}{c^2}\frac{\partial^2\mathbf{B}}{\partial t^2}=-\mu_0\nabla\times\mathbf{J}", (0, -2.2), 34, 10)
        t2 = N("each Cartesian component has the standard wave form", (0, -3.25), GLD, 22, 11)
        self.nar("Apply the retarded solution to the two wave equations for the potentials. The scalar potential is the charge density at the retarded time, divided by the distance and integrated. The vector potential is the same with the current density. Lorenz gave these results first. We could now differentiate them to get the fields. It is often better to have integrals for the fields directly in terms of the sources. From the Maxwell equations, or from the potentials, E and B obey wave equations of their own. The source for E involves the gradient of rho and the time derivative of J. The source for B is the curl of J. Each component has the standard form, so the retarded solution applies at once.",
                 [FadeIn(h), FadeIn(t)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 still(),
                 still(),
                 [FadeIn(a3)],
                 FadeIn(a4),
                 still(),
                 FadeIn(t2))

    def sc51_subtlety(self):
        h = ttl("A subtlety with the gradient")
        a1 = E(r"\mathbf{E}=\frac{1}{4\pi\epsilon_0}\int d^3x'\,\frac{1}{R}\left[-\nabla'\rho-\frac{1}{c^2}\frac{\partial\mathbf{J}}{\partial t'}\right]_{\rm ret}", (0, 2.45), 32, 9)
        a2 = E(r"\mathbf{B}=\frac{\mu_0}{4\pi}\int d^3x'\,\frac{1}{R}\,[\nabla'\times\mathbf{J}]_{\rm ret}", (0, 1.35), 32, 9)
        P = dot((-1.6, -1.0))
        lp = N("x", (-1.3, -0.75), WHITE, 22, 1)
        s1, s2 = dot((-6.0, -1.9), RHO, 0.12), dot((-4.9, -1.2), RHO, 0.12)
        l1 = DashedLine(P2(-6.0, -1.9), P2(-1.6, -1.0), color=GREY_B)
        l2 = DashedLine(P2(-4.9, -1.2), P2(-1.6, -1.0), color=GREY_B)
        ls = N("move x': R changes, so t' changes", (-3.8, -2.7), GLD, 20, 5.4)
        b1 = E(r"[\nabla'\rho]_{\rm ret}=\nabla'[\rho]_{\rm ret}-\left[\frac{\partial\rho}{\partial t'}\right]_{\rm ret}\nabla'\left(t-\frac{R}{c}\right)", (3.0, -0.4), 30, 7.2)
        b2 = E(r"=\nabla'[\rho]_{\rm ret}-\frac{\hat{\mathbf{R}}}{c}\left[\frac{\partial\rho}{\partial t'}\right]_{\rm ret}", (3.0, -1.6), 30, 7.2)
        b3 = E(r"[\nabla'\times\mathbf{J}]_{\rm ret}=\nabla'\times[\mathbf{J}]_{\rm ret}+\frac{1}{c}\left[\frac{\partial\mathbf{J}}{\partial t'}\right]_{\rm ret}\times\hat{\mathbf{R}}", (3.0, -2.95), 30, 7.4)
        self.nar("This gives preliminary forms for E and B. They are correct, but the static limit is not visible in them. To expose it we must move the spatial derivatives off the sources. There is a trap here. The gradient of the retarded quantity is not the retarded gradient. Inside the bracket, the gradient acts on x prime with the time t prime held fixed. Outside the bracket, it acts with x and t fixed. Moving x prime changes the distance R, and therefore changes the retarded time too. So we must subtract that extra piece, the time derivative times the gradient of t minus R over c. The gradient of R with respect to x prime is minus the unit vector along R. The curl of J gets a similar correction, involving the time derivative of J crossed with the unit vector.",
                 [FadeIn(h), FadeIn(a1), FadeIn(a2)],
                 still(),
                 still(),
                 [FadeIn(P), FadeIn(lp), FadeIn(s1), Create(l1)],
                 still(),
                 [FadeIn(s1.copy().set_opacity(0.6))],
                 [ReplacementTransform(s1.copy(), s2), Create(l2)],
                 FadeIn(ls),
                 FadeIn(b1),
                 FadeIn(b2),
                 FadeIn(b3))

    def sc52_jefimenko(self):
        h = ttl("Jefimenko's equations")
        p1 = E(r"\int\frac{-\nabla'[\rho]_{\rm ret}}{R}\,d^3x'=\int[\rho]_{\rm ret}\,\nabla'\!\left(\frac{1}{R}\right)d^3x'=\int\frac{\hat{\mathbf{R}}}{R^2}[\rho]_{\rm ret}\,d^3x'", (0, 2.45), 30, 12)
        t1 = N("integration by parts (no surface term for localised sources)", (0, 1.65), GREY_B, 20, 11)
        a = E(r"\mathbf{E}=\frac{1}{4\pi\epsilon_0}\int d^3x'\left\{\frac{\hat{\mathbf{R}}}{R^2}[\rho]_{\rm ret}+\frac{\hat{\mathbf{R}}}{cR}\left[\frac{\partial\rho}{\partial t'}\right]_{\rm ret}-\frac{1}{c^2R}\left[\frac{\partial\mathbf{J}}{\partial t'}\right]_{\rm ret}\right\}", (0, 0.5), 32, 12.5)
        b = E(r"\mathbf{B}=\frac{\mu_0}{4\pi}\int d^3x'\left\{[\mathbf{J}]_{\rm ret}\times\frac{\hat{\mathbf{R}}}{R^2}+\left[\frac{\partial\mathbf{J}}{\partial t'}\right]_{\rm ret}\times\frac{\hat{\mathbf{R}}}{cR}\right\}", (0, -1.05), 32, 12.5)
        t2 = N("static sources give back the Coulomb and Biot-Savart laws", (0, -2.35), GF, 20, 13)
        t3 = N("time derivatives and retardation are the corrections; falloff 1/R, not only 1/R²", (0, -3.2), GLD, 20, 13)
        self.nar("Substitute these corrections, then integrate the gradient or curl term by parts. For the density term, the derivative moves onto one over R and produces the unit vector over R squared. The result is a formula for E with three terms. The first is Coulomb's law at the retarded time. The second comes from the changing density, and the third from the changing current. The magnetic field has two terms, a retarded Biot and Savart term and one from the changing current. These are Jefimenko's generalisations of the Coulomb and Biot Savart laws. When the sources do not depend on time, they reduce to the familiar static formulas. The time dependent terms fall off only as one over R.",
                 [FadeIn(h), FadeIn(p1)],
                 FadeIn(t1),
                 FadeIn(a),
                 a.animate.set_color(EC),
                 still(),
                 FadeIn(b),
                 [Create(box(a, EC)), Create(box(b, BC))],
                 FadeIn(t2),
                 FadeIn(t3))

    def sc53_point(self):
        h = ttl("A moving point charge")
        k0 = E(r"\left[\frac{\partial f}{\partial t'}\right]_{\rm ret}=\frac{\partial}{\partial t}[f(\mathbf{x}',t')]_{\rm ret}", (-3.4, 2.4), 32, 6)
        s0 = E(r"\rho=q\,\delta[\mathbf{x}'-\mathbf{r}_0(t')],\quad\mathbf{J}=\rho\,\mathbf{v}(t')", (3.4, 2.4), 30, 6.6)
        path = plot(lambda t: (t, -2.2 + 0.25 * np.sin(1.4 * t)), -6.3, -1.2, GREY_B, 100, 3)
        ch = q((-5.4, -2.45), 1, 0.2)
        P = dot((-3.0, 0.6))
        lp = N("observer x", (-3.0, 0.95), WHITE, 20, 3)
        rl = vec((-5.4, -2.45), (-3.0, 0.6), EC, 3)
        vl = vec((-5.4, -2.45), (-4.2, -2.45), RHO, 4)
        lv = N("v", (-4.1, -2.8), RHO, 22, 1)
        kk = E(r"\kappa=1-\frac{\mathbf{v}\cdot\hat{\mathbf{R}}}{c}", (-3.4, -3.3), 30)
        e = E(r"\mathbf{E}=\frac{q}{4\pi\epsilon_0}\left\{\left[\frac{\hat{\mathbf{R}}}{\kappa R^2}\right]_{\rm ret}+\frac{\partial}{c\,\partial t}\left[\frac{\hat{\mathbf{R}}}{\kappa R}\right]_{\rm ret}-\frac{\partial}{c^2\partial t}\left[\frac{\mathbf{v}}{\kappa R}\right]_{\rm ret}\right\}", (2.8, 0.5), 30, 7.6)
        b = E(r"\mathbf{B}=\frac{\mu_0q}{4\pi}\left\{\left[\frac{\mathbf{v}\times\hat{\mathbf{R}}}{\kappa R^2}\right]_{\rm ret}+\frac{\partial}{c\,\partial t}\left[\frac{\mathbf{v}\times\hat{\mathbf{R}}}{\kappa R}\right]_{\rm ret}\right\}", (2.8, -1.4), 30, 7.6)
        t = N("κ is the retardation factor", (2.8, -2.7), GLD, 20, 7)
        self.nar("Because t prime equals t minus R over c, a time derivative inside the retarded bracket equals the derivative with respect to t of the whole bracket. That helps with a single moving charge. Its charge density is q times a delta function that follows the trajectory, and its current is that density times the velocity. Integrating over the delta function brings in a factor one over kappa. Kappa is one minus the velocity component along the line of sight, divided by c. It arises because the argument of the delta function depends on x prime through the retarded time as well. The electric field then has three terms. The magnetic field has two. All positions and velocities are taken at the retarded time.",
                 [FadeIn(h), FadeIn(k0)],
                 [FadeIn(s0), Create(path), FadeIn(ch), FadeIn(vl), FadeIn(lv)],
                 [FadeIn(P), FadeIn(lp), Create(rl)],
                 FadeIn(kk),
                 still(),
                 FadeIn(e),
                 FadeIn(b),
                 [FadeIn(t), Create(box(VGroup(e, b), GF))],
                 still())

    def sc54_feynman(self):
        h = ttl("Heaviside and Feynman forms")
        e = E(r"\mathbf{E}=\frac{q}{4\pi\epsilon_0}\left\{\left[\frac{\hat{\mathbf{R}}}{R^2}\right]_{\rm ret}+\frac{[R]_{\rm ret}}{c}\frac{\partial}{\partial t}\left[\frac{\hat{\mathbf{R}}}{R^2}\right]_{\rm ret}+\frac{\partial^2}{c^2\partial t^2}[\hat{\mathbf{R}}]_{\rm ret}\right\}", (0, 1.9), 34, 12)
        te = N("Feynman's expression", (0, 0.85), EC, 22, 6)
        b = E(r"\mathbf{B}=\frac{\mu_0q}{4\pi}\left\{\left[\frac{\mathbf{v}\times\hat{\mathbf{R}}}{\kappa^2R^2}\right]_{\rm ret}+\frac{1}{c\,[R]_{\rm ret}}\frac{\partial}{\partial t}\left[\frac{\mathbf{v}\times\hat{\mathbf{R}}}{\kappa}\right]_{\rm ret}\right\}", (0, -0.4), 34, 11)
        tb = N("Heaviside's expression", (0, -1.45), BC, 22, 6)
        t1 = E(r"\frac{\partial}{\partial t}[\,\cdot\,]_{\rm ret}\ \neq\ \left[\frac{\partial}{\partial t}\,\cdot\,\right]_{\rm ret}\quad\text{here, since }\ \mathbf{x}'\to\mathbf{r}_0(t')", (0, -2.35), 30, 11)
        t2 = N("equivalent to the previous pair after careful algebra", (0, -3.3), GLD, 22, 10)
        self.nar("The same fields can be written in two other ways. Feynman's form for the electric field has the retarded Coulomb term, plus a correction for its rate of change over the delay time. The last term is the second time derivative of the unit vector from the retarded position. Heaviside gave the corresponding form for the magnetic field. One caution is needed. The source point now sits on the trajectory, so a derivative of a retarded quantity differs from the retarded derivative. The fields are functions of x and t, with t prime fixed by the delay condition. These forms agree with the previous pair after some careful algebra.",
                 FadeIn(h),
                 [FadeIn(e), FadeIn(te)],
                 e.animate.set_color(EC),
                 [FadeIn(b), FadeIn(tb)],
                 still(),
                 FadeIn(t1),
                 still(),
                 FadeIn(t2))

    def sc60_summary(self):
        h = sec("Recap", "Basic laws")
        ps = VGroup(pill("Maxwell's equations, continuity, Lorentz force", GLD, 9.8, 0.75, 22),
                    pill("displacement current makes the set consistent", EC, 9.8, 0.75, 22),
                    pill("potentials A and Φ, with gauge freedom", PHI, 9.8, 0.75, 22),
                    pill("Lorenz gauge: wave equations. Coulomb gauge: instant Φ", PUR, 9.8, 0.75, 22),
                    pill("retarded Green function, Jefimenko's fields", GF, 9.8, 0.75, 22)).arrange(DOWN, buff=0.35).move_to(P2(0, -0.3))
        ps = with_icons(ps, ["eqs", "capacitor", "pot", "swap", "wave"])
        self.nar("Let us collect the chain of ideas. Maxwell's equations, with continuity and the Lorentz force, are the basic laws. The displacement current is what makes them consistent. Potentials satisfy two of the equations automatically, at the price of a gauge freedom. In the Lorenz gauge they obey wave equations, while in the Coulomb gauge the scalar potential is instantaneous. The retarded Green function solves the wave equations, and leads to Jefimenko's formulas for the fields. Next we go back to static charges, and build up boundary value problems.",
                 FadeIn(h),
                 FadeIn(ps[0]),
                 FadeIn(ps[1]),
                 FadeIn(ps[2]),
                 FadeIn(ps[3]),
                 FadeIn(ps[4]),
                 still())

    def sc99_end(self):
        self.end_card("J02", "Boundary value problems: Dirichlet and Neumann")
