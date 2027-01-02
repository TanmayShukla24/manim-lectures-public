from dsalib import *
from a3h import *
from dsa_up_l import Talk


class Pages:
    """a long listing shown one part at a time, in larger type; same calls as CP"""

    def __init__(s, lines, cuts, x, y, fs=23, lh=0.44, w=6.5):
        s.parts = [(a, b, CP(lines[a:b], x, y, fs=fs, lh=lh, w=w)) for a, b in cuts]
        s.cur = s.parts[0]
        s.g = s.cur[2].g

    def show(s, k):
        a, b, c = s.cur
        if a <= k < b:
            return c.show(k - a)
        old = c
        s.cur = next(pt for pt in s.parts if pt[0] <= k < pt[1])
        a, b, c = s.cur
        c.jump(k - a)
        s.g = c.g
        return AnimationGroup(FadeOut(old.g), FadeIn(c.g))

    def off(s):
        return s.cur[2].off()


class D34(DS):
    _om = None
    ask = Talk.ask
    hush = Talk.hush

    def sc00_title(self):
        self.title_card("DSA 3.4", "Arrays: medium problems II")

    def sc00b_recap(self):
        h = self.title_bar("Where we are")
        A = AV([2, 6, 5, 8], cx=-4.3, y=1.0, w=0.8, fs=30, idx=False)
        m = badge("map: two sum", PUR, 26).move_to(P2(-4.3, -0.1))
        B = AV([7, 7, 5, 7], cx=0.0, y=1.0, w=0.8, fs=30, idx=False)
        mv = badge("Moore: majority", GRNc, 26).move_to(P2(0.0, -0.1))
        C = AV([4, -1, 2, 1], cx=4.3, y=1.0, w=0.8, fs=30, idx=False)
        kd = badge("Kadane: best block", GLD, 26).move_to(P2(4.3, -0.1))
        tiles = VGroup(*[badge(s, BLUEc, 28).move_to(P2(x, -2.2)) for s, x in [("permutations", -4.0), ("sequences", 0.0), ("matrices", 4.0)]])
        self.nar("Last time a map solved two sum, Moore's voting found a majority and Kadane found the best block. Today we finish the medium set with permutations, sequences and matrices.",
                 Q([FadeIn(h), FadeIn(A.g), FadeIn(m), A.fill(1, GRNc), A.fill(3, GRNc)], [FadeIn(B.g), FadeIn(mv)] + fills(B, [0, 1, 3], GRNc),
                   [FadeIn(C.g), FadeIn(kd), Create(frame(C, 0, 3, GLD))]),
                 LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in tiles], lag_ratio=0.35))

    def sc01_permutation(self):
        h = self.title_bar("Next permutation")
        vals = [2, 1, 5, 4, 3, 0, 0]
        n = len(vals)
        xs = [-5.75 + 0.85 * k for k in range(n)]
        base = -0.7

        def bar(v, k):
            ht = (v + 0.5) * 0.34
            r = Rectangle(width=0.66, height=ht, color=BLUEc, stroke_width=3).set_fill(BLUEc, 0.3).move_to(P2(xs[k], base + ht / 2))
            return VGroup(r, txt(str(v), xs[k], base - 0.32, WHITE, 30))

        G = [bar(v, k) for k, v in enumerate(vals)]
        br = tag("brute force", "list every arrangement", REDc)
        bc = cost("time", r"O(n!)", REDc, P2(-3.2, -2.9))
        g = tag("best", "pivot, swap, reverse", GRNc)
        code = CP(["int i = n - 2;",
                   "while (i >= 0 && a[i] >= a[i + 1]) i--;",
                   "if (i >= 0) {",
                   "    int j = n - 1;",
                   "    while (a[j] <= a[i]) j--;",
                   "    swap(a[i], a[j]);",
                   "}",
                   "reverse(a.begin() + i + 1, a.end());"], 0.55, 1.7, lh=0.47)
        P = arr(P2(0, 0.55), P2(0, 0), GLD, 6)
        pl = txt("i", 0, 0.75, GLD, 26)
        P = VGroup(P, pl).move_to(P2(xs[5], 1.75))
        Jm = VGroup(arr(P2(0, 0.55), P2(0, 0), PUR, 6), txt("j", 0, 0.75, PUR, 26)).move_to(P2(xs[6], 1.75))
        msg = txt("pivot: 1 is smaller than its neighbour 5", -3.2, -1.7, GLD, 26)
        dec = txt("5, 4, 3, 0, 0 never goes up", -3.2, -1.7, REDc, 26)
        res = txt("next: 2 3 0 0 1 4 5", -3.2, -2.3, GRNc, 34)
        slope = Line(P2(xs[2], base + 5.5 * 0.34 + 0.15), P2(xs[6], base + 0.5 * 0.34 + 0.15), color=REDc, stroke_width=5)
        a, i = list(vals), n - 2
        path = [i]
        while i >= 0 and a[i] >= a[i + 1]:
            i -= 1
            path.append(i)
        j = n - 1
        jp = [j]
        while a[j] <= a[i]:
            j -= 1
            jp.append(j)
        a[i], a[j] = a[j], a[i]
        a[i + 1:] = a[i + 1:][::-1]
        assert (i, j) == (1, 4) and a == [2, 3, 0, 0, 1, 4, 5]

        def paint(k, col):
            return G[k][0].animate.set_color(col).set_fill(col, 0.45)

        def swap(p, q):
            def go():
                out = [G[p].animate(path_arc=PI * 0.45).shift(RIGHT * (xs[q] - xs[p])), G[q].animate(path_arc=PI * 0.45).shift(RIGHT * (xs[p] - xs[q]))]
                G[p], G[q] = G[q], G[p]
                return out
            return go

        def look(k):
            return lambda: [code.show(1), P.animate.set_x(xs[k])]

        def lookj(k):
            return lambda: [code.show(4), Jm.animate.set_x(xs[k])]

        self.nar("We want the next arrangement in dictionary order. Generating all of them costs order n factorial. Look from the right for the first element smaller than its neighbour. Here that is the one.",
                 [FadeIn(h), *[FadeIn(x) for x in G]],
                 [FadeIn(br), FadeIn(bc)],
                 Q(lambda: [FadeOut(br), FadeOut(bc), FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(P)], *[look(k) for k in path[1:]]),
                 [paint(1, GLD), FadeIn(msg)])
        self.nar("Everything after it is decreasing, so it cannot be made larger. Swap the one with the smallest larger element to its right, which is three.",
                 lambda: [FadeOut(msg), FadeIn(dec), Create(slope)] + [paint(k, REDc) for k in range(2, 7)],
                 Q(lambda: [FadeOut(dec), FadeOut(slope), FadeIn(Jm), code.show(3)], *[lookj(k) for k in jp[1:]],
                   lambda: [paint(4, GRNc), code.show(5)], swap(1, 4)))
        still = txt("tail 5, 4, 1, 0, 0 still never goes up", -3.2, -1.7, REDc, 24)
        self.nar("After this swap the tail still never goes up. Reverse it to make it as small as possible. The result is two, three, zero, zero, one, four, five.",
                 [FadeIn(still)],
                 Q(lambda: [FadeOut(still), FadeOut(P), FadeOut(Jm), code.show(7)], swap(2, 6), swap(3, 5)),
                 lambda: [paint(k, GRNc) for k in range(7)] + [FadeIn(res)])
        self.nar("What if the whole array never goes up, like three, two, one?", self.ask("What about 3, 2, 1?", "surprised"))
        self.nar("Then no pivot exists, so we skip the swap, and reversing gives the smallest arrangement.", lambda: code.show(2))

    def sc02_leaders(self):
        h = self.title_bar("Leaders")
        vals = [10, 22, 12, 3, 0, 6]
        A = AV(vals, cx=-3.2, y=0.8, w=0.95, fs=32)
        br = tag("brute force", "scan right for each", REDc)
        scan = frame(A, 1, 5, REDc)
        bc = cost("time", r"O(n^2)", REDc, P2(-3.2, -2.9))
        g = tag("best", "walk from the right", GRNc)
        code = CP(["vector<int> res;",
                   "int mx = INT_MIN;",
                   "for (int i = n - 1; i >= 0; i--) {",
                   "    if (a[i] > mx) {",
                   "        res.push_back(a[i]);",
                   "        mx = a[i];",
                   "    }",
                   "}",
                   "reverse(res.begin(), res.end());"], 0.55, 1.9, lh=0.45)
        P = Ptr(A, "i", 5, GLD)
        mx = Var("max so far", "none", P2(-4.7, -1.75), GLD, 32)
        out = txt("leaders: 22  12  6", -3.2, -2.45, GRNc, 34)
        c = cost("time", r"O(n)", GRNc, P2(-3.2, -3.1))
        m, st = -10 ** 9, []
        for i in range(5, -1, -1):
            lead = vals[i] > m
            m = max(m, vals[i])
            st.append((i, lead, m))
        assert [vals[i] for i, l, _ in st if l][::-1] == [22, 12, 6]

        def step(i, lead, m_):
            def a_():
                return [P.to(i), code.show(3), A.fill(i, GRNc if lead else GREY_D, 0.55)]
            if not lead:
                return [a_]
            return [a_, lambda: [code.show(5), mx.set(m_)]]

        self.nar("A leader is larger than everything to its right. Scanning right for each element costs order n squared. Instead, walk from the right and keep the maximum so far. An element that beats it is a leader. The leaders are twenty two, twelve and six.",
                 [FadeIn(h), FadeIn(A.g)],
                 Q([FadeIn(br), FadeIn(bc), Create(scan)], lambda: Transform(scan, frame(A, 2, 5, REDc)), lambda: Transform(scan, frame(A, 3, 5, REDc))),
                 Q(lambda: [FadeOut(br), FadeOut(bc), FadeOut(scan), FadeIn(g), FadeIn(code.g), code.show(1), FadeIn(mx.t), FadeIn(P.g)],
                   *[s for e in st[:3] for s in step(*e)]),
                 Q(*[s for e in st[3:] for s in step(*e)]),
                 lambda: [code.show(8), FadeOut(P.g), FadeIn(out), FadeIn(c)])
        self.nar("Is the last element always a leader?", self.ask("Is the last one always in?", x=6.35, side=-1))
        self.nar("Yes, because nothing stands to its right, so nothing can beat it.", lambda: A.fill(5, GRNc, 0.8))

    def sc03_sequence(self):
        h = self.title_bar("Longest consecutive sequence")
        vals = [102, 4, 100, 1, 101, 3, 2, 1]
        A = AV(vals, cx=-3.25, y=1.4, w=0.76, fs=24, idx=False)
        br = tag("better", "sort, then count", GLD, -3.2, 2.55)
        bc = cost("sorting", r"O(n \log n)", GLD, P2(-3.2, -2.9))
        order = sorted(range(8), key=lambda k: (vals[k], k))
        g = tag("best", "a set, start only at beginnings", GRNc, -3.2, 2.55)
        code = CP(["unordered_set<int> s(a.begin(),",
                   "                     a.end());",
                   "int best = 0;",
                   "for (int x : s) {",
                   "    if (s.count(x - 1)) continue;",
                   "    int len = 1;",
                   "    while (s.count(x + len)) len++;",
                   "    best = max(best, len);",
                   "}",
                   "return best;"], 0.55, 1.8, lh=0.45)
        px = {1: -5.9, 2: -5.1, 3: -4.3, 4: -3.5, 100: -2.2, 101: -1.4, 102: -0.6}
        ln = VGroup(Line(P2(-6.3, -0.6), P2(-3.1, -0.6), color=GREY_D, stroke_width=2).set_z_index(-1), Line(P2(-2.6, -0.6), P2(-0.2, -0.6), color=GREY_D, stroke_width=2).set_z_index(-1),
                    txt("...", -2.85, -0.6, GREY_B, 28))
        D = {v: VGroup(Circle(radius=0.32, color=PUR, stroke_width=3).set_fill(BG, 1).move_to(P2(x, -0.6)), txt(str(v), x, -0.6, WHITE, 22).set_z_index(2)) for v, x in px.items()}
        sl = txt("the set, drawn on a number line", -3.2, 0.2, PUR, 24)
        no1 = txt("0 is missing: 1 is a start", -4.4, -1.4, GLD, 22)
        no2 = txt("99 is missing", -1.4, -1.4, GLD, 22)
        ln1 = Var("len", 1, P2(-4.7, -2.2), GLD, 32)
        bv = Var("best", 0, P2(-2.5, -2.2), GRNc, 32)
        c = cost("time", r"O(n)\ \text{average}", GRNc, P2(-3.2, -3.0))
        s = set(vals)
        assert max(next(k for k in range(1, 20) if x + k not in s) for x in s if x - 1 not in s) == 4

        def on(v, col):
            return D[v][0].animate.set_fill(col, 0.65).set_stroke(col)

        def walk(v, k):
            return lambda: [code.show(6), on(v, GRNc), ln1.set(k)]

        self.nar("Find the longest run of consecutive integers in any order. Sorting works in order n log n. With a set we can do order n. We only start counting at a number whose predecessor is missing. From one we reach two, three and four, a run of length four. Each number is visited at most twice.",
                 [FadeIn(h), FadeIn(A.g)],
                 Q([FadeIn(br), FadeIn(bc)], lambda: [A.t[k].animate(path_arc=PI * 0.4).move_to(A.c[p]) for p, k in enumerate(order)]),
                 lambda: [FadeOut(br), FadeOut(bc), FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(ln), FadeIn(sl), *[FadeIn(d) for d in D.values()]],
                 Q(lambda: [code.show(4), on(1, GLD), FadeIn(no1)], lambda: [on(100, GLD), FadeIn(no2)],
                   lambda: [D[v][0].animate.set_stroke(GREY_D) for v in (2, 3, 4, 101, 102)]),
                 Q(lambda: [code.show(5), FadeIn(ln1.t), FadeIn(bv.t), on(1, GRNc)], walk(2, 2), walk(3, 3), walk(4, 4), lambda: [code.show(7), bv.set(4)]),
                 Q(lambda: [code.show(5), ln1.set(1), on(100, BLUEc)], lambda: [code.show(6), on(101, BLUEc), ln1.set(2)], lambda: [code.show(6), on(102, BLUEc), ln1.set(3)],
                   lambda: [code.show(9), FadeIn(c)]))
        self.nar("What breaks if we drop the predecessor check?", self.ask("Why not start everywhere?", "doubtful", x=6.35, side=-1))
        self.nar("The answer stays right, but a long run is walked again from each member, costing order n squared.", lambda: code.show(4))

    def sc04_zeros(self):
        h = self.title_bar("Set matrix zeros")
        vals = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
        G = MG(vals, -3.5, 0.2, w=0.95, fs=34)
        code = Pages(["int col0 = 1;",
                   "for (int i = 0; i < r; i++)",
                   "  for (int j = 0; j < c; j++)",
                   "    if (m[i][j] == 0) {",
                   "      m[i][0] = 0;",
                   "      if (j == 0) col0 = 0;",
                   "      else m[0][j] = 0;",
                   "    }",
                   "for (int i = 1; i < r; i++)",
                   "  for (int j = 1; j < c; j++)",
                   "    if (m[i][0] == 0 || m[0][j] == 0)",
                   "      m[i][j] = 0;",
                   "if (m[0][0] == 0)",
                   "  for (int j = 0; j < c; j++)",
                   "    m[0][j] = 0;",
                   "if (col0 == 0)",
                   "  for (int i = 0; i < r; i++)",
                   "    m[i][0] = 0;"], [(0, 8), (8, 18)], 0.45, 2.3)
        bad = txt("zeros written at once spread everywhere", -3.2, 2.35, REDc, 26)
        later = txt("first mark, then clear", -3.2, 2.35, GLD, 28)
        cm = VGroup(*[VGroup(Square(side_length=0.6, color=PUR, stroke_width=3).move_to(P2(G.c[0][j][0], 1.9)), txt("1" if j != 1 else "0", G.c[0][j][0], 1.9, PUR, 24)) for j in range(3)])
        rm = VGroup(*[VGroup(Square(side_length=0.6, color=PUR, stroke_width=3).move_to(P2(-5.55, G.c[i][0][1])), txt("1" if i != 1 else "0", -5.55, G.c[i][0][1], PUR, 24)) for i in range(3)])
        em = txt("extra arrays: O(rows + columns) memory", -3.2, -2.1, PUR, 24)
        g = tag("best", "marks inside the matrix", GRNc, -3.2, 2.85)
        col0 = Var("col0", 1, P2(-4.1, -1.9), PUR, 34)
        c = cost("time", r"O(r \cdot c),\ \text{extra memory } O(1)", GRNc, P2(-3.2, -2.85))
        # real run of the in-place method
        m = [row[:] for row in vals]
        c0 = 1
        for i in range(3):
            for j in range(3):
                if m[i][j] == 0:
                    m[i][0] = 0
                    if j == 0:
                        c0 = 0
                    else:
                        m[0][j] = 0
        inner = []
        for i in range(1, 3):
            for j in range(1, 3):
                z = m[i][0] == 0 or m[0][j] == 0
                if z:
                    m[i][j] = 0
                inner.append((i, j, z))
        assert c0 == 1 and m[0][0] == 1 and m == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]

        def zero(cells, col):
            return lambda: [G.setv(i, j, 0, col) for i, j in cells] + [G.fill(i, j, col, 0.35) for i, j in cells]

        def cell(i, j, z):
            def go():
                if z:
                    return [code.show(11), G.setv(i, j, 0, GRNc), G.fill(i, j, GRNc, 0.4)]
                return [code.show(10), G.fill(i, j, BLUEc, 0.4)]
            return go

        def restore():
            return [G.setv(i, j, vals[i][j]) for i in range(3) for j in range(3)] + [G.clr(i, j) for i in range(3) for j in range(3)]

        self.nar("If a cell is zero, its row and column become zero. Writing zeros immediately would spread them everywhere. So we first mark, then clear.",
                 Q([FadeIn(h), FadeIn(G.g), G.fill(1, 1, REDc)], [G.fill(1, 0, GLD, 0.35), G.fill(1, 2, GLD, 0.35), G.fill(0, 1, GLD, 0.35), G.fill(2, 1, GLD, 0.35)]),
                 Q(lambda: [FadeIn(bad)], zero([(1, 0), (1, 2), (0, 1), (2, 1)], REDc), zero([(0, 0), (0, 2), (2, 0), (2, 2)], REDc)),
                 lambda: [FadeOut(bad), FadeIn(later)] + restore()[:9] + [G.clr(i, j) for i in range(3) for j in range(3) if (i, j) != (1, 1)] + [G.fill(1, 1, REDc)])
        self.nar("Separate marker arrays use extra memory. The best method stores the marks in the first row and first column themselves. One extra variable remembers whether the first column needs clearing.",
                 lambda: [FadeOut(later), FadeIn(cm), FadeIn(rm), FadeIn(em)],
                 Q(lambda: [FadeOut(cm), FadeOut(rm), FadeOut(em), FadeIn(g), FadeIn(code.g), code.show(3), G.clr(1, 1), G.fill(1, 1, REDc)],
                   lambda: [code.show(4), G.setv(1, 0, 0, GLD), G.fill(1, 0, GLD, 0.45)],
                   lambda: [code.show(6), G.setv(0, 1, 0, GLD), G.fill(0, 1, GLD, 0.45)]),
                 lambda: [code.show(5), FadeIn(col0.t)])
        self.nar("Why does the first column need its own variable?", self.ask("Why an extra variable?"))
        self.nar("The corner cell can only remember one thing, so it marks the first row, and the variable marks the column.", lambda: G.fill(0, 0, PUR, 0.5))
        self.nar("We fill the inner cells first, and the first row and column last.",
                 Q(self.hush(), *[cell(*e) for e in inner],
                   lambda: [code.show(12), G.fill(0, 0, BLUEc, 0.4)],
                   lambda: [code.show(15), col0.t.animate.set_color(GRNc), FadeIn(txt("1: keep column 0", -0.9, -1.9, GRNc, 24))],
                   lambda: [code.off(), G.fill(0, 1, GRNc, 0.4), G.fill(1, 0, GRNc, 0.4), G.fill(1, 1, GRNc, 0.4), G.setv(0, 1, 0, GRNc), G.setv(1, 0, 0, GRNc), FadeIn(c)]))

    def sc05_rotate(self):
        h = self.title_bar("Rotate a matrix by 90 degrees")
        vals = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        G = MG(vals, -3.2, 0.3, w=0.95, fs=34)
        for t in G.t[0]:
            t.set_color(GLD)
        cp = MG([[7, 4, 1], [8, 5, 2], [9, 6, 3]], 3.4, 0.3, w=0.95, fs=34)
        cl = txt("a second matrix", 3.4, 2.1, GLD, 26)
        em = cost("extra memory", r"O(n^2)", GLD, P2(3.4, -1.8))
        g = tag("best", "transpose, then reverse rows", GRNc)
        code = CP(["for (int i = 0; i < n; i++)",
                   "    for (int j = i + 1; j < n; j++)",
                   "        swap(m[i][j], m[j][i]);",
                   "for (int i = 0; i < n; i++)",
                   "    reverse(m[i].begin(), m[i].end());"], 0.55, 1.2, lh=0.55)
        diag = DashedLine(G.c[0][0] + P2(-0.55, 0.55), G.c[2][2] + P2(0.55, -0.55), color=PUR, stroke_width=4)
        c = cost("time", r"O(n^2),\ \text{extra memory } O(1)", GRNc, P2(-3.2, -2.3))
        m = [r[:] for r in vals]
        for i in range(3):
            for j in range(i + 1, 3):
                m[i][j], m[j][i] = m[j][i], m[i][j]
        m = [r[::-1] for r in m]
        assert m == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

        def sw(p, q, line):
            return lambda: mswap(G, p, q) + [code.show(line)]

        self.nar("Rotate a square matrix clockwise in place. A copy would be easy but uses order n squared memory. Transposing swaps rows with columns. Then reverse every row. The first row one two three ends up as the last column.",
                 [FadeIn(h), FadeIn(G.g)],
                 [FadeIn(cp.g), FadeIn(cl), FadeIn(em)],
                 Q(lambda: [FadeOut(cp.g), FadeOut(cl), FadeOut(em), FadeIn(g), FadeIn(code.g), code.show(0), Create(diag)], sw((0, 1), (1, 0), 2), sw((0, 2), (2, 0), 2), sw((1, 2), (2, 1), 2)),
                 Q(lambda: [FadeOut(diag), code.show(4)], sw((0, 0), (0, 2), 4), sw((1, 0), (1, 2), 4), sw((2, 0), (2, 2), 4)),
                 lambda: [G.fill(i, 2, GLD, 0.35) for i in range(3)] + [code.off(), FadeIn(c)])
        self.nar("What breaks if the inner loop starts at zero?", self.ask("Why start j at i + 1?", "thinking", x=6.35, side=-1))
        self.nar("Every pair would be swapped twice, so the transpose would undo itself.", lambda: code.show(1))

    def sc06_spiral(self):
        h = self.title_bar("Print a matrix in a spiral")
        vals = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        w = 0.9
        G = MG(vals, -3.2, 0.7, w=w, fs=30)
        x0, y0 = G.c[0][0][0] - w / 2, G.c[0][0][1] + w / 2

        def wx(k):
            return x0 + k * w

        def wy(k):
            return y0 - k * w

        top = Line(P2(wx(0), wy(0)), P2(wx(4), wy(0)), color=GLD, stroke_width=7)
        bot = Line(P2(wx(0), wy(3)), P2(wx(4), wy(3)), color=PUR, stroke_width=7)
        lf = Line(P2(wx(0), wy(0)), P2(wx(0), wy(3)), color=GRNc, stroke_width=7)
        rt = Line(P2(wx(4), wy(0)), P2(wx(4), wy(3)), color=REDc, stroke_width=7)
        names = VGroup(txt("top", wx(4) + 0.45, wy(0), GLD, 22), txt("bottom", wx(4) + 0.6, wy(3), PUR, 22),
                       txt("left", wx(0), wy(3) - 0.3, GRNc, 22), txt("right", wx(4), wy(3) - 0.3, REDc, 22))
        out = AV([" "] * 12, cx=-3.2, y=-2.3, w=0.52, fs=22, idx=False)
        ol = txt("v", -6.5, -2.3, GRNc, 26)
        code = Pages(["int top = 0, bot = r - 1;",
                   "int lf = 0, rt = c - 1;",
                   "while (top <= bot && lf <= rt) {",
                   "  for (int j = lf; j <= rt; j++)",
                   "    v.push_back(m[top][j]);",
                   "  top++;",
                   "  for (int i = top; i <= bot; i++)",
                   "    v.push_back(m[i][rt]);",
                   "  rt--;",
                   "  if (top <= bot) {",
                   "    for (int j = rt; j >= lf; j--)",
                   "      v.push_back(m[bot][j]);",
                   "    bot--;",
                   "  }",
                   "  if (lf <= rt) {",
                   "    for (int i = bot; i >= top; i--)",
                   "      v.push_back(m[i][lf]);",
                   "    lf++;",
                   "  }",
                   "}"], [(0, 9), (9, 20)], 0.45, 2.4)
        got = []

        def take(cells, line):
            start = len(got)
            got.extend(vals[i][j] for i, j in cells)

            def go():
                res = [code.show(line)]
                for k, (i, j) in enumerate(cells):
                    new = G.t[i][j].copy().scale(22 / 30).move_to(out.c[start + k])
                    res += [TransformFromCopy(G.t[i][j], new), G.fill(i, j, BLUEc, 0.4)]
                return res
            return go

        s1 = take([(0, 0), (0, 1), (0, 2), (0, 3)], 4)
        s2 = take([(1, 3), (2, 3)], 7)
        s3 = take([(2, 2), (2, 1), (2, 0)], 11)
        s4 = take([(1, 0)], 16)
        s5 = take([(1, 1), (1, 2)], 4)
        # the same walk, run for real
        t_, b_, l_, r_, v = 0, 2, 0, 3, []
        while t_ <= b_ and l_ <= r_:
            v += [vals[t_][j] for j in range(l_, r_ + 1)]
            t_ += 1
            v += [vals[i][r_] for i in range(t_, b_ + 1)]
            r_ -= 1
            if t_ <= b_:
                v += [vals[b_][j] for j in range(r_, l_ - 1, -1)]
                b_ -= 1
            if l_ <= r_:
                v += [vals[i][l_] for i in range(b_, t_ - 1, -1)]
                l_ += 1
        assert got == v and v == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

        self.nar("Print a matrix in a spiral. We keep four walls, top, bottom, left and right. Walk the top row and lower the top wall. Walk the right column and move the right wall in. Walk the bottom row and the left column the same way. Check the walls before the last two walks, so no row is printed twice.",
                 [FadeIn(h), FadeIn(G.g)],
                 [Create(top), Create(bot), Create(lf), Create(rt), FadeIn(names), FadeIn(code.g), code.show(0), FadeIn(VGroup(*out.r)), FadeIn(ol)],
                 Q(s1, lambda: [code.show(5), top.animate.set_y(wy(1)), names[0].animate.set_y(wy(1))]),
                 Q(s2, lambda: [code.show(8), rt.animate.set_x(wx(3)), names[3].animate.set_x(wx(3))]),
                 Q(s3, lambda: [code.show(12), bot.animate.set_y(wy(2)), names[1].animate.set_y(wy(2))], s4,
                   lambda: [code.show(17), lf.animate.set_x(wx(1)), names[2].animate.set_x(wx(1))]),
                 Q(s5, lambda: [code.show(5), top.animate.set_y(wy(2)), names[0].animate.set_y(wy(2) + 0.15), names[1].animate.set_y(wy(2) - 0.15)],
                   lambda: [code.show(8), rt.animate.set_x(wx(2)), names[3].animate.set_x(wx(2))],
                   lambda: [code.show(9)], lambda: [code.show(14)], lambda: [code.show(2)]))

    def sc07_count(self):
        h = self.title_bar("Count subarrays with sum K")
        vals = [1, 2, 3, -3, 1, 1, 1, 4, 2, -3]
        A = AV(vals, cx=-3.25, y=1.4, w=0.64, fs=26, idx=False)
        kt = txt("K = 3", -5.9, 2.3, GLD, 28)
        g = tag("best", "count earlier prefixes", GRNc, -2.8, 2.55)
        win = frame(A, 0, 0, REDc)
        wl = txt("negatives: the sum can go up or down", -3.2, 0.55, REDc, 24)
        eq = mt(r"P_j = P_i - K", -3.2, 0.5, GLD, 40)
        keys = [0, 1, 3, 6, 4, 5, 10, 12, 9]
        kx = [-5.1 + 0.61 * k for k in range(9)]
        cells = VGroup(*[Square(side_length=0.55, color=PUR, stroke_width=2).move_to(P2(x, y)) for x in kx for y in (-1.15, -1.72)])
        lab = VGroup(txt("prefix", -5.95, -1.15, PUR, 22), txt("times", -5.95, -1.72, GRNc, 22))
        ml = txt("map: prefix -> how many times seen", -3.2, -0.55, PUR, 24)
        K_ = {k: txt(str(k), kx[n], -1.15, PUR, 24) for n, k in enumerate(keys)}
        V_ = {}
        pv = Var("p", 0, P2(-5.5, -2.55), PUR, 30)
        av = Var("add", 0, P2(-3.5, -2.55), GLD, 30)
        tv = Var("total", 0, P2(-1.6, -2.55), GRNc, 30)
        c = cost("time", r"O(n)\ \text{average}", GRNc, P2(-3.2, -3.15))
        code = CP(["unordered_map<long long,int> seen;",
                   "seen[0] = 1;",
                   "long long p = 0, total = 0;",
                   "for (int x : a) {",
                   "    p += x;",
                   "    total += seen[p - K];",
                   "    seen[p]++;",
                   "}",
                   "return total;"], 0.55, 1.9, lh=0.45)
        P = Ptr(A, "x", 0, BLUEc)
        p, seen, total, st = 0, {0: 1}, 0, []
        for i, x in enumerate(vals):
            p += x
            add = seen.get(p - 3, 0)
            total += add
            seen[p] = seen.get(p, 0) + 1
            st.append((i, p, add, total, seen[p]))
        assert total == 8 and list(seen) == keys
        V_[0] = txt("1", kx[0], -1.72, GRNc, 24)

        def step(i, p_, add, tot, cnt):
            def a_():
                return [code.show(4), A.fill(i, GLD), pv.set(p_)] + ([A.clr(i - 1)] if i else [])

            def b_():
                out = [code.show(5), av.set(add), tv.set(tot)]
                if p_ - 3 in K_ and add:
                    out.append(Indicate(V_[p_ - 3], color=GLD, scale_factor=1.6))
                return out

            def c_():
                k = keys.index(p_)
                new = txt(str(cnt), kx[k], -1.72, GRNc, 24)
                if p_ in V_:
                    return [code.show(6), Transform(V_[p_], new)]
                V_[p_] = new
                return [code.show(6), FadeIn(K_[p_]), FadeIn(new)]
            return [a_, b_, c_]

        self.nar("Count the blocks whose sum is K. Negatives are allowed, so windows fail. A block ends here with sum K when an earlier prefix equals the current prefix minus K. This time the map stores how many times each prefix has occurred.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(kt)],
                 Q([Create(win), FadeIn(wl)], lambda: Transform(win, frame(A, 0, 2, REDc)), lambda: Transform(win, frame(A, 0, 3, REDc))),
                 lambda: [FadeOut(win), FadeOut(wl), FadeIn(g), Write(eq)],
                 [FadeIn(cells), FadeIn(lab), FadeIn(ml), FadeIn(code.g), code.show(0)])
        self.nar("Why start with prefix zero already counted once?", self.ask("Why seen[0] = 1?", x=6.35, side=-1))
        self.nar("A block that starts at the first element needs the empty prefix before it, whose sum is zero.", lambda: code.show(1))
        self.nar("We start with prefix zero counted once. We add the matching count, then record the current prefix. There are eight such blocks.",
                 lambda: [*self.hush()(), code.show(1), FadeIn(K_[0]), FadeIn(V_[0]), FadeIn(pv.t), FadeIn(av.t), FadeIn(tv.t)],
                 Q(*[s for e in st[:4] for s in step(*e)]),
                 Q(*[s for e in st[4:] for s in step(*e)], lambda: [code.show(8), A.clr(9), tv.t.animate.scale(1.25), FadeIn(c)]))

    def sc90_recap(self):
        h = self.title_bar("Recap")
        lines = ["The next permutation finds a pivot from the right.", "Leaders need a running maximum.", "A sequence starts only where its predecessor is missing.",
                 "Matrix marks can live in the matrix.", "Rotation is transpose then reverse.", "Spiral keeps four walls.", "Counting blocks counts prefixes."]
        pics = [mini([2, 1, 5], {1: GLD}), mini([22, 12, 6], {0: GRNc, 1: GRNc, 2: GRNc}), mini([1, 2, 3, 4], {0: GLD, 1: GRNc, 2: GRNc, 3: GRNc}),
                mini([1, 0, 1], {1: GLD}), mini([7, 4, 1], {0: GLD, 1: GLD, 2: GLD}), mini([1, 2, 3], {0: BLUEc, 1: BLUEc, 2: BLUEc}), mini([1, 3, 6], {0: PUR, 1: PUR, 2: PUR})]
        rows = self.recap("", lines, pics)
        self.nar("To recap. The next permutation finds a pivot from the right. Leaders need a running maximum. A sequence starts only where its predecessor is missing. Matrix marks can live in the matrix. Rotation is transpose then reverse. Spiral keeps four walls. Counting blocks counts prefixes.",
                 FadeIn(h), FadeIn(rows[0]), FadeIn(rows[1]), FadeIn(rows[2]), FadeIn(rows[3]), FadeIn(rows[4]), FadeIn(rows[5]), FadeIn(rows[6]))

    def sc99_end(self):
        self.end_card("DSA 3.5", "Arrays: hard problems I")
