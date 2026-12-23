import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from kit.layout import LayoutMixin
import contourpy

def still():
    # counted as a narration step (a bare Wait is not, which made later visuals one sentence early)
    return Animation(VectorizedPoint(), run_time=1.0)

if os.name != 'nt':
    Text.set_default(font='DejaVu Serif')

EC = BLUEc
BC = REDc
RHO = GLD
PHI = PUR
GF = GRNc
CM = {r"\mathbf{E}": EC, r"\mathbf{B}": BC, r"\rho": RHO, r"\mathbf{J}": RHO, r"\Phi": PHI, r"\phi": PHI, r"\mathbf{A}": PUR, r"G": GF}


def X(s, fs=40, col=WHITE):
    return MathTex(s, font_size=fs, color=col, tex_to_color_map=CM)


def wrap(s, w, fs):
    """wrap text to a width in scene units without shrinking the font"""
    if "\n" in s:
        return s
    cpl = max(8, int(w / (0.0075 * fs)))
    words = s.split(" ")
    lines = [];
    cur = ""
    for x in words:
        if len(cur) + len(x) + 1 > cpl and cur:
            lines.append(cur);
            cur = x
        else:
            cur = (cur + " " + x).strip()
    lines.append(cur)
    return "\n".join(lines)


def words(s, fs, col, w=None):
    """plain text, or LaTeX text mode when the string carries maths between dollar signs"""
    if "$" in s:
        return Tex(s, font_size=fs * 1.3, color=col)
    return Text(wrap(s, w, fs) if w else s, font_size=fs, color=col, line_spacing=0.9)


def tg(s, pos, col=GREY_B, fs=24, w=6.0, edge=None):
    t = words(s, fs, col, w)
    t.move_to(pos)
    return t


def ttl(s, col=GLD):
    return Text(s, font_size=34, color=col).to_edge(UP, buff=0.4)


def pill(txt, col, w=3.0, h=0.8, fs=24):
    t = words(txt, fs, WHITE)
    w = max(w, t.width + 0.7)
    r = RoundedRectangle(corner_radius=0.18, width=w, height=h, color=col, stroke_width=3).set_fill(col, opacity=0.14)
    t.move_to(r)
    return VGroup(r, t)


def contours(fn, levels, xr, yr, col=PHI, w=2.5, op=1.0, n=160, cols=None):
    xs = np.linspace(xr[0], xr[1], n);
    ys = np.linspace(yr[0], yr[1], n)
    Xg, Yg = np.meshgrid(xs, ys)
    Z = fn(Xg, Yg)
    gen = contourpy.contour_generator(xs, ys, Z)
    g = VGroup()
    for i, lv in enumerate(levels):
        for line in gen.lines(lv):
            if len(line) < 4: continue
            m = VMobject(stroke_width=w, stroke_opacity=op)
            m.set_color(cols[i] if cols else col)
            pts = [np.array([x, y, 0.0]) for x, y in line[::3]]
            if len(pts) < 3: continue
            m.set_points_smoothly(pts)
            g.add(m)
    return g


def stream(F, p0, step=0.05, nmax=400, stop=None, box=(6.6, 3.5)):
    p = np.array(p0, dtype=float);
    pts = [p.copy()]
    for _ in range(nmax):
        v = F(p);
        n = np.linalg.norm(v[:2])
        if n < 1e-9: break
        p = p + step * np.array([v[0] / n, v[1] / n, 0.0])
        if len(box) == 4:
            if p[0] < box[0] or p[0] > box[1] or p[1] < box[2] or p[1] > box[3]: break
        elif abs(p[0]) > box[0] or abs(p[1]) > box[1]: break
        if stop and stop(p): break
        pts.append(p.copy())
    return pts


def poly_line(pts, col=EC, w=3, every=4):
    sel = pts[::every]
    if len(sel) < 3: return VMobject()
    if not np.allclose(sel[-1], pts[-1]): sel = sel + [pts[-1]]
    m = VMobject(color=col, stroke_width=w)
    m.set_points_smoothly([np.array(q) for q in sel])
    return m


def field_arrows(F, pts, col=EC, L=0.45, w=3):
    g = VGroup()
    for p in pts:
        v = F(np.array([p[0], p[1], 0.0]));
        n = np.linalg.norm(v[:2])
        if n < 1e-9: continue
        u = np.array([v[0] / n, v[1] / n, 0.0])
        g.add(arr(np.array([p[0], p[1], 0.0]) - u * L / 2, np.array([p[0], p[1], 0.0]) + u * L / 2, col, w, 0.16))
    return g


def coul_field(charges):
    def F(p):
        E = np.zeros(3)
        for pos, q in charges:
            d = p - pos;
            d = np.array([d[0], d[1], 0.0]);
            r = np.linalg.norm(d) + 1e-9
            E += q * d / r ** 3
        return E

    return F


def coul_pot(charges):
    def f(X, Y):
        s = 0
        for pos, q in charges:
            s = s + q / np.sqrt((X - pos[0]) ** 2 + (Y - pos[1]) ** 2 + 1e-4)
        return s

    return f


# ---- equations build up term by term (kit rule) -------------------------------
_PlainFadeIn = FadeIn


def _terms(eq):
    """glyphs of an equation grouped into terms, split at the wider spaces TeX puts around = + - and commas"""
    glyphs = sorted(eq.family_members_with_points(), key=lambda g: g.get_left()[0])
    gap = 0.085 * eq.font_size / 48.0
    groups, right = [], None
    for g in glyphs:
        if right is None or g.get_left()[0] - right > gap:
            groups.append([g])
            right = g.get_right()[0]
        else:
            groups[-1].append(g)
            right = max(right, g.get_right()[0])
    return groups


class Build(Animation):
    def __init__(self, eq, groups, **kw):
        self.groups = groups
        self.base = [[(g.get_fill_opacity(), g.get_stroke_opacity()) for g in grp] for grp in groups]
        kw.setdefault("run_time", min(2.0, 0.6 + 0.3 * len(groups)))
        super().__init__(eq, introducer=True, rate_func=linear, **kw)

    def interpolate_mobject(self, alpha):
        n = len(self.groups)
        for i, (grp, base) in enumerate(zip(self.groups, self.base)):
            a = float(np.clip(alpha * n - i, 0.0, 1.0))
            for g, (f, s) in zip(grp, base):
                g.set_fill(opacity=a * f)
                g.set_stroke(opacity=a * s)


def FadeIn(*mobs, **kw):
    if len(mobs) == 1 and type(mobs[0]) is MathTex and not kw:
        groups = _terms(mobs[0])
        if len(groups) >= 3:
            return Build(mobs[0], groups)
    return _PlainFadeIn(*mobs, **kw)


# ---- small pictures beside summary lines ---------------------------------------
def icon(kind):
    def rays(c=ORIGIN, r0=0.1, r1=0.32, n=6, col=EC, inward=False):
        g = VGroup()
        for a in np.linspace(0, TAU, n, endpoint=False):
            u = np.array([np.cos(a), np.sin(a), 0.0])
            p, q = c + r0 * u, c + r1 * u
            g.add(arr(q, p, col, 2.5, 0.08) if inward else arr(p, q, col, 2.5, 0.08))
        return g

    def curve(f, col, a=-0.35, b=0.35):
        return ParametricFunction(lambda t: np.array([t, f(t), 0.0]), t_range=[a, b, 0.02], color=col, stroke_width=3)

    def plate(y=0.0, col=GREY_B):
        return Line(P2(-0.35, y), P2(0.35, y), color=col, stroke_width=5)

    if kind == "charge":
        return VGroup(rays(), Dot(radius=0.09, color=RHO))
    if kind == "eqs":
        return VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.6, height=0.11, color=c, stroke_width=2).set_fill(c, 0.5).shift(UP * (0.24 - 0.16 * i)) for i, c in enumerate([EC, BC, EC, BC])])
    if kind == "pot":
        return VGroup(*[Circle(radius=r, color=PHI, stroke_width=2.5) for r in (0.1, 0.21, 0.32)])
    if kind == "wave":
        return curve(lambda t: 0.2 * np.sin(14 * t), GF)
    if kind == "region":
        return VGroup(Ellipse(width=0.7, height=0.5, color=RHO, stroke_width=4), Dot(P2(-0.1, 0.05), radius=0.06, color=EC), Dot(P2(0.12, -0.07), radius=0.06, color=BC))
    if kind == "one":
        return VGroup(Circle(radius=0.3, color=EC, stroke_width=3), VMobject(color=GF, stroke_width=5).set_points_as_corners([P2(-0.14, 0.0), P2(-0.03, -0.12), P2(0.16, 0.13)]))
    if kind == "spike":
        return VGroup(plate(-0.25), curve(lambda t: -0.25 + 0.55 * np.exp(-(t / 0.08) ** 2), GF))
    if kind == "grounded":
        return VGroup(Line(P2(0, 0.3), P2(0, -0.05), color=WHITE, stroke_width=3), *[Line(P2(-w, y), P2(w, y), color=GREY_B, stroke_width=3) for w, y in [(0.28, -0.05), (0.18, -0.17), (0.08, -0.29)]])
    if kind == "mirror":
        return VGroup(DashedLine(P2(-0.35, 0), P2(0.35, 0), color=GREY_B, stroke_width=2), chg(P2(0, 0.22), 1, 0.11), chg(P2(0, -0.22), -1, 0.11))
    if kind == "sphere":
        return VGroup(Circle(radius=0.26, color=GREY_B, stroke_width=3).shift(LEFT * 0.08), chg(P2(0.32, 0), 1, 0.09), chg(P2(0.02, 0), -1, 0.07))
    if kind == "sine":
        return VGroup(curve(lambda t: 0.16 + 0.12 * np.sin(13 * t), EC), curve(lambda t: -0.3 + 0.3 * np.exp(-3 * (t + 0.35)), RHO))
    if kind == "legendre":
        return VGroup(plate(0.0, GREY_D), curve(lambda t: 0.28 * 0.5 * (5 * (t / 0.35) ** 3 - 3 * (t / 0.35)), PHI))
    if kind == "bessel":
        return VGroup(plate(0.0, GREY_D), curve(lambda t: 0.3 * np.cos(17 * t) * np.exp(-1.8 * abs(t)), GF, 0.0, 0.7).shift(LEFT * 0.35))
    if kind == "falloff":
        return VGroup(plate(-0.28, GREY_D), curve(lambda t: -0.28 + 0.56 * np.exp(-4.5 * (t + 0.35)), RHO))
    if kind == "moments":
        return VGroup(Dot(P2(-0.3, 0), radius=0.09, color=RHO), arr(P2(-0.05, -0.2), P2(-0.05, 0.25), WHITE, 3, 0.1), *[Dot(P2(0.28, y), radius=0.06, color=c) for y, c in [(0.2, REDc), (0.0, BLUEc), (-0.2, REDc)]])
    if kind == "dipole":
        return VGroup(chg(P2(0, 0.17), 1, 0.11), chg(P2(0, -0.17), -1, 0.11), Arc(radius=0.34, start_angle=-0.9, angle=1.8, color=EC, stroke_width=2.5), Arc(radius=0.34, start_angle=PI - 0.9, angle=1.8, color=EC, stroke_width=2.5))
    if kind == "origin":
        return VGroup(arr(P2(-0.3, -0.25), P2(0.35, -0.25), GREY_B, 2.5, 0.09), arr(P2(-0.3, -0.25), P2(-0.3, 0.32), GREY_B, 2.5, 0.09), Dot(P2(0.08, 0.08), radius=0.08, color=RHO))
    if kind == "polar":
        return VGroup(*[arr(P2(-0.25, y), P2(0.25, y), WHITE, 3, 0.1) for y in (-0.2, 0.0, 0.2)])
    if kind == "bound":
        g = VGroup(Rectangle(width=0.5, height=0.55, color=GREY_B, stroke_width=2).set_fill(GREY_D, 0.4))
        for y in (-0.15, 0.15):
            g.add(chg(P2(-0.3, y), -1, 0.07), chg(P2(0.3, y), 1, 0.07))
        return g
    if kind == "free":
        return VGroup(rays(col=EC), chg(ORIGIN, 1, 0.11))
    if kind == "capacitor":
        return VGroup(plate(0.27, WHITE), plate(-0.27, WHITE), Rectangle(width=0.5, height=0.28, color=GREY_B, stroke_width=2).set_fill(GREY_D, 0.6))
    if kind == "laplace":
        return VGroup(*[Circle(radius=r, color=BC, stroke_width=2.5) for r in (0.14, 0.3)], Dot(radius=0.04, color=BC))
    if kind == "surfcurrent":
        return VGroup(Rectangle(width=0.36, height=0.6, color=GREY_B, stroke_width=2).set_fill(GREY_D, 0.4), arr(P2(-0.3, -0.25), P2(-0.3, 0.25), RHO, 3, 0.1), arr(P2(0.3, 0.25), P2(0.3, -0.25), RHO, 3, 0.1))
    if kind == "swap":
        return VGroup(arr(P2(-0.3, 0.12), P2(0.3, 0.12), EC, 3, 0.12), arr(P2(0.3, -0.12), P2(-0.3, -0.12), BC, 3, 0.12))
    if kind == "crowd":
        return VGroup(Circle(radius=0.17, color=GREY_B, stroke_width=2).set_fill(GREY_D, 0.6), *[curve(lambda t, s=s: s * (0.28 - 0.18 * np.exp(-(t / 0.15) ** 2)), BC) for s in (1, -1)], plate(0.0, BC))
    if kind == "nomono":
        return VGroup(Ellipse(width=0.7, height=0.45, color=BC, stroke_width=3), Triangle(color=BC, fill_opacity=1, stroke_width=0).scale(0.07).rotate(-PI / 2).shift(UP * 0.225))
    if kind == "loop":
        return VGroup(Ellipse(width=0.62, height=0.24, color=RHO, stroke_width=4).shift(DOWN * 0.15), arr(P2(0, -0.15), P2(0, 0.33), BC, 3, 0.11))
    if kind == "torque":
        return VGroup(arr(P2(0, 0), P2(0.24, 0.24), WHITE, 3, 0.1), arr(P2(-0.35, -0.2), P2(0.35, -0.2), BC, 3, 0.1), CurvedArrow(P2(0.1, 0.34), P2(0.36, 0.0), angle=-1.6, color=RHO, stroke_width=3, tip_length=0.1))
    raise ValueError(kind)


def with_icons(pills, kinds):
    """each summary line gets its own small picture on the left"""
    assert len(pills) == len(kinds)
    rows = VGroup()
    for p, k in zip(pills, kinds):
        p.shift(RIGHT * 0.45)
        rows.add(VGroup(icon(k).move_to(P2(p.get_left()[0] - 0.6, p.get_center()[1])), p))
    return rows


class PH(LayoutMixin, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")

    def title_card(self, num, title, course="PHY 552: Classical Electrodynamics"):
        a = Text(num, font_size=30, color=GLD).shift(UP * 0.9)
        b = Text(wrap(title, 12.0, 46), font_size=46, color=WHITE, line_spacing=0.9).next_to(a, DOWN, buff=0.35)
        c = Text(course, font_size=24, color=GREY_B).next_to(b, DOWN, buff=0.4)
        self.play(FadeIn(a), run_time=1)
        self.play(Write(b), run_time=1.5)
        self.play(FadeIn(c), run_time=1)
        self.wait(1.5)

    def end_card(self, num, title, course="PHY 552: Classical Electrodynamics"):
        n = Text("Next", font_size=26, color=GREY_B).shift(UP * 1.4)
        a = Text(num, font_size=30, color=GLD).next_to(n, DOWN, buff=0.3)
        b = Text(wrap(title, 12.0, 44), font_size=44, color=WHITE, line_spacing=0.9).next_to(a, DOWN, buff=0.3)
        c = Text(course, font_size=22, color=GREY_B).next_to(b, DOWN, buff=0.45)
        self.play(FadeIn(n), run_time=1)
        self.play(FadeIn(a), run_time=1)
        self.play(Write(b), run_time=1.5)
        self.play(FadeIn(c), run_time=1)
        self.wait(4.5)
