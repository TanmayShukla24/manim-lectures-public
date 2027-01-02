from dsalib import *
from chelp import lazy_nar, box, tx, mono, mt, cells
from dsa_up_l import Talk, eg_row, costs, pnote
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



def search(lo, hi, ok, want_first):
    """run the search for real; returns [(lo, hi, mid, passed, new_lo, new_hi)] and the answer"""
    out = []
    ans = None
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        a, b = lo, hi
        passed = ok(mid)
        if passed:
            ans = mid
        if passed == want_first:
            hi = mid - 1
        else:
            lo = mid + 1
        out.append((a, b, mid, passed, lo, hi))
    return out, ans


class Range:
    """number line L..H with the live window and the mid marker"""
    def __init__(s, L, H, y, x0=-6.0, x1=-0.7):
        s.L, s.H, s.y, s.x0, s.x1 = L, H, y, x0, x1
        s.base = Line(P2(x0, y), P2(x1, y), color=GREY_B, stroke_width=4)
        s.ends = VGroup(Text(str(L), font_size=22).move_to(P2(x0, y - 0.45)), Text(str(H), font_size=22).move_to(P2(x1, y - 0.45)))
        s.band = s.make(L, H)
        s.g = VGroup(s.base, s.band, s.ends)
        s.mark = None

    def x(s, v):
        return s.x0 + (v - s.L) * (s.x1 - s.x0) / (s.H - s.L)

    def make(s, a, b):
        if a > b:
            return Rectangle(width=0.02, height=0.36, stroke_width=0).set_fill(BLUEc, 0).move_to(P2(s.x(a), s.y))
        return Rectangle(width=max(s.x(b) - s.x(a), 0.14), height=0.36, stroke_width=0).set_fill(BLUEc, 0.55).move_to(P2((s.x(a) + s.x(b)) / 2, s.y))

    def window(s, a, b):
        return Transform(s.band, s.make(a, b))

    def mid(s, m):
        tri = Triangle(color=GLD).set_fill(GLD, 1).scale(0.12).rotate(PI).move_to(P2(s.x(m), s.y + 0.34))
        t = Text(f"mid {m}", font_size=22, color=GLD).move_to(P2(min(max(s.x(m), s.x0 + 0.4), s.x1 - 0.4), s.y + 0.72))
        new = VGroup(tri, t)
        if s.mark is None:
            s.mark = new
            return FadeIn(new)
        old = s.mark
        s.mark = new
        return ReplacementTransform(old, new)


def row(txt, ok, y, x=-3.35, fs=22):
    col = GRNc if ok else REDc
    return Text(txt, font_size=fs, color=col).move_to(P2(x, y))


class D42(BS, Talk):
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

    def brute(self, a, b, pos=None):
        g = VGroup(badge("Brute", REDc, fs=20), MathTex(a, font_size=32, color=REDc),
                   badge("Best", GRNc, fs=20), MathTex(b, font_size=32, color=GRNc)).arrange(RIGHT, buff=0.18)
        return g.fit(6.3).move_to(P2(-3.3, -3.25) if pos is None else pos)

    def step(self, R, tr, i, text, y, cp=None, line=None):
        """one traced iteration: mid marker, verdict row, then the window shrinks"""
        a, b, m, ok, na, nb = tr[i]
        return [lambda: [R.mid(m)] + ([cp.show(line)] if cp else []),
                lambda: [FadeIn(row(text, ok, y)), R.window(na, nb)]]

    def sc00_title(self):
        self.title_card("DSA 4.2", "Binary search on answers I")

    def sc00b_recap(self):
        A = VGroup(mini([4, 5, 6, 7, 0, 1, 2], P2(-3.2, 1.6), green=(4,), w=0.6), mini([1, 2, 3, 5, 4, 2, 6, 1], P2(3.0, 1.6), green=(3,), w=0.6))
        test = badge("one test: keep left or keep right?", GLD, fs=28).move_to(P2(0, 0.2))
        gone = Cross(A, stroke_width=6)
        R = Range(1, 100, -1.6, -5.0, 5.0)
        lab = Text("possible answers", font_size=30, color=BLUEc).move_to(P2(0, -2.8))
        self.nar("Last time we halved rotated and bumpy arrays.", FadeIn(A))
        self.nar("In each case one test told us which side to keep.", FadeIn(test))
        self.nar("Today there is no array to search at all.", [FadeOut(A), FadeOut(test), FadeIn(Text("no array to search", font_size=36, color=REDc).move_to(P2(0, 0.6)))])
        self.nar("We search the range of possible answers.",
                 [Create(R.base), FadeIn(R.ends), FadeIn(R.band)], FadeIn(lab), R.window(50, 100), R.window(50, 75))

    def sc01_recipe(self):
        title = self.title_bar("The recipe")
        A = AV([1, 2, 3, 4, 5, 6, 7, 8, 9], cx=-3.3, y=0.9, w=0.66, fs=26, idx=False)
        tr, ans = search(1, 9, lambda v: v >= 5, True)
        words = [Text("YES" if v >= 5 else "NO", font_size=20, color=GRNc if v >= 5 else REDc).move_to(A.c[v - 1] + DOWN * 0.62) for v in range(1, 10)]
        low = Text("low", font_size=24, color=GLD).move_to(A.c[0] + UP * 0.65)
        high = Text("high", font_size=24, color=GLD).move_to(A.c[8] + UP * 0.65)
        sw = DashedLine(P2((A.c[3][0] + A.c[4][0]) / 2, 1.9), P2((A.c[3][0] + A.c[4][0]) / 2, -0.15), color=GLD, stroke_width=5)
        swl = Text("one switch", font_size=24, color=GLD).move_to(P2(sw.get_center()[0], 2.2))
        cp = CP([
            'int lo = low, hi = high;',
            'int ans = -1;',
            'while (lo <= hi) {',
            '  int mid = lo + (hi - lo) / 2;',
            '  if (works(mid)) {',
            '    ans = mid;',
            '    hi = mid - 1;',
            '  } else lo = mid + 1;',
            '}',
        ], 0.35, 1.8, fs=24, lh=0.46, w=6.55)
        cap = Text("first answer that works", font_size=24, color=GREY_B).move_to(P2(3.5, 2.5))
        q = badge("works(x) ?", PUR, fs=28).move_to(P2(3.5, 0.9))
        say = self.talk(P2(-3.3, -1.3))

        def paint(a, b, m=None, win=None):
            out = []
            for i in range(9):
                v = i + 1
                on = a <= v <= b
                col, op = (GRNc, 0.55) if v == win else ((BG, 1) if on else (REDc, 0.22))
                sc, sw_ = (GLD, 6) if v == m else (GREY_B, 3)
                out.append(A.r[i].animate.set_fill(col, op).set_stroke(sc, sw_))
            return out
        self.nar("Here is the recipe we reuse.", [FadeIn(title), FadeIn(q)])
        self.nar("List the possible answers as a range from low to high.", FadeIn(A.g), [FadeIn(low), FadeIn(high)])
        self.nar("Write a test that says whether an answer works.",
                 *[FadeIn(words[i]) for i in (0, 8)], LaggedStart(*[FadeIn(w) for w in words[1:8]]))
        self.nar("If it works, every larger answer also works, or every smaller one does.",
                 lambda: [A.r[i].animate.set_fill(GRNc, 0.35) for i in range(4, 9)],
                 say("here: once it works, every larger one works", GRNc))
        self.nar("That single switch is what allows halving.",
                 [Create(sw), FadeIn(swl)], lambda: paint(1, 9))
        steps = []
        for a, b, m, ok, na, nb in tr:
            steps.append(lambda m=m, a=a, b=b: paint(a, b, m) + say(f"mid = {m}: {'YES, search left' if m >= 5 else 'NO, search right'}", GRNc if m >= 5 else REDc)())
            steps.append(lambda na=na, nb=nb, m=m: paint(na, nb, m))
        self.nar("Then binary search for the switch point.",
                 [FadeOut(q), FadeOut(sw), FadeOut(swl), FadeIn(cp.g), FadeIn(cap)],
                 *steps,
                 lambda: paint(10, 9, win=ans) + say(f"switch point = {ans}", GRNc)() + [cp.show(5)])

    def sc02_sqrt(self):
        title = self.title_bar("Square root of 80")
        R = Range(1, 80, 1.9)
        tr, ans = search(1, 80, lambda m: m * m <= 80, False)
        cp = CP([
            'int mySqrt(int x) {',
            '  int lo = 1, hi = x, ans = 0;',
            '  while (lo <= hi) {',
            '    int mid = lo + (hi - lo) / 2;',
            '    long long sq =',
            '        (long long)mid * mid;',
            '    if (sq <= x) {',
            '      ans = mid;',
            '      lo = mid + 1;',
            '    } else hi = mid - 1;',
            '  }',
            '  return ans;',
            '}',
        ], 0.35, 2.6, fs=24, lh=0.43, w=6.55)
        br = self.brute(r"O(\sqrt{x})", r"O(\log x)")
        goal = MathTex(r"\lfloor \sqrt{80} \rfloor = ?", font_size=42, color=WHITE).move_to(P2(3.4, -3.35))
        done = MathTex(r"\lfloor \sqrt{80} \rfloor = 8", font_size=42, color=GRNc).move_to(P2(3.4, -3.35))
        S = []
        for i, (a, b, m, ok, na, nb) in enumerate(tr):
            S += self.step(R, tr, i, f"{m} x {m} = {m * m}  {'<= 80  yes' if ok else '> 80  no'}", 0.85 - 0.45 * i, cp, 7 if ok else 9)
        self.nar("Start with the integer square root of eighty.", [FadeIn(title), FadeIn(goal)])
        self.nar("We search from one to eighty.", [FadeIn(R.g), FadeIn(cp.g), FadeIn(br)])
        self.nar("A number passes if its square is at most eighty.", lambda: cp.show(6), *S[:6])
        self.nar("We keep the largest one that passes, which is eight.",
                 *S[6:], lambda: [ReplacementTransform(goal, done), cp.show(11)])

    def nthcode(self):
        cp = CP([
            'int nthRoot(int n, int m) {',
            '  int lo = 1, hi = m;',
            '  while (lo <= hi) {',
            '    int mid = lo + (hi - lo) / 2;',
            '    long long p = 1;',
            '    for (int i = 0;',
            '         i < n && p <= m; i++)',
            '      p *= mid;',
            '    if (p == m) return mid;',
            '    if (p < m) lo = mid + 1;',
            '    else hi = mid - 1;',
            '  }',
            '  return -1;',
            '}',
        ], 0.35, 2.65, fs=24, lh=0.41, w=6.55)
        return cp

    def sc03_nroot(self):
        title = self.title_bar("The N th root")
        cp = self.nthcode()

        def trace(M):
            lo, hi, out = 1, M, []
            while lo <= hi:
                mid = lo + (hi - lo) // 2
                p, i = 1, 0
                while i < 3 and p <= M:
                    p *= mid
                    i += 1
                exact = p == M
                if not exact:
                    if p < M:
                        lo = mid + 1
                    else:
                        hi = mid - 1
                out.append((mid, p, i, exact, lo, hi))
                if exact:
                    break
            return out

        def rows(R, M, tr):
            S = []
            for k, (m, p, i, exact, na, nb) in enumerate(tr):
                prod = " x ".join([str(m)] * i)
                if exact:
                    t = f"{prod} = {p}, found"
                elif p < M:
                    t = f"{prod} = {p} < {M}, go right"
                elif i < 3:
                    t = f"{prod} = {p} > {M}, stop early, go left"
                else:
                    t = f"{prod} = {p} > {M}, go left"
                S.append(lambda m=m, exact=exact, p=p: [R.mid(m), cp.show(8 if exact else (9 if p < M else 10))])
                S.append(lambda t=t, exact=exact, y=0.85 - 0.45 * k, na=na, nb=nb: [FadeIn(row(t, exact, y) if exact else Text(t, font_size=22, color=GREY_B).move_to(P2(-3.35, y))), R.window(na, nb)])
            return S
        R = Range(1, 27, 1.9)
        R2 = Range(1, 30, 1.9)
        t27, t30 = trace(27), trace(30)
        g27 = MathTex(r"\sqrt[3]{27}", font_size=44).move_to(P2(3.4, -3.42))
        a27 = MathTex(r"\sqrt[3]{27} = 3", font_size=44, color=GRNc).move_to(P2(3.4, -3.42))
        g30 = MathTex(r"\sqrt[3]{30}", font_size=44).move_to(P2(3.4, -3.42))
        a30 = MathTex(r"\sqrt[3]{30}: \; \text{return } -1", font_size=42, color=REDc).move_to(P2(3.4, -3.42))
        br = self.brute(r"O(m^{1/n})", r"O(n \log m)")
        S27, S30 = rows(R, 27, t27), rows(R2, 30, t30)
        self.nar("The same search finds the N th root.", [FadeIn(title), FadeIn(cp.g), FadeIn(R.g)], FadeIn(br))
        self.nar("We raise the middle to the power N, stopping early once it passes M.",
                 lambda: cp.show(5), *S27[:2])

        def keep_rows():
            return [m for m in self.mobjects if isinstance(m, Text) and abs(m.get_center()[0] + 3.35) < 0.2 and -2.6 < m.get_center()[1] < 1.1]
        self.nar("The cube root of twenty seven is three.", FadeIn(g27), *S27[2:],
                 lambda: [ReplacementTransform(g27, a27)])
        self.nar("The cube root of thirty is not a whole number, so we return minus one.",
                 lambda: [FadeOut(m) for m in keep_rows()] + [FadeOut(R.g), FadeOut(R.mark), FadeOut(a27), FadeIn(R2.g), FadeIn(g30)],
                 *S30, lambda: [cp.show(12), ReplacementTransform(g30, a30)])

    def sc04_koko(self):
        title = self.title_bar("Koko eating bananas")
        piles = [3, 6, 7, 11]
        px = [-5.6, -4.1, -2.6, -1.1]
        bars = VGroup(*[Rectangle(width=0.8, height=p * 0.17, color=GLD, stroke_width=2.5).set_fill(GLD, 0.4).move_to(P2(px[i], 0.55 + p * 0.17 / 2)) for i, p in enumerate(piles)])
        nums = VGroup(*[Text(str(p), font_size=24).move_to(P2(px[i], 0.55 + p * 0.17 + 0.22)) for i, p in enumerate(piles)])
        hours = [Text(" ", font_size=22) for _ in piles]

        def hlab(k):
            def f():
                out = []
                for i, p in enumerate(piles):
                    new = Text(f"{(p + k - 1) // k} h", font_size=26, color=BLUEc).move_to(P2(px[i], 0.18))
                    out += [FadeOut(hours[i]), FadeIn(new)]
                    hours[i] = new
                return out
            return f
        tot = lambda k: sum((p + k - 1) // k for p in piles)
        R = Range(1, 11, -1.15, -5.9, -0.8)
        tr, ans = search(1, 11, lambda k: tot(k) <= 8, True)
        cph = CP([
            'long long hours(',
            '    vector<int>& p, int k) {',
            '  long long h = 0;',
            '  for (int x : p)',
            '    h += (x + k - 1) / k;',
            '  return h;',
            '}',
        ], 0.35, 2.4, fs=26, lh=0.5, w=6.55)
        cp = CP([
            'int lo = 1, ans = 0;',
            'int hi = *max_element(',
            '    p.begin(), p.end());',
            'while (lo <= hi) {',
            '  int k = lo + (hi - lo) / 2;',
            '  if (hours(p, k) <= H) {',
            '    ans = k;',
            '    hi = k - 1;',
            '  } else lo = k + 1;',
            '}',
            'return ans;',
        ], 0.35, 2.5, fs=24, lh=0.45, w=6.55)
        limit = Text("H = 8 hours", font_size=28, color=PUR).move_to(P2(-3.35, 2.95))
        form = MathTex(r"\text{hours of one pile} = \left\lceil \frac{\text{size}}{K} \right\rceil", font_size=32).move_to(P2(3.4, -3.2))
        br = self.brute(r"O(n \cdot \max)", r"O(n \log \max)")
        S = []
        for i, (a, b, m, ok, na, nb) in enumerate(tr):
            t = f"K = {m}: total {tot(m)} hours  {'fits' if ok else 'too slow'}"
            S.append([lambda m=m: [R.mid(m), cp.show(5)] + hlab(m)()])
            S.append(lambda t=t, ok=ok, i=i, na=na, nb=nb: [FadeIn(row(t, ok, -1.95 - 0.38 * i)), R.window(na, nb), cp.show(7 if ok else 8)])
        S = [x[0] if isinstance(x, list) else x for x in S]
        self.nar("Koko eats bananas at speed K per hour, one pile at a time.", [FadeIn(title), FadeIn(bars)], FadeIn(nums))
        self.nar("She has eight hours for piles of three, six, seven and eleven.", FadeIn(limit))
        self.nar("At speed K, a pile takes its size over K, rounded up.",
                 [FadeIn(form), FadeIn(cph.g)], lambda: hlab(4)() + [cph.show(4)])
        self.nar("A faster speed never takes longer, so we search for the smallest speed that fits.",
                 lambda: [FadeIn(R.g), FadeOut(cph.g), FadeIn(cp.g)], lambda: cp.show(5), *S[:4])
        self.nar("The answer is four, using exactly eight hours.",
                 *S[4:], lambda: [cp.show(10), R.window(ans, ans)] + hlab(ans)(),
                 [FadeOut(form), FadeIn(br)])

    def sc05_bouquets(self):
        title = self.title_bar("Minimum days for bouquets")
        bloom = [7, 7, 7, 7, 13, 11, 12, 7]
        fx = [-6.05 + 0.75 * i for i in range(8)]
        pots = [Circle(radius=0.3, color=GREY_B, stroke_width=3).set_fill(BG, 1).move_to(P2(fx[i], 1.4)) for i in range(8)]
        days = VGroup(*[Text(str(v), font_size=24).move_to(P2(fx[i], 1.4)) for i, v in enumerate(bloom)])
        need = Text("m = 2 bouquets, k = 3 adjacent flowers", font_size=24, color=PUR).move_to(P2(-3.4, 2.6))
        braces = []

        def test(d):
            run, made, spans = 0, 0, []
            for i, b in enumerate(bloom):
                run = run + 1 if b <= d else 0
                if run == 3:
                    made += 1
                    run = 0
                    spans.append((i - 2, i))
            return made, spans

        def bloomf(d):
            def f():
                made, spans = test(d)
                out = [pots[i].animate.set_fill(GLD if bloom[i] <= d else BG, 0.45 if bloom[i] <= d else 1) for i in range(8)]
                out += [FadeOut(b) for b in braces]
                braces.clear()
                for a, b in spans:
                    br = Line(P2(fx[a] - 0.28, 0.9), P2(fx[b] + 0.28, 0.9), color=GRNc, stroke_width=8)
                    braces.append(br)
                    out.append(FadeIn(br))
                return out
            return f
        R = Range(7, 13, -0.55, -5.9, -0.8)
        tr, ans = search(7, 13, lambda d: test(d)[0] >= 2, True)
        cpk = CP([
            'bool ok(vector<int>& b,',
            '        int day, int m, int k) {',
            '  int run = 0, made = 0;',
            '  for (int x : b) {',
            '    if (x <= day) run++;',
            '    else run = 0;',
            '    if (run == k) {',
            '      made++;',
            '      run = 0;',
            '    }',
            '  }',
            '  return made >= m;',
            '}',
        ], 0.35, 2.65, fs=24, lh=0.43, w=6.55)
        cp = CP([
            'int lo = *min_element(',
            '    b.begin(), b.end());',
            'int hi = *max_element(',
            '    b.begin(), b.end());',
            'int ans = -1;',
            'while (lo <= hi) {',
            '  int day = lo + (hi - lo) / 2;',
            '  if (ok(b, day, m, k)) {',
            '    ans = day;',
            '    hi = day - 1;',
            '  } else lo = day + 1;',
            '}',
            'return ans;',
        ], 0.35, 2.6, fs=24, lh=0.43, w=6.55)
        br_ = self.brute(r"O(n \cdot \text{days})", r"O(n \log \max)")
        day = Var("day", 7, P2(-5.4, 0.4), GLD, 26)
        S = []
        for i, (a, b, m, ok, na, nb) in enumerate(tr):
            made = test(m)[0]
            t = f"day {m}: {made} bouquet{'s' if made != 1 else ''}  {'enough' if ok else 'not enough'}"
            S.append(lambda m=m: [R.mid(m), day.set(m), cp.show(7)] + bloomf(m)())
            S.append(lambda t=t, ok=ok, i=i, na=na, nb=nb: [FadeIn(row(t, ok, -1.45 - 0.42 * i)), R.window(na, nb), cp.show(8 if ok else 10)])
        self.nar("We need two bouquets, each of three adjacent bloomed flowers.",
                 [FadeIn(title), FadeIn(VGroup(*pots)), FadeIn(days)], FadeIn(need))
        self.nar("Waiting longer only adds flowers, so the test switches once.",
                 lambda: [FadeIn(day.t)] + bloomf(7)(), lambda: bloomf(12)() + [day.set(12)])
        self.nar("For a given day, count runs of bloomed flowers in one pass.",
                 FadeIn(cpk.g), lambda: cpk.show(4), lambda: cpk.show(6))
        self.nar("The earliest day that gives two bouquets is twelve.",
                 [FadeOut(cpk.g), FadeIn(cp.g), FadeIn(R.g)], *S,
                 lambda: [cp.show(12), R.window(ans, ans), day.set(ans)] + bloomf(ans)(), FadeIn(br_))

    def sc06_divisor(self):
        title = self.title_bar("Smallest divisor")
        vals = [1, 2, 5, 9]
        A = AV(vals, cx=-3.35, y=1.7, w=1.0, fs=30, idx=False)
        res = [Text(" ", font_size=22) for _ in vals]
        tot = lambda d: sum((v + d - 1) // d for v in vals)
        total = Var("sum", "-", P2(-4.3, 0.12), GLD, 30)
        dv = Var("d", "-", P2(-2.0, 0.12), BLUEc, 30)

        def divf(d):
            def f():
                out = []
                for i, v in enumerate(vals):
                    new = Text(str((v + d - 1) // d), font_size=32, color=BLUEc).move_to(A.c[i] + DOWN * 0.95)
                    out += [FadeOut(res[i]), FadeIn(new)]
                    res[i] = new
                return out + [total.set(tot(d)), dv.set(d)]
            return f
        limit = Text("threshold = 6", font_size=28, color=PUR).move_to(P2(-3.35, 2.75))
        R = Range(1, 9, -1.15, -5.9, -0.8)
        tr, ans = search(1, 9, lambda d: tot(d) <= 6, True)
        cpt = CP([
            'long long total(',
            '    vector<int>& a, int d) {',
            '  long long sum = 0;',
            '  for (int x : a)',
            '    sum += (x + d - 1) / d;',
            '  return sum;',
            '}',
        ], 0.35, 2.4, fs=26, lh=0.5, w=6.55)
        cp = CP([
            'int lo = 1, ans = -1;',
            'int hi = *max_element(',
            '    a.begin(), a.end());',
            'while (lo <= hi) {',
            '  int d = lo + (hi - lo) / 2;',
            '  if (total(a, d) <= t) {',
            '    ans = d;',
            '    hi = d - 1;',
            '  } else lo = d + 1;',
            '}',
            'return ans;',
        ], 0.35, 2.5, fs=24, lh=0.45, w=6.55)
        form = MathTex(r"\text{sum}(d) = \sum_i \left\lceil \frac{a_i}{d} \right\rceil", font_size=30).move_to(P2(3.4, -3.15))
        br = self.brute(r"O(n \cdot \max)", r"O(n \log \max)")
        S = []
        for i, (a, b, m, ok, na, nb) in enumerate(tr):
            t = f"d = {m}: sum {tot(m)}  {'<= 6' if ok else '> 6'}"
            S.append(lambda m=m: [R.mid(m), cp.show(5)] + divf(m)())
            S.append(lambda t=t, ok=ok, i=i, na=na, nb=nb: [FadeIn(row(t, ok, -1.95 - 0.3 * i, fs=20)), R.window(na, nb), cp.show(7 if ok else 8)])
        self.nar("Divide every number by d, round up, and add the results.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(cpt.g), FadeIn(limit)],
                 lambda: [FadeIn(total.t), FadeIn(dv.t), FadeIn(form)],
                 lambda: divf(2)() + [cpt.show(4)])
        self.nar("A larger divisor gives a smaller total.", divf(4), divf(8))
        self.nar("We search for the smallest divisor whose total is at most six.", [FadeOut(cpt.g), FadeIn(cp.g), FadeIn(R.g)], *S[:4])
        self.nar("It is five.", *S[4:], lambda: [cp.show(10), R.window(ans, ans)] + divf(ans)(), [FadeOut(form), FadeIn(br)])

    def sc07_ship(self):
        title = self.title_bar("Ship packages within D days")
        w = list(range(1, 11))
        A = AV(w, cx=-3.35, y=2.45, w=0.57, fs=22, idx=False)

        def load(cap):
            days, cur = [[]], 0
            for x in w:
                if cur + x > cap:
                    days.append([])
                    cur = 0
                days[-1].append(x)
                cur += x
            return days
        shown = []

        def fill(cap):
            def f():
                out = [FadeOut(m) for m in shown]
                shown.clear()
                D = load(cap)
                for i, d in enumerate(D):
                    y = 1.55 - 0.42 * i
                    col = GRNc if i < 5 else REDc
                    g = VGroup(Text(f"day {i + 1}", font_size=20, color=col).move_to(P2(-5.7, y)))
                    x = -5.1
                    g.add(Rectangle(width=2.4, height=0.34, color=GREY_D, stroke_width=1.5).move_to(P2(x + 1.2, y)))
                    for v in d:
                        wd = v * 2.4 / cap
                        r = Rectangle(width=wd, height=0.34, color=col, stroke_width=2).set_fill(col, 0.3).move_to(P2(x + wd / 2, y))
                        g.add(r)
                        x += wd
                    parts = [str(v) for v in d] if len(d) <= 3 else [str(d[0]), "...", str(d[-1])]
                    g.add(Text(" + ".join(parts) + f" = {sum(d)}", font_size=20).move_to(P2(-2.45, y), aligned_edge=LEFT))
                    shown.append(g)
                    out.append(FadeIn(g))
                return out
            return f
        R = Range(10, 55, -1.6, -5.9, -0.8)
        tr, ans = search(10, 55, lambda c: len(load(c)) <= 5, True)
        cpn = CP([
            'int need(vector<int>& w,',
            '         int cap) {',
            '  int days = 1, load = 0;',
            '  for (int x : w) {',
            '    if (load + x > cap) {',
            '      days++;',
            '      load = 0;',
            '    }',
            '    load += x;',
            '  }',
            '  return days;',
            '}',
        ], 0.35, 2.6, fs=24, lh=0.44, w=6.55)
        cp = CP([
            'int lo = *max_element(',
            '    w.begin(), w.end());',
            'int hi = accumulate(',
            '    w.begin(), w.end(), 0);',
            'int ans = hi;',
            'while (lo <= hi) {',
            '  int cap = lo + (hi - lo) / 2;',
            '  if (need(w, cap) <= D) {',
            '    ans = cap;',
            '    hi = cap - 1;',
            '  } else lo = cap + 1;',
            '}',
            'return ans;',
        ], 0.35, 2.6, fs=24, lh=0.43, w=6.55)
        lim = Text("D = 5", font_size=28, color=PUR).move_to(P2(-3.35, 3.0))
        rng = MathTex(r"10 \le \text{capacity} \le 55", font_size=34, color=GLD).move_to(P2(3.4, -3.25))
        br = VGroup(badge("Brute", REDc, fs=20), MathTex(r"O(n \cdot S)", font_size=30, color=REDc),
                    badge("Best", GRNc, fs=20), MathTex(r"O(n \log S)", font_size=30, color=GRNc)).arrange(RIGHT, buff=0.15).fit(5.9).move_to(P2(3.5, -3.3))
        S = []
        for i, (a, b, m, ok, na, nb) in enumerate(tr):
            t = f"cap {m}: {len(load(m))} days  {'fits' if ok else 'too many'}"
            S.append(lambda m=m: [R.mid(m), cp.show(6)] + fill(m)())
            S.append(lambda t=t, ok=ok, i=i, na=na, nb=nb: [FadeIn(row(t, ok, -2.4 - 0.29 * i, fs=20)), R.window(na, nb), cp.show(8 if ok else 10)])
        self.nar("Packages must ship in order within five days.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(lim), FadeIn(cp.g)])
        self.nar("The capacity is at least the heaviest package and at most the total weight.",
                 lambda: [A.r[9].animate.set_fill(GLD, 0.5), cp.show(0)],
                 lambda: [FadeIn(rng), FadeIn(R.g), cp.show(2)] + [A.r[i].animate.set_fill(BLUEc, 0.3) for i in range(9)])
        self.nar("For a given capacity, fill each day greedily and count the days.",
                 lambda: [A.r[i].animate.set_fill(BG, 1) for i in range(10)] + [FadeOut(cp.g), FadeIn(cpn.g)], lambda: fill(15)() + [cpn.show(4)])
        self.nar("The smallest capacity that needs at most five days is fifteen.",
                 [FadeOut(cpn.g), FadeIn(cp.g)], *S, lambda: [cp.show(12), R.window(ans, ans)] + fill(ans)(), [FadeOut(rng), FadeIn(br)])

    def sc01b_why(self):
        title = self.title_bar("Why halving is safe")
        v = ["N", "N", "N", "N", "Y", "Y", "Y", "Y", "Y"]
        A = AV(v, cx=0, y=1.9, w=0.85, fs=30, idx=False)
        for i, c in enumerate(v):
            A.t[i].set_color(GRNc if c == "Y" else REDc)
        a = pnote("everything left of lo has failed", 0.5, REDc)
        b = pnote("everything right of hi has passed, and ans holds the smallest of them", -0.2, GRNc)
        self.nar("Why can we throw away half of the answers without looking at them?",
                 [FadeIn(title), FadeIn(A.g)])
        self.nar("Everything left of low has already failed, directly or because something larger failed.",
                 lambda: [FadeIn(a), *[box(A, i, REDc, op=0.25) for i in range(4)]])
        self.nar("Everything right of high has passed, and we remember the smallest of those.",
                 lambda: [FadeIn(b), *[box(A, i, GRNc, op=0.25) for i in range(5, 9)]])
        self.nar("What breaks if the test switches twice?", self.ask("Two switches?", "doubtful"))
        w = ["N", "Y", "N", "N", "N", "Y", "Y", "Y", "Y"]
        B = AV(w, cx=0, y=-1.5, w=0.85, fs=30, idx=False)
        for i, c in enumerate(w):
            B.t[i].set_color(GRNc if c == "Y" else REDc)
        self.nar("Here the middle fails, so we discard the left half and lose the passing answer inside it.",
                 lambda: FadeIn(B.g), lambda: [box(B, 4, GLD), box(B, 1, GLD)])
        c = cost("halving needs", r"\text{one switch only}", GLD, P2(0, -2.5), 36)
        self.nar("So always check that the test switches only once before using this recipe.",
                 self.hush(), lambda: FadeIn(c))

    def sc02b_edges(self):
        title = self.title_bar("Square root: why and edges")
        br = mono("r = 0; while ((r+1)*(r+1) <= x) r++;", 0, 2.5, 26, REDc, w=11)
        k = pnote("about 46000 steps for the largest int, against about 31", 1.9, REDc)
        self.nar("The simple way counts upward until the square passes the number.",
                 [FadeIn(title), FadeIn(br)])
        self.nar("For the largest int that is about forty six thousand steps, while halving needs about thirty one.",
                 lambda: FadeIn(k))
        m = mt(r"m^2\le x\ \text{holds for small } m,\ \text{then never again}", 0, 1.1, 36, GLD)
        self.nar("Squares only grow, so the test passes up to one point and fails after it.", lambda: FadeIn(m))
        r = [eg_row(0.2, "x = 0", "0", "loop never runs"),
             eg_row(-0.6, "x = 1", "1", "one candidate"),
             eg_row(-1.4, "x = 2147483647", "46340", "needs long long")]
        self.nar("Zero skips the loop and returns zero, and one returns one.", lambda: FadeIn(r[0]), lambda: FadeIn(r[1]))
        self.nar("For the largest int, mid times mid overflows an int, so we use long long.", lambda: FadeIn(r[2]))
        c = costs(r"O(\log x)", r"O(1)", -2.6)
        self.nar("The time is logarithmic and the extra memory is constant.", lambda: FadeIn(c))

    def sc03b_edges(self):
        title = self.title_bar("N th root: why and edges")
        k = pnote("simple: try 1, 2, 3, ... until the power reaches M", 2.5, REDc)
        m = mt(r"1^N<2^N<3^N<\cdots", 0, 1.65, 40, GLD)
        self.nar("The simple way tries every whole number in turn.", [FadeIn(title), FadeIn(k)])
        self.nar("Powers of positive numbers only increase, so halving is safe.", lambda: FadeIn(m))
        r = [eg_row(0.7, "n=1, m=9", "9", "the number itself"),
             eg_row(-0.1, "n=5, m=1", "1", "only candidate"),
             eg_row(-0.9, "n=2, m=10", "-1", "3x3 < 10 < 4x4", REDc)]
        self.nar("With N equal to one the root is M, and M equal to one gives one.",
                 lambda: FadeIn(r[0]), lambda: FadeIn(r[1]))
        self.nar("Ten has no whole square root, so the window empties and we return minus one.",
                 lambda: FadeIn(r[2]))
        o = pnote("stop multiplying once p passes m, so p never overflows", -1.7, GRNc)
        self.nar("Stopping the product once it passes M keeps it small enough for long long.", lambda: FadeIn(o))
        c = costs(r"O(N\log M)", r"O(1)", -2.7)
        self.nar("Each test costs at most N multiplications, and there are about log M tests.", lambda: FadeIn(c))

    def sc04b_edges(self):
        title = self.title_bar("Koko: why and edges")
        k = pnote("simple: try speed 1, 2, 3, ... until the hours fit", 2.5, REDc)
        m = mt(r"k \text{ larger}\ \Rightarrow\ \lceil x/k\rceil \text{ not larger}", 0, 1.65, 40, GLD)
        self.nar("The simple way tries every speed, costing the number of piles for each one.",
                 [FadeIn(title), FadeIn(k)])
        self.nar("A higher speed never needs more hours on any pile, so the test switches once.",
                 lambda: FadeIn(m))
        self.nar("Why not start the search at speed zero?", self.ask("Why not start at 0?"))
        r = [eg_row(0.8, "k = 0", "divide by 0", "never a valid speed", REDc),
             eg_row(0.0, "H = 4 piles", "11", "one hour per pile: largest pile"),
             eg_row(-0.8, "H = 27", "1", "one banana an hour is enough")]
        self.nar("Speed zero would divide by zero and eat nothing, so one is the lowest.",
                 lambda: FadeIn(r[0]))
        self.nar("If H equals the number of piles, each pile gets one hour, so the answer is the largest.",
                 self.hush(), lambda: FadeIn(r[1]))
        self.nar("If H is at least the total number of bananas, speed one already works.", lambda: FadeIn(r[2]))
        c = costs(r"O(n\log \max)", r"O(1)", -2.4)
        self.nar("Each test is one pass over the piles, done about log of the largest pile times.",
                 lambda: FadeIn(c))

    def sc05b_edges(self):
        title = self.title_bar("Bouquets: why and edges")
        k = pnote("simple: test every day from the first bloom to the last", 2.5, REDc)
        m = pnote("a later day only adds open flowers, never removes one", 1.7, GLD)
        self.nar("The simple way tests one day after another, which can be billions of days.",
                 [FadeIn(title), FadeIn(k)])
        self.nar("Flowers never close, so once a day works, every later day works.", lambda: FadeIn(m))
        a = cells([7, 7, 7, 7, 13, 11, 12, 7], 0, 0.75, 0.8, GREY_B, {0: GLD, 1: GLD, 2: GLD}, 28)
        self.nar("Counting greedily takes each run of k open flowers as soon as it is complete.",
                 lambda: FadeIn(a))
        r = [eg_row(-0.25, "m=3, k=3, n=8", "-1", "needs 9 flowers", REDc),
             eg_row(-1.05, "k = 1", "m-th bloom", "any m flowers"),
             eg_row(-1.85, "m=1, k=8", "13", "wait for the last one")]
        self.nar("If m times k exceeds the number of flowers, no day can work, and we return minus one.",
                 lambda: FadeIn(r[0]))
        self.nar("With k equal to one, the answer is the day the m-th flower opens.", lambda: FadeIn(r[1]))
        self.nar("One bouquet of all eight flowers must wait for day thirteen.", lambda: FadeIn(r[2]))
        c = costs(r"O(n\log \max)", r"O(1)", -2.9)
        self.nar("Each test is one pass over the flowers, and there are about log of the last day tests.",
                 lambda: FadeIn(c))

    def sc06b_edges(self):
        title = self.title_bar("Smallest divisor: why and edges")
        k = pnote("simple: try d = 1, 2, 3, ... until the sum fits", 2.5, REDc)
        m = pnote("a larger divisor never makes any rounded quotient larger", 1.7, GLD)
        self.nar("The simple way tries every divisor in turn.", [FadeIn(title), FadeIn(k)])
        self.nar("A larger divisor never increases a rounded up quotient, so the test switches once.",
                 lambda: FadeIn(m))
        r = [eg_row(0.6, "t = 4 (= n)", "9", "each term must be 1"),
             eg_row(-0.2, "t = 17 (= total)", "1", "divide by one"),
             eg_row(-1.0, "t < n", "-1", "each term is at least 1", REDc)]
        self.nar("If the threshold equals the count, every term must be one, so we need the largest value.",
                 lambda: FadeIn(r[0]))
        self.nar("If the threshold reaches the plain total, one is enough.", lambda: FadeIn(r[1]))
        self.nar("A threshold below the count is impossible, since every term is at least one.", lambda: FadeIn(r[2]))
        c = costs(r"O(n\log \max)", r"O(1)", -2.4)
        self.nar("The time is the array length times the log of the largest value.", lambda: FadeIn(c))

    def sc07b_greedy(self):
        title = self.title_bar("Why greedy filling is right")
        self.nar("Why is it safe to load each day as full as possible?",
                 FadeIn(title), self.ask("Why fill greedily?"))
        a = VGroup(tx("greedy", -5.2, 2.0, 28, GRNc), cells([1, 2, 3, 4, 5], -2.2, 2.0, 0.75, GRNc, None, 28),
                   cells([6, 7], 2.6, 2.0, 0.75, GRNc, None, 28))
        b = VGroup(tx("early stop", -5.2, 0.8, 28, REDc), cells([1, 2, 3, 4], -2.6, 0.8, 0.75, REDc, None, 28),
                   cells([5, 6], 2.2, 0.8, 0.75, REDc, None, 28))
        cap = tx("capacity 15", 0, 2.85, 28, GLD)
        self.nar("With capacity fifteen, greedy takes one to five today.",
                 self.hush(), lambda: [FadeIn(cap), FadeIn(a)])
        self.nar("Stopping early only pushes package five onto tomorrow.", lambda: FadeIn(b))
        t = pnote("after any day, greedy has shipped at least as much as any other plan", -0.5, GLD)
        self.nar("So after every day, greedy has shipped at least as much as any other plan.", lambda: FadeIn(t))
        u = pnote("so greedy never needs more days", -1.3, GRNc)
        self.nar("That means it never needs more days, and its count is the smallest possible.", lambda: FadeIn(u))

    def sc07c_edges(self):
        title = self.title_bar("Shipping: edges and cost")
        k = pnote("simple: try every capacity from 10 upward", 2.5, REDc)
        self.nar("The simple way tries each capacity in turn, with a full pass for each.",
                 [FadeIn(title), FadeIn(k)])
        m = pnote("more capacity never needs more days", 1.7, GLD)
        self.nar("More capacity never needs more days, so the test switches once.", lambda: FadeIn(m))
        r = [eg_row(0.7, "D = 1", "55", "everything in one day"),
             eg_row(-0.1, "D = 10", "10", "one per day: the heaviest"),
             eg_row(-0.9, "cap < 10", "impossible", "package 10 never fits", REDc)]
        self.nar("With one day the answer is the total weight.", lambda: FadeIn(r[0]))
        self.nar("With as many days as packages, the answer is the heaviest package.", lambda: FadeIn(r[1]))
        self.nar("A capacity below the heaviest package could never carry it, so low starts there.",
                 lambda: FadeIn(r[2]))
        c = costs(r"O(n\log S)", r"O(1)", -2.4)
        self.nar("With S the total weight, the time is n times log S, with constant extra memory.", lambda: FadeIn(c))

    def sc90_recap(self):
        title = self.title_bar("Recap")

        def sw():
            return mini([""] * 7, ORIGIN, green=(4, 5, 6))
        rows = self.recap_rows([
            (sw(), "Any range where a test switches once"),
            (mini([3, 6, 7, 11], ORIGIN), "Roots, speed, bloom day, divisor, capacity"),
        ])
        c = MathTex(r"\text{cost} = \text{test} \times O(\log(\text{range}))", font_size=48, color=GRNc).move_to(P2(0, -1.6))
        self.nar("To recap.", FadeIn(title))
        self.nar("Binary search works on any range where a test switches once.", FadeIn(rows[0]))
        self.nar("Roots, eating speed, bloom day, divisor and capacity all fit.", FadeIn(rows[1]))
        self.nar("The cost is the test times the log of the range.", FadeIn(c))

    def sc99_end(self):
        self.end_card("DSA 4.3", "Binary search on answers II")
