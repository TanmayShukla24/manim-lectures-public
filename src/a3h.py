"""Shared helpers for d30 to d34. Use after `from dsalib import *`:  from a3h import *
DS here: one step per sentence; a step may be a lambda (built when played) or Q(step, step, ...) for several plays in one sentence."""
import inspect
import dsalib
from dsalib import *


class Q(list):
    """several plays, one after another, during the same sentence"""

    def __init__(self, *steps):
        super().__init__(steps)


class DS(dsalib.DS):
    def nar(self, text, *steps, quiet=False):
        ts = self.tsay(text)
        assert len(steps) == len(ts.ch), (len(steps), len(ts.ch), text)
        ts.dyn = len(steps)
        with ts:
            for j, st in enumerate(steps):
                for sub in (st if isinstance(st, Q) else [st]):
                    if inspect.isfunction(sub):
                        sub = sub()
                    ts.k = j
                    if isinstance(sub, (list, tuple)):
                        self.play(*sub)
                    else:
                        self.play(sub)

    def head_in(self, txt):
        h = self.title_bar(txt)
        self.play(FadeIn(h), run_time=0.8)
        return h

    def recap(self, title, lines, pics, text_x=-2.4):
        """lines: the spoken sentences after the first; pics: one small picture per row"""
        n = len(lines)
        gap = min(0.95, 5.2 / max(n - 1, 1))
        top = 1.95
        rows = []
        for k, (s, p) in enumerate(zip(lines, pics)):
            y = top - k * gap
            p.move_to(P2(-4.5, y))
            t = Text(s, font_size=24, color=WHITE, line_spacing=0.6).fit(8.0)
            t.move_to(P2(text_x, y), aligned_edge=LEFT)
            rows.append(VGroup(p, t))
        return rows


def mini(vals, cols=None, w=0.46):
    """tiny array picture; cols: dict index -> colour"""
    cols = cols or {}
    g = VGroup()
    for i, v in enumerate(vals):
        r = Square(side_length=w, color=GREY_B, stroke_width=2)
        r.set_fill(cols.get(i, BG), 0.55 if i in cols else 1).move_to(P2(i * w, 0))
        g.add(VGroup(r, Text(str(v), font_size=20, color=WHITE).move_to(r)))
    return g


class MG:
    """matrix grid of cells"""

    def __init__(s, vals, cx, cy, w=0.8, fs=28):
        s.R = len(vals)
        s.C = len(vals[0])
        s.w = w
        s.fs = fs
        s.c = [[P2(cx + (j - (s.C - 1) / 2) * w, cy - (i - (s.R - 1) / 2) * w) for j in range(s.C)] for i in range(s.R)]
        s.r = [[Square(side_length=w * 0.94, color=GREY_B, stroke_width=3).set_fill(BG, 1).move_to(s.c[i][j]) for j in range(s.C)] for i in range(s.R)]
        s.t = [[Text(str(v), font_size=fs, color=WHITE).move_to(s.c[i][j]) for j, v in enumerate(row)] for i, row in enumerate(vals)]
        for row in s.t:
            for x in row:
                x.set_z_index(2)
        s.g = VGroup(*[x for row in s.r for x in row], *[x for row in s.t for x in row])

    def fill(s, i, j, col, op=0.55):
        return s.r[i][j].animate.set_fill(col, op)

    def clr(s, i, j):
        return s.r[i][j].animate.set_fill(BG, 1)

    def setv(s, i, j, v, col=WHITE):
        new = Text(str(v), font_size=s.fs, color=col).move_to(s.c[i][j])
        return Transform(s.t[i][j], new)


class AV(dsalib.AV):
    """values stay drawn above every cell, so they can travel between cells"""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        for t in self.t:
            t.set_z_index(2)


class CP(dsalib.CP):
    """two-space indents, so long lines keep their size on wider Linux fonts"""

    def __init__(self, lines, *a, **k):
        ind = [len(l) - len(l.lstrip(" ")) for l in lines]
        if 2 not in ind:
            lines = [" " * (n // 2) + l.lstrip(" ") for n, l in zip(ind, lines)]
        super().__init__(lines, *a, **k)


def fills(A, idx, col, op=0.55):
    return [A.fill(i, col, op) for i in idx]


def clrs(A, idx=None):
    return [A.clr(i) for i in (range(A.n) if idx is None else idx)]


def txt(s, x, y, col=WHITE, fs=24, left=False):
    t = Text(s, font_size=fs, color=col)
    if left:
        t.move_to(P2(x, y), aligned_edge=LEFT)
    else:
        t.move_to(P2(x, y))
    return t


def mt(tex, x, y, col=WHITE, fs=36):
    return MathTex(tex, font_size=fs, color=col).move_to(P2(x, y))


def arcswap(A, i, j):
    """swap two array values along arcs (keeps A.t in step with the cells)"""
    a = A.t[i].animate(path_arc=PI * 0.6).move_to(A.c[j])
    b = A.t[j].animate(path_arc=PI * 0.6).move_to(A.c[i])
    A.t[i], A.t[j] = A.t[j], A.t[i]
    return [a, b]


def mswap(M_, p, q):
    (i, j), (k, l) = p, q
    a = M_.t[i][j].animate(path_arc=PI * 0.5).move_to(M_.c[k][l])
    b = M_.t[k][l].animate(path_arc=PI * 0.5).move_to(M_.c[i][j])
    M_.t[i][j], M_.t[k][l] = M_.t[k][l], M_.t[i][j]
    return [a, b]


def tag(n, name, col, x=-3.2, y=2.6):
    return badge(f"{n}: {name}", col, fs=22).move_to(P2(x, y))


def frame(A, l, r, col=GLD, pad=0.06):
    """rectangle around cells l..r of an AV"""
    w = A.c[r][0] - A.c[l][0] + A.w + pad
    return Rectangle(width=w, height=A.w + pad, color=col, stroke_width=6).move_to((A.c[l] + A.c[r]) / 2)
