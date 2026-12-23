import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from kit.layout import LayoutMixin
import contourpy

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


def tg(s, pos, col=GREY_B, fs=24, w=6.0, edge=None):
    t = Text(wrap(s, w, fs), font_size=fs, color=col, line_spacing=0.9)
    t.move_to(pos)
    return t


def ttl(s, col=GLD):
    return Text(s, font_size=34, color=col).to_edge(UP, buff=0.4)


def pill(txt, col, w=3.0, h=0.8, fs=24):
    t = Text(txt, font_size=fs, color=WHITE)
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
