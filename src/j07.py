from ph import *
from jhelp_c import *

EPS0 = 8.854e-12


def diel_lines(q2_over_q, qpp_over_q, q_pos, plane_x, box_, nl=16):
    """lines of D for a charge right of the interface x = plane_x (images as in (4.43), (4.44))"""
    d = q_pos[0] - plane_x
    img = P2(plane_x - d, q_pos[1])

    def F(p):
        r1 = p - q_pos
        r1n = np.linalg.norm(r1) + 1e-9
        if p[0] >= plane_x:
            r2 = p - img
            return r1 / r1n ** 3 + q2_over_q * r2 / (np.linalg.norm(r2) + 1e-9) ** 3
        return qpp_over_q * r1 / r1n ** 3

    out = VGroup()
    for a in np.linspace(0, TAU, nl, endpoint=False) + 0.001:
        pts = stream(F, q_pos + 0.18 * P2(np.cos(a), np.sin(a)), 0.03, 900, box=box_)
        out.add(poly_line(pts, EC, 2.5, every=5))
    return out


def sphere_lines(er, c, a, x0, x1, ys, inside_er=None):
    """lines of D for a dielectric sphere (relative constant er inside, 1 outside) in a uniform field along +x"""
    def F(p):
        d = p - c
        r = np.linalg.norm(d[:2])
        if r < a:
            return P2(3.0 / (er + 2.0), 0.0)
        C1 = (er - 1.0) / (er + 2.0) * a ** 3
        ct, st = d[0] / r, d[1] / r
        Er = (1 + 2 * C1 / r ** 3) * ct
        Et = -(1 - C1 / r ** 3) * st
        return Er * P2(ct, st) + Et * P2(-st, ct)

    out = VGroup()
    for y in ys:
        pts = stream(F, P2(x0, c[1] + y), 0.04, 700, box=(x0 - 0.1, x1, c[1] - 3.0, c[1] + 3.0))
        out.add(poly_line(pts, EC, 2.5, every=4))
    return out


def molecule(c, stretch=0.0, r=0.2):
    cloud = Ellipse(width=2 * r + stretch, height=2 * r, color=EC, stroke_width=2).set_fill(EC, 0.25).move_to(c + RIGHT * stretch / 2)
    nuc = Dot(c, radius=0.055, color=REDc)
    return VGroup(cloud, nuc)


class J07(PH):
    def sc00_title(self):
        self.title_card("Lecture J07", "Electric polarization and dielectrics (Jackson 4.3 to 4.7)")

    # ------------------------------------------------------------------ 4.3
    def sc01_average(self):
        h = ttl("4.3  Electrostatics in ponderable media")
        rng = np.random.RandomState(4)
        mols = VGroup()
        for i in range(8):
            for j in range(5):
                c = P2(-6.0 + 0.55 * i + rng.uniform(-0.07, 0.07), -1.4 + 0.6 * j + rng.uniform(-0.07, 0.07))
                mols.add(molecule(c, 0.0, 0.17))
        slab = Rectangle(width=4.7, height=3.3, color=GREY_B, stroke_width=2).move_to(P2(-4.07, -0.2))
        av = DashedVMobject(Circle(radius=0.85, color=GLD, stroke_width=4).move_to(P2(-4.1, -0.2)), num_dashes=30)
        t1 = N("average over a region that is large for molecules, small for us", -4.1, -2.6, GLD, 21, 5.4)
        a = Q(r"\nabla\times\mathbf{E}_{\text{micro}}=0", 2.8, 1.9, 40)
        b = Q(r"\nabla\times\mathbf{E}=0", 2.8, 0.5, 44, EC)
        bx = box(b)
        nb = N("(4.27) same equation for the averaged field", 2.8, -0.35, GREY_B, 22, 7)
        c = Q(r"\mathbf{E}=-\nabla\Phi", 2.8, -1.4, 40, PHI)
        t2 = N("an elementary treatment here; the careful averaging is in section 6.6", 2.8, -2.8, GREY_B, 22, 7)
        self.nar("So far we treated only charges and conductors. Now we fill space with matter, made of enormous numbers of molecules.",
                 [FadeIn(h), Create(slab)],
                 FadeIn(mols))
        self.nar("The microscopic field varies wildly between the molecules. What we measure is its average over a small but still crowded region.",
                 Create(av),
                 FadeIn(t1))
        self.nar("The first observation is that averaging the equation curl E equals zero gives the same equation again.",
                 FadeIn(a),
                 [FadeIn(b), Create(bx), FadeIn(nb)])
        self.nar("So the macroscopic electric field is still minus the gradient of a potential.",
                 FadeIn(c))
        self.nar("Jackson gives an elementary treatment here, and postpones the subtle parts of the averaging to chapter six.",
                 FadeIn(t2))

    def sc02_P(self):
        h = ttl("4.3  The polarization P")
        base = [P2(-6.0 + 0.8 * i, -1.5 + 0.75 * j) for i in range(6) for j in range(5)]
        m0 = VGroup(*[molecule(c, 0.0) for c in base])
        m1 = VGroup(*[molecule(c, 0.2) for c in base])
        ef = VGroup(*[vec(P2(-6.3, y), P2(-5.1, y), WHITE, 3, 0.14) for y in (2.2,)], N("applied field", -3.9, 2.2, WHITE, 22, 3))
        a = Q(r"\mathbf{P}(\mathbf{x})=\sum_iN_i\,\langle\mathbf{p}_i\rangle", 3.0, 2.0, 40, EC)
        ba = box(a)
        na = N("(4.28) dipole moment per unit volume", 3.0, 0.95, GREY_B, 22, 6)
        b = Q(r"\rho(\mathbf{x})=\sum_iN_i\,\langle e_i\rangle+\rho_{\text{excess}}", 3.0, -0.3, 36, GLD)
        nb = N("(4.29)", 3.0, -1.15)
        c = N("molecules are usually neutral, so ρ is just the excess or free charge", 3.0, -2.3, GRNc, 24, 6)
        n = N("N_i: molecules of type i per unit volume", -4.0, -2.8, GREY_B, 21, 5)
        self.nar("Apply a field to a medium. The bound charges in each molecule respond, and the molecular charge clouds are distorted.",
                 [FadeIn(h), FadeIn(m0)],
                 [FadeIn(ef), Transform(m0, m1)])
        self.nar("Each molecule acquires multipole moments different from before. In simple substances they all average to zero when no field is applied.",
                 still(),
                 still())
        self.nar("The dominant moment produced by the field is the dipole. So we define the polarization P as the dipole moment per unit volume.",
                 still(),
                 [FadeIn(a), Create(ba), FadeIn(na)])
        self.nar("Here N i counts molecules of type i per unit volume, and the average is taken over a small volume around x.",
                 FadeIn(n))
        self.nar("If molecules carry a net charge, and if extra charge has been placed in the medium, both enter the macroscopic charge density.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Usually the molecules are neutral on average. Then the charge density is only the excess, or free, charge.",
                 still(),
                 FadeIn(c))

    def sc03_potential(self):
        h = ttl("4.3  The potential of a polarized medium")
        body = blob(P2(-4.6, 0.2), 1.6, 1.3, GREY_B, 0.2)
        dv = Square(side_length=0.45, color=GLD, stroke_width=4).move_to(P2(-4.9, -0.1))
        dvl = Q(r"\Delta V\ \text{at}\ \mathbf{x}'", -4.7, -0.75, 28, GLD)
        obs = Dot(P2(-2.7, 2.4), color=WHITE)
        ol = Q(r"\mathbf{x}", -2.35, 2.45, 30)
        ln = DashedLine(P2(-4.85, -0.05), P2(-2.75, 2.35), color=GREY_B)
        a = Q(r"\Delta\Phi=\frac{1}{4\pi\epsilon_0}\left[\frac{\rho(\mathbf{x}')\,\Delta V}{|\mathbf{x}-\mathbf{x}'|}+\frac{\mathbf{P}(\mathbf{x}')\cdot(\mathbf{x}-\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|^3}\,\Delta V\right]", 2.3, 2.1, 32, WHITE, 8.4)
        na = N("(4.30)", 6.4, 1.15)
        g = Q(r"\frac{\mathbf{x}-\mathbf{x}'}{|\mathbf{x}-\mathbf{x}'|^3}=\nabla'\!\left(\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right)", 2.3, 0.7, 32, GREY_A)
        b = Q(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int d^3x'\left[\frac{\rho(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}+\mathbf{P}(\mathbf{x}')\cdot\nabla'\frac{1}{|\mathbf{x}-\mathbf{x}'|}\right]", 2.3, -0.75, 32, EC, 8.6)
        nb = N("(4.31)", 6.4, -1.7)
        c = N("the P term is a volume version of the dipole layer potential (1.25)", 0.5, -2.9, GREY_B, 23, 12)
        self.nar("Now build up the potential by superposition. Cut the medium into macroscopically small volume elements.",
                 [FadeIn(h), FadeIn(body)],
                 [FadeIn(dv), FadeIn(dvl)])
        self.nar("The element at x prime has a charge rho times delta V, and a dipole moment P times delta V.",
                 [FadeIn(obs), FadeIn(ol), Create(ln)])
        self.nar("Provided the point x is outside that element, its potential is just a charge term plus a dipole term.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("Now notice that the dipole kernel is the gradient, with respect to the source point, of the inverse distance.",
                 FadeIn(g))
        self.nar("Treat delta V as infinitesimal and integrate over all space.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("The second term looks like the dipole layer of chapter one, but spread through a volume.",
                 FadeIn(c))

    def sc04_bound(self):
        h = ttl("4.3  Polarization charge")
        a = Q(r"\mathbf{P}\cdot\nabla'\frac1R=\nabla'\!\cdot\!\left(\frac{\mathbf{P}}{R}\right)-\frac{\nabla'\!\cdot\mathbf{P}}{R},\qquad R=|\mathbf{x}-\mathbf{x}'|", 0, 2.35, 32, GREY_A)
        s = N("the total divergence becomes a surface integral at infinity, where P vanishes", 0, 1.5, GREY_B, 22, 12)
        b = Q(r"\Phi(\mathbf{x})=\frac{1}{4\pi\epsilon_0}\int d^3x'\,\frac{\rho(\mathbf{x}')-\nabla'\cdot\mathbf{P}(\mathbf{x}')}{|\mathbf{x}-\mathbf{x}'|}", 0, 0.35, 38, EC)
        nb = N("(4.32)", 5.4, 0.35)
        d = Q(r"\nabla\cdot\mathbf{E}=\frac{1}{\epsilon_0}\left[\rho-\nabla\cdot\mathbf{P}\right]", -3.2, -1.8, 38, GLD, 6)
        bd = box(d)
        nd = N("(4.33)", -3.2, -2.9)
        # figure 4.2: molecules around a small volume, polarization growing to the right
        c = P2(3.6, -2.1)
        ring = Circle(radius=1.25, color=GREY_B, stroke_width=3).move_to(c)
        mols = VGroup()
        for t in np.linspace(0, TAU, 14, endpoint=False):
            u = P2(np.cos(t), np.sin(t))
            st = 0.08 + 0.3 * (1 + np.cos(t)) / 2
            mols.add(molecule(c + 1.25 * u - RIGHT * st / 2, st, 0.12))
        tag = N("P larger on the right: more negative cloud crosses than leaves", 0.0, -3.55, GREY_B, 21, 12)
        self.nar("Integrate by parts to move the derivative off the inverse distance and onto P.",
                 [FadeIn(h), FadeIn(a)])
        self.nar("The total divergence turns into a surface term, which vanishes for a finite piece of matter.",
                 FadeIn(s))
        self.nar("What remains is the ordinary Coulomb integral of an effective charge density, rho minus the divergence of P.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("So the first Maxwell equation in matter carries that effective density.",
                 [FadeIn(d), Create(bd), FadeIn(nd)])
        self.nar("Why should the divergence of P carry charge? Look at a small volume inside the medium.",
                 Create(ring),
                 FadeIn(mols))
        self.nar("Every molecule on its boundary is stretched. Where the polarization is uniform, what enters on one side leaves on the other.",
                 still(),
                 still())
        self.nar("If P varies, more molecular charge may leave the volume than enters it. A net charge is left inside.",
                 still(),
                 FadeIn(tag))

    def sc05_D(self):
        h = ttl("4.3  The displacement D and linear media")
        a = Q(r"\mathbf{D}=\epsilon_0\mathbf{E}+\mathbf{P}", -3.4, 2.2, 42, GLD)
        na = N("(4.34)", -0.9, 2.2)
        b = Q(r"\nabla\cdot\mathbf{D}=\rho", -3.4, 1.0, 42, GLD)
        nb = N("(4.35)", -0.9, 1.0)
        need = N("still needed: a constitutive relation linking D and E", 3.5, 1.65, GREY_B, 23, 5.6)
        ass = N("assume: linear response (no ferroelectrics, moderate fields), and isotropic", -3.2, 0.1, GREY_B, 21, 7)
        c = Q(r"\mathbf{P}=\epsilon_0\chi_e\mathbf{E}", -3.6, -1.25, 40, EC)
        nc = N("(4.36) susceptibility", -0.6, -1.25, GREY_B, 21, 3)
        d = Q(r"\mathbf{D}=\epsilon\mathbf{E}", -3.6, -2.35, 40, EC)
        nd = N("(4.37)", -0.6, -2.35)
        e = Q(r"\epsilon=\epsilon_0(1+\chi_e)", -3.6, -3.35, 40, EC)
        ne = N("(4.38) ε/ε₀: dielectric constant", 0.3, -3.35, GREY_B, 21, 4.4)
        f = Q(r"\nabla\cdot\mathbf{E}=\rho/\epsilon", 3.8, 0.55, 40, PHI)
        nf = N("(4.39) uniform medium: fields reduced by ε₀/ε", 3.8, -0.25, GREY_B, 21, 5.8)
        top = Line(P2(2.9, -1.2), P2(5.9, -1.2), color=WHITE, stroke_width=6)
        bot = Line(P2(2.9, -2.6), P2(5.9, -2.6), color=WHITE, stroke_width=6)
        slab = Rectangle(width=3.0, height=1.2, color=GREY_B, stroke_width=1).set_fill(GREY_D, 0.6).move_to(P2(4.4, -1.9))
        qs = VGroup(*[chg(P2(x, -1.0), 1, 0.11) for x in np.linspace(3.1, 5.7, 7)], *[chg(P2(x, -2.8), -1, 0.11) for x in np.linspace(3.1, 5.7, 7)])
        ind = VGroup(*[chg(P2(x, -1.45), -1, 0.09) for x in np.linspace(3.4, 5.4, 4)], *[chg(P2(x, -2.35), 1, 0.09) for x in np.linspace(3.4, 5.4, 4)])
        cap = N("capacitance × ε/ε₀ (fringing neglected)", 4.4, -3.3, GRNc, 20, 4.2)
        self.nar("It is convenient to absorb the polarization into a new field, the electric displacement D.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("Then the divergence of D equals the free charge density alone. Together with curl E equals zero, these are the macroscopic field equations.",
                 [FadeIn(b), FadeIn(nb)],
                 still())
        self.nar("But they cannot be solved until we know how D depends on E.",
                 FadeIn(need))
        self.nar("We assume the response is linear and independent of direction. This leaves out ferroelectrics, and very strong fields.",
                 FadeIn(ass),
                 still())
        self.nar("Then P is proportional to E, with a constant called the electric susceptibility.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("So D is proportional to E as well. The constant epsilon is the permittivity, and its ratio to epsilon zero is the dielectric constant.",
                 [FadeIn(d), FadeIn(nd)],
                 [FadeIn(e), FadeIn(ne)])
        self.nar("If the medium is also uniform, the old problems return, with every field from given charges weakened by epsilon zero over epsilon.",
                 [FadeIn(f), FadeIn(nf)])
        self.nar("The reason is that polarized atoms make a field opposing the applied one. A capacitor filled with dielectric therefore stores more charge per volt.",
                 [Create(top), Create(bot), FadeIn(slab), FadeIn(qs), FadeIn(ind)],
                 FadeIn(cap))

    def sc06_bc(self):
        h = ttl("4.3  Conditions at an interface")
        y0 = -0.3
        up = Rectangle(width=6.0, height=2.3, stroke_width=0).set_fill(EC, 0.10).move_to(P2(-3.4, y0 + 1.15))
        dn = Rectangle(width=6.0, height=2.3, stroke_width=0).set_fill(GLD, 0.16).move_to(P2(-3.4, y0 - 1.15))
        line = Line(P2(-6.4, y0), P2(-0.4, y0), color=WHITE, stroke_width=4)
        l1 = N("region 1", -5.6, y0 - 1.9, GLD, 22, 2)
        l2 = N("region 2", -5.6, y0 + 1.9, EC, 22, 2)
        n = vec(P2(-3.4, y0), P2(-3.4, y0 + 1.7), WHITE, 5)
        nl = Q(r"\mathbf{n}_{21}", -2.9, y0 + 1.6, 30)
        pill_ = VGroup(Rectangle(width=1.3, height=0.7, color=GRNc, stroke_width=4).move_to(P2(-4.9, y0)), N("pillbox", -4.9, y0 + 0.7, GRNc, 21, 2))
        loop = VGroup(Rectangle(width=1.6, height=0.55, color=PHI, stroke_width=4).move_to(P2(-1.7, y0)), N("loop", -1.7, y0 - 0.65, PHI, 21, 2))
        a = Q(r"(\mathbf{D}_2-\mathbf{D}_1)\cdot\mathbf{n}_{21}=\sigma", 3.4, 1.2, 40, GRNc)
        b = Q(r"(\mathbf{E}_2-\mathbf{E}_1)\times\mathbf{n}_{21}=0", 3.4, -0.2, 40, PHI)
        na = N("(4.40), derived with section I.5", 3.4, -1.3, GREY_B, 22, 6)
        t = N("σ is the free surface charge only, not the polarization charge", 3.4, -2.5, GLD, 23, 6)
        self.nar("When different media meet, or a medium does not fill all space, we need conditions linking the fields across the surface.",
                 [FadeIn(h), FadeIn(up), FadeIn(dn), Create(line)],
                 [FadeIn(l1), FadeIn(l2), Create(n), FadeIn(nl)])
        self.nar("Apply Gauss's law for D to a thin pillbox straddling the surface.",
                 FadeIn(pill_))
        self.nar("The jump in the normal component of D equals the free surface charge density.",
                 FadeIn(a))
        self.nar("Apply Stokes theorem for E to a thin loop. The tangential component of E is continuous.",
                 FadeIn(loop),
                 [FadeIn(b), FadeIn(na)])
        self.nar("Note carefully that sigma counts only free charge. The polarization charge is already inside D.",
                 FadeIn(t),
                 still())

    # ------------------------------------------------------------------ 4.4
    def sc07_images(self):
        h = ttl("4.4  A charge near a dielectric interface")
        xi = -3.4
        left = Rectangle(width=2.9, height=5.4, stroke_width=0).set_fill(GLD, 0.14).move_to(P2(xi - 1.45, -0.4))
        right = Rectangle(width=2.9, height=5.4, stroke_width=0).set_fill(EC, 0.08).move_to(P2(xi + 1.45, -0.4))
        line = Line(P2(xi, -3.1), P2(xi, 2.3), color=WHITE, stroke_width=4)
        zax = vec(P2(-6.3, -0.4), P2(-0.4, -0.4), GREY_D, 2, 0.14)
        e1 = Q(r"\epsilon_1,\ z>0", -1.2, 2.0, 30, EC)
        e2 = Q(r"\epsilon_2,\ z<0", -5.6, 2.0, 30, GLD)
        q = chg(P2(xi + 1.5, -0.4), 1, 0.18)
        ql = Q("q", xi + 1.5, -0.95, 30)
        dd = VGroup(DoubleArrow(P2(xi, -1.6), P2(xi + 1.5, -1.6), buff=0, color=GREY_B, stroke_width=3, tip_length=0.15), Q("d", xi + 0.75, -1.95, 28, GREY_B))
        a = Q(r"\epsilon_1\nabla\cdot\mathbf{E}=\rho\quad(z>0)", 3.0, 2.0, 34, EC)
        b = Q(r"\epsilon_2\nabla\cdot\mathbf{E}=0\quad(z<0)", 3.0, 1.1, 34, GLD)
        c = Q(r"\nabla\times\mathbf{E}=0\quad\text{everywhere}", 3.0, 0.2, 34)
        na = N("(4.41)", 6.4, 1.1)
        d = Q(r"\lim_{z\to0^+}\{\epsilon_1E_z,\,E_x,\,E_y\}=\lim_{z\to0^-}\{\epsilon_2E_z,\,E_x,\,E_y\}", 3.2, -1.3, 32, PHI, 6.8)
        nd = N("(4.42)", 6.4, -2.1)
        t = N("curl E = 0, so E = −∇Φ on both sides", 3.2, -3.0, GREY_B, 23, 6.5)
        self.nar("Section four carries the methods of earlier chapters over to dielectrics. The first is the method of images.",
                 FadeIn(h),
                 still())
        self.nar("Put a point charge q a distance d from a plane, inside a semi infinite dielectric epsilon one.",
                 [FadeIn(right), FadeIn(q), FadeIn(ql), FadeIn(e1), Create(zax), FadeIn(dd)])
        self.nar("On the other side of the plane lies a second semi infinite dielectric, epsilon two.",
                 [FadeIn(left), Create(line), FadeIn(e2)])
        self.nar("We need the field satisfying Gauss's law on each side, with the only free charge on the right.",
                 [FadeIn(a), FadeIn(na)],
                 FadeIn(b))
        self.nar("The curl of the field vanishes everywhere.",
                 FadeIn(c))
        self.nar("At the plane, the normal component of D and the tangential components of E must be continuous.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("Since the curl vanishes, we can work with a potential in both regions.",
                 FadeIn(t))

    def sc08_ansatz(self):
        h = ttl("4.4  Where to put the images")
        xi = -3.6
        line = Line(P2(xi, -2.3), P2(xi, 2.2), color=WHITE, stroke_width=4)
        zax = Line(P2(-6.6, -0.9), P2(-0.6, -0.9), color=GREY_D, stroke_width=2)
        A = P2(xi + 1.8, -0.9)
        Ap = P2(xi - 1.8, -0.9)
        P = P2(xi + 0.7, 1.5)
        qa = VGroup(chg(A, 1, 0.16), Q(r"q\ (A)", A[0] + 0.2, -1.45, 28))
        qb = VGroup(Circle(radius=0.16, color=GLD, stroke_width=4).move_to(Ap), Q(r"q'\ (A')", Ap[0], -1.45, 28, GLD))
        pt = VGroup(Dot(P, color=WHITE), Q("P", P[0] + 0.1, P[1] + 0.35, 28))
        r1 = Line(A, P, color=EC, stroke_width=3)
        r2 = Line(Ap, P, color=GLD, stroke_width=3)
        r1l = Q("R_1", -1.95, 0.55, 28, EC)
        r2l = Q("R_2", -4.55, 0.75, 28, GLD)
        a = Q(r"\Phi=\frac{1}{4\pi\epsilon_1}\left(\frac{q}{R_1}+\frac{q'}{R_2}\right),\quad z>0", 3.0, 2.0, 34, EC, 6.8)
        na = N("(4.43)", 6.4, 1.15)
        b = Q(r"R_1=\sqrt{\rho^2+(d-z)^2},\qquad R_2=\sqrt{\rho^2+(d+z)^2}", 3.0, 0.3, 30, GREY_A, 6.8)
        c = Q(r"\Phi=\frac{1}{4\pi\epsilon_2}\,\frac{q''}{R_1},\quad z<0", 3.0, -1.2, 34, GLD)
        nc = N("(4.44) q'' sits at A, seen from the left side", 3.0, -2.2, GREY_B, 22, 6.5)
        t = N("cylindrical coordinates (ρ, φ, z); here ρ is a distance, not a charge density", 0, -3.3, GREY_B, 21, 12)
        self.nar("The natural guess, as for a conductor, is an image charge q prime at the mirror position, A prime.",
                 [FadeIn(h), Create(line), Create(zax), FadeIn(qa)],
                 FadeIn(qb))
        self.nar("Then on the right, the potential at a point P is that of q and q prime, both screened by epsilon one.",
                 [FadeIn(pt), Create(r1), Create(r2), FadeIn(r1l), FadeIn(r2l)],
                 [FadeIn(a), FadeIn(na)])
        self.nar("In cylindrical coordinates the two distances differ only by the sign of d.",
                 [FadeIn(b), FadeIn(t)])
        self.nar("Unlike the conductor, the field also penetrates to the left, and we must give a potential there too.",
                 still())
        self.nar("That region has no charges, so the potential must have no singularities in it.",
                 still())
        self.nar("The simplest choice is a single effective charge q double prime, placed at the position of the real charge.",
                 [FadeIn(c), FadeIn(nc)])

    def sc09_solve(self):
        h = ttl("4.4  Fixing q′ and q″")
        a = Q(r"\frac{\partial}{\partial z}\frac{1}{R_1}\Big|_{z=0}=-\frac{\partial}{\partial z}\frac{1}{R_2}\Big|_{z=0}=\frac{d}{(\rho^2+d^2)^{3/2}}", -3.3, 2.2, 30, WHITE, 6.6)
        b = Q(r"\frac{\partial}{\partial\rho}\frac{1}{R_1}\Big|_{z=0}=\frac{\partial}{\partial\rho}\frac{1}{R_2}\Big|_{z=0}=\frac{-\rho}{(\rho^2+d^2)^{3/2}}", 3.5, 2.2, 30, WHITE, 6.6)
        t1 = N("normal D continuous", -3.3, 0.9, EC, 24, 5)
        t2 = N("tangential E continuous", 3.5, 0.9, PHI, 24, 5)
        c = Q(r"q-q'=q''", -3.3, 0.1, 40, EC)
        d = Q(r"\frac{1}{\epsilon_1}(q+q')=\frac{1}{\epsilon_2}\,q''", 3.5, 0.0, 40, PHI)
        e = Q(r"\epsilon_2(q+q')=\epsilon_1(q-q')", 0, -1.15, 36, GREY_A)
        f = Q(r"q'=-\left(\frac{\epsilon_2-\epsilon_1}{\epsilon_2+\epsilon_1}\right)q", -3.0, -2.6, 40, GLD)
        g = Q(r"q''=\left(\frac{2\epsilon_2}{\epsilon_2+\epsilon_1}\right)q", 3.0, -2.6, 40, GLD)
        bf = box(f)
        bg = box(g)
        n = N("(4.45)", 0, -3.55)
        self.nar("Now impose the conditions at z equals zero. Only two kinds of derivative are needed.",
                 FadeIn(h),
                 still())
        self.nar("The z derivatives of the two inverse distances are equal and opposite at the plane.",
                 FadeIn(a))
        self.nar("The derivatives along the plane are identical.",
                 FadeIn(b))
        self.nar("Continuity of normal D then says that q minus q prime equals q double prime.",
                 [FadeIn(t1), FadeIn(c)])
        self.nar("Continuity of tangential E says that q plus q prime, over epsilon one, equals q double prime over epsilon two.",
                 [FadeIn(t2), FadeIn(d)])
        self.nar("Substitute the first into the second and clear the denominators.",
                 FadeIn(e))
        self.nar("The first image is minus the ratio of the difference to the sum of the permittivities, times q.",
                 [FadeIn(f), Create(bf)])
        self.nar("The second is twice epsilon two over the sum, times q. Both conditions are now met everywhere on the plane.",
                 [FadeIn(g), Create(bg), FadeIn(n)],
                 still())

    def sc10_lines(self):
        h = ttl("4.4  Lines of electric displacement")
        pics = []
        for cx, ratio in ((-3.5, 4.0), (3.5, 0.25)):
            qp = -(ratio - 1) / (ratio + 1)
            qpp = 2 * ratio / (ratio + 1)
            xi = cx - 0.8
            qpos = P2(cx + 0.5, -0.4)
            lines = diel_lines(qp, qpp, qpos, xi, (cx - 3.0, cx + 3.0, -2.9, 2.1))
            iface = Line(P2(xi, -2.9), P2(xi, 2.1), color=WHITE, stroke_width=4)
            shade = Rectangle(width=xi - (cx - 3.0), height=5.0, stroke_width=0).set_fill(GLD, 0.2 if ratio > 1 else 0.05).move_to(P2((xi + cx - 3.0) / 2, -0.4))
            pics.append((shade, iface, chg(qpos, 1, 0.16), lines))
        t1 = N("ε₂ = 4 ε₁ (illustrative)", -3.5, 2.6, GLD, 23, 5)
        t2 = N("ε₂ = ε₁ / 4 (illustrative)", 3.5, 2.6, GLD, 23, 5)
        b1 = N("lines bend into the more polarizable side", -3.5, -3.4, GREY_B, 21, 6)
        b2 = N("lines are pushed away from the weaker side", 3.5, -3.4, GREY_B, 21, 6)
        self.nar("Here are the lines of D computed from these formulas. They are continuous across the plane because normal D is.",
                 [FadeIn(h), *[FadeIn(p[0]) for p in pics], *[Create(p[1]) for p in pics], *[FadeIn(p[2]) for p in pics]],
                 still())
        self.nar("On the left, epsilon two is larger than epsilon one. The image q prime is negative, and the lines are drawn towards the interface.",
                 [FadeIn(t1), cont(Create(pics[0][3]), 4.0)],
                 FadeIn(b1))
        self.nar("On the right, epsilon two is smaller. The image is positive, and the lines bend away from the interface.",
                 [FadeIn(t2), cont(Create(pics[1][3]), 4.0)],
                 FadeIn(b2))

    def sc11_sigma(self):
        h = ttl("4.4  The polarization charge on the plane")
        a = Q(r"-\nabla\cdot\mathbf{P}=-\epsilon_0\chi_e\nabla\cdot\mathbf{E}=0\quad\text{inside, away from }q", -0.4, 2.35, 32, GREY_A, 11)
        b = Q(r"\sigma_{\text{pol}}=-(\mathbf{P}_2-\mathbf{P}_1)\cdot\mathbf{n}_{21}", -3.4, 1.15, 34, EC)
        nb = N("(4.46) n₂₁ from 1 to 2", -3.4, 0.35, GREY_B, 21, 5)
        c = Q(r"\mathbf{P}_i=(\epsilon_i-\epsilon_0)\mathbf{E}_i=-(\epsilon_i-\epsilon_0)\nabla\Phi(0^\pm)", 3.3, 1.15, 30, WHITE, 6.8)
        d = Q(r"E_{iz}=-\frac{q''\,d}{4\pi\epsilon_i(\rho^2+d^2)^{3/2}}", 3.3, 0.0, 30, GREY_A)
        e = Q(r"\sigma_{\text{pol}}=-\frac{q}{2\pi}\,\frac{\epsilon_0(\epsilon_2-\epsilon_1)}{\epsilon_1(\epsilon_2+\epsilon_1)}\,\frac{d}{(\rho^2+d^2)^{3/2}}", -3.0, -1.4, 34, GLD, 7.4)
        be = box(e)
        ne = N("(4.47)", -3.0, -2.45)
        ax = Axes(x_range=[-3, 3, 1], y_range=[-1.1, 0.2, 0.5], x_length=4.8, y_length=2.4, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 2}).move_to(P2(4.0, -2.0))
        g = ax.plot(lambda r: -1.0 / (r * r + 1) ** 1.5, x_range=[-3, 3], color=GLD, stroke_width=4)
        gl = N("σ(ρ) for ε₂ > ε₁", 4.0, -3.6, GREY_B, 21, 4)
        lim = N("ε₂ much larger than ε₁: conductor value, apart from a factor ε₀/ε₁", -3.0, -3.3, GRNc, 23, 7)
        self.nar("Where is the polarization charge? Inside either dielectric, P is proportional to E, whose divergence is zero away from q.",
                 FadeIn(h),
                 FadeIn(a))
        self.nar("But the susceptibility jumps across the plane, so a surface density of polarization charge appears there.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("On each side, the polarization is the difference between epsilon i and epsilon zero, times the field just beside the plane.",
                 FadeIn(c))
        self.nar("The normal field on each side follows from the potential we just found.",
                 FadeIn(d))
        self.nar("Subtracting the two sides gives this surface density.",
                 [FadeIn(e), Create(be), FadeIn(ne)])
        self.nar("It is strongest directly opposite the charge, and fades as one over the distance cubed.",
                 [Create(ax), Create(g), FadeIn(gl)])
        self.nar("When epsilon two is very large, the second medium acts like a conductor, with almost no field inside it.",
                 FadeIn(lim))

    def sc12_sphere_setup(self):
        h = ttl("4.4  A dielectric sphere in a uniform field")
        c = P2(-3.8, -0.2)
        a = 1.1
        sph = Circle(radius=a, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.6).move_to(c)
        fld = VGroup(*[vec(P2(x, y), P2(x + 0.8, y), EC, 3, 0.14) for x in (-6.6, -2.2) for y in (-1.6, -0.9, 0.5, 1.2)])
        e0 = Q(r"E_0", -6.2, 1.75, 30, EC)
        rr = vec(c, c + P2(a * np.cos(2.3), a * np.sin(2.3)), WHITE, 3, 0.12)
        al = Q("a", c[0] - 0.55, c[1] + 0.2, 28)
        el = Q(r"\epsilon", c[0] + 0.3, c[1] - 0.45, 32)
        i = Q(r"\Phi_{\text{in}}=\sum_{l=0}^{\infty}A_l\,r^lP_l(\cos\theta)", 2.8, 2.0, 34, GLD)
        o = Q(r"\Phi_{\text{out}}=\sum_{l=0}^{\infty}\left[B_l\,r^l+C_l\,r^{-(l+1)}\right]P_l(\cos\theta)", 2.8, 0.7, 34, EC, 7.4)
        ni = N("(4.48), (4.49)", 2.8, -0.2)
        f = Q(r"\Phi\to-E_0z=-E_0r\cos\theta\ \Rightarrow\ B_1=-E_0,\ \text{other }B_l=0", 2.8, -1.1, 30, PHI, 7.6)
        t = Q(r"\text{tangential }E:\ \ -\frac1a\frac{\partial\Phi_{\text{in}}}{\partial\theta}\Big|_a=-\frac1a\frac{\partial\Phi_{\text{out}}}{\partial\theta}\Big|_a", 2.8, -2.3, 30, WHITE, 7.4)
        d = Q(r"\text{normal }D:\ \ -\epsilon\,\frac{\partial\Phi_{\text{in}}}{\partial r}\Big|_a=-\epsilon_0\,\frac{\partial\Phi_{\text{out}}}{\partial r}\Big|_a", 2.8, -3.35, 30, WHITE, 7.4)
        n = N("(4.50)", -1.9, -2.8)
        self.nar("The second example is a dielectric sphere of radius a, placed in a field that was uniform before it arrived.",
                 [FadeIn(h), FadeIn(fld), FadeIn(e0)],
                 [FadeIn(sph), Create(rr), FadeIn(al), FadeIn(el)])
        self.nar("There is no free charge anywhere nearby, so both inside and outside we solve Laplace's equation.",
                 still())
        self.nar("Axial symmetry means Legendre polynomials. Inside, only positive powers of r are allowed, to keep the potential finite.",
                 still(),
                 FadeIn(i))
        self.nar("Outside, both kinds of power appear.",
                 [FadeIn(o), FadeIn(ni)])
        self.nar("Far away the field must return to the uniform one. That leaves only one growing term, with B one equal to minus E zero.",
                 still(),
                 FadeIn(f))
        self.nar("At the surface, the tangential component of E is continuous.",
                 [FadeIn(t), FadeIn(n)])
        self.nar("And with no free surface charge, so is the normal component of D.",
                 FadeIn(d))

    def sc13_sphere_solve(self):
        h = ttl("4.4  Solving for the coefficients")
        t1 = N("from tangential E", -3.4, 2.5, PHI, 23, 4)
        t2 = N("from normal D", 3.4, 2.5, EC, 23, 4)
        a = Q(r"A_1=-E_0+\frac{C_1}{a^3}", -3.4, 1.65, 34, PHI)
        b = Q(r"A_l=\frac{C_l}{a^{2l+1}}\quad(l\neq1)", -3.4, 0.55, 34, PHI)
        c = Q(r"\frac{\epsilon}{\epsilon_0}A_1=-E_0-2\,\frac{C_1}{a^3}", 3.4, 1.65, 34, EC)
        d = Q(r"\frac{\epsilon}{\epsilon_0}\,l\,A_l=-(l+1)\,\frac{C_l}{a^{2l+1}}\quad(l\neq1)", 3.4, 0.55, 32, EC)
        n = N("(4.51), (4.52)", 0, -0.25)
        z = N("the two equations for l ≠ 1 agree only if A_l = C_l = 0", 0, -0.95, GREY_B, 23, 11)
        e = Q(r"A_1=-\left(\frac{3}{2+\epsilon/\epsilon_0}\right)E_0", -3.2, -2.1, 38, GLD)
        f = Q(r"C_1=\left(\frac{\epsilon/\epsilon_0-1}{\epsilon/\epsilon_0+2}\right)a^3E_0", 3.2, -2.1, 38, GLD)
        be = box(e)
        bf = box(f)
        m = N("(4.53)", 0, -3.3)
        self.nar("Each Legendre function must balance separately, because they are orthogonal.",
                 FadeIn(h),
                 still())
        self.nar("The tangential condition involves the theta derivative, and gives these relations.",
                 [FadeIn(t1), FadeIn(a)],
                 FadeIn(b))
        self.nar("The normal condition involves the radial derivative, and gives a second set.",
                 [FadeIn(t2), FadeIn(c)],
                 [FadeIn(d), FadeIn(n)])
        self.nar("For every l other than one, the two relations are incompatible unless the coefficients vanish.",
                 FadeIn(z))
        self.nar("For l equals one, subtract the two equations to remove A one, or C one, and solve.",
                 [FadeIn(e), Create(be)],
                 [FadeIn(f), Create(bf), FadeIn(m)])

    def sc14_sphere_result(self):
        h = ttl("4.4  The field of the polarized sphere")
        c = P2(-3.5, -0.2)
        a = 1.3
        sph = Circle(radius=a, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.5).move_to(c)
        lines = sphere_lines(4.0, c, a, -6.8, -0.2, np.linspace(-2.6, 2.6, 13))
        lab = N("lines of D, ε/ε₀ = 4 (illustrative)", -3.5, -3.4, GREY_B, 21, 6)
        i = Q(r"\Phi_{\text{in}}=-\left(\frac{3}{\epsilon/\epsilon_0+2}\right)E_0\,r\cos\theta", 3.3, 2.1, 32, GLD)
        o = Q(r"\Phi_{\text{out}}=-E_0r\cos\theta+\left(\frac{\epsilon/\epsilon_0-1}{\epsilon/\epsilon_0+2}\right)E_0\frac{a^3}{r^2}\cos\theta", 3.3, 0.8, 30, EC, 6.8)
        n4 = N("(4.54)", 6.4, 0.0)
        e = Q(r"E_{\text{in}}=\frac{3}{\epsilon/\epsilon_0+2}\,E_0\;<E_0\quad(\epsilon>\epsilon_0)", 3.3, -0.9, 34, WHITE, 6.8)
        n5 = N("(4.55)", 6.4, -1.6)
        p = Q(r"p=4\pi\epsilon_0\left(\frac{\epsilon/\epsilon_0-1}{\epsilon/\epsilon_0+2}\right)a^3E_0", 3.3, -2.6, 36, PHI)
        bp = box(p)
        n6 = N("(4.56)", 6.4, -2.6)
        self.nar("Putting the coefficients back gives the potential in both regions.",
                 [FadeIn(h), FadeIn(sph), FadeIn(i)],
                 [FadeIn(o), FadeIn(n4)])
        self.nar("Here is the resulting picture, computed from those formulas. The lines crowd into the sphere.",
                 [cont(Create(lines), 4.0), FadeIn(lab)],
                 still())
        self.nar("Inside, the potential is linear in r cosine theta, so the field is uniform and parallel to the applied one.",
                 still())
        self.nar("Its strength is reduced when epsilon exceeds epsilon zero.",
                 [FadeIn(e), FadeIn(n5)])
        self.nar("Outside, we have the applied field plus the field of a dipole at the centre, with this moment.",
                 [FadeIn(p), Create(bp), FadeIn(n6)])

    def sc15_sphere_P(self):
        h = ttl("4.4  Polarization and surface charge of the sphere")
        def ball(cx, charges):
            c = P2(cx, 0.9)
            g = VGroup(Circle(radius=1.15, color=GREY_B, stroke_width=3).set_fill(GREY_D, 0.4).move_to(c))
            if not charges:
                g.add(*[vec(c + P2(-0.75, y), c + P2(0.75, y), WHITE, 4, 0.14) for y in (-0.55, 0.0, 0.55)])
            else:
                for t in np.linspace(-1.2, 1.2, 7):
                    s = 0.1 * np.cos(t) + 0.03
                    g.add(chg(c + 1.3 * P2(np.cos(t), np.sin(t)), 1, s), chg(c + 1.3 * P2(-np.cos(t), np.sin(t)), -1, s))
                g.add(*[vec(c + P2(0.75, y), c + P2(-0.75, y), EC, 4, 0.14) for y in (-0.55, 0.0, 0.55)])
            return g
        b1 = ball(-3.6, False)
        b2 = ball(3.6, True)
        t1 = N("polarization P", -3.6, -0.8, WHITE, 23, 4)
        t2 = N("its charge and the opposing field", 3.6, -0.8, EC, 22, 6.6)
        a = Q(r"\mathbf{P}=(\epsilon-\epsilon_0)\mathbf{E}=3\epsilon_0\left(\frac{\epsilon/\epsilon_0-1}{\epsilon/\epsilon_0+2}\right)\mathbf{E}_0", -3.4, -1.75, 32, GLD, 6.6)
        na = N("(4.57)", -3.4, -2.65)
        s = Q(r"\sigma_{\text{pol}}=\frac{\mathbf{P}\cdot\mathbf{r}}{r}=3\epsilon_0\left(\frac{\epsilon/\epsilon_0-1}{\epsilon/\epsilon_0+2}\right)E_0\cos\theta", 3.4, -1.75, 32, EC, 6.6)
        ns = N("(4.58)", 3.4, -2.65)
        v = N("P times the volume 4πa³/3 equals the dipole moment (4.56)", 0, -3.45, GRNc, 23, 12)
        self.nar("The dipole moment is the volume integral of the polarization. Inside the sphere P is constant.",
                 [FadeIn(h), FadeIn(b1), FadeIn(t1)],
                 [FadeIn(a), FadeIn(na)])
        self.nar("Multiply it by the volume of the sphere and you recover exactly the moment we found.",
                 FadeIn(v))
        self.nar("The surface density of polarization charge is the normal component of P. It varies as cosine theta.",
                 [FadeIn(b2), FadeIn(t2)],
                 [FadeIn(s), FadeIn(ns)])
        self.nar("That charge makes a field inside, pointing against the applied field. This is why the internal field is reduced.",
                 still(),
                 still())

    def sc16_cavity(self):
        h = ttl("4.4  A spherical cavity in a dielectric")
        c = P2(-3.5, -0.2)
        a = 1.3
        med = Rectangle(width=6.6, height=5.4, stroke_width=0).set_fill(GLD, 0.14).move_to(c)
        hole = Circle(radius=a, color=GREY_B, stroke_width=3).set_fill(BG, 1).move_to(c)
        lines = sphere_lines(0.25, c, a, -6.7, -0.3, np.linspace(-2.4, 2.4, 13))
        lab = N("lines of D, medium ε/ε₀ = 4 (illustrative)", -3.5, -3.4, GREY_B, 21, 6)
        r = Q(r"\frac{\epsilon}{\epsilon_0}\ \longrightarrow\ \frac{\epsilon_0}{\epsilon}", 3.4, 2.0, 42, PHI)
        e = Q(r"E_{\text{in}}=\frac{3\epsilon}{2\epsilon+\epsilon_0}\,E_0\;>E_0\quad(\epsilon>\epsilon_0)", 3.4, 0.4, 36, GLD, 6.6)
        ne = N("(4.59)", 3.4, -0.55)
        p = Q(r"p=4\pi\epsilon_0\left(\frac{\epsilon/\epsilon_0-1}{2\epsilon/\epsilon_0+1}\right)a^3E_0", 3.4, -1.8, 36, EC)
        np_ = N("(4.60) dipole outside, pointing against the applied field", 3.4, -2.8, GREY_B, 22, 6.5)
        self.nar("The opposite problem is a spherical cavity cut in a dielectric, with a uniform field applied far away.",
                 [FadeIn(h), FadeIn(med), FadeIn(hole)])
        self.nar("The boundary conditions have the same form. Only the ratio of permittivities is inverted.",
                 still(),
                 FadeIn(r))
        self.nar("So we simply replace epsilon over epsilon zero by its reciprocal in the sphere results.",
                 [cont(Create(lines), 4.0), FadeIn(lab)])
        self.nar("The field in the cavity is again uniform, but now it is stronger than the applied field.",
                 [FadeIn(e), FadeIn(ne)])
        self.nar("Outside it is the applied field plus a dipole field, with the dipole pointing the opposite way.",
                 [FadeIn(p), FadeIn(np_)])

    # ------------------------------------------------------------------ 4.5
    def sc17_local(self):
        h = ttl("4.5  The field that acts on a molecule")
        rng = np.random.RandomState(7)
        c = P2(-3.6, -0.3)
        dots = VGroup()
        for i in range(-5, 6):
            for j in range(-5, 6):
                p = P2(i * 0.48, j * 0.48)
                if np.linalg.norm(p) < 2.7:
                    dots.add(vec(c + p + P2(-0.17, 0), c + p + P2(0.17, 0), GREY_B, 3, 0.13))
        me = Circle(radius=0.22, color=GLD, stroke_width=4).move_to(c)
        sph = DashedVMobject(Circle(radius=1.3, color=GRNc, stroke_width=4).move_to(c), num_dashes=30)
        a = Q(r"\mathbf{P}=\epsilon_0\chi_e\mathbf{E}\quad(\text{macroscopic }\mathbf{E})", 3.2, 2.2, 34, EC, 6.6)
        b = Q(r"\text{field at a molecule}=\mathbf{E}+\mathbf{E}_i", 3.2, 1.0, 34, GLD)
        c_ = Q(r"\mathbf{E}_i=\mathbf{E}_{\text{near}}-\mathbf{E}_P", 3.2, -0.3, 40, WHITE)
        nc = N("(4.61)", 3.2, -1.2)
        t1 = N("E_near: the true contribution of the close neighbours", 3.2, -2.05, GRNc, 22, 6.5)
        t2 = N("E_P: the same neighbours, treated as a smooth continuum", 3.2, -3.05, PHI, 22, 6.5)
        self.nar("Sections five and six connect the measured susceptibility to properties of single molecules, using classical models.",
                 [FadeIn(h), FadeIn(dots)],
                 still())
        self.nar("The susceptibility is defined using the macroscopic field. But a molecule does not feel that average field.",
                 FadeIn(a),
                 FadeIn(me))
        self.nar("In a thin gas the difference is small. In a dense medium, the polarized neighbours add an internal field E i.",
                 still(),
                 FadeIn(b))
        self.nar("To find it, draw a sphere around our molecule, small for us but containing very many molecules.",
                 Create(sph))
        self.nar("We remove the smoothed, continuum contribution of those neighbours, and put back their true contribution.",
                 [FadeIn(c_), FadeIn(nc)],
                 still())
        self.nar("The first piece is the real field of the near molecules. The second is what the continuum description had assigned to them.",
                 FadeIn(t1),
                 FadeIn(t2))

    def sc18_EP(self):
        h = ttl("4.5  The continuum part")
        a = Q(r"\mathbf{p}=\frac{4\pi R^3}{3}\,\mathbf{P}", 0, 2.1, 42, GLD)
        t = N("sphere of radius R, small enough that P is constant inside", 0, 1.1, GREY_B, 23, 11)
        b = Q(r"\mathbf{E}_P=\frac{3}{4\pi R^3}\int_{r<R}\mathbf{E}\,d^3x=-\frac{\mathbf{P}}{3\epsilon_0}", 0, -0.1, 42, EC)
        bb = box(b)
        nb = N("(4.62), using (4.18)", 0, -1.2)
        c = Q(r"\mathbf{E}_i=\frac{1}{3\epsilon_0}\mathbf{P}+\mathbf{E}_{\text{near}}", 0, -2.4, 42, WHITE)
        nc = N("(4.63)", 0, -3.45)
        self.nar("The continuum part is easy, thanks to the integral we proved in section one.",
                 FadeIn(h),
                 still())
        self.nar("The sphere carries a total dipole moment equal to its volume times P.",
                 [FadeIn(a), FadeIn(t)])
        self.nar("The average field inside a sphere is its volume integral divided by the volume, and that integral is minus p over three epsilon zero.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("So the average is minus P over three epsilon zero.",
                 Create(bb))
        self.nar("Therefore the internal field is plus P over three epsilon zero, plus whatever the near molecules really produce.",
                 [FadeIn(c), FadeIn(nc)])

    def sc19_lorentz(self):
        h = ttl("4.5  Lorentz: a simple cubic lattice")
        def pr(i, j, k):
            return P2(-4.6 + 1.25 * i + 0.55 * k, -0.7 + 1.25 * j + 0.4 * k)
        edges = VGroup()
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                edges.add(Line(pr(i, j, -1), pr(i, j, 1), color=GREY_D, stroke_width=2))
        for k in (-1, 0, 1):
            for j in (-1, 0, 1):
                edges.add(Line(pr(-1, j, k), pr(1, j, k), color=GREY_D, stroke_width=2))
            for i in (-1, 0, 1):
                edges.add(Line(pr(i, -1, k), pr(i, 1, k), color=GREY_D, stroke_width=2))
        dips = VGroup(*[vec(pr(i, j, k) + P2(-0.1, -0.2), pr(i, j, k) + P2(0.1, 0.2), WHITE, 3, 0.1) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) if (i, j, k) != (0, 0, 0)])
        org = Dot(pr(0, 0, 0), radius=0.12, color=GLD)
        al = N("spacing a", -4.6, -3.0, GREY_B, 22, 3)
        a = Q(r"\mathbf{E}=\sum_{ijk}\frac{3(\mathbf{p}\cdot\mathbf{x}_{ijk})\mathbf{x}_{ijk}-x_{ijk}^2\,\mathbf{p}}{4\pi\epsilon_0\,x_{ijk}^5}", 3.0, 2.0, 32, EC)
        na = N("(4.64), with x = (ia, ja, ka)", 3.0, 0.95, GREY_B, 21, 6.8)
        b = Q(r"E_1=\sum_{ijk}\frac{3(i^2p_1+ij\,p_2+ik\,p_3)-(i^2+j^2+k^2)p_1}{4\pi\epsilon_0a^3\,(i^2+j^2+k^2)^{5/2}}", 3.0, -0.2, 30, WHITE, 7.4)
        nb = N("(4.65)", 6.4, -1.05)
        c = Q(r"\sum\frac{i^2}{(i^2+j^2+k^2)^{5/2}}=\sum\frac{j^2}{(\ldots)^{5/2}}=\sum\frac{k^2}{(\ldots)^{5/2}}", 3.0, -1.85, 28, GREY_A, 7.4)
        d = Q(r"E_1=\sum_{ijk}\frac{[3i^2-(i^2+j^2+k^2)]\,p_1}{4\pi\epsilon_0a^3\,(i^2+j^2+k^2)^{5/2}}=0", 3.0, -3.15, 32, GLD, 7.4)
        nd = N("(4.66)", -1.6, -3.3)
        self.nar("The near field is harder. Lorentz showed that it vanishes at any site of a simple cubic lattice.",
                 [FadeIn(h), Create(edges)],
                 FadeIn(org))
        self.nar("Give every molecule in the sphere the same dipole moment p, all pointing the same way.",
                 [FadeIn(dips), FadeIn(al)])
        self.nar("The field at the origin is the sum of the dipole fields of all the others.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("Write out its x component in terms of the integers i, j and k that label the sites.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("The indices run equally over positive and negative values, so the cross terms i j and i k cancel in pairs.",
                 still())
        self.nar("The cube treats its three axes alike, so the sums with i squared, j squared and k squared are equal.",
                 FadeIn(c))
        self.nar("Then three i squared sums to the same as i squared plus j squared plus k squared, and the x component vanishes.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("The other two components vanish in the same way.",
                 still())

    def sc20_cm(self):
        h = ttl("4.5  The Clausius-Mossotti relation")
        a = N("E_near = 0 also for random (amorphous) media; other lattices need a traceless tensor", 0, 2.55, GREY_B, 22, 12.5)
        b = Q(r"\mathbf{P}=N\langle\mathbf{p}_{\text{mol}}\rangle,\qquad\langle\mathbf{p}_{\text{mol}}\rangle=\epsilon_0\gamma_{\text{mol}}(\mathbf{E}+\mathbf{E}_i)", 0, 1.55, 34, WHITE, 11)
        nb = N("(4.67) γ: molecular polarizability", 0, 0.75, GREY_B, 22, 8)
        c = Q(r"\mathbf{P}=N\gamma_{\text{mol}}\left(\epsilon_0\mathbf{E}+\tfrac13\mathbf{P}\right)", -3.2, -0.3, 36, GLD)
        nc = N("(4.68)", -3.2, -1.15)
        d = Q(r"\chi_e=\frac{N\gamma_{\text{mol}}}{1-\frac13N\gamma_{\text{mol}}}", -3.2, -2.3, 40, EC)
        nd = N("(4.69)", -3.2, -3.4)
        e = Q(r"\gamma_{\text{mol}}=\frac{3}{N}\left(\frac{\epsilon/\epsilon_0-1}{\epsilon/\epsilon_0+2}\right)", 3.2, -0.25, 40, PHI)
        be = box(e)
        ne = N("(4.70) Mossotti 1850, Clausius 1879", 3.2, -1.35, GREY_B, 21, 6)
        f = N("(ε/ε₀ − 1)/(ε/ε₀ + 2) proportional to the density: best for gases, rough for liquids and solids", 3.2, -2.3, GRNc, 22, 6.2)
        g = N("optics: with n² for ε/ε₀ it is the Lorenz-Lorentz equation", 3.2, -3.4, GREY_B, 21, 6.4)
        self.nar("The same symmetry argument suggests zero near field for a completely random arrangement. We adopt that as a working assumption.",
                 [FadeIn(h), FadeIn(a)],
                 still())
        self.nar("Now define the molecular polarizability, the average dipole moment divided by epsilon zero times the field at the molecule.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Insert the internal field P over three epsilon zero. The polarization appears on both sides.",
                 [FadeIn(c), FadeIn(nc)],
                 still())
        self.nar("Solve for P and compare with epsilon zero chi E. This gives the susceptibility in terms of the microscopic polarizability.",
                 [FadeIn(d), FadeIn(nd)],
                 still())
        self.nar("Invert it, using epsilon over epsilon zero equals one plus chi.",
                 [FadeIn(e), Create(be)])
        self.nar("This is the Clausius Mossotti equation. It predicts that this particular combination scales with density.",
                 FadeIn(ne),
                 FadeIn(f))
        self.nar("At optical frequencies the dielectric constant is the square of the refractive index, and the relation gets another name.",
                 FadeIn(g))

    # ------------------------------------------------------------------ 4.6
    def sc21_spring(self):
        h = ttl("4.6  Induced dipoles: a charge on a spring")
        t = N("two sources of polarization: induced distortion, and alignment of permanent dipoles", 0, 2.55, GREY_B, 22, 12.5)
        nuc = Dot(P2(-5.0, 0.3), radius=0.16, color=BLUEc)
        x = ValueTracker(0.0)

        def spr():
            s = x.get_value()
            n = 14
            pts = [P2(-5.0 + (1.2 + s) * k / n, 0.3 + (0.0 if k in (0, n) else 0.18 * (-1) ** k)) for k in range(n + 1)]
            return VGroup(polyline(pts, GREY_B, 3), chg(P2(-3.8 + s, 0.3), 1, 0.2))

        sp = always_redraw(spr)
        ef = vec(P2(-5.0, 1.4), P2(-3.2, 1.4), EC, 4)
        el = Q(r"\mathbf{E}", -2.8, 1.4, 32, EC)
        a = Q(r"\mathbf{F}=-m\omega_0^2\,\mathbf{x}", 2.8, 1.4, 38)
        na = N("(4.71)", 5.8, 1.4)
        b = Q(r"m\omega_0^2\,\mathbf{x}=e\,\mathbf{E}", 2.8, 0.3, 38)
        c = Q(r"\mathbf{p}_{\text{mol}}=e\,\mathbf{x}=\frac{e^2}{m\omega_0^2}\,\mathbf{E}", 2.8, -1.0, 40, GLD)
        nc = N("(4.72)", 6.4, -1.0)
        d = Q(r"\gamma=\frac{e^2}{m\omega_0^2\epsilon_0}", -3.6, -1.8, 40, EC)
        e = Q(r"\gamma_{\text{mol}}=\frac{1}{\epsilon_0}\sum_j\frac{e_j^2}{m_j\omega_j^2}", 2.8, -2.7, 40, PHI)
        be = box(e)
        ne = N("(4.73) several bound charges", -3.6, -2.85, GREY_B, 21, 5.5)
        self.nar("The polarization of a material arises in two ways. A field can distort molecules, or it can line up dipoles that already exist.",
                 FadeIn(h),
                 FadeIn(t))
        self.nar("For induced moments, model each electron or ion as a charge held by a linear restoring force.",
                 [FadeIn(nuc), FadeIn(sp)],
                 [FadeIn(a), FadeIn(na)])
        self.nar("A field displaces it until the spring balances the electric force.",
                 [Create(ef), FadeIn(el), cont(x.animate.set_value(0.8), 2.0)],
                 FadeIn(b))
        self.nar("The induced dipole moment is charge times displacement, and it is proportional to the field.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("So the polarizability is e squared over m omega zero squared epsilon zero.",
                 FadeIn(d))
        self.nar("With several bound charges, of different masses and frequencies, the contributions simply add.",
                 [FadeIn(e), Create(be), FadeIn(ne)])

    def sc22_estimates(self):
        h = ttl("4.6  How big is it?")
        a = Q(r"\gamma\ \text{is a volume:}\quad\gamma_{\text{el}}\lesssim10^{-29}\ \text{m}^3\ (\text{molecular size})", -0.2, 2.3, 32, WHITE, 12)
        b = Q(r"\lambda\approx3000\ \text{\AA}\ \Rightarrow\ \omega\approx6\times10^{15}\ \text{s}^{-1}", -0.2, 1.3, 32, GREY_A)
        c = Q(r"\gamma_{\text{el}}\sim\frac{e^2}{m\omega^2\epsilon_0}\approx8.8\times10^{-29}\ \text{m}^3", -0.2, 0.2, 34, GLD)
        nc = N("our arithmetic; the text prints 0.88 × 10⁻²⁹", 4.8, 0.2, GREY_B, 20, 3.8)
        d = Q(r"\text{gas at NTP: }N=2.7\times10^{25}\ \text{m}^{-3}\ \Rightarrow\ \chi_e\lesssim10^{-3}", -0.2, -0.95, 32, EC)
        base = -3.2
        rows = [("air", "1.00054", 0.00054), ("ammonia", "1.0072", 0.0072), ("methyl alcohol", "1.0057", 0.0057), ("helium", "1.000068", 0.000068)]
        bars = VGroup()
        for i, (nm, lab, v) in enumerate(rows):
            y = -1.75 - 0.45 * i
            L = 1.1 * (np.log10(v) + 5)
            bars.add(VGroup(N(nm, -4.7, y, GREY_B, 21, 3), Rectangle(width=L, height=0.28, stroke_width=0).set_fill(EC, 0.9).move_to(P2(-3.2 + L / 2, y)),
                            N(lab, -3.2 + L + 0.85, y, WHITE, 21, 2)))
        t = N("vapours and gases: ε/ε₀ (bar length: log of ε/ε₀ − 1)", 0, -3.65, GREY_B, 20, 12)
        s = N("solids and liquids: N ~ 10²⁸ to 10²⁹ m⁻³, so χ of order 1 (within a factor 10)", 4.1, -2.4, GRNc, 22, 4.8)
        self.nar("Let us estimate the size. The polarizability has the dimensions of a volume, so it cannot much exceed the size of a molecule.",
                 FadeIn(h),
                 FadeIn(a))
        self.nar("Alternatively, electrons are bound with frequencies like those of light. Take a wavelength of three thousand angstroms.",
                 still(),
                 FadeIn(b))
        self.nar("Putting in the electron charge and mass gives a few times ten to the minus twenty nine cubic metres.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("For a gas at normal temperature and pressure, the susceptibility should then be about a thousandth or less.",
                 FadeIn(d))
        self.nar("Experiment agrees. Air, ammonia, methyl alcohol vapour and helium differ from one by only a few parts in a thousand, or less.",
                 FadeIn(bars),
                 FadeIn(t))
        self.nar("In solids and liquids the molecules are thousands of times denser, and susceptibilities of order unity are indeed observed.",
                 FadeIn(s))

    def sc23_thermal(self):
        h = ttl("4.6  Does heat change the induced moment?")
        a = Q(r"f(H)=e^{-H/kT}", -4.0, 2.2, 36, GLD)
        na = N("(4.74) Boltzmann factor", -4.0, 1.4, GREY_B, 21, 4)
        b = Q(r"H=\frac{\mathbf{p}^2}{2m}+\frac m2\,\omega_0^2\mathbf{x}^2-eEz", 2.3, 2.2, 36)
        nb = N("(4.75) p is momentum here", 2.3, 1.3, GREY_B, 21, 6)
        c = Q(r"\langle p_{\text{mol}}\rangle=\frac{\int d^3p\int d^3x\,(ez)\,f(H)}{\int d^3p\int d^3x\,f(H)}", -3.5, 0.05, 32, EC, 6.4)
        nc = N("(4.76)", -3.5, -0.95)
        d = Q(r"\mathbf{x}'=\mathbf{x}-\frac{eE\,\hat{\mathbf z}}{m\omega_0^2},\quad H=\frac{\mathbf{p}^2}{2m}+\frac{m\omega_0^2}{2}\mathbf{x}'^2-\frac{e^2E^2}{2m\omega_0^2}", 3.4, 0.05, 30, WHITE, 6.6)
        nd = N("(4.77)", 3.4, -0.95)
        e = Q(r"\langle p_{\text{mol}}\rangle=\frac{\int d^3p\int d^3x'\left(ez'+\frac{e^2E}{m\omega_0^2}\right)f(H)}{\int d^3p\int d^3x'\,f(H)}=\frac{e^2}{m\omega_0^2}E", 0, -2.25, 34, GLD, 11.5)
        ne = N("(4.78): H is even in z′, so the z′ term integrates to zero", 0, -3.45, GREY_B, 22, 12)
        self.nar("Thermal motion shakes the charges. Could it change this result? Statistical mechanics weights each state by a function of the energy.",
                 FadeIn(h),
                 still(),
                 [FadeIn(a), FadeIn(na)])
        self.nar("For the bound charge in a field along z, the energy is kinetic, plus spring, plus field terms.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("The average dipole moment is the weighted average of e z over positions and momenta.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("Complete the square by measuring position from the new equilibrium point.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("The energy is now even in the new coordinate, so only the constant shift survives the average.",
                 [FadeIn(e), FadeIn(ne)])
        self.nar("The induced moment is exactly what we found without thermal motion, whatever the temperature.",
                 still())

    def sc24_orient(self):
        h = ttl("4.6  Orientation of permanent dipoles")
        rng = np.random.RandomState(3)
        pos = [P2(-6.0 + 0.9 * i, -1.3 + 0.9 * j) for i in range(5) for j in range(4)]
        ang = rng.uniform(0, TAU, len(pos))
        ang2 = [np.arctan2(np.sin(t), np.cos(t) + 1.1) for t in ang]
        def dips(angs):
            return VGroup(*[vec(p - 0.3 * P2(np.cos(t), np.sin(t)), p + 0.3 * P2(np.cos(t), np.sin(t)), WHITE, 4, 0.12) for p, t in zip(pos, angs)])
        d0 = dips(ang)
        d1 = dips(ang2)
        ef = VGroup(vec(P2(-5.6, 2.2), P2(-3.6, 2.2), EC, 4), Q(r"\mathbf{E}", -3.1, 2.2, 32, EC))
        t = N("polar molecules (HCl, H₂O); Debye, 1912", -4.2, -2.6, GLD, 22, 5.5)
        a = Q(r"H=H_0-\mathbf{p}_0\cdot\mathbf{E}", 2.8, 2.1, 38)
        na = N("(4.79) H₀: internal coordinates only", 2.8, 1.25, GREY_B, 21, 6)
        b = Q(r"\langle p_{\text{mol}}\rangle=\frac{\int d\Omega\;p_0\cos\theta\,\exp\!\left(\frac{p_0E\cos\theta}{kT}\right)}{\int d\Omega\,\exp\!\left(\frac{p_0E\cos\theta}{kT}\right)}", 2.8, -0.1, 34, EC, 7)
        nb = N("(4.80)", 6.4, -1.0)
        c = Q(r"\frac{p_0E}{kT}\ll1:\quad e^{x\cos\theta}\simeq1+x\cos\theta,\quad\langle\cos^2\theta\rangle=\tfrac13", 2.8, -1.7, 30, GREY_A, 7.4)
        d = Q(r"\langle p_{\text{mol}}\rangle\simeq\frac13\,\frac{p_0^2}{kT}\,E", 2.8, -3.0, 40, GLD)
        bd = box(d)
        nd = N("(4.81)", 6.0, -3.0)
        self.nar("The second mechanism applies to molecules with a permanent dipole moment p zero, such as water or hydrogen chloride.",
                 [FadeIn(h), FadeIn(d0)],
                 FadeIn(t))
        self.nar("With no field, thermal agitation keeps them randomly oriented and the net moment is zero.",
                 still())
        self.nar("A field favours the low energy orientation, along the field, so an average moment appears.",
                 [FadeIn(ef), Transform(d0, d1)])
        self.nar("The energy of a molecule is its internal energy minus p zero dot E.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("Average over all directions with the Boltzmann weight. Only the component along the field survives.",
                 [FadeIn(b), FadeIn(nb)],
                 still())
        self.nar("Except at low temperatures, the field energy is tiny compared with k T, so expand the exponential.",
                 FadeIn(c))
        self.nar("The average moment is one third p zero squared over k T, times E. Heat fights the alignment.",
                 [FadeIn(d), Create(bd), FadeIn(nd)],
                 still())

    def sc25_gammaT(self):
        h = ttl("4.6  Separating the two effects")
        a = Q(r"\gamma_{\text{mol}}\simeq\gamma_i+\frac{1}{3\epsilon_0}\,\frac{p_0^2}{kT}", 0, 2.25, 42, GLD)
        ba = box(a)
        na = N("(4.82) induced (electronic and ionic) plus orientation", 0, 1.2, GREY_B, 22, 10)
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 5, 1], x_length=6.0, y_length=3.6, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 2}).move_to(P2(-2.6, -1.4))
        xl = Q("1/T", -2.6, -3.55, 30, GREY_B)
        yl = Q(r"\gamma_{\text{mol}}", -6.3, 0.2, 30, GREY_B)
        p1 = ax.plot(lambda x: 0.8 + 1.0 * x, x_range=[0.3, 3.9], color=EC, stroke_width=4)
        p2 = ax.plot(lambda x: 1.3 + 0.45 * x, x_range=[0.3, 3.9], color=PHI, stroke_width=4)
        np_ = ax.plot(lambda x: 2.0, x_range=[0.3, 3.9], color=GRNc, stroke_width=4)
        l1 = N("polar", 1.3, -0.2, EC, 22, 2)
        l2 = N("polar", 1.3, -0.9, PHI, 22, 2)
        l3 = N("nonpolar", 1.4, -2.0, GRNc, 22, 2)
        t = N("form a + b/T: the slope measures p₀, the intercept γ_i (schematic)", 4.1, -0.2, GREY_B, 22, 4.6)
        v = N("observed p₀ ~ electron charge × 10⁻⁸ cm, a molecular size", 4.1, -2.3, GLD, 22, 4.6)
        self.nar("In general both kinds of polarization are present, and the molecular polarizability is their sum.",
                 [FadeIn(h), FadeIn(a), Create(ba), FadeIn(na)])
        self.nar("Plot it against one over temperature.",
                 [Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("A nonpolar substance gives a flat line.",
                 [Create(np_), FadeIn(l3)])
        self.nar("A polar substance gives a sloping straight line.",
                 [Create(p1), Create(p2), FadeIn(l1), FadeIn(l2)])
        self.nar("So experiment can separate the two. The slope gives the permanent moment, and the intercept the induced part.",
                 FadeIn(t),
                 still())
        self.nar("The measured permanent moments of polar molecules are about an electron charge times an atomic distance.",
                 FadeIn(v))

    # ------------------------------------------------------------------ 4.7
    def sc26_dW(self):
        h = ttl("4.7  Energy in a dielectric")
        a = Q(r"W=\frac12\int\rho(\mathbf{x})\,\Phi(\mathbf{x})\,d^3x", -3.4, 2.1, 36, GREY_A)
        na = N("(4.83) free space result: does it still hold?", -3.4, 1.2, GREY_B, 22, 6)
        t = N("in matter, work also goes into polarizing the medium", 3.5, 2.0, GLD, 23, 6)
        b = Q(r"\delta W=\int\delta\rho(\mathbf{x})\,\Phi(\mathbf{x})\,d^3x", -3.4, 0.0, 36, EC)
        nb = N("(4.84) Φ from the charge already present", -3.4, -0.85, GREY_B, 21, 6)
        c = Q(r"\delta\rho=\nabla\cdot(\delta\mathbf{D})", 3.4, 0.0, 36, PHI)
        nc = N("(4.85)", 3.4, -0.85)
        d = Q(r"\int\Phi\,\nabla\cdot\delta\mathbf{D}\,d^3x=-\int\nabla\Phi\cdot\delta\mathbf{D}\,d^3x", 0, -1.85, 32, GREY_A)
        e = Q(r"\delta W=\int\mathbf{E}\cdot\delta\mathbf{D}\,d^3x", 0, -3.05, 40, GLD)
        be = box(e)
        ne = N("(4.86) localized charge", 4.6, -3.05, GREY_B, 21, 4)
        self.nar("In free space the energy is one half the integral of charge density times potential. In matter we cannot just carry it over.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)],
                 still())
        self.nar("That formula came from bringing charges in bit by bit. Now work is also spent in polarizing the medium.",
                 still(),
                 FadeIn(t))
        self.nar("So assume nothing about the response, and add a small amount of free charge to what is already there.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Since the divergence of D is rho, the added charge is the divergence of the change in D.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("Integrate by parts. The surface term vanishes for localized charge.",
                 FadeIn(d),
                 still())
        self.nar("Minus the gradient of the potential is E, so the work done is the integral of E dot delta D.",
                 [FadeIn(e), Create(be), FadeIn(ne)])

    def sc27_linear(self):
        h = ttl("4.7  Linear and nonlinear media")
        a = Q(r"W=\int d^3x\int_0^{D}\mathbf{E}\cdot\delta\mathbf{D}", -3.4, 2.2, 36, GLD)
        na = N("(4.87)", -3.4, 1.35)
        b = Q(r"\text{linear:}\quad\mathbf{E}\cdot\delta\mathbf{D}=\tfrac12\,\delta(\mathbf{E}\cdot\mathbf{D})", -3.4, 0.4, 34, EC)
        nb = N("(4.88)", -3.4, -0.35)
        c = Q(r"W=\frac12\int\mathbf{E}\cdot\mathbf{D}\,d^3x", -3.4, -1.35, 42, EC)
        bc = box(c)
        nc = N("(4.89), equivalent to (4.83)", -3.4, -2.4, GREY_B, 21, 6)
        d = N("(4.83) holds in matter only if the response is linear", -3.4, -3.35, GRNc, 23, 6.5)
        o1, o2 = P2(3.4, 1.0), P2(3.4, -2.0)
        ax1 = VGroup(vec(o1 + P2(-1.8, 0), o1 + P2(1.9, 0), GREY_B, 2.5), vec(o1 + P2(0, -0.6), o1 + P2(0, 1.6), GREY_B, 2.5))
        lin = Line(o1, o1 + P2(1.4, 1.2), color=EC, stroke_width=4)
        area = Polygon(o1, o1 + P2(1.4, 1.2), o1 + P2(0, 1.2), stroke_width=0).set_fill(EC, 0.35)
        tl = N("linear: area is half of E·D", 5.4, 0.5, EC, 20, 2.6)
        axl = VGroup(Q("D", o1[0] - 0.35, o1[1] + 1.5, 26), Q("E", o1[0] + 2.15, o1[1], 26))
        ax2 = VGroup(vec(o2 + P2(-1.9, 0), o2 + P2(1.9, 0), GREY_B, 2.5), vec(o2 + P2(0, -1.2), o2 + P2(0, 1.3), GREY_B, 2.5))
        up = ParametricFunction(lambda t: o2 + P2(1.5 * t, np.tanh(2.2 * (t - 0.3)) - 0.02 * 0), t_range=[-1, 1, 0.05], color=GLD, stroke_width=4)
        dn = ParametricFunction(lambda t: o2 + P2(1.5 * t, np.tanh(2.2 * (t + 0.3))), t_range=[-1, 1, 0.05], color=REDc, stroke_width=4)
        tnl = N("hysteresis: depends on history", 3.4, -3.55, GLD, 21, 5)
        self.nar("Build the field up from zero to its final value, and the total energy is this double integral.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("If the medium is linear, E dot delta D is half the change of E dot D.",
                 [FadeIn(b), FadeIn(nb)],
                 )
        self.nar("Then the integral can be done at once.",
                 [FadeIn(c), Create(bc), FadeIn(nc)])
        self.nar("On a graph of D against E, the work is the shaded area, a simple triangle for a linear medium.",
                 [FadeIn(ax1), FadeIn(axl)],
                 [Create(lin), FadeIn(area), FadeIn(tl)])
        self.nar("So the free space formula survives, but only for linear behaviour.",
                 FadeIn(d))
        self.nar("Otherwise the path matters. With hysteresis, the energy of a final state depends on the past history of the system.",
                 [FadeIn(ax2), Create(up), Create(dn)],
                 FadeIn(tnl))

    def sc28_insert(self):
        h = ttl("4.7  Inserting a dielectric body, sources fixed")
        src = VGroup(*[chg(P2(-6.2, y), 1, 0.15) for y in (-0.6, 0.2, 1.0)])
        sl = N("fixed charges ρ₀", -5.5, -1.3, GLD, 21, 2.6)
        fl = VGroup(*[vec(P2(-5.8, y), P2(-2.2, y), EC, 2.5, 0.14) for y in (-0.6, 0.2, 1.0)])
        body = blob(P2(-3.3, 0.2), 0.8, 0.95, PHI, 0.45)
        bl = Q(r"V_1,\ \epsilon_1", -3.3, 1.7, 30, PHI)
        ol = Q(r"\epsilon_0\ \text{outside}", -3.6, -1.9, 28, GREY_B)
        a = Q(r"W_0=\frac12\int\mathbf{E}_0\cdot\mathbf{D}_0\,d^3x,\qquad\mathbf{D}_0=\epsilon_0\mathbf{E}_0", 2.6, 2.1, 30, WHITE, 8)
        b = Q(r"W_1=\frac12\int\mathbf{E}\cdot\mathbf{D}\,d^3x,\qquad\mathbf{D}=\epsilon\mathbf{E}", 2.6, 0.9, 30, WHITE, 8)
        c = Q(r"W=W_1-W_0=\frac12\int(\mathbf{E}\cdot\mathbf{D}-\mathbf{E}_0\cdot\mathbf{D}_0)\,d^3x", 2.6, -0.35, 32, GLD, 8.4)
        d = Q(r"=\frac12\int(\mathbf{E}\cdot\mathbf{D}_0-\mathbf{D}\cdot\mathbf{E}_0)\,d^3x+\frac12\int(\mathbf{E}+\mathbf{E}_0)\cdot(\mathbf{D}-\mathbf{D}_0)\,d^3x", 0, -2.7, 32, EC, 12.5)
        nd = N("(4.90)", 0, -3.55)
        self.nar("An important case is a dielectric object brought into a field whose source charges stay fixed.",
                 [FadeIn(h), FadeIn(src), FadeIn(sl), FadeIn(fl)])
        self.nar("At first the field is E zero, in a medium of permittivity epsilon zero, which need not be the vacuum value and may vary.",
                 [FadeIn(ol), FadeIn(a)])
        self.nar("Then insert a body of volume V one and permittivity epsilon one. The field changes to E.",
                 [FadeIn(body), FadeIn(bl)],
                 FadeIn(b))
        self.nar("We imagine epsilon varying rapidly but smoothly at the surface of the body, to avoid mathematical trouble.",
                 still())
        self.nar("The energy change is the difference of the two expressions.",
                 FadeIn(c))
        self.nar("Add and subtract cross terms, and it splits into two integrals.",
                 [FadeIn(d), FadeIn(nd)])

    def sc29_W(self):
        h = ttl("4.7  The energy of the inserted body")
        a = Q(r"\nabla\times(\mathbf{E}+\mathbf{E}_0)=0\ \Rightarrow\ \mathbf{E}+\mathbf{E}_0=-\nabla\Phi", 0, 2.35, 32, GREY_A)
        b = Q(r"I=-\frac12\int\nabla\Phi\cdot(\mathbf{D}-\mathbf{D}_0)\,d^3x=\frac12\int\Phi\,\nabla\cdot(\mathbf{D}-\mathbf{D}_0)\,d^3x=0", 0, 1.2, 32, WHITE, 12)
        t = N("because ∇·(D − D₀) = 0: the source charge ρ₀ is unaltered", 0, 0.4, GREY_B, 22, 11)
        c = Q(r"W=\frac12\int(\mathbf{E}\cdot\mathbf{D}_0-\mathbf{D}\cdot\mathbf{E}_0)\,d^3x", -3.4, -0.55, 32, EC, 6.4)
        nc = N("(4.91)", -3.4, -1.35)
        d = Q(r"W=-\frac12\int_{V_1}(\epsilon_1-\epsilon_0)\,\mathbf{E}\cdot\mathbf{E}_0\,d^3x", 3.4, -0.55, 32, GLD, 6.4)
        nd = N("(4.92) outside V₁, D = ε₀E", 3.4, -1.35, GREY_B, 21, 6)
        e = Q(r"W=-\frac12\int_{V_1}\mathbf{P}\cdot\mathbf{E}_0\,d^3x", -3.4, -2.4, 36, PHI)
        ne = N("(4.93) body in free space", -3.4, -3.35, GREY_B, 21, 6)
        f = Q(r"w=-\tfrac12\,\mathbf{P}\cdot\mathbf{E}_0", 3.4, -2.4, 40, PHI)
        bf = box(f)
        nf = N("(4.94) compare −p·E for a permanent dipole", 3.4, -3.35, GREY_B, 21, 6)
        self.nar("The second integral vanishes. The curl of E plus E zero is zero, so this sum is a gradient.",
                 [FadeIn(h), FadeIn(a)],
                 still())
        self.nar("Integrate by parts, and the derivative lands on D minus D zero.",
                 FadeIn(b))
        self.nar("Its divergence is zero, because inserting the body did not alter the source charges.",
                 FadeIn(t))
        self.nar("Only the first integral is left.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("It seems to cover all space, but outside the body D equals epsilon zero E, so the integrand cancels there.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("If the surroundings are empty space, the combination of permittivity and field is just the polarization.",
                 [FadeIn(e), FadeIn(ne)])
        self.nar("So the energy density is minus one half P dot E zero. The half appears because the moment is induced, not permanent.",
                 [FadeIn(f), Create(bf)],
                 FadeIn(nf))

    def sc30_force(self):
        h = ttl("4.7  Forces: fixed charges and fixed potentials")
        top = Line(P2(-6.4, 1.5), P2(-2.4, 1.5), color=WHITE, stroke_width=6)
        bot = Line(P2(-6.4, -0.3), P2(-2.4, -0.3), color=WHITE, stroke_width=6)
        x = ValueTracker(0.15)
        slab = always_redraw(lambda: Rectangle(width=max(4.0 * x.get_value(), 0.05), height=1.5, color=PHI,
                                              stroke_width=3).set_fill(PHI, 0.4).move_to(P2(-6.4 + 2.0 * x.get_value(), 0.6)))
        cl = N("capacitor with a sliding slab, ε = 3 ε₀ (illustrative)", -4.4, 2.2, GREY_B, 21, 5.4)
        a = Q(r"F_\xi=-\left(\frac{\partial W}{\partial\xi}\right)_{Q}", 2.8, 2.0, 40, EC)
        na = N("(4.95) charges fixed: ξ is a displacement of the body", 2.8, 0.8, GREY_B, 22, 7.6)
        b = N("a body with ε₁ > ε₀ is pulled towards stronger E₀", 2.8, -0.2, GLD, 23, 7.6)
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 3.2, 1], x_length=4.6, y_length=2.6, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 2}).move_to(P2(-4.2, -2.1))
        wq = ax.plot(lambda s: 1 / (1 + 2 * s), x_range=[0, 1], color=EC, stroke_width=4)
        wv = ax.plot(lambda s: 1 + 2 * s, x_range=[0, 1], color=GLD, stroke_width=4)
        lq = N("fixed Q", -1.25, -2.9, EC, 21, 2)
        lv = N("fixed V", -1.25, -1.0, GLD, 21, 2)
        xl = N("fraction inserted", -4.2, -3.65, GREY_B, 20, 4)
        c = N("with batteries, charge flows onto the electrodes and energy is supplied", 2.8, -1.3, GREY_B, 23, 7)
        d = Q(r"\text{at fixed }V:\ \text{does the force still point inwards?}", 2.8, -2.5, 30, WHITE, 7.6)
        self.nar("These formulas show that a body with larger permittivity than its surroundings tends to move towards stronger field.",
                 [FadeIn(h), Create(top), Create(bot), FadeIn(slab), FadeIn(cl)],
                 FadeIn(b))
        self.nar("With the source charges fixed, there is no outside supply of energy. So the change in field energy is a change in potential energy.",
                 still(),
                 still())
        self.nar("The force along a generalized displacement is then minus the derivative of the energy at constant charge.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("In practice the electrodes are often held at fixed potentials by batteries. Then charge flows as the dielectric moves.",
                 FadeIn(c),
                 still())
        self.nar("For a capacitor, the energy at fixed charge falls as the slab slides in, while at fixed voltage it rises.",
                 [Create(ax), Create(wq), FadeIn(lq), FadeIn(xl)],
                 [Create(wv), FadeIn(lv), cont(x.animate.set_value(0.85), 4.0)])
        self.nar("So which way is the force now? We must redo the calculation with the batteries included.",
                 FadeIn(d),
                 still())

    def sc31_fixedV(self):
        h = ttl("4.7  Two steps with batteries")
        a = Q(r"\delta W=\frac12\int(\rho\,\delta\Phi+\Phi\,\delta\rho)\,d^3x", -3.3, 2.2, 34, WHITE)
        na = N("(4.96) linear media", -3.3, 1.35, GREY_B, 21, 5)
        b = Q(r"\epsilon(\mathbf{x})\to\epsilon(\mathbf{x})+\delta\epsilon(\mathbf{x})", 3.4, 2.2, 34, PHI)
        nb = N("(4.97) the two terms are then unequal", 3.4, 1.35, GREY_B, 21, 6)
        t = N("changing ε changes the polarization charge; with all charges counted, the terms would be equal", 0, 0.55, GREY_B, 22, 12)
        s1 = N("step 1: batteries off, δρ = 0", -3.3, -0.35, EC, 23, 6.4)
        c = Q(r"\delta W_1=\frac12\int\rho\,\delta\Phi_1\,d^3x", -3.3, -1.25, 34, EC)
        nc = N("(4.98) same as (4.92)", -3.3, -2.05, GREY_B, 21, 6)
        s2 = N("step 2: reconnect, restore potentials: δΦ₂ = −δΦ₁", 3.4, -0.35, GLD, 23, 6.4)
        d = Q(r"\delta W_2=\frac12\int(\rho\,\delta\Phi_2+\Phi\,\delta\rho_2)\,d^3x=-2\,\delta W_1", 3.4, -1.25, 30, GLD, 6.6)
        nd = N("(4.99) the two parts are equal", 3.4, -2.05, GREY_B, 21, 6)
        e = Q(r"\delta W=-\frac12\int\rho\,\delta\Phi_1\,d^3x,\qquad\delta W_V=-\delta W_Q", -1.2, -2.85, 36, WHITE, 8.5)
        ne = N("(4.100), (4.101)", 4.8, -2.85, GREY_B, 21, 3)
        f = Q(r"F_\xi=+(\partial W/\partial\xi)_{V}", 0, -3.55, 32, GLD)
        nf = N("(4.102)", 2.6, -3.6, GREY_B, 21, 2)
        self.nar("For linear media the change in energy has two terms, one from the potential and one from the charge.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("If the dielectric properties stay fixed, the two terms are equal. If the permittivity changes, they need not be.",
                 still(),
                 [FadeIn(b), FadeIn(nb)])
        self.nar("The reason is the polarization charge, which changes even when the free charge does not.",
                 FadeIn(t))
        self.nar("Jackson splits the process. First disconnect the batteries, so the charges are frozen, and change the dielectric.",
                 FadeIn(s1),
                 [FadeIn(c), FadeIn(nc)])
        self.nar("Then reconnect them. Charge flows until the potentials on the electrodes return to their old values.",
                 FadeIn(s2),
                 still())
        self.nar("In this step the two terms are equal, and the energy change is minus twice that of the first step.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("Adding the steps, the change at fixed potential is exactly the negative of the change at fixed charge.",
                 [FadeIn(e), FadeIn(ne)])
        self.nar("So the mechanical force is plus the derivative of the energy at constant potential, the same physical force as before.",
                 [FadeIn(f), FadeIn(nf)])

    def sc32_summary(self):
        h = ttl("What to keep from 4.3 to 4.7")
        ps = VGroup(pill("P adds a bound charge −∇·P; D = ε₀E + P obeys ∇·D = ρ", GLD, 10.6, 0.75, 23),
                    pill("interfaces: normal D jumps by free σ, tangential E continuous", EC, 10.6, 0.75, 23),
                    pill("images, and Legendre series, work for dielectrics too", PHI, 10.6, 0.75, 23),
                    pill("Clausius-Mossotti links ε to molecules; γ = γ_i + p₀²/(3ε₀kT)", GRNc, 10.6, 0.75, 23),
                    pill("linear media: W = ½∫E·D; forces from W at fixed Q or V", BC, 10.6, 0.75, 23)).arrange(DOWN, buff=0.35).move_to(P2(0, -0.2))
        ps = with_icons(ps, ['bound', 'free', 'mirror', 'crowd', 'capacitor'])
        self.nar("Here is the picture to keep. Polarization produces bound charge, and the displacement D keeps track of the free charge alone.",
                 FadeIn(h),
                 FadeIn(ps[0]))
        self.nar("Matching conditions join different media, and both images and series solutions carry over.",
                 FadeIn(ps[1]),
                 FadeIn(ps[2]))
        self.nar("Molecular models explain the permittivity. And the energy of a linear dielectric is one half of E dot D.",
                 FadeIn(ps[3]),
                 FadeIn(ps[4]))

    def sc99_end(self):
        self.end_card("Lecture J08", "Boundary value problems in magnetostatics (Jackson chapter 5)")
