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



class D41(BS):
    def talk(self, pos, fs=26):
        """returns say(text, colour): a step that replaces one status line at pos"""
        cur = [VectorizedPoint(pos)]

        def say(txt, col=GLD):
            def f():
                new = Text(txt, font_size=fs, color=col).fit(6.0).move_to(pos)
                old = cur[0]
                cur[0] = new
                return [FadeOut(old), FadeIn(new)]
            return f
        return say

    def brute(self, a, b, pos):
        g = VGroup(badge("Brute: scan", REDc), MathTex(a, font_size=34, color=REDc),
                   badge("Best: halve", GRNc), MathTex(b, font_size=34, color=GRNc)).arrange(RIGHT, buff=0.2)
        return g.move_to(pos)

    def sc00_title(self):
        self.title_card("DSA 4.1", "Binary search on arrays")

    def sc00b_recap(self):
        W = Win([1, 2, 4, 4, 4, 7, 9], 0, 1.0, w=1.0, fs=32)
        lb = Ptr(W.A, "lower bound", 2, GRNc)
        ub = Ptr(W.A, "upper bound", 5, GLD)

        def bars(vals, pos):
            g = VGroup(*[Rectangle(width=0.3, height=0.22 * v, stroke_width=1.5, color=BLUEc).set_fill(BLUEc, 0.4) for v in vals])
            g.arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
            return g.move_to(pos)
        rot = VGroup(bars([4, 5, 6, 7, 1, 2, 3], P2(0, 0.4)), Text("rotated", font_size=26, color=GLD).move_to(P2(0, -1.0))).shift(LEFT * 4.2)
        pair = VGroup(mini([1, 1, 2, 2, 3, 4, 4], P2(0, 0.4)), Text("paired", font_size=26, color=GLD).move_to(P2(0, -1.0)))
        bump = VGroup(bars([1, 2, 3, 5, 4, 2, 6, 1], P2(0, 0.4)), Text("bumpy", font_size=26, color=GLD).move_to(P2(0, -1.0))).shift(RIGHT * 4.2)
        self.nar("Last time we halved a sorted array and built lower and upper bound.",
                 FadeIn(W.g), lambda: W.paint(4, 6), [FadeIn(lb.g), FadeIn(ub.g)])
        self.nar("Today the arrays are rotated, paired or bumpy, yet halving still works.",
                 [FadeOut(W.g), FadeOut(lb.g), FadeOut(ub.g), FadeIn(rot)], FadeIn(pair), FadeIn(bump),
                 FadeIn(MathTex(r"O(\log n)", font_size=46, color=GRNc).move_to(P2(0, -2.4))))

    def rotcode(self):
        return CP(["int search(vector<int>& a, int t) {",
                   "    int lo = 0, hi = a.size() - 1;",
                   "    while (lo <= hi) {",
                   "        int mid = lo + (hi - lo) / 2;",
                   "        if (a[mid] == t) return mid;",
                   "        if (a[lo] <= a[mid]) {",
                   "            if (a[lo] <= t && t < a[mid])",
                   "                hi = mid - 1;",
                   "            else lo = mid + 1;",
                   "        } else {",
                   "            if (a[mid] < t && t <= a[hi])",
                   "                lo = mid + 1;",
                   "            else hi = mid - 1;",
                   "        }",
                   "    }",
                   "    return -1;",
                   "}"], 0.35, 2.55, fs=20, lh=0.345, w=6.15)

    def sc01_rotated(self):
        title = self.title_bar("1. Search in a rotated array")
        W = Win([0, 1, 2, 4, 5, 6, 7], -3.25, 1.0, w=0.8, fs=30)
        cp = self.rotcode()
        tgt = Var("target", 0, P2(-4.4, -1.55), PUR, 30)
        say = self.talk(P2(-3.25, -2.35))
        br = self.brute("O(n)", r"O(\log n)", P2(-3.25, -3.15))
        A = W.A

        def rotate():
            old = list(A.t)
            anims = [old[i].animate(path_arc=-PI / 3).move_to(A.c[(i + 4) % 7]) for i in range(7)]
            A.t = [old[(i - 4) % 7] for i in range(7)]
            return anims

        def half(a, b):
            return SurroundingRectangle(VGroup(*[A.r[i] for i in range(a, b + 1)]), color=GRNc, stroke_width=5, buff=0.06)
        box = half(0, 3)
        self.nar("A sorted array has been rotated at an unknown point.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(tgt.t)], rotate)
        self.nar("Plain binary search fails, but one half around the middle is always sorted.",
                 lambda: [FadeIn(W.md.g)] + W.paint(0, 6, 3) + say("a[3] = 7 > 0, yet 0 is on the right", REDc)(),
                 lambda: [Create(box)])
        self.nar("We check which half that is by comparing the ends.",
                 lambda: [FadeIn(cp.g)] + W.inp() + say("a[lo] = 4 <= a[mid] = 7 : left is sorted")(),
                 lambda: cp.show(5))
        self.nar("If the target lies inside the sorted half, we go there.",
                 lambda: [cp.show(6)] + say("is 0 in [4, 7) ?  no")())
        self.nar("Otherwise we go to the other half.",
                 lambda: [cp.show(8), FadeOut(box)] + say("lo = mid + 1 = 4", GRNc)(),
                 lambda: W.lh(4, 6) + W.paint(4, 6))
        self.nar("We reach zero at index four.",
                 lambda: [cp.show(3), W.mid(5)] + W.paint(4, 6, 5) + say("a[4] = 0 <= a[5] = 1 and 0 is in [0, 1)")(),
                 lambda: [cp.show(7)] + W.lh(4, 4) + W.paint(4, 4),
                 lambda: [cp.show(3), W.mid(4)] + W.paint(4, 4, 4) + say("a[4] = 0 is the target")(),
                 lambda: [cp.show(4)] + W.paint(4, 4, ans=(4,)) + say("return 4", GRNc)() + [FadeIn(br)])

    def sc02_dups(self):
        title = self.title_bar("2. Rotated array with duplicates")
        W = Win([3, 1, 3, 3, 3], -3.25, 1.0, w=0.9, fs=32)
        tgt = Var("target", 1, P2(-4.0, -1.85), PUR, 30)
        cp = CP(["if (a[lo] == a[mid] && a[mid] == a[hi]) {",
                 "    lo++;",
                 "    hi--;",
                 "    continue;",
                 "}"], 0.5, 1.9, fs=22, lh=0.45, w=6.0)
        cap = Text("added after the a[mid] == t test", font_size=22, color=GREY_B).move_to(P2(3.5, 2.45))
        say = self.talk(P2(-3.25, -2.55))
        worst = VGroup(VGroup(Text("worst case", font_size=26, color=REDc), MathTex("O(n)", font_size=40, color=REDc)).arrange(RIGHT, buff=0.3),
                       VGroup(Text("usually", font_size=26, color=GRNc), MathTex(r"O(\log n)", font_size=40, color=GRNc)).arrange(RIGHT, buff=0.3)
                       ).arrange(DOWN, buff=0.3).move_to(P2(3.5, -1.8))
        self.nar("Now values may repeat.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(tgt.t)], lambda: W.inp())
        self.nar("When the left, middle and right values are all equal, we cannot tell which half is sorted.",
                 lambda: [FadeIn(W.md.g)] + W.paint(0, 4, 2),
                 say("a[lo] = a[mid] = a[hi] = 3", REDc),
                 lambda: [W.A.r[i].animate.set_stroke(REDc, 6) for i in (0, 2, 4)])
        self.nar("We then shrink both ends by one.",
                 [FadeIn(cp.g), FadeIn(cap)],
                 lambda: [cp.show(1)] + W.lh(1, 3) + W.paint(1, 3, 2))
        self.nar("Next, the left part from one to three is sorted and holds the target, so hi moves to one.",
                 lambda: say("a[1] = 1 <= a[2] = 3, target in [1, 3)")() + [cp.off()],
                 lambda: W.lh(1, 1) + W.paint(1, 1, 2),
                 lambda: [W.mid(1)] + W.paint(1, 1, ans=(1,)) + say("a[1] = 1: found at index 1", GRNc)())
        self.nar("In the worst case that costs order n, but usually it stays logarithmic.",
                 FadeIn(worst[0]), FadeIn(worst[1]))

    def mincode(self):
        return CP(["int findMin(vector<int>& a) {",
                   "    int lo = 0, hi = a.size() - 1;",
                   "    int best = INT_MAX;",
                   "    while (lo <= hi) {",
                   "        int mid = lo + (hi - lo) / 2;",
                   "        if (a[lo] <= a[hi]) {",
                   "            best = min(best, a[lo]);",
                   "            break;",
                   "        }",
                   "        if (a[lo] <= a[mid]) {",
                   "            best = min(best, a[lo]);",
                   "            lo = mid + 1;",
                   "        } else {",
                   "            best = min(best, a[mid]);",
                   "            hi = mid - 1;",
                   "        }",
                   "    }",
                   "    return best;",
                   "}"], 0.35, 2.55, fs=20, lh=0.32, w=6.15)

    def sc03_min(self):
        title = self.title_bar("3. Minimum of a rotated array")
        W = Win([4, 5, 6, 7, 0, 1, 2], -3.25, 1.0, w=0.8, fs=30)
        cp = self.mincode()
        best = Var("best", "inf", P2(-4.2, -1.6), GRNc, 32)
        say = self.talk(P2(-3.25, -2.35))
        br = self.brute("O(n)", r"O(\log n)", P2(-3.25, -3.15))
        self.nar("To find the minimum, take the smallest value of the sorted half, then search the other half.",
                 lambda: [FadeIn(title), FadeIn(W.g), FadeIn(cp.g), FadeIn(best.t)],
                 lambda: [cp.show(4), FadeIn(W.md.g)] + W.inp() + W.paint(0, 6, 3) + say("left half 4 5 6 7 is sorted")(),
                 lambda: [cp.show(10), best.set(4)],
                 lambda: [cp.show(11)] + W.lh(4, 6) + W.paint(4, 6) + [FadeOut(W.md.g)])
        self.nar("If the whole window is already sorted, its first element is the smallest there, and we stop.",
                 lambda: [cp.show(5)] + say("a[4] = 0 <= a[6] = 2 : sorted")(),
                 lambda: [cp.show(6), best.set(0)] + W.paint(4, 6, ans=(4,)),
                 lambda: cp.show(7))
        self.nar("The minimum is zero.",
                 lambda: [cp.show(17)] + say("return 0", GRNc)() + [FadeIn(br)])

    def sc04_count(self):
        title = self.title_bar("4. How many rotations?")
        A = AV([0, 1, 2, 4, 5, 6, 7], cx=0, y=0.7, w=1.0, fs=32)
        cnt = Var("rotations", 0, P2(-1.2, 2.3), GLD, 34)
        mark = Ptr(A, "minimum", 0, GRNc)

        def rot(k):
            def f():
                old = list(A.t)
                anims = [old[i].animate(path_arc=-PI / 4).move_to(A.c[(i + 1) % 7]) for i in range(7)]
                A.t = [old[(i - 1) % 7] for i in range(7)]
                return anims + [cnt.set(k), mark.to(k)]
            return f
        eq = MathTex(r"\text{rotations} = \text{index of the minimum} = 4", font_size=44, color=GRNc).move_to(P2(0, -2.1))
        both = Text("one search for the minimum answers both", font_size=28, color=GLD).move_to(P2(0, -2.95))
        self.nar("The number of rotations is the index of that minimum.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(mark.g), FadeIn(cnt.t)])
        self.nar("A sorted array rotated four times places its smallest value at index four.",
                 rot(1), rot(2), rot(3), rot(4),
                 lambda: [A.r[4].animate.set_fill(GRNc, 0.5), FadeIn(eq)])
        self.nar("So the same search answers both questions.", FadeIn(both))

    def sc05_single(self):
        title = self.title_bar("5. The single element")
        W = Win([1, 1, 2, 2, 3, 4, 4], -3.25, 1.0, w=0.8, fs=30)
        A = W.A
        cp = CP(["int single(vector<int>& a) {",
                 "    int lo = 0, hi = a.size() - 1;",
                 "    while (lo < hi) {",
                 "        int mid = lo + (hi - lo) / 2;",
                 "        if (mid % 2 == 1) mid--;",
                 "        if (a[mid] == a[mid + 1])",
                 "            lo = mid + 2;",
                 "        else hi = mid;",
                 "    }",
                 "    return a[lo];",
                 "}"], 0.35, 1.95, fs=20, lh=0.4, w=6.15)
        say = self.talk(P2(-3.25, -2.3))
        br = VGroup(badge("Brute: XOR all", REDc), MathTex("O(n)", font_size=34, color=REDc),
                    badge("Best: halve", GRNc), MathTex(r"O(\log n)", font_size=34, color=GRNc)).arrange(RIGHT, buff=0.18).fit(6.2).move_to(P2(-3.25, -3.1))

        def pair(i, col):
            return SurroundingRectangle(VGroup(A.r[i], A.r[i + 1]), color=col, stroke_width=4, buff=0.03)
        p0, p2, p5 = pair(0, GRNc), pair(2, GRNc), pair(5, REDc)
        ev = Text("starts even", font_size=22, color=GRNc).move_to(P2(W.x(1.5), 2.1))
        od = Text("starts odd", font_size=22, color=REDc).move_to(P2(W.x(5.5), 2.1))
        self.nar("Every value appears twice except one.",
                 [FadeIn(title), FadeIn(W.g)], lambda: A.r[4].animate.set_fill(GLD, 0.45))
        self.nar("XOR works in order n, but sortedness allows order log n.",
                 FadeIn(br[:2]), FadeIn(br[2:]))
        self.nar("Before the single element, pairs start at even indices.",
                 [Create(p0), Create(p2), FadeIn(ev)])
        self.nar("After it, they start at odd indices.", [Create(p5), FadeIn(od)])
        self.nar("So we check the pair containing mid and move toward the break.",
                 lambda: [FadeOut(p0), FadeOut(p2), FadeOut(p5), FadeOut(ev), FadeOut(od), FadeIn(cp.g), A.r[4].animate.set_fill(BG, 1)] + W.inp(),
                 lambda: [cp.show(4), FadeIn(W.md.g)] + W.paint(0, 6, 3),
                 lambda: [W.mid(2)] + W.paint(0, 6, 2) + say("mid = 3 is odd, so use mid = 2")(),
                 lambda: [cp.show(6)] + say("a[2] = a[3] = 2 : break is on the right", GRNc)() + W.lh(4, 6) + W.paint(4, 6),
                 lambda: [cp.show(4), W.mid(4)] + W.paint(4, 6, 4) + say("mid = 5 is odd, so use mid = 4")(),
                 lambda: [cp.show(7)] + say("a[4] = 3, a[5] = 4 : break is here or left")() + W.lh(4, 4) + W.paint(4, 4, 4))
        self.nar("The single value is three.",
                 lambda: [cp.show(9), FadeOut(W.md.g)] + W.paint(4, 4, ans=(4,)) + say("lo = hi = 4, return 3", GRNc)())

    def sc06_peak(self):
        title = self.title_bar("6. Find a peak element")
        vals = [1, 2, 3, 5, 4, 2, 6, 1]
        x = lambda i: -5.75 + i * 0.75
        base, unit = -0.65, 0.4
        bars = [Rectangle(width=0.55, height=v * unit, color=BLUEc, stroke_width=2.5).set_fill(BLUEc, 0.35).move_to(P2(x(i), base + v * unit / 2)) for i, v in enumerate(vals)]
        labs = [Text(str(v), font_size=24).move_to(P2(x(i), base + v * unit + 0.22)) for i, v in enumerate(vals)]
        ix = [Text(str(i), font_size=20, color=GREY_C).move_to(P2(x(i), base - 0.25)) for i in range(8)]
        inf = [MathTex(r"-\infty", font_size=32, color=GREY_B).move_to(P2(-6.35, base + 0.35)),
               MathTex(r"-\infty", font_size=32, color=GREY_B).move_to(P2(0.1, base + 0.35))]

        def ptr(name, col):
            a = arrow_c(P2(0, -0.45), P2(0, 0.0), col, 4, 0.18)
            t = Text(name, font_size=24, color=col).next_to(a, DOWN, buff=0.05)
            return VGroup(a, t)
        lo, hi = ptr("lo", GLD), ptr("hi", GLD)
        at = lambda g, i, dx=0.0: g.animate.move_to(P2(x(i) + dx, -1.4))
        lo.move_to(P2(x(0), -1.4))
        hi.move_to(P2(x(7), -1.4))
        mm = Triangle(color=BLUEc).set_fill(BLUEc, 1).scale(0.14).rotate(PI)
        mm.move_to(P2(x(3), base + 5 * unit + 0.65))
        ml = Text("mid", font_size=22, color=BLUEc).next_to(mm, UP, buff=0.05)
        md = VGroup(mm, ml)

        def mid(i):
            return md.animate.move_to(P2(x(i), base + vals[i] * unit + 0.8))

        def paint(a, b, m=None, ans=()):
            out = []
            for i in range(8):
                on = a <= i <= b
                col = GRNc if i in ans else (GLD if i == m else (BLUEc if on else REDc))
                out.append(bars[i].animate.set_fill(col, 0.65 if (i in ans or i == m) else (0.35 if on else 0.15)).set_stroke(col, 2.5, opacity=1 if (on or i in ans) else 0.5))
            return out

        def slope(up, pos):
            a = arr(pos + (DOWN if up else UP) * 0.35 + LEFT * 0.5, pos + (UP if up else DOWN) * 0.35 + RIGHT * 0.5, GLD, 6)
            t = Text("rising: go right" if up else "falling: stay left", font_size=24, color=GLD).next_to(a, DOWN, buff=0.15)
            return VGroup(a, t)
        s1 = slope(True, P2(-4.4, -2.45))
        s2 = slope(False, P2(-1.6, -2.45))
        cp = CP(["int peak(vector<int>& a) {",
                 "    int lo = 0, hi = a.size() - 1;",
                 "    while (lo < hi) {",
                 "        int mid = lo + (hi - lo) / 2;",
                 "        if (a[mid] < a[mid + 1])",
                 "            lo = mid + 1;",
                 "        else hi = mid;",
                 "    }",
                 "    return lo;",
                 "}"], 0.6, 1.9, fs=20, lh=0.4, w=5.9)
        cost_ = self.brute("O(n)", r"O(\log n)", P2(3.55, -2.7))
        self.nar("A peak is larger than both neighbours, and outside the array counts as minus infinity.",
                 [FadeIn(title), *[FadeIn(m) for m in bars + labs + ix]],
                 lambda: paint(0, 7, ans=(3, 6)),
                 [FadeIn(inf[0]), FadeIn(inf[1])])
        self.nar("If the values are rising at mid, a peak lies to the right.",
                 lambda: paint(0, 7) + [FadeIn(cp.g), FadeIn(lo), FadeIn(hi), FadeIn(s1)],
                 lambda: cp.show(4))
        self.nar("If they are falling, a peak lies at mid or to the left.",
                 lambda: [FadeIn(md), cp.show(3), FadeIn(s2)] + paint(0, 7, 3),
                 lambda: [cp.show(6), at(hi, 3)] + paint(0, 3, 3))
        self.nar("Either way we keep a side that must contain a peak.",
                 lambda: [mid(1), cp.show(3), FadeOut(s1), FadeOut(s2)] + paint(0, 3, 1),
                 lambda: [cp.show(5), at(lo, 2)] + paint(2, 3),
                 lambda: [mid(2), cp.show(3)] + paint(2, 3, 2),
                 lambda: [cp.show(5), at(lo, 3, -0.2), at(hi, 3, 0.2), FadeOut(md)] + paint(3, 3),
                 lambda: [cp.show(8)] + paint(3, 3, ans=(3,)) + [FadeIn(cost_)])
        other = Text("index 3 (returned) or index 6: both are peaks", font_size=22, color=GRNc).move_to(P2(-3.0, -2.13))
        self.nar("Any peak is accepted.", lambda: paint(0, 7, ans=(3, 6)) + [FadeIn(other)])

    def sc90_recap(self):
        title = self.title_bar("Recap")
        rows = self.recap_rows([
            (mini([4, 5, 6, 7, 0, 1, 2], ORIGIN, on=(0, 1, 2, 3)), "One half of a rotated array is sorted"),
            (mini([3, 1, 3, 3, 3], ORIGIN, on=(0, 4)), "Duplicates may force us to trim the ends"),
            (mini([4, 5, 6, 7, 0, 1, 2], ORIGIN, green=(4,)), "Index of the minimum = rotation count"),
            (mini([1, 1, 2, 2, 3, 4, 4], ORIGIN, green=(4,)), "Pair positions locate a single element"),
            (mini([1, 2, 3, 5, 4, 2, 6], ORIGIN, green=(3, 6)), "Following the slope finds a peak"),
        ])
        self.nar("To recap.", FadeIn(title))
        self.nar("In a rotated array one half is always sorted.", FadeIn(rows[0]))
        self.nar("Duplicates may force us to trim the ends.", FadeIn(rows[1]))
        self.nar("The minimum's index is the rotation count.", FadeIn(rows[2]))
        self.nar("Pair positions locate a single element.", FadeIn(rows[3]))
        self.nar("Following the slope finds a peak.", FadeIn(rows[4]))

    def sc99_end(self):
        self.end_card("DSA 4.2", "Binary search on answers I")
