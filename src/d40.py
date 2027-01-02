from dsalib import *
from types import FunctionType
from dsa_up_l import Talk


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
    _om = None
    ask = Talk.ask
    hush = Talk.hush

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



class D40(BS):
    def sc00_title(self):
        self.title_card("DSA 4.0", "Binary search: the idea")

    def sc00b_recap(self):
        W = Win([7, 2, 9, 4, 1, 8, 5, 3], 0, 0.8, w=1.0, fs=32)
        S = Win([1, 2, 3, 4, 5, 7, 8, 9], 0, 0.8, w=1.0, fs=32)
        p = Ptr(W.A, "scan", 0, GLD)
        c = cost("linear scan", "O(n)", REDc, P2(0, -2.2), fs=44)
        self.nar("So far we scanned arrays from one end to the other.",
                 [FadeIn(W.g), FadeIn(p.g)],
                 lambda: cont(p.g.animate(rate_func=linear).move_to(p.target(7)), 3))
        self.nar("Those scans cost order n.", FadeIn(c))
        self.nar("When data is sorted, we can do far better.",
                 [ReplacementTransform(W.g, S.g), FadeOut(p.g), FadeOut(c)],
                 FadeIn(note("sorted", GRNc, 30).move_to(P2(0, 2.2))))
        self.nar("Today we learn to throw away half of the search at every step.",
                 lambda: S.paint(4, 7), lambda: S.paint(6, 7))

    def sc01_guess(self):
        title = self.title_bar("The guessing game")
        x = lambda v: -6.0 + (v - 1) * 12.0 / 99
        y = 0.2
        base = Line(P2(x(1), y), P2(x(100), y), color=GREY_B, stroke_width=4)

        def band(a, b):
            return Rectangle(width=max(x(b) - x(a), 0.12), height=0.55, stroke_width=0).set_fill(BLUEc, 0.45).move_to(P2((x(a) + x(b)) / 2, y))
        win = band(1, 100)
        ends = VGroup(Text("1", font_size=24).move_to(P2(x(1), y - 0.6)), Text("100", font_size=24).move_to(P2(x(100), y - 0.6)))
        sec = badge("secret number = ?", PUR, 26).move_to(P2(0, 2.2))
        hl = VGroup(badge("higher", GRNc, 26), badge("lower", REDc, 26)).arrange(RIGHT, buff=0.8).move_to(P2(0, -1.3))
        count = Var("guesses", 0, P2(-1.1, -2.4), GLD, 30)

        def mark(v, say, col):
            d = Triangle(color=GLD).set_fill(GLD, 1).scale(0.14).rotate(PI).move_to(P2(x(v), y + 0.5))
            t = Text(f"{v}: {say}", font_size=28, color=col).move_to(P2(min(max(x(v), -5.0), 5.0), y + 1.05))
            return VGroup(d, t)
        cur = [mark(50, "lower", REDc)]
        self.nar("Start with a guessing game.", [FadeIn(title), Create(base)])
        self.nar("I am thinking of a number between one and a hundred.", [FadeIn(win), FadeIn(ends), FadeIn(sec)])
        self.nar("After each guess I only say higher or lower.", FadeIn(hl))
        self.nar("Guessing fifty removes half the numbers at once.",
                 [FadeOut(hl), FadeIn(cur[0]), FadeIn(count.t)],
                 lambda: [Transform(win, band(1, 49)), count.set(1)])
        m2 = mark(25, "higher", GRNc)
        self.nar("Guessing the middle of what remains removes half again.",
                 lambda: [ReplacementTransform(cur[0], m2), count.set(2)],
                 lambda: Transform(win, band(26, 49)))
        cur[0] = m2

        def step(v, say, col, a, b, k):
            def f():
                new = mark(v, say, col)
                old = cur[0]
                cur[0] = new
                return [ReplacementTransform(old, new), Transform(win, band(a, b)), count.set(k)]
            return f
        form = MathTex(r"\lceil \log_2 101 \rceil = 7", font_size=46, color=GRNc).move_to(P2(3.6, -2.4))
        self.nar("Seven guesses are always enough.",
                 step(37, "higher", GRNc, 38, 49, 3), step(43, "higher", GRNc, 44, 49, 4),
                 step(46, "lower", REDc, 44, 45, 5), step(44, "higher", GRNc, 45, 45, 6),
                 step(45, "found", GRNc, 45, 45, 7), FadeIn(form))

    def sc02_halve(self):
        title = self.title_bar("Search a sorted array")
        W = Win([-1, 0, 3, 4, 5, 9, 12], 0, 0.7, w=1.0, fs=32)
        tgt = Var("target", 4, P2(-1.0, 2.4), PUR, 32)
        res = [note("middle value 4 equals the target", GRNc, 26).move_to(P2(0, -1.0))]

        def say(txt, col):
            def f():
                new = note(txt, col, 26).move_to(P2(0, -1.0))
                old = res[0]
                res[0] = new
                return [FadeOut(old), FadeIn(new)]
            return f
        self.nar("The same idea works on a sorted array.", [FadeIn(title), FadeIn(W.g), FadeIn(tgt.t)])
        self.nar("We look at the middle element.",
                 [FadeIn(W.md.g), *W.paint(0, 6, 3)], [FadeIn(res[0])])
        self.nar("If it is smaller than the target, everything to its left is smaller too.",
                 lambda: [tgt.set(9)] + say("suppose the target is 9:  4 < 9", GLD)(),
                 lambda: W.paint(0, 6, 3, bad=(0, 1, 2)))
        self.nar("So we throw away that whole half.",
                 lambda: W.paint(4, 6) + [FadeOut(W.md.g)])
        self.nar("If it is larger, we throw away the right half.",
                 lambda: [tgt.set(0)] + say("suppose the target is 0:  4 > 0", GLD)() + W.paint(0, 6, 3),
                 lambda: W.paint(0, 2))
        self.nar("What breaks if the array is not sorted?", self.ask("And if it is not sorted?", "doubtful", x=-6.35))
        self.nar("Then a small middle value says nothing about its left side, so we might throw away the target.", lambda: W.paint(0, 6, 3))
        sizes = MathTex(r"7 \;\to\; 3 \;\to\; 1", font_size=48, color=GLD).move_to(P2(0, -1.0))
        c = VGroup(cost("scan", "O(n)", REDc, fs=40), cost("halving", r"O(\log n)", GRNc, fs=40)).arrange(RIGHT, buff=1.6).move_to(P2(0, -2.6))
        self.nar("Each look halves the candidates, so the cost is order log n.",
                 [self.hush(), lambda: [FadeOut(res[0]), tgt.set(3), FadeIn(sizes)] + W.paint(0, 6)],
                 lambda: W.paint(0, 2), lambda: W.paint(2, 2), FadeIn(c))

    def sc03_code(self):
        title = self.title_bar("Binary search in code")
        W = Win([-1, 0, 3, 4, 5, 9, 12], -3.25, 1.3, w=0.78, fs=28)
        cp = CP(["int search(vector<int>& a, int t) {",
                 "    int lo = 0, hi = a.size() - 1;",
                 "    while (lo <= hi) {",
                 "        int mid = lo + (hi - lo) / 2;",
                 "        if (a[mid] == t) return mid;",
                 "        if (a[mid] < t) lo = mid + 1;",
                 "        else hi = mid - 1;",
                 "    }",
                 "    return -1;",
                 "}"], 0.3, 1.9, fs=22, lh=0.44, w=6.6)
        tgt = Var("target", 3, P2(-5.6, -1.55), PUR, 30)
        vm = Var("mid", "-", P2(-2.9, -1.55), BLUEc, 30)
        info = [VectorizedPoint(P2(-3.25, -2.4))]

        def say(txt, col=GLD):
            def f():
                new = Text(txt, font_size=28, color=col).move_to(P2(-3.25, -2.45))
                old = info[0]
                info[0] = new
                return [FadeOut(old), FadeIn(new)]
            return f
        self.nar("Keep lo at the left end and hi at the right end, both included.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(cp.g), FadeIn(tgt.t)],
                 lambda: W.inp() + [cp.show(1)])
        self.nar("While lo does not pass hi, compute mid.",
                 lambda: cp.show(2),
                 lambda: [cp.show(3), FadeIn(W.md.g), FadeIn(vm.t)] + W.paint(0, 6, 3),
                 lambda: vm.set(3))
        self.nar("Why not simply add lo and hi, then halve?", self.ask("Why not (lo + hi) / 2?", x=6.35, side=-1))
        self.nar("For very large indices that sum can pass the int limit and turn negative.", lambda: cp.show(3))
        self.nar("Write it as lo plus half the gap, which cannot overflow.",
                 [self.hush(), say("0 + (6 - 0) / 2 = 3", BLUEc)])
        self.nar("If the middle value equals the target, return mid.",
                 lambda: [cp.show(4)] + say("a[3] = 4, not 3", GLD)())
        self.nar("If it is too small, move lo past mid.",
                 lambda: [cp.show(5)] + say("4 is too big, not too small", GLD)())
        self.nar("Otherwise move hi below mid.",
                 lambda: [cp.show(6)] + say("hi = mid - 1 = 2", GRNc)(),
                 lambda: W.lh(0, 2) + W.paint(0, 2))
        self.nar("Next, mid is one, and zero is too small, so lo becomes two.",
                 lambda: [cp.show(3), W.mid(1), vm.set(1)] + W.paint(0, 2, 1) + say("a[1] = 0 < 3")(),
                 lambda: [cp.show(5)],
                 lambda: W.lh(2, 2) + W.paint(2, 2))
        self.nar("Now mid is two, the value matches, and we return two.",
                 lambda: [cp.show(3), W.mid(2), vm.set(2)] + W.paint(2, 2, 2) + say("a[2] = 3")(),
                 lambda: [cp.show(4)] + W.paint(2, 2, ans=(2,)) + say("return 2", GRNc)())
        self.nar("If the window empties, return minus one.",
                 lambda: [tgt.set(2), cp.show(6)] + say("if the target were 2:  3 > 2", GLD)() + W.paint(2, 2, 2),
                 lambda: W.lh(2, 1) + W.paint(2, 1) + [FadeOut(W.md.g), vm.set("-")],
                 lambda: [cp.show(8)] + say("lo = 2 passes hi = 1:  return -1", REDc)())
        self.nar("What breaks if the loop says lo less than hi?", self.ask("What if it were lo < hi?", "thinking", x=6.35, side=-1))
        self.nar("Then a window with one element is never checked, so the search can miss a target that is there.", lambda: cp.show(2))
        self.play(self.hush())

    def lbcode(self, strict=False):
        name = "upperBound" if strict else "lowerBound"
        cmpo = ">" if strict else ">="
        return CP([f"int {name}(vector<int>& a, int x) {{",
                   "    int lo = 0, hi = a.size() - 1;",
                   "    int ans = a.size();",
                   "    while (lo <= hi) {",
                   "        int mid = lo + (hi - lo) / 2;",
                   f"        if (a[mid] {cmpo} x) {{",
                   "            ans = mid;",
                   "            hi = mid - 1;",
                   "        } else lo = mid + 1;",
                   "    }",
                   "    return ans;",
                   "}"], 0.3, 2.4, fs=22, lh=0.43, w=6.6)

    def sc04_lower(self):
        title = self.title_bar("Lower bound")
        W = Win([1, 2, 4, 4, 4, 7, 9], -3.25, 1.3, w=0.78, fs=28)
        cp = self.lbcode()
        xv = Var("x", 4, P2(-5.6, -1.6), PUR, 30)
        ans = Var("ans", 7, P2(-3.4, -1.6), GRNc, 30)
        info = [VectorizedPoint(P2(-3.25, -2.5))]

        def say(txt, col=GLD):
            def f():
                new = Text(txt, font_size=26, color=col).move_to(P2(-3.25, -2.5))
                old = info[0]
                info[0] = new
                return [FadeOut(old), FadeIn(new)]
            return f
        br = VGroup(badge("Brute: scan", REDc), MathTex("O(n)", font_size=34, color=REDc),
                    badge("Best: halve", GRNc), MathTex(r"O(\log n)", font_size=34, color=GRNc)).arrange(RIGHT, buff=0.2).move_to(P2(-3.25, -3.25))
        self.nar("Lower bound is the first index whose value is at least x.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(xv.t)],
                 lambda: W.paint(0, 6, ans=(2,)),
                 FadeIn(br))
        self.nar("We cannot stop at the first match.",
                 lambda: W.paint(0, 6, 3) + [FadeIn(W.md.g)] + say("a[3] = 4 matches, but it is not first", REDc)())
        self.nar("When the middle value is at least x, it is a candidate, so we save it and search left.",
                 lambda: [FadeIn(cp.g), FadeIn(ans.t)] + W.inp(),
                 lambda: [cp.show(6), ans.set(3)],
                 lambda: [cp.show(7)] + W.lh(0, 2) + W.paint(0, 2, 3))
        self.nar("Otherwise we search right.",
                 lambda: [cp.show(4), W.mid(1)] + W.paint(0, 2, 1) + say("a[1] = 2 < 4")(),
                 lambda: [cp.show(8)] + W.lh(2, 2) + W.paint(2, 2))
        self.nar("With x equal four, the answer is index two.",
                 lambda: [cp.show(4), W.mid(2)] + W.paint(2, 2, 2) + say("a[2] = 4 >= 4")(),
                 lambda: [cp.show(6), ans.set(2)],
                 lambda: W.lh(2, 1) + W.paint(2, 1) + [FadeOut(W.md.g)],
                 lambda: [cp.show(10)] + W.paint(2, 1, ans=(2,)) + say("return 2", GRNc)())
        self.play(FadeOut(br))
        self.nar("What if x is larger than every value?", self.ask("What if x = 100?", "surprised", x=6.35, side=-1))
        self.nar("Then no index qualifies, so ans keeps its starting value, the array size.", [cp.show(2)])
        self.play(self.hush())

    def sc05_upper(self):
        title = self.title_bar("Upper bound and insert position")
        W = Win([1, 2, 4, 4, 4, 7, 9], -3.25, 1.3, w=0.78, fs=28)
        cp = self.lbcode()
        cp2 = self.lbcode(True)
        xv = Var("x", 4, P2(-5.6, -1.6), PUR, 30)
        ans = Var("ans", 7, P2(-3.4, -1.6), GRNc, 30)
        dif = Text("a[mid] >= x   becomes   a[mid] > x", font=MONO, font_size=22, color=GLD).move_to(P2(-3.25, -2.6))
        self.nar("Upper bound is the first index with a value strictly greater than x.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(xv.t), FadeIn(cp.g)],
                 lambda: W.paint(0, 6, ans=(5,)))
        self.nar("Only one comparison changes.",
                 lambda: [ReplacementTransform(cp.g, cp2.g), FadeIn(dif)] + W.paint(0, 6),
                 lambda: cp2.show(5))
        self.nar("For x equal four it is index five.",
                 lambda: [FadeIn(ans.t), FadeIn(W.md.g), cp2.show(4)] + W.inp() + W.paint(0, 6, 3),
                 lambda: [cp2.show(8)] + W.lh(4, 6) + W.paint(4, 6, 3),
                 lambda: [cp2.show(6), W.mid(5), ans.set(5)] + W.paint(4, 6, 5),
                 lambda: [cp2.show(7)] + W.lh(4, 4) + W.paint(4, 4, 5),
                 lambda: [cp2.show(8), W.mid(4)] + W.paint(4, 4, 4),
                 lambda: W.lh(5, 4) + W.paint(5, 4),
                 lambda: [cp2.show(10), FadeOut(W.md.g)] + W.paint(5, 4, ans=(5,)))
        self.play(FadeOut(cp2.g), FadeOut(dif), FadeOut(W.lo.g), FadeOut(W.hi.g), FadeOut(ans.t), FadeOut(xv.t), FadeOut(W.g))
        B = AV([1, 2, 4, 4, 4, 7, 9], cx=-0.45, y=0.2, w=0.9, fs=32)
        new = VGroup(Square(side_length=0.85, color=GLD, stroke_width=5).set_fill(GLD, 0.3), Text("3", font_size=32))
        new.move_to(B.c[2] + UP * 1.6)
        lab = note("insert 3: lower bound = index 2", GRNc, 30).move_to(P2(0, -1.8))

        def open_gap():
            out = []
            for i in range(2, 7):
                out += [B.r[i].animate.shift(RIGHT * 0.9), B.t[i].animate.shift(RIGHT * 0.9)]
            return out + [FadeOut(VGroup(*B.ix))]
        self.nar("The search insert position of a value is just its lower bound.",
                 [FadeIn(B.g), FadeIn(new)], FadeIn(lab), open_gap,
                 lambda: new.animate.move_to(B.c[2]))

    def sc06_floorceil(self):
        title = self.title_bar("Floor and ceil")
        W = Win([1, 2, 4, 4, 4, 7, 9], 0, 1.0, w=1.0, fs=32)
        xv = Var("x", 5, P2(-0.5, 2.4), PUR, 34)

        def tag(txt, i, col, side):
            a = arrow_c(P2(W.x(i), -0.75), P2(W.x(i), 0.02), col, 5, 0.2)
            t = Text(txt, font_size=26, color=col).move_to(P2(W.x(i) + 0.15 * side, -1.05), aligned_edge=side * RIGHT)
            return VGroup(a, t)
        ce = tag("ceil = a[lb] = 7", 5, GRNc, -1)
        fl = tag("floor = a[ub - 1] = 4", 4, GLD, 1)
        ub = tag("ub = 5", 5, PUR, -1)
        cp = CP(["int c = lowerBound(a, x);",
                 "int f = upperBound(a, x) - 1;",
                 "int ceilVal  = c < a.size() ? a[c] : -1;",
                 "int floorVal = f >= 0 ? a[f] : -1;"], -3.4, -1.95, fs=20, lh=0.4, w=6.8)
        self.nar("The ceil of x is the smallest value at least x, which is the lower bound.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(xv.t)],
                 lambda: W.paint(0, 6, ans=(5,)),
                 [FadeIn(ce), FadeIn(cp.g)])
        self.nar("The floor is the largest value at most x.",
                 lambda: W.paint(0, 6, 4, ans=(5,)))
        self.nar("It sits just before the upper bound.",
                 [FadeOut(ce), FadeIn(ub)],
                 lambda: [FadeIn(fl), cp.show(1)])
        self.nar("For x equal five, the floor is four and the ceil is seven.",
                 lambda: [FadeOut(ub), cp.show(3)] + W.paint(0, 6, ans=(4,)),
                 lambda: [FadeIn(ce), cp.show(2)] + W.paint(0, 6, ans=(4, 5)))
        self.nar("What if no value qualifies?", self.ask("What if x = 0 or 10?", side=1, x=-6.35, y=2.3))
        self.nar("Then the index falls outside the array, and the code reports minus one instead of reading it.", [cp.show(3)])
        self.play(self.hush())

    def sc07_count(self):
        title = self.title_bar("First, last and count")
        W = Win([1, 2, 4, 4, 4, 7, 9], 0, 1.3, w=1.0, fs=32)
        xv = Var("x", 4, P2(-0.5, 2.75), PUR, 32)
        lb = Ptr(W.A, "lb = 2", 2, GRNc)
        ub = Ptr(W.A, "ub = 5", 5, GLD)
        first = Var("first", "lb = 2", P2(-5.2, -1.7), GRNc, 30)
        last = Var("last", "ub - 1 = 4", P2(0.8, -1.7), GLD, 30)
        cnt = MathTex(r"\text{count} = ub - lb = 5 - 2 = 3", font_size=46, color=WHITE).move_to(P2(0, -2.45))
        br = Brace(VGroup(*[W.A.r[i] for i in (2, 3, 4)]), UP, color=GRNc)
        absent = note("x = 3: lb = 2, but a[2] = 4, so 3 is absent", REDc, 28).move_to(P2(0, -3.1))
        self.nar("The first occurrence of four is its lower bound.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(xv.t)],
                 lambda: [FadeIn(lb.g), FadeIn(first.t)] + W.paint(0, 6, ans=(2,)))
        self.nar("The last occurrence is one before its upper bound.",
                 FadeIn(ub.g),
                 lambda: [FadeIn(last.t)] + W.paint(0, 6, ans=(2, 4)))
        self.nar("Their difference gives the count.",
                 lambda: [GrowFromCenter(br)] + W.paint(0, 6, ans=(2, 3, 4)))
        self.nar("Upper bound five minus lower bound two is three.", FadeIn(cnt))
        self.nar("Why not find one four and walk outwards to count?", self.ask("Why not just walk and count?", "thinking", x=6.35, side=-1))
        self.nar("With many equal values that walk costs order n, while two searches stay order log n.", Indicate(br))
        self.nar("If the lower bound does not hold the value, it is absent.",
                 [self.hush(), xv.set(3), FadeOut(br), FadeOut(ub.g), FadeOut(last.t), FadeOut(first.t), FadeOut(cnt)],
                 lambda: [FadeIn(absent)] + W.paint(0, 6, 2))

    def sc90_recap(self):
        title = self.title_bar("Recap")
        rows = self.recap_rows([
            (mini([""] * 8, ORIGIN, on=(4, 5, 6, 7)), "One comparison removes half"),
            (mini([""] * 8, ORIGIN, on=(2, 3, 4)), "Keep the answer inside the window"),
            (mini([1, 2, 4, 4, 4, 7, 9], ORIGIN, green=(2,)), "Lower bound: first value at least x"),
            (mini([1, 2, 4, 4, 4, 7, 9], ORIGIN, green=(5,)), "Upper bound: first value above x"),
            (mini([1, 2, 4, 4, 4, 7, 9], ORIGIN, on=(2, 3, 4)), "Floor, ceil and counts follow"),
        ])
        self.nar("To recap.", FadeIn(title))
        self.nar("Sorted data lets one comparison remove half.", FadeIn(rows[0]))
        self.nar("Keep the answer inside the window.", FadeIn(rows[1]))
        self.nar("Lower bound finds the first value at least x.", FadeIn(rows[2]))
        self.nar("Upper bound finds the first value above x.", FadeIn(rows[3]))
        self.nar("Floor, ceil and counts follow from these two.", FadeIn(rows[4]))

    def sc99_end(self):
        self.end_card("DSA 4.1", "Binary search on arrays")
