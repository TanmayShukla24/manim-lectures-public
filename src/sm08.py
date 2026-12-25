"""SM08: ideal Bose gas, Bose-Einstein condensation, photons, phonons."""
from smhelp_L import *


def _bose(nu, z, L=4000):
    """Bose function g_nu(z) by direct series with an integral tail"""
    l = np.arange(1, L + 1, dtype=float)
    s = float(np.sum(z ** l / l ** nu))
    x = np.linspace(L + 0.5, L * 60, 200000)
    s += float(np.trapezoid(z ** x / x ** nu, x))
    return s


ZS = np.concatenate([np.linspace(0.0, 0.9, 40), 1 - np.logspace(-1.05, -5, 60), [1.0]])
G12 = np.array([_bose(0.5, z) if z < 0.99999 else 600.0 for z in ZS])
G32 = np.array([_bose(1.5, z) for z in ZS[:-1]] + [2.612375])
G52 = np.array([_bose(2.5, z) for z in ZS[:-1]] + [1.341487])


def zof(t):
    """fugacity at T/Tc = t"""
    if t <= 1:
        return 1.0
    return float(np.interp(2.612375 / t ** 1.5, G32, ZS))


def cv(t):
    if t <= 1:
        return 1.925672 * t ** 1.5
    z = zof(t)
    a, b, c = (float(np.interp(z, ZS, G)) for G in (G52, G32, G12))
    return 3.75 * a / b - 2.25 * b / c


def debye(t):
    """C/3Nk of a Debye solid at T/Theta"""
    if t <= 0.01:
        return 77.9273 * t ** 3
    x = np.linspace(1e-4, min(1 / t, 60), 3000)
    f = x ** 4 * np.exp(x) / np.expm1(x) ** 2
    return float(3 * t ** 3 * np.trapezoid(f, x))


def einstein(t):
    if t <= 0.03:
        return 0.0
    x = 1 / t
    return x * x * np.exp(x) / np.expm1(x) ** 2


def levels(x0, ys, w=1.6, col=GREY_B):
    return VGroup(*[Line(P2(x0, y), P2(x0 + w, y), color=col, stroke_width=3) for y in ys])


def ball(x, y, col=GLD, r=0.12):
    return Dot(P2(x, y), radius=r, color=col)


class SM08(PH):
    def sc00_title(self):
        self.title_card("SM08", "The ideal Bose gas: condensation, photons and phonons", course=COURSE)

    def sc01_plan(self):
        h = sec("Bosons at low temperature")
        rows = VGroup(*[pill(s, c, 6.0, 0.7, 22) for s, c in [
            ("thermodynamics of the Bose gas", EC), ("Bose-Einstein condensation", GF), ("cold atoms in a trap", PHI),
            ("blackbody radiation: photons", RHO), ("vibrating solids: phonons", BC)]])
        for i, r in enumerate(rows):
            r.move_to(P2(3.2, 2.2 - 1.0 * i))
        lv = levels(-6.0, [-2.0 + 0.6 * i for i in range(8)], 3.4)
        rng = np.random.RandomState(5)
        start = [(-5.8 + 3.0 * rng.rand(), -2.0 + 0.6 * rng.randint(0, 8) + 0.12) for _ in range(36)]
        dots = VGroup(*[ball(x, y, EC, 0.09) for x, y in start])
        low = [(-5.8 + 0.375 * (i % 9), -1.88 + 0.17 * (i // 9)) for i in range(36)]
        anims = [ApplyMethod(d.move_to, P2(*p)) for d, p in zip(dots[:30], low[:30])]
        lab = N("single particle levels", (-4.3, -2.8), GREY_B, 21)
        self.nar("In the last lecture we found that any number of bosons can share one level. This simple fact has remarkable consequences. Cool a gas of bosons enough, and a finite fraction of all particles drops into the single lowest level. This is Bose Einstein condensation. It happens without any attraction between the particles. We first work out the thermodynamics of the ideal Bose gas. Then we meet the condensate, and the cold atom experiments that made it visible. Finally we apply the same statistics to two gases of quanta whose number is not fixed. These are photons in a hot cavity, and phonons in a solid.",
                 [FadeIn(h), Create(lv), FadeIn(lab), FadeIn(dots)],
                 still(),
                 cont(AnimationGroup(*anims), 3.0),
                 ApplyMethod(dots[:30].set_color, GF),
                 still(),
                 [FadeIn(rows[0])],
                 [FadeIn(rows[1]), FadeIn(rows[2])],
                 still(),
                 [FadeIn(rows[3]), FadeIn(rows[4])])

    def sc02_dos(self):
        h = sec("Where we start: the density of states")
        a1 = E(r"\ln\mathcal Q=\frac{PV}{kT}=-\sum_\varepsilon\ln\big(1-ze^{-\beta\varepsilon}\big)", (-3.4, 2.4), 32)
        a2 = E(r"N=\sum_\varepsilon\frac{1}{z^{-1}e^{\beta\varepsilon}-1},\qquad z=e^{\mu/kT}\le1", (-3.4, 1.2), 32)
        o = P2(3.6, -0.6)
        ax1 = arr(o + P2(-2.4, 0), o + P2(2.7, 0), GREY_B, 2)
        ax2 = arr(o + P2(0, -2.4), o + P2(0, 2.7), GREY_B, 2)
        pts = VGroup(*[Dot(o + P2(0.33 * i, 0.33 * j), radius=0.035, color=GREY_B) for i in range(-7, 8) for j in range(-7, 8) if (i * i + j * j) * 0.33 ** 2 <= 5.5])
        c1 = Circle(radius=1.5, color=GLD).move_to(o)
        c2 = Circle(radius=1.85, color=GLD).move_to(o)
        lk = E(r"k_x", (6.55, -0.6), 28)
        lk2 = E(r"k_y", (3.6, 2.4), 28)
        a3 = E(r"\text{states up to }k:\quad\frac{V}{(2\pi)^3}\frac{4\pi k^3}{3}", (-3.4, -0.1), 32, GLD)
        a4 = E(r"\varepsilon=\frac{\hbar^2k^2}{2m}", (-3.4, -1.2), 34)
        a5 = E(r"a(\varepsilon)\,d\varepsilon=\frac{2\pi V}{h^3}(2m)^{3/2}\varepsilon^{1/2}\,d\varepsilon", (-3.4, -2.4), 34, GF)
        t = N("spinless particles (one internal state)", (-3.4, -3.35), GREY_B, 21)
        self.nar("We start from the grand canonical results of the previous lecture for bosons. The logarithm of the grand partition function is a sum over single particle levels. So is the number of particles. The fugacity z cannot exceed one, or the ground level occupation would turn negative. To do the sums we need to know how the levels are spaced. In a box of volume V the allowed wave vectors form a fine lattice. Each occupies a volume two pi cubed over V. The number of states with wave number below k is the volume of a sphere divided by that cell. For a nonrelativistic particle, the energy grows as k squared. Differentiating with respect to energy gives the density of states, which grows as the square root of the energy. We take particles with a single internal state, so there is no spin factor.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 still(),
                 [Create(ax1), Create(ax2), FadeIn(pts), FadeIn(lk), FadeIn(lk2)],
                 still(),
                 [Create(c1), FadeIn(a3)],
                 [FadeIn(a4), Create(c2)],
                 FadeIn(a5),
                 FadeIn(t))

    def sc03_ground(self):
        h = sec("Take the ground state out first")
        ax = Ax(-6.2, -1.6, 5.2, 3.8, (0, 4), (0, 2.2), r"\varepsilon", r"a(\varepsilon)")
        c = ax.curve(np.sqrt, GF)
        d = ax.dot(0, 0, BC, 0.14)
        t = N("the integral gives the zero energy level no weight", (-3.4, -2.6), BC, 22, 6.0)
        a1 = E(r"\sum_\varepsilon\ \to\ \underbrace{\text{ground state}}_{\text{kept separately}}+\int_0^\infty a(\varepsilon)\,d\varepsilon", (3.3, 2.3), 32)
        a2 = E(r"\frac{P}{kT}=-\frac{2\pi(2m)^{3/2}}{h^3}\int_0^\infty\varepsilon^{1/2}\ln(1-ze^{-\beta\varepsilon})d\varepsilon-\frac{\ln(1-z)}{V}", (3.4, 1.0), 28, EC)
        a3 = E(r"\frac{N}{V}=\frac{2\pi(2m)^{3/2}}{h^3}\int_0^\infty\frac{\varepsilon^{1/2}\,d\varepsilon}{z^{-1}e^{\beta\varepsilon}-1}+\frac1V\frac{z}{1-z}", (3.4, -0.3), 28, EC)
        a4 = E(r"N_0=\frac{z}{1-z}\quad\Leftrightarrow\quad z=\frac{N_0}{N_0+1}", (3.4, -1.7), 34, GLD)
        a5 = E(r"-\frac{\ln(1-z)}{V}=\frac{\ln(N_0+1)}{V}\to0", (3.4, -3.0), 32, GREY_B)
        self.nar("Replacing the sum over levels by an integral over energy is almost right. But the density of states vanishes at zero energy. So the integral gives no weight at all to the ground level. Every other level can hold few particles, but the ground level can hold a huge number of bosons. So we take it out of the sum first, and integrate over the rest. The pressure then has an integral plus a small ground state term. The number density has an integral plus the ground state occupation over V. That occupation is z over one minus z. It is large only when z is extremely close to one. In the pressure, the ground state term is only logarithmic in the particle number. It is negligible for every value of z. In the number equation it cannot be dropped.",
                 [FadeIn(h), Create(ax.g), Create(c)],
                 still(),
                 [FadeIn(d), FadeIn(t)],
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 still(),
                 hl(a3, GLD))

    def sc04_functions(self):
        h = sec("The Bose functions")
        a1 = E(r"g_\nu(z)=\frac{1}{\Gamma(\nu)}\int_0^\infty\frac{x^{\nu-1}dx}{z^{-1}e^x-1}=\sum_{l=1}^\infty\frac{z^l}{l^\nu}", (-3.4, 2.4), 32, GLD)
        a2 = E(r"z\frac{d}{dz}g_\nu(z)=g_{\nu-1}(z)", (-3.4, 1.2), 36)
        a3 = E(r"g_{3/2}(1)=\zeta(\tfrac32)\approx2.612,\quad g_{5/2}(1)\approx1.341", (-3.4, 0.1), 32, GF)
        a4 = E(r"g_{1/2}(1)=\infty", (-3.4, -0.9), 34, BC)
        ax = Ax(1.2, -1.8, 5.0, 4.4, (0, 1), (0, 3.2), "z", r"g_\nu", xt=(0.5, 1), yt=(1, 2, 3))
        c1 = ax.curve(lambda z: float(np.interp(z, ZS, G12)), BC, 0, 0.855)
        c3 = ax.curve(lambda z: float(np.interp(z, ZS, G32)), GF)
        c5 = ax.curve(lambda z: float(np.interp(z, ZS, G52)), EC)
        l1 = N("1/2", (4.7, 1.9), BC, 24)
        l3 = N("3/2", (6.5, 1.8), GF, 24)
        l5 = N("5/2", (6.5, 0.1), EC, 24)
        a5 = E(r"\alpha=-\ln z\to0:\quad g_{1/2}\simeq\sqrt{\pi/\alpha},\quad g_{3/2}\simeq\zeta(\tfrac32)-2\sqrt{\pi\alpha}", (0, -3.0), 34, GREY_B, 12)
        self.nar("Both integrals belong to one family, called the Bose functions g nu of z. Expanding the integrand in powers of z gives a simple series, z to the l over l to the nu. Differentiating the series term by term lowers the index by one. That little rule will do a lot of work for us. At z equal to one the series becomes the Riemann zeta function. The function of index three halves reaches about two point six one two, and index five halves about one point three four one. The index one half function has no finite limit and diverges. Here are the three curves, computed from the series. Near z equal to one it helps to write z as e to the minus alpha. Then the half function grows as one over the square root of alpha. The three halves function approaches its limit with a square root correction.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 [Create(ax.g), Create(c1), Create(c3), Create(c5), FadeIn(l1), FadeIn(l3), FadeIn(l5)],
                 FadeIn(a5[0]),
                 still(),
                 still())

    def sc05_basic(self):
        h = sec("The basic equations of the Bose gas")
        a1 = E(r"\frac{P}{kT}=\frac{1}{\lambda^3}\,g_{5/2}(z)", (0, 2.5), 44, GLD)
        a2 = E(r"\frac{N-N_0}{V}=\frac{1}{\lambda^3}\,g_{3/2}(z)", (0, 1.1), 44, GF)
        a3 = E(r"\lambda=\frac{h}{\sqrt{2\pi mkT}}", (0, -0.2), 36, GREY_B)
        a4 = E(r"U=kT^2\Big(\frac{\partial\ln\mathcal Q}{\partial T}\Big)_{z,V}=\frac32\,\frac{kTV}{\lambda^3}g_{5/2}(z)", (0, -1.5), 36, w=12)
        a5 = E(r"\Rightarrow\quad P=\frac23\,\frac{U}{V}\qquad\text{at every temperature}", (0, -2.8), 40, EC, 12)
        self.nar("Substituting x for beta epsilon, both integrals become Bose functions. The pressure over k T is g five halves of z over lambda cubed, after one integration by parts. The density of particles in excited states is g three halves of z over lambda cubed. Here lambda is again the thermal wavelength. For the energy, differentiate the logarithm of the grand partition function with respect to temperature, holding z fixed. Lambda is the only thing that depends on temperature, and its cube falls as T to the minus three halves. So the energy is three halves P V. This holds at every temperature, exactly as for the classical ideal gas. To find the equation of state we must eliminate z between the first two equations.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 hl(a5, EC),
                 still())

    def sc06_virial(self):
        h = sec("High temperature: small quantum corrections")
        a1 = E(r"z\ll1:\quad n\lambda^3=z+\frac{z^2}{2^{3/2}}+\dots,\qquad\frac{P\lambda^3}{kT}=z+\frac{z^2}{2^{5/2}}+\dots", (0, 2.6), 32, w=12)
        a2 = E(r"z=n\lambda^3-\frac{(n\lambda^3)^2}{2^{3/2}}+\dots", (0, 1.6), 34)
        a3 = E(r"\frac{PV}{NkT}=1-\frac{1}{4\sqrt2}\,\frac{\lambda^3}{v}-\dots,\qquad v=\frac VN", (0, 0.4), 40, GLD, 12)
        a4 = E(r"\frac{C_V}{Nk}=\frac32\Big[1+0.0884\,\frac{\lambda^3}{v}+\dots\Big]", (-3.3, -1.3), 34, GF)
        t = N("the specific heat lies ABOVE the classical value and must still fall to zero at T = 0, so it has a maximum", (-3.3, -2.7), GREY_B, 22, 6.2)
        ax = Ax(1.3, -3.2, 4.8, 2.4, (0, 3), (0, 2.2), r"T/T_c", r"C_V/Nk", xt=(1, 2, 3), yt=(1, 2))
        cl = DashedLine(ax.pt(0, 1.5), ax.pt(3, 1.5), color=GREY_B)
        c = ax.curve(cv, GF, 1.7, 3)
        q = E("?", (2.5, -2.2), 48, BC)
        self.nar("First consider a hot, dilute gas, where z is small. Then each Bose function is well represented by its first two terms. Invert the density series to get z in terms of n lambda cubed. Substitute it into the pressure series. The result is a virial expansion, and its first correction is negative. A Bose gas presses a little less than a classical gas, as the statistical attraction suggested. The same expansion gives the specific heat, a little above the classical three halves k per particle. As the gas cools, it therefore rises. But at absolute zero every specific heat must vanish. So somewhere in between it has to turn around. The question is how, and the answer is a surprise.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 [FadeIn(a3)],
                 still(),
                 hl(a3),
                 [FadeIn(a4), Create(ax.g), Create(cl)],
                 Create(c),
                 FadeIn(t),
                 still(),
                 FadeIn(q))

    def sc07_saturation(self):
        h = sec("The excited states can only hold so many")
        a1 = E(r"N_e=\frac{V}{\lambda^3}\,g_{3/2}(z)\ \le\ \frac{V}{\lambda^3}\,\zeta(\tfrac32)", (-3.3, 2.4), 36, GLD)
        a2 = E(r"N_0=N-N_e", (-3.3, 1.0), 38, GF)
        jar = VMobject(color=GREY_B, stroke_width=4).set_points_as_corners([P2(1.6, 2.4), P2(1.6, -1.6), P2(4.4, -1.6), P2(4.4, 2.4)])
        cap = DashedLine(P2(1.6, 0.8), P2(4.4, 0.8), color=GLD)
        lc = N("capacity of excited states", (5.6, 0.8), GLD, 21, 2.2)
        fill1 = Rectangle(width=2.7, height=1.4, stroke_width=0).set_fill(EC, 0.6).move_to(P2(3.0, -0.9))
        fill2 = Rectangle(width=2.7, height=2.35, stroke_width=0).set_fill(EC, 0.6).move_to(P2(3.0, -0.42))
        sink = Rectangle(width=2.8, height=0.9, color=GF, stroke_width=4).move_to(P2(3.0, -2.4))
        ls = N("ground state", (5.6, -2.4), GF, 21, 2.2)
        cond = Rectangle(width=2.7, height=0.8, stroke_width=0).set_fill(GF, 0.8).move_to(P2(3.0, -2.4))
        a3 = E(r"\text{condensation when}\quad\frac{N}{V}\,\lambda^3>\zeta(\tfrac32)\approx2.612", (-3.3, -0.6), 34, BC)
        t = N("Lower T: lambda grows, the capacity shrinks", (-3.3, -2.0), GREY_B, 23, 6.0)
        self.nar("Look closely at the equation for the excited states. The function g three halves can never exceed about two point six one two. So at a given temperature and volume, the excited states can hold only a limited number of particles. Think of them as a jar with a fixed capacity, and of the ground state as an overflow tank. While the total number is below the capacity, everything sits in the jar. The fugacity is then fixed by the number equation, with N zero negligible. Now add particles, or cool the gas so that the jar shrinks. Once the particle number passes the capacity, the jar is full. All the extra particles go into the ground state, which has no limit. Then z stays pinned just below one. This happens when n lambda cubed exceeds two point six one two.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 hl(a1),
                 [Create(jar), Create(cap), FadeIn(lc), Create(sink), FadeIn(ls)],
                 FadeIn(fill1),
                 still(),
                 [ReplacementTransform(fill1, fill2), FadeIn(t)],
                 still(),
                 [FadeIn(cond), FadeIn(a2)],
                 still(),
                 FadeIn(a3))

    def sc08_tc(self):
        h = sec("The critical temperature")
        a1 = E(r"N=\frac{V}{\lambda^3(T_c)}\,\zeta(\tfrac32)\quad\Rightarrow\quad T_c=\frac{h^2}{2\pi mk}\Big[\frac{N}{V\,\zeta(3/2)}\Big]^{2/3}", (0, 2.6), 36, GLD, 12)
        a2 = E(r"\frac{N_e}{N}=\Big(\frac{T}{T_c}\Big)^{3/2},\qquad\frac{N_0}{N}=1-\Big(\frac{T}{T_c}\Big)^{3/2}", (0, 1.4), 36, w=12)
        ax = Ax(-6.0, -3.0, 5.6, 3.4, (0, 1.6), (0, 1.1), r"T/T_c", "", xt=(0.5, 1, 1.5), yt=(1,))
        c0 = ax.curve(lambda t: max(1 - t ** 1.5, 0), GF, n=400)
        ce = ax.curve(lambda t: min(t ** 1.5, 1), EC, n=400)
        l0 = N("N0/N: condensate", (-4.8, -3.55), GF, 21)
        le = N("Ne/N: excited", (-2.0, -3.55), EC, 21)
        a3 = E(r"T\to T_c^-:\quad\frac{N_0}{N}\simeq\frac32\,\frac{T_c-T}{T_c}", (3.4, 0.0), 34, GF)
        a4 = N("example: helium-4 atoms at liquid density (27.6 cm3 per mole)", (3.4, -1.1), WHITE, 23, 6.0)
        a5 = E(r"T_c\approx3.13\ \text{K}", (3.4, -2.1), 44, BC)
        a6 = N("condensation is in momentum space, not a droplet in real space", (3.6, -3.2), GREY_B, 21, 5.6)
        self.nar("Set the particle number equal to the capacity, and solve for the temperature. This gives the critical temperature. It rises with density and falls with particle mass. Below it, the number in excited states is just the capacity, so it falls as T to the three halves. The rest is the condensate. Its fraction grows from zero at the transition to one at absolute zero. Just below the transition it grows linearly. Above the transition the ground state holds only a negligible fraction. Take helium four atoms at the density of the liquid. The formula gives a critical temperature of about three point one three kelvin. Notice that this condensation is not a droplet forming somewhere in space. The particles gather in one state of zero momentum, spread over the whole box.",
                 [FadeIn(h), FadeIn(a1[0])],
                 hl(a1),
                 still(),
                 [FadeIn(a2), Create(ax.g), Create(ce), FadeIn(le)],
                 [Create(c0), FadeIn(l0)],
                 still(),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(a6),
                 still())

    def sc09_fugacity(self):
        h = sec("The fugacity as a function of temperature")
        a1 = E(r"T>T_c:\quad g_{3/2}(z)=\zeta(\tfrac32)\Big(\frac{T_c}{T}\Big)^{3/2}", (-3.3, 2.3), 34)
        a2 = E(r"T<T_c:\quad z=1-\frac{1}{N_0+1}\simeq1", (-3.3, 1.0), 34, GF)
        ax = Ax(1.1, -1.8, 5.2, 3.8, (0, 3), (0, 1.15), r"T/T_c", "z", xt=(1, 2, 3), yt=(0.5, 1))
        c = ax.curve(zof, GLD, n=300)
        pts = VGroup(*[ax.dot(t, zof(t), EC, 0.08) for t in (1.5, 2, 3)])
        vals = E(r"z\approx0.85,\ 0.66,\ 0.42\ \text{ at }T/T_c=1.5,\,2,\,3", (-3.3, -0.4), 32, EC)
        a3 = E(r"T\gg T_c:\quad z\simeq n\lambda^3", (-3.3, -1.7), 34, GREY_B)
        t = N("computed by solving the number equation numerically", (3.7, -2.8), GREY_B, 20)
        self.nar("Above the transition the fugacity is fixed by the number equation, with the ground state ignored. We can rewrite it using the critical temperature. The right side falls as temperature rises, so z falls too. This equation has no closed form solution, but a computer solves it in an instant. At one and a half times the critical temperature, z is about zero point eight five. At twice it is two thirds, and at three times about zero point four two. Below the transition z is stuck at one, up to a correction of order one over N. Far above, z is just n lambda cubed, the classical result. The curve has a kink at the critical point, the first sign of a phase transition.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 [Create(ax.g), still()],
                 [Create(c), FadeIn(t)],
                 [FadeIn(pts[0]), FadeIn(vals)],
                 [FadeIn(pts[1]), FadeIn(pts[2])],
                 FadeIn(a2),
                 FadeIn(a3),
                 ApplyMethod(c.set_color, BC))

    def sc09b_rb(self):
        h = sec("Worked example: a dilute rubidium gas in a box")
        g = VGroup()
        rows = [(r"n=2.5\times10^{18}\ \mathrm{m^{-3}},\ \ m=87\,u", "illustrative density", WHITE),
                (r"T_c=\frac{h^2}{2\pi mk}\Big(\frac{n}{2.612}\Big)^{2/3}\approx34\ \mathrm{nK}", "critical temperature", GLD),
                (r"T=T_c/2:\ \ N_0/N=1-2^{-3/2}\approx0.65", "two thirds condensed", GF),
                (r"P\approx P(T_c)\,2^{-5/2}\approx0.18\,P(T_c)", "pressure halfway down", EC),
                (r"S/S(T_c)=(1/2)^{3/2}\approx0.35", "entropy halfway down", PHI)]
        for i, (a, b, c) in enumerate(rows):
            y = 2.3 - 1.15 * i
            g.add(VGroup(E(a, (-2.2, y), 36, c, 7.6), N(b, (4.6, y), GREY_B, 23, 4.0)))
        self.nar("Let us put numbers into these results with a thin gas of rubidium atoms in a box. Take an illustrative density of two and a half times ten to the eighteen atoms per cubic metre. That is about ten million times thinner than air. The formula gives a critical temperature of only about thirty four billionths of a kelvin. Now cool to half that temperature. The excited fraction is one half to the power three halves, so about two thirds of the atoms are condensed. The pressure depends only on temperature here, so it has dropped to under a fifth of its value at the transition. The entropy follows the number of excited atoms, so it has dropped to about a third.",
                 [FadeIn(h), still()],
                 FadeIn(g[0]),
                 still(),
                 FadeIn(g[1]),
                 still(),
                 FadeIn(g[2]),
                 FadeIn(g[3]),
                 FadeIn(g[4]))

    def sc10_pressure(self):
        h = sec("Pressure: the PT diagram and isotherms")
        a1 = E(r"T<T_c:\quad P=\frac{kT}{\lambda^3}\,\zeta(\tfrac52)\ \propto T^{5/2}", (-3.3, 2.6), 34, GLD)
        a2 = E(r"P(T_c)=\frac{\zeta(5/2)}{\zeta(3/2)}\,\frac{NkT_c}{V}\approx0.513\,\frac{NkT_c}{V}", (-3.3, 1.45), 32)
        ax = Ax(-6.0, -3.0, 5.0, 3.2, (0, 2), (0, 2.2), r"T/T_c", r"PV/NkT_c", xt=(1, 2), yt=(1, 2))
        line = ax.curve(lambda t: 0.513512 * t ** 2.5, GLD, 0, 1.7)
        real = ax.curve(lambda t: 0.513512 * t ** 2.5 if t <= 1 else t * float(np.interp(zof(t), ZS, G52)) / float(np.interp(zof(t), ZS, G32)), GF, 0, 2)
        cla = DashedLine(ax.pt(0, 0), ax.pt(2, 2), color=GREY_B)
        lc = N("classical", (-1.5, 0.3), GREY_B, 20)
        ax2 = Ax(1.2, -3.0, 5.0, 3.2, (0, 3), (0, 3), r"v/v_c", "P", xt=(1, 2, 3))

        def iso(v, T):
            zc = 2.612375 / v / T ** 1.5
            z = 1.0 if zc >= 2.612375 else float(np.interp(zc, G32, ZS))
            return T ** 2.5 * float(np.interp(z, ZS, G52))
        i1 = ax2.curve(lambda v: iso(v, 1.0), GF, 0.05, 3)
        i2 = ax2.curve(lambda v: iso(v, 1.3), BC, 0.05, 3)
        tl = ax2.curve(lambda v: min(1.341487 * v ** (-5 / 3), 3), GLD, 0.62, 3)
        a3 = E(r"v<v_c=\lambda^3/\zeta(3/2):\quad P\ \text{independent of }v", (3.4, 2.6), 32, GF)
        a4 = E(r"\text{transition line: }\ P\,v_c^{5/3}=\text{const}", (3.4, 1.45), 32, GLD)
        self.nar("Now the pressure. Below the transition z equals one, so the pressure depends only on temperature, as T to the five halves. Condensed particles have no momentum, so they push on nothing. At the transition the pressure is only about half that of a classical gas at the same density and temperature. In the pressure temperature diagram, the gas follows this curve up to the critical point. Then it leaves it, and slowly approaches the classical straight line. The region above the curve cannot be reached at all. Now compress at fixed temperature. Once the volume per particle drops below a critical value, the pressure stops rising. Squeezing further only moves particles into the condensate, so the isotherm is flat, and the compressibility is infinite. The points where the isotherms turn flat lie on one line, with P times v to the five thirds constant.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 [Create(ax.g), Create(line), Create(real)],
                 [Create(cla), FadeIn(lc)],
                 still(),
                 [Create(ax2.g), still()],
                 [Create(i1), Create(i2), FadeIn(a3)],
                 still(),
                 [Create(tl), FadeIn(a4)])

    def sc11_entropy(self):
        h = sec("Entropy and adiabatic changes")
        a1 = E(r"S=\frac{U+PV-\mu N}{T}", (0, 2.6), 36)
        a2 = E(r"T>T_c:\quad\frac{S}{Nk}=\frac52\,\frac{g_{5/2}(z)}{g_{3/2}(z)}-\ln z", (-3.3, 1.3), 34)
        a3 = E(r"T<T_c:\quad\frac{S}{Nk}=\frac52\,\frac{v}{\lambda^3}\,\zeta(\tfrac52)", (3.3, 1.3), 34, GF)
        a4 = E(r"S=N_e\cdot\frac52k\,\frac{\zeta(5/2)}{\zeta(3/2)}\approx1.28\,k\,N_e", (3.3, 0.1), 34, GLD)
        t = N("the condensate carries no entropy: two fluids, one ordered", (3.3, -0.9), GF, 22, 6.0)
        a5 = E(r"\text{adiabat: }S,N\ \text{fixed}\ \Rightarrow\ z\ \text{fixed}", (-3.3, 0.0), 34, BC)
        a6 = E(r"vT^{3/2}=\text{const},\quad\frac{P}{T^{5/2}}=\text{const},\quad Pv^{5/3}=\text{const}", (0, -2.1), 36, w=12)
        a7 = N("the same laws as a classical monatomic gas, but here 5/3 is not the ratio of specific heats", (0, -3.2), GREY_B, 22, 12)
        self.nar("The entropy follows from thermodynamics, using the energy, the pressure and the chemical potential. Above the transition it depends only on the fugacity. Below it, z is one, and the entropy per particle falls to zero with temperature. Written differently, it is the number of excited particles times about one point two eight k. So the condensed particles carry no entropy at all. The gas behaves like a mixture of a normal part, and a perfectly ordered part. Now expand or compress the gas reversibly without heat exchange. Entropy and particle number stay fixed, so z stays fixed. Then v T to the three halves is constant, and so are the other two combinations. These look exactly like the laws of a classical monatomic gas. The difference is that for bosons the exponent five thirds is not C P over C V.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(t),
                 still(),
                 still(),
                 FadeIn(a5),
                 FadeIn(a6),
                 still(),
                 FadeIn(a7))

    def sc12_cv(self):
        h = sec("The specific heat")
        a1 = E(r"\frac{U}{N}=\frac32kT\,\frac{g_{5/2}(z)}{g_{3/2}(z)}\qquad(T>T_c)", (-3.4, 2.5), 34)
        a2 = E(r"g_{3/2}(z)\propto T^{-3/2}\ \Rightarrow\ \frac1z\Big(\frac{\partial z}{\partial T}\Big)_{v}=-\frac{3}{2T}\,\frac{g_{3/2}}{g_{1/2}}", (-3.4, 1.25), 32, GREY_B)
        a3 = E(r"\frac{C_V}{Nk}=\frac{15}{4}\,\frac{g_{5/2}}{g_{3/2}}-\frac94\,\frac{g_{3/2}}{g_{1/2}}", (-3.4, -0.05), 38, GLD)
        a4 = E(r"T<T_c:\quad\frac{C_V}{Nk}=\frac{15}{4}\,\frac{v}{\lambda^3}\zeta(\tfrac52)\ \propto T^{3/2}", (-3.4, -1.45), 34, GF)
        a5 = E(r"C_V(T_c)\approx1.93\,Nk\ >\ \tfrac32Nk", (-3.4, -2.8), 36, BC)
        ax = Ax(1.1, -2.6, 5.2, 4.6, (0, 3), (0, 2.2), r"T/T_c", r"C_V/Nk", xt=(1, 2, 3), yt=(1, 2))
        low = ax.curve(cv, GF, 0, 1)
        high = ax.curve(cv, GLD, 1.0001, 3)
        cl = DashedLine(ax.pt(0, 1.5), ax.pt(3, 1.5), color=GREY_B)
        d = ax.dot(1, 1.9257, BC, 0.1)
        self.nar("Now the specific heat. Above the transition the energy per particle involves the ratio of two Bose functions. To differentiate it at constant volume, we need how z changes with temperature. The number equation says that g three halves falls as T to the minus three halves. The lowering rule turns that into an expression for the change of z. Putting the pieces together gives this formula. Its second term contains g one half in the denominator. Below the transition only the excited particles carry energy, and C V grows as T to the three halves. At the critical temperature the second term of the upper formula vanishes, because g one half diverges. So both sides give the same value, about one point nine three k per particle. That is well above the classical value. The curve rises, peaks in a sharp cusp, and then relaxes towards three halves.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 still(),
                 FadeIn(a2[0]),
                 hl(a2, GREY_B),
                 FadeIn(a3),
                 still(),
                 [FadeIn(a4), Create(ax.g), Create(cl), Create(low)],
                 still(),
                 [FadeIn(a5), FadeIn(d)],
                 still(),
                 Create(high))

    def sc13_cusp(self):
        h = sec("A kink at the transition")
        ax = Ax(-6.0, -2.3, 5.4, 4.4, (0.6, 1.5), (1.0, 2.1), r"T/T_c", r"C_V/Nk", xt=(1,), yt=(1.5,))
        low = ax.curve(cv, GF, 0.66, 1)
        high = ax.curve(cv, GLD, 1.0001, 1.5)
        s1 = Line(ax.pt(0.82, 1.9257 - 2.8885 * 0.18), ax.pt(1.04, 1.9257 + 2.8885 * 0.04), color=BC, stroke_width=3)
        s2 = Line(ax.pt(0.96, 1.9257 + 0.777 * 0.04), ax.pt(1.2, 1.9257 - 0.777 * 0.2), color=EC, stroke_width=3)
        a1 = E(r"C_V\ \text{continuous},\qquad\frac{\partial C_V}{\partial T}\ \text{jumps}", (3.4, 2.3), 34, GLD)
        a2 = E(r"\text{slope below: }\ \frac32\cdot1.926\approx+2.89\,\frac{Nk}{T_c}", (3.4, 0.9), 32, BC)
        a3 = E(r"\text{slope above: }\ \approx-0.78\,\frac{Nk}{T_c}", (3.4, -0.3), 32, EC)
        a4 = E(r"\text{jump}=\frac{27\,\zeta(3/2)^2}{16\pi}\,\frac{Nk}{T_c}\approx3.67\,\frac{Nk}{T_c}", (3.4, -1.8), 34, GF)
        self.nar("Zoom in on the peak. The specific heat itself is continuous, but its slope is not. Below the transition it climbs with a slope of about two point eight nine, in units of N k over T c. Just above, it falls with a slope of about minus zero point seven eight. The difference between them is three point six seven, a pure number that involves the zeta function and pi. A sharp break like this appears only in the limit of an infinitely large system. That is what we mean by a phase transition.",
                 [FadeIn(h), Create(ax.g), Create(low), Create(high)],
                 FadeIn(a1),
                 [Create(s1), FadeIn(a2)],
                 [Create(s2), FadeIn(a3)],
                 FadeIn(a4),
                 still(),
                 still())

    def sc14_response(self):
        h = sec("Other responses: compressibility and specific heats")
        a1 = E(r"\kappa_T=\frac1n\Big(\frac{\partial n}{\partial P}\Big)_T,\qquad\kappa_S=\frac1n\Big(\frac{\partial n}{\partial P}\Big)_S,\qquad\frac{C_P}{C_V}=\frac{\kappa_T}{\kappa_S}", (0, 2.5), 34, w=12)
        a2 = E(r"\text{fixed }T:\ \text{vary }z\ \text{in }\ n=\frac{g_{3/2}(z)}{\lambda^3},\ \ P=\frac{kT}{\lambda^3}g_{5/2}(z)", (0, 1.2), 32, GF, 12)
        a3 = E(r"z\frac{\partial n}{\partial z}=\frac{g_{1/2}(z)}{\lambda^3}", (-3.3, 0.0), 36)
        a4 = E(r"z\frac{\partial P}{\partial z}=\frac{kT}{\lambda^3}g_{3/2}(z)", (3.3, 0.0), 36)
        a5 = E(r"\text{fixed }S/N:\ z\ \text{is fixed, so only }T\ \text{varies, and }\ P\propto n^{5/3}", (0, -1.3), 32, EC, 12)
        a6 = E(r"\text{at constant }P\ \text{or }v\ \text{the same trick gives }\Big(\frac{\partial z}{\partial T}\Big)_P\ \text{or }\Big(\frac{\partial z}{\partial T}\Big)_v", (0, -2.3), 30, GREY_B, 12)
        a7 = N("near Tc the isothermal compressibility and the specific heat at constant pressure diverge", (0, -3.15), BC, 21, 13)
        self.nar("The same two functions give all the other response functions. The isothermal compressibility is taken at fixed temperature, and the adiabatic one at fixed entropy. Their ratio equals the ratio of the two specific heats, by general thermodynamics. At fixed temperature, both density and pressure depend on z alone. So vary z in each, and divide. The lowering rule gives the two derivatives at once. At fixed entropy per particle, z cannot change, and pressure goes as density to the five thirds. For other constraints, demand that the quantity held fixed does not change, and solve for the change of z. The important message is what happens near the transition. The index one half function diverges there. So the isothermal compressibility and C P diverge, while C V stays finite.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 hl(a1),
                 FadeIn(a2),
                 still(),
                 [FadeIn(a3), FadeIn(a4)],
                 FadeIn(a5),
                 FadeIn(a6),
                 still(),
                 FadeIn(a7),
                 still())

    def sc15_dimension(self):
        h = sec("Why dimension matters")
        a1 = E(r"d\ \text{dimensions, }\varepsilon=p^2/2m:\qquad a(\varepsilon)\propto\varepsilon^{d/2-1}", (0, 2.6), 36, w=12)
        a2 = E(r"n_e\,\lambda^d=g_{d/2}(z)", (0, 1.4), 44, GLD)
        ax = Ax(-6.0, -3.0, 5.2, 3.0, (0, 4), (0, 2.2), r"\varepsilon", r"a(\varepsilon)")
        c3 = ax.curve(lambda e: np.sqrt(e), GF)
        c2 = ax.curve(lambda e: 1.0, GLD)
        l3 = N("d = 3", (-0.9, -0.05), GF, 22)
        l2 = N("d = 2", (-0.9, -2.0), GLD, 22)
        b1 = E(r"d=3:\ g_{3/2}(1)\ \text{finite}\Rightarrow\ \text{condensation}", (3.3, -0.4), 32, GF)
        b2 = E(r"d=2:\ g_1(z)=-\ln(1-z)\to\infty", (3.3, -1.5), 32, GLD)
        b3 = N("excited states can absorb any density: no condensate in a uniform, infinite 2D gas at T > 0", (3.3, -2.8), GREY_B, 22, 6.0)
        self.nar("Condensation depends on a finite capacity of the excited states. That depends on how many levels sit near zero energy. In d dimensions the density of states goes as energy to the power d over two minus one. The number equation then involves the Bose function of index d over two. In three dimensions the density of states vanishes at zero energy, the function stays finite, and we get condensation. In two dimensions the density of states is constant. The function is a logarithm that grows without limit as z approaches one. So the excited states can take in any density, and no condensate forms. The lesson is general. Ask whether the integral for the excited particles is finite at zero chemical potential.",
                 [FadeIn(h), still()],
                 still(),
                 FadeIn(a1),
                 FadeIn(a2),
                 [Create(ax.g), Create(c3), FadeIn(l3), FadeIn(b1)],
                 [Create(c2), FadeIn(l2)],
                 FadeIn(b2),
                 FadeIn(b3),
                 still(),
                 hl(a2))

    def sc16_cooling(self):
        h = sec("Condensation in ultracold atomic gases")
        c = P2(-3.6, 0.2)
        cloud = VGroup(*[Dot(c + P2(0.55 * x, 0.55 * y), radius=0.05, color=BC) for x, y in np.random.RandomState(8).randn(140, 2)])
        lasers = VGroup(*[arr(c + 3.0 * u, c + 2.0 * u, RHO, 6) for u in [P2(1, 0), P2(-1, 0), P2(0, 1), P2(0, -1)]])
        small = VGroup(*[Dot(c + P2(0.22 * x, 0.22 * y), radius=0.05, color=EC) for x, y in np.random.RandomState(9).randn(140, 2)])
        trap = ParametricFunction(lambda t: c + P2(t, 0.42 * t * t - 2.6), t_range=[-2.6, 2.6], color=GREY_B)
        t1 = N("1. laser cooling: moving atoms absorb photons that oppose their motion", (3.2, 2.3), RHO, 23, 6.6)
        t2 = N("limit set by the photon recoil: about 1 microkelvin", (3.2, 1.3), GREY_B, 21, 6.6)
        t3 = N("2. magnetic trap", (3.2, 0.4), WHITE, 23, 6.6)
        a1 = E(r"V(\mathbf r)=\tfrac12m\big(\omega_1^2x^2+\omega_2^2y^2+\omega_3^2z^2\big)", (3.2, -0.5), 32)
        t4 = N("3. evaporative cooling: remove the fastest atoms, the rest re-equilibrate colder", (3.2, -1.7), EC, 23, 6.6)
        t5 = N("1995: rubidium (Cornell and Wieman), sodium (Ketterle); nanokelvin temperatures", (3.2, -3.0), GLD, 22, 6.6)
        self.nar("The cleanest realisation of this idea came with dilute atomic vapours. Liquids interact too strongly to be ideal, but a very thin gas is close to it. The first step is laser cooling. Beams from all sides are tuned slightly below an atomic resonance. An atom moving towards a beam sees it Doppler shifted into resonance, and receives kicks that slow it. The recoil from single photons limits this to about a microkelvin. Then the lasers are switched off, and a magnetic field holds the atoms in a bowl shaped potential. It is very nearly a harmonic oscillator. Finally the hottest atoms are allowed to escape over the rim. Collisions re equilibrate the remainder at a lower temperature, like blowing on coffee. In nineteen ninety five this produced the first condensates, at temperatures of billionths of a kelvin.",
                 [FadeIn(h), FadeIn(cloud)],
                 still(),
                 [FadeIn(t1), FadeIn(lasers)],
                 still(),
                 still(),
                 FadeIn(t2),
                 [FadeOut(lasers), Create(trap), FadeIn(t3)],
                 FadeIn(a1),
                 [FadeIn(t4)],
                 cont(ReplacementTransform(cloud, small), 3.0),
                 FadeIn(t5))

    def sc17_trap(self):
        h = sec("The Bose gas in a harmonic trap")
        a1 = E(r"\varepsilon=\hbar(\omega_1l_1+\omega_2l_2+\omega_3l_3)+\varepsilon_0,\qquad a(\varepsilon)=\frac{\varepsilon^2}{2(\hbar\omega_0)^3}", (0, 2.6), 34, w=12)
        a2 = E(r"\omega_0=(\omega_1\omega_2\omega_3)^{1/3},\qquad N_e=\Big(\frac{kT}{\hbar\omega_0}\Big)^3g_3(z)", (0, 1.4), 36, w=12)
        a3 = E(r"kT_c=\hbar\omega_0\Big[\frac{N}{\zeta(3)}\Big]^{1/3}", (-3.4, 0.0), 38, GLD)
        a4 = E(r"\frac{N_0}{N}=1-\Big(\frac{T}{T_c}\Big)^3", (-3.4, -1.3), 38, GF)
        a5 = N("example: N = 20 000 atoms, trap frequency 100 Hz gives a critical temperature of about 120 nK", (-3.4, -2.7), GREY_B, 22, 6.2)
        ax = Ax(1.1, -3.0, 5.0, 3.0, (0, 1.6), (0, 1.1), r"T/T_c", r"N_0/N", xt=(0.5, 1, 1.5), yt=(1,))
        c1 = ax.curve(lambda t: max(1 - t ** 3, 0), GF, n=400)
        c2 = ax.curve(lambda t: max(1 - t ** 1.5, 0), GREY_B, n=400, sw=2)
        l1 = N("trap", (5.0, -0.8), GF, 21)
        l2 = N("box", (2.4, -2.3), GREY_B, 21)
        self.nar("Now redo the counting for particles in a three dimensional harmonic trap. The energy levels are sums of three oscillator ladders. When the thermal energy is much larger than the level spacing, we can count levels smoothly. The density of states then grows as energy squared, not as its square root. So the number of excited atoms involves the Bose function of index three, and grows as T cubed. The volume no longer appears, since the trap sets the size of the cloud. Setting z equal to one gives the critical temperature, which grows as the cube root of the atom number. The condensate fraction is one minus the cube of T over T c. It rises faster below the transition than in a box. For twenty thousand atoms in a hundred hertz trap, the critical temperature is about a hundred and twenty nanokelvin.",
                 [FadeIn(h), still()],
                 FadeIn(a1[0]),
                 still(),
                 hl(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 [FadeIn(a4), Create(ax.g), Create(c1), FadeIn(l1)],
                 [Create(c2), FadeIn(l2)],
                 FadeIn(a5))

    def sc18_trapthermo(self):
        h = sec("Heat capacity and pictures of a condensate")
        a1 = E(r"\frac{U}{NkT_c}=3\,\frac{g_4(z)}{\zeta(3)}\Big(\frac{T}{T_c}\Big)^4", (-3.4, 2.4), 36)
        a2 = E(r"\frac{C_N}{Nk}\ \text{just below }T_c\approx10.8,\quad\text{just above}\approx4.23", (-3.4, 1.2), 32, GLD)
        t = N("in the trap the specific heat itself JUMPS, unlike the box", (-3.4, 0.4), GREY_B, 21, 6.4)
        ax = Ax(-6.0, -3.2, 5.0, 2.6, (0, 1.6), (0, 12), r"T/T_c", r"C/Nk", xt=(1,), yt=(3, 10))
        low = ax.curve(lambda x: 10.805 * x ** 3, GF, 0, 1)
        jump = DashedLine(ax.pt(1, 10.805), ax.pt(1, 4.228), color=BC)
        high = ax.curve(lambda x: 3 + 1.228 / x ** 3, GLD, 1, 1.6)
        c = P2(3.6, 0.2)
        therm = VGroup(*[Dot(c + P2(1.0 * x, 1.0 * y), radius=0.035, color=BC) for x, y in np.random.RandomState(4).randn(420, 2) if abs(x) < 2.3 and abs(y) < 2.0])
        peak = VGroup(*[Dot(c + P2(0.14 * x, 0.42 * y), radius=0.035, color=EC) for x, y in np.random.RandomState(6).randn(420, 2)])
        u1 = N("released cloud: thermal atoms spread equally in all directions", (3.6, -2.4), BC, 21, 6.0)
        u2 = N("condensate keeps the anisotropic shape of the ground state (schematic)", (3.6, -3.3), EC, 21, 6.0)
        self.nar("The energy of the trapped gas now involves the function of index four. Differentiating it gives a heat capacity with a real jump at the transition. It is about ten point eight just below, and about four point two just above. Far above it tends to three, the classical value for a three dimensional oscillator. A real trap holds a finite number of atoms, so the jump is slightly rounded. How do you see a condensate? Switch off the trap and let the cloud expand, then photograph it. The thermal atoms fly apart with random velocities, equally in all directions. The condensed atoms were all in the ground state of the trap. Their momentum spread is widest in the tightest direction, so they form an elongated central peak. That sharp anisotropic peak was the signature of condensation.",
                 [FadeIn(h), FadeIn(a1)],
                 [Create(ax.g), Create(low), Create(high), Create(jump)],
                 FadeIn(a2),
                 still(),
                 FadeIn(t),
                 still(),
                 still(),
                 [FadeIn(therm), FadeIn(u1)],
                 still(),
                 [FadeIn(peak), FadeIn(u2)],
                 still())

    def sc18b_order(self):
        h = sec("What is special about a condensate?")
        a = Ax(-6.0, -1.6, 5.2, 3.6, (-3, 3), (0, 1.2), r"p", r"\text{atoms}")
        th = a.curve(lambda p: 0.3 * np.exp(-p * p / 3), BC)
        co = a.curve(lambda p: 0.3 * np.exp(-p * p / 3) + 0.8 * np.exp(-p * p / 0.03), EC, n=600)
        t = N("momentum distribution (schematic)", (-3.4, -2.4), GREY_B, 21)
        b = []
        for i, (s_, c) in enumerate([("one quantum state shared by a macroscopic number of atoms", GF),
                                     ("a single wave function for all of them: matter waves that can interfere", EC),
                                     ("chemical potential stuck at the ground level energy", GLD),
                                     ("adding atoms at fixed T only feeds the condensate", RHO)]):
            b.append(N(s_, (3.3, 2.2 - 1.35 * i), c, 23, 6.4))
        self.nar("It is worth pausing on what has happened. In an ordinary gas the atoms are spread over an enormous number of states. The momentum distribution is then a smooth, broad hump. Below the transition a narrow spike appears on top of it. A macroscopic number of atoms now share one quantum state. They are described by one common wave function, so two condensates released together make interference fringes. The chemical potential is stuck at the ground level energy. Add more atoms at the same temperature, and every one of them joins the condensate.",
                 [FadeIn(h), still()],
                 [Create(a.g), FadeIn(t)],
                 Create(th),
                 ReplacementTransform(th, co),
                 FadeIn(b[0]),
                 FadeIn(b[1]),
                 FadeIn(b[2]),
                 FadeIn(b[3]))

    def sc19_helium(self):
        h = sec("Liquid helium-4")
        ax = Ax(-6.0, -2.4, 5.4, 4.4, (0, 3), (0, 6), r"T\,(\mathrm{K})", r"C", xt=(1, 2, 3))
        pk = ax.curve(lambda T: min(0.35 * T ** 3 if T < 1.2 else 0.6 - 1.15 * np.log(max(2.17 - T, 0.012) / 0.97), 5.8) if T < 2.17 else min(2.0 - 0.75 * np.log(max(T - 2.17, 0.012)), 5.0), GF, 0.05, 3, 600)
        t0 = N("schematic of the lambda shaped curve", (-3.3, -3.1), GREY_B, 20)
        a1 = E(r"T_\lambda\approx2.19\ \text{K (measured)}", (3.4, 2.3), 36, GF)
        a2 = E(r"T_c\approx3.13\ \text{K (ideal gas, same density)}", (3.4, 1.2), 34, BC)
        a3 = N("London (1938): the transition is a form of Bose-Einstein condensation", (3.4, 0.1), WHITE, 23, 6.2)
        a4 = N("two fluid picture: superfluid part (no entropy) and normal part", (3.4, -1.2), EC, 23, 6.2)
        a5 = N("but helium atoms interact strongly, so the ideal gas gets the numbers and the curve shape only roughly", (3.4, -2.7), GREY_B, 22, 6.2)
        self.nar("Long before the atomic experiments, there was a hint in liquid helium four. Near two point one nine kelvin its specific heat shows a sharp peak, shaped like the Greek letter lambda. Below that point the liquid flows without viscosity. London noticed that an ideal Bose gas at the same density condenses at about three point one three kelvin. That is remarkably close for such a crude model. It suggests a two fluid picture. A superfluid part, linked to the condensate, carries no entropy, and a normal part carries all of it. But helium atoms interact strongly. So the ideal gas does not reproduce the shape of the peak or the fraction in the superfluid. It captures the idea, not the details.",
                 [FadeIn(h)],
                 [Create(ax.g), Create(pk), FadeIn(t0), FadeIn(a1)],
                 still(),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 still(),
                 still())

    def sc20_cavity(self):
        h = sec("Blackbody radiation")
        cav = Rectangle(width=4.6, height=3.4, color=GLD, stroke_width=10).move_to(P2(-3.8, 0.6))
        waves = VGroup()
        for k, c, y in [(1, BC, 1.6), (2, GF, 0.6), (5, EC, -0.4)]:
            waves.add(ParametricFunction(lambda t, k=k, y=y: P2(-6.1 + 4.6 * t, y + 0.38 * np.sin(k * np.pi * t)), t_range=[0, 1, 0.01], color=c))
        w = N("standing waves in a hot cavity", (-3.8, -1.6), GREY_B, 21)
        a1 = E(r"\omega=ck,\qquad\text{two polarisations}", (3.2, 2.5), 34)
        a2 = E(r"g(\omega)\,d\omega=2\cdot\frac{V}{(2\pi)^3}4\pi k^2dk=\frac{V\omega^2}{\pi^2c^3}\,d\omega", (3.2, 1.3), 32, GLD)
        a3 = E(r"\text{each mode: oscillator, }E=n\hbar\omega", (3.2, 0.0), 32)
        a4 = E(r"\langle E\rangle=\frac{\hbar\omega}{e^{\hbar\omega/kT}-1}", (3.2, -1.1), 36, GF)
        a5 = E(r"\text{or: photons, }N\ \text{not fixed}\Rightarrow\mu=0,\ \ \langle n\rangle=\frac{1}{e^{\hbar\omega/kT}-1}", (0, -2.7), 34, EC, 12)
        t = N("zero point energy dropped: it does not change the thermodynamics of the radiation", (0, -3.55), GREY_B, 20, 12)
        self.nar("Our second system is the radiation inside a hot cavity, in equilibrium with its walls. The field splits into standing waves, or normal modes. For light the frequency is c times the wave number, and each wave has two transverse polarisations. Counting wave vectors as before, the number of modes per frequency interval grows as frequency squared. There are two equivalent ways to treat these modes. In the first, each mode is a quantum oscillator with energies in steps of h bar omega. Its average energy follows from a geometric series. This was Planck's approach. In the second, the quanta are particles, called photons, which are bosons. Their number is not conserved, since the walls absorb and emit them. The free energy is then minimised over N, so the chemical potential is zero. The Bose occupation with z equal to one gives exactly Planck's result. The zero point energy is constant, so we leave it out.",
                 [FadeIn(h), Create(cav)],
                 [Create(waves), FadeIn(w)],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4[0]),
                 hl(a4, GF),
                 FadeIn(a5[0]),
                 still(),
                 hl(a5),
                 still(),
                 FadeIn(t))

    def sc21_planck(self):
        h = sec("The Planck spectrum")
        a1 = E(r"u(\omega)\,d\omega=\frac{\hbar}{\pi^2c^3}\,\frac{\omega^3\,d\omega}{e^{\hbar\omega/kT}-1}", (-3.4, 2.5), 34, GLD)
        ax = Ax(-6.0, -2.6, 6.0, 4.2, (0, 9), (0, 3.0), r"x=\hbar\omega/kT", "", xt=(2, 4, 6, 8), yt=(1, 2))
        p = ax.curve(lambda x: x ** 3 / np.expm1(x) if x > 0 else 0, GLD)
        rj = ax.curve(lambda x: min(x * x, 3.0), BC, 0, np.sqrt(3.0))
        wn = ax.curve(lambda x: x ** 3 * np.exp(-x), EC)
        lr = N("Rayleigh-Jeans", (-4.7, 1.9), BC, 20, 3.0)
        lw = N("Wien", (-3.0, -2.0), EC, 20)
        a2 = E(r"x\ll1:\ \ u\propto kT\,\omega^2\quad\text{(equipartition)}", (3.6, 1.6), 32, BC)
        a3 = E(r"x\gg1:\ \ u\propto\omega^3e^{-\hbar\omega/kT}", (3.6, 0.4), 32, EC)
        a4 = E(r"\text{peak: }\ 3(1-e^{-x})=x\ \Rightarrow\ x\approx2.82", (3.6, -0.8), 30, GLD)
        a5 = N("peak frequency is proportional to T (Wien displacement law)", (3.6, -2.0), WHITE, 22, 6.0)
        d = DashedLine(ax.pt(2.8214, 0), ax.pt(2.8214, 1.4214), color=GLD)
        self.nar("Multiply the number of modes by the average energy of each, and divide by the volume. This is the Planck distribution of energy over frequency. In the variable x equal to h bar omega over k T, it is one universal curve, x cubed over e to the x minus one. At low frequencies each mode gets the classical energy k T. That is the Rayleigh Jeans law. If it held at all frequencies, the total energy would be infinite. At high frequencies the quantum of energy is too expensive, and the spectrum dies exponentially. This is Wien's law. The peak lies where three times one minus e to the minus x equals x. That happens near x equal to two point eight two. So the peak frequency is proportional to temperature. Hotter objects glow bluer.",
                 [FadeIn(h), FadeIn(a1)],
                 still(),
                 [Create(ax.g), Create(p)],
                 [Create(rj), FadeIn(a2)],
                 FadeIn(lr),
                 still(),
                 [Create(wn), FadeIn(a3)],
                 FadeIn(lw),
                 [FadeIn(a4)],
                 Create(d),
                 FadeIn(a5),
                 still())

    def sc22_stefan(self):
        h = sec("Total energy and the Stefan-Boltzmann law")
        a1 = E(r"\frac UV=\frac{(kT)^4}{\pi^2(\hbar c)^3}\int_0^\infty\frac{x^3dx}{e^x-1}=\frac{\pi^2k^4}{15\hbar^3c^3}\,T^4", (0, 2.6), 36, GLD, 12)
        a2 = E(r"\int_0^\infty\frac{x^3dx}{e^x-1}=6\,\zeta(4)=\frac{\pi^4}{15}", (0, 1.4), 34, GREY_B)
        o = P2(-4.0, -1.4)
        wall = VGroup(Line(o + P2(0, -1.6), o + P2(0, -0.35), color=GLD, stroke_width=8), Line(o + P2(0, 0.35), o + P2(0, 1.6), color=GLD, stroke_width=8))
        rays = VGroup(*[arr(o, o + 1.8 * P2(np.cos(a), np.sin(a)), RHO, 3) for a in (-1.0, -0.5, 0, 0.5, 1.0)])
        a3 = E(r"\text{flux from a hole}=\tfrac14\,c\,\frac UV=\sigma T^4", (2.4, 0.0), 36, EC)
        a4 = E(r"\sigma=\frac{\pi^2k^4}{60\hbar^3c^2}=5.67\times10^{-8}\ \mathrm{W\,m^{-2}K^{-4}}", (2.4, -1.3), 34, GF)
        a5 = E(r"\langle c\cos\theta\rangle_{\text{out}}=\frac c4", (2.4, -2.5), 34, GREY_B)
        t = N("an ideal absorber in equilibrium emits the same", (2.4, -3.45), GREY_B, 21, 7)
        self.nar("Integrate over all frequencies to get the total energy density. The integral is a pure number, pi to the fourth over fifteen. So the energy density grows as the fourth power of temperature. Now open a small hole in the cavity. Radiation escapes at a rate set by how fast energy moves towards the hole. Only the half moving outward counts, and we average the normal component of velocity over directions. The result is one quarter of c times the energy density. That is the Stefan Boltzmann law, with flux equal to sigma T to the fourth. The constant sigma is made of h bar, c and k. A small hole absorbs all light falling on it, so this is the emission of a perfect black body.",
                 [FadeIn(h), still()],
                 [FadeIn(a2)],
                 FadeIn(a1),
                 Create(wall),
                 Create(rays),
                 FadeIn(a5),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(t))

    def sc23_photonthermo(self):
        h = sec("Thermodynamics of the photon gas")
        a1 = E(r"\ln\mathcal Q=\frac{PV}{kT}=-\int_0^\infty g(\omega)\ln\big(1-e^{-\hbar\omega/kT}\big)d\omega", (0, 2.6), 34, w=12)
        a2 = E(r"P=\frac13\,\frac UV", (-4.3, 1.2), 40, GLD)
        a3 = E(r"F=-PV", (0, 1.2), 40)
        a4 = E(r"S=\frac{4U}{3T}\propto VT^3", (4.2, 1.2), 40, GF)
        a5 = E(r"C_V=3S", (-4.3, -0.2), 40)
        a6 = E(r"\text{adiabat: }VT^3=\text{const},\ \ PV^{4/3}=\text{const}", (1.8, -0.2), 34)
        a7 = E(r"N=\frac{2\zeta(3)}{\pi^2}\,V\Big(\frac{kT}{\hbar c}\Big)^3", (-3.4, -1.7), 36, EC)
        a8 = E(r"\frac{\operatorname{var}N}{N}=\frac{\zeta(2)}{\zeta(3)}\approx1.37", (3.4, -1.7), 36, BC)
        t = N("each mode has variance n(n+1), larger than the classical n, so photons bunch", (0, -3.1), GREY_B, 22, 12)
        self.nar("The pressure follows from the grand partition function with z equal to one. An integration by parts shows that it is one third of the energy density. Since the chemical potential vanishes, the free energy is just minus P V. Differentiating gives the entropy, four U over three T, which goes as V T cubed. The specific heat is three times the entropy. In a reversible adiabatic change, V T cubed stays constant, as in the expanding universe. The number of photons is found by integrating the occupation over the modes. It also grows as T cubed. The number fluctuates, because photons are created and destroyed. Each mode has variance n times n plus one. Adding these over all modes gives a variance of about one point three seven times the mean.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(a6),
                 FadeIn(a7),
                 still(),
                 FadeIn(t),
                 still(),
                 FadeIn(a8))

    def sc24_furnace(self):
        h = sec("Worked example: a furnace at 1000 K")
        rows = [(r"u=\frac{\pi^2(kT)^4}{15(\hbar c)^3}", r"7.57\times10^{-4}\ \mathrm{J\,m^{-3}}", GLD),
                (r"P=u/3", r"2.52\times10^{-4}\ \mathrm{Pa}", EC),
                (r"N/V", r"2.03\times10^{16}\ \mathrm{m^{-3}}", GF),
                (r"\sigma T^4", r"56.7\ \mathrm{kW\,m^{-2}}", BC),
                (r"\lambda_{\text{peak}}=b/T", r"2.9\ \mu\mathrm{m}\ \text{(infrared)}", PHI)]
        g = VGroup()
        for i, (a, b, c) in enumerate(rows):
            y = 2.3 - 1.05 * i
            g.add(VGroup(E(a, (-3.2, y), 34, WHITE, 5.0), E(b, (2.8, y), 36, c, 5.6)))
        t = N("b = 2.898 mm K is the peak of the spectrum per unit WAVELENGTH, a different point from the frequency peak", (0, -3.2), GREY_B, 22, 12)
        self.nar("Let us put numbers in, for a furnace at a thousand kelvin. The energy density is under a millijoule per cubic metre. The radiation pressure is a third of that, a quarter of a millipascal. There are about two times ten to the sixteen photons in every cubic metre. An open door radiates about fifty seven kilowatts per square metre. The spectrum per unit wavelength peaks near three micrometres, in the infrared. Note that the peak per wavelength is not the same point as the peak per frequency. The two spectra are measured per different intervals.",
                 [FadeIn(h), still()],
                 FadeIn(g[0]),
                 FadeIn(g[1]),
                 FadeIn(g[2]),
                 FadeIn(g[3]),
                 FadeIn(g[4]),
                 FadeIn(t),
                 still())

    def sc25_solid(self):
        h = sec("The field of sound waves: phonons")
        pts = [P2(-6.0 + 0.62 * i, 1.6 - 0.62 * j) for j in range(5) for i in range(9)]
        atoms = VGroup(*[Dot(p, radius=0.11, color=EC) for p in pts])
        bonds = VGroup(*[Line(pts[i], pts[i + 1], color=GREY_D) for i in range(44) if i % 9 != 8], *[Line(pts[i], pts[i + 9], color=GREY_D) for i in range(36)])
        moved = VGroup(*[Dot(p + P2(0.22 * np.sin(2.0 * (p[0] + 6.0)), 0), radius=0.11, color=EC) for p in pts])
        a1 = E(r"H\simeq\Phi_0+\sum_i\tfrac12m\dot\xi_i^2+\sum_{ij}\alpha_{ij}\xi_i\xi_j", (3.2, 2.4), 34)
        a2 = E(r"\text{normal coordinates: }H=\Phi_0+\sum_{i=1}^{3N}\tfrac12m\big(\dot q_i^2+\omega_i^2q_i^2\big)", (3.2, 1.2), 30, GLD)
        a3 = E(r"E\{n_i\}=\Phi_0+\sum_i\big(n_i+\tfrac12\big)\hbar\omega_i", (3.2, 0.0), 32)
        a4 = E(r"U=E_{\text{ground}}+\sum_i\frac{\hbar\omega_i}{e^{\hbar\omega_i/kT}-1}", (3.2, -1.2), 34, GF)
        a5 = E(r"C_V=k\sum_i\frac{x_i^2e^{x_i}}{(e^{x_i}-1)^2},\quad x_i=\frac{\hbar\omega_i}{kT}", (0, -2.5), 36, w=12)
        a6 = N("phonons: bosons, number not fixed, zero chemical potential, exactly 3N modes (photons have infinitely many)", (0, -3.5), EC, 22, 12)
        self.nar("The third system is a solid of N atoms. Each atom sits near an equilibrium position. Expand the potential energy in the small displacements xi. The linear terms vanish at a minimum, and we keep the quadratic ones, the harmonic approximation. The atoms are coupled, but a linear change of variables to normal coordinates removes the cross terms. We are left with three N independent oscillators, one for each normal mode. Classically each mode is a wave of distortion running through the lattice. Quantum mechanically each has energies in steps of h bar omega. The quanta are called phonons. The energy is a constant plus a Planck term for every mode. The specific heat is the temperature derivative of that sum. Unlike light, a solid has only a finite number of modes, three N.",
                 [FadeIn(h), Create(bonds), FadeIn(atoms)],
                 still(),
                 FadeIn(a1),
                 still(),
                 FadeIn(a2),
                 hl(a2),
                 cont(ReplacementTransform(atoms, moved), 2.5),
                 FadeIn(a3),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5),
                 FadeIn(a6))

    def sc26_einstein(self):
        h = sec("Einstein's model")
        a1 = E(r"\text{all }\omega_i=\omega_E", (-3.4, 2.4), 36)
        a2 = E(r"C_V=3Nk\,\frac{x^2e^x}{(e^x-1)^2},\quad x=\frac{\Theta_E}{T},\ \ \Theta_E=\frac{\hbar\omega_E}{k}", (-3.4, 1.1), 32, GLD)
        a3 = E(r"T\gg\Theta_E:\ C_V\to3Nk\quad\text{(Dulong and Petit)}", (-3.4, -0.2), 32, GF)
        a4 = E(r"T\ll\Theta_E:\ C_V\simeq3Nk\,x^2e^{-x}", (-3.4, -1.4), 34, BC)
        ax = Ax(1.1, -2.2, 5.2, 4.2, (0, 1.5), (0, 1.15), r"T/\Theta_E", r"C_V/3Nk", xt=(0.5, 1), yt=(1,))
        c = ax.curve(einstein, GLD)
        cl = DashedLine(ax.pt(0, 1), ax.pt(1.5, 1), color=GREY_B)
        t = N("too fast: real solids fall off only as a power of T", (-3.4, -2.9), GREY_B, 22, 6.2)
        self.nar("To get numbers we need the frequencies. Einstein took the simplest guess, that all three N modes have the same frequency. Then the specific heat is a single function of the ratio of a characteristic temperature to T. At high temperature it tends to three N k, the old law of Dulong and Petit, which is equipartition. At low temperature the modes freeze out, because a quantum costs much more than k T. This explained for the first time why the specific heat of solids falls on cooling. But it falls exponentially, much faster than experiments show. The reason is that real solids have modes of very low frequency, long sound waves, which are never frozen.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 [FadeIn(a3), Create(ax.g), Create(cl), Create(c)],
                 FadeIn(a4),
                 still(),
                 FadeIn(t),
                 still())

    def sc27_debye(self):
        h = sec("Debye's model")
        ax = Ax(-6.0, -1.4, 5.0, 3.4, (0, 1.25), (0, 1.15), r"\omega/\omega_D", r"g(\omega)", xt=(0.5, 1))
        c = ax.curve(lambda w: w * w if w <= 1 else 0, GF, 0, 1)
        cut = DashedLine(ax.pt(1, 0), ax.pt(1, 1), color=BC)
        area = ax.area(lambda w: w * w, 0, 1, GF, 0.3)
        t = N("area under the curve = 3N modes", (-3.4, -2.3), GF, 22)
        a1 = E(r"g(\omega)=V\omega^2\Big(\frac{1}{2\pi^2c_L^3}+\frac{1}{\pi^2c_T^3}\Big)", (3.3, 2.4), 34)
        a2 = N("one longitudinal and two transverse sound branches", (3.3, 1.4), GREY_B, 22, 6.0)
        a3 = E(r"\int_0^{\omega_D}g(\omega)\,d\omega=3N", (3.3, 0.4), 36, GLD)
        a4 = E(r"g(\omega)=\frac{9N}{\omega_D^3}\,\omega^2\quad(\omega\le\omega_D)", (3.3, -0.8), 36, GF)
        a5 = E(r"\omega_D^3=18\pi^2\frac NV\Big(\frac{1}{c_L^3}+\frac{2}{c_T^3}\Big)^{-1},\quad\Theta_D=\frac{\hbar\omega_D}{k}", (0, -3.2), 34, w=12)
        self.nar("Debye's model keeps the low frequency waves. In a continuous solid there are longitudinal sound waves with speed c L, and two transverse ones with speed c T. Counting wave vectors as before gives a number of modes that grows as frequency squared. For a real lattice there are exactly three N modes. So Debye cut the spectrum off at a maximum frequency, chosen to give that number. Then the spectrum takes a very simple form, fixed by one parameter. The cutoff depends on the density and on the two sound speeds. Its wavelength is comparable to the spacing of the atoms, as it should be. In temperature units it is called the Debye temperature.",
                 [FadeIn(h), Create(ax.g)],
                 [FadeIn(a1), FadeIn(a2), Create(c)],
                 still(),
                 still(),
                 [FadeIn(a3), Create(cut), FadeIn(area), FadeIn(t)],
                 FadeIn(a4),
                 FadeIn(a5),
                 still(),
                 hl(a5))

    def sc28_debyecv(self):
        h = sec("The Debye specific heat and the T cubed law")
        a1 = E(r"\frac{C_V}{3Nk}=D(x_0)=\frac{3}{x_0^3}\int_0^{x_0}\frac{x^4e^x\,dx}{(e^x-1)^2},\qquad x_0=\frac{\Theta_D}{T}", (0, 2.6), 34, GLD, 12)
        a2 = E(r"T\gg\Theta_D:\ \ D\simeq1-\frac{x_0^2}{20}", (-3.4, 1.3), 34, GF)
        a3 = E(r"T\ll\Theta_D:\ \ C_V\simeq\frac{12\pi^4}{5}Nk\Big(\frac{T}{\Theta_D}\Big)^3", (-3.4, -0.1), 34, BC)
        ax = Ax(1.1, -2.9, 5.2, 4.2, (0, 1.5), (0, 1.15), r"T/\Theta", r"C_V/3Nk", xt=(0.5, 1), yt=(1,))
        cd = ax.curve(debye, GF, n=120)
        ce = ax.curve(einstein, GLD)
        ld = N("Debye", (1.7, -0.1), GF, 21)
        le = N("Einstein", (3.6, -1.9), GLD, 21)
        a4 = N("values of the Debye temperature: lead 88 K, copper 345 K, diamond 1850 K", (-3.4, -1.6), WHITE, 22, 6.4)
        a5 = E(r"\text{copper at }10\,\text{K (}\Theta=343\,\text{K):}\ C\approx0.048\ \mathrm{J\,mol^{-1}K^{-1}}", (-3.4, -2.9), 28, EC)
        self.nar("The specific heat now becomes a single function of the ratio of the Debye temperature to T. At high temperature it tends to the classical value, with a small correction. At low temperature the upper limit of the integral goes to infinity, and we get the famous T cubed law. It is the same physics as the T cubed entropy of photons. Only long waves are excited, and their number inside the reach of k T grows as T cubed. Here is the Debye curve, computed numerically, beside the Einstein one. They agree at high temperature, but Debye falls much more slowly at low temperature. Stiff, light solids such as diamond have very high Debye temperatures, and soft heavy ones such as lead have low ones. For copper at ten kelvin, the law gives about five hundredths of a joule per mole per kelvin.",
                 [FadeIn(h), FadeIn(a1)],
                 FadeIn(a2),
                 FadeIn(a3),
                 still(),
                 still(),
                 [Create(ax.g), Create(cd), FadeIn(ld)],
                 [Create(ce), FadeIn(le)],
                 FadeIn(a4),
                 FadeIn(a5))

    def sc28b_energy(self):
        h = sec("The Debye energy, and the zero point part")
        a1 = E(r"U=\int_0^{\omega_D}\Big(\frac{\hbar\omega}{2}+\frac{\hbar\omega}{e^{\hbar\omega/kT}-1}\Big)\frac{9N\omega^2}{\omega_D^3}\,d\omega+\Phi_0", (0, 2.5), 34, w=12)
        a2 = E(r"\int_0^{\omega_D}\frac{\hbar\omega}{2}\,\frac{9N\omega^2}{\omega_D^3}d\omega=\frac98Nk\Theta_D", (0, 1.2), 36, GLD, 12)
        a3 = E(r"T\ll\Theta_D:\ \ U-U(0)\simeq\frac{9NkT^4}{\Theta_D^3}\int_0^\infty\frac{x^3dx}{e^x-1}=\frac{3\pi^4}{5}\,\frac{NkT^4}{\Theta_D^3}", (0, -0.2), 34, GF, 12)
        a4 = E(r"C_V=\frac{dU}{dT}=\frac{12\pi^4}{5}Nk\Big(\frac{T}{\Theta_D}\Big)^3", (0, -1.6), 36, BC, 12)
        a5 = N("zero point energy does not depend on T: invisible in the specific heat, but part of the binding energy", (0, -3.0), GREY_B, 23, 12)
        self.nar("It is instructive to write the whole energy of the Debye solid. Besides the static lattice energy, every mode carries a zero point half quantum and a thermal Planck term. The zero point part is a simple integral over the Debye spectrum. It comes to nine eighths of N k times the Debye temperature. At low temperature, change variable to x in the thermal part, and push the upper limit to infinity. What remains is the same integral we met for photons, pi to the fourth over fifteen. So the thermal energy grows as T to the fourth. One derivative then gives the T cubed law, with its exact coefficient. The zero point energy never shows up in a specific heat, because it does not change with temperature.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 hl(a2),
                 FadeIn(a3),
                 still(),
                 still(),
                 FadeIn(a4),
                 FadeIn(a5))

    def sc29_tests(self):
        h = sec("Testing the T cubed law, and helium again")
        ax = Ax(-6.0, -2.4, 5.0, 4.0, (0, 10), (0, 4), r"T^2", r"C/T")
        line = Line(ax.pt(0, 0.6), ax.pt(10, 3.6), color=GF, stroke_width=4)
        rng = np.random.RandomState(12)
        dots = VGroup(*[ax.dot(x, 0.6 + 0.3 * x + 0.1 * rng.randn(), GLD, 0.07) for x in np.linspace(0.6, 9.4, 12)])
        t0 = N("illustrative data", (-3.4, -3.1), GREY_B, 20)
        a1 = E(r"\frac{C}{T}=\gamma+\beta_3\,T^2", (3.3, 2.4), 40, GLD)
        a2 = N("slope gives the Debye temperature; an intercept signals electrons in a metal", (3.3, 1.3), GREY_B, 22, 6.2)
        a3 = E(r"\text{liquid }{}^4\mathrm{He}:\ \text{longitudinal waves only}", (3.3, 0.0), 32)
        a4 = E(r"c_V=\frac{2\pi^2k^4}{15\rho\,\hbar^3c^3}\,T^3\approx0.0208\,T^3\ \mathrm{J\,g^{-1}K^{-1}}", (3.3, -1.3), 32, GF)
        a5 = E(r"\text{measured below 0.6 K: }(0.0204\pm0.0004)\,T^3", (3.3, -2.6), 32, EC)
        self.nar("How do we test this? Plot the specific heat divided by T against T squared. A pure phonon contribution gives a straight line through the origin. Its slope gives the Debye temperature. In a metal the electrons add a term linear in T, which shows up as an intercept, as in this illustration. Liquid helium is a beautiful test. A liquid cannot sustain shear, so it has only longitudinal waves. With the measured sound speed of two hundred and thirty eight metres per second, we can predict the low temperature specific heat per gram. The prediction has no free parameter. It agrees with the measurement below zero point six kelvin.",
                 [FadeIn(h), Create(ax.g), FadeIn(t0)],
                 [FadeIn(a1), Create(line)],
                 FadeIn(a2),
                 FadeIn(dots),
                 still(),
                 FadeIn(a3),
                 FadeIn(a4),
                 still(),
                 FadeIn(a5),
                 hl(a5, EC))

    def sc29b_copper(self):
        h = sec("Worked example: Debye temperature from sound speeds")
        g = VGroup()
        rows = [(r"\text{copper: }N/V=8.49\times10^{28}\ \mathrm{m^{-3}}", WHITE),
                (r"c_L\approx4760\ \mathrm{m/s},\qquad c_T\approx2325\ \mathrm{m/s}", WHITE),
                (r"\omega_D=\Big[\frac{18\pi^2N/V}{1/c_L^3+2/c_T^3}\Big]^{1/3}\approx4.5\times10^{13}\ \mathrm{s^{-1}}", GF),
                (r"\Theta_D=\hbar\omega_D/k\approx342\ \mathrm K", GLD)]
        for i, (a, c) in enumerate(rows):
            g.add(E(a, (0, 2.3 - 1.25 * i), 38, c, 12))
        t = N("specific heat measurements give 345 K: two completely different experiments agree", (0, -2.9), EC, 24, 12)
        self.nar("Here is a striking check on the whole picture. Copper has about eight and a half times ten to the twenty eight atoms per cubic metre. Its sound speeds are about four thousand seven hundred and sixty, and two thousand three hundred and twenty five, metres per second. Put these into the cutoff formula. Then convert the cutoff frequency into a temperature. The result is about three hundred and forty two kelvin. Specific heat measurements give three hundred and forty five. Elasticity and calorimetry know nothing of each other, yet they agree.",
                 [FadeIn(h), still()],
                 FadeIn(g[0]),
                 FadeIn(g[1]),
                 FadeIn(g[2]),
                 still(),
                 FadeIn(g[3]),
                 FadeIn(t),
                 still())

    def sc30_scaling(self):
        h = sec("One argument for all of these power laws")
        a1 = E(r"\omega=Ak^s\ \text{ in }d\ \text{dimensions}", (0, 2.6), 38)
        a2 = E(r"\text{excited: }\hbar\omega\lesssim kT\ \Rightarrow\ k_{\max}\sim\Big(\frac{kT}{\hbar A}\Big)^{1/s}", (0, 1.3), 36, GF, 12)
        a3 = E(r"\text{number of excited modes}\sim k_{\max}^d\sim T^{d/s}\ \Rightarrow\ C\propto T^{d/s}", (0, 0.0), 36, GLD, 12)
        rows = VGroup(*[pill(s, c, 8.6, 0.62, 21) for s, c in [
            (r"phonons or photons in 3D, $s=1$: $T^3$", EC),
            (r"waves confined to planes, $d=2$, $s=1$: $T^2$", PHI),
            (r"spin waves in a ferromagnet, $d=3$, $s=2$: $T^{3/2}$", BC)]])
        for i, r in enumerate(rows):
            r.move_to(P2(0, -1.3 - 0.85 * i))
        self.nar("All these laws come from one simple count. Suppose a set of bosonic waves has frequency proportional to wave number to the power s, in d dimensions. At temperature T only modes with h bar omega up to about k T are excited. That sets the largest wave number that matters. The number of excited modes is the volume of a ball of that radius. Each carries about k of heat capacity. So the specific heat goes as T to the power d over s. For sound or light in three dimensions that is T cubed. For waves that live in layers it is T squared, and for ferromagnetic spin waves it is T to the three halves. The exact prefactor comes from the same Bose integrals.",
                 [FadeIn(h), still()],
                 FadeIn(a1),
                 FadeIn(a2),
                 still(),
                 FadeIn(a3),
                 still(),
                 hl(a3),
                 FadeIn(rows[0]),
                 [FadeIn(rows[1]), FadeIn(rows[2])],
                 still())

    def sc30b_compare(self):
        h = sec("Three Bose gases side by side")
        cols = [(-1.9, "atoms", GF), (1.6, "photons", GLD), (5.1, "phonons", BC)]
        heads = VGroup(*[N(s, (x, 2.5), c, 28, 3.0) for x, s, c in cols])
        labs = ["particle number", "chemical potential", "energy and wave number", "number of modes", "low T law"]
        vals = [["conserved", "not conserved", "not conserved"],
                [r"$\mu\le0$", r"$\mu=0$", r"$\mu=0$"],
                [r"$\varepsilon\propto k^2$", r"$\omega=ck$", r"$\omega=ck$ (long waves)"],
                ["unlimited", "unlimited", r"$3N$"],
                [r"$C\propto T^{3/2}$", r"$C\propto T^3$", r"$C\propto T^3$"]]
        rows = VGroup()
        for i, lab in enumerate(labs):
            y = 1.45 - 1.0 * i
            r = VGroup(N(lab, (-5.3, y), GREY_B, 22, 3.0))
            for (x, _, c), v in zip(cols, vals[i]):
                r.add(Tex(v, font_size=34, color=c).move_to(P2(x, y)))
            rows.add(r)
        self.nar("It is worth putting the three systems side by side. They all use the same occupation formula. The difference starts with particle number. Atoms are conserved, so their chemical potential is fixed by the number, and that is why they can condense. Photons and phonons are created and destroyed freely, so their chemical potential is zero and nothing condenses. Atoms have energy growing as the square of the wave number, while the quanta grow linearly. Phonons, unlike photons, have only a finite number of modes. These facts fix the low temperature laws.",
                 [FadeIn(h), FadeIn(heads)],
                 still(),
                 FadeIn(rows[0]),
                 FadeIn(rows[1]),
                 still(),
                 FadeIn(rows[2]),
                 FadeIn(rows[3]),
                 FadeIn(rows[4]))

    def sc31_summary(self):
        h = sec("Summary")
        rows = VGroup(*[pill(s, c, 11.4, 0.66, 22) for s, c in [
            (r"$P/kT=g_{5/2}(z)/\lambda^3$, $n=n_0+g_{3/2}(z)/\lambda^3$, $U=\frac32PV$", EC),
            (r"condensation when $n\lambda^3>2.612$; $N_0/N=1-(T/T_c)^{3/2}$", GF),
            (r"specific heat: cusp at $T_c$ of height $1.93\,Nk$", GLD),
            (r"trap: $T_c\propto N^{1/3}$, $N_0/N=1-(T/T_c)^3$", PHI),
            (r"photons, $\mu=0$: $U\propto T^4$, $P=U/3V$", RHO),
            (r"phonons, $\mu=0$, $3N$ modes: $C_V\propto T^3$ when cold", BC)]])
        for i, r in enumerate(rows):
            r.move_to(P2(0, 2.4 - 0.92 * i))
        self.nar("Here is what we found. The Bose gas is described by two Bose functions of the fugacity. When its thermal waves overlap enough, the excited states fill up, and a condensate forms. The specific heat shows a cusp at that point. In a harmonic trap the same idea holds with different powers. Photons have zero chemical potential, and their energy grows as the fourth power of temperature. Phonons behave alike, apart from having a limited number of modes. Next we turn to fermions, where the exclusion principle changes everything.",
                 [FadeIn(h)],
                 FadeIn(rows[0]),
                 FadeIn(rows[1]),
                 FadeIn(rows[2]),
                 FadeIn(rows[3]),
                 FadeIn(rows[4]),
                 FadeIn(rows[5]),
                 still())

    def sc32_end(self):
        self.end_card("SM09", "The ideal Fermi gas and the free electron gas", course=COURSE)
