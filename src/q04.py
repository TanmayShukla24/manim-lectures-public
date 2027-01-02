from qhelp_E import *
from three_d import ThreeD
from omega import Omega, bubble
from up3d_A import *


def cpot(chs, eps=1e-4):
    def f(X, Y):
        s = 0
        for (x, y), q in chs:
            s = s - q * np.log((X - x) ** 2 + (Y - y) ** 2 + eps)
        return s

    return f


def flines(charges, src, n, inside, col=EC, sgn=1, h=0.035, w=2.5, box=(6.9, 3.0), pw=3, r0=0.14, phase=0.0):
    pos = [p for p, q in charges]
    starts = [(pos[src] + r0 * P2(np.cos(a), np.sin(a)), sgn) for a in np.linspace(0, TAU, n, endpoint=False) + phase]
    return lines_vm(trace_lines(charges, starts, inside, h=h, box=box, pw=pw), col, w, every=3)


def disk(c, r, col=GREY_B):
    return Circle(radius=r, color=col, stroke_width=4).set_fill(GREY_D, 0.45).move_to(c)


class Q04(ThreeD, ThreeDScene, PH):
    def clear(self, rt=0.8):
        super().clear(rt)
        cam3(self, 0, -90)

    def sc00_title(self):
        self.title_card("Practice questions, Topic 4", "The method of images")

    # ------------------------------------------------------------ Q19
    def _plane19(self):
        px, cy = -3.9, -0.2
        d = 1.6
        cq, ci = P2(px + d, cy), P2(px - d, cy)
        plane = Line(P2(px, -2.9), P2(px, 2.4), color=GREY_B, stroke_width=8)
        return px, cy, d, cq, ci, plane

    def sc01_q19ask(self):
        h = ttl("A charge and a grounded plane")
        px, cy, d, cq, ci, plane = self._plane19()
        q = chg(cq, 1)
        ql = lbl("q", cq + UP * 0.5)
        dim = VGroup(DoubleArrow(P2(px, -1.4), P2(cq[0], -1.4), buff=0, color=GLD, stroke_width=3, tip_length=0.16), lbl("d", P2(px + d / 2, -1.8), GLD))
        g0 = lbl(r"\Phi=0", P2(px - 0.7, 2.3), PHI)
        a1 = Tn("A point charge q is at distance d from a grounded conducting plane.")
        a2 = Tn("(a) Find the induced surface charge density and the total induced charge.")
        a3 = Tn("(b) Get the force by integrating the outward pull, sigma squared over 2 epsilon nought, over the plane.")
        a4 = Tn("(c) Find the work needed to remove q to infinity.")
        a5 = Tn("Explain why it is not the interaction energy of q with its image.", GLD)
        stack(a1, a2, a3, a4, a5)
        self.nar("The first question is the classic plane problem, pushed all the way to energies. A point charge q sits at distance d from a grounded conducting plane. Part a asks for the induced surface charge and its total. Part b asks for the force, but from the surface charge itself, not from the image. Part c asks for the work needed to pull the charge away to infinity. And there is a trap: that work is not the energy of the charge with its image.",
                 [FadeIn(h), Create(plane), FadeIn(a1), FadeIn(q), FadeIn(ql), FadeIn(dim)],
                 FadeIn(g0),
                 FadeIn(a2),
                 FadeIn(a3),
                 FadeIn(a4),
                 FadeIn(a5))

    def sc02_q19sigma(self):
        cam3(self, 0, -90, -3.5, -0.2)
        h = self.fix(ttl("(a)  The induced charge"))
        d = 1.5
        cq, ci = V3(d), V3(-d)
        q, qi = charge(cq, 1, 0.2), charge(ci, -1, 0.2)
        sq = [V3(0, -2.4, -2.4), V3(0, 2.2, -2.4), V3(0, 2.2, 2.4), V3(0, -2.4, 2.4), V3(0, -2.4, -2.4)]
        plane = VGroup(surf(lambda u, v: V3(0, u, v), (-2.4, 2.2), (-2.4, 2.4), (10, 10), GREY_B, 0.3),
                       path([V3(0, -2.6, 0), V3(0, 2.4, 0)], GREY_B, 7), path(sq, GREY_B, 2))
        ch = [(P2(d, 0), 1), (P2(-d, 0), -1)]

        def flat(src, sgn, inside):
            pos = [p for p, s in ch]
            starts = [(pos[src] + 0.14 * P2(np.cos(a), np.sin(a)), sgn) for a in np.linspace(0, TAU, 18, endpoint=False)]
            g = VGroup()
            for tr in trace_lines(ch, starts, inside, h=0.04, box=(2.7, 2.4)):
                if len(tr) > 4:
                    g.add(path([p for p in tr[::4]] + [tr[-1]], BLUEc if sgn > 0 else "#FF6B6B", 2.4, 4, 1.0 if sgn > 0 else 0.4))
            return g

        right = flat(0, 1, lambda p: 0.03 < p[0])
        left = flat(1, -1, lambda p: p[0] < -0.03)
        key = self.fix(Tn("Key idea: a charge minus q at the mirror point gives zero potential on the whole plane.", GLD))
        e1 = self.fix(Mq(r"\Phi=\frac{q}{4\pi\epsilon_0}\Big(\frac1{r_+}-\frac1{r_-}\Big),\quad r_\pm=\sqrt{(x\mp d)^2+\rho^2}"))
        e2 = self.fix(Mq(r"\sigma=\epsilon_0E_n=-\epsilon_0\frac{\partial\Phi}{\partial x}\Big|_{x=0}"))
        e3 = self.fix(Mq(r"\sigma(\rho)=-\frac{q}{2\pi}\,\frac{d}{(\rho^2+d^2)^{3/2}}", GRNc, 36))
        e4 = self.fix(Mq(r"Q=\int_0^\infty\sigma\,2\pi\rho\,d\rho=-qd\left[-\frac{1}{\sqrt{\rho^2+d^2}}\right]_0^\infty"))
        e5 = self.fix(Mq(r"Q_{\rm induced}=-q", GRNc, 38))
        stack(key, e1, e2, e3, e4, e5, buff=0.33)
        b1, b2 = self.fix(boxed(e3)), self.fix(boxed(e5))

        def bump(y, z):
            return (d * d / (d * d + y * y + z * z)) ** 1.5

        def dcol(p):
            v = -p[0] / 1.7
            return mix(BASE, BLUEc, v * 1.15), 0.45 + 0.5 * v

        dens = surf(lambda u, v: V3(-1.7 * bump(u, v), u, v), (-2.4, 2.2), (-2.4, 2.4), (22, 22), colfn=dcol)
        dens.important = True
        ring = path([V3(-1.7 * bump(1.0, 0) - 0.02, np.cos(t), np.sin(t)) for t in np.linspace(0, TAU, 61)], GLD, 6, 4)
        sl = self.fix(note("height: size of the induced density", -3.6, -3.4, BLUEc, 20, 7.0))
        self.nar("Replace the conductor by a charge minus q at the mirror point. Every point of the plane is equally far from both, so the potential there is zero. In front of the plane the field is the true field. The surface charge is epsilon nought times the normal component of the field at the surface. Differentiating, both charges contribute equally. The density is negative, peaks right under the charge, and falls off like one over rho cubed at large distance. Drawn over the plane as a height, it looks like this. Now integrate over rings of area two pi rho d rho. The integral is elementary, and the total induced charge is exactly minus q.",
                 [FadeIn(h), FadeIn(plane), FadeIn(q), FadeIn(key), FadeIn(qi)],
                 [cont(Create(right, lag_ratio=0.0), 3.0), FadeIn(left)],
                 [FadeIn(e1)] + self.go(3.5, 68, -55),
                 FadeIn(e2),
                 [FadeIn(e3), Create(b1)],
                 self.go(3.5, 72, -75),
                 [FadeOut(left), FadeOut(qi), FadeOut(right), FadeOut(plane), FadeIn(dens), FadeIn(sl)] + self.go(3.5, 68, -122),
                 [FadeIn(ring), FadeIn(e4)],
                 [FadeIn(e5), Create(b2)] + self.go(3.0, 55, -108))

    def sc03_q19force(self):
        cam3(self, 68, -90, -3.9, -1.25)
        h = self.fix(ttl("(b)  Force from the surface charge"))
        d, H_ = 1.2, 1.4

        def hz(r):
            return H_ / (1 + (r / d) ** 2) ** 3

        def sheet(k):
            return lambda r, t: V3(r * np.cos(t), r * np.sin(t), k * hz(r))

        def col(k):
            def f(p):
                r = np.hypot(p[0], p[1])
                v = hz(r) / H_ * k
                return mix("#2a3142", BLUEc, v ** 0.5 * 1.15), 0.75
            return f

        flatp = surf(sheet(0.0), (0.01, 2.6), (0, TAU), (13, 32), colfn=col(0))
        bump = surf(sheet(1.0), (0.01, 2.6), (0, TAU), (13, 32), colfn=col(1))
        bump.important = True
        q = charge(V3(0, 0, 2.7), 1, 0.2)
        ql = lab(self, "q", V3(0.45, 0, 2.75))
        R = ValueTracker(0.9)
        ring = always_redraw(lambda: path([V3(R.get_value() * np.cos(t), R.get_value() * np.sin(t), hz(R.get_value()) + 0.03) for t in np.linspace(0, TAU, 49)], GLD, 6, 3))
        ups = VGroup(*[arrow(V3(x, y, hz(np.hypot(x, y)) + 0.03), V3(x, y, hz(np.hypot(x, y)) + 0.03 + 0.75 * hz(np.hypot(x, y)) / H_), GRNc, 3.5, 0.13)
                       for x, y in [(0, 0), (0.75, 0), (-0.75, 0), (0, -0.75), (0, 0.75), (1.35, -0.5), (-1.35, -0.5)]])
        down = arrow(V3(0, 0, 2.5), V3(0, 0, 1.75), GRNc, 6, 0.2)
        rl = self.fix(note("height: pull per unit area on the plane", -3.9, -3.35, GREY_B, 20, 7.0))
        rr = self.fix(lbl(r"\text{ring: radius }\rho,\ \text{width }d\rho", P2(-3.9, -2.85), GLD))
        e1 = self.fix(Mq(r"\text{pull per unit area}=\frac{\sigma^2}{2\epsilon_0}\quad(\text{toward }q)"))
        e2 = self.fix(Mq(r"F=\int_0^\infty\frac{1}{2\epsilon_0}\,\frac{q^2d^2}{4\pi^2(\rho^2+d^2)^3}\,2\pi\rho\,d\rho"))
        e3 = self.fix(Mq(r"=\frac{q^2d^2}{4\pi\epsilon_0}\int_0^\infty\frac{\rho\,d\rho}{(\rho^2+d^2)^3}"))
        e4 = self.fix(Mq(r"\int_0^\infty\frac{\rho\,d\rho}{(\rho^2+d^2)^3}=\left[\frac{-1}{4(\rho^2+d^2)^2}\right]_0^\infty=\frac{1}{4d^4}"))
        e5 = self.fix(Mq(r"F=\frac{q^2}{16\pi\epsilon_0d^2}", GRNc, 40))
        chk = self.fix(Mq(r"\text{check: }\frac{q^2}{4\pi\epsilon_0(2d)^2}=\frac{q^2}{16\pi\epsilon_0d^2}\ \checkmark", GLD, 30))
        stack(e1, e2, e3, e4, e5, chk, buff=0.36)
        bx = self.fix(boxed(e5))
        self.nar("The field just outside a conductor is sigma over epsilon nought. The surface feels an outward pull of sigma squared over two epsilon nought per unit area. Here that pull is toward the charge, and it is strongest at the foot of the perpendicular. By Newton's third law the charge feels the same total, pulling it to the plane. Sum ring by ring. The integrand has one over the cube of rho squared plus d squared. It integrates in one line, to one over four d to the fourth. So the force is q squared over sixteen pi epsilon nought d squared. That is exactly Coulomb's law between q and an image at distance two d, a clean check.",
                 [FadeIn(h), FadeIn(flatp), FadeIn(q), FadeIn(ql)],
                 [FadeOut(flatp), FadeIn(bump), FadeIn(rl), FadeIn(e1)],
                 [FadeIn(ups)] + self.go(3.0, 74, -65),
                 [FadeIn(down)] + self.go(3.0, 66, -90),
                 [FadeOut(ups), FadeOut(down), FadeIn(ring), FadeIn(rr)],
                 [ApplyMethod(R.set_value, 1.9), FadeIn(e2), FadeIn(e3)],
                 [ApplyMethod(R.set_value, 0.5), FadeIn(e4)],
                 [FadeIn(e5), Create(bx)],
                 [FadeIn(chk)] + self.go(3.5, 60, -90))
        ring.clear_updaters()

    def sc04_q19work(self):
        h = ttl("(c)  Work, and why the image energy is wrong")
        px, cy = -3.9, 0.8
        plane = Line(P2(px, -0.3), P2(px, 2.35), color=GREY_B, stroke_width=8)
        t = ValueTracker(1.1)
        q = always_redraw(lambda: chg(P2(px + t.get_value(), cy), 1))
        qi = always_redraw(lambda: chg(P2(px - t.get_value(), cy), -1))
        hl = Rectangle(width=3.0, height=2.65, color=EC, stroke_width=0).set_fill(EC, 0.14).move_to(P2(px + 1.5, 1.02))
        half = lbl(r"\text{field exists here only}", P2(px + 1.5, 2.65), EC, 26)
        e1 = Mq(r"W=\int_d^\infty\frac{q^2\,dz}{16\pi\epsilon_0z^2}=\frac{q^2}{16\pi\epsilon_0d}", GRNc, 36)
        e2 = Mq(r"U_{\rm two\ charges}=-\frac{q^2}{4\pi\epsilon_0(2d)}=-\frac{q^2}{8\pi\epsilon_0d}", REDc)
        e3 = Mq(r"|U_{\rm two\ charges}|=2\,W", GLD)
        t1 = Tn("Why: the real field fills only the half space in front; the two charge problem stores energy on both sides.")
        t2 = Tn("Seen another way: the image moves by itself as q moves, and no one does work to move it.")
        tk = takeaway("Takeaway: images give fields and forces, but halve the image system energy.")
        stack(e1, e2, e3, t1, t2, buff=0.45)
        bx = boxed(e1)
        om = Omega("curious").scale(0.42).to_corner(DL, buff=0.25)
        bub = bubble("Just image\nenergy?", om, side=LEFT, font_size=21)
        self.nar("Now move the charge away, from distance d to infinity. The image moves too, always the same distance behind the plane. The force at distance z is q squared over sixteen pi epsilon nought z squared. Integrate, and the work is q squared over sixteen pi epsilon nought d. Is that not just the interaction energy of the charge and its image? No. Two real charges, plus and minus q, at separation two d have an energy of twice the size. The reason is that the true field lives only in front of the plane, so only half the field energy exists. Put another way, the image is not a real object that we have to drag: it follows for free. So use images for fields and forces, but be careful with energies.",
                 [FadeIn(h), Create(plane), FadeIn(q), FadeIn(qi)],
                 cont(ApplyMethod(t.set_value, 2.4), 4.0),
                 still(),
                 [FadeIn(e1), Create(bx)],
                 [FadeIn(om), FadeIn(bub)],
                 [FadeOut(bub), om.to_pose("doubtful")],
                 [FadeOut(om), FadeIn(e2), FadeIn(e3), ApplyMethod(t.set_value, 1.6)],
                 [FadeIn(hl), FadeIn(half), FadeIn(t1)],
                 [FadeIn(t2), cont(ApplyMethod(t.set_value, 2.6), 3.0)],
                 FadeIn(tk))
        q.clear_updaters()
        qi.clear_updaters()

    # ------------------------------------------------------------ Q20
    def sc05_q20ask(self):
        h = ttl("Inside and outside a sphere")
        O = P2(-3.9, -0.3)
        s = Circle(radius=2.0, color=GREY_B, stroke_width=8).move_to(O)
        cq = O + P2(0.9, 0.0)
        q = chg(cq, 1)
        ql = lbl("q", cq + UP * 0.45)
        al = VGroup(Line(O, O + 2.0 * P2(np.cos(2.3), np.sin(2.3)), color=GREY_D), lbl("a", O + P2(-0.95, 0.6), GREY_B))
        yl = lbl("y", O + P2(0.45, -0.35), GLD)
        yln = Line(O, cq, color=GLD)
        a1 = Tn("(a) A charge q sits inside a grounded hollow conducting sphere. Find the potential, the surface charge and the force.")
        a2 = Tn("What changes if the sphere is held at V, or is isolated with total charge Q?")
        a3 = Tn("(b) A charge q is outside an isolated conducting sphere that carries charge q.")
        a4 = Tn("Within what distance of the surface is it attracted rather than repelled?", GLD)
        stack(a1, a2, a3, a4, buff=0.5)
        self.nar("The second question has two different sphere problems. In part a the charge is inside a hollow grounded sphere. We want the potential inside, the induced charge and the force on the charge. Then we change the boundary condition on the shell and see what survives. In part b the charge is outside an isolated sphere that carries the same charge q. Both are positive, yet close to the sphere they attract, and we must find where that happens.",
                 [FadeIn(h), FadeIn(s), FadeIn(a1)],
                 [FadeIn(q), FadeIn(ql), Create(yln), FadeIn(yl), FadeIn(al)],
                 FadeIn(a2),
                 [FadeIn(a3)],
                 FadeIn(a4),
                 still())

    def sc06_q20inside(self):
        cam3(self, 0, -90, -4.5, -0.55)
        h = self.fix(ttl("(a)  Charge inside the sphere"))
        R, y, K = 1.7, 0.85, 0.75
        cq, ci = V3(y), V3(R * R / y)

        def val(px, py):
            return 1 / np.hypot(px - y, py) - (R / y) / np.hypot(px - R * R / y, py)

        def sheet(s, t):
            c, sn = np.cos(t), np.sin(t)
            L = -y * c + np.sqrt(R * R - (y * sn) ** 2)
            r = 0.2 + (L - 0.2) * s * s
            px, py = y + r * c, r * sn
            return V3(px, py, K * min(val(px, py), 3.2))

        def hcol(p):
            v = np.clip(p[2] / K / 2.4, 0, 1) ** 0.5
            return mix("#243049", "#FF6B6B", v), 0.75

        bowl = surf(sheet, (0, 1), (0, TAU), (10, 40), colfn=hcol)
        bowl.important = True
        n = 150
        xs = np.linspace(-R, R, n)
        Xg, Yg = np.meshgrid(xs, xs)
        with np.errstate(divide="ignore"):
            Z = np.where(Xg ** 2 + Yg ** 2 < R * R * 0.985, val(Xg, Yg), np.nan)
        gen = contourpy.contour_generator(xs, xs, Z)
        eq = VGroup()
        for lv in (0.08, 0.2, 0.4, 0.7, 1.2, 2.2):
            for ln in gen.lines(lv):
                if len(ln) > 6:
                    eq.add(path([V3(a_, b_, K * lv + 0.02) for a_, b_ in ln[::3]] + [V3(ln[-1][0], ln[-1][1], K * lv + 0.02)], WHITE, 2.0, 4))
        rim = path([R * V3(np.cos(t), np.sin(t)) for t in np.linspace(0, TAU, 73)], GREY_B, 7)
        sig_rim = VGroup()
        for t in np.linspace(0, TAU, 49)[:-1]:
            v = (R * R - y * y) / (R * R + y * y - 2 * R * y * np.cos(t)) ** 1.5
            v /= (R + y) / (R - y) ** 2
            arc = [(R + 0.03) * V3(np.cos(u), np.sin(u), 0.02) for u in np.linspace(t, t + TAU / 48, 4)]
            sig_rim.add(path(arc, BLUEc, 4 + 18 * v, 3))
        q = charge(V3(y, 0, K * 3.2), 1, 0.18)
        qi = charge(ci, -1, 0.2)
        ql, qil = lab(self, "q", V3(y - 0.4, 0, K * 3.2)), lab(self, "q'", ci + V3(0, 0.45))
        key = self.fix(Tn("Key idea: same image rule, inside and outside swapped.", GLD))
        e1 = self.fix(Mq(r"q'=-\frac{a}{y}\,q\quad\text{at}\quad y'=\frac{a^2}{y}>a"))
        e2 = self.fix(Mq(r"\Phi=\frac{q}{4\pi\epsilon_0}\left[\frac{1}{|\mathbf{x}-\mathbf{y}|}-\frac{a/y}{|\mathbf{x}-\frac{a^2}{y^2}\mathbf{y}|}\right]"))
        t1 = self.fix(Tn("Normal from metal to cavity: toward the centre.", GREY_B, 22))
        e3 = self.fix(Mq(r"\sigma=\epsilon_0\frac{\partial\Phi}{\partial r}\Big|_{a}=-\frac{q}{4\pi a}\,\frac{a^2-y^2}{(a^2+y^2-2ay\cos\gamma)^{3/2}}"))
        e4 = self.fix(Mq(r"\oint\sigma\,da=-q"))
        stack(key, e1, e2, t1, e3, e4, buff=0.36)
        bx = self.fix(boxed(e3))
        hl = self.fix(note("height: potential in a plane through the charge", -4.2, -3.45, GREY_B, 20, 7.0))
        self.nar("The image rule for a sphere works in both directions. A charge inside at distance y has an image outside, at a squared over y. Its size is q times a over y, with the opposite sign. The potential in the cavity is the sum of the two terms. The equipotentials computed from it close around the charge and hug the shell. For the surface charge, the normal from the metal points toward the centre, so sigma is plus epsilon nought times the radial derivative. Its size is largest at the nearest point of the wall. Integrated over the sphere it gives exactly minus q, as Gauss's law demands for a field free metal.",
                 [FadeIn(h), FadeIn(bowl), FadeIn(rim), FadeIn(q), FadeIn(ql), FadeIn(key), FadeIn(hl)],
                 [FadeIn(qi), FadeIn(qil), FadeIn(e1)],
                 self.go(3.5, 58, -82),
                 FadeIn(e2),
                 [cont(Create(eq, lag_ratio=0.0), 3.0)] + self.go(3.0, 45, -105),
                 [FadeIn(t1), FadeIn(e3), Create(bx)],
                 [FadeIn(sig_rim)] + self.go(3.5, 38, -80),
                 FadeIn(e4))

    def sc07_q20force(self):
        h = ttl("(a)  Force, and other shell conditions")
        g, c2p = plot(-6.2, -2.2, 4.4, 3.8, (0.0, 0.85), (0.0, 9.0), xt=[(0.2, "0.2"), (0.4, "0.4"), (0.6, "0.6"), (0.8, "0.8")], yt=[(2, "2"), (6, "6")], xlab="y/a", ylab=r"F\ /\ \frac{q^2}{4\pi\epsilon_0a^2}")
        F = curve(c2p, lambda u: u / (1 - u * u) ** 2, 0.0, 0.83, REDc, 5, clip=(0, 9))
        e1 = Mq(r"F=\frac{q\,|q'|}{4\pi\epsilon_0(y'-y)^2}=\frac{q^2}{4\pi\epsilon_0}\,\frac{a\,y}{(a^2-y^2)^2}", GRNc)
        t1 = Tn("Directed outward, toward the nearest wall. Zero at the centre.", GREY_B, 21)
        t2 = Tn("Sphere held at V:", GLD)
        e2 = Mq(r"\Phi_{\rm in}\to\Phi_{\rm in}+V\quad(\sigma_{\rm inner},\,F\ \text{unchanged})")
        t3 = Tn("Isolated shell of radius a with total charge Q:", GLD)
        e3 = Mq(r"Q_{\rm inner}=-q,\quad Q_{\rm outer}=Q+q\ \text{(uniform)}")
        e4 = Mq(r"\Phi_{\rm in}\to\Phi_{\rm in}+\frac{Q+q}{4\pi\epsilon_0a}\quad(F\ \text{unchanged})")
        stack(e1, t1, t2, e2, t3, e3, e4, buff=0.34)
        bx = boxed(e1)
        tk = takeaway("Takeaway: a constant added to the potential inside a cavity changes no field and no force.")
        self.nar("The force on the charge is the Coulomb force from its image. Substituting the distances gives this formula, directed toward the nearest wall. On the graph it starts at zero at the centre, by symmetry, and grows without limit as the charge approaches the shell. Now hold the shell at potential V. Inside we only add the constant V, which satisfies Laplace's equation. So the inner charge and the force are unchanged. Next, make the shell isolated with charge Q. Its inner surface must still carry minus q, so the outer surface carries Q plus q, spread uniformly. The inside only gains a constant, and the force is again unchanged.",
                 [FadeIn(h), FadeIn(g), FadeIn(e1), Create(bx)],
                 FadeIn(t1),
                 cont(Create(F), 3.5),
                 [FadeIn(t2)],
                 FadeIn(e2),
                 still(),
                 [FadeIn(t3), FadeIn(e3)],
                 [FadeIn(e4), FadeIn(tk)],
                 still())

    def sc08_q20out(self):
        h = ttl("(b)  When like charges attract")
        g, c2p = plot(-6.2, -0.9, 4.6, 2.9, (1.0, 3.0), (-1.0, 0.25), xt=[(2, "2"), (3, "3")], yt=[(-1.0, "-1")], xlab="y/a", ylab=r"F\,\frac{4\pi\epsilon_0a^2}{q^2}")
        fn = lambda x: (1 - (2 * x * x - 1) / (x * (x * x - 1) ** 2)) / x ** 2
        F = curve(c2p, fn, 1.3, 3.0, GLD, 5, n=400, clip=(-1.0, 0.25))
        z = Dot(c2p(1.618, 0), color=REDc, radius=0.11)
        zl = lbl("1.618", c2p(1.618, 0) + P2(0.15, 0.35), REDc)
        att = lbl(r"\text{attracts}", c2p(1.4, -0.75) + RIGHT * 0.9, BLUEc)
        rep = lbl(r"\text{repels}", c2p(2.3, -0.18), REDc)
        O = P2(-5.4, -2.45)
        sph = disk(O, 0.55)
        zone = Annulus(inner_radius=0.55, outer_radius=0.55 * 1.618, color=BLUEc, fill_opacity=0.3, stroke_width=0).move_to(O)
        e1 = Mq(r"F=\frac{q}{4\pi\epsilon_0y^2}\left[Q-\frac{q\,a^3(2y^2-a^2)}{y\,(y^2-a^2)^2}\right]")
        t1 = Tn("images: -(a/y) q at a²/y, and Q + (a/y) q at the centre. Here Q = q.", GREY_B, 20)
        e2 = Mq(r"F=0:\quad x\,(x^2-1)^2=2x^2-1,\qquad x=y/a")
        e3 = Mq(r"x^5-2x^3-2x^2+x+1=0")
        e4 = Mq(r"(x^2-x-1)(x^3+x^2-1)=0")
        e5 = Mq(r"x=\frac{1+\sqrt5}{2}\approx1.618\ \Rightarrow\ \text{attracted for distance}<0.618\,a", GRNc)
        chk = Tn("Check: the cubic has its only real root below 1, inside the sphere, so just one root counts.", GREY_B, 20)
        stack(e1, t1, e2, e3, e4, e5, chk, buff=0.36)
        bx = boxed(e5)
        om = Omega("surprised").scale(0.42).move_to(P2(-0.95, -2.85))
        bub = bubble("Both positive. Attract?", om, font_size=22)
        self.nar("For the isolated sphere we need two images. One is the usual grounded sphere image, and the other, at the centre, restores the correct total charge. With Q equal to q, the force is a plain repulsion minus a term that blows up at the surface. But both charges are positive, so can they really attract? Set the force to zero and write x for y over a. This gives a fifth degree polynomial. Surprisingly, it factorises, and one factor is the golden ratio equation. So the force changes sign at y equals about one point six one eight a. Closer than about point six one eight a to the surface, the charge is pulled in. The graph confirms the sign change, and the other factor gives no root outside the sphere.",
                 [FadeIn(h), FadeIn(t1)],
                 still(),
                 FadeIn(e1),
                 [FadeIn(om), FadeIn(bub)],
                 [FadeOut(bub), FadeOut(om), FadeIn(e2)],
                 FadeIn(e3),
                 FadeIn(e4),
                 [FadeIn(g), cont(Create(F), 3.0), FadeIn(z), FadeIn(zl)],
                 [FadeIn(sph), FadeIn(zone), FadeIn(att), FadeIn(rep), FadeIn(e5), Create(bx)],
                 FadeIn(chk))

    # ------------------------------------------------------------ Q21
    def _corner(self):
        O = P2(-3.7, -0.3)
        x0, y0 = 1.4, 1.0
        walls = VGroup(Line(O, O + RIGHT * 3.0, color=GREY_B, stroke_width=8), Line(O, O + UP * 2.9, color=GREY_B, stroke_width=8))
        src = O + P2(x0, y0)
        return O, x0, y0, walls, src

    def sc09_q21ask(self):
        h = ttl("A line charge in a right angled corner")
        O, x0, y0, walls, src = self._corner()
        q = chg(src, 1)
        ql = lbl(r"\lambda\ (x_0,y_0)", src + P2(0.3, 0.45))
        g = lbl(r"\Phi=0", O + P2(-0.7, 1.6), PHI)
        xx = lbl("x", O + P2(3.2, 0.0), GREY_B)
        yy = lbl("y", O + P2(0.0, 3.15), GREY_B)
        a1 = Tn("A line charge lambda at (x0, y0) sits inside a grounded right angled corner.")
        a2 = Tn("(a) Find the potential and the surface charge density on each plane.")
        a3 = Tn("(b) Show that the charge per unit length on the plane y = 0 is")
        a4 = Mq(r"-\frac{2\lambda}{\pi}\tan^{-1}\frac{x_0}{y_0}")
        a5 = Tn("(c) Find the leading field far from the corner, and say which multipole it is.")
        stack(a1, a2, a3, a4, a5)
        self.nar("The third question is a two dimensional problem. A long line charge of lambda per unit length runs inside a grounded right angled corner. Part a asks for the potential and for the surface charge on both planes. Part b asks us to show that the charge collected by the floor is set only by an angle. Part c asks what the whole arrangement looks like from far away.",
                 [FadeIn(h), Create(walls), FadeIn(a1), FadeIn(q), FadeIn(ql), FadeIn(g), FadeIn(xx), FadeIn(yy)],
                 FadeIn(a2),
                 [FadeIn(a3), FadeIn(a4)],
                 FadeIn(a5),
                 still())

    def sc10_q21images(self):
        cam3(self, 0, -90, -3.9, -0.35)
        h = self.fix(ttl("(a)  Three images"))
        x0, y0, H_ = 1.2, 0.9, 0.75
        pts = [(V3(x0, y0), 1), (V3(-x0, y0), -1), (V3(x0, -y0), -1), (V3(-x0, -y0), 1)]

        def rod(p, s):
            col = "#FF6B6B" if s > 0 else "#58C4DD"
            body = surf(lambda t, z: p + V3(0.11 * np.cos(t), 0.11 * np.sin(t), z), (0, TAU), (-H_, H_), (10, 2), col, 0.9)
            cap = surf(lambda r, t: p + V3(r * np.cos(t), r * np.sin(t), H_), (0.001, 0.17), (0, TAU), (1, 12), col, 1.0)
            return VGroup(body, cap)

        ch = [rod(p, s) for p, s in pts]
        labs = [lab(self, t, p + V3(0, 0.45 if p[1] > 0 else -0.45, H_ + 0.25)) for t, (p, s) in zip([r"+\lambda", r"-\lambda", r"-\lambda", r"+\lambda"], pts)]
        walls = VGroup(path([V3(), V3(2.9)], GREY_B, 8), path([V3(), V3(0, 2.8)], GREY_B, 8),
                       surf(lambda u, z: V3(u, 0, z), (0, 2.9), (-H_, H_), (8, 4), GREY_B, 0.25),
                       surf(lambda v, z: V3(0, v, z), (0, 2.8), (-H_, H_), (8, 4), GREY_B, 0.25))
        ext = [VGroup(DashedLine(V3(-2.9), V3(), color=GREY_B)), VGroup(DashedLine(V3(0, -2.6), V3(), color=GREY_B))]
        P = V3(2.3, 2.1)
        dl = VGroup(*[path([p, P], WHITE, 2, 5, 0.8) for p, s in pts])
        dn = VGroup(*[lab(self, "r_%d" % (i + 1), p + k_ * (P - p), WHITE, 26) for i, ((p, s), k_) in enumerate(zip(pts, (0.45, 0.65, 0.62, 0.86)))], charge(P, 1, 0.07))
        f = cpot([((p[0], p[1]), s) for p, s in pts])
        eq = heat_lines(f, [0.15, 0.4, 0.8, 1.4, 2.3, 3.3, 4.6], (0.02, 2.9), (0.02, 2.8), cols=(BLUEc, REDc), n=200)
        K = 0.38

        def sheet(x, yy):
            v = np.log(((x + x0) ** 2 + (yy - y0) ** 2) * ((x - x0) ** 2 + (yy + y0) ** 2)
                       / (((x - x0) ** 2 + (yy - y0) ** 2 + 0.01) * ((x + x0) ** 2 + (yy + y0) ** 2)))
            return V3(x, yy, K * max(0.0, min(v, 5.0)))

        def hcol(p):
            return mix("#243049", "#FF6B6B", (p[2] / K / 5.0) ** 0.5 * 1.1), 0.7

        top = surf(sheet, (0.0, 2.9), (0.0, 2.8), (26, 26), colfn=hcol)
        top.important = True
        key = self.fix(Tn("Key idea: mirror in one plane, then in the other. The last image makes both planes work together.", GLD))
        e1 = self.fix(Mq(r"\text{line charge: }\ \Phi=-\frac{\lambda}{2\pi\epsilon_0}\ln r+\text{const}"))
        e2 = self.fix(Mq(r"\Phi=\frac{\lambda}{4\pi\epsilon_0}\ln\frac{r_2^2\,r_3^2}{r_1^2\,r_4^2}", GRNc, 36))
        e3 = self.fix(Mq(r"r_1^2=(x-x_0)^2+(y-y_0)^2,\quad r_2^2=(x+x_0)^2+(y-y_0)^2"))
        e4 = self.fix(Mq(r"r_3^2=(x-x_0)^2+(y+y_0)^2,\quad r_4^2=(x+x_0)^2+(y+y_0)^2"))
        chk = VGroup(Mq(r"x=0:\ r_1=r_2,\ r_3=r_4\quad\Rightarrow\ \Phi=0", GLD, 30), Mq(r"y=0:\ r_1=r_3,\ r_2=r_4\quad\Rightarrow\ \Phi=0", GLD, 30)).arrange(DOWN, buff=0.12)
        self.fix(chk)
        stack(key, e1, e3, e4, e2, chk, buff=0.4)
        bx = self.fix(boxed(e2))
        hl = self.fix(note("height: potential in the corner, cut off near the line", -3.9, -3.45, GREY_B, 20, 7.0))
        self.nar("Start with the real charge and mirror it in the vertical plane, with opposite sign. That fixes the wall but spoils the floor. Mirror in the floor as well, again with opposite sign. Then mirror once more, which gives a fourth charge of the original sign. A line charge has a logarithmic potential. Here are the four distances. Adding the four logarithms gives one ratio. On each wall the distances pair up, so the ratio is one and the potential is zero. The equipotentials computed from the formula follow the corner. Raised as a surface, the potential is pinned to zero along both walls and climbs steeply at the line charge.",
                 [FadeIn(h), FadeIn(walls), FadeIn(ch[0]), FadeIn(labs[0]), FadeIn(key), FadeIn(ext[1]), FadeIn(ch[1]), FadeIn(labs[1])],
                 self.go(3.5, 62, -70),
                 [FadeIn(ext[0]), FadeIn(ch[2]), FadeIn(labs[2])],
                 [FadeIn(ch[3]), FadeIn(labs[3])],
                 [FadeIn(e1)] + self.go(3.0, 0, -90),
                 [FadeIn(dl), FadeIn(dn), FadeIn(e3), FadeIn(e4)],
                 [FadeIn(e2), Create(bx)],
                 [FadeOut(dl), FadeOut(dn), FadeIn(chk)],
                 cont(Create(eq), 3.0),
                 [FadeOut(eq), *[FadeOut(c) for c in ch], *[FadeOut(m) for m in labs], FadeOut(ext[0]), FadeOut(ext[1]), FadeIn(top), FadeIn(hl)] + self.go(4.0, 60, -118))

    def sc11_q21sigma(self):
        h = ttl("(a, b)  Surface charge and its total")
        x0, y0 = 1.0, 0.6
        g, c2p = plot(-6.3, -0.7, 4.7, 2.9, (0, 4), (-0.6, 0.05), xt=[], yt=[(-0.5, "-0.5")], xlab="x", ylab=r"\sigma/\lambda")
        # numbers above the axis: the curve and its hatching hang below it
        g.add(*[lbl(str(k), c2p(k, 0) + P2(0.0, 0.24), GREY_B, 24) for k in (1, 2, 3)])
        sf = lambda x: -(y0 / PI) * (1 / ((x - x0) ** 2 + y0 ** 2) - 1 / ((x + x0) ** 2 + y0 ** 2))
        sc_ = curve(c2p, sf, 0, 4, BLUEc, 5)
        area = VGroup(*[Line(c2p(u, 0), c2p(u, sf(u)), color=BLUEc, stroke_width=3, stroke_opacity=0.5) for u in np.linspace(0.05, 3.95, 40)])
        xl = lbl(r"x_0=1,\ y_0=0.6\ \text{(illustrative)}", P2(-3.9, -1.45), GREY_B, 26)
        e1 = Mq(r"\sigma=-\epsilon_0\,\partial_y\Phi\big|_{y=0}=-\frac{\lambda y_0}{\pi}\left[\frac{1}{(x-x_0)^2+y_0^2}-\frac{1}{(x+x_0)^2+y_0^2}\right]")
        t1 = Tn("Wall x = 0: swap x with y and x0 with y0.", GREY_B, 21)
        e2 = Mq(r"\int_0^\infty\frac{y_0\,dx}{(x\mp x_0)^2+y_0^2}=\frac\pi2\pm\tan^{-1}\frac{x_0}{y_0}")
        e3 = Mq(r"Q_{y=0}'=-\frac{2\lambda}{\pi}\tan^{-1}\frac{x_0}{y_0}", GRNc, 38)
        e4 = Mq(r"Q_{x=0}'=-\frac{2\lambda}{\pi}\tan^{-1}\frac{y_0}{x_0}")
        e5 = Mq(r"Q_{y=0}'+Q_{x=0}'=-\frac{2\lambda}{\pi}\cdot\frac{\pi}{2}=-\lambda\ \checkmark", GLD)
        stack(e1, t1, e2, e3, e4, e5, buff=0.4)
        bx = boxed(e3)
        self.nar("Differentiate the logarithms normal to the floor. The four terms combine into two Lorentzian shapes, one centred under the charge and one under its image. The curve is negative everywhere and vanishes at the corner, where the two cancel. The other wall follows by swapping x and y. Each Lorentzian integrates to an arctangent. The limits give pi over two, plus or minus the angle. In the difference the halves cancel, leaving twice the arctangent. So the floor collects a fraction set by the direction of the charge. The wall collects the complementary angle, and together they give exactly minus lambda.",
                 [FadeIn(h), FadeIn(g), FadeIn(xl), FadeIn(e1)],
                 still(),
                 cont(Create(sc_), 3.0),
                 FadeIn(t1),
                 FadeIn(e2),
                 FadeIn(area),
                 [FadeIn(e3), Create(bx)],
                 FadeIn(e4),
                 FadeIn(e5))

    def sc12_q21far(self):
        cam3(self, 0, -90, -3.9, -0.05)
        h = self.fix(ttl("(c)  The far field"))
        K = 1.5

        def sheet(r, t):
            return V3(r * np.cos(t), r * np.sin(t), K * np.sin(2 * t) * (1.1 / r) ** 2)

        def hcol(p):
            ph = np.arctan2(p[1], p[0])
            v = np.sin(2 * ph)
            return mix("#243049", "#FF6B6B" if v > 0 else "#58C4DD", abs(v)), 0.75

        lobes = surf(sheet, (1.1, 2.45), (0, TAU), (7, 48), colfn=hcol)
        lobes.important = True
        signs = VGroup(*[lab(self, s, V3(2.0 * np.cos(a), 2.0 * np.sin(a), 0.8 * np.sin(2 * a)), WHITE, 44)
                         for s, a in [("+", PI / 4), ("-", 3 * PI / 4), ("+", 5 * PI / 4), ("-", 7 * PI / 4)]])
        walls = VGroup(path([V3(), V3(2.9)], GREY_B, 6), path([V3(), V3(0, 2.75)], GREY_B, 6))
        ql = self.fix(note("height: far field, sin 2φ / r²", -3.9, -2.95, GLD, 20, 7.0))
        e1 = self.fix(Mq(r"\ln|z-z_k|=\ln r-{\rm Re}\sum_{n\ge1}\frac{(z_k/z)^n}{n},\qquad z=re^{i\varphi}"))
        e2 = self.fix(Mq(r"n=0:\ \sum s_k=0,\qquad n=1:\ \sum s_kz_k=0"))
        e3 = self.fix(Mq(r"n=2:\ \sum s_kz_k^2=2\big(z_0^2-\bar z_0^2\big)=8i\,x_0y_0"))
        t1 = self.fix(Mq(r"s=(+,-,-,+)\ \text{at}\ z_0,\,-\bar z_0,\,\bar z_0,\,-z_0", GREY_B, 26))
        e4 = self.fix(Mq(r"\Phi\simeq\frac{2\lambda\,x_0y_0}{\pi\epsilon_0}\,\frac{\sin2\varphi}{r^2}", GRNc, 40))
        t2 = self.fix(Tn("Falls like 1/r² with four lobes: a two dimensional quadrupole."))
        chk = self.fix(Tn("Check: agrees with the exact potential at r = 30 x0 to better than 0.1 percent.", GREY_B, 21))
        stack(e1, t1, e2, e3, e4, t2, chk, buff=0.34)
        bx = self.fix(boxed(e4))
        tk = self.fix(takeaway("Takeaway: each mirror removes one order of the multipole expansion."))
        om = self.fix(Omega("curious").scale(0.45).to_corner(DR, buff=0.3))
        bub = self.fix(bubble("Any net charge out there?", om, font_size=22))
        self.nar("Far away, expand each logarithm in the small ratio of the source position to r, using complex numbers. So does a distant observer see any net charge? No, because the signs of the four charges add to zero. The first moments also cancel, so there is no dipole. The first survivor is the second moment. It is proportional to x nought times y nought. The potential falls like one over r squared, with a sine of two phi pattern. That is a quadrupole, with alternating lobes, and only the first lobe lies in the physical corner. A numerical check agrees with this leading term. Each mirror removes one order of the multipole expansion.",
                 [FadeIn(h), FadeIn(walls), FadeIn(e1), FadeIn(t1)],
                 [FadeIn(om), FadeIn(bub)],
                 [FadeOut(bub), om.to_pose("happy"), FadeIn(e2)],
                 [FadeOut(om)],
                 FadeIn(e3),
                 still(),
                 [FadeIn(e4), Create(bx), FadeIn(lobes), FadeIn(ql)] + self.go(4.0, 60, -68),
                 [FadeIn(signs), FadeIn(t2)] + self.go(4.0, 66, -112),
                 [FadeIn(chk)] + self.go(3.0, 35, -90),
                 FadeIn(tk))

    # ------------------------------------------------------------ Q22
    def _boss(self, cx=-3.9, y=-2.2, a=1.3):
        O = P2(cx, y)
        pl = VGroup(Line(O + LEFT * 2.9, O + LEFT * a, color=GREY_B, stroke_width=7), Line(O + RIGHT * a, O + RIGHT * 2.9, color=GREY_B, stroke_width=7))
        hb = Arc(radius=a, start_angle=0, angle=PI, color=GREY_B, stroke_width=7).shift(O)
        fill = Sector(radius=a, start_angle=0, angle=PI, color=GREY_D, fill_opacity=0.5, stroke_width=0).shift(O)
        return O, a, VGroup(fill, pl, hb)

    def sc13_q22ask(self):
        h = ttl("A hemispherical boss on a capacitor plate")
        O, a, body = self._boss()
        top = Line(O + P2(-2.9, 4.6), O + P2(2.9, 4.6), color=GREY_B, stroke_width=7)
        ef = VGroup(*[arr(O + P2(x, 3.4), O + P2(x, 4.4), EC, 3, 0.18) for x in (-2.4, -1.2, 0, 1.2, 2.4)])
        el = lbl("E_0", O + P2(2.75, 3.9), EC)
        al = lbl("a", O + P2(0.35, 0.55))
        rr = Line(O, O + a * P2(np.cos(1.2), np.sin(1.2)), color=WHITE)
        a1 = Tn("A plane capacitor has a small hemispherical boss of radius a on its grounded plate, with field E0 far from the boss.")
        a2 = Tn("(a) Find the surface charge on plane and boss, and show the boss carries charge of magnitude")
        a3 = Mq(r"3\pi\epsilon_0E_0a^2")
        a4 = Tn("(b) Replace the other plate by a charge q at height d above the centre. Show the boss receives")
        a5 = Mq(r"q'=-q\left[1-\frac{d^2-a^2}{d\sqrt{d^2+a^2}}\right]")
        stack(a1, a2, a3, a4, a5, buff=0.3)
        self.nar("The last question puts a bump on a flat plate. A small hemisphere of radius a sits on the grounded plate of a capacitor. Far from the bump the field is uniform, of strength E nought. Part a asks for the surface charges and shows that the bump collects three times the charge of a flat disc of the same radius. In part b the far plate is replaced by a point charge above the bump, and we find the share caught by the boss.",
                 [FadeIn(h), FadeIn(body), FadeIn(a1)],
                 [FadeIn(rr), FadeIn(al)],
                 [FadeIn(top), *[GrowArrow(v) for v in ef], FadeIn(el)],
                 [FadeIn(a2), FadeIn(a3)],
                 [FadeIn(a4), FadeIn(a5)])

    def sc14_q22field(self):
        cam3(self, 90, -90, -3.9, -2.2)
        h = self.fix(ttl("(a)  A uniform field and a sphere in disguise"))
        a, Rm = 1.3, 2.75

        def f(X, Y):
            r = np.sqrt(X * X + Y * Y) + 1e-9
            return np.where(r >= a * 0.999, Y * (1 - a ** 3 / r ** 3), np.nan)

        eq = heat_lines(f, [0.05, 0.5, 1.1, 1.8, 2.6, 3.5], (-Rm, Rm), (0.01, 4.4), cols=(PUR, EC), n=200)
        eq.rotate(PI / 2, axis=RIGHT, about_point=ORIGIN)
        for m in eq:
            m.shade_in_3d = True
        base = path([V3(-Rm), V3(-a)], GREY_B, 7), path([V3(a), V3(Rm)], GREY_B, 7), path([a * V3(np.cos(t), 0, np.sin(t)) for t in np.linspace(0, PI, 41)], GREY_B, 7)
        prof = VGroup(*base)

        def bcol(p):
            v = p[2] / np.linalg.norm(p)
            return mix(BASE, "#FF6B6B", v), 0.45 + 0.45 * v

        def pcol(p):
            r = np.hypot(p[0], p[1])
            v = 1 - (a / r) ** 3
            return mix(BASE, "#FF6B6B", v / 3.0 * 1.6), 0.6

        boss0 = ball3(V3(), a, col=GREY_D, op=0.8, th=(0.001, PI / 2), res=(7, 28))
        plate0 = surf(lambda r, t: V3(r * np.cos(t), r * np.sin(t), 0), (a, Rm), (0, TAU), (6, 36), GREY_D, 0.5)
        boss1 = ball3(V3(), a, bcol, th=(0.001, PI / 2), res=(8, 28))
        plate1 = surf(lambda r, t: V3(r * np.cos(t), r * np.sin(t), 0), (a, Rm), (0, TAU), (6, 36), colfn=pcol)
        painted = VGroup(plate1, boss1)
        painted.important = True

        def E0(p):
            r = np.linalg.norm(p)
            u = p / r
            z = V3(0, 0, 1)
            return z + a ** 3 * (3 * u[2] * u - z) / r ** 3

        fl = VGroup()
        for rad, n in ((0.0, 1), (0.8, 6), (1.7, 10)):
            for t in np.linspace(0, TAU, n, endpoint=False) + 0.3:
                x_, y_ = rad * np.cos(t), rad * np.sin(t)
                z_ = np.sqrt(a * a - rad * rad) + 0.03 if rad < a else 0.03
                fl.add(path(trace(E0, V3(x_, y_, z_), 1, 0.05, 200, lambda p: p[2] > 3.3, 4), BLUEc, 2.4, 4))
        el = self.fix(lbl(r"\text{equipotentials}", P2(-3.9, 2.65), PHI, 26))
        key = self.fix(Tn("Key idea: a sphere in a uniform field is at zero on its equator plane.", GLD))
        e1 = self.fix(Mq(r"\Phi=-E_0\Big(r-\frac{a^3}{r^2}\Big)\cos\theta"))
        e2 = self.fix(Mq(r"\text{boss: }\sigma=-\epsilon_0\partial_r\Phi\big|_a=3\epsilon_0E_0\cos\theta"))
        e3 = self.fix(Mq(r"\text{plane }(r=\varrho>a):\ \ \sigma=\epsilon_0E_0\Big(1-\frac{a^3}{\varrho^3}\Big)"))
        e4 = self.fix(Mq(r"Q_{\rm boss}=\int_0^{\pi/2}3\epsilon_0E_0\cos\theta\;2\pi a^2\sin\theta\,d\theta"))
        e5 = self.fix(Mq(r"Q_{\rm boss}=3\pi\epsilon_0E_0a^2", GRNc, 40))
        chk = self.fix(Tn("Three times a flat disc of radius a.", GREY_B, 21))
        stack(key, e1, e2, e3, e4, e5, chk, buff=0.34)
        bx = self.fix(boxed(e5))
        self.nar("A grounded sphere in a uniform field has zero potential on its whole equatorial plane. So the upper half of that solution fits our plate and boss exactly. The potential is the uniform field plus a dipole. Its zero surface is the plate joined to the hemisphere. On the boss, the density is three epsilon nought E nought cosine theta, largest at the top. On the plate it starts from zero at the foot of the bump, and tends to the plain capacitor value. Integrate over the hemisphere. The result is three pi epsilon nought E nought a squared, three times a flat disc.",
                 [FadeIn(h), FadeIn(prof), FadeIn(key)],
                 [FadeIn(boss0), FadeIn(plate0)],
                 [FadeIn(e1), cont(Create(eq), 3.0), FadeIn(el)],
                 still(),
                 [FadeOut(eq), FadeOut(el), FadeOut(prof), FadeOut(boss0), FadeOut(plate0), FadeIn(painted), FadeIn(e2)] + self.go(4.0, 64, -70),
                 [cont(Create(fl, lag_ratio=0.0), 4.0), FadeIn(e3)] + self.go(4.0, 70, -110),
                 FadeIn(e4),
                 [FadeIn(e5), Create(bx), FadeIn(chk)] + self.go(3.0, 60, -90))

    def sc15_q22images(self):
        h = ttl("(b)  Images for a point charge")
        O, a, body = self._boss(y=-0.35)
        d = 2.4
        b = a * a / d
        ch = [(O + P2(0, d), 1), (O + P2(0, b), -1), (O + P2(0, -d), -1), (O + P2(0, -b), 1)]
        dots = VGroup(chg(ch[0][0], 1, 0.19), chg(ch[1][0], -1, 0.13), chg(ch[2][0], -1, 0.19), chg(ch[3][0], 1, 0.13))
        labs = VGroup(lbl("q\\ (d)", ch[0][0] + RIGHT * 0.8), lbl(r"-\tfrac{a}{d}q", ch[1][0] + RIGHT * 0.75, BLUEc), lbl("-q\\ (-d)", ch[2][0] + RIGHT * 0.9), lbl(r"+\tfrac{a}{d}q", ch[3][0] + RIGHT * 0.75, REDc))
        key = Tn("Key idea: build the zero surface from two mirrors, the sphere and the plane.", GLD)
        t1 = Tn("Sphere image of q: -qa/d at a²/d.")
        t2 = Tn("Plane images of both: -q at -d and +qa/d at -a²/d.")
        e1 = Mq(r"\text{on plane: pairs }\pm\text{ cancel}")
        e2 = Mq(r"\text{on sphere: each charge cancels with its sphere image}")
        t3 = Tn("All three images lie outside the region above plate and boss, as they must.", GREY_B, 21)
        stack(key, t1, t2, e1, e2, t3, buff=0.45)
        self.nar("For the point charge we need two mirrors at once. First mirror the charge in the sphere, which gives an image of minus q a over d, inside the boss. Then mirror both of these in the plane. On the plane the pairs cancel by symmetry. On the sphere the real charge pairs with its sphere image, and the two plane images pair up in the same way. So the whole surface is at zero potential. All three images are outside the physical region.",
                 [FadeIn(h), FadeIn(body), FadeIn(dots[0]), FadeIn(labs[0]), FadeIn(key)],
                 [FadeIn(dots[1]), FadeIn(labs[1]), FadeIn(t1)],
                 [FadeIn(dots[2]), FadeIn(dots[3]), FadeIn(labs[2]), FadeIn(labs[3]), FadeIn(t2)],
                 FadeIn(e1),
                 FadeIn(e2),
                 still(),
                 FadeIn(t3))

    def sc16_q22flux(self):
        cam3(self, 82, -90, -3.9, -0.75)
        h = self.fix(ttl("(b)  Charge on the boss from flux"))
        a = 1.3
        D = ValueTracker(2.8)
        plate = surf(lambda r, t: V3(r * np.cos(t), r * np.sin(t), 0), (a, 2.6), (0, TAU), (4, 32), GREY_B, 0.3)
        cap = ball3(V3(), a, col=GLD, op=0.4, th=(0.001, PI / 2), res=(7, 28))
        cap.important = True
        disc = surf(lambda r, t: V3(r * np.cos(t), r * np.sin(t), 0), (0.01, a), (0, TAU), (3, 28), PUR, 0.85)
        rimc = path([a * V3(np.cos(t), np.sin(t)) for t in np.linspace(0, TAU, 49)], GLD, 5, 4)

        def cone_now():
            d = D.get_value()
            top = V3(0, 0, d)
            return VGroup(*[path([top, a * V3(np.cos(t), np.sin(t))], GLD, 2, 3, 0.8) for t in np.linspace(0, TAU, 16, endpoint=False)])

        cone = always_redraw(cone_now)
        q = always_redraw(lambda: charge(V3(0, 0, D.get_value()), 1, 0.18))
        ql = always_redraw(lambda: lbl("q", P2(-3.45, -0.75 + 0.99 * D.get_value())))
        self.camera.add_fixed_in_frame_mobjects(ql)
        self.remove(ql)
        a2d = a * a / 2.8
        imgs = VGroup(charge(V3(0, 0, a2d), -1, 0.12), charge(V3(0, 0, -a2d), 1, 0.12), charge(V3(0, 0, -2.8), -1, 0.16),
                      lab(self, r"-\tfrac{a}{d}q", V3(1.75, 0, a2d), BLUEc, 28), lab(self, r"+\tfrac{a}{d}q", V3(1.75, 0, -a2d), REDc, 28))
        sl = self.fix(lbl(r"s=\sqrt{d^2+a^2}", P2(-5.6, 1.1), GLD))
        tl = self.fix(note("gold cap, closed below by a flat disc", -3.9, -3.5, GREY_B, 20, 7.0))
        e1 = self.fix(Mq(r"q_{\rm boss}=\epsilon_0\oint_{\rm cap}\mathbf{E}\cdot\hat{\mathbf{r}}\,da"))
        e2 = self.fix(Mq(r"\text{flux of a charge through a disc: }\ \frac{Q}{2\epsilon_0}\Big(1-\frac{h}{\sqrt{h^2+a^2}}\Big)"))
        e3 = self.fix(Mq(r"q\ \text{and}\ -q\ \text{at}\ \pm d:\quad\epsilon_0\Phi_E=-q\Big(1-\frac ds\Big)"))
        e4 = self.fix(Mq(r"\mp\tfrac{a}{d}q\ \text{at}\ \pm\tfrac{a^2}{d}:\quad\epsilon_0\Phi_E=-q\,\frac{a^2}{d\,s}"))
        e5 = self.fix(Mq(r"q'=-q\Big[1-\frac ds+\frac{a^2}{ds}\Big]=-q\left[1-\frac{d^2-a^2}{d\sqrt{d^2+a^2}}\right]", GRNc))
        lim = self.fix(Mq(r"d\to a:\ q'\to-q\qquad d\gg a:\ q'\simeq-\frac{3qa^2}{2d^2}", GLD, 30))
        stack(e1, e2, e3, e4, e5, lim, buff=0.42)
        bx = self.fix(boxed(e5))
        self.nar("Instead of integrating the density, count the flux through the cap. Close the cap with the flat disc underneath. Then each charge contributes a solid angle, through the standard disc formula. The real charge and its plane image give equal parts. The two small images, one inside the boss and one below, give the second piece. For the image inside the cap, Gauss's law also adds its full charge. Add them, and we reach the quoted result. Check the limits. A charge just above the bump sends everything into it. A distant charge gives a charge that matches the uniform field answer of part a.",
                 [FadeIn(h), FadeIn(plate), FadeIn(cap), FadeIn(q), FadeIn(ql), FadeIn(e1)],
                 [FadeIn(disc), FadeIn(rimc), FadeIn(tl)] + self.go(3.0, 70, -90),
                 [FadeIn(cone), FadeIn(e2), FadeIn(sl)],
                 [FadeIn(e3)] + self.go(3.0, 76, -50),
                 [FadeOut(tl), FadeIn(imgs), FadeIn(e4)] + self.go(3.0, 84, -90),
                 still(),
                 [FadeIn(e5), Create(bx)],
                 [FadeOut(imgs), FadeOut(sl)] + self.go(2.0, 78, -90),
                 cont(ApplyMethod(D.set_value, 1.5), 3.5),
                 [cont(ApplyMethod(D.set_value, 3.1), 3.5), FadeIn(lim)])
        for m in (cone, q, ql):
            m.clear_updaters()

    def sc17_q22check(self):
        h = ttl("Sanity check: two answers must agree")
        g, c2p = plot(-6.2, -2.0, 4.8, 3.6, (1.0, 6.0), (0.0, 1.05), xt=[(1, "1"), (2, "2"), (4, "4"), (6, "6")], yt=[(0.5, "0.5"), (1, "1")], xlab="d/a", ylab=r"-q'/q")
        ex = curve(c2p, lambda u: 1 - (u * u - 1) / (u * np.sqrt(u * u + 1)), 1.0, 6.0, GRNc, 5)
        asy = curve(c2p, lambda u: 1.5 / u ** 2, 1.25, 6.0, GLD, 3, clip=(0, 1.05))
        k = VGroup(lbl(r"\text{exact}", P2(-3.3, 0.6), GRNc), lbl(r"3a^2/2d^2", P2(-3.3, 0.05), GLD))
        e1 = Mq(r"\text{far charge: field at the plate (with its image)}")
        e2 = Mq(r"E_0=\frac{2q}{4\pi\epsilon_0d^2}=\frac{q}{2\pi\epsilon_0d^2}")
        e3 = Mq(r"Q_{\rm boss}=3\pi\epsilon_0E_0a^2=\frac{3qa^2}{2d^2}", GRNc, 36)
        e4 = Mq(r"-q'\simeq\frac{3qa^2}{2d^2}\quad\checkmark", GLD, 36)
        t = Tn("Direct numerical integration of the normal field over the boss agrees at d = 1.2a, 2a and 5a.", GREY_B, 21)
        stack(e1, e2, e3, e4, t, top=2.4, buff=0.55)
        tk = takeaway("Takeaway: mirror once per conducting surface, then count flux instead of integrating density.")
        self.nar("Here is one more check that ties both parts together. For a distant charge the plate near the bump sees an almost uniform field, from the charge and its image. That field is q over two pi epsilon nought d squared. Put it into the result of part a, and the boss gets three q a squared over two d squared. That is exactly the large distance limit of part b. On the graph the exact share starts at one and merges with this power law. A numerical integration agrees as well. So mirror once for each conducting surface, and let flux do the integration.",
                 [FadeIn(h), FadeIn(g)],
                 FadeIn(e1),
                 FadeIn(e2),
                 FadeIn(e3),
                 FadeIn(e4),
                 [cont(Create(ex), 2.5), Create(asy), FadeIn(k)],
                 FadeIn(t),
                 FadeIn(tk))

    def sc18_end(self):
        self.end_card("Practice questions, Topic 5", "Laplace's equation and separation of variables")
