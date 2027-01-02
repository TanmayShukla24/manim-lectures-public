from ph import *
from jhelp_c import *
from up3d_K import *
from three_d import ThreeD


def mirror_path(n=1200, dt=0.01):
    """Boris push of a charge with q/M = 10 in B_z = 1 + (z/3)^2, B_rho = -(rho/2) dB_z/dz"""
    def B(p):
        x, y, z = p
        d = 2 * z / 9.0
        return np.array([-0.5 * x * d, -0.5 * y * d, 1 + (z / 3.0) ** 2])
    p = np.array([0.0, 0.15, 0.0])
    v = np.array([1.5, 0.0, 1.1])
    out = [p.copy()]
    for _ in range(n):
        t = 5.0 * dt * B(p)
        s = 2 * t / (1 + t @ t)
        v = v + np.cross(v + np.cross(v, t), s)
        p = p + v * dt
        out.append(p.copy())
    return np.array(out)


def hyperfine_wavelength(coef):
    """wavelength of the 1s singlet-triplet splitting from (5.74) with contact coefficient coef"""
    mu_e = 2.00232 * 9.2740e-24  # g_e * Bohr magneton
    mu_p = 5.58569 * 5.0508e-27  # g_p * nuclear magneton
    psi2 = 1 / (np.pi * (5.29177e-11) ** 3)
    dE = 1e-7 * abs(coef) * psi2 * mu_e * mu_p
    return 6.62607e-34 * 2.99792e8 / dE


class J09(Up3K, ThreeD, ThreeDScene, PH):
    def sc00_title(self):
        self.title_card("Lecture J09", "Magnetic multipole moments")

    # ------------------------------------------------------------------ 5.6
    def sc01_setup(self):
        self.look(68, -70, at=(-4.4, -0.4))
        h = self.hud(ttl("A localized current distribution"))
        bl = shell((0, 0, 0), 1.15, RHO, 0.07, (7, 14), 0.3)
        cur = key(VGroup(loop3d((0.1, 0, 0.25), 0.72, (0.25, 0.1, 1), w=4),
                         loop3d((-0.15, 0.1, -0.3), 0.62, (1, 0.3, 0.5), w=4),
                         loop3d((0.25, -0.1, -0.1), 0.52, (-0.2, 1, 0.4), w=4)))
        O = cloud3([(0, 0, 0)], WHITE, 11, 1.0)
        src, P = (0.6, -0.2, 0.55), (3.0, 0.0, 2.3)
        xs = arrow3((0, 0, 0), src, GLD, 5)
        xsl = self.tag(r"\mathbf{x}'", (0.5, -0.5, 0.95), GLD)
        pv = key(arrow3((0, 0, 0), P, EC, 5, 0.25))
        pl = self.tag(r"\mathbf{x}\ (P)", (2.9, 0, 2.75), EC)
        a = Q(r"\frac{1}{|\mathbf{x}-\mathbf{x}'|}=\frac{1}{|\mathbf{x}|}+\frac{\mathbf{x}\cdot\mathbf{x}'}{|\mathbf{x}|^3}+\cdots", 3.0, 1.2, 36, WHITE, 7)
        na = N("valid for |x| much larger than |x'|", 3.0, 0.15, GREY_B, 22, 6.5)
        b = Q(r"A_i(\mathbf{x})=\frac{\mu_0}{4\pi}\left[\frac{1}{|\mathbf{x}|}\int J_i(\mathbf{x}')\,d^3x'+\frac{\mathbf{x}}{|\mathbf{x}|^3}\cdot\int J_i(\mathbf{x}')\,\mathbf{x}'\,d^3x'+\cdots\right]", 2.6, -1.5, 34, EC, 8.6)
        t = N("a full treatment uses vector spherical harmonics; here only the lowest order", 0, -3.45, GREY_B, 22, 12.5)
        self.hud(a, na, b, t)
        self.nar("Now take any steady current distribution confined to a region that is small compared with the distance to the observer.",
                 [FadeIn(h), FadeIn(bl), FadeIn(cur)])
        self.nar("A complete multipole treatment exists, using vector spherical harmonics, and comes later with radiation. We keep only the lowest order.",
                 FadeIn(t),
                 self.go(2.0, 70, -85))
        self.nar("Choose an origin inside the distribution. The source point is x prime, and the field point is x, far away.",
                 [FadeIn(O), Create(xs), FadeIn(xsl)],
                 [Create(pv), FadeIn(pl)])
        self.nar("Expand the inverse distance in powers of x prime over x.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("Put this into the integral for the vector potential. Each component gets two leading terms.",
                 FadeIn(b),
                 self.go(2.0, 66, -68))

    def sc02_identity(self):
        h = ttl("A useful identity")
        a = Q(r"\int\left(f\,\mathbf{J}\cdot\nabla'g+g\,\mathbf{J}\cdot\nabla'f+fg\,\nabla'\cdot\mathbf{J}\right)d^3x'=0", 0, 2.1, 38, GLD)
        ba = box(a)
        na = N("f, g well behaved; J localized, not necessarily divergence free", 0, 1.05, GREY_B, 22, 12)
        b = Q(r"\int g\,\mathbf{J}\cdot\nabla'f\,d^3x'=-\int f\,\nabla'\cdot(g\mathbf{J})\,d^3x'", 0, -0.2, 36, WHITE)
        c = Q(r"\nabla'\cdot(g\mathbf{J})=g\,\nabla'\cdot\mathbf{J}+\mathbf{J}\cdot\nabla'g", 0, -1.4, 36, EC)
        d = Q(r"\Rightarrow\ \int g\,\mathbf{J}\cdot\nabla'f=-\int\left(fg\,\nabla'\cdot\mathbf{J}+f\,\mathbf{J}\cdot\nabla'g\right)", 0, -2.6, 36, WHITE)
        t = N("steady currents: ∇'·J = 0", 0, -3.55, GRNc, 24, 8)
        self.nar("Because the current is localized and steady, these integrals simplify greatly. One identity does all the work.",
                 FadeIn(h),
                 still())
        self.nar("For any two smooth functions f and g, this integral of three terms vanishes.",
                 [FadeIn(a), Create(ba), FadeIn(na)])
        self.nar("To prove it, integrate the middle term by parts. No surface term survives, since J is confined.",
                 [FadeIn(b)],
                 still())
        self.nar("Then expand the divergence of the product.",
                 FadeIn(c))
        self.nar("Moving everything to one side gives the identity.",
                 FadeIn(d))
        self.nar("For steady currents the last term drops, because J has no divergence.",
                 FadeIn(t))

    def sc03_terms(self):
        h = ttl("No monopole term, and the second term")
        a = Q(r"f=1,\ g=x'_i:\quad\int J_i(\mathbf{x}')\,d^3x'=0", -0.4, 2.35, 36, EC)
        ta = N("no magnetic monopole term", 4.9, 2.35, GRNc, 22, 3.6)
        b = Q(r"f=x'_i,\ g=x'_j:\quad\int\left(x'_iJ_j+x'_jJ_i\right)d^3x'=0", -0.4, 1.25, 36, PHI)
        c = Q(r"\mathbf{x}\cdot\int\mathbf{x}'J_i\,d^3x'=\sum_jx_j\int x'_jJ_i\,d^3x'", -0.4, 0.05, 34, WHITE)
        d = Q(r"=-\frac12\sum_jx_j\int(x'_iJ_j-x'_jJ_i)\,d^3x'", -0.4, -1.05, 34, WHITE)
        e = Q(r"=-\frac12\sum_{j,k}\epsilon_{ijk}\,x_j\int(\mathbf{x}'\times\mathbf{J})_k\,d^3x'", -0.4, -2.2, 34, WHITE)
        f = Q(r"=-\frac12\left[\mathbf{x}\times\int(\mathbf{x}'\times\mathbf{J})\,d^3x'\right]_i", -0.4, -3.25, 36, GLD)
        bf = box(f)
        self.nar("Take f equal to one and g equal to a coordinate. The identity says each component of J integrates to zero.",
                 [FadeIn(h), FadeIn(a)],
                 still())
        self.nar("So the term that would correspond to a monopole is absent.",
                 FadeIn(ta))
        om, bub = self.narrator("curious", "Could a loop ever look like a charge?", size=0.4)
        self.play(FadeIn(om, bub), run_time=0.8)
        self.nar("It cannot. Far away, a steady localized current never looks like a single magnetic charge.",
                 still(),
                 still())
        self.play(FadeOut(om, bub), run_time=0.6)
        self.nar("Next take f and g to be two coordinates. This says the symmetric combination of x and J integrates to zero.",
                 FadeIn(b),
                 still())
        self.nar("Now write out the second term of the expansion.",
                 FadeIn(c))
        self.nar("Since only the antisymmetric part survives, we may replace the integrand by half the difference.",
                 FadeIn(d))
        self.nar("An antisymmetric combination is a component of a cross product, picked out by the permutation symbol.",
                 FadeIn(e))
        self.nar("So the whole term is minus one half x cross a fixed vector built from the current.",
                 [FadeIn(f), Create(bf)])

    def sc04_moment(self):
        self.look(70, -75, at=(-4.4, -0.8))
        h = self.hud(ttl("The magnetic moment"))
        a = Q(r"\boldsymbol{\mathcal M}(\mathbf{x})=\tfrac12\left[\mathbf{x}\times\mathbf{J}(\mathbf{x})\right]", 2.4, 2.1, 40, EC)
        na = N("magnetic moment density, or magnetization", 2.4, 1.15, GREY_B, 22, 7)
        b = Q(r"\mathbf{m}=\frac12\int\mathbf{x}'\times\mathbf{J}(\mathbf{x}')\,d^3x'", 2.4, -0.1, 44, GLD)
        bb = box(b)
        c = Q(r"\mathbf{A}(\mathbf{x})=\frac{\mu_0}{4\pi}\,\frac{\mathbf{m}\times\mathbf{x}}{|\mathbf{x}|^3}", 2.4, -1.8, 46, BC)
        nc = N("magnetic dipole vector potential: the lowest nonvanishing term", 2.4, -3.1, GREY_B, 22, 7)
        self.hud(a, na, b, bb, c, nc)
        loop = loop3d((0, 0, 0), 1.5, w=6)
        mv = key(arrow3((0, 0, 0), (0, 0, 2.2), GLD, 8, 0.3))
        ml = self.tag(r"\mathbf{m}", (0.4, 0, 2.15), GLD, 36)
        # A of a dipole circles the axis, in the sense of the current
        rings = VGroup(*[loop3d((0, 0, z), r, col=PUR, w=3, k=2) for r, z in ((0.65, 1.1), (1.25, 1.1), (1.5, -0.9))])
        al = self.tag(r"\mathbf{A}", (-1.65, 0, 1.25), PUR, 32)
        self.nar("It is customary to name half of x cross J the magnetic moment density, or magnetization.",
                 [FadeIn(h), Create(loop), FadeIn(a), FadeIn(na)])
        self.nar("Its integral is the magnetic moment m of the whole distribution.",
                 [FadeIn(b), Create(bb), Create(mv), FadeIn(ml)])
        self.nar("For a loop, m points along the axis, following the right hand rule.",
                 self.go(2.0, 55, -90))
        self.nar("The second term of the expansion then becomes this compact vector potential.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("Its lines circle around the moment.",
                 [Create(rings), FadeIn(al)] + self.go(2.0, 68, -60))

    def sc05_Bfield(self):
        h = self.hud(ttl("The dipole field"))
        self.look(72, -80, at=(-3.9, -0.5))
        lines = dipole3((0, 0, 0), (1.3, 2.7), (0.0, PI / 3, 2 * PI / 3, PI, 4 * PI / 3, 5 * PI / 3), rmax=2.8)
        mv = key(arrow3((0, 0, -0.45), (0, 0, 0.6), GLD, 8, 0.28))
        a = Q(r"\nabla\times\left(\mathbf{m}\times\frac{\mathbf{x}}{r^3}\right)=\mathbf{m}\,\nabla\cdot\frac{\mathbf{x}}{r^3}-(\mathbf{m}\cdot\nabla)\frac{\mathbf{x}}{r^3}", 2.9, 2.2, 30, WHITE, 7.4)
        b = Q(r"\nabla\cdot\frac{\mathbf{x}}{r^3}=0\ (r\neq0),\quad(\mathbf{m}\cdot\nabla)\frac{\mathbf{x}}{r^3}=\frac{\mathbf{m}}{r^3}-\frac{3(\mathbf{m}\cdot\mathbf{x})\,\mathbf{x}}{r^5}", 2.9, 0.8, 30, GREY_A, 7.4)
        d = Q(r"\mathbf{B}(\mathbf{x})=\frac{\mu_0}{4\pi}\left[\frac{3\mathbf{n}(\mathbf{n}\cdot\mathbf{m})-\mathbf{m}}{|\mathbf{x}|^3}\right]", 2.9, -1.0, 40, BC, 7.2)
        bd = box(d)
        nd = N("with n = x/|x|", 2.9, -2.1, GREY_B, 22, 5)
        t = N("same form as the electric dipole field: far from any localized current, a dipole", 2.9, -3.2, GLD, 23, 7)
        self.hud(a, b, d, bd, nd, t)
        self.nar("The magnetic field outside the source follows by taking the curl.",
                 [FadeIn(h), FadeIn(mv)])
        self.nar("Expand the curl of the cross product. Only two terms involve derivatives of x.",
                 FadeIn(a),
                 still())
        self.nar("Away from the origin the divergence term is zero, and the other is elementary.",
                 FadeIn(b))
        self.nar("The result has exactly the form of the electric dipole field, with m in place of p.",
                 [FadeIn(d), Create(bd), FadeIn(nd)],
                 )
        self.nar("So far from any localized steady current, the field is that of a magnetic dipole. The circular loop was a special case.",
                 [cont(Create(lines), 4.0)] + self.go(4.0, 66, -45),
                 [FadeIn(t)] + self.go(2.0, 74, -70))

    def sc06_area(self):
        self.look(35, -90, at=(-4.0, -0.7))
        h = self.hud(ttl("A plane loop of any shape"))

        def rad(t):
            return 2.0 * (1 + 0.18 * np.sin(2 * t + 0.5) + 0.1 * np.cos(3 * t))

        def pt(t):
            return V(rad(t) * np.cos(t), rad(t) * np.sin(t), 0)
        loop = VGroup(path3([pt(t) for t in np.linspace(0, TAU, 91)], RHO, 6),
                      VGroup(*[head3(pt(t), pt(t + 0.02) - pt(t - 0.02), RHO, 0.24) for t in (2.2, 4.4, 6.0)]))
        od = cloud3([(0, 0, 0)], WHITE, 12, 1.0)
        ol = self.tag("O", (-0.35, -0.2, 0))
        t0, t1 = 0.55, 0.85
        tri = panel([(0, 0, 0), pt(t0), pt(t1)], GLD, 0.5, 3)
        xv = arrow3((0, 0, 0), pt(t0), EC, 5)
        dl = arrow3(pt(t0), pt(t1), WHITE, 7)
        lab = VGroup(self.tag(r"\mathbf{x}", 0.5 * pt(t0) + V(0.35, -0.2, 0), EC),
                     self.tag(r"d\mathbf{l}", pt(0.7) * 1.25),
                     self.tag(r"da", 0.6 * pt(0.72) + V(-0.05, 0.1, 0), GLD, 26))
        fan = VGroup(*[panel([(0, 0, 0), pt(a), pt(a + TAU / 48), pt(a + TAU / 24)], GLD, 0.18 + 0.18 * (i % 2), 1.5)
                       for i, a in enumerate(np.linspace(0, TAU, 24, endpoint=False))])
        mv = key(arrow3((0, 0, 0), (0, 0, 2.3), BC, 9, 0.32))
        ml = self.tag(r"\mathbf{m}", (0.4, 0, 2.2), BC, 38)
        a = Q(r"\mathbf{m}=\frac I2\oint\mathbf{x}\times d\mathbf{l}", 3.2, 1.8, 46, GLD)
        b = Q(r"\tfrac12\,|\mathbf{x}\times d\mathbf{l}|=da", 3.2, 0.3, 40, EC)
        c = Q(r"|\mathbf{m}|=I\times(\text{area})", 3.2, -1.3, 46, BC)
        bc = box(c)
        nc = N("m perpendicular to the plane, whatever the shape of the circuit", 3.2, -2.6, GREY_B, 22, 7)
        self.hud(a, b, c, bc, nc)
        self.nar("If the current flows in a thin closed circuit, the volume integral becomes a line integral.",
                 [FadeIn(h), Create(loop), FadeIn(od), FadeIn(ol), FadeIn(a)])
        self.nar("Let the circuit lie in a plane, with an origin in that plane.",
                 self.go(2.0, 50, -80))
        self.nar("One half of x cross d l is the area of the thin triangle swept out by the element.",
                 [FadeIn(tri), Create(xv), Create(dl), FadeIn(lab), FadeIn(b)])
        self.nar("Going once round the loop, the triangles add up to the whole enclosed area.",
                 [FadeOut(tri), FadeOut(lab), FadeOut(xv), FadeOut(dl), cont(LaggedStart(*[FadeIn(p) for p in fan], lag_ratio=0.3), 4.0)])
        self.nar("So the moment has magnitude current times area, for any shape of plane loop.",
                 [FadeIn(c), Create(bc), FadeIn(nc), Create(mv), FadeIn(ml)] + self.go(2.0, 68, -75))

    def sc07_particles(self):
        self.look(66, -80, at=(-4.6, -0.45))
        h = self.hud(ttl("Moving particles and angular momentum"))
        orb = ring((0, 0, 0), 1.7, col=GREY_B, w=2.5, n=60)
        u = ValueTracker(0.3)

        def mk():
            t = u.get_value()
            p = V(1.7 * np.cos(t), 1.7 * np.sin(t), 0)
            vv = V(-np.sin(t), np.cos(t), 0)
            return VGroup(arrow3((0, 0, 0), p, EC, 4), arrow3(p, p + 0.9 * vv, WHITE, 5),
                          cloud3([p], REDc, 22, 1.0))
        part = always_redraw(mk)
        cen = cloud3([(0, 0, 0)], WHITE, 10, 1.0)
        lv = key(arrow3((0, 0, 0), (0, 0, 2.4), PUR, 8, 0.3))
        ll = self.tag(r"\mathbf{L},\ \mathbf{m}", (0.75, 0, 2.25), PUR, 32)
        a = Q(r"\mathbf{J}=\sum_iq_i\mathbf{v}_i\,\delta(\mathbf{x}-\mathbf{x}_i)\ \Rightarrow\ \mathbf{m}=\frac12\sum_iq_i\,(\mathbf{x}_i\times\mathbf{v}_i)", 2.6, 2.2, 32, WHITE, 8.2)
        b = Q(r"\mathbf{L}_i=M_i(\mathbf{x}_i\times\mathbf{v}_i)\ \Rightarrow\ \mathbf{m}=\sum_i\frac{q_i}{2M_i}\,\mathbf{L}_i", 2.6, 0.9, 34, EC, 8.2)
        d = Q(r"\frac{q_i}{M_i}=\frac eM:\quad\mathbf{m}=\frac{e}{2M}\sum_i\mathbf{L}_i=\frac{e}{2M}\,\mathbf{L}", 2.6, -0.5, 36, GLD, 8.2)
        bd = box(d)
        nd = N("holds for orbital motion, even on the atomic scale", 2.6, -1.45, GREY_B, 20, 7.8)
        e = N("intrinsic (spin) moments break it: the electron's is slightly more than twice as large, g = 2(1.00116)", 2.6, -2.45, REDc, 20, 7.8)
        f = N("the departure comes from relativity and quantum theory", 2.6, -3.4, GREY_B, 20, 7.8)
        self.hud(a, b, d, bd, nd, e, f)
        self.nar("Suppose the current is made of point charges with masses M i, moving with velocities v i.",
                 [FadeIn(h), FadeIn(orb), FadeIn(cen), FadeIn(part)])
        self.nar("Then the current density is a sum of delta functions, and the moment is a sum over particles.",
                 FadeIn(a),
                 cont(u.animate.set_value(0.3 + TAU), 4.0))
        self.nar("Each cross product of position and velocity is the orbital angular momentum divided by the mass.",
                 [FadeIn(b), Create(lv), FadeIn(ll)])
        self.nar("If all particles share the same charge to mass ratio, the moment is proportional to the total angular momentum.",
                 [FadeIn(d), Create(bd)])
        self.nar("This classical connection holds for orbital motion, even inside atoms.",
                 FadeIn(nd))
        om, bub = self.narrator("curious", "Spin as well?", corner=DL, side=RIGHT, size=0.3)
        self.play(FadeIn(om, bub), run_time=0.8)
        self.nar("It fails for the intrinsic moments of particles. For the electron, spin gives slightly more than twice the classical value.",
                 FadeIn(e),
                 still())
        self.play(FadeOut(om, bub), run_time=0.6)
        self.nar("Explaining that factor needs relativity and quantum theory.",
                 FadeIn(f))

    def sc08_volume(self):
        h = ttl("The integral of B over a sphere")
        a = Q(r"\int_{r<R}\mathbf{B}\,d^3x=\int_{r<R}\nabla\times\mathbf{A}\,d^3x", 0, 2.25, 36, WHITE)
        b = Q(r"=R^2\int d\Omega\;\mathbf{n}\times\mathbf{A}", 0, 1.05, 36, EC)
        c = Q(r"\int_{r<R}\mathbf{B}\,d^3x=-\frac{\mu_0}{4\pi}R^2\int d^3x'\,\mathbf{J}(\mathbf{x}')\times\int d\Omega\,\frac{\mathbf{n}}{|\mathbf{x}-\mathbf{x}'|}", 0, -0.25, 34, WHITE, 12)
        d = Q(r"\int d\Omega\,\frac{\mathbf{n}}{|\mathbf{x}-\mathbf{x}'|}=\frac{4\pi}{3}\,\frac{r_<}{r_>^2}\,\mathbf{n}'", 0, -1.55, 34, PHI)
        nd = N("as in electrostatics", 4.9, -1.55, GREY_B, 22, 4)
        e = Q(r"\int_{r<R}\mathbf{B}\,d^3x=\frac{\mu_0}{3}\int\left(\frac{R^2r_<}{r'r_>^2}\right)\mathbf{x}'\times\mathbf{J}(\mathbf{x}')\,d^3x'", 0, -2.9, 38, GLD)
        be = box(e)
        self.nar("As in electrostatics, it is instructive to integrate the field over a spherical volume of radius R.",
                 [FadeIn(h), FadeIn(a)])
        self.nar("The volume integral of a curl becomes a surface integral of n cross A.",
                 FadeIn(b))
        self.nar("Insert the integral for A and exchange the order of integration.",
                 FadeIn(c))
        self.nar("The angular integral is the very one we did for the electric field.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("So the volume integral of B becomes a single integral over the current.",
                 [FadeIn(e), Create(be)])
        self.nar("Here the smaller and larger radii are taken from r prime and R.",
                 still())

    def sc09_limits(self):
        h = ttl("All inside, or all outside")
        def fig(y, inside):
            c = P2(-4.9, y)
            circ = DashedVMobject(Circle(radius=1.05, color=GLD, stroke_width=4).move_to(c), num_dashes=30)
            lc = c if inside else c + P2(2.0, 0)
            lp = Ellipse(width=0.9, height=0.35, color=RHO, stroke_width=5).move_to(lc)
            mm = vec(lc, lc + P2(0, 0.65), GLD, 5, 0.16)
            return VGroup(circ, lp, mm)
        f1 = fig(1.35, True)
        f2 = fig(-1.9, False)
        a = Q(r"r_<=r',\ r_>=R:\qquad\int_{r<R}\mathbf{B}\,d^3x=\frac{2\mu_0}{3}\,\mathbf{m}", 2.4, 1.9, 36, EC, 8)
        ba = box(a)
        na = N("m is the total magnetic moment", 2.4, 0.9, GREY_B, 22, 7)
        b = Q(r"r_<=R,\ r_>=r':\qquad\int_{r<R}\mathbf{B}\,d^3x=\frac{\mu_0}{3}R^3\int\frac{\mathbf{x}'\times\mathbf{J}}{r'^3}\,d^3x'", 2.4, -0.4, 32, WHITE, 8.4)
        c = Q(r"\mathbf{B}(0)=\frac{\mu_0}{4\pi}\int\frac{\mathbf{x}'\times\mathbf{J}(\mathbf{x}')}{r'^3}\,d^3x'", 2.4, -1.65, 32, GREY_A)
        d = Q(r"\int_{r<R}\mathbf{B}\,d^3x=\frac{4\pi R^3}{3}\,\mathbf{B}(0)", 2.4, -2.9, 38, EC)
        bd = box(d)
        self.nar("First let the sphere contain all the current. The radii cancel, and the integral is twice mu zero over three times m.",
                 [FadeIn(h), FadeIn(f1)],
                 [FadeIn(a), Create(ba)])
        self.nar("Here m is the total magnetic moment.",
                 FadeIn(na))
        self.nar("Now let all the current lie outside the sphere.",
                 [FadeIn(f2), FadeIn(b)])
        self.nar("By the law of Biot and Savart, the remaining integral is the field at the centre.",
                 FadeIn(c))
        self.nar("So once again, the average field over a source free ball equals its value at the centre.",
                 [FadeIn(d), Create(bd)])

    def sc10_delta(self):
        h = ttl("The magnetic contact term")
        def ball(cx, mag):
            c = P2(cx, 0.6)
            g = VGroup(Circle(radius=1.15, color=GREY_B, stroke_width=3).move_to(c).set_fill(GREY_D, 0.4))
            col = BC if mag else EC
            g.add(vec(c + P2(1.45, -0.55), c + P2(1.45, 0.55), GLD if mag else WHITE, 6, 0.18))
            for x in (-0.5, 0.0, 0.5):
                g.add(vec(c + P2(x, -0.55 if mag else 0.55), c + P2(x, 0.55 if mag else -0.55), col, 4, 0.16))
            return g
        e_ = ball(-4.0, False)
        m_ = ball(-0.6, True)
        t1 = N("electric: inside field against p", -4.0, -1.0, EC, 21, 3.2)
        t2 = N("magnetic: inside field along m", -0.6, -1.0, BC, 21, 3.2)
        a = Q(r"\text{electric:}\ -\frac{\mathbf{p}}{3\epsilon_0}", 4.2, 1.6, 36, EC)
        b = Q(r"\text{magnetic:}\ +\frac{2\mu_0}{3}\,\mathbf{m}", 4.2, 0.2, 36, BC)
        d = Q(r"\mathbf{B}(\mathbf{x})=\frac{\mu_0}{4\pi}\left[\frac{3\mathbf{n}(\mathbf{n}\cdot\mathbf{m})-\mathbf{m}}{|\mathbf{x}|^3}+\frac{8\pi}{3}\,\mathbf{m}\,\delta(\mathbf{x})\right]", -0.6, -2.4, 38, GLD, 10)
        bd = box(d)
        e = N("this delta term enters the hyperfine structure of atomic s states", 0, -3.55, GRNc, 23, 12)
        self.nar("Compare with the electric results. There the integral was minus p over three epsilon zero.",
                 [FadeIn(h), FadeIn(e_), FadeIn(t1)],
                 FadeIn(a))
        self.nar("Here it is plus two mu zero m over three, opposite in sign and twice the fraction.",
                 [FadeIn(m_), FadeIn(t2), FadeIn(b)])
        self.nar("The difference comes from the sources. One field starts on charges, the other wraps around circulating currents.",
                 still(),
                 still())
        self.nar("To build this information into the point dipole field, we add a delta function.",
                 [FadeIn(d), Create(bd)])
        self.nar("It will matter for the hyperfine structure of atoms, a little later.",
                 FadeIn(e))

    # ------------------------------------------------------------------ 5.7
    def sc11_force(self):
        h = ttl("Force on a current distribution")
        a = Q(r"\mathbf{F}=\int\mathbf{J}\times\mathbf{B}\,d^3x,\qquad\mathbf{N}=\int\mathbf{x}\times(\mathbf{J}\times\mathbf{B})\,d^3x", 0, 2.3, 36, GREY_A)
        na = N("external field B, varying slowly over the currents", 0, 1.45, GREY_B, 22, 12)
        b = Q(r"B_k(\mathbf{x})=B_k(0)+\mathbf{x}\cdot\nabla B_k(0)+\cdots", 0, 0.45, 38, BC)
        c = Q(r"F_i=\sum_{jk}\epsilon_{ijk}\left[B_k(0)\int J_j(\mathbf{x}')\,d^3x'+\int J_j(\mathbf{x}')\,\mathbf{x}'\cdot\nabla B_k(0)\,d^3x'+\cdots\right]", 0, -1.0, 34, WHITE, 12)
        nc = N("ε_ijk: +1 for cyclic order, −1 otherwise, 0 if two indices agree", 0, -2.0, GREY_B, 22, 12)
        d = Q(r"\int J_j\,d^3x'=0", -3.2, -3.0, 36, EC)
        e = Q(r"\int J_j\,(\mathbf{x}'\cdot\mathbf{a})\,d^3x'=(\mathbf{m}\times\mathbf{a})_j", 2.8, -3.0, 36, GLD)
        ne = N("a: the gradient of B_k", 2.8, -3.7, GREY_B, 20, 6)
        self.nar("Now we ask how a localized current responds to an external field. Start from the total force and torque.",
                 FadeIn(h),
                 [FadeIn(a), FadeIn(na)])
        self.nar("If the field varies slowly across the distribution, expand each component about a suitable origin.",
                 FadeIn(b))
        self.nar("Insert the expansion into the force, writing the cross product with the permutation symbol.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("The first integral vanishes for steady currents, so a uniform field exerts no net force.",
                 FadeIn(d))
        self.nar("The second is the integral we met before, with the gradient of B k playing the role of the fixed vector.",
                 [FadeIn(e), FadeIn(ne)])

    def sc12_force2(self):
        h = ttl("The force on a magnetic moment")
        a = Q(r"F_i=\sum_{jk}\epsilon_{ijk}\,(\mathbf{m}\times\nabla)_j\,B_k(\mathbf{x})\Big|_{\mathbf{x}=0}", 0, 2.15, 38, WHITE)
        na = N("differentiate, then set x = 0", 0, 1.1, GREY_B, 22, 10)
        b = Q(r"\mathbf{F}=(\mathbf{m}\times\nabla)\times\mathbf{B}=\nabla(\mathbf{m}\cdot\mathbf{B})-\mathbf{m}\,(\nabla\cdot\mathbf{B})", 0, 0.1, 40, EC)
        nb = N("two pieces; look at the second", 3.4, -0.6, GREY_B, 22, 6)
        c = Q(r"\mathbf{F}=\nabla(\mathbf{m}\cdot\mathbf{B})", 0, -1.3, 52, GLD)
        bc = box(c)
        nc = N("lowest order force, since ∇·B = 0", 0, -2.4, GREY_B, 22, 10)
        t = N("uniform field: no force. The gradient of B is what pushes a dipole.", 0, -3.3, GRNc, 24, 12)
        self.nar("The components of the force therefore take this form.",
                 [FadeIn(h), FadeIn(a), FadeIn(na)])
        self.nar("In vector language it is m cross gradient, crossed into B.",
                 FadeIn(b))
        self.nar("Expanding gives the gradient of m dot B, minus m times the divergence of B.",
                 FadeIn(nb))
        self.nar("The divergence of B always vanishes, leaving a very simple result.",
                 [FadeIn(c), Create(bc), FadeIn(nc)])
        self.nar("A dipole feels no force in a uniform field. It is pushed only where m dot B changes from place to place.",
                 still(),
                 FadeIn(t))

    def sc13_hidden(self):
        h = ttl("What this force means")
        a = N("This force is the rate of change of the total mechanical momentum, including the hidden mechanical momentum that goes with electromagnetic momentum", 0, 2.0, WHITE, 24, 12.5)
        b = Q(r"\mathbf{F}_{\text{eff}}=\nabla(\mathbf{m}\cdot\mathbf{B})+\frac{1}{c^2}\,\frac{d}{dt}(\mathbf{E}\times\mathbf{m})", 0, 0.3, 42, GLD)
        nb = N("Newton's law for mass times acceleration; E: external field at the dipole", 0, -0.75, GREY_B, 22, 12)
        c = Q(r"\text{relative size:}\quad\frac{cB}{L}\quad\text{versus}\quad\frac{E}{\lambda\!\!\!{-}}", 0, -1.95, 38, EC)
        nc = N("L: length over which B changes; λ̄: free space wavelength (over 2π) at the typical frequencies of E", 0, -3.0, GREY_B, 22, 12.5)
        n2 = N("the full treatment comes with electromagnetic momentum", 0, -3.65, GREY_B, 20, 12)
        self.nar("A subtlety deserves mention. The force just found is the rate of change of all the mechanical momentum, including a hidden part.",
                 [FadeIn(h), FadeIn(a)],
                 still())
        self.nar("The force that goes into mass times acceleration of the whole object has an extra term, involving the electric field.",
                 [FadeIn(b), FadeIn(nb)])
        self.nar("Its importance depends on how the two length scales and field strengths compare.",
                 [FadeIn(c), FadeIn(nc)])
        self.nar("The details belong to a later, more advanced treatment.",
                 FadeIn(n2))

    def sc14_mirror(self):
        self.look(76, -90, at=(0.0, -1.1))
        h = self.hud(ttl("Example: a charge spiralling in a nonuniform field"))
        P = mirror_path()
        sz, sx = 2.0, 2.7

        def mp(p):
            return V(sz * p[2], sx * p[0], sx * p[1])

        def tube(r0, ang):
            zz = np.linspace(-2.8, 2.8, 40)
            rr = r0 / np.sqrt(1 + (zz / 3.0) ** 2)
            return path3([(sz * z, sx * r * np.cos(ang), sx * r * np.sin(ang)) for z, r in zip(zz, rr)], BC, 2.2, 0.8)
        fl = VGroup(*[tube(0.45, a_) for a_ in np.linspace(0, TAU, 10, endpoint=False)])
        zmax = int(np.argmax(P[:1000, 2]))
        tr1 = key(path3([mp(p) for p in P[:zmax + 1:3]], GLD, 4))
        tr2 = key(path3([mp(p) for p in P[zmax:min(3 * zmax, len(P)):3]], GREEN, 4))
        a = N("uniform B: circle across the field plus constant speed along it, a helix", 0, 2.55, WHITE, 23, 12)
        b = Q(r"\text{average circle}\ \approx\ \text{current loop with moment}\ m=IA,\ \text{directed against }\mathbf{B}", 0, 1.75, 30, EC, 12)
        c = Q(r"\mathbf{F}=\nabla(\mathbf{m}\cdot\mathbf{B})=-m\,\nabla B", 0, 0.9, 36, GLD)
        d = N("either sign of charge is pushed away from strong field: magnetic mirrors, used to confine plasmas", 0, -3.4, GRNc, 22, 13)
        lab = VGroup(N("strong B", -5.6, -2.7, BC, 21, 2), N("weak B", 0.0, -2.7, BC, 21, 2), N("strong B", 5.6, -2.7, BC, 21, 2))
        self.hud(a, b, c, d, lab)
        self.nar("One application is a charged particle circling in a magnetic field that slowly changes in space.",
                 [FadeIn(h), Create(fl), FadeIn(lab)])
        self.nar("In a uniform field it moves on a helix: a circle across the field, at constant speed along it.",
                 FadeIn(a))
        self.nar("Averaged over a turn, the circling charge is a small current loop, whose moment points against the field.",
                 FadeIn(b))
        self.nar("If the field changes little over one turn, we may use the force on that moment.",
                 FadeIn(c))
        self.nar("Here is an orbit computed from the Lorentz force. Moving into stronger field, the particle slows its forward motion and turns back.",
                 cont(Create(tr1), 5.0),
                 [cont(Create(tr2), 5.0)])
        om = self.fix(Omega("thinking").scale(0.34).move_to(P2(6.1, 0.7)))
        bub = self.fix(bubble("What turns it, if B does no work?", om, side=LEFT, font_size=22))
        self.play(FadeOut(a, b), run_time=0.6)
        self.play(FadeIn(om, bub), run_time=0.8)
        self.nar("The converging field lines give B a small inward part, and that pushes the charge back. No work is done: speed only shifts between the two motions.",
                 still(),
                 still())
        self.play(FadeOut(om, bub), run_time=0.6)
        self.nar("Seen along the axis, the orbit tightens where the field lines crowd together.",
                 self.go(3.0, 80, -30, 0.85))
        self.nar("The sign of the charge does not matter. Regions of high flux density repel, which is the principle of the magnetic mirror.",
                 self.go(3.0, 76, -90),
                 FadeIn(d))

    def sc15_torque(self):
        self.look(68, -62, at=(-4.6, -0.6))
        h = self.hud(ttl("The torque"))
        mh = V(-0.5, 0.0, 0.866)
        loop = loop3d((0, 0, 0), 1.25, mh, w=6)
        bfl = VGroup(*[arrow3((-1.9, y, z), (1.9, y, z), BC, 2.5) for y, z in ((1.3, -0.9), (1.3, 0.9), (-1.0, -1.4))])
        bl = self.tag(r"\mathbf{B}", (2.2, 1.3, 0.9), BC, 32)
        mv = key(arrow3((0, 0, 0), 2.1 * mh, GLD, 8, 0.28))
        ml = self.tag(r"\mathbf{m}", 2.45 * mh, GLD, 34)
        nh = np.cross(mh, V(1, 0, 0))
        nh = nh / np.linalg.norm(nh)
        nv = key(arrow3((0, 0, 0), 2.1 * nh, PUR, 9, 0.3))
        nl = self.tag(r"\mathbf{N}", 2.1 * nh + V(0.35, 0, 0.1), PUR, 34)
        a = Q(r"\mathbf{N}=\int\mathbf{x}'\times[\mathbf{J}\times\mathbf{B}(0)]\,d^3x'", 2.4, 2.25, 36, WHITE, 8)
        na = N("here the zeroth order term already contributes", 2.4, 1.35, GREY_B, 22, 8)
        b = Q(r"\mathbf{N}=\int\left[(\mathbf{x}'\cdot\mathbf{B})\,\mathbf{J}-(\mathbf{x}'\cdot\mathbf{J})\,\mathbf{B}\right]d^3x'", 2.4, 0.35, 36, EC, 8)
        c = Q(r"\int(\mathbf{x}'\cdot\mathbf{B})\,\mathbf{J}\,d^3x'=\mathbf{m}\times\mathbf{B}", 2.4, -0.75, 34, GLD, 8)
        d = Q(r"\int\mathbf{x}'\cdot\mathbf{J}\,d^3x'=0", 1.0, -1.85, 34, PHI)
        nd = N("the identity, f = g = r′", 5.0, -1.85, GREY_B, 22, 4)
        e = Q(r"\mathbf{N}=\mathbf{m}\times\mathbf{B}(0)", 2.4, -3.0, 50, BC)
        be = box(e)
        ne = N("the definition we started from", 2.4, -3.75, GREY_B, 20, 8)
        self.hud(a, na, b, c, d, nd, e, be, ne)
        self.nar("For the torque, even a uniform field contributes, so keep only the leading term.",
                 [FadeIn(h), FadeIn(a), FadeIn(na), FadeIn(loop), FadeIn(bfl), FadeIn(bl)])
        self.nar("Write out the triple cross product.",
                 FadeIn(b))
        self.nar("The first integral has the form we have met twice, and equals m cross B.",
                 [FadeIn(c), Create(mv), FadeIn(ml)])
        self.nar("The second vanishes, by the identity with both functions equal to the radius.",
                 [FadeIn(d), FadeIn(nd)])
        self.nar("So the torque on a current distribution is m cross B, the relation that defined the flux density in the first place.",
                 [FadeIn(e), Create(be), FadeIn(ne), Create(nv), FadeIn(nl)] + self.go(2.0, 62, -40))
        self.nar("The torque is perpendicular to both the moment and the field, and it turns m towards B.",
                 self.go(3.0, 82, -85))

    def sc16_energy(self):
        h = ttl("Potential energy of a permanent dipole")
        c = P2(-4.3, 0.0)
        fld = VGroup(*[vec(P2(-6.6, y), P2(-2.0, y), BC, 2.5, 0.14) for y in (-1.3, 0.0, 1.3)])
        th = ValueTracker(2.3)
        mv = always_redraw(lambda: vec(c - 0.6 * P2(np.cos(th.get_value()), np.sin(th.get_value())), c + 0.9 * P2(np.cos(th.get_value()), np.sin(th.get_value())), GLD, 8, 0.25))
        a = Q(r"U=-\mathbf{m}\cdot\mathbf{B}", 2.8, 2.0, 50, GLD)
        ba = box(a)
        na = N("from F = −∇U, or from the torque", 2.8, 0.95, GREY_B, 22, 7)
        ax = Axes(x_range=[0, 180, 90], y_range=[-1.2, 1.2, 1], x_length=5.6, y_length=2.4, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 2}).move_to(P2(2.8, -1.0))
        g = ax.plot(lambda t: -np.cos(t * DEGREES), x_range=[0, 180], color=EC, stroke_width=4)
        gl = N("U/mB against the angle, 0 to 180 degrees", 2.8, -2.55, GREY_B, 21, 7)
        dot = always_redraw(lambda: Dot(ax.c2p(th.get_value() / DEGREES, -np.cos(th.get_value())), color=GLD, radius=0.11))
        t = N("not the total energy: work is needed to keep J constant during the transient", 0, -3.45, REDc, 22, 12.5)
        self.nar("For a permanent magnetic moment, the force is the gradient of m dot B, so we can define a potential energy.",
                 [FadeIn(h), FadeIn(fld), FadeIn(mv)],
                 [FadeIn(a), Create(ba), FadeIn(na)])
        self.nar("In a uniform field, the torque is minus the derivative of this energy with respect to the angle.",
                 [Create(ax), Create(g), FadeIn(gl), FadeIn(dot)])
        self.nar("The energy is lowest when the moment is parallel to the field, so the dipole tends to line up.",
                 cont(th.animate.set_value(0.02), 4.0))
        om, bub = self.narrator("doubtful", "Is that all the energy?", corner=DL, side=RIGHT, size=0.34)
        self.play(FadeIn(om, bub), run_time=0.8)
        self.nar("But this is not the total energy of the system.",
                 still())
        self.play(FadeOut(om, bub), run_time=0.6)
        self.nar("While the dipole is brought into place, work must be done to keep its current constant. That needs Faraday's law.",
                 FadeIn(t),
                 still())

    def sc17_hfs(self):
        h = ttl("Magnetic effects in atoms")
        z = N("the same energy expression treats the Zeeman effect, and fine and hyperfine structure", 0, 2.7, GREY_B, 21, 12.5)
        fs = N("fine structure: the electron's intrinsic moment μ_e in the field seen in its rest frame (with Thomas precession)", 0, 1.65, WHITE, 21, 13)
        c = P2(-4.9, -1.0)
        orb = Circle(radius=1.2, color=GREY_B, stroke_width=2).move_to(c)
        nuc = VGroup(Dot(c, radius=0.2, color=REDc), vec(c, c + P2(0, 0.9), WHITE, 5, 0.18))
        el = VGroup(Dot(c + P2(1.2, 0), radius=0.14, color=BLUEc), vec(c + P2(1.2, 0), c + P2(1.2, -0.8), GLD, 4, 0.14))
        lab = VGroup(Q(r"\boldsymbol\mu_N", c[0] + 0.45, c[1] + 0.75, 26), Q(r"\boldsymbol\mu_e", c[0] + 1.65, c[1] - 0.6, 26, GLD))
        a = Q(r"\mathbf{B}_{\text{orbital}}(0)=\frac{\mu_0\,e\,\mathbf{L}}{4\pi m r^3},\qquad\mathbf{L}=\mathbf{x}\times m\mathbf{v}", 2.0, 0.55, 32, EC, 8.6)
        na = N("field of a moving charge; e is the (negative) electron charge", 2.0, -0.2, GREY_B, 21, 8)
        b = Q(r"\mathcal{H}_{\text{HFS}}=\frac{\mu_0}{4\pi}\left\{-\frac{8\pi}{3}\,\boldsymbol\mu_e\cdot\boldsymbol\mu_N\,\delta(\mathbf{x})\right.", 1.8, -1.35, 34, GLD, 8.6)
        d = Q(r"\left.+\frac{1}{r^3}\left[\boldsymbol\mu_e\cdot\boldsymbol\mu_N-3\,\frac{(\mathbf{x}\cdot\boldsymbol\mu_e)(\mathbf{x}\cdot\boldsymbol\mu_N)}{r^2}-\frac em\,\mathbf{L}\cdot\boldsymbol\mu_N\right]\right\}", 2.0, -2.75, 32, GLD, 9)
        self.nar("The interaction energy underlies the Zeeman effect, and the fine and hyperfine structure of atomic levels.",
                 [FadeIn(h), FadeIn(z)])
        self.nar("Fine structure can be viewed as the electron's intrinsic moment sitting in the field it sees in its own rest frame.",
                 FadeIn(fs))
        self.nar("Hyperfine structure is the energy of the nuclear moment in the field that the electron makes at the nucleus.",
                 [FadeIn(orb), FadeIn(nuc), FadeIn(el), FadeIn(lab)])
        self.nar("That field has two parts. One is the dipole field of the electron's moment, including the contact term.",
                 still(),
                 still())
        self.nar("The other comes from the electron's orbital motion, a moving charge, and is proportional to its angular momentum.",
                 [FadeIn(a), FadeIn(na)])
        self.nar("Minus the nuclear moment dotted into that total field gives the hyperfine Hamiltonian.",
                 [FadeIn(b), FadeIn(d)])

    def sc18_21cm(self):
        h = ttl("s states and the 21 cm line")
        a = Q(r"\Delta E=-\frac{\mu_0}{4\pi}\,\frac{8\pi}{3}\,|\psi_e(0)|^2\,\langle\boldsymbol\mu_e\cdot\boldsymbol\mu_N\rangle", -0.4, 2.15, 40, GLD)
        ba = box(a)
        na = N("l = 0: the 1/r³ terms average to zero", 0, 1.1, GREY_B, 22, 12)
        t = N("l ≠ 0: the wave function vanishes at the origin, only the second term contributes (Fermi, 1930)", 0, 0.35, WHITE, 22, 13)
        lo = Line(P2(-3.0, -2.9), P2(0.0, -2.9), color=EC, stroke_width=5)
        hi = Line(P2(-3.0, -1.3), P2(0.0, -1.3), color=GLD, stroke_width=5)
        base = Line(P2(-6.3, -1.7), P2(-4.3, -1.7), color=WHITE, stroke_width=4)
        d1 = DashedLine(P2(-4.3, -1.7), P2(-3.0, -1.3), color=GREY_B)
        d2 = DashedLine(P2(-4.3, -1.7), P2(-3.0, -2.9), color=GREY_B)
        lb = VGroup(N("H atom, 1s", -5.3, -2.15, GREY_B, 21, 2.4), N("triplet (spins parallel)", -1.5, -0.9, GLD, 21, 4), N("singlet (antiparallel)", -1.5, -3.35, EC, 21, 4))
        ph = vec(P2(0.5, -1.3), P2(0.5, -2.9), REDc, 4)
        lam = hyperfine_wavelength(8 * np.pi / 3) * 100
        v = Q(r"\lambda=\frac{hc}{\Delta E}\approx %.0f\ \text{cm}" % lam, 3.6, -1.7, 46, REDc)
        nv = N("the astrophysical 21 cm line", 3.6, -2.8, GREY_B, 23, 5)
        self.nar("For s states the dipole like terms average to zero over angles, and only the contact term remains.",
                 [FadeIn(h), FadeIn(a), Create(ba), FadeIn(na)])
        self.nar("For states with orbital angular momentum, the wave function vanishes at the nucleus, and the situation is reversed.",
                 FadeIn(t))
        self.nar("The electron charge is negative, so its moment points opposite to its spin.",
                 [Create(base), FadeIn(lb[0])])
        self.nar("In the ground state of hydrogen, this splits the singlet from the triplet.",
                 [Create(d1), Create(d2), Create(hi), Create(lo), FadeIn(lb[1]), FadeIn(lb[2])])
        self.nar("A transition between them emits radiation of wavelength twenty one centimetres, famous in astrophysics.",
                 [Create(ph), FadeIn(v), FadeIn(nv)])

    def sc19_currents(self):
        h = ttl("Are intrinsic moments really currents?")
        def pic(cx, currents):
            c = P2(cx, 1.3)
            if currents:
                return VGroup(Ellipse(width=2.0, height=0.7, color=RHO, stroke_width=5).move_to(c), vec(c, c + P2(0, 1.1), GLD, 6, 0.2))
            return VGroup(chg(c + P2(0, 0.55), 1, 0.26), chg(c + P2(0, -0.55), -1, 0.26), vec(c + P2(0.6, -0.55), c + P2(0.6, 0.55), GLD, 6, 0.2))
        p1 = pic(-3.6, True)
        p2 = pic(3.6, False)
        t1 = N("circulating current", -3.6, 0.3, RHO, 23, 4)
        t2 = N("pair of magnetic charges", 3.6, 0.3, REDc, 23, 5)
        a = Q(r"\text{contact coefficient}\ \ +\frac{8\pi}{3}", -3.6, -0.6, 36, BC)
        b = Q(r"\text{contact coefficient}\ \ -\frac{4\pi}{3}", 3.6, -0.6, 36, REDc)
        lam1 = hyperfine_wavelength(8 * np.pi / 3) * 100
        lam2 = hyperfine_wavelength(4 * np.pi / 3) * 100
        c = N("hydrogen line at %.0f cm, triplet above singlet: observed" % lam1, -3.6, -1.6, GRNc, 22, 6)
        d = N("line at %.0f cm, levels reversed: not observed" % lam2, 3.6, -1.6, REDc, 22, 6)
        e = N("positronium, muonium and magnetic neutron scattering agree: intrinsic moments behave as electric currents", 0, -2.9, WHITE, 23, 12.5)
        f = N("caveat: this assumes all particles have moments of the same origin", 0, -3.65, GREY_B, 20, 12)
        self.nar("Orbital moments are clearly due to circulating currents. But what about the intrinsic moments of electrons, protons and neutrons?",
                 [FadeIn(h), FadeIn(p1), FadeIn(t1)],
                 still())
        om, bub = self.narrator("curious", "Could an experiment tell?", size=0.36)
        self.play(FadeIn(om, bub), run_time=0.8)
        self.nar("It can, through the field at the very centre.",
                 still())
        self.play(FadeOut(om, bub), run_time=0.6)
        self.nar("One could imagine them as neutral arrangements of magnetic charges, like tiny electric dipoles.",
                 [FadeIn(p2), FadeIn(t2)])
        self.nar("The two models agree outside, but differ in the contact term. Charges would give minus four pi over three.",
                 FadeIn(a),
                 FadeIn(b))
        self.nar("Then the hydrogen line would lie at forty two centimetres, with the singlet and triplet interchanged.",
                 FadeIn(d))
        self.nar("It is seen at twenty one centimetres, as the current model predicts.",
                 FadeIn(c))
        self.nar("Other experiments support the same conclusion. Intrinsic moments can be attributed to currents, not magnetic charges.",
                 FadeIn(e),
                 FadeIn(f))

    def sc20_summary(self):
        h = ttl("What to keep")
        ps = VGroup(pill("no monopole term: the leading potential is that of a dipole", BC, 10.4, 0.75, 23),
                    pill("m = ½∫x×J d³x; plane loop: current × area; orbits: (q/2M) L", GLD, 10.4, 0.75, 23),
                    pill("volume integral of B: 2μ₀m/3, hence the contact term", PHI, 10.4, 0.75, 23),
                    pill("F = ∇(m·B), N = m × B, U = −m·B", EC, 10.4, 0.75, 23),
                    pill("the 21 cm line shows intrinsic moments act like currents", GRNc, 10.4, 0.75, 23)).arrange(DOWN, buff=0.35).move_to(P2(0, -0.2))
        ps = with_icons(ps, ['nomono', 'loop', 'spike', 'torque', 'wave'])
        self.nar("Here is the picture to keep. A localized steady current has no magnetic monopole, so it looks first like a dipole.",
                 FadeIn(h),
                 FadeIn(ps[0]))
        self.nar("The moment comes from x cross J, and inside a sphere it leaves a contact term.",
                 [FadeIn(ps[1]), FadeIn(ps[2])])
        self.nar("In an external field, force, torque and energy are simple expressions in m and B.",
                 FadeIn(ps[3]))
        self.nar("And atoms test these ideas. This completes topic nine of the course handout.",
                 FadeIn(ps[4]),
                 still())

    def sc99_end(self):
        a = Text("End of topic 9", font_size=30, color=GLD).shift(UP * 0.8)
        b = Text("Magnetic multipole moments", font_size=44, color=WHITE).next_to(a, DOWN, buff=0.35)
        c = Text("PHY 552: Classical Electrodynamics", font_size=22, color=GREY_B).next_to(b, DOWN, buff=0.5)
        self.play(FadeIn(a), run_time=1)
        self.play(Write(b), run_time=1.5)
        self.play(FadeIn(c), run_time=1)
        self.wait(5.5)
