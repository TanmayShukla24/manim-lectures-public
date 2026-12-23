"""Small helpers for the videos of agent C. dsalib and common are not edited.

Steps given to nar are written as lambdas. A `.animate` call built early shares one
target per mobject, so it must be built at the moment it is played.
"""
import inspect
from dsalib import *


def _resolve(st):
    if inspect.isfunction(st):
        st = st()
    if st is None:
        return []
    if isinstance(st, (list, tuple)):
        out = []
        for x in st:
            out += _resolve(x)
        return out
    if isinstance(st, Wait):
        return []
    return [st]


def lazy_nar(self, text, *steps, quiet=False):
    ts = self.tsay(text)
    if len(steps) >= len(ts.ch):
        ts.dyn = len(steps)
    with ts:
        for st in steps:
            anims = _resolve(st)
            if not anims:
                anims = [Animation(VMobject(), run_time=1)]
            self.play(*anims)


def box(A, i, fill=None, edge=None, op=0.5):
    a = A.r[i].animate
    if fill is not None:
        a = a.set_fill(fill, op)
    if edge is not None:
        a = a.set_stroke(edge, 5)
    return a


def plain(A, i):
    return A.r[i].animate.set_fill(BG, 1).set_stroke(GREY_B, 3)


def tx(s, x, y, fs=24, col=WHITE, w=None):
    t = Text(s, font_size=fs, color=col)
    if w:
        t.fit(w)
    return t.move_to(P2(x, y))


def mono(s, x, y, fs=28, col=WHITE, w=None):
    t = Text(s, font=MONO, font_size=fs, color=col)
    if w:
        t.fit(w)
    return t.move_to(P2(x, y))


def mt(s, x, y, fs=36, col=WHITE, w=None):
    t = MathTex(s, font_size=fs, color=col)
    if w:
        t.fit(w)
    return t.move_to(P2(x, y))


def bdg(s, x, y, col, fs=22):
    return badge(s, col, fs=fs).move_to(P2(x, y))


def cell(v, x, y, s=0.5, col=GREY_B, fill=None, fs=22):
    r = Square(side_length=s * 0.94, color=col, stroke_width=2.5).set_fill(fill or BG, 0.45 if fill else 1)
    r.move_to(P2(x, y))
    t = Text(str(v), font_size=fs, color=WHITE).move_to(r)
    return VGroup(r, t)


def cells(vals, x, y, s=0.5, col=GREY_B, fills=None, fs=22):
    n = len(vals)
    x0 = x - (n - 1) * s / 2
    return VGroup(*[cell(v, x0 + i * s, y, s, col, (fills or {}).get(i), fs) for i, v in enumerate(vals)])


def recap_row(pic, text, y):
    pic.fit(3.6)
    if pic.height > 0.8:
        pic.scale_to_fit_height(0.8)
    pic.move_to(P2(-4.4, y))
    t = Text(text, font_size=26, color=WHITE).fit(8.2)
    t.move_to(P2(-2.0, y), aligned_edge=LEFT)
    return VGroup(pic, t)


def blank(A, idx):
    """empty some cells of an AV; returns the fade outs"""
    out = []
    for i in idx:
        out.append(FadeOut(A.t[i]))
        A.t[i] = Text("", font_size=A.fs).move_to(A.c[i])
    return out
