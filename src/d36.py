from dsalib import *
from chelp import *
from dsa_up_l import Talk, eg_row, costs, pnote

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
    "  if (gap <= 1) break;",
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


CODE_INVS = [
    "c = solve(a, lo, mid);",
    "c += solve(a, mid + 1, hi);",
    "// then merge the halves",
    "if (j > hi || (i <= mid",
    "      && a[i] <= a[j]))",
    "  t.push_back(a[i++]);",
    "else {",
    "  c += mid - i + 1;",
    "  t.push_back(a[j++]);",
    "}",
    "return c;",
]
CODE_INV_A = [
    "long long solve(vector<int>& a,",
    "        int lo, int hi) {",
    "  if (lo >= hi) return 0;",
    "  int mid = (lo + hi) / 2;",
    "  long long c =",
    "      solve(a, lo, mid);",
    "  c += solve(a, mid + 1, hi);",
    "  vector<int> t;",
    "  int i = lo, j = mid + 1;",
]
CODE_INV_B = [
    "  while (i <= mid || j <= hi) {",
    "    if (j > hi || (i <= mid",
    "          && a[i] <= a[j]))",
    "      t.push_back(a[i++]);",
    "    else {",
    "      c += mid - i + 1;",
    "      t.push_back(a[j++]);",
    "    }",
    "  }",
    "  copy(t.begin(), t.end(),",
    "       a.begin() + lo);",
    "  return c;",
    "}",
]
CODE_REVF = [
    "long long solve(vector<int>& a,",
    "        int lo, int hi) {",
    "  if (lo >= hi) return 0;",
    "  int mid = (lo + hi) / 2;",
    "  long long res = solve(a, lo, mid)",
    "      + solve(a, mid + 1, hi);",
    "  // pointer loop, then merge",
    "  return res;",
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
        if gap <= 1:
            break
        gap = (gap + 1) // 2
    return out, v


class D36(Talk):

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
        title = self.title_bar("Merge intervals")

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
        title = self.title_bar("Merge in place")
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
        self.nar("A simple method keeps swapping the largest of the first with a smaller value of the second, then sorts both.",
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
        title = self.title_bar("Repeat and missing")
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
        title = self.title_bar("Count inversions")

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
        cp = CP(CODE_INVS, 0.4, 2.4, fs=26, lh=0.46, w=6.5)
        links = [link(root, L), link(root, R), link(L, LL), link(L, LR), link(R, RL), link(R, RR), link(LL, a5), link(LL, a3)]
        cnt = Var("count", 0, P2(-4.4, -2.2), GRNc, 34)
        self.nar("Merge sort counts them while merging.",
                 lambda: [FadeOut(br), FadeOut(arc), FadeOut(ex), plain(root, 0), plain(root, 1), FadeIn(cp.g), cp.show(0)],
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
                 lambda: cp.show(7), place(LL, 0, a3, 0, 3), plus(7, 1, msg[0]), place(LL, 1, a5, 0, 5),
                 lambda: [empty(L)(), FadeOut(msg[0])],
                 place(L, 0, LR, 0, 2), lambda: [box(LL, 0, GLD), box(LL, 1, GLD), FadeIn(msg[1])])
        self.nar("We add that many at once.",
                 lambda: [cp.show(7), cnt.set(3)],
                 place(L, 1, LL, 0, 3), place(L, 2, LL, 1, 5),
                 lambda: [empty(R)(), FadeOut(msg[1])],
                 place(R, 0, RR, 0, 1), plus(7, 4, msg[2]), place(R, 1, RL, 0, 4))
        cst = cost("time", r"O(n\log n)", GRNc, P2(-3.35, -2.95), 36)
        self.nar("This array has eight inversions, found in order n log n.",
                 lambda: [empty(root)(), FadeOut(msg[2]), *[plain(L, k) for k in range(3)], *[plain(R, k) for k in range(2)]],
                 place(root, 0, R, 0, 1), plus(7, 7, msg[3]),
                 place(root, 1, L, 0, 2), place(root, 2, L, 1, 3),
                 lambda: FadeOut(msg[3]),
                 place(root, 3, R, 1, 4), plus(7, 8, msg[4]),
                 place(root, 4, L, 2, 5),
                 lambda: [FadeOut(msg[4]), FadeIn(cst), cp.show(10), *[box(root, k, GRNc) for k in range(5)]])

    def sc05_reverse(self):
        title = self.title_bar("Reverse pairs")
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
        title = self.title_bar("Maximum product subarray")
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

    def sc01b_why(self):
        title = self.title_bar("Why sorting is enough")
        raw = [(8, 10), (1, 3), (15, 18), (2, 6)]
        srt = sorted(raw)

        def chips(v, y, col):
            return VGroup(*[bdg(f"[{a}, {b}]", -4.6 + 2.5 * k, y, col, 28) for k, (a, b) in enumerate(v)])
        a = chips(raw, 2.35, BLUEc)
        pairs = cost("compare every pair, again and again", r"O(n^2)\ \text{per round}", REDc, P2(0, 1.35), 36)
        self.nar("The simple way compares every pair of intervals and joins any two that overlap.",
                 [FadeIn(title), FadeIn(a)])
        self.nar("A joined interval can reach new neighbours, so we must repeat, which is slow.",
                 lambda: FadeIn(pairs))
        b = chips(srt, 0.35, GRNc)
        k = mt(r"\text{next start}\ge\text{every earlier start}", 0, -0.6, 36, GLD)
        self.nar("After sorting by start, no later interval can begin before an earlier one.",
                 lambda: FadeIn(b), lambda: FadeIn(k))
        k2 = mt(r"x_0>\text{end of last block}\ \Rightarrow\ \text{no later one touches it}", 0, -1.45, 34, GRNc, w=12)
        self.nar("So once one starts after the last block ends, that block is finished for good.",
                 lambda: FadeIn(k2))
        self.nar("That is why we only ever compare with the last block.",
                 lambda: [b[0].animate.scale(1.15)])

    def sc01c_edges(self):
        title = self.title_bar("Merge intervals: edge cases")
        r = [eg_row(2.2, "[1,4] [4,5]", "[1,5]", "touching ends merge: <="),
             eg_row(1.3, "[1,10] [2,3]", "[1,10]", "max keeps the longer end"),
             eg_row(0.4, "[5,7]", "[5,7]", "one interval: unchanged"),
             eg_row(-0.5, "[3,4] [1,2]", "[1,2] [3,4]", "gap between: both stay")]
        self.nar("Two intervals that only touch still merge, because the test uses less than or equal.",
                 lambda: [FadeIn(title), FadeIn(r[0])])
        self.nar("What if the next interval sits completely inside the last one?",
                 self.ask("What if it is inside?"))
        self.nar("Taking the larger end keeps the block from shrinking.", lambda: FadeIn(r[1]))
        self.nar("A single interval is returned as it is, and separate ones stay separate.",
                 self.hush(), lambda: [FadeIn(r[2]), FadeIn(r[3])])
        c = costs(r"O(n\log n)", r"O(n)\ \text{output}", -1.8)
        self.nar("Sorting costs order n log n, the single pass costs order n, and the result needs order n space.",
                 lambda: FadeIn(c))

    def sc02b_why(self):
        title = self.title_bar("Why the gap method works")
        a = AV([1, 3, 5, 7, 0, 2, 6, 8, 9], cx=0, y=2.1, w=0.8, fs=28, idx=False)
        self.nar("Why should swapping far apart elements end in a sorted result?",
                 [FadeIn(title), FadeIn(a.g)], self.ask("Why does this work?"))
        t1 = pnote("a pass with a large gap moves a value a long way in one swap", 0.8, GLD)
        t2 = pnote("each smaller gap repairs what is left over", 0.1, GLD)
        t3 = pnote("gap 1 fixes neighbours", -0.6, GRNc)
        self.nar("A large gap moves a badly placed value a long way in a single swap.",
                 self.hush(), lambda: [FadeIn(t1), box(a, 0, GLD), box(a, 5, GLD)])
        self.nar("Halving the gap then repairs the smaller errors that remain.",
                 lambda: [FadeIn(t2), plain(a, 0), plain(a, 5), box(a, 1, GLD), box(a, 4, GLD)])
        self.nar("By the last pass each value is almost home, and neighbour swaps finish the job.",
                 lambda: [FadeIn(t3), plain(a, 1), plain(a, 4), box(a, 2, GRNc), box(a, 3, GRNc)])
        t4 = pnote("intuition, not a full proof", -1.5, GREY_B, fs=24)
        self.nar("This is the intuition, not a full proof of the method.", lambda: FadeIn(t4))
        n = pnote("never stop before the gap 1 pass", -2.3, REDc)
        self.nar("What must never happen is skipping the pass with gap one.", lambda: FadeIn(n))

    def sc02c_edges(self):
        title = self.title_bar("Merge in place: edges and cost")
        r = [eg_row(2.2, "a=[]  b=[1,2]", "unchanged", "one side empty: still fine"),
             eg_row(1.3, "a=[2]  b=[1]", "[1] [2]", "total 2: one pass at gap 1"),
             eg_row(0.4, "a=[1,2] b=[3]", "unchanged", "already in order: no swaps"),
             eg_row(-0.5, "a=[]  b=[]", "unchanged", "gap 0: the <= 1 test stops")]
        self.nar("If one array is empty, the passes simply sort what is already sorted.",
                 lambda: [FadeIn(title), FadeIn(r[0])])
        self.nar("With two elements a single pass does the work, and sorted input causes no swaps.",
                 lambda: FadeIn(r[1]), lambda: FadeIn(r[2]))
        self.nar("What breaks if the loop only stops when the gap equals one?",
                 self.ask("What breaks here?", "doubtful"))
        self.nar("With two empty arrays the gap is zero forever, so we stop when the gap is at most one.",
                 lambda: FadeIn(r[3]))
        c = costs(r"O((n+m)\log(n+m))", r"O(1)", -1.8)
        self.nar("There are about log of n plus m passes, each linear, and no extra array at all.",
                 self.hush(), lambda: FadeIn(c))

    def sc03b_why(self):
        title = self.title_bar("Repeat and missing: why two equations")
        r = [eg_row(2.25, "count each value", "O(n^2)", "scan the array once per value", REDc),
             eg_row(1.45, "count array", "O(n)", "fast, but extra memory", GLD),
             eg_row(0.65, "two sums", "O(n)", "fast, and no extra memory")]
        self.nar("Counting each value by scanning the array again is far too slow.",
                 lambda: [FadeIn(title), FadeIn(r[0])])
        self.nar("A count array is fast but costs memory, and the sums avoid that.",
                 lambda: FadeIn(r[1]), lambda: FadeIn(r[2]))
        e1 = mt(r"R-M=d\qquad R^2-M^2=(R-M)(R+M)=e", 0, -0.35, 36, GLD)
        e2 = mt(r"R+M=e/d,\qquad d\neq 0\ \text{since}\ R\neq M", 0, -1.25, 36, GRNc)
        self.nar("Every value except the repeat and the missing one cancels in both differences.",
                 lambda: FadeIn(e1))
        self.nar("The first difference is never zero, so the division is always safe.", lambda: FadeIn(e2))
        n = pnote("n = 100000: sum of squares is about 3 x 10^14, so use long long", -2.2, REDc)
        c = costs(r"O(n)", r"O(1)", -3.0)
        self.nar("For a hundred thousand values the squares overflow an int, so we use long long.",
                 lambda: FadeIn(n))
        self.nar("The time is linear and the extra memory is constant.", lambda: FadeIn(c))

    def sc04b_trace(self):
        title = self.title_bar("Count inversions: the code")
        cp = CP(CODE_INV_A, 0.2, 2.5, fs=26, lh=0.5, w=6.8)
        A = AV([2, 3, 5, 1, 4], cx=-3.5, y=1.75, w=0.85, fs=30)
        st = tx("last call: lo = 0, hi = 4, mid = 2", -3.5, 2.75, 26, GLD)
        cnt = Var("c", 0, P2(-4.3, -2.3), GRNc, 36)
        self.nar("Here is the whole function, followed on the last call of our example.",
                 [FadeIn(title), FadeIn(cp.g), FadeIn(A.g), FadeIn(st)])
        self.nar("A part with one element has no pairs, so it returns zero.", lambda: cp.show(2))
        self.nar("The middle is index two.",
                 lambda: [cp.show(3), *[box(A, k, BLUEc, op=0.35) for k in range(3)], box(A, 3, PUR, op=0.35), box(A, 4, PUR, op=0.35)])
        self.nar("The left half returns three inversions and leaves itself sorted.",
                 lambda: [cp.show(5), cnt.set(3), FadeIn(cnt.t)])
        self.nar("The right half adds one more, so the count is four.", lambda: [cp.show(6), cnt.set(4)])
        t = AV([""] * 5, cx=-3.5, y=-1.25, w=0.85, fs=30, idx=False)
        tl = tx("t", -6.2, -1.25, 30, GREY_B)
        pi = Ptr(A, "i", 0, GLD)
        pj = Ptr(A, "j", 3, GRNc)
        self.nar("Now t is empty, i starts at the left half, and j starts at the right half.",
                 lambda: [cp.show(7), FadeIn(t.g), FadeIn(tl)],
                 lambda: [cp.show(8), FadeIn(pi.g), FadeIn(pj.g)])
        cp2 = CP(CODE_INV_B, 0.2, 2.7, fs=26, lh=0.46, w=6.8)
        self.nar("The merge loop runs while either half still has values.",
                 lambda: [FadeOut(cp.g), FadeIn(cp2.g)], lambda: cp2.show(0))

        def put(k, src, line, i=None, j=None, c=None):
            def f():
                v = A.t[src].copy()
                t.t[k] = v
                out = [cp2.show(line), v.animate.move_to(t.c[k])]
                if i is not None:
                    out.append(pi.to(i))
                if j is not None:
                    out.append(pj.to(j))
                if c is not None:
                    out.append(cnt.set(c))
                return out
            return f
        self.nar("Is two at most one? No, so we take the else branch.",
                 lambda: cp2.show(2), lambda: cp2.show(4))
        self.nar("Three left values, from i to mid, are all bigger than one, so c becomes seven.",
                 lambda: [cp2.show(5), cnt.set(7), *[box(A, k, REDc) for k in range(3)]],
                 put(0, 3, 6, j=4))
        self.nar("Two is at most four, so two is copied and i moves.",
                 lambda: [cp2.show(2), *[box(A, k, BLUEc, op=0.35) for k in range(3)]],
                 put(1, 0, 3, i=1))
        self.nar("Three goes the same way.", lambda: cp2.show(2), put(2, 1, 3, i=2))
        self.nar("Five is bigger than four, so one more inversion: c becomes eight, and j leaves the array.",
                 lambda: cp2.show(2), lambda: [cp2.show(5), cnt.set(8), box(A, 2, REDc)],
                 lambda: put(3, 4, 6)() + [FadeOut(pj.g)])
        self.nar("The right half is used up, so five is copied.",
                 lambda: cp2.show(1), lambda: put(4, 2, 3)() + [FadeOut(pi.g)])
        self.nar("The merged values are copied back, and the function returns eight.",
                 lambda: [cp2.show(9), *[A.setv(k, v) for k, v in enumerate([1, 2, 3, 4, 5])],
                          *[plain(A, k) for k in range(5)]],
                 lambda: cp2.show(11))

    def sc04c_why(self):
        title = self.title_bar("Count inversions: why it is right")
        L = cells([2, 3, 5], -2.2, 1.9, 0.9, BLUEc, None, 32)
        R = cells([1, 4], 2.2, 1.9, 0.9, PUR, None, 32)
        t = [pnote("every pair: both left, both right, or one on each side", 0.7, GLD),
             pnote("the first two kinds are counted by the recursive calls", 0.0),
             pnote("the third kind is counted during the merge", -0.7, GRNc)]
        self.nar("Every pair is inside the left half, inside the right half, or split across them.",
                 [FadeIn(title), FadeIn(L), FadeIn(R)], lambda: FadeIn(t[0]))
        self.nar("The recursive calls count the first two kinds, and the merge counts the split ones.",
                 lambda: FadeIn(t[1]), lambda: FadeIn(t[2]))
        k = mt(r"a_j<a_i\ \Rightarrow\ a_j<a_i,a_{i+1},\dots,a_{mid}", 0, -1.55, 36, GRNc)
        self.nar("Sorting the halves does not change which side a value came from, so split pairs survive.",
                 lambda: [L[0].animate.shift(UP * 0.15), R[0].animate.shift(UP * 0.15)])
        self.nar("Because the left half is sorted, one comparison settles all remaining left values.",
                 lambda: FadeIn(k))
        self.nar("What about two equal values?", self.ask("What about equal ones?"))
        self.nar("Equal values are not an inversion, so the test takes the left one first.",
                 lambda: FadeIn(pnote("ties take the left value: no count", -2.4, REDc)))
        self.nar("That is the whole argument.", self.hush())

    def sc04d_edges(self):
        title = self.title_bar("Count inversions: edges and cost")
        r = [eg_row(2.3, "[7]", "0", "one value, no pairs"),
             eg_row(1.5, "[1,2,3,4]", "0", "already sorted"),
             eg_row(0.7, "[4,3,2,1]", "6", "reversed: every pair, n(n-1)/2"),
             eg_row(-0.1, "[2,2,2]", "0", "equal values do not count")]
        self.nar("One value, or a sorted array, has no inversions.", lambda: [FadeIn(title), FadeIn(r[0]), FadeIn(r[1])])
        self.nar("A reversed array has every pair, and equal values give none.",
                 lambda: FadeIn(r[2]), lambda: FadeIn(r[3]))
        o = pnote("n = 100000 reversed: about 5 x 10^9 pairs, more than an int holds", -1.0, REDc)
        self.nar("A hundred thousand reversed values give about five billion pairs, so the count is long long.",
                 lambda: FadeIn(o))
        e = mt(r"T(n)=2\,T(n/2)+O(n)=O(n\log n)", 0, -1.9, 38, GLD)
        c = costs(r"O(n\log n)", r"O(n)", -2.9)
        self.nar("There are about log n levels, and each level merges n values in total.", lambda: FadeIn(e))
        self.nar("So the time is order n log n, with order n extra memory.", lambda: FadeIn(c))

    def sc05b_why(self):
        title = self.title_bar("Reverse pairs: code and reasons")
        br = VGroup(bdg("simple: test every pair", -3.5, 2.4, REDc), cost("time", r"O(n^2)", REDc, P2(-3.5, 1.6), 38))
        cp = CP(CODE_REVF, 0.3, 2.5, fs=26, lh=0.48, w=6.7)
        self.nar("Testing every pair costs order n squared, too slow for large arrays.",
                 [FadeIn(title), FadeIn(br)])
        self.nar("The full function splits like before, adds both halves, then counts the split pairs.",
                 lambda: FadeIn(cp.g), lambda: cp.show(4), lambda: cp.show(6))
        self.nar("Why not count while merging, as for inversions?", self.ask("Why not while merging?"))
        a = mt(r"\text{merge compares }a_i\text{ with }a_j", -3.5, 0.45, 32, GREY_B, w=6)
        b = mt(r"\text{we need }a_i\text{ against }2a_j", -3.5, -0.3, 32, GLD, w=6)
        self.nar("The merge order compares the values themselves, but this test needs twice the right value.",
                 lambda: FadeIn(a), lambda: FadeIn(b))
        m = mt(r"a_i\le a_{i+1}\ \Rightarrow\ j\text{ never moves back}", -3.5, -1.3, 34, GRNc, w=6)
        self.nar("So a separate pointer does it, and it never moves back because the left values only grow.",
                 self.hush(), lambda: FadeIn(m))
        c = costs(r"O(n\log n)", r"O(n)", -2.9)
        self.nar("Each level is still linear, so the total is order n log n, with order n extra memory.",
                 lambda: FadeIn(c))

    def sc05c_edges(self):
        title = self.title_bar("Reverse pairs: edge cases")
        r = [eg_row(2.2, "[5]", "0", "no pairs"),
             eg_row(1.3, "[-5,-5]", "1", "-5 > -10 is true"),
             eg_row(0.4, "[2,1]", "0", "2 > 2 is false: strict test"),
             eg_row(-0.5, "2 * 2000000000", "overflow", "write 2LL * a[j]", REDc)]
        self.nar("A single value has no pairs.", lambda: [FadeIn(title), FadeIn(r[0])])
        self.nar("With negatives, two equal values can count, since minus five is larger than minus ten.",
                 lambda: FadeIn(r[1]))
        self.nar("The test is strictly greater, so two and one do not count.", lambda: FadeIn(r[2]))
        self.nar("Doubling a large int overflows, so we multiply by a long long.", lambda: FadeIn(r[3]))

    def sc06b_why(self):
        title = self.title_bar("Product: why one end is enough")
        br = VGroup(bdg("simple: every block", -3.3, 2.5, REDc), cost("time", r"O(n^2)", REDc, P2(1.2, 2.5), 38))
        self.nar("Trying every block takes order n squared.", [FadeIn(title), FadeIn(br)])
        v = [2, -3, 4, -5, 6, -1, 2]
        A = AV(v, cx=0, y=1.25, w=0.95, fs=30, idx=False)
        self.nar("Why should the best block always touch one end?", lambda: FadeIn(A.g), self.ask("Why an end?"))
        t1 = pnote("no zeros, even number of negatives: take everything", 0.2, GRNc)
        self.nar("Without zeros, an even number of negatives makes the whole product positive and largest.",
                 self.hush(), lambda: FadeIn(t1))
        t2 = pnote("odd number: drop one end up to a negative", -0.5, GLD)
        self.nar("With an odd number, one negative must go, together with one side of it.",
                 lambda: [FadeIn(t2), *[box(A, k, REDc) for k in (1, 3, 5)]])
        p = mt(r"\text{drop the last}:\ 2\cdot(-3)\cdot 4\cdot(-5)\cdot 6=720", 0, -1.35, 34, GRNc)
        q = mt(r"\text{drop the first}:\ 4\cdot(-5)\cdot 6\cdot(-1)\cdot 2=240", 0, -2.05, 34, BLUEc)
        self.nar("Cutting at the last negative leaves a prefix, here worth seven hundred and twenty.",
                 lambda: [FadeIn(p), *[box(A, k, GRNc) for k in range(5)]])
        self.nar("Cutting at the first negative leaves a suffix, here only two hundred and forty.",
                 lambda: FadeIn(q))
        t3 = pnote("a zero splits the array, so restart the product", -2.85, GREY_B)
        self.nar("Zeros split the array into such pieces, which is why we restart after them.",
                 lambda: FadeIn(t3))

    def sc06c_edges(self):
        title = self.title_bar("Product: edges and cost")
        r = [eg_row(2.2, "[-2]", "-2", "one negative value is the answer"),
             eg_row(1.3, "[-2,0,-1]", "0", "zero beats any negative"),
             eg_row(0.4, "[-1,-2,-3]", "6", "drop one end"),
             eg_row(-0.5, "[0,0]", "0", "restarts do no harm")]
        self.nar("A single negative value is returned as it is.", lambda: [FadeIn(title), FadeIn(r[0])])
        self.nar("With zeros around negatives, zero is the best.", lambda: FadeIn(r[1]))
        self.nar("Three negatives give six, and an all zero array gives zero.",
                 lambda: FadeIn(r[2]), lambda: FadeIn(r[3]))
        o = pnote("long long is enough only if every prefix product fits", -1.5, REDc)
        self.nar("Long long only works if every prefix product fits, which problem limits must promise.",
                 lambda: FadeIn(o))
        c = costs(r"O(n)", r"O(1)", -2.8)
        self.nar("One pass does both directions, with constant extra memory.", lambda: FadeIn(c))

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
