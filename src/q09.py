"""Q09: practice questions 46 to 50, magnetic multipoles."""
import math
from qhelp_G import *


def j1v(x):
    x = np.atleast_1d(np.array(x, dtype=float))
    t = np.linspace(0, PI, 401)
    vals = np.cos(t[None, :] - x[:, None] * np.sin(t[None, :]))
    return ((vals[:, 1:] + vals[:, :-1]) / 2).mean(axis=1)


def mutual(R):
    """M/(mu0 a) from the Bessel integral"""
    k = np.linspace(0, 40.0 / R, 3000)
    f = np.exp(-k * R) * j1v(k) ** 2
    return PI * float(np.sum((f[1:] + f[:-1]) / 2) * (k[1] - k[0]))


AZ, EL = 0.55, 0.38


def circ3(cen, rad, normal, c, s, col=RHO, w=5, n=90):
    nv = np.array(normal, dtype=float)
    nv /= np.linalg.norm(nv)
    ref = np.array([1.0, 0, 0]) if abs(nv[0]) < 0.9 else np.array([0, 0, 1.0])
    u = np.cross(nv, ref)
    u /= np.linalg.norm(u)
    v = np.cross(nv, u)
    pts = [prj(np.array(cen) + rad * (np.cos(t) * u + np.sin(t) * v), AZ, EL, c, s) for t in np.linspace(0, TAU, n)]
    return poly3(pts, col, w)


def v3(a, b, c, s, col, w=4, tl=0.16):
    return arr(prj(np.array(a, dtype=float), AZ, EL, c, s), prj(np.array(b, dtype=float), AZ, EL, c, s), col, w, tl)


class Q09(PH):
    def sc00_title(self):
        self.title_card("Q09", "Practice problems: magnetic multipoles")

    # ================================================================ Q46
    def meridian(self):
        c = (-3.8, -0.4)
        reg = ring_region(c, 1.0, 1.8, RHO, 0.25)
        js = VGroup(*[cur((c[0] + 1.4 * np.sin(t), c[1] + 1.4 * np.cos(t)), False, 0.15) for t in (0.6, PI / 2, PI - 0.6)],
                    *[cur((c[0] - 1.4 * np.sin(t), c[1] + 1.4 * np.cos(t)), True, 0.15) for t in (0.6, PI / 2, PI - 0.6)])
        axis = DashedLine(P2(-3.8, -3.1), P2(-3.8, 2.6), color=GREY_B)
        return c, VGroup(reg, js, axis)

    def sc46a_s(self):
        h = head("Q46", "Multipoles of an azimuthal current")
        c, m = self.meridian()
        lab = VGroup(E(r"J(r,\theta)\,\hat{\boldsymbol\phi}", (-1.6, 1.7), 28, 2.4, RHO), N("no current in the hole", (-3.8, -3.5), GF, 20, 4), N("no current", (-5.9, 2.2), GF, 20, 2))
        st = col([("A current flows only around an axis, with density J(r, θ), and leaves a hole near the origin.", WHITE),
                  (r"Show that $A_\phi$ expands in $r^L P^1_L$ inside and $r^{-L-1}P^1_L$ outside.", GLD),
                  ("Find the moments as integrals over J.", GLD),
                  (r"Explain why there is no $L=0$ term.", GLD)], top=2.4, gap=0.7)
        self.nar("Here is a current that circles an axis, shown in a plane containing the axis. There is a current free region near the origin and another far away. We want the vector potential in both, as a series in Legendre functions of order one. We need each coefficient as an integral over the current. And we must explain why the series has no term with L equal to zero.",
                 [FadeIn(h), FadeIn(m), FadeIn(lab), FadeIn(st[0])],
                 still(),
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc46b_s(self):
        h = head("Q46", "Key idea: only m = 1 survives")
        c, m = self.meridian()
        eq = col([r"A_\phi(r,\theta)=\frac{\mu_0}{4\pi}\int\frac{J(r',\theta')\cos\phi'}{|\mathbf{x}-\mathbf{x}'|}\,d^3x'",
                  r"\frac{1}{|\mathbf{x}-\mathbf{x}'|}=\sum_{l=0}^{\infty}\frac{r_<^l}{r_>^{l+1}}\Big[P_lP_l'",
                  r"\qquad+2\sum_{m=1}^{l}\frac{(l-m)!}{(l+m)!}P^m_lP^{m\prime}_l\cos m\phi'\Big]",
                  r"\int_0^{2\pi}\cos\phi'\cos m\phi'\,d\phi'=\pi\,\delta_{m1}",
                  r"m=1:\qquad 2\,\frac{(l-1)!}{(l+1)!}=\frac{2}{l(l+1)}",
                  r"A_\phi=\frac{\mu_0}{4\pi}\sum_{l\ge1}\frac{P^1_l(\cos\theta)}{l(l+1)}\int J\,P^1_l(\cos\theta')\,\frac{r_<^l}{r_>^{l+1}}\,d^3x'"], top=2.8, fs=28, gap=0.27)
        self.nar("Put the field point in the x z plane. Then A phi is the y component, and each source element contributes J cosine phi prime. Expand the inverse distance with the addition theorem of spherical harmonics. Here the primed functions depend on theta prime. Now integrate over the azimuth of the source. Only the term with m equal to one survives, giving pi. Its coefficient is two over l times l plus one. Writing the remaining integral as half of a volume integral cancels the factor of two.",
                 [FadeIn(h), FadeIn(m), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(box(eq[5]))])

    def sc46c_s(self):
        h = head("Q46", "Inside, outside, and no monopole")
        c, m = self.meridian()
        inner = Circle(radius=0.95, color=EC, stroke_width=5).set_fill(EC, 0.2).move_to(P2(*c))
        outer = Circle(radius=2.2, color=GF, stroke_width=5).move_to(P2(*c))
        eq = col([r"\text{inside:}\ \ A_\phi=\frac{\mu_0}{4\pi}\sum_L c_L\,r^LP^1_L",
                  r"c_L=\frac{1}{L(L+1)}\int r'^{-L-1}P^1_L(\cos\theta')\,J\,d^3x'",
                  r"\text{outside:}\ \ A_\phi=\frac{\mu_0}{4\pi}\sum_L d_L\,r^{-L-1}P^1_L",
                  r"d_L=\frac{1}{L(L+1)}\int r'^{L}P^1_L(\cos\theta')\,J\,d^3x'",
                  r"L=0:\ \ P^1_0=0\ \ (\text{no monopole, }\int\mathbf{J}\,d^3x=0)",
                  r"L=1:\ \ d_1=\tfrac12\int r'\sin\theta'\,J\,d^3x'=|\mathbf{m}|\ \ \checkmark",
                  ("Takeaway: axial symmetry keeps only m = 1.", GF)], top=2.8, fs=30, gap=0.26)
        self.nar("Inside the hole the source radius is always the larger one, so powers of r appear. These coefficients are the internal moments. Far outside the source radius is the smaller one, so inverse powers appear. These are the external moments. The function P one zero vanishes, so there is no L equal to zero term. Physically, a steady localized current has zero total integral, so nothing falls off as one over r. The first term outside is exactly the magnetic moment, which checks the normalisation. The sign convention of the Legendre function cancels, because it appears twice. Some books write an overall minus sign, which only flips the sign of the moments. The lesson is that axial symmetry keeps only m equal to one.",
                 [FadeIn(h), FadeIn(m), FadeIn(inner), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeOut(inner), Create(outer), FadeIn(eq[2])],
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 still(),
                 [FadeIn(eq[5]), Create(box(eq[5]))],
                 still(),
                 FadeIn(eq[6]),
                 still())

    # ================================================================ Q47
    def coils(self, b, c=(-3.9, -0.3), a=1.5):
        out = VGroup()
        for z in (-b / 2, b / 2):
            x = c[0] + z * a
            out.add(ell((x, c[1]), 0.3, a, RHO, 5))
        return out

    def sc47a_s(self):
        h = head("Q47", "Two coaxial coils")
        cs = self.coils(1.0)
        axis = arr(P2(-6.8, -0.3), P2(-0.8, -0.3), GREY_B, 2.5, 0.14)
        lab = VGroup(E(r"z", (-0.9, -0.65), 28), E(r"b", (-3.9, -2.35), 30), E(r"a", (-5.0, 0.45), 28), vec((-4.65, -0.3), (-4.65, 1.2), WHITE, 3, 0.12),
                     arr(P2(-4.2, -2.1), P2(-4.65, -2.1), GREY_B, 2.5, 0.1), arr(P2(-3.6, -2.1), P2(-3.15, -2.1), GREY_B, 2.5, 0.1))
        st = col([("Two identical loops of radius a, separation b, carry current I in the same sense.", WHITE),
                  (r"(a) Expand $B_z$ on the axis about the midpoint up to $z^4$.", GLD),
                  (r"(b) Show that for $b=a$ the $z^2$ term vanishes.", GLD),
                  (r"Find the largest $|z|/a$ with the field uniform to one part in $10^4$.", GLD)], top=2.4, gap=0.75)
        self.nar("Two identical loops sit face to face on a common axis, with currents in the same sense. We expand the axial field about the midpoint, up to the fourth power of z. Then we choose the separation equal to the radius. We show the quadratic term disappears, and find how far the field stays uniform.",
                 [FadeIn(h), FadeIn(cs), Create(axis), FadeIn(lab), FadeIn(st[0])],
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc47b_s(self):
        h = head("Q47", "Expand with a generating function")
        ax = Ax((-6.4, -2.4), 5.4, 4.0, -2, 2, 0, 1.15)
        fr = ax.frame()
        B1 = lambda z, z0: 0.5 * (1 + (z - z0) ** 2) ** -1.5
        g1 = ax.curve(lambda z: B1(z, 0.5), EC, w=3)
        g2 = ax.curve(lambda z: B1(z, -0.5), GF, w=3)
        tot = ax.curve(lambda z: B1(z, 0.5) + B1(z, -0.5), BC)
        lbl = VGroup(ax.lab(r"z/a", 2, 0, GREY_B, 24, DOWN * 0.3), ax.lab(r"B_z/(\mu_0I/a)", -0.4, 1.15, BC, 24, LEFT * 0.4), ax.lab(r"b=a", 1.1, 0.95, WHITE, 26))
        eq = col([r"B_z=\frac{\mu_0Ia^2}{2}\sum_\pm\big[a^2+(z\mp b/2)^2\big]^{-3/2}",
                  r"d^2=a^2+\frac{b^2}{4},\quad t=\frac zd,\quad x=\frac{b}{2d}",
                  r"\text{each term}=d^{-3}\,(1\mp 2xt+t^2)^{-3/2}",
                  r"(1-2xt+t^2)^{-3/2}=\sum_nC^{3/2}_n(x)\,t^n",
                  r"C_0=1,\ \ C_2=\frac{15x^2-3}{2},\ \ C_4=\frac{15}{8}(21x^4-14x^2+1)",
                  r"\text{sum of both loops: odd }n\text{ cancel, even }n\text{ double}"], top=2.75, fs=30, gap=0.36)
        self.nar("Each loop contributes the standard on axis field, centred half a separation from the middle. Here are the two bumps and their sum for equal radius and separation. To expand, define d as the distance from the midpoint to either wire. Then each term is a power of one quadratic in t. That is precisely the generating function of the Gegenbauer polynomials. We only need the even ones up to four. The two loops have opposite signs of x, so odd powers cancel.",
                 [FadeIn(h), Create(fr), FadeIn(lbl), FadeIn(eq[0])],
                 [Create(g1), Create(g2), Create(tot)],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 FadeIn(eq[5]))

    def sc47c_s(self):
        h = head("Q47", "The expansion and the Helmholtz choice")
        ax = Ax((-6.4, -2.4), 5.4, 4.0, -1.2, 1.2, 0.2, 1.0)
        fr = VGroup(arr(ax.P(-1.2, 0.2), ax.P(1.2, 0.2) + RIGHT * 0.2, GREY_B, 2.5, 0.13), arr(ax.P(-1.2, 0.2), ax.P(-1.2, 1.0) + UP * 0.2, GREY_B, 2.5, 0.13))
        b = ValueTracker(0.6)

        def crv():
            bb = b.get_value()
            return ax.curve(lambda z: 0.5 * ((1 + (z - bb / 2) ** 2) ** -1.5 + (1 + (z + bb / 2) ** 2) ** -1.5), BC)
        cv = always_redraw(crv)
        dec = DecimalNumber(0.6, num_decimal_places=2, font_size=30, color=GLD).move_to(P2(-3.3, 2.3))
        dec.add_updater(lambda m: m.set_value(b.get_value()))
        bl = E(r"b/a=", (-4.3, 2.3), 30, 2, GLD)
        zl = ax.lab(r"z/a", 1.2, 0.2, GREY_B, 24, DOWN * 0.3)
        eq = col([r"\frac{C_2}{d^2}=\frac{3(b^2-a^2)}{2d^4}",
                  r"\frac{C_4}{d^4}=\frac{15(b^4-6a^2b^2+2a^4)}{16d^8}",
                  r"B_z=\frac{\mu_0Ia^2}{d^3}\Big[1+\frac{3(b^2-a^2)}{2d^4}z^2",
                  r"\qquad\qquad+\frac{15(b^4-6a^2b^2+2a^4)}{16d^8}z^4+\dots\Big]",
                  r"b=a:\quad d^2=\tfrac54a^2,\quad \frac{B_z}{B_z(0)}=1-\frac{144}{125}\Big(\frac za\Big)^4",
                  r"\frac{144}{125}\Big(\frac za\Big)^4=10^{-4}\ \Rightarrow\ \frac{|z|}{a}\approx0.097"], top=2.75, fs=30, gap=0.36)
        self.nar("Insert x into the two polynomials to get the coefficients. Here is the series up to the fourth power. Now watch the field as the separation changes. For close loops the centre is a peak. As the separation grows the peak flattens. At b equal to a the quadratic coefficient is exactly zero, which gives the flattest top. Beyond that the centre becomes a dip. For this Helmholtz pair the first correction is quartic. One part in ten thousand holds for z up to about zero point zero nine seven radii.",
                 [FadeIn(h), Create(fr), FadeIn(zl), FadeIn(eq[0]), FadeIn(eq[1])],
                 [FadeIn(eq[2]), FadeIn(eq[3])],
                 [FadeIn(cv), FadeIn(dec), FadeIn(bl)],
                 still(),
                 cont(Glide(b, 0.85), 3.0),
                 cont(Glide(b, 1.0), 2.0),
                 cont(Glide(b, 1.6), 4.0),
                 [Glide(b, 1.0), FadeIn(eq[4])],
                 [FadeIn(eq[5]), Create(box(eq[5]))])

    def sc47d_s(self):
        h = head("Q47", "Sanity check")
        cs = self.coils(1.0)
        axis = DashedLine(P2(-6.8, -0.3), P2(-0.8, -0.3), color=GREY_B)
        hl = Line(P2(-4.05, -0.3), P2(-3.75, -0.3), color=GF, stroke_width=12)
        eq = col([r"B_z(0)=\Big(\frac45\Big)^{3/2}\frac{\mu_0I}{a}\approx0.716\,\frac{\mu_0I}{a}",
                  r"\text{exact field at }z=0.097a:\ \ 1-\frac{B_z}{B_z(0)}\approx1.0\times10^{-4}",
                  r"b\to0:\ \ B_z\to\frac{\mu_0(2I)a^2}{2(a^2+z^2)^{3/2}}",
                  ("Takeaway: symmetry kills odd terms, one choice of b kills the quadratic one.", GF)], top=2.4, fs=32, gap=0.7)
        self.nar("The central field is about zero point seven two mu zero I over a. Evaluating the exact field at our limit gives a change of one part in ten thousand. When the separation goes to zero, the two loops merge into one loop with double the current. That is the region where a Helmholtz pair is useful.",
                 [FadeIn(h), FadeIn(cs), FadeIn(axis), FadeIn(eq[0])],
                 [FadeIn(eq[1]), Create(hl)],
                 FadeIn(eq[2]),
                 FadeIn(eq[3]))

    # ================================================================ Q48
    def sc48a_s(self):
        h = head("Q48", "Averages of B over a ball")
        ball = disc((-3.8, -0.4), 2.0, GREY_B, 0.2)
        lp = VGroup(ell((-4.2, -0.6), 0.8, 0.3), arr(P2(-4.25, -0.9), P2(-3.75, -0.88), RHO, 4, 0.15))
        mv = vec((-4.2, -0.6), (-4.2, 0.6), GF, 6)
        out = ell((-1.3, -3.1), 0.55, 0.22)
        st = col([("(a) Show the integral of J is dp/dt, so that for steady currents m does not depend on the origin.", WHITE),
                  ("(b) Average B over a ball, from currents inside it.", WHITE),
                  ("(c) Average B over a ball, from currents outside it.", WHITE),
                  ("(d) Average the ideal dipole field and resolve the clash with (b).", WHITE)], top=2.5, gap=0.65)
        self.nar("We study a magnetic dipole moment and the average field it makes. First, the integral of the current is the rate of change of the electric dipole moment. Second, we average B over a ball holding all the currents. Third, we average B from currents entirely outside. Last, we integrate the textbook dipole field and find a surprise.",
                 [FadeIn(h), FadeIn(ball), FadeIn(lp), FadeIn(mv)],
                 FadeIn(st[0]),
                 FadeIn(st[1]),
                 [FadeIn(st[2]), Create(out)],
                 FadeIn(st[3]))

    def sc48b_s(self):
        h = head("Q48", "(a) Current integral and the origin")
        region = disc((-3.8, -0.4), 1.9, GREY_B, 0.2)
        rng = np.random.RandomState(5)
        dots = VGroup()
        arrs = VGroup()
        for k in range(9):
            p = (-3.8 + rng.uniform(-1.2, 1.2), -0.4 + rng.uniform(-1.2, 1.2))
            dots.add(dot(p, REDc if k % 2 else EC, 0.09))
            d = rng.uniform(0, TAU)
            arrs.add(vec(p, (p[0] + 0.5 * np.cos(d), p[1] + 0.5 * np.sin(d)), RHO, 3, 0.12))
        o1 = VGroup(dot((-6.2, -2.6), WHITE, 0.1), E(r"O", (-6.55, -2.6), 28))
        o2 = VGroup(dot((-1.3, -2.6), GF, 0.1), E(r"O'", (-0.95, -2.6), 28, 2, GF))
        dv = vec((-6.1, -2.6), (-1.4, -2.6), GF, 4)
        dl = E(r"\mathbf{d}", (-3.8, -2.95), 30, 2, GF)
        eq = col([r"\int J_i\,d^3x=\int\mathbf{J}\cdot\nabla x_i\,d^3x",
                  r"=\oint x_i\,\mathbf{J}\cdot d\mathbf{a}-\int x_i\,\nabla\cdot\mathbf{J}\,d^3x",
                  r"\nabla\cdot\mathbf{J}=-\partial_t\rho\ \Rightarrow\ \int\mathbf{J}\,d^3x=\frac{d\mathbf{p}}{dt}",
                  r"\mathbf{m}'=\frac12\int(\mathbf{x}-\mathbf{d})\times\mathbf{J}\,d^3x",
                  r"\mathbf{m}'=\mathbf{m}-\frac12\,\mathbf{d}\times\int\mathbf{J}\,d^3x",
                  r"\text{steady:}\ \ \int\mathbf{J}\,d^3x=0\ \Rightarrow\ \mathbf{m}'=\mathbf{m}"], top=2.75, fs=32, gap=0.34)
        self.nar("Write the x i component of J as J dotted into the gradient of x i. Integrate by parts, and the surface term vanishes for a confined distribution. Charge conservation replaces the divergence by minus the time derivative of the density. So the integral of J is the time derivative of the electric dipole moment. Now move the origin by a vector d. The moment changes only by d cross that integral. For steady currents the integral vanishes, so m does not depend on the origin.",
                 [FadeIn(h), FadeIn(region), FadeIn(dots), FadeIn(arrs), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(o1), FadeIn(o2), Create(dv), FadeIn(dl), FadeIn(eq[3])],
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(box(eq[5]))])

    def sc48c_s(self):
        h = head("Q48", "(b) and (c): inside and outside currents")
        ball = disc((-3.8, -0.4), 2.0, GREY_B, 0.2)
        lp = ell((-4.3, -0.8), 0.75, 0.28)
        src = dot((-4.3, -0.8), RHO, 0.1)
        normals = VGroup(*[vec((-3.8 + 2.0 * np.cos(t), -0.4 + 2.0 * np.sin(t)), (-3.8 + 2.55 * np.cos(t), -0.4 + 2.55 * np.sin(t)), EC, 4, 0.14) for t in np.linspace(0, TAU, 12, endpoint=False)])
        out = VGroup(ell((-1.1, 2.0), 0.55, 0.22), E(r"\text{outside}", (-1.25, 2.65), 24, 2, RHO))
        ctr = dot((-3.8, -0.4), GF, 0.11)
        eq = col([r"\int_{\rm ball}\mathbf{B}\,d^3x=\oint\hat{\mathbf{n}}\times\mathbf{A}\,da",
                  r"=\frac{\mu_0}{4\pi}\int\left[\oint\frac{\hat{\mathbf{n}}\,da}{|\mathbf{x}-\mathbf{x}'|}\right]\times\mathbf{J}(\mathbf{x}')\,d^3x'",
                  r"\oint\frac{\hat{\mathbf{n}}\,da}{|\mathbf{x}-\mathbf{x}'|}=\frac{4\pi}{3}\mathbf{x}'\ \ (r'<R),\quad\frac{4\pi R^3}{3}\frac{\mathbf{x}'}{r'^3}\ \ (r'>R)",
                  r"\text{inside:}\ \ \bar{\mathbf{B}}=\frac{\mu_0}{4\pi}\,\frac{2\mathbf{m}}{R^3}",
                  r"\text{outside:}\ \ \bar{\mathbf{B}}=\frac{\mu_0}{4\pi}\int\frac{\mathbf{x}'\times\mathbf{J}}{r'^3}\,d^3x'",
                  r"=\mathbf{B}(\text{centre})"], top=2.75, fs=30, gap=0.34)
        self.nar("The volume integral of a curl becomes a surface integral of n cross A. Insert the potential of the currents and swap the order of integration. What is left is an integral over the sphere that depends only on the source point. Only the first Legendre term survives, with two forms for a source inside or outside. For currents inside, the leftover is x prime cross J, which is twice the moment. Dividing by the ball volume gives the average. For currents outside we get the Biot Savart integral evaluated at the centre. So the outside average equals the field at the centre.",
                 [FadeIn(h), FadeIn(ball), FadeIn(eq[0]), FadeIn(normals)],
                 FadeIn(eq[1]),
                 [FadeIn(lp), FadeIn(src)],
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 [FadeIn(out), FadeIn(eq[4])],
                 [FadeIn(ctr), FadeIn(eq[5])])

    def sc48d_s(self):
        h = head("Q48", "(d) The missing contact term")
        c = P2(-3.8, -0.4)
        ball = disc((-3.8, -0.4), 2.2, GREY_B, 0.12)

        def F(p):
            r = p - c
            n = np.linalg.norm(r[:2]) + 1e-9
            rh = r / n
            m = np.array([0.0, 1.0, 0.0])
            return (3 * np.dot(m, rh) * rh - m) / n ** 3
        fl = VGroup()
        for t in np.linspace(0.35, PI - 0.35, 8):
            for sg in (1, -1):
                p0 = c + 0.3 * np.array([sg * np.sin(t), np.cos(t), 0.0])
                pts = stream(F, p0, step=0.03, nmax=500, box=(c[0] - 2.9, c[0] + 2.9, c[1] - 2.6, c[1] + 2.6), stop=lambda p: np.linalg.norm(p - c) < 0.27)
                if len(pts) > 12:
                    fl.add(poly_line(pts, BC, 2.5, 4))
        core = dot((-3.8, -0.4), GF, 0.14)
        mm = VGroup(vec((-3.8, 0.0), (-3.8, 1.3), GF, 6, 0.2), E(r"\mathbf{m}", (-3.4, 1.3), 30, 1, GF))
        eq = col([r"\mathbf{B}_{\rm dip}=\frac{\mu_0}{4\pi}\,\frac{3(\mathbf{m}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}-\mathbf{m}}{r^3}",
                  r"\oint\big[3(\mathbf{m}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}-\mathbf{m}\big]d\Omega=4\pi\mathbf{m}-4\pi\mathbf{m}=0",
                  r"\text{but (b) says}\ \ \int\mathbf{B}\,d^3x=\frac{2\mu_0}{3}\,\mathbf{m}",
                  r"\mathbf{B}=\mathbf{B}_{\rm dip}+\frac{2\mu_0}{3}\,\mathbf{m}\,\delta(\mathbf{x})",
                  r"\text{electric (6.2):}\ \ \mathbf{E}=\mathbf{E}_{\rm dip}-\frac{\mathbf{p}}{3\epsilon_0}\,\delta(\mathbf{x})",
                  ("Takeaway: never drop the point at the origin.", GF)], top=2.75, fs=32, gap=0.34)
        self.nar("Take the field of an ideal dipole and average it over the same ball. Do the angular integral first, on each shell. The average of r hat r hat is one third, so the two pieces cancel exactly. Yet part b says the integral is two thirds mu zero m. The missing flux is hidden at the centre, inside the tiny loop. We add it as a delta function term. In the electric case the contact term is minus p over three epsilon zero. The sign and the factor two differ, because inside a loop the field runs along the moment. This contact term is what produces the hyperfine splitting of hydrogen.",
                 [FadeIn(h), FadeIn(ball), cont(Create(fl), 3.0), FadeIn(mm), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(core),
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 FadeIn(eq[4]),
                 FadeIn(eq[5]),
                 still())

    # ================================================================ Q49
    def loop_scene(self, th0=0.8, ph0=1.2):
        c = P2(-3.8, -0.5)
        s = 1.35
        n = np.array([np.sin(th0) * np.cos(ph0), np.sin(th0) * np.sin(ph0), np.cos(th0)])
        ax = VGroup(v3((0, 0, 0), (2.1, 0, 0), c, s, GREY_B, 2.5), v3((0, 0, 0), (0, 2.1, 0), c, s, GREY_B, 2.5), v3((0, 0, 0), (0, 0, 1.9), c, s, GREY_B, 2.5))
        lbl = VGroup(*[E(t, (0, 0), 26, 1, GREY_B).move_to(prj(np.array(p, dtype=float), AZ, EL, c, s)) for t, p in (("x", (2.4, 0, 0)), ("y", (0, 2.35, 0)), ("z", (0, 0, 2.2)))])
        return c, s, n, VGroup(ax, lbl)

    def sc49a_s(self):
        h = head("Q49", "A tilted loop in a nonuniform field")
        c, s, n, ax = self.loop_scene()
        lp = circ3((0, 0, 0), 1.2, n, c, s)
        nv = v3((0, 0, 0), 1.6 * n, c, s, GF, 6)
        nl = E(r"\hat{\mathbf{n}}(\theta_0,\phi_0)", (-2.2, 2.45), 28, 2.6, GF)
        st = col([("A circular loop of current I sits at the origin with normal n.", WHITE),
                  r"B_x=B_0(1+\beta y),\qquad B_y=B_0(1+\beta x)",
                  (r"Find the force exactly.", GLD),
                  ("Find the torque to lowest order.", GLD),
                  ("Do higher order torque terms vanish for a circle? For other shapes?", GLD)], top=2.4, fs=36, gap=0.6)
        self.nar("A tilted current loop sits at the origin. The applied field has a uniform part and a part that grows linearly with position. We want the exact force on the loop. Then we want the torque, and we ask whether higher corrections vanish, and for which shapes.",
                 [FadeIn(h), FadeIn(ax), FadeIn(lp), FadeIn(nv), FadeIn(nl), FadeIn(st[0])],
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 [FadeIn(st[3]), FadeIn(st[4])])

    def sc49b_s(self):
        h = head("Q49", "The force")
        c, s, n, ax = self.loop_scene()
        lp = circ3((0, 0, 0), 1.2, n, c, s)
        fld = VGroup()
        for x in (-1.1, 0.0, 1.1):
            for y in (-1.1, 0.0, 1.1):
                B = np.array([1 + 0.45 * y, 1 + 0.45 * x, 0.0])
                p = np.array([x, y, -0.9])
                fld.add(v3(p, p + 0.3 * B, c, s, BC, 3, 0.11))
        tip = (1.7 * np.sin(1.2), 1.7 * np.cos(1.2), 0.0)
        F = v3((0, 0, 0), tip, c, s, GLD, 7, 0.22)
        Fl = E(r"\mathbf{F}", (0, 0), 32, 1, GLD).move_to(prj(np.array(tip) * 1.18, AZ, EL, c, s))
        eq = col([r"\nabla\cdot\mathbf{B}=0,\quad\nabla\times\mathbf{B}=B_0\beta(1-1)\,\hat{\mathbf{z}}=0",
                  r"\mathbf{F}=I\oint d\mathbf{l}\times\mathbf{B}=I\int\nabla(\hat{\mathbf{n}}\cdot\mathbf{B})\,da",
                  r"\nabla\mathbf{B}\ \text{constant}\ \Rightarrow\ \mathbf{F}=\nabla(\mathbf{m}\cdot\mathbf{B}),\ \ \text{exactly}",
                  r"\mathbf{m}=I\pi a^2\hat{\mathbf{n}}",
                  r"\mathbf{m}\cdot\mathbf{B}=mB_0\,[n_x(1+\beta y)+n_y(1+\beta x)]",
                  r"\mathbf{F}=I\pi a^2B_0\beta\sin\theta_0\,(\sin\phi_0\,\hat{\mathbf{x}}+\cos\phi_0\,\hat{\mathbf{y}})"], top=2.75, fs=32, gap=0.34)
        self.nar("First check that this is a legitimate field where the loop sits. Its divergence and curl both vanish. Stokes' theorem turns the line integral of the force into an area integral of the gradient of n dot B. The gradient of B is constant, so the integrand is the same everywhere on the area. The force is therefore exactly the gradient of m dot B. Here m is current times area along the normal. Write out m dot B. Its gradient lies in the x y plane, as shown. So the dipole formula is exact here, with no higher terms. As a check, a normal along z gives no force, since the field has no z component.",
                 [FadeIn(h), FadeIn(ax), FadeIn(lp), Create(fld), FadeIn(eq[0])],
                 still(),
                 FadeIn(eq[1]),
                 still(),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(box(eq[5])), Create(F), FadeIn(Fl)],
                 still(),
                 still())

    def sc49c_s(self):
        h = head("Q49", "The torque, and other shapes")
        c, s, n, ax = self.loop_scene()
        lp = circ3((0, 0, 0), 1.2, n, c, s)
        ref = np.array([0, 0, 1.0])
        u = np.cross(n, ref)
        u /= np.linalg.norm(u)
        v = np.cross(n, u)
        V = np.array([[1.5, 0.0], [-1.0, 1.25], [-0.5, -1.25]])
        V = V - V.mean(0)
        tri = poly3([prj(V[i % 3][0] * u + V[i % 3][1] * v, AZ, EL, c, s) for i in range(4)], GF, 6)
        cen = Dot(prj(np.zeros(3), AZ, EL, c, s), radius=0.1, color=GLD)
        cl = N("area centroid at the origin", (-3.8, -3.4), GLD, 22, 5)
        eq = col([r"\mathbf{N}=\mathbf{m}\times\mathbf{B}(0)",
                  r"=I\pi a^2B_0\,(-\cos\theta_0,\ \cos\theta_0,\ \sin\theta_0(\cos\phi_0-\sin\phi_0))",
                  r"\text{each patch: }d\mathbf{N}=I\,da\,[\hat{\mathbf{n}}\times\mathbf{B}(\mathbf{x})+\mathbf{x}\times\nabla(\hat{\mathbf{n}}\cdot\mathbf{B})]",
                  r"\text{linear in }\mathbf{x}\ \Rightarrow\ \text{value at the centroid times the area}",
                  r"\text{centroid}=0:\ \ \mathbf{N}=\mathbf{m}\times\mathbf{B}(0)\ \text{exactly}",
                  ("So higher terms vanish for a circle, and for any flat loop centred this way.", GF),
                  ("A shifted or non flat loop generally picks up extra terms.", WHITE)], top=2.8, fs=30, gap=0.27)
        self.nar("At lowest order the torque is m cross the field at the origin, written out here. To test higher orders, tile the area with tiny dipoles. Each one feels its own couple, plus the lever arm times the force on it. Both pieces are linear in position. The integral of a linear function over a flat area is its value at the centroid. So for a centroid at the origin, the dipole torque is exact. This holds for the circle. It also holds for a rectangle, an ellipse, or even this triangle. Shift the loop or bend it out of a plane, and extra terms appear. So for a flat loop, put the origin at the area centroid.",
                 [FadeIn(h), FadeIn(ax), FadeIn(lp), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 still(),
                 [FadeIn(eq[3]), FadeIn(cen), FadeIn(cl)],
                 [FadeIn(eq[4]), Create(box(eq[4]))],
                 FadeIn(eq[5]),
                 ReplacementTransform(lp, tri),
                 [tri.animate.shift(RIGHT * 0.7), FadeIn(eq[6]), FadeOut(cl)],
                 still())

    # ================================================================ Q50
    def two_loops(self, sep=1.6):
        c = P2(-3.9, -0.4)
        l1 = ell((-3.9, -0.4 - sep / 2), 1.5, 0.42)
        l2 = ell((-3.9, -0.4 + sep / 2), 1.5, 0.42)
        return l1, l2

    def sc50a_s(self):
        h = head("Q50", "Two coaxial loops")
        l1, l2 = self.two_loops(2.2)
        axis = DashedLine(P2(-3.9, -2.9), P2(-3.9, 2.4), color=GREY_B)
        lab = VGroup(E(r"R", (-6.3, -0.4), 30), arr(P2(-6.0, -0.4), P2(-6.0, 0.7), GREY_B, 2.5, 0.1), arr(P2(-6.0, -0.4), P2(-6.0, -1.5), GREY_B, 2.5, 0.1),
                     E(r"a", (-3.1, 0.9), 28), vec((-3.9, 0.7), (-2.4, 0.7), WHITE, 3, 0.12))
        st = col([("Two identical loops of radius a share an axis, a distance R apart.", WHITE),
                  r"(a)\ \ M_{12}=\mu_0\pi a^2\int_0^\infty e^{-kR}J_1^2(ka)\,dk",
                  (r"(b) Find the first three terms for $R>2a$.", GLD),
                  ("(c) Find the force, and check its leading term with dipoles.", GLD)], top=2.4, fs=34, gap=0.7)
        self.nar("Two equal loops are stacked on one axis. We derive the mutual inductance as a Bessel integral. Then we expand it for loops farther apart than their diameter. Finally we find the force and compare it with two point dipoles.",
                 [FadeIn(h), FadeIn(l1), FadeIn(l2), FadeIn(axis), FadeIn(lab), FadeIn(st[0])],
                 FadeIn(st[1]),
                 FadeIn(st[2]),
                 FadeIn(st[3]))

    def sc50b_s(self):
        h = head("Q50", "(a) The potential of one loop, then the flux")
        l1, l2 = self.two_loops(2.2)
        axis = DashedLine(P2(-3.9, -2.9), P2(-3.9, 2.4), color=GREY_B)
        lab = VGroup(E(r"I_2", (-1.95, -1.5), 30, 1, RHO), E(r"I_1", (-1.95, 0.7), 30, 1, RHO))
        av = VGroup(*[arr(P2(-3.9 + 1.5 * np.cos(t), 0.7 + 0.42 * np.sin(t)), P2(-3.9 + 1.5 * np.cos(t + 0.45), 0.7 + 0.42 * np.sin(t + 0.45)), PUR, 8, 0.2) for t in np.linspace(0.3, TAU + 0.3, 6, endpoint=False)])
        eq = col([r"A_\phi=\int_0^\infty c(k)\,e^{-k|z|}J_1(k\rho)\,dk",
                  r"\text{jump at }z=0:\ \ 2\int_0^\infty k\,c\,J_1(k\rho)\,dk=\mu_0I\,\delta(\rho-a)",
                  r"\delta(\rho-a)=a\int_0^\infty k\,J_1(ka)J_1(k\rho)\,dk",
                  r"A_\phi=\frac{\mu_0Ia}{2}\int_0^\infty e^{-k|z|}J_1(ka)J_1(k\rho)\,dk",
                  r"W_{12}=\int\mathbf{J}_1\cdot\mathbf{A}_2\,d^3x=I_1\,2\pi a\,A_\phi(a,R)",
                  r"M_{12}=\mu_0\pi a^2\int_0^\infty e^{-kR}J_1^2(ka)\,dk"], top=2.75, fs=32, gap=0.3)
        self.nar("Away from the loop, solutions with one azimuthal direction are Bessel J one times decaying exponentials. The current sheet at z equal to zero makes the radial field jump. The ring current is a delta function in rho, and Fourier Bessel theory expands it in the same J one. Matching coefficients gives the potential of one loop. The interaction energy is the current of the first loop times the potential of the second around it. Dividing by the two currents gives the mutual inductance, at rho equal a and z equal R.",
                 [FadeIn(h), FadeIn(l1), FadeIn(l2), FadeIn(axis), FadeIn(lab), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 FadeIn(eq[3]),
                 [FadeIn(eq[4]), FadeIn(av)],
                 [FadeIn(eq[5]), Create(box(eq[5]))])

    def sc50c_s(self):
        h = head("Q50", "(b) The expansion far apart")
        ax = Ax((-6.4, -2.6), 5.4, 4.4, 2, 5, 0, 0.3)
        fr = VGroup(arr(ax.P(2, 0), ax.P(5, 0) + RIGHT * 0.2, GREY_B, 2.5, 0.13), arr(ax.P(2, 0), ax.P(2, 0.3) + UP * 0.2, GREY_B, 2.5, 0.13))
        ticks = VGroup(*[E(str(i), (0, 0), 22, 1, GREY_B).move_to(ax.P(i, 0) + DOWN * 0.28) for i in (2, 3, 4, 5)])
        pref = PI / 2
        rs = np.linspace(2.0, 5, 40)
        vals = [mutual(r) for r in rs]
        exact = plot(lambda r: ax.p(r, float(np.interp(r, rs, vals))), 2.0, 5, WHITE, 120, 6)
        t1 = ax.curve(lambda r: pref * r ** -3, EC, 2.0, 5, w=3)
        t3 = ax.curve(lambda r: pref * (r ** -3 - 3 * r ** -5 + 75 / 8 * r ** -7), GF, 2.0, 5, w=3)
        lbl = VGroup(E(r"R/a", (-1.0, -3.3), 24, 1.4), E(r"M/\mu_0a", (-5.5, 2.2), 26, 2),
                     E(r"\text{exact}", (-2.6, 1.4), 26, 2), E(r"\text{one term}", (-2.6, 0.9), 26, 2, EC), E(r"\text{three terms}", (-2.6, 0.4), 26, 2.4, GF))
        eq = col([r"J_1^2(x)=\frac{x^2}{4}-\frac{x^4}{16}+\frac{5x^6}{768}-\dots",
                  r"\int_0^\infty e^{-kR}k^n\,dk=\frac{n!}{R^{n+1}}",
                  r"\frac{a^2}{4}\frac{2}{R^3}-\frac{a^4}{16}\frac{24}{R^5}+\frac{5a^6}{768}\frac{720}{R^7}",
                  r"M_{12}=\frac{\mu_0\pi a}{2}\Big[\Big(\frac aR\Big)^3-3\Big(\frac aR\Big)^5+\frac{75}{8}\Big(\frac aR\Big)^7\Big]",
                  r"\text{leading: flux of a dipole},\ \frac{\mu_0m}{2\pi R^3}\pi a^2\ \ \checkmark"], top=2.75, fs=32, gap=0.42)
        self.nar("For large R the exponential cuts the integral off at small k, so expand J one squared there. Each power of k integrates to a factorial. Multiply term by term. Collecting gives the series, odd powers of a over R. The white curve is the integral computed numerically. One term is good only far away. Three terms hug the curve down to about three radii. The leading term is simply the flux of a dipole field through the second loop.",
                 [FadeIn(h), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 FadeIn(eq[2]),
                 [FadeIn(eq[3]), Create(box(eq[3]))],
                 [Create(fr), FadeIn(ticks), FadeIn(lbl[0]), FadeIn(lbl[1]), Create(exact), FadeIn(lbl[2])],
                 [Create(t1), FadeIn(lbl[3])],
                 [Create(t3), FadeIn(lbl[4])],
                 FadeIn(eq[4]))

    def sc50d_s(self):
        h = head("Q50", "(c) The force, and the dipole check")
        sep = ValueTracker(3.0)
        l1 = always_redraw(lambda: ell((-3.9, -0.4 - sep.get_value() / 2), 1.5, 0.42))
        l2 = always_redraw(lambda: ell((-3.9, -0.4 + sep.get_value() / 2), 1.5, 0.42))
        axis = DashedLine(P2(-3.9, -3.0), P2(-3.9, 2.5), color=GREY_B)
        f1 = always_redraw(lambda: vec((-6.0, -0.4 - sep.get_value() / 2), (-6.0, -0.4 - sep.get_value() / 2 + 0.7), GF, 7, 0.22))
        f2 = always_redraw(lambda: vec((-6.0, -0.4 + sep.get_value() / 2), (-6.0, -0.4 + sep.get_value() / 2 - 0.7), GF, 7, 0.22))
        eq = col([r"W=I^2M,\qquad F_R=+\,I^2\,\frac{dM}{dR}\quad(\text{fixed currents})",
                  r"F_R=-\frac{\mu_0\pi I^2}{2}\Big[3\Big(\frac aR\Big)^4-15\Big(\frac aR\Big)^6+\frac{525}{8}\Big(\frac aR\Big)^8\Big]",
                  r"\text{negative: parallel currents attract}",
                  r"\text{dipoles:}\ \ F=-\frac{3\mu_0m^2}{2\pi R^4},\quad m=\pi a^2I",
                  r"=-\frac{3\mu_0\pi I^2a^4}{2R^4}\ \ \checkmark",
                  ("Takeaway: one integral gives the inductance, its derivative gives the force.", GF)], top=2.75, fs=30, gap=0.34)
        self.nar("At fixed currents the force is the current squared times the derivative of M. Differentiate the series term by term. The result is negative, so the loops pull towards each other. Now treat each loop as a dipole with moment pi a squared I. Two coaxial parallel dipoles attract with this inverse fourth power law. It matches our leading term exactly.",
                 [FadeIn(h), FadeIn(l1), FadeIn(l2), FadeIn(axis), FadeIn(eq[0])],
                 FadeIn(eq[1]),
                 [FadeIn(eq[2]), FadeIn(f1), FadeIn(f2), cont(Glide(sep, 1.7), 3.0)],
                 [FadeIn(eq[3]), cont(Glide(sep, 3.6), 3.0)],
                 FadeIn(eq[4]),
                 [FadeIn(eq[5]), Create(box(eq[4]))])

    def sc99_end(self):
        self.end_card("Practice set", "Rework every problem on your own, then compare")
