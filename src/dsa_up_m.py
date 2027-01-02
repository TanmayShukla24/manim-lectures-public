"""Helpers for the deep versions of videos 4.1, 4.3 and 4.5.

Narration steps may be lambdas (or lists that contain lambdas): they are built at the
moment they are played, which is what .animate needs. Omega sits in the bottom left strip.
"""
from types import FunctionType, MethodType
from dsalib import *
from omega import Omega


def _flat(st, out):
    if isinstance(st, (FunctionType, MethodType)):
        st = st()
    if st is None:
        return out
    if isinstance(st, (list, tuple)):
        for x in st:
            _flat(x, out)
    else:
        out.append(st)
    return out


class Win:
    """array with a lo/hi window and a mid pointer"""
    def __init__(s, vals, cx=-3.25, y=1.0, w=0.8, fs=30, idx=True):
        s.A = AV(vals, cx=cx, y=y, w=w, fs=fs, idx=idx)
        s.n, s.w, s.g = len(vals), w, s.A.g
        s.lo = Ptr(s.A, "lo", 0, GLD)
        s.hi = Ptr(s.A, "hi", s.n - 1, GLD)
        s.md = Ptr(s.A, "mid", s.n // 2, BLUEc, up=True)

    def x(s, i):
        return s.A.c[0][0] + i * s.w

    def pos(s, p, i, dx=0.0):
        return P2(s.x(i) + dx, p.g.get_center()[1])

    def paint(s, lo=0, hi=None, mid=None, ans=()):
        hi = s.n - 1 if hi is None else hi
        out = []
        for i in range(s.n):
            on = lo <= i <= hi
            fc, fo = (GRNc, 0.45) if i in ans else ((BG, 1) if on else (REDc, 0.22))
            sc, sw = (GLD, 6) if i == mid else ((GRNc, 5) if i in ans else (GREY_B, 3))
            out.append(s.A.r[i].animate.set_fill(fc, fo).set_stroke(sc, sw))
            out.append(s.A.t[i].animate.set_opacity(1 if (on or i in ans or i == mid) else 0.35))
        return out

    def lh(s, lo, hi):
        d = 0.22 if lo == hi else 0.0
        return [s.lo.g.animate.move_to(s.pos(s.lo, lo, -d)), s.hi.g.animate.move_to(s.pos(s.hi, hi, d))]

    def mid(s, i):
        return s.md.g.animate.move_to(s.pos(s.md, i))

    def place(s, lo, hi, mid=None):
        """jump the pointers before they are shown"""
        s.lo.g.move_to(s.pos(s.lo, lo, -0.22 if lo == hi else 0))
        s.hi.g.move_to(s.pos(s.hi, hi, 0.22 if lo == hi else 0))
        if mid is not None:
            s.md.g.move_to(s.pos(s.md, mid))

    def inp(s):
        return [FadeIn(s.lo.g), FadeIn(s.hi.g)]


def mini(vals, pos=ORIGIN, on=(), green=(), red=(), w=0.42):
    g = VGroup()
    for i, v in enumerate(vals):
        r = Square(side_length=w * 0.94, color=GREY_B, stroke_width=2).set_fill(BG, 1)
        if i in on:
            r.set_fill(GLD, 0.35)
        if i in red:
            r.set_fill(REDc, 0.35)
        if i in green:
            r.set_fill(GRNc, 0.5)
        r.move_to(RIGHT * w * i)
        c = VGroup(r)
        if v != "":
            c.add(Text(str(v), font_size=20).move_to(r))
        g.add(c)
    return g.move_to(pos)


def txt(s, x, y, fs=26, col=WHITE, w=6.3):
    return Text(s, font_size=fs, color=col).fit(w).move_to(P2(x, y))


def tex(s, x, y, fs=36, col=WHITE, w=6.3):
    return MathTex(s, font_size=fs, color=col).fit(w).move_to(P2(x, y))


def lines(items, x, y, dy=0.55, fs=24, w=6.0, col=WHITE):
    """left aligned lines; returns a list of mobjects"""
    out = []
    for k, it in enumerate(items):
        s, c = it if isinstance(it, tuple) else (it, col)
        t = Text(s, font_size=fs, color=c).fit(w)
        t.move_to(P2(x, y - k * dy), aligned_edge=LEFT)
        out.append(t)
    return out


def code(src, y=2.65, lh=0.33, x=0.35, w=6.15, fs=20):
    return CP(src, x, y, fs=fs, lh=lh, w=w)


class Deep(DS):
    _om = None

    def play(self, *args, **kw):
        flat = _flat(list(args), [])
        if not flat:
            flat = [Animation(VMobject(), run_time=1)]
        super().play(*flat, **kw)

    def talk(self, x=-3.25, y=-1.95, fs=24, w=6.2):
        """returns say(text, colour): a step that replaces one status line"""
        cur = [None]

        def say(s, col=GLD):
            def f():
                new = Text(s if s else " ", font_size=fs, color=col).fit(w).move_to(P2(x, y))
                old, cur[0] = cur[0], new
                return ([FadeOut(old)] if old is not None else []) + [FadeIn(new)]
            return f
        return say

    def ask(self, q, pose="curious", y=-3.25):
        """a step: Omega appears with a question"""
        def f():
            om = Omega(pose).scale(0.40).move_to([-6.4, y, 0])
            t = Text(q, font_size=24, color=WHITE)
            e = Ellipse(width=t.width + 0.9, height=t.height + 0.55).set_stroke(WHITE, 3).set_fill("#0d1117", 0.95)
            e.move_to([om.get_right()[0] + 0.3 + e.width / 2, y + 0.05, 0])
            t.move_to(e)
            x0 = e.get_left()[0]
            tail = VMobject().set_points_as_corners(
                [[x0 + 0.06, y + 0.19, 0], [om.get_right()[0] + 0.02, y, 0], [x0 + 0.06, y - 0.09, 0]])
            tail.set_stroke(WHITE, 3).set_fill("#0d1117", 0.95)
            b = VGroup(e, tail, t)
            b.is_narrator = True
            self._om = (om, b)
            return [FadeIn(om), FadeIn(b)]
        return f

    def hush(self):
        def f():
            if self._om is None:
                return []
            om, b = self._om
            self._om = None
            return [FadeOut(om), FadeOut(b)]
        return f

    def cases(self, rows, y=2.35, dy=1.05, px=-4.6, tx=-2.35):
        """edge case rows: (picture, text). returns list of VGroups"""
        out = []
        for k, (pic, s) in enumerate(rows):
            yy = y - k * dy
            pic.fit(4.0).move_to(P2(px, yy))
            t = Text(s, font_size=24, color=WHITE).fit(9.0)
            t.move_to(P2(tx, yy), aligned_edge=LEFT)
            out.append(VGroup(pic, t))
        return out

    def costs(self, time, space, y=-2.0):
        a = VGroup(Text("time", font_size=28, color=GREY_B), MathTex(time, font_size=44, color=GRNc)).arrange(RIGHT, buff=0.3)
        b = VGroup(Text("extra space", font_size=28, color=GREY_B), MathTex(space, font_size=44, color=GRNc)).arrange(RIGHT, buff=0.3)
        return VGroup(a, b).arrange(RIGHT, buff=1.4).move_to(P2(0, y))

    def recap_rows(self, rows):
        gap = min(1.1, 5.4 / len(rows))
        return self.cases(rows, y=2.2, dy=gap)
