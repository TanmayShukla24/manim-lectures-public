from dsalib import *
from chelp import *

CODE_INT = [
    "sort(v.begin(), v.end());",
    "vector<vector<int>> res;",
    "for (auto &x : v) {",
    "  if (!res.empty() &&",
    "      x[0] <= res.back()[1])",
    "    res.back()[1] =",
    "        max(res.back()[1], x[1]);",
    "  else res.push_back(x);",
    "}",
]
CODE_GAP = [
    "int total = n + m;",
    "int gap = (total + 1) / 2;",
    "while (true) {",
    "  for (int i=0; i+gap<total; i++) {",
    "    int j = i + gap;",
    "    int &x = i<n ? a[i] : b[i-n];",
    "    int &y = j<n ? a[j] : b[j-n];",
    "    if (x > y) swap(x, y);",
    "  }",
    "  if (gap == 1) break;",
    "  gap = (gap + 1) / 2;",
    "}",
]
CODE_RM = [
    "long long n = a.size();",
    "long long d = -n*(n+1)/2;",
    "long long e = -n*(n+1)*(2*n+1)/6;",
    "for (long long x : a) {",
    "  d += x;",
    "  e += x * x;",
    "}",
    "long long s = e / d;",
    "long long rep = (d + s) / 2;",
    "long long mis = rep - d;",
]
CODE_INV = [
    "long long solve(vector<int>&a,",
    "                int lo, int hi) {",
    "  if (lo >= hi) return 0;",
    "  int mid = (lo + hi) / 2;",
    "  long long c = solve(a, lo, mid);",
    "  c += solve(a, mid + 1, hi);",
    "  vector<int> t;",
    "  int i = lo, j = mid + 1;",
    "  while (i <= mid || j <= hi) {",
    "    if (j > hi ||",
    "        (i <= mid && a[i] <= a[j]))",
    "      t.push_back(a[i++]);",
    "    else {",
    "      c += mid - i + 1;",
    "      t.push_back(a[j++]);",
    "  } }",
    "  for (int k = lo; k <= hi; k++)",
    "    a[k] = t[k - lo];",
    "  return c;",
    "}",
]
CODE_REV = [
    "int j = mid + 1;",
    "for (int i = lo; i <= mid; i++) {",
    "  while (j<=hi && a[i] > 2LL*a[j])",
    "    j++;",
    "  res += j - (mid + 1);",
    "}",
    "inplace_merge(a.begin() + lo,",
    "              a.begin() + mid + 1,",
    "              a.begin() + hi + 1);",
]
CODE_PROD = [
    "long long pre = 1, suf = 1;",
    "long long best = LLONG_MIN;",
    "for (int i = 0; i < n; i++) {",
    "  if (pre == 0) pre = 1;",
    "  if (suf == 0) suf = 1;",
    "  pre *= a[i];",
    "  suf *= a[n - 1 - i];",
    "  best = max(best, max(pre, suf));",
    "}",
]


def gap_trace(a, b):
    v = a + b
    n = len(v)
    gap = (n + 1) // 2
    out = []
    while True:
        for i in range(n - gap):
            j = i + gap
            sw = v[i] > v[j]
            out.append((gap, i, j, sw))
            if sw:
                v[i], v[j] = v[j], v[i]
        if gap == 1:
            break
        gap = (gap + 1) // 2
    return out, v


class D36(DS):
    nar = lazy_nar

    def sc00_title(self):
        self.title_card("DSA 3.6", "Arrays: hard problems II")

    def sc00b_recap(self):
        h = tx("Where we are", 0, 3.0, 32, GLD)
        two = VGroup(cells([-2, -1, 0, 0, 1, 2], -3.2, 1.3, 0.6), arr(P2(-4.7, 0.45), P2(-4.7, 0.9), GLD),
                     arr(P2(-1.7, 0.45), P2(-1.7, 0.9), GLD), tx("three and four sum", -3.2, 0.05, 22, GREY_B))
        zs = VGroup(cells([15, -2, 2, -8], 3.2, 1.3, 0.6, GREY_B, {1: GRNc, 2: GRNc}), tx("sum 0 block", 3.2, 0.6, 22, GRNc),
                    tx("repeated prefix", 3.2, 0.05, 22, GREY_B))

        def bar(a, b, y, col):
            return Line(P2(-5.9 + a * 0.3, y), P2(-5.9 + b * 0.3, y), color=col, stroke_width=10)
        iv = VGroup(bar(0, 5, -1.3, BLUEc), bar(3, 9, -1.65, BLUEc), bar(11, 13, -1.3, BLUEc), tx("intervals", -4.0, -2.5, 22, GLD))
        mg = VGroup(cells([1, 3, 5], -0.9, -1.2, 0.55), cells([0, 2, 6], 0.9, -1.2, 0.55, PUR),
                    cells([0, 1, 2, 3, 5, 6], 0, -1.85, 0.55, GRNc), tx("merging", 0, -2.5, 22, GLD))
        pr = VGroup(cells([5, 3, 2], 4.1, -1.3, 0.6),
                    CurvedArrow(P2(3.5, -1.65), P2(4.7, -1.65), color=REDc, angle=TAU / 5),
                    tx("counting pairs", 4.1, -2.5, 22, GLD))
        self.nar("Last time sorting and two pointers solved three and four sum.",
                 lambda: [FadeIn(h), FadeIn(two)])
        self.nar("Repeated prefixes found zero sum blocks.", lambda: FadeIn(zs))
        self.nar("Today we finish arrays with intervals, merging and counting pairs.",
                 lambda: FadeIn(iv), lambda: FadeIn(mg), lambda: FadeIn(pr))

    def sc01_intervals(self):
        title = self.title_bar("1. Merge intervals")

        def X(v):
            return -6.2 + v * 0.31

        def bar(a, b, y, col):
            g = VGroup(Line(P2(X(a), y), P2(X(b), y), color=col, stroke_width=14),
                       tx(str(a), X(a), y + 0.34, 22, col), tx(str(b), X(b), y + 0.34, 22, col))
            return g
        axis = VGroup(Line(P2(X(0), -0.1), P2(X(19), -0.1), color=GREY_B, stroke_width=3),
                      *[Line(P2(X(v), -0.18), P2(X(v), -0.02), color=GREY_B, stroke_width=2) for v in range(20)],
                      *[tx(str(v), X(v), -0.45, 20, GREY_C) for v in (0, 5, 10, 15)])
        iv = [(1, 3), (2, 6), (8, 10), (15, 18)]
        ys = [1.9, 1.0, 1.0, 1.0]
        bars = [bar(a, b, y, BLUEc) for (a, b), y in zip(iv, ys)]
        lab = tx("merged", -5.9, -1.1, 24, GRNc)
        cp = CP(CODE_INT, 0.4, 2.1, fs=22, lh=0.46, w=6.2)
        self.nar("Merge all overlapping intervals.",
                 lambda: [FadeIn(title), FadeIn(axis), *[FadeIn(b) for b in bars]])
        self.nar("Sort them by start.",
                 lambda: [FadeIn(cp.g), cp.show(0), *[b[1].animate.set_color(GLD).scale(1.2) for b in bars]])
        m1 = bar(1, 3, -2.0, GRNc)
        self.nar("Keep the last merged interval.",
                 lambda: [cp.show(7), *[b[1].animate.set_color(BLUEc).scale(1 / 1.2) for b in bars], FadeIn(lab),
                          TransformFromCopy(bars[0], m1)])
        m2 = bar(1, 6, -2.0, GRNc)
        cmp1 = mt(r"2\le 3:\ \text{overlap}", -3.3, -2.9, 34, GLD)
        self.nar("If the next one starts inside it, extend its end.",
                 lambda: [cp.show(4), bars[1][0].animate.set_color(GLD), FadeIn(cmp1)],
                 lambda: [cp.show(6), Transform(m1, m2)])
        m3 = bar(8, 10, -2.0, GRNc)
        m4 = bar(15, 18, -2.0, GRNc)
        cmp2 = mt(r"8>6:\ \text{new interval}", -3.3, -2.9, 34, GLD)
        cmp3 = mt(r"15>10:\ \text{new interval}", -3.3, -2.9, 34, GLD)
        self.nar("Otherwise start a new one.",
                 lambda: [cp.show(4), bars[1][0].animate.set_color(BLUEc), bars[2][0].animate.set_color(GLD), FadeOut(cmp1), FadeIn(cmp2)],
                 lambda: [cp.show(7), TransformFromCopy(bars[2], m3)],
                 lambda: [cp.show(4), bars[2][0].animate.set_color(BLUEc), bars[3][0].animate.set_color(GLD), FadeOut(cmp2), FadeIn(cmp3)],
                 lambda: [cp.show(7), TransformFromCopy(bars[3], m4)])
        self.nar("One to three and two to six become one to six.",
                 lambda: [cp.off(), FadeOut(cmp3), bars[3][0].animate.set_color(BLUEc),
                          bars[0][0].animate.set_color(GLD), bars[1][0].animate.set_color(GLD), m1[0].animate.set_stroke(width=22)])

    def sc02_inplace(self):
        title = self.title_bar("2. Merge in place")
        a, b = [1, 3, 5, 7], [0, 2, 6, 8, 9]
        A = AV(a + b, cx=-3.35, y=1.3, w=0.64, fs=28, idx=False)
        for i in range(9):
            d = P2(-0.17 if i < 4 else 0.17, 0)
            A.c[i] = A.c[i] + d
            A.r[i].shift(d)
            A.t[i].shift(d)
        for i in range(4, 9):
            A.r[i].set_stroke(PUR)
        la = tx("a", A.c[0][0] + 0.96, 1.95, 28, BLUEc)
        lb = tx("b", A.c[6][0], 1.95, 28, PUR)
        self.nar("Merge two sorted arrays without extra space, so the first holds the smallest values.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(la), FadeIn(lb)],
                 lambda: [box(A, i, GRNc, op=0.3) for i in range(4)])
        sm = bdg("simple: swap ends, then sort both", -3.35, 0.2, GLD, 24)
        self.nar("A simple method swaps the largest of the first with the smallest of the second, then sorts both.",
                 lambda: [*[plain(A, i) for i in range(4)], FadeIn(sm)],
                 lambda: A.swap(3, 4),
                 lambda: A.swap(2, 5),
                 lambda: [A.setv(i, v) for i, v in enumerate([0, 1, 2, 3, 5, 6, 7, 8, 9])])
        cp = CP(CODE_GAP, 0.4, 2.45, fs=22, lh=0.44, w=6.2)
        gp = Var("gap", 5, P2(-4.2, -0.6), GLD, 34)
        pi = Ptr(A, "i", 0, GLD)
        pj = Ptr(A, "j", 5, GRNc)
        for p in (pi, pj):
            p.g.shift(UP * 0.55)

        def mvp(p, k):
            return p.g.animate.move_to(p.target(k) + UP * 0.55)
        tr, final = gap_trace(a, b)

        def reset():
            out = [FadeOut(sm)]
            for i, v in enumerate(a + b):
                out.append(A.setv(i, v))
            return out
        self.nar("The gap method compares elements a fixed gap apart across both arrays.",
                 reset,
                 lambda: [FadeIn(cp.g), FadeIn(gp.t), cp.show(1)],
                 lambda: [cp.show(4), FadeIn(pi.g), FadeIn(pj.g), box(A, 0, GLD), box(A, 5, GLD)])
        last = [(0, 5)]

        def cmp(i, j, sw, gap=None):
            def f():
                out = []
                for k in last[0]:
                    if k not in (i, j):
                        out.append(box(A, k, BG, op=1, edge=GREY_B))
                for k in (i, j):
                    out.append(box(A, k, GLD, op=0.5, edge=GLD))
                out += [mvp(pi, i), mvp(pj, j), cp.show(7 if sw else 6)]
                last[0] = (i, j)
                return out
            return f
        steps = []
        for gap, i, j, sw in [t for t in tr if t[0] == 5]:
            steps.append(cmp(i, j, sw))
            if sw:
                steps.append(lambda i=i, j=j: A.swap(i, j))
        self.nar("We swap when they are out of order.", *steps)
        steps = []
        g0 = 5
        for gap, i, j, sw in [t for t in tr if t[0] < 5]:
            if gap != g0:
                steps.append(lambda gap=gap: [cp.show(10), gp.set(gap)])
                g0 = gap
            if sw:
                steps.append(cmp(i, j, sw))
                steps.append(lambda i=i, j=j: A.swap(i, j))
        self.nar("The gap halves, rounding up, until it is one.", *steps)
        res = bdg("a = 0 1 2 3     b = 5 6 7 8 9", -3.35, -1.8, GRNc, 26)
        self.nar("The arrays end as zero, one, two, three, and five, six, seven, eight, nine.",
                 lambda: [cp.off(), FadeOut(pi.g), FadeOut(pj.g), *[box(A, i, GRNc, edge=GREY_B) for i in range(9)], FadeIn(res)])

    def sc03_repmiss(self):
        title = self.title_bar("3. Repeat and missing")
        a = [3, 1, 2, 5, 4, 6, 7, 5]
        A = AV(a, cx=-3.3, y=2.05, w=0.74, fs=28, idx=False)
        rng = tx("values should be 1 .. 8", -3.3, 2.85, 24, GREY_B)
        self.nar("One value appears twice and another is missing.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(rng)],
                 lambda: [box(A, 3, REDc), box(A, 7, REDc)])
        C = AV([1, 1, 1, 1, 2, 1, 1, 0], cx=-3.3, y=0.7, w=0.74, fs=28, start=1)
        cl = tx("count of each value", -3.3, -0.35, 22, PUR)
        self.nar("A count array finds both using extra memory.",
                 lambda: [FadeIn(C.g), FadeIn(cl)],
                 lambda: [box(C, 4, REDc), box(C, 7, GLD)])
        e1 = mt(r"S - S_n = 33-36 = -3 = R-M", -3.3, -1.05, 36)
        e2 = mt(r"Q - Q_n = 165-204 = -39 = R^2-M^2", -3.3, -1.75, 36)
        e3 = mt(r"R+M=\frac{-39}{-3}=13", -3.3, -2.55, 36, GLD)
        e4 = mt(r"R=\frac{13-3}{2}=5,\quad M=R+3=8", -3.3, -3.35, 34, GRNc)
        cp = CP(CODE_RM, 0.4, 2.2, fs=22, lh=0.45, w=6.2)
        self.nar("The sum of values differs from the expected sum by repeat minus missing.",
                 lambda: [FadeIn(cp.g), cp.show(4), FadeIn(e1)])
        self.nar("The sum of squares gives a second equation.", lambda: [cp.show(5), FadeIn(e2)])
        self.nar("Dividing them gives repeat plus missing.", lambda: [cp.show(7), FadeIn(e3)])
        self.nar("Solving the two equations gives repeat five and missing eight.",
                 lambda: [cp.show(8), FadeIn(e4)],
                 lambda: [cp.show(9), box(C, 4, GRNc), box(C, 7, GRNc), box(A, 3, GRNc), box(A, 7, GRNc)])

    def sc04_inversions(self):
        title = self.title_bar("4. Count inversions")

        def node(vals, x, y):
            return AV(vals, cx=x, y=y, w=0.56, fs=26, idx=False)
        root = node([5, 3, 2, 4, 1], -3.35, 2.45)
        L = node([5, 3, 2], -4.85, 1.35)
        R = node([4, 1], -1.55, 1.35)
        LL = node([5, 3], -5.55, 0.25)
        LR = node([2], -3.7, 0.25)
        RL = node([4], -2.15, 0.25)
        RR = node([1], -0.95, 0.25)
        a5 = node([5], -5.95, -0.85)
        a3 = node([3], -5.15, -0.85)

        def link(p, c):
            return Line(p.c[0] * 0.5 + p.c[-1] * 0.5 + DOWN * 0.3, c.c[0] * 0.5 + c.c[-1] * 0.5 + UP * 0.3, color=GREY_D, stroke_width=3)
        arc = CurvedArrow(root.c[0] + DOWN * 0.32, root.c[1] + DOWN * 0.32, color=REDc, angle=TAU / 4, tip_length=0.15)
        ex = tx("5 before 3 : inversion", -3.35, 1.45, 24, REDc)
        self.nar("An inversion is a pair in the wrong order.",
                 lambda: [FadeIn(title), FadeIn(root.g)],
                 lambda: [box(root, 0, REDc), box(root, 1, REDc), Create(arc), FadeIn(ex)])
        br = VGroup(bdg("brute: all pairs", -3.35, 0.1, REDc), cost("time", r"O(n^2)", REDc, P2(-3.35, -0.7), 38))
        self.nar("Checking all pairs costs order n squared.", lambda: FadeIn(br))
        cp = CP(CODE_INV, 0.4, 2.8, fs=20, lh=0.318, w=6.2)
        links = [link(root, L), link(root, R), link(L, LL), link(L, LR), link(R, RL), link(R, RR), link(LL, a5), link(LL, a3)]
        cnt = Var("count", 0, P2(-4.4, -2.2), GRNc, 34)
        self.nar("Merge sort counts them while merging.",
                 lambda: [FadeOut(br), FadeOut(arc), FadeOut(ex), plain(root, 0), plain(root, 1), FadeIn(cp.g), cp.show(4)],
                 lambda: [FadeIn(L.g), FadeIn(R.g), FadeIn(links[0]), FadeIn(links[1])],
                 lambda: [FadeIn(LL.g), FadeIn(LR.g), FadeIn(RL.g), FadeIn(RR.g), *[FadeIn(x) for x in links[2:6]]],
                 lambda: [FadeIn(a5.g), FadeIn(a3.g), FadeIn(links[6]), FadeIn(links[7]), FadeIn(cnt.t)])

        def place(parent, k, child, ci, v):
            def f():
                t = child.t[ci].copy()
                old = parent.t[k]
                parent.t[k] = t
                return [FadeOut(old), t.animate.move_to(parent.c[k]), box(child, ci, BLUEc)]
            return f

        def empty(p):
            return lambda: [p.t[k].animate.set_opacity(0) for k in range(p.n)]
        plus = lambda line, v, n: (lambda: [cp.show(line), cnt.set(v), FadeIn(n)])
        msg = [tx(s, -3.35, -2.95, 24, GLD) for s in ["3 jumps over 5 : +1", "2 jumps over 3, 5 : +2", "1 jumps over 4 : +1",
                "1 jumps over 2, 3, 5 : +3", "4 jumps over 5 : +1"]]
        self.nar("When a value from the right half is placed first, it is smaller than everything left in the left half.",
                 empty(LL),
                 lambda: cp.show(13), place(LL, 0, a3, 0, 3), plus(13, 1, msg[0]), place(LL, 1, a5, 0, 5),
                 lambda: [empty(L)(), FadeOut(msg[0])],
                 place(L, 0, LR, 0, 2), lambda: [box(LL, 0, GLD), box(LL, 1, GLD), FadeIn(msg[1])])
        self.nar("We add that many at once.",
                 lambda: [cp.show(13), cnt.set(3)],
                 place(L, 1, LL, 0, 3), place(L, 2, LL, 1, 5),
                 lambda: [empty(R)(), FadeOut(msg[1])],
                 place(R, 0, RR, 0, 1), plus(13, 4, msg[2]), place(R, 1, RL, 0, 4))
        cst = cost("time", r"O(n\log n)", GRNc, P2(-0.95, -2.2), 36)
        self.nar("This array has eight inversions, found in order n log n.",
                 lambda: [empty(root)(), FadeOut(msg[2]), *[plain(L, k) for k in range(3)], *[plain(R, k) for k in range(2)]],
                 place(root, 0, R, 0, 1), plus(13, 7, msg[3]),
                 place(root, 1, L, 0, 2), place(root, 2, L, 1, 3),
                 lambda: FadeOut(msg[3]),
                 place(root, 3, R, 1, 4), plus(13, 8, msg[4]),
                 place(root, 4, L, 2, 5),
                 lambda: [FadeOut(msg[4]), FadeIn(cst), cp.show(18), *[box(root, k, GRNc) for k in range(5)]])

    def sc05_reverse(self):
        title = self.title_bar("5. Reverse pairs")
        A = AV([1, 3, 2, 3, 1], cx=-3.3, y=2.35, w=0.7, fs=28)
        eq = mt(r"i<j,\quad a_i > 2\,a_j", -3.3, 0.95, 38, GLD)
        ex = mt(r"3>2\times 1", -3.3, 0.25, 36, REDc)
        self.nar("A reverse pair has an earlier value more than twice a later one.",
                 lambda: [FadeIn(title), FadeIn(A.g)],
                 lambda: FadeIn(eq),
                 lambda: [box(A, 1, REDc), box(A, 4, REDc), FadeIn(ex)])
        L = AV([1, 2, 3], cx=-4.6, y=0.55, w=0.7, fs=28, idx=False)
        R = AV([1, 3], cx=-1.7, y=0.55, w=0.7, fs=28, idx=False)
        ll = tx("left half, sorted", -4.6, 1.2, 22, BLUEc)
        rl = tx("right half, sorted", -1.7, 1.2, 22, PUR)
        cnt = Var("res", 0, P2(-4.2, -1.9), GRNc, 34)
        inner = tx("inside right half: (3, 1), so res = 1", -3.3, -2.6, 22, GLD)
        cp = CP(CODE_REV, 0.4, 2.1, fs=22, lh=0.46, w=6.2)
        self.nar("Again we use merge sort.",
                 lambda: [FadeOut(eq), FadeOut(ex), plain(A, 1), plain(A, 4), FadeIn(L.g), FadeIn(R.g), FadeIn(ll), FadeIn(rl)],
                 lambda: [FadeIn(cnt.t), cnt.set(1), FadeIn(inner)])
        pi = Ptr(L, "i", 0, GLD)
        pj = Ptr(R, "j", 0, GRNc)
        for p in (pi, pj):
            p.g.shift(UP * 0.65)

        def mv(p, k, dx=0.0):
            return p.g.animate.move_to(p.target(k) + UP * 0.65 + RIGHT * dx)
        msg = [mt(s, -3.3, -2.6, 34, GLD) for s in [r"1>2\times 1\,?\ \text{no, add 0}", r"2>2\times 1\,?\ \text{no, add 0}",
                r"3>2\times 1\,?\ \text{yes, j moves}", r"3>2\times 3\,?\ \text{no, add 1}"]]
        self.nar("Before merging, a second pointer counts, for each left value, the right values it beats.",
                 lambda: [FadeOut(inner), FadeIn(cp.g), FadeIn(pi.g), FadeIn(pj.g), cp.show(1)],
                 lambda: [cp.show(2), box(L, 0, GLD), box(R, 0, GLD), FadeIn(msg[0])],
                 lambda: [cp.show(2), plain(L, 0), box(L, 1, GLD), mv(pi, 1), FadeOut(msg[0]), FadeIn(msg[1])],
                 lambda: [cp.show(2), plain(L, 1), box(L, 2, GLD), mv(pi, 2), FadeOut(msg[1]), FadeIn(msg[2])],
                 lambda: [cp.show(3), plain(R, 0), box(R, 1, GLD), mv(pj, 1), FadeOut(msg[2]), FadeIn(msg[3])],
                 lambda: [cp.show(4), cnt.set(2)])
        M_ = AV([""] * 5, cx=-3.3, y=-0.75, w=0.7, fs=28, idx=False)
        src = [(L, 0), (R, 0), (L, 1), (L, 2), (R, 1)]

        def place(k):
            def f():
                S, i = src[k]
                t = S.t[i].copy()
                M_.t[k] = t
                return t.animate.move_to(M_.c[k])
            return f
        self.nar("Then we merge as usual.",
                 lambda: [cp.show(6), FadeOut(pi.g), FadeOut(pj.g), FadeOut(msg[3]), plain(L, 2), plain(R, 1), FadeIn(M_.g)],
                 place(0), place(1), place(2), place(3), place(4))
        ans = bdg("2 reverse pairs", -3.3, -2.8, GRNc, 28)
        self.nar("There are two such pairs.", lambda: [cp.off(), FadeIn(ans)])

    def sc06_product(self):
        title = self.title_bar("6. Maximum product subarray")
        a = [2, 3, -2, 4, -1]
        pre = [2, 6, -12, -48, 48]
        suf = [-1, -4, 8, 24, 48]
        A = AV(a, cx=-3.0, y=2.1, w=0.9, fs=30, idx=False)
        sg = mt(r"2\cdot 3=6,\qquad 6\cdot(-2)=-12", -3.0, 0.9, 36, REDc)
        self.nar("The largest product of a contiguous block is harder, because negatives flip signs.",
                 lambda: [FadeIn(title), FadeIn(A.g)],
                 lambda: [box(A, 2, REDc), box(A, 4, REDc), FadeIn(sg)])
        z = VGroup(cells([2, 0, 5], -3.0, -0.4, 0.8, GREY_B, {1: REDc}, 28),
                   tx("after a 0, restart from 1", -3.0, -1.25, 24, GLD))
        self.nar("A zero resets the product.", lambda: FadeIn(z))
        cp = CP(CODE_PROD, 0.4, 2.2, fs=22, lh=0.46, w=6.2)
        P = AV([""] * 5, cx=-3.0, y=0.65, w=0.9, fs=28, idx=False)
        S = AV([""] * 5, cx=-3.0, y=-0.55, w=0.9, fs=28, idx=False)
        pl = tx("left", -5.95, 0.65, 24, BLUEc)
        sl = tx("right", -5.95, -0.55, 24, PUR)
        best = Var("best", "-", P2(-3.9, -1.9), GRNc, 34)

        def step(i):
            def f():
                out = [cp.show(5), box(A, i, BLUEc), box(A, 4 - i, PUR) if 4 - i != i else box(A, i, GLD)]
                if i == 1:
                    out += [plain(A, 0), plain(A, 4)]
                if i == 3:
                    out += [plain(A, 2)]
                out += [P.setv(i, pre[i]), S.setv(4 - i, suf[i]), best.set(max(pre[:i + 1] + suf[:i + 1]))]
                return out
            return f
        self.nar("We multiply from the left and from the right at the same time.",
                 lambda: [FadeOut(sg), FadeOut(z), plain(A, 2), plain(A, 4), FadeIn(cp.g), FadeIn(P.g), FadeIn(S.g), FadeIn(pl), FadeIn(sl), FadeIn(best.t)],
                 step(0), step(1), step(2), step(3), step(4))
        self.nar("The best prefix or suffix product is the answer.", lambda: [cp.show(7), *[plain(A, k) for k in range(5)]])
        self.nar("Here it is forty eight.", lambda: [box(P, 4, GRNc), box(S, 0, GRNc), best.set(48)])

    def sc90_recap(self):
        h = tx("Recap", 0, 3.1, 34, GLD)
        iv = VGroup(Line(P2(0, 0), P2(1.4, 0), color=BLUEc, stroke_width=10),
                    Line(P2(0.8, -0.3), P2(2.4, -0.3), color=BLUEc, stroke_width=10),
                    Line(P2(0, -0.65), P2(2.4, -0.65), color=GRNc, stroke_width=10))
        rows = [
            recap_row(iv, "Intervals: sort by start, then merge", 2.0),
            recap_row(VGroup(cells([1, 3, 5], 0, 0, 0.6), cells([0, 2, 6], 2.0, 0, 0.6, PUR)), "Gap method: merge in place", 0.9),
            recap_row(MathTex(r"R-M,\ \ R^2-M^2", color=GLD), "Two equations: repeat and missing", -0.2),
            recap_row(cells([2, 3, 5, 1, 4], 0, 0, 0.6, GREY_B, {3: REDc}), "Merge sort counts inversions, reverse pairs", -1.3),
            recap_row(VGroup(cells([2, 3, -2, 4], 0, 0, 0.6), arr(P2(-1.75, 0), P2(-1.3, 0), BLUEc),
                             arr(P2(1.75, 0), P2(1.3, 0), PUR)), "Products: scan from both ends", -2.4),
        ]
        self.nar("To recap. Intervals merge after sorting by start. The gap method merges in place. Two equations find repeat and missing. Merge sort counts inversions and reverse pairs. Products are scanned from both ends.",
                 lambda: FadeIn(h), lambda: FadeIn(rows[0]), lambda: FadeIn(rows[1]), lambda: FadeIn(rows[2]),
                 lambda: FadeIn(rows[3]), lambda: FadeIn(rows[4]))

    def sc99_end(self):
        self.end_card("DSA 4.0", "Binary search: the idea")
