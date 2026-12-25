from jhelp_b import *
from math import factorial, gamma

_T = np.linspace(0, PI, 401)


def Pl(l, x):
    c = np.zeros(l + 1)
    c[l] = 1
    return np.polynomial.legendre.legval(x, c)


def Jn(n, x):
    """Bessel J of integer order from its integral representation"""
    x = np.asarray(x, dtype=float)
    f = np.cos(n * _T - np.multiply.outer(x, np.sin(_T)))
    return (f.sum(-1) - 0.5 * (f[..., 0] + f[..., -1])) / (len(_T) - 1)


def Y0(x):
    s, term, H_ = 0.0, 1.0, 0.0
    for k in range(1, 40):
        term *= (x * x / 4) / (k * k)
        H_ += 1 / k
        s += (-1) ** (k + 1) * H_ * term
    return (2 / PI) * ((np.log(x / 2) + 0.5772156649) * Jn(0, x) + s)


def In0(x):
    return sum((x * x / 4) ** k / factorial(k) ** 2 for k in range(30))


def K0(x):
    t = np.linspace(0, 8, 1600)
    f = np.exp(-x * np.cosh(t))
    return (f.sum() - 0.5 * (f[0] + f[-1])) * (t[1] - t[0])


def Pnu(nu, c):
    xi = 0.5 * (1 - c)
    s, a = 1.0, 1.0
    for j in range(1500):
        a *= (j - nu) * (j + nu + 1) / (j + 1) ** 2 * xi
        s += a
        if abs(a) < 1e-12 and j > nu + 2:
            break
    return s


def first_nu(beta):
    c = np.cos(beta)
    hi = 0.02
    while Pnu(hi, c) > 0:
        hi += 0.05
    lo = hi - 0.05
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if Pnu(mid, c) > 0 else (lo, mid)
    return 0.5 * (lo + hi)


def assoc(l, m, c):
    base = np.zeros(l + 1)
    base[l] = 1
    d = np.polynomial.legendre.legder(base, m) if m else base
    return (-1) ** m * (1 - c * c) ** (m / 2) * np.polynomial.legendre.legval(c, d)


def ylm_shape(l, m, pos, size, col):
    """meridional section of |Y_lm|^2: radius at angle theta from the vertical axis"""
    th = np.linspace(0, PI, 200)
    v = assoc(l, m, np.cos(th)) ** 2
    v = size * v / v.max()
    pts = [pos + P2(r * np.sin(t), r * np.cos(t)) for r, t in zip(v, th)]
    pts += [pos + P2(-r * np.sin(t), r * np.cos(t)) for r, t in zip(v[::-1], th[::-1])]
    m_ = VMobject(color=col, stroke_width=3)
    m_.set_points_as_corners(pts)
    m_.set_fill(col, 0.3)
    return VGroup(DashedLine(pos + DOWN * (size + 0.1), pos + UP * (size + 0.1), color=GREY_D), m_)


class J05B(PH):
    def sc00_title(self):
        self.title_card("Topic 5, part 2", "Laplace equation in spherical and cylindrical coordinates")

    # ---------------------------------------------------------------- 3.1
    def _axes3(self, O, s=1.0):
        az = VGroup(arr(O, O + UP * 2.4 * s, GREY_B, 2), arr(O, O + P2(2.6, 0) * s, GREY_B, 2), arr(O, O + P2(-1.6, -1.3) * s, GREY_B, 2))
        labs = VGroup(lbl("z", O + UP * 2.65 * s), lbl("y", O + P2(2.85, 0) * s), lbl("x", O + P2(-1.8, -1.45) * s))
        return VGroup(az, labs)

    def sc01_spherical(self):
        h = H("3.1", "Laplace equation in spherical coordinates")
        O = P2(-4.6, -0.6)
        ax = self._axes3(O, 0.85)
        P = O + P2(1.5, 1.8)
        foot = O + P2(1.5, -0.55)
        r = arr(O, P, EC, 4)
        proj = VGroup(DashedLine(O, foot, color=GREY_B), DashedLine(P, foot, color=GREY_B))
        th = Arc(radius=0.7, start_angle=np.arctan2(1.8, 1.5), angle=PI / 2 - np.arctan2(1.8, 1.5), color=GLD).shift(O)
        ph_ = ArcBetweenPoints(O + P2(-0.33, -0.27), O + 0.55 * P2(0.94, -0.34), angle=1.0, color=BC)
        labs = VGroup(lbl("r", O + P2(1.0, 0.75), EC), lbl(r"\theta", O + P2(0.3, 0.95), GLD), lbl(r"\phi", O + P2(0.15, -0.7), BC), lbl("P", P + P2(0.25, 0.2)))
        e1 = E(r"\frac1r\frac{\partial^2}{\partial r^2}(r\Phi)+\frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial\Phi}{\partial\theta}\right)+\frac{1}{r^2\sin^2\theta}\frac{\partial^2\Phi}{\partial\phi^2}=0\quad(3.1)", 2.4, 2.4, 30, WHITE, 9)
        e2 = E(r"\Phi=\frac{U(r)}{r}\,P(\theta)\,Q(\phi)\qquad(3.2)", 2.4, 1.0, 34, GLD, 8)
        e3 = E(r"PQ\frac{d^2U}{dr^2}+\frac{UQ}{r^2\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{dP}{d\theta}\right)+\frac{UP}{r^2\sin^2\theta}\frac{d^2Q}{d\phi^2}=0", 2.4, -0.4, 30, WHITE, 9)
        e4 = E(r"r^2\sin^2\theta\left[\frac1U\frac{d^2U}{dr^2}+\frac{1}{Pr^2\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{dP}{d\theta}\right)\right]+\frac1Q\frac{d^2Q}{d\phi^2}=0\quad(3.3)", 2.2, -1.9, 30, WHITE, 9.4)
        e5 = E(r"\frac1Q\frac{d^2Q}{d\phi^2}=-m^2\qquad(3.4)", 2.4, -3.3, 34, GRNc, 8)
        self.nar("For spheres we need the Laplace equation in spherical coordinates: the radius r, the polar angle theta, and the azimuth phi. It reads like this. Try a product solution. It is convenient to write the radial factor as U of r divided by r. Substituting gives three terms, each differentiating one factor only. Multiply by r squared sine squared theta, and divide by the product. Now the dependence on phi sits alone in the last term. So that term must be a constant, which we call minus m squared.",
                 [FadeIn(h), FadeIn(ax), GrowArrow(r), Create(proj), Create(th), Create(ph_), FadeIn(labs)],
                 FadeIn(e1),
                 still(),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 still(),
                 FadeIn(e5))

    def sc02_three(self):
        h = H("3.1", "Three ordinary equations")
        e1 = E(r"Q=e^{\pm im\phi}\qquad(3.5)", 0, 2.4, 38, GRNc, 12)
        t = note("full circle of azimuth: single valued needs integer m", 0, 1.45, GREY_B, 23, 12)
        e2 = E(r"\frac{1}{\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{dP}{d\theta}\right)+\left[l(l+1)-\frac{m^2}{\sin^2\theta}\right]P=0\qquad(3.6)", 0, 0.3, 34, WHITE, 12)
        e3 = E(r"\frac{d^2U}{dr^2}-\frac{l(l+1)}{r^2}\,U=0\qquad(3.7)", 0, -1.2, 36, WHITE, 12)
        e4 = E(r"U=Ar^{s}:\qquad s(s-1)=l(l+1)\ \Rightarrow\ s=l+1\ \text{or}\ -l", 0, -2.45, 34, GLD, 12)
        e5 = E(r"U=Ar^{l+1}+Br^{-l}\qquad(3.8)", 0, -3.45, 38, GRNc, 12)
        self.nar("The azimuthal equation is solved by complex exponentials. If the whole circle of azimuth is available, m must be an integer. The same step again separates theta from r, with a second constant, written l times l plus one. The radial equation is simple. A single power of r solves it, with no series needed. The two allowed powers are l plus one and minus l. At this stage l is not yet determined. The angle equation is what will fix it.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(t),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(e5), Create(boxed(e5))],
                 still(),
                 still())

    # ---------------------------------------------------------------- 3.2
    def sc03_series(self):
        h = H("3.2", "Legendre equation: series solution")
        e1 = E(r"x=\cos\theta:\qquad\frac{d}{dx}\left[(1-x^2)\frac{dP}{dx}\right]+\left[l(l+1)-\frac{m^2}{1-x^2}\right]P=0\qquad(3.9)", 0, 2.45, 32, WHITE, 12.6)
        e2 = E(r"m=0:\qquad\frac{d}{dx}\left[(1-x^2)\frac{dP}{dx}\right]+l(l+1)P=0\qquad(3.10)", 0, 1.3, 34, GLD, 12)
        t = note("wanted: single valued, finite and continuous on -1 ≤ x ≤ 1, poles included", 0, 0.35, GREY_B, 23, 12)
        e3 = E(r"P(x)=x^{\alpha}\sum_{j=0}^{\infty}a_jx^j\qquad(3.11)", 0, -0.55, 34, WHITE, 12)
        e4 = E(r"\sum_{j}\Big\{(\alpha+j)(\alpha+j-1)a_jx^{\alpha+j-2}-\big[(\alpha+j)(\alpha+j+1)-l(l+1)\big]a_jx^{\alpha+j}\Big\}=0\quad(3.12)", 0, -1.7, 32, WHITE, 12.6)
        e5 = E(r"a_0\neq0\Rightarrow\alpha(\alpha-1)=0\,,\qquad a_1\neq0\Rightarrow\alpha(\alpha+1)=0\qquad(3.13)", 0, -2.7, 32, WHITE, 12)
        e6 = E(r"a_{j+2}=\frac{(\alpha+j)(\alpha+j+1)-l(l+1)}{(\alpha+j+1)(\alpha+j+2)}\,a_j\qquad(3.14)", 0, -3.45, 30, GRNc, 12)
        self.nar("The theta equation is usually written with x equal to cosine theta. In general it involves m, and its solutions are the associated Legendre functions. First take m equal to zero, the ordinary Legendre equation. We want solutions that are finite and continuous over the whole range, including both poles. Try a power series, with a leading power alpha to be found. Put it into the equation and collect the terms. Every power of x must vanish separately. The two lowest powers give the conditions on alpha. All the others give a recursion from each coefficient to the one two steps higher.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 FadeIn(e2),
                 FadeIn(t),
                 FadeIn(e3),
                 FadeIn(e4),
                 still(),
                 FadeIn(e5),
                 FadeIn(e6))

    def sc04_terminate(self):
        h = H("3.2", "Why l must be an integer")
        t1 = note("either a₀ or a₁ may be taken nonzero, not both: α = 0 gives even powers, α = 1 odd powers", -3.2, 2.45, WHITE, 22, 6.6)
        t2 = note("series converges for x² < 1, but diverges at x = ±1 unless it stops", -3.2, 1.3, BC, 22, 6.6)
        e1 = E(r"\text{stops only if }\ l=0,1,2,\ldots", -3.2, 0.2, 34, GRNc, 6.4)
        g, c = plot(1.0, -2.0, 5.4, 4.3, (-1, 1), (-3, 3), xt=[(-1, "-1"), (1, "1")], xlab="x")

        def ser(l):
            def f(x):
                s, a = 1.0, 1.0
                term_x = 1.0
                for j in range(0, 400, 2):
                    a *= (j * (j + 1) - l * (l + 1)) / ((j + 1) * (j + 2))
                    term_x *= x * x
                    s += a * term_x
                return s
            return f

        good = curve(c, ser(2.0), -1, 1, GRNc, 4, 120, clip=(-3, 3))
        bad = curve(c, ser(1.5), -0.999, 0.999, BC, 4, 200, clip=(-3, 3))
        gl = lbl("l=2", c(0.0, -1.6), GRNc, 30)
        bl = lbl(r"l=1.5:\ \text{keeps falling at }\pm1\ (\text{logarithm})", c(0.0, 2.2), BC, 26)
        falls = VGroup(arr(c(-0.999, -2.3), c(-0.999, -3.1), BC, 4), arr(c(0.999, -2.3), c(0.999, -3.1), BC, 4))
        e2 = E(r"\text{even }l:\ \alpha=0\ \text{stops};\qquad\text{odd }l:\ \alpha=1\ \text{stops}", -3.2, -1.0, 30, WHITE, 6.6)
        e3 = E(r"l=0:\ \text{other series}=a_0\Big(x+\tfrac13x^3+\tfrac15x^5+\cdots\Big)\propto Q_0=\tfrac12\ln\frac{1+x}{1-x}", -3.2, -2.3, 30, GREY_B, 6.8)
        t3 = E(r"\text{normalised so that }P_l(1)=1:\ \text{the Legendre polynomials}", -3.2, -3.35, 30, GLD, 6.6)
        self.nar("Taking a zero nonzero, alpha can be zero or one, giving a series of even powers or one of odd powers. Each series converges inside the interval. But at x equal to plus or minus one it diverges, unless it terminates. From the recursion, it terminates only when l is zero or a positive integer. Here the even series is computed for l equal to two, where it stops, and for one and a half, where it runs away at the ends. For even l only the even series stops, and for odd l only the odd one. The other solution is a second function with logarithms, singular at the poles. Normalising the polynomials to one at x equals one gives the Legendre polynomials.",
                 [FadeIn(h), FadeIn(t1)],
                 FadeIn(t2),
                 FadeIn(e1),
                 still(),
                 [FadeIn(g), Create(good), FadeIn(gl), Create(bad), FadeIn(bl), FadeIn(falls)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(t3))

    def sc05_polys(self):
        h = H("3.2", "The first few, and Rodrigues' formula")
        g, c = plot(-6.2, -2.8, 6.0, 5.2, (-1, 1), (-1.1, 1.15), xt=[(-1, "-1"), (1, "1")], yt=[(-1, "-1"), (1, "1")], xlab="x")
        cols = [WHITE, EC, GLD, GRNc, BC]
        cs = [curve(c, lambda x, l=l: Pl(l, x), -1, 1, cols[l], 3) for l in range(5)]
        tex = [r"P_0=1", r"P_1=x", r"P_2=\tfrac12(3x^2-1)", r"P_3=\tfrac12(5x^3-3x)", r"P_4=\tfrac18(35x^4-30x^2+3)"]
        es = [E(t, 3.4, 2.4 - 0.85 * i, 34, cols[i], 6) for i, t in enumerate(tex)]
        r = E(r"P_l(x)=\frac{1}{2^l\,l!}\,\frac{d^l}{dx^l}(x^2-1)^l\qquad(3.16)", 3.4, -2.4, 34, GRNc, 6.4)
        t = E(r"\text{highest power }x^l,\ \text{then }x^{l-2},\ \ldots\quad(3.15)", 3.4, -3.4, 28, GREY_B, 6.4)
        self.nar("Here are the first few. P zero is the constant one. P one is x itself. P two is a parabola. P three crosses zero three times. P four crosses four times. Each has x to the l as its highest power, then drops in steps of two. By manipulating the series, all of them follow from one compact expression, known as Rodrigues' formula.",
                 [FadeIn(h), FadeIn(g)],
                 [Create(cs[0]), FadeIn(es[0])],
                 [Create(cs[1]), FadeIn(es[1])],
                 [Create(cs[2]), FadeIn(es[2])],
                 [Create(cs[3]), FadeIn(es[3])],
                 [Create(cs[4]), FadeIn(es[4])],
                 FadeIn(t),
                 [FadeIn(r), Create(boxed(r))])

    def sc06_orth(self):
        h = H("3.2", "Orthogonality")
        e1 = E(r"\int_{-1}^{1}P_{l'}\left\{\frac{d}{dx}\left[(1-x^2)\frac{dP_l}{dx}\right]+l(l+1)P_l\right\}dx=0\qquad(3.17)", 0, 2.2, 36, WHITE, 12)
        t = note("integrate the first term by parts: the boundary term vanishes because (1 - x²) = 0 at both ends", 0, 1.0, GREY_B, 23, 12.6)
        e2 = E(r"\int_{-1}^{1}\left[(x^2-1)\frac{dP_l}{dx}\frac{dP_{l'}}{dx}+l(l+1)P_{l'}P_l\right]dx=0\qquad(3.18)", 0, -0.2, 36, WHITE, 12)
        t2 = note("swap l and l' and subtract: the derivative terms cancel", 0, -1.4, GLD, 24, 12)
        e3 = E(r"\big[l(l+1)-l'(l'+1)\big]\int_{-1}^{1}P_{l'}(x)\,P_l(x)\,dx=0\qquad(3.19)", 0, -2.8, 40, GRNc, 12)
        self.nar("The Legendre polynomials form a complete orthogonal set on the interval from minus one to one. Orthogonality follows directly from the differential equation. Write it for P l, multiply by P l prime, and integrate. Integrate the first term by parts. The result is almost symmetric in l and l prime. Write it again with the two swapped, and subtract. So unless l equals l prime, the overlap integral must vanish.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(e1),
                 [FadeIn(t), FadeIn(e2)],
                 still(),
                 FadeIn(t2),
                 [FadeIn(e3), Create(boxed(e3))])

    def sc07_norm(self):
        h = H("3.2", "The normalisation")
        e1 = E(r"N_l=\int_{-1}^{1}P_l^2\,dx=\frac{1}{2^{2l}(l!)^2}\int_{-1}^{1}\frac{d^l}{dx^l}(x^2-1)^l\,\frac{d^l}{dx^l}(x^2-1)^l\,dx", 0, 2.45, 32, WHITE, 12.4)
        e2 = E(r"\text{by parts }l\text{ times:}\quad N_l=\frac{(-1)^l}{2^{2l}(l!)^2}\int(x^2-1)^l\frac{d^{2l}}{dx^{2l}}(x^2-1)^l\,dx=\frac{(2l)!}{2^{2l}(l!)^2}\int_{-1}^{1}(1-x^2)^l\,dx", 0, 1.25, 30, WHITE, 12.8)
        e3 = E(r"(1-x^2)^l=(1-x^2)^{l-1}+\frac{x}{2l}\frac{d}{dx}(1-x^2)^l", 0, 0.05, 32, GLD, 12)
        e4 = E(r"N_l=\frac{2l-1}{2l}N_{l-1}-\frac{1}{2l}N_l\quad\Rightarrow\quad(2l+1)N_l=(2l-1)N_{l-1}\qquad(3.20)", 0, -1.15, 32, WHITE, 12.4)
        e5 = E(r"N_0=2\ \Rightarrow\ \int_{-1}^{1}P_{l'}P_l\,dx=\frac{2}{2l+1}\,\delta_{l'l}\qquad(3.21)", 0, -2.45, 36, GRNc, 12)
        e6 = E(r"U_l(x)=\sqrt{\frac{2l+1}{2}}\,P_l(x)\qquad(3.22)", 0, -3.45, 32, GRNc, 12)
        self.nar("When l equals l prime the integral is positive, and we need its value. Use Rodrigues' formula for both factors. Integrate by parts l times, moving all the derivatives onto one side. Differentiating two l times leaves just the factorial of two l. For the remaining integral, split one factor of one minus x squared off. Integrating that last piece by parts once more gives a recursion between N l and N l minus one. So two l plus one, times N l, does not depend on l. Since P zero is one, N zero is two, and we have the normalisation. It also gives the orthonormal functions, in the sense of section 2.8.",
                 [FadeIn(h)],
                 FadeIn(e1),
                 FadeIn(e2),
                 still(),
                 FadeIn(e3),
                 FadeIn(e4),
                 still(),
                 [FadeIn(e5), Create(boxed(e5))],
                 FadeIn(e6))

    def sc08_step(self):
        h = H("3.2", "Legendre series: a step function")
        e1 = E(r"f(x)=\sum_{l=0}^{\infty}A_lP_l(x)\quad(3.23),\qquad A_l=\frac{2l+1}{2}\int_{-1}^{1}f(x)P_l(x)\,dx\quad(3.24)", 0, 2.45, 32, WHITE, 12.6)
        e2 = E(r"f=\pm1:\qquad A_l=(2l+1)\int_0^1P_l(x)\,dx\ \ (l\text{ odd})\quad(3.25)", 3.4, 1.2, 30, WHITE, 6.6)
        e3 = E(r"A_l=\left(-\tfrac12\right)^{(l-1)/2}\frac{(2l+1)(l-2)!!}{2\left(\frac{l+1}{2}\right)!}\quad(3.26)", 3.4, -0.1, 32, WHITE, 6.6)
        e4 = E(r"f(x)=\tfrac32P_1-\tfrac78P_3+\tfrac{11}{16}P_5-\cdots\quad(3.27)", 3.4, -1.6, 34, GRNc, 6.6)
        t = note("even l integrals vanish because f is odd", 3.4, -2.9, GREY_B, 23, 6.4)
        g, c = plot(-6.3, -3.0, 5.8, 4.6, (-1, 1), (-1.6, 1.6), xt=[(-1, "-1"), (1, "1")], yt=[(-1, "-1"), (1, "1")], xlab="x")
        step = VGroup(Line(c(-1, -1), c(0, -1), color=WHITE, stroke_width=4), Line(c(0, 1), c(1, 1), color=WHITE, stroke_width=4))

        def part(L):
            def f(x):
                tot = 0
                for l in range(1, L + 1, 2):
                    k = (-0.5) ** ((l - 1) // 2) * (2 * l + 1) / (2 * factorial((l + 1) // 2))
                    for j in range(l - 2, 0, -2):
                        k *= j
                    tot += k * Pl(l, x)
                return tot
            return curve(c, f, -1, 1, GLD, 3, 400)

        cur = part(1)
        self.nar("Completeness means any function on this interval has a Legendre series. The coefficients are overlaps, divided by the normalisation. As an example take a step: plus one for positive x, minus one for negative. It is odd, so only odd l survive, and we can integrate over the upper half alone. Rodrigues' formula evaluates the integral. The double factorial means a product in steps of two. The series begins with three halves P one, minus seven eighths P three. Watch it build up: one term, three terms, and many terms.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 [FadeIn(g), Create(step)],
                 [FadeIn(e2), FadeIn(t)],
                 FadeIn(e3),
                 still(),
                 FadeIn(e4),
                 [Create(cur)],
                 Transform(cur, part(5)),
                 Transform(cur, part(31)))

    def sc09_recur(self):
        h = H("3.2", "Recurrence relations")
        e1 = E(r"\frac{dP_{l+1}}{dx}-\frac{dP_{l-1}}{dx}-(2l+1)P_l=0\qquad(3.28)", 0, 2.45, 34, GLD, 12)
        e2 = E(r"(l+1)P_{l+1}-(2l+1)xP_l+lP_{l-1}=0", 0, 1.3, 32, WHITE, 12)
        e3 = E(r"\frac{dP_{l+1}}{dx}-x\frac{dP_l}{dx}-(l+1)P_l=0\,,\qquad(x^2-1)\frac{dP_l}{dx}-lxP_l+lP_{l-1}=0\quad(3.29)", 0, 0.25, 30, WHITE, 12.4)
        e4 = E(r"I_1=\int_{-1}^{1}xP_lP_{l'}\,dx=\frac{1}{2l+1}\int_{-1}^{1}P_{l'}\big[(l+1)P_{l+1}+lP_{l-1}\big]dx\qquad(3.30)", 0, -0.9, 32, WHITE, 12.4)
        e5 = E(r"I_1=\frac{2(l+1)}{(2l+1)(2l+3)}\ (l'=l+1)\,,\qquad\frac{2l}{(2l-1)(2l+1)}\ (l'=l-1)\qquad(3.31)", 0, -2.2, 32, GRNc, 12.4)
        e6 = E(r"\int x^2P_lP_{l'}\,dx=\frac{2(l+1)(l+2)}{(2l+1)(2l+3)(2l+5)}\ (l'=l+2)\,,\quad\frac{2(2l^2+2l-1)}{(2l-1)(2l+1)(2l+3)}\ (l'=l)\quad(3.32)", 0, -3.4, 30, GRNc, 12.8)
        self.nar("Neighbouring polynomials are linked, which is very useful for generating them and for doing integrals. From Rodrigues' formula one finds this relation between derivatives. Combined with the differential equation it gives several more. The first expresses x times P l through its two neighbours. Use it to evaluate the integral of x times two polynomials. Orthogonality then kills everything unless l prime is l plus or minus one. These are the two nonzero values. In the same way, x squared connects only l prime equal to l, or two apart.",
                 [FadeIn(h)],
                 FadeIn(e1),
                 FadeIn(e3),
                 FadeIn(e2),
                 FadeIn(e4),
                 still(),
                 FadeIn(e5),
                 FadeIn(e6))

    # ---------------------------------------------------------------- 3.3
    def sc10_azimuthal(self):
        h = H("3.3", "Problems with azimuthal symmetry")
        e1 = E(r"m=0:\qquad\Phi(r,\theta)=\sum_{l=0}^{\infty}\left[A_lr^l+B_lr^{-(l+1)}\right]P_l(\cos\theta)\qquad(3.33)", 0, 2.4, 36, GRNc, 12)
        e2 = E(r"\text{inside a sphere, no charge at the origin: }B_l=0", 2.8, 1.0, 30, WHITE, 8)
        e3 = E(r"V(\theta)=\sum_{l=0}^{\infty}A_l\,a^l\,P_l(\cos\theta)\qquad(3.34)", 2.8, -0.2, 34, WHITE, 8)
        e4 = E(r"A_l=\frac{2l+1}{2a^l}\int_0^{\pi}V(\theta)\,P_l(\cos\theta)\sin\theta\,d\theta\qquad(3.35)", 2.8, -1.7, 34, GLD, 8)
        e5 = E(r"\Phi=V\left[\frac32\frac raP_1-\frac78\left(\frac ra\right)^3P_3+\frac{11}{16}\left(\frac ra\right)^5P_5\cdots\right]\quad(3.36)", 1.8, -3.2, 32, GRNc, 9.6)
        O = P2(-4.7, -0.4)
        a = 1.5
        circ = Circle(radius=a, color=GREY_B).move_to(O)
        vl = lbl(r"V(\theta)\ \text{given}", O + P2(0, 1.95), GLD, 30)
        up = Arc(radius=a, start_angle=0.02, angle=PI - 0.04, color=REDc, stroke_width=8).shift(O)
        dn = Arc(radius=a, start_angle=PI + 0.02, angle=PI - 0.04, color=BLUEc, stroke_width=8).shift(O)

        def phi(X_, Y_):
            dx, dy = (X_ - O[0]) / a, (Y_ - O[1]) / a
            rr = np.sqrt(dx * dx + dy * dy)
            ct = dy / np.maximum(rr, 1e-6)
            tot = 0
            for l in range(1, 40, 2):
                k = (-0.5) ** ((l - 1) // 2) * (2 * l + 1) / (2 * factorial((l + 1) // 2))
                for j in range(l - 2, 0, -2):
                    k *= j
                tot = tot + k * Pl(l, ct) * np.minimum(rr, 1.0) ** l
            return np.where(rr < 0.985, tot, np.sign(dy) * 1.0)

        lv = [-0.75, -0.5, -0.25, 0.25, 0.5, 0.75]
        eq = contours(phi, lv, (O[0] - a, O[0] + a), (O[1] - a, O[1] + a), cols=[BLUEc] * 3 + [REDc] * 3, n=150)
        self.nar("When the problem is symmetric about the z axis, only m equal to zero appears, and the general solution is this. The coefficients come from the boundary conditions. Suppose the potential is given as V of theta on a sphere, and we want it inside. With no charge at the origin the potential must be finite there, so the B terms go. On the surface, what remains is just a Legendre series. So each coefficient is an overlap integral. Take the two hemispheres of section 2.7. The coefficients are those of the step function we just expanded. Here are the equipotentials inside, computed from the series.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 [FadeIn(circ), FadeIn(vl)],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeOut(vl), FadeIn(up), FadeIn(dn)],
                 FadeIn(e5),
                 cont(Create(eq), 3.0))

    def sc11_axis(self):
        h = H("3.3", "The axis determines everything")
        e1 = E(r"\text{outside: replace }(r/a)^l\ \text{by}\ (a/r)^{l+1}\ \Rightarrow\ \text{reproduces }(2.27)", 0, 2.45, 32, WHITE, 12)
        e2 = E(r"\Phi(z=r)=\sum_{l=0}^{\infty}\left[A_lr^l+B_lr^{-(l+1)}\right]\qquad(3.37)", 0, 1.3, 36, GRNc, 12)
        t = E(r"\begin{array}{c}\text{for negative }z\text{ multiply each term by }(-1)^l.\\ \text{Expand }\Phi\text{ on the axis, then multiply each power by }P_l(\cos\theta).\end{array}", 0, 0.25, 30, GLD, 12.6)
        e3 = E(r"\Phi(z=r)=V\left[1-\frac{r^2-a^2}{r\sqrt{r^2+a^2}}\right]\qquad(2.22)", 0, -0.8, 32, WHITE, 12)
        e4 = E(r"=\frac{V}{\sqrt\pi}\sum_{j=1}^{\infty}(-1)^{j-1}\frac{(2j-\frac12)\,\Gamma(j-\frac12)}{j!}\left(\frac ar\right)^{2j}", 0, -1.95, 32, WHITE, 12)
        e5 = E(r"\Phi(r,\theta)=\frac{V}{\sqrt\pi}\sum_{j=1}^{\infty}(-1)^{j-1}\frac{(2j-\frac12)\,\Gamma(j-\frac12)}{j!}\left(\frac ar\right)^{2j}P_{2j-1}(\cos\theta)", 0, -3.15, 32, GRNc, 12)
        self.nar("For the outside, replace r over a to the l by a over r to the l plus one, and we recover the result of section 2.7. A series with coefficients fixed by the boundary conditions is unique. That gives a powerful trick. On the symmetry axis every Legendre polynomial equals one. So if we know the potential on the axis and expand it in powers, we have read off all the coefficients. The hemispheres give a third check. We already have the exact axis formula. Expand it in powers of a squared over r squared. Only the powers belonging to odd l appear. Attach the matching polynomials, and we have the potential everywhere outside.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 still(),
                 FadeIn(e2),
                 FadeIn(t),
                 still(),
                 FadeIn(e3),
                 FadeIn(e4),
                 still(),
                 [FadeIn(e5), Create(boxed(e5))])

    def sc12_inverse(self):
        h = H("3.3", "The expansion of 1/|x - x'|")
        e0 = E(r"\frac{1}{|\mathbf{x}-\mathbf{x}'|}=\sum_{l=0}^{\infty}\frac{r_<^l}{r_>^{l+1}}P_l(\cos\gamma)\qquad(3.38)", 2.5, 2.35, 38, GRNc, 8.4)
        t = E(r"r_<\ \text{is the smaller and }r_>\ \text{the larger of }|\mathbf{x}|\text{ and }|\mathbf{x}'|", 2.5, 1.2, 30, GREY_B, 8)
        e1 = E(r"\text{put }\mathbf{x}'\text{ on the }z\text{ axis:}\quad\frac{1}{|\mathbf{x}-\mathbf{x}'|}=\sum_l\left(A_lr^l+B_lr^{-(l+1)}\right)P_l(\cos\gamma)", 2.5, 0.2, 30, WHITE, 9)
        e2 = E(r"\text{field point on the axis:}\quad\frac{1}{(r^2+r'^2-2rr'\cos\gamma)^{1/2}}\to\frac{1}{|r-r'|}", 2.5, -1.1, 30, WHITE, 9)
        e3 = E(r"\frac{1}{|r-r'|}=\frac{1}{r_>}\sum_{l=0}^{\infty}\left(\frac{r_<}{r_>}\right)^l", 2.5, -2.3, 34, GLD, 8)
        t2 = E(r"\text{off the axis: multiply each term by }P_l(\cos\gamma).\ \text{Proved.}", 2.5, -3.4, 30, GRNc, 8.6)
        O = P2(-5.3, -1.6)
        xp = O + P2(0.6, 2.6)
        x = O + P2(2.6, 1.4)
        v = VGroup(arr(O, xp, GLD, 3), arr(O, x, EC, 3), DashedLine(x, xp, color=WHITE))
        labs = VGroup(lbl(r"\mathbf{x}'", xp + P2(0, 0.3), GLD), lbl(r"\mathbf{x}", x + P2(0.3, 0.1), EC),
                      lbl(r"\gamma", O + P2(0.55, 0.85)))
        arc = Arc(radius=0.65, start_angle=np.arctan2(1.4, 2.6), angle=np.arctan2(2.6, 0.6) - np.arctan2(1.4, 2.6), color=WHITE).shift(O)
        self.nar("An expansion of great importance is that of the potential of a unit point charge at x prime. It is a sum of Legendre polynomials in the cosine of the angle gamma between the two vectors. Here r less is the smaller of the two radii, and r greater the larger. To prove it, rotate the axes so that x prime lies along z. Away from the charge the potential then solves the Laplace equation with azimuthal symmetry, so it has the general form. Now put the field point on the axis. There the left side is simply one over the difference of the radii. That is a geometric series. Its coefficients are the ones we need, and off the axis we attach the polynomials.",
                 [FadeIn(h), FadeIn(v), FadeIn(labs), Create(arc)],
                 FadeIn(e0),
                 FadeIn(t),
                 still(),
                 still(),
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(t2))

    def sc13_ring(self):
        h = H("3.3", "Example: a charged ring")
        O = P2(-4.6, -1.8)
        a, b = 1.5, 1.6
        zax = VGroup(arr(O + DOWN * 1.0, O + UP * 4.7, GREY_B, 2), lbl("z", O + P2(0.3, 4.55)))
        ring = Ellipse(width=2 * a, height=0.7, color=GLD, stroke_width=6).move_to(O + UP * b)
        A = O + P2(-a, b)
        P = O + UP * 4.0
        tri = VGroup(DashedLine(O, A, color=WHITE), DashedLine(A, P, color=EC), Line(O + UP * b, A, color=GREY_B))
        al = Arc(radius=0.6, start_angle=PI / 2, angle=np.arctan2(a, b), color=BC).shift(O)
        labs = VGroup(lbl("a", O + P2(-a / 2, b + 0.3)), lbl("b", O + P2(0.25, b / 2)), lbl("c", O + P2(-a / 2 - 0.35, b / 2)),
                      lbl(r"\alpha", O + P2(-0.3, 0.85), BC), lbl("P", P + P2(0.3, 0.0)), lbl("q", O + P2(a + 0.35, b), GLD))
        e1 = E(r"\Phi(z=r)=\frac{1}{4\pi\epsilon_0}\frac{q}{(r^2+c^2-2cr\cos\alpha)^{1/2}}", 2.5, 2.35, 34, WHITE, 8)
        e2 = E(r"c^2=a^2+b^2,\qquad\alpha=\tan^{-1}(a/b)", 2.5, 1.1, 32, GREY_B, 8)
        e3 = E(r"r>c:\quad\Phi(z=r)=\frac{q}{4\pi\epsilon_0}\sum_l\frac{c^l}{r^{l+1}}P_l(\cos\alpha)", 2.5, -0.15, 32, WHITE, 8)
        e4 = E(r"r<c:\quad\Phi(z=r)=\frac{q}{4\pi\epsilon_0}\sum_l\frac{r^l}{c^{l+1}}P_l(\cos\alpha)", 2.5, -1.55, 32, WHITE, 8)
        e5 = E(r"\Phi(r,\theta)=\frac{q}{4\pi\epsilon_0}\sum_{l=0}^{\infty}\frac{r_<^l}{r_>^{l+1}}P_l(\cos\alpha)\,P_l(\cos\theta)", 2.5, -3.0, 34, GRNc, 8)
        self.nar("A second example: a total charge q spread uniformly on a ring of radius a, centred on the z axis at height b. On the axis every bit of the ring is the same distance away. That distance is the side of a triangle with the other side c, from the origin to the ring, and included angle alpha. So the axis potential is just Coulomb's law. It has exactly the form we just expanded. For r beyond c we expand in c over r. For r inside c we expand in r over c. Then multiply each term by P l of cosine theta, and we have the potential everywhere.",
                 [FadeIn(h), FadeIn(zax), Create(ring)],
                 [FadeIn(tri), Create(al), FadeIn(labs)],
                 [FadeIn(e2)],
                 FadeIn(e1),
                 still(),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(e5), Create(boxed(e5))])

    # ---------------------------------------------------------------- 3.4
    def sc14_cone(self):
        h = H("3.4", "Conical holes and sharp points")
        O = P2(-4.55, -2.4)
        bt = 0.6
        w1 = Line(O, O + 3.9 * P2(-np.sin(bt), np.cos(bt)), color=GREY_B, stroke_width=8)
        w2 = Line(O, O + 3.9 * P2(np.sin(bt), np.cos(bt)), color=GREY_B, stroke_width=8)
        zax = VGroup(arr(O, O + UP * 4.7, GREY_D, 2), lbl("z", O + P2(0.3, 4.55)))
        rim = DashedVMobject(Ellipse(width=2 * 2.6 * np.sin(bt), height=0.5, color=GREY_B).move_to(O + UP * 2.6 * np.cos(bt)), num_dashes=30)
        P = O + 3.2 * P2(np.sin(0.3), np.cos(0.3))
        r = arr(O, P, EC, 3)
        labs = VGroup(lbl("P", P + P2(0.25, 0.15)), lbl("r", O + P2(0.85, 2.0), EC), lbl(r"\beta", O + P2(-0.3, 1.25), GLD))
        arc = Arc(radius=0.9, start_angle=PI / 2, angle=bt, color=GLD).shift(O)
        e0 = E(r"0\le\theta\le\beta,\quad\Phi=0\ \text{on}\ \theta=\beta", 2.5, 2.4, 34, WHITE, 8)
        t1 = note("β < π/2: a deep conical hole.  β > π/2: the space around a pointed conductor", 2.5, 1.35, GLD, 23, 8.4)
        e1 = E(r"\xi=\tfrac12(1-x):\qquad\frac{d}{d\xi}\left[\xi(1-\xi)\frac{dP}{d\xi}\right]+\nu(\nu+1)P=0\qquad(3.39)", 2.5, 0.0, 32, WHITE, 8.6)
        e2 = E(r"P=\xi^\alpha\sum_ja_j\xi^j\ \Rightarrow\ \alpha=0,\quad\frac{a_{j+1}}{a_j}=\frac{(j-\nu)(j+\nu+1)}{(j+1)^2}\quad(3.40)", 2.5, -1.45, 30, WHITE, 8.6)
        e3 = E(r"P_\nu(\xi)=1+\frac{(-\nu)(\nu+1)}{1!\,1!}\,\xi+\frac{(-\nu)(-\nu+1)(\nu+1)(\nu+2)}{2!\,2!}\,\xi^2+\cdots\quad(3.41)", 2.3, -2.9, 30, GRNc, 9.2)
        self.nar("Next, a three dimensional version of the corner problem. The region runs over all azimuth, but theta only from zero to beta, bounded by a conducting cone at zero potential. For small beta this is a deep conical hole. For beta beyond a right angle it is the space around a sharp point. Solutions now need only be finite from cosine beta up to one, so l need not be an integer; call it nu. Since we want regularity at x equals one, expand about that point, using xi. The Legendre equation takes this form. A power series must start with a constant, and gives a simple recursion. Setting the first coefficient to one gives the series for the Legendre function of order nu.",
                 [FadeIn(h), FadeIn(zax), Create(w1), Create(w2)],
                 [FadeIn(rim), GrowArrow(r), Create(arc), FadeIn(labs), FadeIn(e0)],
                 FadeIn(t1),
                 still(),
                 still(),
                 still(),
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3))

    def sc15_pnu(self):
        h = H("3.4", "Legendre functions of order ν")
        e1 = E(r"{}_2F_1(a,b;c;z)=1+\frac{ab}{c}\frac{z}{1!}+\frac{a(a+1)b(b+1)}{c(c+1)}\frac{z^2}{2!}+\cdots", 0, 2.45, 30, WHITE, 12)
        e2 = E(r"P_\nu(x)={}_2F_1\!\left(-\nu,\,\nu+1;\,1;\,\frac{1-x}{2}\right)\qquad(3.42)", 0, 1.35, 34, GRNc, 12)
        g, c = plot(-6.0, -3.4, 6.2, 3.9, (-1, 1), (-1.1, 1.2), xt=[(-1, "-1"), (1, "1")], yt=[(1, "1")], xlab="x")
        cs = [curve(c, lambda x, n=n: Pnu(n, x), -0.9, 1, col, 3, 160, clip=(-1.1, 1.2)) for n, col in [(0.5, EC), (1.5, GLD), (3.5, GRNc)]]
        ls = VGroup(lbl(r"\nu=0.5", P2(1.25, -0.6), EC, 30), lbl(r"\nu=1.5", P2(1.25, -1.2), GLD, 30), lbl(r"\nu=3.5", P2(1.25, -1.8), GRNc, 30))
        t = note("regular at x = 1; singular at x = -1 unless ν is an integer. Larger ν: more zeros, first one nearer x = 1", 4.6, -2.8, GREY_B, 21, 4.6)
        e3 = E(r"\Phi_{\rm basic}=Ar^{\nu}P_\nu(\cos\theta),\qquad\nu>0", 4.6, -1.3, 28, WHITE, 4.6)
        self.nar("This is an example of the hypergeometric function, whose series looks like this. So the Legendre function of order nu is a hypergeometric function of one half of one minus x. For integer nu it reduces to the ordinary polynomial. Here it is for three values of nu. All start at one. They diverge at x equals minus one, which lies outside our region. As nu grows there are more zeros, and the first one moves toward x equals one. The basic solution is r to the nu times this function, with nu positive so it stays finite at the tip.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 still(),
                 [FadeIn(g), Create(cs[0]), Create(cs[1]), Create(cs[2]), FadeIn(ls)],
                 still(),
                 still(),
                 FadeIn(t),
                 FadeIn(e3))

    def sc16_conefields(self):
        h = H("3.4", "Fields near the tip")
        e1 = E(r"P_\nu(\cos\beta)=0\quad(3.43)\qquad\Rightarrow\quad\nu=\nu_1,\nu_2,\ldots", 0, 2.45, 34, GLD, 12)
        e2 = E(r"\Phi(r,\theta)=\sum_{k=1}^{\infty}A_kr^{\nu_k}P_{\nu_k}(\cos\theta)\qquad(3.44)", 0, 1.3, 34, WHITE, 12)
        e3 = E(r"r\to0:\qquad\Phi\simeq Ar^{\nu}P_\nu(\cos\theta),\quad\nu=\text{smallest root}\qquad(3.45)", 0, 0.15, 34, GRNc, 12)
        e4 = E(r"E_r\simeq-\nu Ar^{\nu-1}P_\nu(\cos\theta),\qquad E_\theta\simeq Ar^{\nu-1}\sin\theta\,P'_\nu(\cos\theta)", 0, -1.1, 34, WHITE, 12)
        e5 = E(r"\sigma(r)=-\epsilon_0E_\theta\big|_{\theta=\beta}\simeq-\epsilon_0Ar^{\nu-1}\sin\beta\,P'_\nu(\cos\beta)\qquad(3.46)", 0, -2.35, 34, GRNc, 12)
        t = E(r"\text{prime: derivative with respect to the argument. SI units. All scale as }r^{\nu-1}.", 0, -3.4, 29, GREY_B, 12.6)
        self.nar("The potential must vanish on the cone for every r. That is an eigenvalue condition on nu, with infinitely many roots. The full solution is a sum over them. As for the corner, near the origin the smallest root dominates. So the potential there is a single term. Differentiating gives the two field components. The surface charge density on the cone follows from the normal component. Everything varies as r to the nu minus one.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 FadeIn(e2),
                 still(),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(e5), Create(boxed(e5))],
                 FadeIn(t))

    def sc17_nuplot(self):
        h = H("3.4", "How ν depends on the opening angle")
        g, c = plot(-6.0, -3.0, 7.0, 5.2, (0, 180), (0, 4), xt=[(45, "45"), (90, "90"), (135, "135"), (180, "180")], yt=[(1, "1"), (2, "2"), (3, "3"), (4, "4")], xlab=r"\beta^\circ", ylab=r"\nu")
        bs = np.concatenate([np.linspace(33, 160, 60), np.linspace(163, 172, 4)])
        pts = [c(b, first_nu(np.radians(b))) for b in bs]
        ex = VMobject(color=EC, stroke_width=5).set_points_as_corners(pts)
        a1 = DashedVMobject(curve(c, lambda b: 2.405 / np.radians(b) - 0.5, 31, 130, GLD, 3, clip=(0, 4)), num_dashes=40)
        a2 = DashedVMobject(curve(c, lambda b: 1 / (2 * np.log(2 / (PI - np.radians(b)))), 100, 179.5, BC, 3, clip=(0, 1.5)), num_dashes=30)
        mark = Dot(c(90, 1), radius=0.09, color=WHITE)
        e1 = E(r"P_\nu(\cos\theta)\simeq J_0\!\left((2\nu+1)\sin\tfrac{\theta}{2}\right)\quad(3.47)", 4.2, 2.35, 28, WHITE, 5.4)
        e2 = E(r"J_0(2.405)=0\ \Rightarrow\ \nu\simeq\frac{2.405}{\beta}-\frac12\quad(3.48a)", 4.2, 1.1, 28, GLD, 5.4)
        e3 = E(r"\nu\simeq\left[2\ln\frac{2}{\pi-\beta}\right]^{-1}\quad(3.48b)", 4.2, 0.05, 30, BC, 5.4)
        t1 = note("β = 90°: a plane, ν = 1, uniform σ", 4.2, -1.1, WHITE, 22, 5.2)
        t2 = E(r"\pi-\beta=10^\circ:\ \nu\approx0.2;\quad\pi-\beta=1^\circ:\ \nu\approx0.1", 4.2, -2.15, 28, BC, 5.4)
        t3 = note("sharp point: fields grow almost like 1/r", 4.2, -3.2, GRNc, 22, 5.2)
        self.nar("This curve is the smallest root, computed from the series, against the opening angle beta. For small beta, nu is large. There the Legendre function is well approximated by the Bessel function J zero, met later in this video. Its first zero is at two point four zero five, which gives this simple estimate. So deep in a conical hole the fields are tiny, and hardly any charge sits there. At ninety degrees the cone is a plane, nu is one, and the charge density is uniform. Beyond that we have a point, nu drops below one, and the field is singular. As the point sharpens, nu falls to zero, but only logarithmically. Even a needle of one degree half angle has nu near one tenth. So fields near a sharp point grow almost as fast as one over r, the reason pointed lightning rods work so well.",
                 [FadeIn(h), FadeIn(g)],
                 cont(Create(ex), 3.5),
                 still(),
                 FadeIn(e1),
                 [FadeIn(e2), Create(a1)],
                 still(),
                 [FadeIn(mark), FadeIn(t1)],
                 still(),
                 [FadeIn(e3), Create(a2)],
                 FadeIn(t2),
                 FadeIn(t3))

    # ---------------------------------------------------------------- 3.5
    def sc18_assoc(self):
        h = H("3.5", "Associated Legendre functions")
        t = note("general problems vary with φ, so m ≠ 0. Finite on -1 ≤ x ≤ 1 needs integer l ≥ 0 and m = -l, ..., l", 0, 2.55, GLD, 23, 12.6)
        e1 = E(r"P_l^m(x)=(-1)^m(1-x^2)^{m/2}\,\frac{d^m}{dx^m}P_l(x)\qquad(3.49),\ m>0", 0, 1.5, 34, WHITE, 12)
        e2 = E(r"P_l^m(x)=\frac{(-1)^m}{2^l\,l!}(1-x^2)^{m/2}\,\frac{d^{l+m}}{dx^{l+m}}(x^2-1)^l\qquad(3.50)", 0, 0.25, 34, WHITE, 12)
        e3 = E(r"P_l^{-m}(x)=(-1)^m\,\frac{(l-m)!}{(l+m)!}\,P_l^m(x)\qquad(3.51)", 0, -1.1, 34, WHITE, 12)
        e4 = E(r"\int_{-1}^{1}P_{l'}^m(x)\,P_l^m(x)\,dx=\frac{2}{2l+1}\,\frac{(l+m)!}{(l-m)!}\,\delta_{l'l}\qquad(3.52)", 0, -2.6, 36, GRNc, 12)
        t2 = note("for fixed m, orthogonal in the index l", 0, -3.6, GREY_B, 22, 12)
        self.nar("So far the potential did not depend on phi. In general it does, and we need solutions of the generalized Legendre equation with m not zero. To stay finite on the whole interval, l must again be zero or a positive integer. And m can only take the integer values from minus l to l. For positive m the solution is obtained by differentiating the polynomial m times. Using Rodrigues' formula gives an expression valid for negative m too. Since the equation depends only on m squared, the functions for m and minus m are proportional. For each fixed m they are orthogonal in l, with this normalisation.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(t),
                 still(),
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 [FadeIn(e4), FadeIn(t2)])

    def sc19_ylm(self):
        h = H("3.5", "Spherical harmonics")
        e1 = E(r"Y_{lm}(\theta,\phi)=\sqrt{\frac{2l+1}{4\pi}\frac{(l-m)!}{(l+m)!}}\;P_l^m(\cos\theta)\,e^{im\phi}\qquad(3.53)", 0, 2.35, 36, GRNc, 12)
        e2 = E(r"Y_{l,-m}=(-1)^mY_{lm}^*\qquad(3.54)", 0, 1.0, 34, WHITE, 12)
        e3 = E(r"\int_0^{2\pi}d\phi\int_0^{\pi}\sin\theta\,d\theta\;Y_{l'm'}^*\,Y_{lm}=\delta_{l'l}\,\delta_{m'm}\qquad(3.55)", 0, -0.3, 34, WHITE, 12)
        e4 = E(r"\sum_{l=0}^{\infty}\sum_{m=-l}^{l}Y_{lm}^*(\theta',\phi')\,Y_{lm}(\theta,\phi)=\delta(\phi-\phi')\,\delta(\cos\theta-\cos\theta')\qquad(3.56)", 0, -1.85, 34, WHITE, 12.4)
        e5 = E(r"m=0:\qquad Y_{l0}=\sqrt{\frac{2l+1}{4\pi}}\,P_l(\cos\theta)\qquad(3.57)", 0, -3.3, 34, GLD, 12)
        self.nar("It is convenient to combine the two angle factors into one function on the sphere. The exponentials are orthogonal in m, and the associated functions are orthogonal in l. Their product, suitably normalised, is the spherical harmonic Y l m. A negative m is related to the positive one by complex conjugation and a sign. Over the whole sphere they are orthonormal. They are also complete, with a closure relation like the one of section 2.8. When m is zero, we get back the Legendre polynomial with a constant factor.",
                 [FadeIn(h)],
                 still(),
                 [FadeIn(e1), Create(boxed(e1))],
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 FadeIn(e5))

    def sc20_table(self):
        h = H("3.5", "The first sixteen, in shapes and formulae")
        rows = [
            [(0, 0, r"Y_{00}=\frac{1}{\sqrt{4\pi}}")],
            [(1, 1, r"Y_{11}=-\sqrt{\tfrac{3}{8\pi}}\sin\theta\,e^{i\phi}"), (1, 0, r"Y_{10}=\sqrt{\tfrac{3}{4\pi}}\cos\theta")],
            [(2, 2, r"Y_{22}=\tfrac14\sqrt{\tfrac{15}{2\pi}}\sin^2\theta\,e^{2i\phi}"), (2, 1, r"Y_{21}=-\sqrt{\tfrac{15}{8\pi}}\sin\theta\cos\theta\,e^{i\phi}"), (2, 0, r"Y_{20}=\sqrt{\tfrac{5}{4\pi}}\left(\tfrac32\cos^2\theta-\tfrac12\right)")],
            [(3, 3, r"Y_{33}=-\tfrac14\sqrt{\tfrac{35}{4\pi}}\sin^3\theta\,e^{3i\phi}"), (3, 2, r"Y_{32}=\tfrac14\sqrt{\tfrac{105}{2\pi}}\sin^2\theta\cos\theta\,e^{2i\phi}"), (3, 1, r"Y_{31}=-\tfrac14\sqrt{\tfrac{21}{4\pi}}\sin\theta(5\cos^2\theta-1)e^{i\phi}"), (3, 0, r"Y_{30}=\sqrt{\tfrac{7}{4\pi}}\left(\tfrac52\cos^3\theta-\tfrac32\cos\theta\right)")],
        ]
        groups = []
        for i, row in enumerate(rows):
            y = 2.15 - 1.65 * i
            g = VGroup()
            for k, (l, m, tex) in enumerate(row):
                cx = -5.2 + 3.45 * k
                g.add(ylm_shape(l, m, P2(cx, y + 0.22), 0.45, [WHITE, EC, GLD, GRNc][i]))
                g.add(E(tex, cx, y - 0.55, 24, WHITE, 3.1))
            groups.append(g)
        t = note("shapes: |Y|² against θ, vertical axis is z. Negative m follow from (3.54)", 3.6, 2.2, GREY_B, 22, 6)
        self.nar("Here are the first few, with a picture of the squared modulus against theta. For l equal to zero it is just a constant, a sphere. For l equal to one there are two: a torus shape for m one, and two lobes for m zero. For l equal to two there are three, with sine squared, sine times cosine, and the three cosine squared form. For l equal to three there are four, with more and more lobes. Larger m pushes the weight toward the equator.",
                 [FadeIn(h), FadeIn(t)],
                 FadeIn(groups[0]),
                 FadeIn(groups[1]),
                 FadeIn(groups[2]),
                 FadeIn(groups[3]),
                 still())

    def sc21_expand(self):
        h = H("3.5", "Expanding any function on the sphere")
        e1 = E(r"g(\theta,\phi)=\sum_{l=0}^{\infty}\sum_{m=-l}^{l}A_{lm}Y_{lm}(\theta,\phi)\qquad(3.58)", 0, 2.4, 34, GRNc, 12)
        e2 = E(r"A_{lm}=\int d\Omega\;Y_{lm}^*(\theta,\phi)\,g(\theta,\phi)", 0, 1.15, 34, WHITE, 12)
        e3 = E(r"g\big|_{\theta=0}=\sum_{l=0}^{\infty}\sqrt{\frac{2l+1}{4\pi}}\,A_{l0}\qquad(3.59)", 0, -0.15, 32, GLD, 12)
        e4 = E(r"A_{l0}=\sqrt{\frac{2l+1}{4\pi}}\int d\Omega\;P_l(\cos\theta)\,g(\theta,\phi)\qquad(3.60)", 0, -1.45, 32, GLD, 12)
        e5 = E(r"\Phi(r,\theta,\phi)=\sum_{l=0}^{\infty}\sum_{m=-l}^{l}\left[A_{lm}r^l+B_{lm}r^{-(l+1)}\right]Y_{lm}(\theta,\phi)\qquad(3.61)", 0, -2.95, 34, GRNc, 12)
        self.nar("Any function on the sphere can now be expanded in spherical harmonics. The coefficients are overlaps over solid angle. One special case is useful in the next section. At the north pole every harmonic with m not zero vanishes. So the value there involves only the m equal to zero coefficients. Those coefficients are overlaps with Legendre polynomials. Finally, the general solution of the Laplace equation in spherical coordinates is this. A potential given on a sphere fixes the coefficients through the same overlaps.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 still(),
                 still(),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(e5), Create(boxed(e5))],
                 still())

    # ---------------------------------------------------------------- 3.6
    def sc22_addition(self):
        h = H("3.6", "The addition theorem")
        O = P2(-5.2, -1.6)
        xp = O + P2(0.7, 2.7)
        x = O + P2(2.8, 1.5)
        ax = self._axes3(O, 0.85)
        v = VGroup(arr(O, xp, GLD, 3), arr(O, x, EC, 3))
        arc = Arc(radius=0.8, start_angle=np.arctan2(1.5, 2.8), angle=np.arctan2(2.7, 0.7) - np.arctan2(1.5, 2.8), color=WHITE).shift(O)
        labs = VGroup(lbl(r"\mathbf{x}'", xp + P2(0.3, 0.15), GLD), lbl(r"\mathbf{x}", x + P2(0.3, 0.15), EC), lbl(r"\gamma", O + P2(0.65, 0.95)))
        e1 = E(r"P_l(\cos\gamma)=\frac{4\pi}{2l+1}\sum_{m=-l}^{l}Y_{lm}^*(\theta',\phi')\,Y_{lm}(\theta,\phi)\qquad(3.62)", 2.3, 2.3, 34, GRNc, 9)
        e2 = E(r"\cos\gamma=\cos\theta\cos\theta'+\sin\theta\sin\theta'\cos(\phi-\phi')", 2.3, 1.1, 30, WHITE, 8.6)
        e3 = E(r"\text{fix }\mathbf{x}':\quad P_l(\cos\gamma)=\sum_{l'}\sum_{m}A_{l'm}(\theta',\phi')\,Y_{l'm}(\theta,\phi)\qquad(3.63)", 2.3, -0.1, 30, WHITE, 8.8)
        e4 = E(r"\text{with }\mathbf{x}'\text{ on the axis: }\ \nabla'^2P_l+\frac{l(l+1)}{r^2}P_l=0\qquad(3.64)", 2.3, -1.3, 30, GLD, 8.8)
        t = note("the Laplacian is unchanged by rotating the axes, so this still holds in the original frame", 2.3, -2.18, GREY_B, 22, 8.6)
        e5 = E(r"\Rightarrow\ P_l(\cos\gamma)=\sum_{m=-l}^{l}A_m(\theta',\phi')\,Y_{lm}(\theta,\phi)\qquad(3.65)", 2.3, -3.22, 31, GRNc, 8.8)
        self.nar("Now an important result called the addition theorem. Take two directions, with angles theta, phi and theta prime, phi prime, and an angle gamma between them. The theorem expresses P l of cosine gamma as a sum of products of harmonics, one for each direction. Cosine gamma itself is given by this formula. For the proof, hold x prime fixed, and expand in harmonics of theta and phi. Why should only a single order appear? Choose axes with x prime along z. Then gamma is the polar angle, and P l satisfies the equation for a harmonic of order l. The Laplacian does not care how the axes are rotated. So in the original frame too, the function is a combination of harmonics of order l only.",
                 [FadeIn(h), FadeIn(ax)],
                 [FadeIn(v), Create(arc), FadeIn(labs)],
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 still(),
                 still(),
                 FadeIn(e4),
                 FadeIn(t),
                 [FadeIn(e5), Create(boxed(e5))])

    def sc23_addproof(self):
        h = H("3.6", "Finding the coefficients, and consequences")
        e1 = E(r"A_m(\theta',\phi')=\int Y_{lm}^*(\theta,\phi)\,P_l(\cos\gamma)\,d\Omega\qquad(3.66)", 0, 2.45, 32, WHITE, 12)
        t = E(r"\text{read it as an }m'=0\text{ coefficient of }\sqrt{4\pi/(2l+1)}\,Y^*_{lm},\text{ expanded about the }x'\text{ axis, angles }(\gamma,\beta)", 0, 1.55, 28, GREY_B, 12.6)
        e2 = E(r"(3.59):\quad A_m=\frac{4\pi}{2l+1}\,Y_{lm}^*\big[\theta(\gamma,\beta),\phi(\gamma,\beta)\big]_{\gamma=0}=\frac{4\pi}{2l+1}\,Y_{lm}^*(\theta',\phi')\quad(3.67)", 0, 0.55, 30, WHITE, 12.6)
        e3 = E(r"P_l(\cos\gamma)=P_l(\cos\theta)P_l(\cos\theta')+2\sum_{m=1}^{l}\frac{(l-m)!}{(l+m)!}P_l^m(\cos\theta)P_l^m(\cos\theta')\cos m(\phi-\phi')\quad(3.68)", 0, -0.7, 30, GLD, 12.8)
        e4 = E(r"\gamma\to0:\qquad\sum_{m=-l}^{l}|Y_{lm}(\theta,\phi)|^2=\frac{2l+1}{4\pi}\qquad(3.69)", 0, -1.85, 32, WHITE, 12)
        e5 = E(r"\frac{1}{|\mathbf{x}-\mathbf{x}'|}=4\pi\sum_{l=0}^{\infty}\sum_{m=-l}^{l}\frac{1}{2l+1}\,\frac{r_<^l}{r_>^{l+1}}\,Y_{lm}^*(\theta',\phi')\,Y_{lm}(\theta,\phi)\qquad(3.70)", 0, -3.1, 32, GRNc, 12.6)
        self.nar("It remains to find the coefficients, which are overlaps of this form. Turn the viewpoint around. The same integral is an expansion coefficient of the conjugate harmonic, referred to the primed axis. Only one order is present, so the pole value formula gives it at once. At the pole, gamma zero, the direction is just theta prime, phi prime. That proves the theorem. It is often written with associated Legendre functions, as here. Letting gamma go to zero gives a sum rule for the squared harmonics. Most important, inserting the theorem into the point charge expansion separates the coordinates of source and field point completely. That is ideal for integrals over charge densities, at the price of a double sum.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 FadeIn(t),
                 FadeIn(e2),
                 still(),
                 still(),
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(e5), Create(boxed(e5))],
                 still())

    # ---------------------------------------------------------------- 3.7
    def sc24_cyl(self):
        h = H("3.7", "Cylindrical coordinates: Bessel's equation")
        O = P2(-5.2, -1.4)
        ax = self._axes3(O, 0.85)
        P = O + P2(1.5, 1.8)
        foot = O + P2(1.5, -0.55)
        g = VGroup(arr(O, P, EC, 3), DashedLine(O, foot, color=BC), DashedLine(P, foot, color=GLD), DashedLine(P, O + UP * 1.8, color=GREY_B))
        labs = VGroup(lbl(r"\rho", O + P2(0.7, 2.05)), lbl("z", O + P2(1.75, 0.55), GLD), lbl(r"\phi", O + P2(0.25, -0.55), BC), lbl("P", P + P2(0.25, 0.2)))
        e1 = E(r"\frac{\partial^2\Phi}{\partial\rho^2}+\frac1\rho\frac{\partial\Phi}{\partial\rho}+\frac{1}{\rho^2}\frac{\partial^2\Phi}{\partial\phi^2}+\frac{\partial^2\Phi}{\partial z^2}=0\qquad(3.71)", 2.4, 2.35, 34, WHITE, 8.8)
        e2 = E(r"\Phi=R(\rho)\,Q(\phi)\,Z(z)\qquad(3.72)", 2.4, 1.15, 32, GLD, 8)
        e3 = E(r"Z''-k^2Z=0\ \ (3.73),\qquad Q''+\nu^2Q=0\ \ (3.74)", 2.4, 0.05, 32, WHITE, 8.8)
        e4 = E(r"R''+\frac1\rho R'+\left(k^2-\frac{\nu^2}{\rho^2}\right)R=0\qquad(3.75)", 2.4, -1.15, 32, WHITE, 8)
        e5 = E(r"Z=e^{\pm kz},\qquad Q=e^{\pm i\nu\phi}\qquad(3.76)", 2.4, -2.3, 32, WHITE, 8)
        e6 = E(r"x=k\rho:\qquad R''+\frac1x R'+\left(1-\frac{\nu^2}{x^2}\right)R=0\qquad(3.77)", 2.4, -3.35, 32, GRNc, 8.4)
        self.nar("The third system is cylindrical coordinates: rho, phi and z. Here is the Laplace equation in them. Separate again into three factors. The z and phi equations are familiar. The radial one is new. The z and phi factors are exponentials. With the full circle, nu must be an integer, and for now we take k real and positive. Measuring the radius in units of one over k removes k from the radial equation. This is Bessel's equation, and its solutions are Bessel functions of order nu.",
                 [FadeIn(h), FadeIn(ax), FadeIn(g), FadeIn(labs)],
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 FadeIn(e5),
                 still(),
                 FadeIn(e6),
                 Create(boxed(e6)))

    def sc25_bessel(self):
        h = H("3.7", "The series and the other solutions")
        e1 = E(r"R=x^\alpha\sum_ja_jx^j\ (3.78):\quad\alpha=\pm\nu\ (3.79),\quad a_{2j}=-\frac{a_{2j-2}}{4j(j+\alpha)}\ (3.80)", 0, 2.45, 30, WHITE, 12.6)
        e2 = E(r"a_{2j}=\frac{(-1)^j\,\Gamma(\alpha+1)}{2^{2j}\,j!\,\Gamma(j+\alpha+1)}\,a_0\quad(3.81),\qquad a_0=\frac{1}{2^\alpha\Gamma(\alpha+1)}", 0, 1.4, 30, WHITE, 12)
        e3 = E(r"J_{\pm\nu}(x)=\left(\frac x2\right)^{\pm\nu}\sum_{j=0}^{\infty}\frac{(-1)^j}{j!\,\Gamma(j\pm\nu+1)}\left(\frac x2\right)^{2j}\qquad(3.82,\,3.83)", 0, 0.2, 32, GRNc, 12)
        e4 = E(r"\nu=m:\quad J_{-m}=(-1)^mJ_m\quad(3.84)\qquad\Rightarrow\quad N_\nu=\frac{J_\nu\cos\nu\pi-J_{-\nu}}{\sin\nu\pi}\quad(3.85)", 0, -1.05, 30, WHITE, 12.4)
        e5 = E(r"H_\nu^{(1,2)}=J_\nu\pm iN_\nu\qquad(3.86)", -3.4, -2.2, 32, WHITE, 5.6)
        e6 = E(r"\Omega_{\nu-1}+\Omega_{\nu+1}=\frac{2\nu}{x}\Omega_\nu\quad(3.87)", 3.3, -2.2, 30, GLD, 6.4)
        e7 = E(r"\Omega_{\nu-1}-\Omega_{\nu+1}=2\,\frac{d\Omega_\nu}{dx}\quad(3.88)", 3.3, -3.3, 30, GLD, 6.4)
        t = note("Ω stands for J, N or either Hankel function", -3.4, -3.3, GREY_B, 22, 6)
        self.nar("Solve it by a power series once more. The leading power is plus or minus nu, the odd coefficients vanish, and the even ones obey this recursion. It can be iterated, and there is a conventional choice of the first coefficient. The result is the two Bessel functions of the first kind, convergent for all x. When nu is not an integer they are independent. For integer m they are not: one is just plus or minus the other. So a second solution is needed, and it is customary to use the Neumann function N nu, for every nu. It stays independent in the integer limit, and involves a logarithm. Complex combinations of the two are the Hankel functions. All of these obey the same two recursion formulas, which can be checked from the series.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 FadeIn(e3),
                 still(),
                 still(),
                 FadeIn(e4),
                 still(),
                 still(),
                 FadeIn(e5),
                 [FadeIn(e6), FadeIn(e7), FadeIn(t)])

    def sc26_limits(self):
        h = H("3.7", "Shapes, limits and roots")
        g, c = plot(-6.4, -1.2, 6.2, 3.6, (0, 12), (-0.8, 1.1), yt=[(1, "1")], xlab="x")
        rts = VGroup(*[VGroup(DashedLine(c(x, 0), c(x, -0.52), color=GREY_B, stroke_width=2), lbl(s, c(x, -0.66), GREY_B, 26))
                       for x, s in [(2.405, "x_{01}"), (5.52, "x_{02}"), (8.654, "x_{03}")]])
        j0 = curve(c, lambda x: float(Jn(0, x)), 0, 12, EC, 4)
        j1 = curve(c, lambda x: float(Jn(1, x)), 0, 12, GLD, 4)
        j2 = curve(c, lambda x: float(Jn(2, x)), 0, 12, GRNc, 4)
        n0 = curve(c, lambda x: float(Y0(x)), 0.3, 12, BC, 3, clip=(-0.8, 1.1))
        ls = VGroup(lbl("J_0", c(0.9, 1.0), EC, 28), lbl("J_1", c(2.0, 0.72), GLD, 28), lbl("J_2", c(3.3, 0.62), GRNc, 28), lbl("N_0", c(0.9, -0.6), BC, 28))
        e1 = E(r"x\ll1:\ \ J_\nu\to\frac{1}{\Gamma(\nu+1)}\left(\frac x2\right)^\nu\ \ (3.89)", 3.6, 2.35, 28, WHITE, 6.4)
        e2 = E(r"N_0\to\frac2\pi\left[\ln\frac x2+0.5772\ldots\right],\ \ N_\nu\to-\frac{\Gamma(\nu)}{\pi}\left(\frac2x\right)^\nu\ (3.90)", 3.6, 1.15, 26, WHITE, 6.6)
        e3 = E(r"x\gg1,\nu:\ \ J_\nu\to\sqrt{\tfrac{2}{\pi x}}\cos\left(x-\tfrac{\nu\pi}{2}-\tfrac\pi4\right)", 3.6, -0.05, 28, GLD, 6.6)
        e4 = E(r"N_\nu\to\sqrt{\tfrac{2}{\pi x}}\sin\left(x-\tfrac{\nu\pi}{2}-\tfrac\pi4\right)\quad(3.91)", 3.6, -1.1, 28, GLD, 6.6)
        e5 = E(r"J_\nu(x_{\nu n})=0,\ \ n=1,2,3,\ldots\quad(3.92)", 3.6, -2.0, 28, GRNc, 6.4)
        tab = VGroup(E(r"\nu=0:\ \ 2.405,\ 5.520,\ 8.654", -3.4, -2.0, 28, EC, 6),
                     E(r"\nu=1:\ \ 3.832,\ 7.016,\ 10.173", -3.4, -2.65, 28, GLD, 6),
                     E(r"\nu=2:\ \ 5.136,\ 8.417,\ 11.620", -3.4, -3.3, 28, GRNc, 6))
        e6 = E(r"\text{large }n:\ \ x_{\nu n}\simeq n\pi+\left(\nu-\tfrac12\right)\frac\pi2", 3.6, -3.1, 30, WHITE, 6.4)
        self.nar("Here are the first Bessel functions, computed from their definitions. J zero starts at one. J one and J two start at zero, rising like a power of x. The Neumann function diverges at the origin. These small argument forms make that precise. For large argument both behave like damped cosines and sines. The change of behaviour happens where x is of order nu. So each Bessel function has infinitely many roots. We will mainly need the roots of J. Here are the first three for the lowest orders. For the higher roots of these orders, this asymptotic formula is already within about one per cent.",
                 [FadeIn(h), FadeIn(g), Create(j0), FadeIn(ls[0]), FadeIn(rts)],
                 still(),
                 [Create(j1), Create(j2), FadeIn(ls[1]), FadeIn(ls[2])],
                 [Create(n0), FadeIn(ls[3])],
                 [FadeIn(e1), FadeIn(e2)],
                 [FadeIn(e3), FadeIn(e4)],
                 still(),
                 FadeIn(e5),
                 still(),
                 FadeIn(tab),
                 FadeIn(e6))

    def sc27_besorth(self):
        h = H("3.7", "Orthogonality of Bessel functions")
        t = E(r"\text{show: }\sqrt\rho\,J_\nu(x_{\nu n}\rho/a),\ n=1,2,\ldots,\text{ are orthogonal on }0\le\rho\le a,\ \text{for fixed }\nu\ge0", 0, 2.6, 30, GLD, 12.6)
        e1 = E(r"\frac1\rho\frac{d}{d\rho}\left[\rho\,\frac{dJ_\nu(x_{\nu n}\rho/a)}{d\rho}\right]+\left(\frac{x_{\nu n}^2}{a^2}-\frac{\nu^2}{\rho^2}\right)J_\nu\!\left(x_{\nu n}\frac\rho a\right)=0\qquad(3.93)", 0, 1.55, 30, WHITE, 12.4)
        t2 = E(r"\text{multiply by }\rho\,J_\nu(x_{\nu n'}\rho/a),\text{ integrate, integrate by parts: the end terms vanish}", 0, 0.5, 29, GREY_B, 12.6)
        e2 = E(r"-\int_0^a\rho\,\frac{dJ_{n'}}{d\rho}\frac{dJ_n}{d\rho}\,d\rho+\int_0^a\left(\frac{x_{\nu n}^2}{a^2}-\frac{\nu^2}{\rho^2}\right)\rho\,J_{n'}J_n\,d\rho=0", 0, -0.55, 32, WHITE, 12)
        e3 = E(r"\text{swap }n,n'\text{ and subtract:}\quad(x_{\nu n}^2-x_{\nu n'}^2)\int_0^a\rho\,J_{n'}J_n\,d\rho=0\qquad(3.94)", 0, -1.9, 32, GLD, 12)
        e4 = E(r"\int_0^a\rho\,J_\nu\!\left(x_{\nu n'}\frac\rho a\right)J_\nu\!\left(x_{\nu n}\frac\rho a\right)d\rho=\frac{a^2}{2}\left[J_{\nu+1}(x_{\nu n})\right]^2\delta_{n'n}\qquad(3.95)", 0, -3.2, 34, GRNc, 12.4)
        self.nar("In what sense are Bessel functions orthogonal? Keep the order fixed, and use different roots to rescale the argument. Start from the differential equation for one of them. Multiply by rho times a second one, and integrate from zero to a. Integrating by parts, the end terms vanish, because both functions are zero at rho equals a. Write the same equation with the two indices swapped, and subtract. Different roots therefore give orthogonal functions, with weight rho. The differential equation and the recursion formulas then give the normalisation.",
                 [FadeIn(h), FadeIn(t)],
                 still(),
                 FadeIn(e1),
                 FadeIn(t2),
                 FadeIn(e2),
                 FadeIn(e3),
                 still(),
                 [FadeIn(e4), Create(boxed(e4))])

    def sc28_fb(self):
        h = H("3.7", "Fourier-Bessel and other series")
        e1 = E(r"f(\rho)=\sum_{n=1}^{\infty}A_{\nu n}J_\nu\!\left(x_{\nu n}\frac\rho a\right)\qquad(3.96)", -3.3, 2.35, 32, GRNc, 6.6)
        e2 = E(r"A_{\nu n}=\frac{2}{a^2J_{\nu+1}^2(x_{\nu n})}\int_0^a\rho f(\rho)J_\nu\!\left(\frac{x_{\nu n}\rho}{a}\right)d\rho\quad(3.97)", 3.4, 2.35, 30, GRNc, 6.6)
        g, c = plot(-6.2, -2.7, 5.6, 3.6, (0, 1), (0, 1.5), xt=[(1, "a")], yt=[(1, "1")], xlab=r"\rho")
        roots = []
        xs_ = np.linspace(0.5, 100, 4000)
        v = Jn(0, xs_)
        for i in range(len(xs_) - 1):
            if v[i] * v[i + 1] < 0:
                roots.append(xs_[i] - v[i] * (xs_[i + 1] - xs_[i]) / (v[i + 1] - v[i]))

        def part(N):
            r = np.array(roots[:N])
            coef = 2 / (r * Jn(1, r))
            return curve(c, lambda s: float(np.sum(coef * Jn(0, r * s))), 0, 1, GLD, 3, 250)

        flat = Line(c(0, 1), c(1, 1), color=WHITE, stroke_width=3)
        cur = part(1)
        t = note("assumes completeness. Derived for ν ≥ 0, holds for ν ≥ -1. Suited to functions that vanish at ρ = a", 3.3, 0.6, WHITE, 22, 6.4)
        t2 = E(r"\begin{array}{c}\text{another set: roots }y_{\nu n}\text{ of }J'_\nu(x)=0,\\ \text{or of }\rho J'_\nu+\lambda J_\nu=0\text{ at the end;}\\ \text{good for zero slope at }\rho=a\end{array}", 3.3, -0.9, 28, GLD, 6.4)
        e3 = E(r"\text{Neumann: }\sum a_nJ_{\nu+n}(z)\qquad\text{Kapteyn: }\sum a_nJ_{\nu+n}\big((\nu+n)z\big)", 3.3, -2.3, 26, GREY_B, 6.6)
        e4 = E(r"\text{Schl\"omilch: }\sum a_nJ_\nu(nx)", 3.3, -3.1, 26, GREY_B, 6.6)
        self.nar("Assuming the set is complete, a function on the interval expands in a Fourier Bessel series. The coefficients follow from the normalisation. As a test, expand the constant one with J zero. Every term vanishes at the edge, yet inside the sum approaches one. It is suited to functions that vanish at rho equals a, as for Dirichlet conditions on a cylinder. Other choices of roots also give orthogonal sets, useful for instance when the slope vanishes at the edge. There are also other kinds of Bessel series, which appear in orbital motion and radiation problems.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(e2),
                 [FadeIn(g), Create(flat), Create(cur)],
                 [Transform(cur, part(4))],
                 [Transform(cur, part(25)), FadeIn(t)],
                 FadeIn(t2),
                 [FadeIn(e3), FadeIn(e4)])

    def sc29_modified(self):
        h = H("3.7", "Modified Bessel functions")
        t = note("choose -k² instead: Z = sin kz or cos kz", 0, 2.6, GLD, 24, 12)
        e1 = E(r"R''+\frac1\rho R'-\left(k^2+\frac{\nu^2}{\rho^2}\right)R=0\ (3.98)\qquad x=k\rho:\ R''+\frac1xR'-\left(1+\frac{\nu^2}{x^2}\right)R=0\ (3.99)", 0, 1.7, 30, WHITE, 12.6)
        e2 = E(r"I_\nu(x)=i^{-\nu}J_\nu(ix)\quad(3.100),\qquad K_\nu(x)=\frac\pi2\,i^{\nu+1}H_\nu^{(1)}(ix)\quad(3.101)", 0, 0.6, 30, GRNc, 12)
        g, c = plot(-6.2, -3.3, 5.0, 3.0, (0, 3), (0, 5), xt=[(1, "1"), (2, "2"), (3, "3")], xlab="x")
        ci = curve(c, lambda x: float(In0(x)), 0, 3, EC, 4, clip=(0, 5))
        ck = curve(c, lambda x: float(K0(x)), 0.02, 3, BC, 4, 120, clip=(0, 5))
        ls = VGroup(lbl("I_0", c(2.4, 3.8), EC, 30), lbl("K_0", c(0.55, 2.2), BC, 30))
        e3 = E(r"x\ll1:\ I_\nu\to\frac{(x/2)^\nu}{\Gamma(\nu+1)}\quad(3.102)", 2.9, -0.55, 28, WHITE, 7)
        e4 = E(r"K_0\to-\left[\ln\frac x2+0.5772\ldots\right],\quad K_\nu\to\frac{\Gamma(\nu)}{2}\left(\frac2x\right)^\nu\ (3.103)", 2.9, -1.6, 28, WHITE, 7.4)
        e5 = E(r"x\gg1:\ I_\nu\to\frac{e^x}{\sqrt{2\pi x}}\left[1+O\!\left(\tfrac1x\right)\right]\quad(3.104)", 2.9, -2.6, 28, GLD, 7)
        e6 = E(r"K_\nu\to\sqrt{\frac{\pi}{2x}}\,e^{-x}\left[1+O\!\left(\tfrac1x\right)\right]", 2.9, -3.5, 28, GLD, 7)
        self.nar("Before leaving, note the other sign of the separation constant. Then the z dependence oscillates, and the radial equation changes sign in one term. Its solutions are Bessel functions of imaginary argument, the modified Bessel functions I and K, both real. They do not oscillate. I is regular at the origin and grows. K diverges at the origin and decays. These are their forms for small argument. And these for large argument, growing and decaying exponentials.",
                 [FadeIn(h), FadeIn(t)],
                 FadeIn(e1),
                 FadeIn(e2),
                 [FadeIn(g)],
                 [Create(ci), FadeIn(ls[0])],
                 [Create(ck), FadeIn(ls[1])],
                 [FadeIn(e3), FadeIn(e4)],
                 [FadeIn(e5), FadeIn(e6)])

    # ---------------------------------------------------------------- 3.8
    def _can(self, O, a, L):
        top = Ellipse(width=2 * a, height=0.55, color=GLD, stroke_width=5).set_fill(GLD, 0.4).move_to(O + UP * L)
        bot = Ellipse(width=2 * a, height=0.55, color=GREY_B).move_to(O)
        sides = VGroup(Line(O + LEFT * a, O + P2(-a, L), color=GREY_B), Line(O + RIGHT * a, O + P2(a, L), color=GREY_B))
        labs = VGroup(lbl("a", O + P2(a / 2, -0.55), GLD), lbl("L", O + P2(a + 0.35, L / 2), GLD),
                      lbl(r"\Phi=V(\rho,\phi)", O + P2(0, L + 0.65), GLD, 30), lbl(r"\Phi=0", O + P2(-a - 0.65, L / 2), EC, 28))
        return VGroup(sides, bot, top, labs)

    def sc30_cylinder(self):
        h = H("3.8", "A cylinder with a given top")
        can = self._can(P2(-4.6, -1.9), 1.2, 3.4)
        e1 = E(r"Q=A\sin m\phi+B\cos m\phi,\qquad Z=\sinh kz", 2.7, 2.4, 30, WHITE, 8)
        e2 = E(r"R=CJ_m(k\rho)+DN_m(k\rho),\qquad\text{finite at }\rho=0:\ D=0", 2.7, 1.3, 30, WHITE, 8.4)
        e3 = E(r"\Phi=0\ \text{at}\ \rho=a:\qquad k_{mn}=\frac{x_{mn}}{a},\ \ n=1,2,3,\ldots", 2.7, 0.15, 32, GLD, 8.4)
        e4 = E(r"\Phi=\sum_{m=0}^{\infty}\sum_{n=1}^{\infty}J_m(k_{mn}\rho)\sinh(k_{mn}z)\,(A_{mn}\sin m\phi+B_{mn}\cos m\phi)\quad(3.105a)", 2.3, -1.2, 30, GRNc, 8.8)
        e5 = E(r"V(\rho,\phi)=\sum_{m,n}\sinh(k_{mn}L)\,J_m(k_{mn}\rho)\,(A_{mn}\sin m\phi+B_{mn}\cos m\phi)", 2.4, -2.6, 30, WHITE, 8.8)
        self.nar("Now use these functions. A cylinder of radius a and height L has zero potential on its side and bottom, and a given potential on the top. We want the potential inside. Single valuedness makes m an integer, and vanishing at z equals zero selects the hyperbolic sine. The radial factor must be finite on the axis, which rules out the Neumann function. Vanishing on the side wall fixes k: k a must be a root of J m. Putting these together gives the general solution. At the top it must equal the given potential.",
                 [FadeIn(h), FadeIn(can)],
                 still(),
                 FadeIn(e1),
                 FadeIn(e2),
                 still(),
                 FadeIn(e3),
                 [FadeIn(e4), Create(boxed(e4))],
                 FadeIn(e5))

    def sc31_cylcoef(self):
        h = H("3.8", "The coefficients, and an example")
        e1 = E(r"A_{mn}=\frac{2\,{\rm cosech}(k_{mn}L)}{\pi a^2J_{m+1}^2(k_{mn}a)}\int_0^{2\pi}d\phi\int_0^ad\rho\,\rho\,V(\rho,\phi)\,J_m(k_{mn}\rho)\sin m\phi", 0, 2.4, 30, WHITE, 12.4)
        e2 = E(r"B_{mn}=\text{same with }\cos m\phi\qquad(3.105b);\quad m=0:\ \text{use }\tfrac12B_{0n}", 0, 1.45, 30, GLD, 12)
        can = self._can(P2(-4.6, -3.1), 1.2, 2.6)

        def phi(X_, Z_):
            r = (X_ - 1.4) / 2.8
            z = (Z_ + 3.2) / 2.8
            tot = 0
            rts = [2.4048, 5.5201, 8.6537, 11.7915, 14.9309, 18.0711, 21.2116, 24.3525, 27.4935, 30.6346]
            zc = np.clip(z, 0, 1)
            for x in rts:
                ratio = np.exp(x * (zc - 1)) * (1 - np.exp(-2 * x * zc)) / (1 - np.exp(-2 * x))
                tot = tot + 2 / (x * Jn(1, x)) * Jn(0, x * np.abs(r)) * ratio
            return tot

        frame = Rectangle(width=5.6, height=2.8, color=GREY_B).move_to(P2(1.4, -1.8))
        eq = contours(phi, [0.05, 0.1, 0.2, 0.35, 0.55, 0.75], (-1.4, 4.2), (-3.2, -0.4), n=70, w=2.5)
        axis = DashedLine(P2(1.4, -3.3), P2(1.4, -0.3), color=GREY_D)
        t = note("example: V constant on top, L = a; cross-section through the axis, 10 terms", 1.6, -3.55, GREY_B, 20, 12)
        t2 = note("side wall given instead, ends at zero: a different expansion (Problem 3.9)", 0, 0.6, GREY_B, 21, 13)
        self.nar("This is a Fourier series in phi and a Fourier Bessel series in rho. So the coefficients come from the two orthogonality rules, divided by the hyperbolic sine at L. For m equal to zero, take half of B zero n, as in any Fourier series. Here is an example with a constant potential on the top, in a section through the axis. The form of the series was dictated by zero potential on the bottom and side. Other boundary conditions lead to other expansions.",
                 [FadeIn(h), FadeIn(e1)],
                 still(),
                 FadeIn(e2),
                 [FadeIn(can), FadeIn(frame), FadeIn(axis), FadeIn(t), Create(eq)],
                 still(),
                 FadeIn(t2))

    def sc32_infinite(self):
        h = H("3.8", "From a series to an integral")
        e1 = E(r"a\to\infty,\ \ \Phi\to0\ \text{as}\ z\to\infty:\quad\Phi=\sum_{m=0}^{\infty}\int_0^{\infty}dk\,e^{-kz}J_m(k\rho)\,[A_m(k)\sin m\phi+B_m(k)\cos m\phi]\ (3.106)", 0, 2.4, 28, GRNc, 12.8)
        e2 = E(r"V(\rho,\phi)=\sum_{m=0}^{\infty}\int_0^{\infty}dk\,J_m(k\rho)\,[A_m(k)\sin m\phi+B_m(k)\cos m\phi]", 0, 1.3, 30, WHITE, 12)
        e3 = E(r"\frac1\pi\int_0^{2\pi}V(\rho,\phi)\begin{Bmatrix}\sin m\phi\\ \cos m\phi\end{Bmatrix}d\phi=\int_0^{\infty}J_m(k'\rho)\begin{Bmatrix}A_m(k')\\ B_m(k')\end{Bmatrix}dk'\qquad(3.107)", 0, 0.05, 30, WHITE, 12.4)
        e4 = E(r"\int_0^{\infty}x\,J_m(kx)\,J_m(k'x)\,dx=\frac1k\,\delta(k'-k)\qquad(3.108)", 0, -1.3, 34, GLD, 12)
        e5 = E(r"\begin{Bmatrix}A_m(k)\\ B_m(k)\end{Bmatrix}=\frac{k}{\pi}\int_0^{\infty}d\rho\,\rho\int_0^{2\pi}d\phi\,V(\rho,\phi)\,J_m(k\rho)\begin{Bmatrix}\sin m\phi\\ \cos m\phi\end{Bmatrix}\qquad(3.109)", 0, -2.75, 32, GRNc, 12.4)
        t = note("as usual, use ½B₀(k) in the series for m = 0", 0, -3.75, GREY_B, 20, 12)
        self.nar("If the radius goes to infinity, the Fourier Bessel series becomes an integral, just as a Fourier series becomes a Fourier integral. Take the upper half space, with a potential that dies away upward. Each piece now decays exponentially in z. If the potential is given on the whole plane, it must equal this at z equals zero. The phi dependence is an ordinary Fourier series, which isolates one m at a time. What is left is a Hankel transform. It is inverted using this integral relation for Bessel functions. The coefficients are then integrals over the whole plane.",
                 [FadeIn(h)],
                 still(),
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 still(),
                 FadeIn(e4),
                 [FadeIn(e5), Create(boxed(e5)), FadeIn(t)])

    def sc33_sphbessel(self):
        h = H("3.8", "Spherical Bessel functions")
        e1 = E(r"A(x)=\int_0^{\infty}\tilde A(k)J_\nu(kx)\,dk,\qquad\tilde A(k)=k\int_0^{\infty}xA(x)J_\nu(kx)\,dx\qquad(3.110)", 0, 2.4, 30, WHITE, 12.4)
        t = E(r"\text{for Re }\nu>-1\text{ the }J_\nu(kx)\text{ form a complete orthogonal set on }0<x<\infty", 0, 1.45, 29, GREY_B, 12)
        e2 = E(r"j_l(z)=\sqrt{\frac{\pi}{2z}}\,J_{l+1/2}(z)\qquad(3.111)", 0, 0.45, 34, GRNc, 12)
        e3 = E(r"\int_0^{\infty}r^2\,j_l(kr)\,j_l(k'r)\,dr=\frac{\pi}{2k^2}\,\delta(k-k')\qquad(3.112)", 0, -0.85, 34, WHITE, 12)
        e4 = E(r"A(r)=\int_0^{\infty}\tilde A(k)\,j_l(kr)\,dk,\qquad\tilde A(k)=\frac{2k^2}{\pi}\int_0^{\infty}r^2A(r)\,j_l(kr)\,dr\qquad(3.113)", 0, -2.2, 32, GRNc, 12.4)
        t2 = note("completeness has the same form with r and k exchanged. Used for current decay in conductors and magnetic diffusion", 0, -3.4, GLD, 22, 12.6)
        self.nar("More generally, Bessel functions of fixed order form a complete orthogonal set on the half line, with a matching transform pair. An important case arises in spherical coordinates. The spherical Bessel functions are Bessel functions of half integer order, divided by the square root of the argument. Their details belong to chapter nine. The orthogonality relation then takes this form. And there is a corresponding expansion for each l. It is useful for time dependent diffusion problems, where symmetry leaves only one or a few values of l.",
                 [FadeIn(h), FadeIn(e1)],
                 FadeIn(t),
                 FadeIn(e2),
                 still(),
                 FadeIn(e3),
                 FadeIn(e4),
                 FadeIn(t2))

    def sc34_recap(self):
        h = ttl("Part 2 in one screen")
        rows = VGroup(
            pill("3.1, 3.2 separate in r, θ, φ; Legendre polynomials", EC, 10.0),
            pill("3.3, 3.4 boundary data fix the series; points give singular fields", GLD, 10.0),
            pill("3.5, 3.6 spherical harmonics and the addition theorem", GRNc, 10.0),
            pill("3.7, 3.8 cylinders: Bessel functions and Fourier-Bessel series", REDc, 10.0),
        ).arrange(DOWN, buff=0.35).move_to(P2(0, -0.3))
        rows = with_icons(rows, ["legendre", "spike", "laplace", "bessel"])
        self.nar("In spherical coordinates the angle equation forced integer l, and gave the Legendre polynomials. Boundary values, or just the potential on the axis, fix the whole series, and cones showed how points concentrate fields. With azimuthal dependence the spherical harmonics take over, and the addition theorem separates source from field. In cylinders the radial functions are Bessel functions. Next we turn to the multipole expansion.",
                 [FadeIn(h), FadeIn(rows[0])],
                 FadeIn(rows[1]),
                 FadeIn(rows[2]),
                 FadeIn(rows[3]),
                 still())

    def sc35_end(self):
        self.end_card("Topic 6", "Electric multipole expansion")
