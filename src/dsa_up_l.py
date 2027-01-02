"""Narrator and small text helpers for videos 4.4, 5.1, 5.2 (Omega sits in the bottom left strip)."""
from dsalib import *
from chelp import lazy_nar, box, plain, tx, mono, mt, bdg, cell, cells, recap_row
from omega import Omega


def side_bubble(text, who, fs=24, side=1):
    """speech bubble beside Omega (to the right for side=1, to the left for side=-1)"""
    t = Text(text, font_size=fs, color=WHITE)
    e = Ellipse(width=t.width + 0.9, height=t.height + 0.55).set_stroke(WHITE, 3).set_fill("#0d1117", 0.95)
    e.move_to([who.get_center()[0] + side * (who.width / 2 + 0.35 + e.width / 2), who.get_center()[1] + 0.05, 0])
    t.move_to(e)
    x = e.get_left()[0] if side > 0 else e.get_right()[0]
    y = e.get_center()[1]
    tip = [who.get_center()[0] + side * (who.width / 2 + 0.05), y - 0.05, 0]
    tail = VMobject().set_points_as_corners([[x + side * 0.06, y + 0.14, 0], tip, [x + side * 0.06, y - 0.14, 0]])
    tail.set_stroke(WHITE, 3).set_fill("#0d1117", 0.95)
    out = VGroup(e, tail, t)
    out.is_narrator = True
    return out


class Talk(DS):
    """DS with lazy narration steps and an Omega that can ask and leave"""
    nar = lazy_nar
    _om = None

    def ask(self, text, pose="curious", x=-6.35, y=-3.25, side=1):
        """a step: Omega appears with a question"""
        def f():
            om = Omega(pose).scale(0.42).move_to([x, y, 0])
            b = side_bubble(text, om, side=side)
            self._om = (om, b)
            return [FadeIn(om), FadeIn(b)]
        return f

    def hush(self):
        """a step: Omega and the bubble leave"""
        def f():
            if self._om is None:
                return []
            om, b = self._om
            self._om = None
            return [FadeOut(om), FadeOut(b)]
        return f

    def swapper(self, pos, fs=26, w=6.4):
        """one line of text at a fixed place that can be replaced"""
        cur = [None]

        def say(txt, col=GLD):
            def f():
                new = Text(txt if txt else " ", font_size=fs, color=col).fit(w).move_to(pos)
                old, cur[0] = cur[0], new
                return ([FadeOut(old)] if old is not None else []) + [FadeIn(new)]
            return f
        return say


def pnote(s, y, col=WHITE, x=0, fs=28, w=12.6):
    return tx(s, x, y, fs, col, w)


def eg_row(y, inp, out, why="", col=GRNc):
    """an edge case: input, result, reason"""
    a = mono(inp, -4.4, y, 30, BLUEc, w=4.2)
    b = mono(out, -0.9, y, 30, col, w=2.4)
    c = tx(why, 3.6, y, 25, GREY_B, w=6.0)
    return VGroup(a, b, c)


def costs(time, space, y=-2.9):
    return VGroup(cost("time", time, GRNc, P2(-2.8, y), 40), cost("extra memory", space, GRNc, P2(2.8, y), 40))
