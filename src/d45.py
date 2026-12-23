from dsalib import *
import bisect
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



class Grid:
    def __init__(s, M, cx, cy, w=0.8, fs=28):
        s.M, s.R, s.C, s.w = M, len(M), len(M[0]), w
        s.x0 = cx - (s.C - 1) * w / 2
        s.y0 = cy + (s.R - 1) * w / 2
        s.r = [[Square(side_length=w * 0.93, color=GREY_B, stroke_width=3).set_fill(BG, 1).move_to(s.c(i, j)) for j in range(s.C)] for i in range(s.R)]
        s.t = [[Text(str(M[i][j]), font_size=fs).move_to(s.c(i, j)) for j in range(s.C)] for i in range(s.R)]
        s.g = VGroup(*[s.r[i][j] for i in range(s.R) for j in range(s.C)], *[s.t[i][j] for i in range(s.R) for j in range(s.C)])

    def c(s, i, j):
        return P2(s.x0 + j * s.w, s.y0 - i * s.w)

    def paint(s, gold=(), green=(), red=(), blue=(), mark=None):
        """one animation per cell: fill by set, gold outline on the marked cell"""
        out = []
        for i in range(s.R):
            for j in range(s.C):
                p = (i, j)
                fc, fo = BG, 1
                if p in red:
                    fc, fo = REDc, 0.25
                if p in blue:
                    fc, fo = BLUEc, 0.35
                if p in gold:
                    fc, fo = GLD, 0.4
                if p in green:
                    fc, fo = GRNc, 0.55
                sc, sw = (GLD, 7) if p == mark else (GREY_B, 3)
                out.append(s.r[i][j].animate.set_fill(fc, fo).set_stroke(sc, sw))
        return out


class D45(BS):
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

    def brute(self, name, a, b, pos=None, best="Best"):
        g = VGroup(badge("Brute", REDc, fs=20), MathTex(a, font_size=32, color=REDc),
                   badge(best, GRNc, fs=20), MathTex(b, font_size=32, color=GRNc)).arrange(RIGHT, buff=0.16)
        return g.fit(6.3).move_to(P2(-3.3, -3.25) if pos is None else pos)

    def sc00_title(self):
        self.title_card("DSA 4.5", "Binary search in two dimensions")

    def sc00b_recap(self):
        a = mini([2, 3, 6, 15], P2(-0.4, 2.4), on=(0, 1), w=0.65)
        b = mini([1, 3, 4, 7, 10, 12], P2(0.3, 1.5), on=(0, 1, 2), w=0.65)
        cut = VGroup(Line(P2(a[1].get_right()[0], 2.0), P2(a[1].get_right()[0], 2.8), color=GLD, stroke_width=7),
                     Line(P2(b[2].get_right()[0], 1.1), P2(b[2].get_right()[0], 1.9), color=GLD, stroke_width=7))
        G = Grid([[1, 3, 5, 7], [2, 4, 8, 9], [6, 10, 11, 12]], 0, -1.3, w=0.8)
        rows = arr(P2(-1.6, -2.85), P2(1.6, -2.85), GLD, 5)
        cols = arr(P2(2.2, -0.4), P2(2.2, -2.2), GLD, 5)
        self.nar("Last time we found a median by searching for a cut.", [FadeIn(a), FadeIn(b)], Create(cut))
        self.nar("Today binary search moves into matrices, where rows and columns carry their own order.",
                 FadeIn(G.g), Create(rows), Create(cols))

    def sc01_ones(self):
        title = self.title_bar("1. Row with the most ones")
        M = [[0, 0, 0, 1, 1], [0, 1, 1, 1, 1], [0, 0, 1, 1, 1], [0, 0, 0, 0, 1]]
        G = Grid(M, -3.7, 0.9, w=0.72)
        rl = VGroup(*[Text(f"row {i}", font_size=20, color=GREY_C).move_to(G.c(i, 0) + LEFT * 0.75) for i in range(4)])
        ones = [(i, j) for i in range(4) for j in range(5) if M[i][j]]
        cp = CP(["int rowWithMostOnes(vector<vector<int>>& g) {",
                 "    int w = g[0].size(), best = 0, row = -1;",
                 "    for (int r = 0; r < g.size(); r++) {",
                 "        int lo = 0, hi = w - 1, first = w;",
                 "        while (lo <= hi) {",
                 "            int mid = lo + (hi - lo) / 2;",
                 "            if (g[r][mid] == 1) {",
                 "                first = mid;",
                 "                hi = mid - 1;",
                 "            } else lo = mid + 1;",
                 "        }",
                 "        if (w - first > best) {",
                 "            best = w - first;",
                 "            row = r;",
                 "        }",
                 "    }",
                 "    return row;",
                 "}"], 0.35, 2.7, fs=20, lh=0.33, w=6.15)
        ask = badge("which row has the most ones?", PUR, fs=24).move_to(P2(-3.5, 2.75))
        br = self.brute("count cells", "O(RC)", r"O(R \log C)")
        best = Var("best", "0 (none)", P2(-4.8, -1.9), GRNc, 28)
        say = self.talk(P2(-3.5, -1.25), 24)
        firsts, probes = [], []
        for r in range(4):
            lo, hi, first, pr = 0, 4, 5, []
            while lo <= hi:
                m = (lo + hi) // 2
                pr.append(m)
                if M[r][m] == 1:
                    first, hi = m, m - 1
                else:
                    lo = m + 1
            firsts.append(first)
            probes.append(pr)
        S = []
        for r in range(4):
            for m in probes[r]:
                S.append(lambda r=r, m=m: G.paint(blue=ones, mark=(r, m)) + [cp.show(6)] + say(f"row {r}: cell {m} is {M[r][m]}")())
            S.append(lambda r=r: G.paint(blue=ones, gold=[(r, firsts[r])]) + [cp.show(7)] + say(f"row {r}: first one at index {firsts[r]}")())
        cnt = [MathTex(f"5 - {firsts[r]} = {5 - firsts[r]}", font_size=30, color=GRNc).move_to(G.c(r, 4) + RIGHT * 1.05) for r in range(4)]
        self.nar("Each row holds zeros and then ones.", [FadeIn(title), FadeIn(G.g), FadeIn(rl)], lambda: G.paint(blue=ones))
        self.nar("Which row has the most ones?", FadeIn(ask))
        self.nar("In each row, the lower bound of one marks where they begin.", FadeIn(cp.g), *S)
        self.nar("The width minus that index is the count.",
                 lambda: G.paint(blue=ones) + [cp.show(11)] + say("width = 5")(), *[FadeIn(c) for c in cnt])
        counts = [5 - f for f in firsts]
        top = counts.index(max(counts))
        self.nar("We keep the best row.",
                 lambda: G.paint(blue=ones, green=[(top, j) for j in range(5) if M[top][j]]) + [FadeIn(best.t), cp.show(13)],
                 best.set(f"{max(counts)} (row {top})"), lambda: cp.show(16))
        self.nar("The cost is rows times the log of columns.", FadeIn(br))

    def sc02_search1(self):
        title = self.title_bar("2. Search a 2D matrix I")
        M = [[3, 4, 7, 9], [12, 13, 16, 18], [20, 21, 23, 29]]
        flat = [v for r in M for v in r]
        G = Grid(M, -3.3, 1.55, w=0.68, fs=26)
        W = Win(flat, -3.3, -1.1, w=0.5, fs=22)
        cp = CP(["bool search(vector<vector<int>>& g, int t) {",
                 "    int n = g.size(), w = g[0].size();",
                 "    int lo = 0, hi = n * w - 1;",
                 "    while (lo <= hi) {",
                 "        int mid = lo + (hi - lo) / 2;",
                 "        int v = g[mid / w][mid % w];",
                 "        if (v == t) return true;",
                 "        if (v < t) lo = mid + 1;",
                 "        else hi = mid - 1;",
                 "    }",
                 "    return false;",
                 "}"], 0.35, 1.9, fs=20, lh=0.39, w=6.15)
        tgt = Var("target", 23, P2(-6.3, 2.75), PUR, 26)
        form = VGroup(MathTex(r"\text{row} = \lfloor mid / w \rfloor", font_size=34),
                      MathTex(r"\text{col} = mid \bmod w", font_size=34)).arrange(RIGHT, buff=0.6).move_to(P2(3.4, 2.7))
        br = self.brute("scan", "O(nw)", r"O(\log (nw))", P2(3.4, -3.2))
        say = self.talk(P2(-3.3, -3.0), 24)
        lo, hi, S = 0, 11, []
        while lo <= hi:
            m = (lo + hi) // 2
            i, j = m // 4, m % 4
            v = M[i][j]
            S.append(lambda lo=lo, hi=hi, m=m, i=i, j=j, v=v: [W.mid(m), cp.show(5)] + W.paint(lo, hi, m) + G.paint(mark=(i, j)) + say(f"mid {m}: row {i}, col {j}, value {v}")())
            if v == 23:
                S.append(lambda m=m, i=i, j=j: [cp.show(6)] + W.paint(m, m, ans=(m,)) + G.paint(green=[(i, j)]) + say("found 23", GRNc)())
                break
            if v < 23:
                lo = m + 1
            else:
                hi = m - 1
            S.append(lambda lo=lo, hi=hi, v=v: [cp.show(7 if v < 23 else 8)] + W.lh(lo, hi) + W.paint(lo, hi) + say(f"{v} {'<' if v < 23 else '>'} 23")())

        def rows_to_strip():
            anims = []
            for i in range(3):
                for j in range(4):
                    anims.append(TransformFromCopy(G.t[i][j], W.A.t[i * 4 + j]))
            return anims
        self.nar("Here each row is sorted and begins above the previous row's end.",
                 [FadeIn(title), FadeIn(G.g), FadeIn(tgt.t)],
                 lambda: G.paint(gold=[(0, 3), (1, 0), (1, 3), (2, 0)]))
        self.nar("So the matrix is one long sorted array in disguise.",
                 lambda: G.paint() + [FadeIn(VGroup(*W.A.r)), FadeIn(VGroup(*W.A.ix))],
                 rows_to_strip)
        self.nar("Index mid maps to row mid divided by the width, and column mid modulo the width.",
                 FadeIn(form[0]), FadeIn(form[1]))
        self.nar("Ordinary binary search then finds twenty three.",
                 lambda: [FadeIn(cp.g), FadeIn(W.md.g)] + W.inp(), *S, FadeIn(br))

    def sc03_search2(self):
        title = self.title_bar("3. Search a 2D matrix II")
        M = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]
        G = Grid(M, -3.3, 0.55, w=0.85)
        cp = CP(["bool search(vector<vector<int>>& g, int t) {",
                 "    int r = 0, c = g[0].size() - 1;",
                 "    while (r < g.size() && c >= 0) {",
                 "        if (g[r][c] == t) return true;",
                 "        if (g[r][c] > t) c--;",
                 "        else r++;",
                 "    }",
                 "    return false;",
                 "}"], 0.35, 1.9, fs=20, lh=0.42, w=6.15)
        tgt = Var("target", 14, P2(-4.2, 2.75), PUR, 30)
        say = self.talk(P2(-3.3, -1.75))
        br = VGroup(badge("Brute", REDc, fs=20), MathTex("O(nm)", font_size=32, color=REDc),
                    badge("Better", GLD, fs=20), MathTex(r"O(n \log m)", font_size=32, color=GLD)).arrange(RIGHT, buff=0.16).fit(6.4).move_to(P2(-3.3, -2.55))
        best = VGroup(badge("Best: staircase", GRNc, fs=22), MathTex("O(n + m)", font_size=38, color=GRNc)).arrange(RIGHT, buff=0.3).move_to(P2(-3.3, -3.25))
        r, c, dead, path = 0, 3, set(), []
        while r < 4 and c >= 0:
            v = M[r][c]
            path.append((r, c, v, set(dead)))
            if v == 14:
                break
            if v > 14:
                dead |= {(i, c) for i in range(4)}
                c -= 1
            else:
                dead |= {(r, j) for j in range(4)}
                r += 1

        def at(k):
            def f():
                r, c, v, d = path[k]
                return G.paint(red=d, gold=[(r, c)], mark=(r, c)) + [cp.show(3)] + say(f"at row {r}, col {c}: {v}")()
            return f

        def drop(k, left):
            def f():
                d = path[k + 1][3]
                r, c, v, _ = path[k]
                return G.paint(red=d) + [cp.show(4 if left else 5)] + say(f"{v} {'>' if left else '<'} 14: drop the {'column' if left else 'row'}", REDc)()
            return f
        moves = [v > 14 for (_, _, v, _) in path]
        self.nar("Now rows and columns are sorted, but rows do not continue from each other.",
                 [FadeIn(title), FadeIn(G.g), FadeIn(tgt.t)],
                 lambda: G.paint(gold=[(0, 3), (1, 0)]), FadeIn(br))
        self.nar("Start at the top right corner.", lambda: [FadeIn(cp.g)] + G.paint(gold=[(0, 3)], mark=(0, 3)), lambda: cp.show(1))
        big = badge("too big: step left", REDc, fs=22).move_to(P2(1.9, 2.75))
        small = badge("too small: step down", GLD, fs=22).move_to(P2(4.95, 2.75))
        self.nar("If the value is too big, the whole column below is too big, so step left.",
                 FadeIn(big), lambda: cp.show(4))
        self.nar("If it is too small, the row to the left is too small, so step down.",
                 FadeIn(small), at(0), drop(0, moves[0]), at(1), drop(1, moves[1]))
        self.nar("At sixteen we step left, then at nine we step down to fourteen.",
                 at(2), drop(2, moves[2]), at(3), drop(3, moves[3]), at(4),
                 lambda: [cp.show(3)] + G.paint(red=path[-1][3], green=[(path[-1][0], path[-1][1])]) + say("found 14", GRNc)())
        self.nar("The cost is rows plus columns.", FadeIn(best))

    def sc04_peak(self):
        title = self.title_bar("4. Peak element in 2D")
        M = [[4, 2, 5, 1], [3, 9, 8, 2], [6, 7, 3, 4]]
        G = Grid(M, -3.3, 0.9, w=1.0, fs=32)
        cp = CP(["pair<int,int> peak(vector<vector<int>>& g) {",
                 "    int n = g.size(), w = g[0].size();",
                 "    int lo = 0, hi = w - 1;",
                 "    while (lo <= hi) {",
                 "        int c = lo + (hi - lo) / 2, r = 0;",
                 "        for (int i = 1; i < n; i++)",
                 "            if (g[i][c] > g[r][c]) r = i;",
                 "        if (c + 1 < w && g[r][c+1] > g[r][c])",
                 "            lo = c + 1;",
                 "        else if (c > 0 && g[r][c-1] > g[r][c])",
                 "            hi = c - 1;",
                 "        else return {r, c};",
                 "    }",
                 "    return {-1, -1};",
                 "}"], 0.35, 2.5, fs=20, lh=0.37, w=6.15)
        say = self.talk(P2(-3.3, -1.35))
        br = self.brute("check all", "O(RC)", r"O(R \log C)")
        col = [(i, 1) for i in range(3)]
        lo, hi = 0, 3
        c = (lo + hi) // 2
        r = max(range(3), key=lambda i: M[i][c])
        right = arr(G.c(r, c) + RIGHT * 0.3 + UP * 0.33, G.c(r, c + 1) + LEFT * 0.3 + UP * 0.33, GLD, 4, 0.16)
        left = arr(G.c(r, c) + LEFT * 0.3 + UP * 0.33, G.c(r, c - 1) + RIGHT * 0.3 + UP * 0.33, GLD, 4, 0.16)
        half_r = [(i, j) for i in range(3) for j in (2, 3)]
        half_l = [(i, 0) for i in range(3)]
        self.nar("A peak is larger than its four neighbours.",
                 [FadeIn(title), FadeIn(G.g), FadeIn(br)],
                 lambda: G.paint(green=[(r, c)], gold=[(0, 1), (2, 1), (1, 0), (1, 2)]))
        self.nar("Pick the middle column and find its largest element.",
                 lambda: [FadeIn(cp.g)] + G.paint(blue=col),
                 lambda: [cp.show(4)] + say("middle column c = 1")(),
                 lambda: G.paint(blue=col, gold=[(r, c)], mark=(r, c)) + [cp.show(6)] + say("largest in the column: 9 at row 1")())
        self.nar("If the neighbour to the right is larger, a peak lies on the right side.",
                 lambda: [Create(right), cp.show(7)] + G.paint(blue=col, gold=[(r, c)] + half_r, mark=(r, c)) + say("if yes, keep the columns on the right")(),
                 lambda: G.paint(blue=col, gold=[(r, c)], mark=(r, c)) + say("here 8 > 9 is false")())
        self.nar("If the left neighbour is larger, it lies on the left.",
                 lambda: [FadeOut(right), Create(left), cp.show(9)] + G.paint(blue=col, gold=[(r, c)] + half_l, mark=(r, c)) + say("if yes, keep the columns on the left")(),
                 lambda: G.paint(blue=col, gold=[(r, c)], mark=(r, c)) + say("here 3 > 9 is false")())
        self.nar("Otherwise we have found one.",
                 lambda: [FadeOut(left), cp.show(11)] + G.paint(green=[(r, c)]) + say("return {1, 1}: the value 9", GRNc)())
        self.nar("The cost is rows times the log of columns.",
                 lambda: [br[0].animate.set_opacity(0.35), br[1].animate.set_opacity(0.35), FadeIn(MathTex(r"O(R \log C)", font_size=52, color=GRNc).move_to(P2(-3.3, -2.3)))])

    def sc05_median(self):
        title = self.title_bar("5. Median of a row-wise sorted matrix")
        M = [[1, 5, 7], [2, 6, 8], [3, 4, 9]]
        G = Grid(M, -4.5, 1.35, w=0.82)
        cp = CP(["int median(vector<vector<int>>& g) {",
                 "    int n = g.size(), w = g[0].size();",
                 "    int lo = INT_MAX, hi = INT_MIN;",
                 "    for (auto& r : g) {",
                 "        lo = min(lo, r[0]);",
                 "        hi = max(hi, r[w - 1]);",
                 "    }",
                 "    while (lo < hi) {",
                 "        int mid = lo + (hi - lo) / 2, cnt = 0;",
                 "        for (auto& r : g)",
                 "            cnt += upper_bound(r.begin(), r.end(), mid)",
                 "                   - r.begin();",
                 "        if (cnt <= n * w / 2) lo = mid + 1;",
                 "        else hi = mid;",
                 "    }",
                 "    return lo;",
                 "}"], 0.35, 2.65, fs=20, lh=0.34, w=6.15)
        X = lambda v: -5.6 + (v - 1) * 0.575
        line = Line(P2(X(1), -1.15), P2(X(9), -1.15), color=GREY_B, stroke_width=4)
        nums = VGroup(*[Text(str(v), font_size=22).move_to(P2(X(v), -1.55)) for v in range(1, 10)])

        def band(a, b):
            return Rectangle(width=max(X(b) - X(a), 0.16), height=0.34, stroke_width=0).set_fill(BLUEc, 0.55).move_to(P2((X(a) + X(b)) / 2, -1.15))
        win = band(1, 9)
        mk = Triangle(color=GLD).set_fill(GLD, 1).scale(0.13).rotate(PI).move_to(P2(X(5), -0.78))
        cur = [None, None]
        br = VGroup(VGroup(badge("Brute", REDc, fs=20), MathTex(r"O(RC \log RC)", font_size=32, color=REDc)).arrange(RIGHT, buff=0.2),
                    VGroup(badge("Best", GRNc, fs=20), MathTex(r"O(\log V \cdot R \log C)", font_size=32, color=GRNc)).arrange(RIGHT, buff=0.2)
                    ).arrange(DOWN, buff=0.15).move_to(P2(-3.3, -3.0))

        def count(v):
            def f():
                c = [bisect.bisect_right(row, v) for row in M]
                under = [(i, j) for i in range(3) for j in range(3) if M[i][j] <= v]
                labs = VGroup(*[Text(f"{c[i]}", font_size=28, color=GLD).move_to(G.c(i, 2) + RIGHT * 0.75) for i in range(3)])
                tot = Text(f"at most {v}: {' + '.join(map(str, c))} = {sum(c)}", font_size=26, color=GLD).move_to(P2(-3.3, -2.15))
                out = G.paint(gold=under) + [mk.animate.set_x(X(v))]
                if cur[0] is not None:
                    out += [FadeOut(cur[0]), FadeOut(cur[1])]
                cur[0], cur[1] = labs, tot
                return out + [FadeIn(labs), FadeIn(tot)]
            return f
        lo, hi, S = 1, 9, []
        verdict = []
        while lo < hi:
            mid = lo + (hi - lo) // 2
            cnt = sum(bisect.bisect_right(row, mid) for row in M)
            small = cnt <= 4
            if small:
                lo = mid + 1
            else:
                hi = mid
            S.append(lambda mid=mid: count(mid)() + [cp.show(10)])
            S.append(lambda a=lo, b=hi, small=small: [Transform(win, band(a, b)), cp.show(12 if small else 13)])
        ans = lo
        need = MathTex(r"\text{need more than } \lfloor 9/2 \rfloor = 4", font_size=34, color=PUR).move_to(P2(-3.3, -2.7))
        self.nar("Rows are sorted but columns are not, and the cell count is odd.",
                 [FadeIn(title), FadeIn(G.g)],
                 lambda: G.paint(blue=[(0, 0), (0, 1), (0, 2)]),
                 lambda: G.paint())
        self.nar("The median is the smallest value with more than half the cells at or below it.",
                 FadeIn(need))
        self.nar("So we binary search over values.",
                 lambda: [FadeIn(cp.g), Create(line), FadeIn(nums), FadeIn(win), FadeIn(mk)], lambda: cp.show(7))
        self.nar("For each row, an upper bound counts values at most mid.", *S)
        self.nar("The median is five.",
                 lambda: [cp.show(15), mk.animate.set_x(X(ans))] + G.paint(green=[(i, j) for i in range(3) for j in range(3) if M[i][j] == ans]),
                 lambda: [FadeOut(need), FadeIn(br)])

    def sc90_recap(self):
        title = self.title_bar("Recap")

        def g(M, **kw):
            G = Grid(M, 0, 0, w=0.3, fs=20)
            for p in kw.get("on", ()):
                G.r[p[0]][p[1]].set_fill(GLD, 0.55)
            return VGroup(*[G.r[i][j] for i in range(G.R) for j in range(G.C)])
        z = [[0] * 4 for _ in range(3)]
        rows = self.recap_rows([
            (g(z, on=[(0, 2), (0, 3), (1, 1), (1, 2), (1, 3), (2, 3)]), "Count ones with a lower bound per row"),
            (g([[0] * 8], on=[(0, j) for j in range(4, 8)]), "A fully sorted matrix flattens into one array"),
            (g(z, on=[(0, 3), (0, 2), (1, 2), (1, 1), (2, 1)]), "A staircase walk: sorted rows and columns"),
            (g(z, on=[(0, 1), (1, 1), (2, 1)]), "Climb through the column maximum to a peak"),
            (g([[0] * 3 for _ in range(3)], on=[(1, 1)]), "A median can be searched by value"),
        ])
        self.nar("To recap.", FadeIn(title))
        self.nar("Count ones with a lower bound per row.", FadeIn(rows[0]))
        self.nar("A fully sorted matrix flattens into one array.", FadeIn(rows[1]))
        self.nar("A staircase walk handles sorted rows and columns.", FadeIn(rows[2]))
        self.nar("Climbing through the column maximum finds a peak.", FadeIn(rows[3]))
        self.nar("A median can be searched by value.", FadeIn(rows[4]))

    def sc99_end(self):
        self.end_card("DSA 5.0", "Strings: basics and easy problems")
