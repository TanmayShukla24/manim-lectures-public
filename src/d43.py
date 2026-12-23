from dsalib import *
import math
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



def row(txt, ok, pos, fs=21):
    return Text(txt, font_size=fs, color=GRNc if ok else REDc).move_to(pos)


class D43(BS):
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

    def brute(self, name, a, b, pos=None, w=6.2):
        g = VGroup(badge("Brute", REDc, fs=20), MathTex(a, font_size=32, color=REDc),
                   badge("Best", GRNc, fs=20), MathTex(b, font_size=32, color=GRNc)).arrange(RIGHT, buff=0.16)
        return g.fit(w).move_to(P2(-3.3, -3.25) if pos is None else pos)

    def sc00_title(self):
        self.title_card("DSA 4.3", "Binary search on answers II")

    def sc00b_recap(self):
        cells = VGroup(mini(["NO", "NO", "NO", "YES", "YES", "YES"], P2(0, 2.0), green=(3, 4, 5), w=0.85))
        sw = DashedLine(P2(0, 2.65), P2(0, 1.35), color=GLD, stroke_width=5)
        maxmin = VGroup(badge("maximise the minimum", BLUEc, fs=30), badge("minimise the maximum", PUR, fs=30)).arrange(RIGHT, buff=1.0).move_to(P2(0, -1.0))
        dots = VGroup(*[Dot(P2(-4.8 + x * 0.42, -2.2), radius=0.14, color=BLUEc) for x in (0, 3, 7)])
        ln = Line(P2(-4.9, -2.45), P2(-1.7, -2.45), color=GREY_B)
        blocks = VGroup(*[Rectangle(width=w, height=0.5, color=PUR).set_fill(PUR, 0.35) for w in (0.9, 1.1, 0.8)]).arrange(RIGHT, buff=0.08).move_to(P2(3.0, -2.25))
        self.nar("Last time we searched over answers with a test that switches once.", FadeIn(cells), Create(sw))
        self.nar("Today we meet its famous patterns, maximising a minimum and minimising a maximum.",
                 FadeIn(maxmin), [FadeIn(dots), FadeIn(ln)], FadeIn(blocks))

    def sc01_kth(self):
        title = self.title_bar("1. Kth missing positive number")
        a, k = [2, 3, 4, 7, 11], 5
        W = Win(a, -3.3, 1.55, w=0.9, fs=30)
        A = W.A
        miss = [a[i] - i - 1 for i in range(len(a))]
        mt = [Text(str(v), font_size=28, color=GLD).move_to(A.c[i] + DOWN * 2.6) for i, v in enumerate(miss)]
        ml = Text("missing before index i", font_size=22, color=GREY_B).move_to(P2(-3.3, -1.55))
        gone = [1, 5, 6, 8, 9]
        strip = VGroup(*[Square(0.45, color=REDc if v in gone else GREY_B, stroke_width=2).set_fill(REDc if v in gone else BG, 0.3 if v in gone else 1).move_to(P2(-5.95 + (v - 1) * 0.5, -2.25)) for v in range(1, 12)])
        stl = VGroup(*[Text(str(v), font_size=20).move_to(strip[v - 1]) for v in range(1, 12)])
        cp = CP(["int findKthPositive(vector<int>& a, int k) {",
                 "    int lo = 0, hi = a.size() - 1;",
                 "    while (lo <= hi) {",
                 "        int mid = lo + (hi - lo) / 2;",
                 "        int missing = a[mid] - mid - 1;",
                 "        if (missing < k) lo = mid + 1;",
                 "        else hi = mid - 1;",
                 "    }",
                 "    return lo + k;",
                 "}"], 0.35, 1.9, fs=20, lh=0.42, w=6.15)
        kv = Var("k", k, P2(-0.9, 3.0), PUR, 30)
        form = MathTex(r"\text{missing}(i) = a_i - i - 1", font_size=36, color=GLD).move_to(P2(3.4, 2.7))
        br = self.brute("count up", "O(n + k)", r"O(\log n)")
        res = MathTex(r"\text{answer} = lo + k = 4 + 5 = 9", font_size=38, color=GRNc).move_to(P2(3.4, -2.8))
        lo, hi, S = 0, len(a) - 1, []
        while lo <= hi:
            m = (lo + hi) // 2
            less = a[m] - m - 1 < k
            S.append(lambda m=m, lo=lo, hi=hi: [W.mid(m), cp.show(4)] + W.paint(lo, hi, m))
            if less:
                lo = m + 1
            else:
                hi = m - 1
            S.append(lambda lo=lo, hi=hi, less=less: [cp.show(5 if less else 6)] + W.lh(lo, hi) + W.paint(lo, hi))
        ans = lo + k
        self.nar("The array is sorted and holds positive integers.", [FadeIn(title), FadeIn(A.g)])
        self.nar("We want the fifth positive integer that is missing.",
                 [FadeIn(kv.t), *[FadeIn(strip[i]) for i in range(11)], FadeIn(stl)],
                 lambda: [strip[v - 1].animate.set_fill(REDc, 0.75) for v in gone], FadeIn(br))
        self.nar("Before index i, the count of missing values is the value minus i minus one.",
                 [FadeIn(form), FadeIn(ml)], *[FadeIn(t) for t in mt])
        self.nar("That count never decreases, so we can binary search it.",
                 lambda: [FadeIn(cp.g), FadeIn(W.md.g)] + W.inp(), *S)
        self.nar("The answer is nine.",
                 lambda: [cp.show(8), FadeOut(W.md.g), FadeIn(res)],
                 lambda: [strip[ans - 1].animate.set_fill(GRNc, 0.8).set_stroke(GRNc, 5)])

    def sc02_cows(self):
        title = self.title_bar("2. Aggressive cows")
        x = sorted([0, 3, 4, 7, 10, 9])
        X = lambda v: -5.9 + v * 0.52
        ground = Line(P2(X(0), 1.2), P2(X(10), 1.2), color=GREY_B, stroke_width=4)
        stalls = VGroup(*[Square(0.34, color=BLUEc, stroke_width=3).set_fill(BG, 1).move_to(P2(X(v), 1.2)) for v in x])
        labs = VGroup(*[Text(str(v), font_size=22).move_to(P2(X(v), 0.75)) for v in x])
        raw = Text("positions: 0 3 4 7 10 9", font_size=24, color=GREY_B).move_to(P2(-3.3, 2.7))
        srt = Text("sorted: 0 3 4 7 9 10", font_size=24, color=GLD).move_to(P2(-3.3, 2.7))
        cows = []

        def place(d):
            put = [x[0]]
            for v in x[1:]:
                if v - put[-1] >= d and len(put) < 4:
                    put.append(v)
            return put

        def cow(v):
            return VGroup(Dot(P2(X(v), 1.62), radius=0.2, color=GLD), Text("C", font_size=20, color=BG).move_to(P2(X(v), 1.62)))

        def show(d):
            def f():
                out = [FadeOut(c) for c in cows]
                cows.clear()
                for v in place(d):
                    c = cow(v)
                    cows.append(c)
                    out.append(FadeIn(c))
                return out
            return f

        def one(v):
            def f():
                c = cow(v)
                cows.append(c)
                return [FadeIn(c)]
            return f
        cp = CP(["bool fits(vector<int>& x, int d, int c) {",
                 "    int placed = 1, last = x[0];",
                 "    for (int i = 1; i < x.size(); i++)",
                 "        if (x[i] - last >= d) {",
                 "            placed++;",
                 "            last = x[i];",
                 "        }",
                 "    return placed >= c;",
                 "}",
                 "int aggressive(vector<int>& x, int c) {",
                 "    sort(x.begin(), x.end());",
                 "    int lo = 1, hi = x.back() - x[0], ans = 0;",
                 "    while (lo <= hi) {",
                 "        int d = lo + (hi - lo) / 2;",
                 "        if (fits(x, d, c)) { ans = d; lo = d + 1; }",
                 "        else hi = d - 1;",
                 "    }",
                 "    return ans;",
                 "}"], 0.6, 2.7, fs=20, lh=0.318, w=5.95)
        dv = Var("d", 3, P2(-3.7, 0.15), BLUEc, 30)
        say = self.talk(P2(-3.3, -0.45))
        br = self.brute("every d", r"O(n \cdot \max)", r"O(n \log \max)")
        S, lo, hi, ans, i = [], 1, x[-1] - x[0], 0, 0
        while lo <= hi:
            d = (lo + hi) // 2
            n = len(place(d))
            ok = n >= 4
            t = f"d = {d}: {n} cows placed  {'works' if ok else 'fails'}"
            S.append(lambda d=d: [dv.set(d), cp.show(13)] + show(d)())
            S.append(lambda t=t, ok=ok, i=i: [FadeIn(row(t, ok, P2(-3.3, -1.05 - 0.4 * i))), cp.show(14 if ok else 15)])
            if ok:
                ans, lo = d, d + 1
            else:
                hi = d - 1
            i += 1
        self.nar("Place four cows in stalls so the closest pair is as far apart as possible.",
                 [FadeIn(title), Create(ground), FadeIn(stalls), FadeIn(labs), FadeIn(raw)], show(3), FadeIn(br))
        self.nar("Sort the positions first.",
                 lambda: [ReplacementTransform(raw, srt), FadeIn(cp.g)] + [FadeOut(c) for c in cows], lambda: cp.show(10))
        self.nar("To test a distance d, put the first cow in the first stall.",
                 lambda: (cows.clear(), [FadeIn(dv.t), cp.show(1)] + one(0)())[1])
        self.nar("Then put each next cow in the first stall at least d away.",
                 lambda: [cp.show(3)] + one(3)() + say("3 - 0 = 3, place")(),
                 lambda: say("4 - 3 = 1, skip", REDc)(),
                 lambda: one(7)() + say("7 - 3 = 4, place")(),
                 lambda: say("9 - 7 = 2, skip", REDc)(),
                 lambda: one(10)() + say("10 - 7 = 3, place")())
        self.nar("If all cows fit, d works, and any smaller d works too.",
                 lambda: [cp.show(7)] + say("4 cows fit with d = 3", GRNc)())
        self.nar("We want the largest d, which is three.",
                 lambda: say("search d from 1 to 10")(), *S,
                 lambda: [cp.show(17), dv.set(ans)] + show(ans)() + say(f"largest d = {ans}", GRNc)())

    def sc03_books(self):
        title = self.title_bar("3. Book allocation")
        books = [25, 46, 28, 49, 24]
        cols = [BLUEc, GRNc, GLD, PUR]
        wd = [v * 0.033 for v in books]
        xs, x = [], -6.15
        for w in wd:
            xs.append(x + w / 2)
            x += w + 0.06
        rects = [Rectangle(width=w, height=0.75, color=GREY_B, stroke_width=3).set_fill(BG, 1).move_to(P2(xs[i], 1.75)) for i, w in enumerate(wd)]
        nums = VGroup(*[Text(str(v), font_size=26).move_to(rects[i]) for i, v in enumerate(books)])

        def split(lim):
            out, load = [[]], 0
            for i, v in enumerate(books):
                if load + v > lim:
                    out.append([])
                    load = 0
                out[-1].append(i)
                load += v
            return out
        tags = []

        def paint(lim):
            def f():
                groups = split(lim)
                out = [FadeOut(t) for t in tags]
                tags.clear()
                for g, idx in enumerate(groups):
                    col = cols[g] if g < 4 else REDc
                    for i in idx:
                        out.append(rects[i].animate.set_fill(col, 0.45).set_stroke(col, 4))
                    cx = (xs[idx[0]] + xs[idx[-1]]) / 2
                    t = Text(f"S{g + 1}: {sum(books[i] for i in idx)}", font_size=22, color=col).move_to(P2(cx, 1.05))
                    tags.append(t)
                    out.append(FadeIn(t))
                return out
            return f
        cp = CP(["int students(vector<int>& a, int lim) {",
                 "    int s = 1, load = 0;",
                 "    for (int x : a) {",
                 "        if (load + x > lim) { s++; load = 0; }",
                 "        load += x;",
                 "    }",
                 "    return s;",
                 "}",
                 "int allocate(vector<int>& a, int m) {",
                 "    if (m > a.size()) return -1;",
                 "    int lo = *max_element(a.begin(), a.end());",
                 "    int hi = accumulate(a.begin(), a.end(), 0);",
                 "    while (lo <= hi) {",
                 "        int mid = lo + (hi - lo) / 2;",
                 "        if (students(a, mid) <= m) hi = mid - 1;",
                 "        else lo = mid + 1;",
                 "    }",
                 "    return lo;",
                 "}"], 0.6, 2.7, fs=20, lh=0.318, w=5.95)
        m4 = Text("m = 4 students", font_size=28, color=PUR).move_to(P2(-3.3, 2.65))
        rng = MathTex(r"49 \le \text{limit} \le 172", font_size=34, color=GLD).move_to(P2(-3.3, 0.4))
        br = self.brute("every limit", r"O(n \cdot S)", r"O(n \log S)")
        S, lo, hi, i = [], max(books), sum(books), 0
        while lo <= hi:
            m = (lo + hi) // 2
            n = len(split(m))
            ok = n <= 4
            t = f"limit {m}: {n} students  {'works' if ok else 'fails'}"
            S.append(lambda m=m: [cp.show(13)] + paint(m)())
            S.append(lambda t=t, ok=ok, i=i: [FadeIn(row(t, ok, P2(-3.3, -0.2 - 0.38 * i), 20)), cp.show(14 if ok else 15)])
            if ok:
                hi = m - 1
            else:
                lo = m + 1
            i += 1
        ans = lo
        self.nar("Give contiguous books to four students, minimising the largest page count.",
                 [FadeIn(title), FadeIn(VGroup(*rects)), FadeIn(nums)], FadeIn(m4), FadeIn(br))
        self.nar("A limit works if greedy filling needs at most four students.",
                 [FadeIn(cp.g)], lambda: [cp.show(3)] + paint(100)())
        self.nar("The limit lies between the thickest book and the total.",
                 lambda: [FadeIn(rng), cp.show(10)], lambda: cp.show(11))
        self.nar("The smallest working limit is seventy one.",
                 *S, lambda: [cp.show(17)] + paint(ans)(),
                 lambda: [Transform(rng, MathTex(r"\text{smallest limit} = 71", font_size=38, color=GRNc).move_to(P2(-3.3, 0.4)))])

    def sc04_split(self):
        title = self.title_bar("4. Split array and painter's partition")
        books = [25, 46, 28, 49, 24]
        groups = [(0, 1), (2, 2), (3, 3), (4, 4)]
        cols = [BLUEc, GRNc, GLD, PUR]

        def strip(y, label, who):
            g = VGroup()
            x = -3.2
            xs = []
            for v in books:
                w = v * 0.045
                xs.append((x, x + w))
                x += w + 0.06
            for k, (a, b) in enumerate(groups):
                col = cols[k]
                for i in range(a, b + 1):
                    r = Rectangle(width=xs[i][1] - xs[i][0], height=0.6, color=col, stroke_width=3).set_fill(col, 0.4).move_to(P2(sum(xs[i]) / 2, y))
                    g.add(r, Text(str(books[i]), font_size=24).move_to(r))
                g.add(Text(f"{who}{k + 1}", font_size=22, color=col).move_to(P2((xs[a][0] + xs[b][1]) / 2, y - 0.55)))
            t = Text(label, font_size=26, color=WHITE).move_to(P2(-5.0, y))
            return VGroup(t, g)
        s1 = strip(2.1, "books, students", "S")
        s2 = strip(0.6, "array, parts", "P")
        s3 = strip(-0.9, "boards, painters", "W")
        same = badge("allocate(a, 4) = 71", GRNc, fs=30).move_to(P2(0, -2.3))
        brief = Text("minimise the largest contiguous block: same code", font_size=28, color=GLD).move_to(P2(0, -3.1))
        self.nar("Splitting an array into k parts with the smallest largest sum is the same problem.",
                 [FadeIn(title), FadeIn(s1)], FadeIn(s2))
        self.nar("So is painting boards with k painters, where each takes neighbouring boards.", FadeIn(s3))
        self.nar("Only the story changes, and the code is identical.", FadeIn(same))
        self.nar("Recognising this is the real skill.", FadeIn(brief))

    def sc05_gas(self):
        title = self.title_bar("5. Minimise the maximum gas station gap")
        s = list(range(1, 11))
        X = lambda v: -5.95 + (v - 1) * 0.6
        road = Line(P2(X(1), 1.6), P2(X(10), 1.6), color=GREY_B, stroke_width=5)
        st = VGroup(*[Square(0.26, color=BLUEc, stroke_width=3).set_fill(BLUEc, 0.6).move_to(P2(X(v), 1.6)) for v in s])
        labs = VGroup(*[Text(str(v), font_size=22).move_to(P2(X(v), 1.15)) for v in s])
        need = lambda g: sum(math.ceil((s[i] - s[i - 1]) / g) - 1 for i in range(1, len(s)))
        new = []

        def place(g):
            def f():
                out = [FadeOut(d) for d in new]
                new.clear()
                for i in range(1, len(s)):
                    c = math.ceil((s[i] - s[i - 1]) / g) - 1
                    for j in range(1, c + 1):
                        d = Dot(P2(X(s[i - 1] + j / (c + 1) * (s[i] - s[i - 1])), 1.6), radius=0.08, color=GLD)
                        new.append(d)
                        out.append(FadeIn(d))
                return out
            return f
        cp = CP(["double minGap(vector<int>& s, int k) {",
                 "    double lo = 0, hi = 0;",
                 "    for (int i = 1; i < s.size(); i++)",
                 "        hi = max(hi, (double)(s[i] - s[i-1]));",
                 "    while (hi - lo > 1e-6) {",
                 "        double x = (lo + hi) / 2;",
                 "        int need = 0;",
                 "        for (int i = 1; i < s.size(); i++)",
                 "            need += ceil((s[i] - s[i-1]) / x) - 1;",
                 "        if (need <= k) hi = x;",
                 "        else lo = x;",
                 "    }",
                 "    return hi;",
                 "}"], 0.35, 2.55, fs=20, lh=0.37, w=6.15)
        k = Text("add k = 9 new stations", font_size=26, color=PUR).move_to(P2(-3.3, 2.55))
        form = MathTex(r"\text{need} = \sum_i \left( \left\lceil \frac{\text{gap}_i}{x} \right\rceil - 1 \right)", font_size=32).move_to(P2(3.45, -3.15))
        br = self.brute("greedy add", "O(nk)", r"O\!\left(n \log \frac{\max}{\varepsilon}\right)")
        S, lo, hi, it, rows = [], 0.0, 1.0, 0, 0
        while hi - lo > 1e-6:
            x = (lo + hi) / 2
            n = need(x)
            ok = n <= 9
            if it < 5:
                t = f"x = {x:g}: need {n}  {'works' if ok else 'fails'}"
                S.append(lambda x=x: [cp.show(5)] + place(x)())
                S.append(lambda t=t, ok=ok, it=it: [FadeIn(row(t, ok, P2(-3.3, 0.35 - 0.42 * it))), cp.show(9 if ok else 10)])
            if ok:
                hi = x
            else:
                lo = x
            it += 1
        more = Text(f"... {it} halvings in total", font_size=22, color=GREY_B).move_to(P2(-3.3, -1.85))
        fin = MathTex(r"\text{best gap} = 0.5", font_size=42, color=GRNc).move_to(P2(-3.3, -2.45))
        self.nar("We add k new stations to minimise the largest gap between neighbours.",
                 [FadeIn(title), Create(road), FadeIn(st), FadeIn(labs)], FadeIn(k), FadeIn(br))
        self.nar("Now the answer is a real number.",
                 [FadeIn(cp.g), FadeIn(MathTex(r"0 < x \le 1", font_size=34, color=GLD).move_to(P2(-3.3, 0.8)))])
        self.nar("For a gap limit x, count how many stations each segment needs.",
                 lambda: [FadeIn(form), cp.show(8)] + place(0.5)())
        self.nar("If the total is at most k, the limit works.",
                 lambda: [cp.show(9)] + [d.animate.set_color(GRNc) for d in new])
        self.nar("We halve the range until it is very small.",
                 lambda: cp.show(4), *S, lambda: [FadeIn(more)])
        self.nar("Here the best gap is one half.",
                 lambda: [cp.show(12), FadeIn(fin)] + place(0.5)())

    def sc90_recap(self):
        title = self.title_bar("Recap")
        rows = self.recap_rows([
            (mini([2, 3, 4, 7, 11], ORIGIN, green=(4,)), "Kth missing searches a count"),
            (mini(["C", "", "C", "", "C"], ORIGIN, on=(0, 2, 4)), "Cows: maximise the smallest distance"),
            (mini([25, 46, 28, 49, 24], ORIGIN, on=(0, 1), w=0.5), "Books, painters, array split: minimise the largest load"),
            (mini([".5", ".5", ".5", ".5"], ORIGIN, green=(0, 1, 2, 3), w=0.5), "Gas stations search real numbers to a tolerance"),
        ])
        self.nar("To recap.", FadeIn(title))
        self.nar("The kth missing number searches a count.", FadeIn(rows[0]))
        self.nar("Cows maximise the smallest distance.", FadeIn(rows[1]))
        self.nar("Books, painters and array splitting minimise the largest load.", FadeIn(rows[2]))
        self.nar("Gas stations search real numbers to a tolerance.", FadeIn(rows[3]))

    def sc99_end(self):
        self.end_card("DSA 4.4", "Binary search: hard problems")
