from dsalib import *
from types import FunctionType


def hold():
    return Animation(VectorizedPoint(), run_time=1)


class Win:
    """array with a lo/hi window and a mid pointer"""
    def __init__(s, vals, cx, y, w=0.8, fs=28, idx=True):
        s.A = AV(vals, cx=cx, y=y, w=w, fs=fs, idx=idx)
        s.n = len(vals)
        s.w = w
        s.g = s.A.g
        s.lo = Ptr(s.A, "lo", 0, GLD)
        s.hi = Ptr(s.A, "hi", s.n - 1, GLD)
        s.md = Ptr(s.A, "mid", s.n // 2, BLUEc, up=True)

    def x(s, i):
        return s.A.c[0][0] + i * s.w

    def pos(s, p, i, dx=0.0):
        return P2(s.x(i) + dx, p.g.get_center()[1])

    def paint(s, lo=0, hi=None, mid=None, ans=(), bad=()):
        hi = s.n - 1 if hi is None else hi
        out = []
        for i in range(s.n):
            on = lo <= i <= hi and i not in bad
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

    def inp(s):
        return [FadeIn(s.lo.g), FadeIn(s.hi.g)]


def mini(vals, pos, on=(), green=(), w=0.42):
    g = VGroup()
    for i, v in enumerate(vals):
        r = Square(side_length=w * 0.94, color=GREY_B, stroke_width=2).set_fill(BG, 1)
        if i in on:
            r.set_fill(GLD, 0.3)
        if i in green:
            r.set_fill(GRNc, 0.5)
        r.move_to(RIGHT * w * i)
        c = VGroup(r)
        if v != "":
            c.add(Text(str(v), font_size=20).move_to(r))
        g.add(c)
    return g.move_to(pos)


class BS(DS):
    def play(self, *args, **kw):
        flat = []
        for a in args:
            if isinstance(a, FunctionType):
                a = a()
            if isinstance(a, (list, tuple)):
                flat.extend(a)
            else:
                flat.append(a)
        super().play(*flat, **kw)

    def recap_rows(self, rows):
        """rows: list of (mini picture, text); returns list of VGroups laid out"""
        out = []
        n = len(rows)
        gap = min(1.15, 5.2 / n)
        for i, (pic, txt) in enumerate(rows):
            y = 2.0 - i * gap
            pic.move_to(P2(-4.3, y))
            t = Text(txt, font_size=25, color=WHITE).fit(8.2)
            t.move_to(P2(-1.7, y), aligned_edge=LEFT)
            out.append(VGroup(pic, t))
        return out



class Cut:
    """a sorted array with a movable cut; index i means i values on the left side"""
    def __init__(s, vals, y, name, w=0.78, x0=-5.55):
        s.v, s.y, s.w, s.x0 = vals, y, w, x0
        cx = x0 + len(vals) * w / 2
        s.A = AV(vals, cx=cx, y=y, w=w, fs=30, idx=False)
        s.name = Text(name, font_size=28, color=BLUEc).move_to(P2(x0 - 0.45, y))
        s.line = Line(P2(x0, y - 0.62), P2(x0, y + 0.62), color=GLD, stroke_width=8)
        s.g = VGroup(s.A.g, s.name)

    def cut(s, i, bad=False):
        col = REDc if bad else GLD
        out = [s.line.animate.set_x(s.x0 + i * s.w).set_color(col)]
        for k in range(len(s.v)):
            out.append(s.A.r[k].animate.set_fill(col if k < i else BG, 0.35 if k < i else 1))
        return out


def checks(a, b, i, j, pos):
    inf = 10 ** 9
    l1 = a[i - 1] if i else -inf
    r1 = a[i] if i < len(a) else inf
    l2 = b[j - 1] if j else -inf
    r2 = b[j] if j < len(b) else inf

    def one(l, r, ln, rn, dy):
        ok = l <= r
        f = lambda v: "-inf" if v == -inf else ("inf" if v == inf else str(v))
        t = f"{ln} = {f(l)}  {'<=' if ok else '>'}  {rn} = {f(r)}"
        return Text(t, font_size=26, color=GRNc if ok else REDc).move_to(pos + DOWN * dy)
    return VGroup(one(l1, r2, "left a", "right b", 0), one(l2, r1, "left b", "right a", 0.48))


class D44(BS):
    def talk(self, pos, fs=26):
        cur = [VectorizedPoint(pos)]

        def say(txt, col=GLD):
            def f():
                new = Text(txt, font_size=fs, color=col).fit(6.0).move_to(pos)
                old = cur[0]
                cur[0] = new
                return [FadeOut(old), FadeIn(new)]
            return f
        return say

    def checker(self, a, b, pos):
        cur = [VectorizedPoint(pos)]

        def show(i, j):
            def f():
                new = checks(a, b, i, j, pos)
                old = cur[0]
                cur[0] = new
                return [FadeOut(old), FadeIn(new)]
            return f
        return show

    def sc00_title(self):
        self.title_card("DSA 4.4", "Binary search: hard problems")

    def sc00b_recap(self):
        g1 = VGroup(mini(["", "", "", "", ""], P2(0, 0), w=0.55), *[Dot(RIGHT * x * 0.55 + LEFT * 1.1, radius=0.15, color=GLD) for x in (0, 2, 4)]).move_to(P2(-3.3, 1.6))
        t1 = Text("maximise the minimum", font_size=28, color=BLUEc).move_to(P2(-3.3, 0.8))
        g2 = VGroup(*[Rectangle(width=w, height=0.55, color=PUR).set_fill(PUR, 0.35) for w in (1.2, 1.3, 1.1)]).arrange(RIGHT, buff=0.08).move_to(P2(3.3, 1.6))
        t2 = Text("minimise the maximum", font_size=28, color=PUR).move_to(P2(3.3, 0.8))
        A = Cut([2, 3, 6, 15], -0.9, "a", x0=-3.0)
        B = Cut([1, 3, 4, 7, 10, 12], -2.4, "b", x0=-3.0)
        self.nar("Last time we maximised minimums and minimised maximums.",
                 [FadeIn(g1), FadeIn(t1)], [FadeIn(g2), FadeIn(t2)])
        self.nar("Today come two famous problems on a pair of sorted arrays, where we search over where to cut.",
                 [FadeIn(A.g), FadeIn(B.g)], lambda: [FadeIn(A.line), FadeIn(B.line)],
                 lambda: A.cut(2) + B.cut(3))

    def sc01_median(self):
        title = self.title_bar("1. Median of two sorted arrays")
        a, b = [2, 3, 6, 15], [1, 3, 4, 7, 10, 12]
        A = Cut(a, 1.9, "a")
        B = Cut(b, 0.4, "b")
        merged = sorted(a + b)
        M = AV(merged, cx=-3.2, y=-1.2, w=0.55, fs=22, idx=False)
        ml = Text("merged: n + m values", font_size=22, color=REDc).move_to(P2(-3.2, -1.85))
        mid = Line(P2(-3.2, -0.75), P2(-3.2, -1.65), color=GLD, stroke_width=7)
        show = self.checker(a, b, P2(-3.2, -1.0))
        say = self.talk(P2(-3.2, -2.25))
        il = Var("i", "?", P2(-1.9, 2.75), GLD, 30)
        jl = Var("j", "?", P2(-1.9, -0.35), GLD, 30)
        br = VGroup(VGroup(badge("Brute", REDc, fs=20), MathTex("O(n+m)", font_size=32, color=REDc)).arrange(RIGHT, buff=0.15),
                    VGroup(badge("Best", GRNc, fs=20), MathTex(r"O(\log \min(n,m))", font_size=32, color=GRNc)).arrange(RIGHT, buff=0.15)
                    ).arrange(RIGHT, buff=0.25).fit(6.55).move_to(P2(-3.25, -3.2))
        cp = CP(["double median(vector<int>& a, vector<int>& b) {",
                 "    if (a.size() > b.size()) return median(b, a);",
                 "    int n = a.size(), m = b.size();",
                 "    int half = (n + m + 1) / 2, lo = 0, hi = n;",
                 "    while (lo <= hi) {",
                 "        int i = (lo + hi) / 2, j = half - i;",
                 "        int l1 = i > 0 ? a[i-1] : INT_MIN;",
                 "        int r1 = i < n ? a[i] : INT_MAX;",
                 "        int l2 = j > 0 ? b[j-1] : INT_MIN;",
                 "        int r2 = j < m ? b[j] : INT_MAX;",
                 "        if (l1 > r2) hi = i - 1;",
                 "        else if (l2 > r1) lo = i + 1;",
                 "        else {",
                 "            if ((n + m) % 2) return max(l1, l2);",
                 "            return (max(l1, l2)",
                 "                    + (double)min(r1, r2)) / 2;",
                 "        }",
                 "    }",
                 "    return 0;",
                 "}"], 0.45, 2.85, fs=20, lh=0.31, w=6.1)
        res = MathTex(r"\text{median} = \frac{\max(3, 4) + \min(6, 7)}{2} = 5", font_size=36, color=GRNc).move_to(P2(-3.2, -2.35))
        self.nar("We have two sorted arrays and want the median of all values together.",
                 [FadeIn(title), FadeIn(A.g)], FadeIn(B.g))
        self.nar("Merging costs order n plus m.",
                 [FadeIn(M.g), FadeIn(ml)], FadeIn(br[0]))
        self.nar("But we only need the boundary between the lower half and the upper half.",
                 Create(mid), lambda: [M.r[i].animate.set_fill(GLD, 0.4) for i in range(5)] + [FadeIn(br[1])])
        self.nar("Choose how many values the lower half takes from the first array.",
                 lambda: [FadeOut(M.g), FadeOut(ml), FadeOut(mid), FadeIn(A.line), FadeIn(il.t)],
                 lambda: A.cut(2) + [il.set(2)])
        self.nar("The rest must come from the second.",
                 lambda: [FadeIn(B.line), FadeIn(jl.t)], lambda: B.cut(3) + [jl.set(3)])
        self.nar("A cut is correct when each left side is no larger than the other right side.",
                 show(2, 3), lambda: [FadeIn(cp.g)], lambda: cp.show(10))
        self.nar("If the first left value is too big, move the cut left, otherwise move it right.",
                 lambda: A.cut(4, True) + B.cut(1) + [il.set(4), jl.set(1)] + show(4, 1)() + say("trial cut: 15 is too big, move left", REDc)() + [cp.show(10)],
                 lambda: A.cut(0, True) + B.cut(5) + [il.set(0), jl.set(5)] + show(0, 5)() + say("trial cut: 10 > 2, move right", REDc)() + [cp.show(11)])
        self.nar("The median here is five.",
                 lambda: A.cut(2) + B.cut(3) + [il.set(2), jl.set(3)] + show(2, 3)() + [cp.show(5)] + say(" ")(),
                 lambda: [FadeIn(res), cp.show(15)])

    def sc02_kth(self):
        title = self.title_bar("2. Kth element of two sorted arrays")
        a, b, k = [1, 4, 8, 10], [2, 3, 6, 7, 9], 5
        A = Cut(a, 1.9, "a")
        B = Cut(b, 0.4, "b")
        show = self.checker(a, b, P2(-3.2, -1.0))
        kv = Var("k", 5, P2(-1.4, 2.95), PUR, 30)
        cp = CP(["int kth(vector<int>& a, vector<int>& b, int k) {",
                 "    if (a.size() > b.size()) return kth(b, a, k);",
                 "    int n = a.size(), m = b.size();",
                 "    int lo = max(0, k - m), hi = min(k, n);",
                 "    while (lo <= hi) {",
                 "        int i = (lo + hi) / 2, j = k - i;",
                 "        int l1 = i > 0 ? a[i-1] : INT_MIN;",
                 "        int r1 = i < n ? a[i] : INT_MAX;",
                 "        int l2 = j > 0 ? b[j-1] : INT_MIN;",
                 "        int r2 = j < m ? b[j] : INT_MAX;",
                 "        if (l1 > r2) hi = i - 1;",
                 "        else if (l2 > r1) lo = i + 1;",
                 "        else return max(l1, l2);",
                 "    }",
                 "    return -1;",
                 "}"], 0.45, 2.7, fs=20, lh=0.36, w=6.1)
        left = Text("left part: i + j = k = 5 values", font_size=24, color=GLD).move_to(P2(-3.2, -0.35))
        rng = VGroup(MathTex(r"lo = \max(0,\, k-m) = \max(0,\, 0) = 0", font_size=32, color=BLUEc),
                     MathTex(r"hi = \min(k,\, n) = \min(5,\, 4) = 4", font_size=32, color=BLUEc)).arrange(DOWN, buff=0.2).move_to(P2(-3.2, -1.15))
        small = SurroundingRectangle(A.A.g, color=GRNc, stroke_width=4, buff=0.1)
        ans = Text("5th smallest = max(4, 6) = 6", font_size=30, color=GRNc).move_to(P2(-3.2, -2.05))
        br = VGroup(badge("Brute", REDc, fs=20), MathTex("O(k)", font_size=32, color=REDc),
                    badge("Best", GRNc, fs=20), MathTex(r"O(\log \min(n,m))", font_size=32, color=GRNc)).arrange(RIGHT, buff=0.16).move_to(P2(-3.2, -3.3))
        order = mini(sorted(a + b), P2(-3.2, -2.65), green=(4,), w=0.55)
        self.nar("The kth smallest element is the same cut, with a left part of size k.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(B.g), FadeIn(kv.t), FadeIn(cp.g), FadeIn(br)],
                 lambda: [FadeIn(A.line), FadeIn(B.line), FadeIn(left)],
                 lambda: A.cut(2) + B.cut(3) + [cp.show(5)])
        self.nar("We binary search the smaller array.", [Create(small)], lambda: cp.show(1))
        self.nar("The allowed range of cuts keeps both sides inside bounds.",
                 lambda: [FadeOut(left), FadeIn(rng), cp.show(3)],
                 lambda: A.cut(0) + B.cut(5), lambda: A.cut(4) + B.cut(1))
        self.nar("The fifth smallest is six.",
                 lambda: [FadeOut(rng), FadeOut(small), cp.show(5)] + A.cut(2) + B.cut(3),
                 show(2, 3), lambda: [cp.show(12), FadeIn(ans)], FadeIn(order))

    def sc03_fast(self):
        title = self.title_bar("3. Why it is fast")
        small = mini([2, 3, 6, 15], P2(0, 1.9), w=0.75)
        big = mini([""] * 20, P2(0, 0.6), w=0.55)
        sl = Text("smaller: n", font_size=26, color=GRNc).move_to(P2(-4.2, 1.9))
        bl = Text("larger: m", font_size=26, color=GREY_B).move_to(P2(0, -0.0))
        cuts = VGroup(*[Line(P2(-1.5 + 0.75 * i, 1.45), P2(-1.5 + 0.75 * i, 2.35), color=GLD, stroke_width=6) for i in range(5)])
        c1 = VGroup(Text("time", font_size=30, color=GREY_B), MathTex(r"O(\log \min(n, m))", font_size=52, color=GRNc)).arrange(RIGHT, buff=0.3).move_to(P2(0, -1.3))
        c2 = VGroup(Text("extra memory", font_size=30, color=GREY_B), MathTex("O(1)", font_size=52, color=GRNc)).arrange(RIGHT, buff=0.3).move_to(P2(0, -2.4))
        self.nar("We search only the smaller array.",
                 [FadeIn(title), FadeIn(small), FadeIn(big), FadeIn(sl), FadeIn(bl)], FadeIn(cuts))
        self.nar("So the cost is the log of the smaller size.",
                 FadeOut(VGroup(cuts[0], cuts[1])), FadeOut(VGroup(cuts[3], cuts[4])), FadeIn(c1))
        self.nar("No values are copied, so the memory is constant.", FadeIn(c2))

    def sc90_recap(self):
        title = self.title_bar("Recap")

        def cutpic(vals, i):
            g = mini(vals, ORIGIN, on=tuple(range(i)), w=0.5)
            x = g[i - 1].get_right()[0] + 0.015
            return VGroup(g, Line(P2(x, -0.33), P2(x, 0.33), color=GLD, stroke_width=6))
        rows = self.recap_rows([
            (cutpic([2, 3, 6, 15], 2), "A median is a cut into two halves"),
            (VGroup(cutpic([2, 3, 6, 15], 2), cutpic([1, 3, 4, 7], 3).shift(DOWN * 0.55)), "Cut one array, the other cut is forced"),
            (mini(["<=", "", "<="], ORIGIN, green=(0, 2), w=0.62), "Compare across the cut to know which way to move"),
            (mini([""] * 5, ORIGIN, green=(4,)), "The same method finds any kth element"),
        ])
        self.nar("To recap.", FadeIn(title))
        self.nar("A median is a cut into two halves.", FadeIn(rows[0]))
        self.nar("Cut one array, and the other cut is forced.", FadeIn(rows[1]))
        self.nar("Compare across the cut to know which way to move.", FadeIn(rows[2]))
        self.nar("The same method finds any kth element.", FadeIn(rows[3]))

    def sc99_end(self):
        self.end_card("DSA 4.5", "Binary search in two dimensions")
