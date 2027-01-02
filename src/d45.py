from dsa_up_m import *
import bisect

ONES = [[0, 0, 0, 1, 1], [0, 1, 1, 1, 1], [0, 0, 1, 1, 1], [0, 0, 0, 0, 1]]
FLAT = [[3, 4, 7, 9], [12, 13, 16, 18], [20, 21, 23, 29]]
YOUNG = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]
HILLS = [[10, 8, 10, 9], [14, 13, 12, 11], [15, 9, 11, 21], [16, 17, 19, 20]]
MED = [[1, 5, 7], [2, 6, 8], [3, 4, 9]]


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


def small(M, on=(), w=0.25):
    sq = []
    for i, row in enumerate(M):
        for j in range(len(row)):
            r = Square(side_length=w * 0.9, color=GREY_B, stroke_width=2).set_fill(GLD if (i, j) in on else BG, 0.6 if (i, j) in on else 1)
            sq.append(r.move_to(P2(j * w, -i * w)))
    return VGroup(*sq)


class D45(Deep):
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

    # ---------------- row with the most ones ----------------
    def sc01a_ones(self):
        title = self.title_bar("Row with the most ones", "the problem")
        G = Grid(ONES, 0, 0.9, w=0.75)
        rl = VGroup(*[Text(f"row {i}", font_size=22, color=GREY_C).move_to(G.c(i, 0) + LEFT * 0.85) for i in range(4)])
        say = self.talk(0, -1.25, 28, 12)
        cost_ = tex(r"\text{count every cell: } O(RC)", 0, -2.4, 40, REDc, 10)

        def row(i, n):
            return lambda: G.paint(blue=[(a, b) for a in range(4) for b in range(5) if ONES[a][b]], gold=[(i, j) for j in range(5)]) + say(f"row {i}: {n} ones")()
        self.nar("This grid holds only zeros and ones, and every row is sorted.", [FadeIn(title), FadeIn(G.g), FadeIn(rl)])
        self.nar("So each row is a run of zeros followed by a run of ones.",
                 lambda: G.paint(blue=[(a, b) for a in range(4) for b in range(5) if ONES[a][b]]))
        self.nar("Return the index of the row with the most ones, taking the first such row on a tie.",
                 say("here the answer should be row 1"))
        self.nar("The simple approach reads every cell and counts the ones in each row.",
                 row(0, 2), row(1, 4), row(2, 3), row(3, 1))
        self.nar("That costs rows times columns, and it ignores that the rows are sorted.", FadeIn(cost_))

    def sc01b_ones_idea(self):
        title = self.title_bar("Row with the most ones", "the idea")
        G = Grid(ONES, -2.0, 0.9, w=0.75)
        firsts = [row.index(1) for row in ONES]
        cnt = [tex(f"5 - {f} = {5 - f}", G.c(i, 4)[0] + 1.4, G.c(i, 4)[1], 36, GRNc, 2.5) for i, f in enumerate(firsts)]
        say = self.talk(0, -1.25, 28, 12)
        say2 = self.talk(0, -2.1, 28, 12)
        self.nar("In a sorted row, all the ones sit together at the right end.", [FadeIn(title), FadeIn(G.g)])
        self.nar("So we only need where the first one starts: that is the lower bound of one.",
                 lambda: G.paint(gold=[(i, f) for i, f in enumerate(firsts)]))
        self.nar("The count of ones is then the width minus that index.", *[FadeIn(c) for c in cnt])
        self.nar("Finding it halves the row each time, because a one at mid means the first one is at mid or left.",
                 say("a[mid] = 1: remember mid, go left"), say2("a[mid] = 0: go right", REDc))
        self.nar("Can we do even better than a search per row?", [self.ask("Is there a way without logs?", "thinking")])
        self.nar("Yes: start top right and walk left over ones, moving down otherwise, in rows plus columns steps.",
                 [self.hush(), say2("staircase: O(R + C), better when rows are many", GLD)])

    def sc01c_ones_code(self):
        title = self.title_bar("Row with the most ones", "dry run and code")
        G = Grid(ONES, -3.5, 0.9, w=0.72)
        cp = code(["int rowWithMostOnes(vector<vector<int>>& g) {",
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
                   "}"], y=2.7, lh=0.33)
        best = Var("best", 0, P2(-5.5, 2.75), GRNc, 28)
        who = Var("row", -1, P2(-3.0, 2.75), GRNc, 28)
        say = self.talk(-3.5, -1.2, 24)
        st = self.talk(-3.5, -1.8, 24)
        ones = [(i, j) for i in range(4) for j in range(5) if ONES[i][j]]

        def probe(r, lo, hi, m, first):
            v = ONES[r][m]
            return (lambda: G.paint(blue=ones, gold=[(r, j) for j in range(lo, hi + 1)], mark=(r, m)) + [cp.show(5)] + say(f"row {r}: lo {lo}, hi {hi}, mid {m}")(),
                    lambda: [cp.show(7 if v else 9)] + st(f"value {v}: first = {first}" if v else "value 0: go right", GRNc if v else REDc)())
        P = []
        for r in range(4):
            lo, hi, first, out = 0, 4, 5, []
            while lo <= hi:
                m = (lo + hi) // 2
                v = ONES[r][m]
                if v:
                    first = m
                out.extend(probe(r, lo, hi, m, first))
                if v:
                    hi = m - 1
                else:
                    lo = m + 1
            P.append(out)
        self.nar("The code loops over rows, and keeps the best count and its row.",
                 [FadeIn(title), FadeIn(G.g), FadeIn(cp.g), FadeIn(best.t), FadeIn(who.t)], lambda: cp.show(1))
        self.nar("first starts at the width, which means no one was found.", lambda: cp.show(3))
        self.nar("In row zero, the search lands on index three as the first one.", *P[0])
        self.nar("Two ones beat zero, so best becomes two with row zero.",
                 lambda: [cp.show(11)] + say("5 - 3 = 2 > 0")(), lambda: [best.set(2), who.set(0), cp.show(13)])
        self.nar("In row one, the search finds the first one at index one.", *P[1])
        self.nar("That is four ones, a new best for row one.",
                 lambda: [cp.show(11)] + say("5 - 1 = 4 > 2")(), lambda: [best.set(4), who.set(1), cp.show(13)])
        self.nar("Row two has three ones, which does not beat four.", *P[2], lambda: [cp.show(11)] + st("5 - 2 = 3, not > 4", REDc)())
        self.nar("Row three has a single one, so nothing changes.", *P[3], lambda: [cp.show(11)] + st("5 - 4 = 1, not > 4", REDc)())
        self.nar("We return row one.", lambda: [cp.show(16)] + G.paint(blue=ones, green=[(1, j) for j in range(1, 5)]) + say("return 1", GRNc)() + st("")())

    def sc01d_ones_edges(self):
        title = self.title_bar("Row with the most ones", "edge cases and cost")
        rows = self.cases([
            (small([[0] * 4] * 3), "No ones at all: every first equals the width, answer -1"),
            (small([[1] * 4] * 3, on=[(i, j) for i in range(3) for j in range(4)]), "All ones: a tie, and the strict > keeps row 0"),
            (small([[0, 0, 0, 1]], on=[(0, 3)]), "One row: a single lower bound"),
        ], dy=1.25)
        cost_ = self.costs(r"O(R \log C)", r"O(1)", -2.4)
        self.nar("A grid with no ones returns minus one, because no count ever exceeds zero.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("On a tie the strict greater than keeps the earlier row.", FadeIn(rows[1]))
        self.nar("A single row works the same way.", FadeIn(rows[2]))
        self.nar("For R rows and C columns the time is R log C, with constant extra space.", FadeIn(cost_))

    # ---------------- search a matrix I ----------------
    def sc02a_search1(self):
        title = self.title_bar("Search a 2D matrix I", "the problem")
        G = Grid(FLAT, 0, 1.0, w=0.85)
        say = self.talk(0, -0.9, 28, 12)
        cost_ = tex(r"\text{check every cell: } O(nw)", 0, -2.2, 40, REDc, 10)
        ask = txt("is 23 in the grid?", 0, 2.75, 28, PUR)
        self.nar("Every row of this matrix is sorted from left to right.", [FadeIn(title), FadeIn(G.g)])
        self.nar("Also, each row begins above the end of the row before it.",
                 lambda: G.paint(gold=[(0, 3), (1, 0)], blue=[(1, 3), (2, 0)]))
        self.nar("We must say whether a target, here twenty three, is present.", [FadeIn(ask)])
        self.nar("The simple approach looks at every cell until it finds the value.",
                 lambda: G.paint(gold=[(0, j) for j in range(4)]) + say("row 0: not here")(),
                 lambda: G.paint(gold=[(1, j) for j in range(4)]) + say("row 1: not here")(),
                 lambda: G.paint(green=[(2, 2)]) + say("row 2: found", GRNc)())
        self.nar("That is correct, but costs rows times width, ignoring all the order we were given.", FadeIn(cost_))

    def sc02b_search1_idea(self):
        title = self.title_bar("Search a 2D matrix I", "the idea")
        G = Grid(FLAT, 0, 1.7, w=0.68, fs=26)
        flat = [v for r in FLAT for v in r]
        A = AV(flat, cx=0, y=-0.6, w=0.75, fs=26)
        form = VGroup(MathTex(r"\text{row} = \lfloor mid / w \rfloor", font_size=40),
                      MathTex(r"\text{col} = mid \bmod w", font_size=40)).arrange(RIGHT, buff=1.0).move_to(P2(0, -1.9))
        say = self.talk(0, -2.7, 28, 12)

        def strip():
            return [TransformFromCopy(G.t[i][j], A.t[i * 4 + j]) for i in range(3) for j in range(4)]
        self.nar("Read the rows one after another, left to right.", [FadeIn(title), FadeIn(G.g)],
                 [FadeIn(VGroup(*A.r)), FadeIn(VGroup(*A.ix))], strip)
        self.nar("Because each row starts above the previous end, this long list is sorted.",
                 say("12 > 9 and 20 > 18 at the joins", GRNc))
        self.nar("So one ordinary binary search over twelve positions is enough, with no copying.",
                 say("we never build the list; we only compute positions"))
        self.nar("Position mid lives in row mid divided by the width, and column mid modulo the width.",
                 FadeIn(form[0]), FadeIn(form[1]))
        self.nar("For example, position ten is row two, column two.",
                 [A.r[10].animate.set_fill(GRNc, 0.6), G.r[2][2].animate.set_fill(GRNc, 0.6), say("10 / 4 = 2 and 10 mod 4 = 2")])
        self.nar("What if the rows did not chain like this?", [say(""), self.ask("Does this work for any sorted rows?", "doubtful")])
        self.nar("No. The list would not be sorted, and that is the next problem.",
                 self.hush(), say("a row could overlap the next one", REDc), say("rows must continue from one another", REDc))

    def s1_code(self):
        return code(["bool search(vector<vector<int>>& g, int t) {",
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
                     "}"], y=1.9, lh=0.39)

    def sc02c_search1_code(self):
        title = self.title_bar("Search a 2D matrix I", "dry run and code")
        flat = [v for r in FLAT for v in r]
        G = Grid(FLAT, -3.3, 1.55, w=0.68, fs=26)
        W = Win(flat, -3.3, -1.1, w=0.5, fs=22)
        cp = self.s1_code()
        tgt = txt("target = 23", -5.9, 2.9, 24, PUR, 2)
        tgt2 = txt("target = 15", -5.9, 2.9, 24, PUR, 2)
        say = self.talk(-3.3, -3.0, 24)

        def probes(t):
            lo, hi, S = 0, 11, []
            while lo <= hi:
                m = (lo + hi) // 2
                i, j = m // 4, m % 4
                v = FLAT[i][j]
                S.append((lambda lo=lo, hi=hi, m=m: [W.mid(m), cp.show(4)] + W.lh(lo, hi) + W.paint(lo, hi, m),
                          lambda i=i, j=j, m=m, v=v: [cp.show(5)] + G.paint(mark=(i, j)) + say(f"mid {m}: row {i}, col {j}, value {v}")()))
                if v == t:
                    break
                lo, hi = (m + 1, hi) if v < t else (lo, m - 1)
                S.append((lambda lo=lo, hi=hi, v=v: [cp.show(7 if v < t else 8)] + W.lh(lo, hi) + W.paint(lo, hi) + say(f"{v} {'<' if v < t else '>'} {t}")(),))
            return [x for tup in S for x in tup], lo, hi
        P, _, _ = probes(23)
        Q, qlo, qhi = probes(15)
        self.nar("Here is the code with the grid above its flattened view.",
                 [FadeIn(title), FadeIn(G.g), FadeIn(W.g), FadeIn(cp.g), FadeIn(tgt)])
        self.nar("lo is zero and hi is eleven, the last position.",
                 lambda: [cp.show(2), FadeIn(W.md.g)] + W.inp())
        self.nar("Mid is five, which is row one, column one, holding thirteen. It is too small.", *P[:3], *[])
        self.nar("Mid is eight, the first cell of row two, holding twenty, still too small.", *P[3:6])
        self.nar("Mid is ten, row two column two, and it holds twenty three.", *P[6:8])
        self.nar("We return true.", lambda: [cp.show(6)] + G.paint(green=[(2, 2)]) + W.paint(10, 10, ans=(10,)) + say("return true", GRNc)())
        self.nar("Now search for fifteen, which is not there.",
                 lambda: [FadeOut(tgt), FadeIn(tgt2), cp.show(2), W.mid(5)] + W.lh(0, 11) + W.paint(0, 11) + G.paint() + say("start again")())
        self.nar("The window closes in on the gap between thirteen and sixteen.", *Q)
        self.nar("When lo passes hi the loop ends, and we return false.",
                 lambda: [cp.show(10)] + say(f"lo = {qlo} > hi = {qhi}: return false", REDc)())

    def sc02d_search1_edges(self):
        title = self.title_bar("Search a 2D matrix I", "edge cases and cost")
        rows = self.cases([
            (small([[0]]), "A 1 x 1 grid: a single check"),
            (small([[0] * 6]), "One row: plain binary search"),
            (small([[0]] * 4), "One column: mid % 1 is always 0"),
            (small([[0] * 3] * 2), "Empty grid: g[0] does not exist, check before using it"),
        ])
        cost_ = self.costs(r"O(\log (nw))", r"O(1)", -2.7)
        self.nar("A single cell is just one comparison.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("A single row is ordinary binary search.", FadeIn(rows[1]))
        self.nar("A single column also works, because every column index comes out as zero.", FadeIn(rows[2]))
        self.nar("This code assumes at least one row and one column, and n times w must fit in an int.", FadeIn(rows[3]))
        self.nar("The time is the log of the number of cells, with constant extra space.", FadeIn(cost_))

    # ---------------- search a matrix II ----------------
    def sc03a_search2(self):
        title = self.title_bar("Search a 2D matrix II", "the problem")
        G = Grid(YOUNG, 0, 0.6, w=0.85)
        ask = txt("rows sorted, columns sorted: is 14 here?", 0, 2.75, 28, PUR, 10)
        say = self.talk(0, -1.6, 28, 12)
        br = tex(r"\text{every cell: } O(nm) \qquad \text{search each row: } O(n \log m)", 0, -2.6, 38, GLD, 12)
        self.nar("Now every row is sorted left to right, and every column top to bottom.", [FadeIn(title), FadeIn(G.g)])
        self.nar("But a row need not start above where the previous one ended.",
                 lambda: G.paint(gold=[(0, 3), (1, 0)]), say("row 1 starts at 2, row 0 ends at 11"))
        self.nar("We want to know whether fourteen is present.", FadeIn(ask))
        self.nar("Checking every cell costs n times m, for n rows and m columns.", say("16 cells here", REDc))
        self.nar("A binary search in each row is better, but it never uses the sorted columns.", FadeIn(br))

    def sc03b_search2_idea(self):
        title = self.title_bar("Search a 2D matrix II", "the idea")
        G = Grid(YOUNG, -2.0, 0.6, w=0.85)
        say = self.talk(2.9, 1.5, 26, 5.5)
        say2 = self.talk(2.9, 0.2, 26, 5.5)
        self.nar("Stand at the top right corner, on eleven.", [FadeIn(title), FadeIn(G.g)], lambda: G.paint(gold=[(0, 3)], mark=(0, 3)))
        self.nar("Everything to its left is smaller, and everything below it is larger.",
                 lambda: G.paint(gold=[(0, 3)], blue=[(0, 0), (0, 1), (0, 2)], red=[(1, 3), (2, 3), (3, 3)], mark=(0, 3)),
                 say("left: smaller", BLUEc), say2("below: larger", REDc))
        self.nar("If the target is bigger than this value, the whole row to the left is too small, so drop the row.",
                 lambda: G.paint(red=[(0, j) for j in range(4)]) + say("14 > 11: drop row 0", GRNc)() + say2("")())
        self.nar("If the target is smaller, the whole column below is too big, so drop the column.",
                 say2("smaller: drop the column", GLD))
        self.nar("Each comparison removes a full row or column, and never one that could hold the target.",
                 say("one line gone per comparison", GRNc))
        self.nar("Why not start at the top left?", [self.ask("Why not begin at top left?")])
        self.nar("There, both moves go to larger values, so a comparison could not tell us which way to go.",
                 [self.hush(), say2("top left: right and down both grow", REDc)])

    def sc03c_search2_code(self):
        title = self.title_bar("Search a 2D matrix II", "dry run and code")
        G = Grid(YOUNG, -3.3, 0.7, w=0.85)
        cp = code(["bool search(vector<vector<int>>& g, int t) {",
                   "    int r = 0, c = g[0].size() - 1;",
                   "    while (r < g.size() && c >= 0) {",
                   "        if (g[r][c] == t) return true;",
                   "        if (g[r][c] > t) c--;",
                   "        else r++;",
                   "    }",
                   "    return false;",
                   "}"], y=1.9, lh=0.45, fs=22)
        tgt = txt("target = 14", -3.3, 2.75, 28, PUR)
        say = self.talk(-3.3, -1.6, 26)
        r, c, dead, path = 0, 3, set(), []
        while r < 4 and c >= 0:
            v = YOUNG[r][c]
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
                return G.paint(red=d, gold=[(r, c)], mark=(r, c)) + [cp.show(3)] + say(f"r = {r}, c = {c}: value {v}")()
            return f

        def drop(k):
            def f():
                d = path[k + 1][3]
                v = path[k][2]
                left = v > 14
                return G.paint(red=d) + [cp.show(4 if left else 5)] + say(f"{v} {'>' if left else '<'} 14: {'c--' if left else 'r++'}", REDc)()
            return f
        self.nar("r starts at row zero and c at the last column.", [FadeIn(title), FadeIn(G.g), FadeIn(cp.g), FadeIn(tgt)], lambda: cp.show(1))
        self.nar("Eleven is smaller than fourteen, so we move down.", at(0), drop(0))
        self.nar("Twelve is also smaller, so we move down again.", at(1), drop(1))
        self.nar("Sixteen is larger, so we step left.", at(2), drop(2))
        self.nar("Nine is smaller, so we go down, and land on fourteen.", at(3), drop(3), at(4))
        self.nar("It matches, and we return true.",
                 lambda: G.paint(red=path[-1][3], green=[(path[-1][0], path[-1][1])]) + [cp.show(3)] + say("return true", GRNc)())
        self.nar("For an absent value, r runs past the bottom or c past the left edge, and we return false.",
                 lambda: [cp.show(7)] + say("loop ends: return false", REDc)())

    def sc03d_search2_edges(self):
        title = self.title_bar("Search a 2D matrix II", "edge cases and cost")
        rows = self.cases([
            (small([[0]]), "One cell: compare once"),
            (small([[0] * 6]), "One row: walk left, like a linear scan"),
            (small([[0] * 3] * 3, on=[(2, 2)]), "Target above the largest value: r runs off the bottom"),
        ], dy=1.2)
        cost_ = self.costs(r"O(n + m)", r"O(1)", -1.8)
        note_ = txt("If one side is tiny, binary searching the long side of each line can be faster.", 0, -2.65, 24, GOLD, 12)
        self.nar("A single cell needs one comparison.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("With one row this becomes a linear walk, which a binary search would beat.", FadeIn(rows[1]))
        self.nar("A target above the maximum only moves down until the rows run out.", FadeIn(rows[2]))
        self.nar("The walk takes at most n plus m steps and constant extra space.", FadeIn(cost_))
        self.nar("That beats searching every row when the matrix is roughly square, though not for every shape.", FadeIn(note_))

    # ---------------- peak in 2D ----------------
    def sc04a_peak(self):
        title = self.title_bar("Peak element in 2D", "the problem")
        G = Grid(HILLS, 0, 0.6, w=0.9)
        say = self.talk(0, -1.7, 28, 12)
        cost_ = tex(r"\text{test every cell against its neighbours: } O(RC)", 0, -2.65, 38, REDc, 12)
        self.nar("A peak is a cell larger than its neighbours above, below, left and right.", [FadeIn(title), FadeIn(G.g)],
                 lambda: G.paint(green=[(2, 3)], gold=[(1, 3), (3, 3), (2, 2)]))
        self.nar("Outside the grid counts as minus infinity, and touching cells are never equal.",
                 say("21 beats 11, 20 and 11: a peak", GRNc))
        self.nar("Any peak is accepted, and we return its row and column.", say("return {row, column}"))
        self.nar("The simple approach tests every cell against its neighbours, costing rows times columns.",
                 FadeIn(cost_), lambda: G.paint(gold=[(0, j) for j in range(4)]), lambda: G.paint(gold=[(1, j) for j in range(4)]))

    def sc04b_peak_idea(self):
        title = self.title_bar("Peak element in 2D", "the idea")
        G = Grid(HILLS, -3.0, 0.7, w=0.9)
        col = [(i, 1) for i in range(4)]
        rightside = [(i, j) for i in range(4) for j in (2, 3)]
        say = self.talk(3.0, 1.9, 26, 5.8)
        say2 = self.talk(3.0, 0.7, 26, 5.8)
        say3 = self.talk(3.0, -0.5, 26, 5.8)
        go = arr(G.c(3, 1) + UP * 0.33 + RIGHT * 0.2, G.c(3, 2) + UP * 0.33 + LEFT * 0.2, GLD, 5, 0.16)
        self.nar("Take the middle column and find its largest value.", [FadeIn(title), FadeIn(G.g)],
                 lambda: G.paint(blue=col), lambda: G.paint(blue=col, gold=[(3, 1)], mark=(3, 1)) + say("column max: 17")())
        self.nar("It already beats its neighbours above and below, since it is the biggest in the column.",
                 say2("up and down are no problem", GRNc))
        self.nar("Only left and right remain. If the right neighbour is larger, go to the right side.",
                 lambda: [Create(go)] + G.paint(blue=col, gold=[(3, 1), (3, 2)], mark=(3, 1)) + say("19 > 17: go right", GLD)(), say2("left is 16 < 17, so only right", GLD))
        self.nar("Why must a peak be there?", self.ask("Could the right side have no peak?", "doubtful"))
        self.nar("From nineteen, keep stepping to a larger neighbour. The values rise, so the walk must stop.",
                 self.hush(), say2("each step goes higher: no repeats", GRNc))
        self.nar("It can never cross back, because every value in the middle column is at most seventeen.",
                 say3("the walk stays right of column 1", GRNc), lambda: G.paint(red=col + [(i, 0) for i in range(4)], gold=[(3, 2)]))
        self.nar("So the right side holds a peak. The left case is the mirror image.",
                 lambda: [FadeOut(go)] + G.paint(green=rightside) + say("keep columns 2 and 3")(), say3("left side: mirror image", GRNc))
        self.nar("If neither side is larger, the column maximum is itself a peak.", say2("no larger neighbour: done", GRNc))

    def sc04c_peak_code(self):
        title = self.title_bar("Peak element in 2D", "dry run and code")
        G = Grid(HILLS, -3.3, 1.0, w=0.85)
        cp = code(["pair<int,int> peak(vector<vector<int>>& g) {",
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
                   "}"], y=2.55, lh=0.37)
        say = self.talk(-3.3, -1.25, 24)
        st = self.talk(-3.3, -1.85, 24)

        def dead(k):
            return [(i, j) for i in range(4) for j in range(k)]

        def column(c, d):
            return lambda: G.paint(red=dead(d), blue=[(i, c) for i in range(4)]) + [cp.show(4)] + say(f"lo = {d}, hi = 3: column c = {c}")() + st("")()

        def top(c, r, d):
            return lambda: G.paint(red=dead(d), blue=[(i, c) for i in range(4)], gold=[(r, c)], mark=(r, c)) + [cp.show(6)] + st(f"column max {HILLS[r][c]} in row {r}")()
        self.nar("The columns are what we binary search over.", [FadeIn(title), FadeIn(G.g), FadeIn(cp.g)], lambda: cp.show(2))
        self.nar("lo is zero and hi is three, so the middle column is one.", column(1, 0))
        self.nar("Scanning it from top to bottom finds seventeen in row three.", lambda: cp.show(5), top(1, 3, 0))
        self.nar("Its right neighbour, nineteen, is larger, so lo becomes two.",
                 lambda: [cp.show(7)] + st("19 > 17", GLD)(), lambda: [cp.show(8)] + G.paint(red=dead(2)))
        self.nar("The middle column is now two, and its maximum is nineteen.", column(2, 2), top(2, 3, 2))
        self.nar("The right neighbour, twenty, is larger again, so lo becomes three.",
                 lambda: [cp.show(7)] + st("20 > 19", GLD)(), lambda: [cp.show(8)] + G.paint(red=dead(3)))
        self.nar("Column three has its maximum, twenty one, in row two.", column(3, 3), top(3, 2, 3))
        self.nar("There is no column to the right, and eleven on the left is smaller.",
                 lambda: [cp.show(7)] + st("c + 1 = w: skip")(), lambda: [cp.show(9)] + st("11 > 21 is false", REDc)())
        self.nar("So we return row two, column three.",
                 lambda: [cp.show(11)] + G.paint(red=dead(3), green=[(2, 3)]) + say("return {2, 3}", GRNc)() + st("the value is 21", GRNc)())

    def sc04d_peak_edges(self):
        title = self.title_bar("Peak element in 2D", "edge cases and cost")
        rows = self.cases([
            (small([[0]], on=[(0, 0)]), "One cell: it is the peak"),
            (small([[0] * 5], on=[(0, 2)]), "One row: this is the 1D peak search"),
            (small([[0]] * 4, on=[(2, 0)]), "One column: the column maximum is returned at once"),
            (small([[0] * 3] * 3), "Equal neighbours: the strict peak guarantee is lost"),
        ])
        cost_ = self.costs(r"O(R \log C)", r"O(1)", -2.7)
        self.nar("A single cell is returned immediately.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("With one row it turns into the one dimensional slope search.", FadeIn(rows[1]))
        self.nar("With one column, the largest value is the peak.", FadeIn(rows[2]))
        self.nar("The problem must promise that neighbours differ.", FadeIn(rows[3]))
        self.nar("Each round costs one column scan of R cells, over log C rounds, with constant extra space.", FadeIn(cost_))

    # ---------------- median ----------------
    def sc05a_median(self):
        title = self.title_bar("Median of a row-wise sorted matrix", "the problem")
        G = Grid(MED, 0, 0.9, w=0.85)
        A = AV(list(range(1, 10)), cx=0, y=-1.3, w=0.72, fs=26, idx=False)
        cost_ = tex(r"\text{collect and sort: } O(RC \log RC) \text{ time, } O(RC) \text{ space}", 0, -2.6, 38, REDc, 12)
        self.nar("Each row is sorted, the columns are not, and the number of cells is odd.", [FadeIn(title), FadeIn(G.g)])
        self.nar("We want the median: the middle value if all cells were sorted.",
                 lambda: G.paint(gold=[(0, 0), (0, 1), (0, 2)]))
        self.nar("The simple approach copies every cell into one array and sorts it.",
                 lambda: [TransformFromCopy(G.t[i][j], A.t[MED[i][j] - 1]) for i in range(3) for j in range(3)] + [FadeIn(VGroup(*A.r))])
        self.nar("The fifth of the nine values is five.", [A.r[4].animate.set_fill(GRNc, 0.6)])
        self.nar("That works, but it costs memory for every cell and a full sort.", FadeIn(cost_))

    def sc05b_median_idea(self):
        title = self.title_bar("Median of a row-wise sorted matrix", "the idea")
        G = Grid(MED, -3.5, 1.0, w=0.85)
        table = VGroup(*[Text(s, font_size=28).move_to(P2(2.9, 2.4 - 0.55 * k), aligned_edge=ORIGIN) for k, s in enumerate(
            ["value v : cells at most v", "v = 3 : 3", "v = 4 : 4", "v = 5 : 5", "v = 6 : 6"])])
        need = tex(r"\text{need more than } \lfloor 9/2 \rfloor = 4", 0, -0.9, 40, PUR, 10)
        say = self.talk(0, -1.7, 28, 12)
        say2 = self.talk(0, -2.5, 28, 12)
        self.nar("Instead of searching positions, search the values themselves.", [FadeIn(title), FadeIn(G.g)],
                 say("values lie between the smallest and largest cell"))
        self.nar("For a candidate value v, count how many cells are at most v.", FadeIn(table[0]), FadeIn(table[1]), FadeIn(table[2]))
        self.nar("The count only grows as v grows, so it can be binary searched.", FadeIn(table[3]), FadeIn(table[4]))
        self.nar("The median is the smallest v with more than half the cells at or below it.",
                 FadeIn(need), [table[3].animate.set_color(GRNc), say2("first v with count 5 is v = 5", GRNc)])
        self.nar("Could that v be a number which is not in the matrix?", [self.ask("Is the answer a real cell?", "surprised")])
        self.nar("No. The count only jumps at values that are present, so the first v to cross half is one of them.",
                 self.hush(), say("the count changes only at stored values", GRNc))
        self.nar("Each row is sorted, so an upper bound counts its cells at most v in log time.",
                 lambda: G.paint(gold=[(0, 0), (1, 0), (2, 0), (2, 1)]) + say2("v = 4: rows give 1 + 1 + 2")())

    def sc05c_median_code(self):
        title = self.title_bar("Median of a row-wise sorted matrix", "dry run and code")
        G = Grid(MED, -4.5, 1.35, w=0.82)
        cp = code(["int median(vector<vector<int>>& g) {",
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
                   "}"], y=2.65, lh=0.34)
        X = lambda v: -5.6 + (v - 1) * 0.575
        line = Line(P2(X(1), -1.15), P2(X(9), -1.15), color=GREY_B, stroke_width=4)
        nums = VGroup(*[Text(str(v), font_size=22).move_to(P2(X(v), -1.55)) for v in range(1, 10)])

        def band(a, b):
            return Rectangle(width=max(X(b) - X(a), 0.16), height=0.34, stroke_width=0).set_fill(BLUEc, 0.55).move_to(P2((X(a) + X(b)) / 2, -1.15))
        win = band(1, 9)
        mk = Triangle(color=GLD).set_fill(GLD, 1).scale(0.13).rotate(PI).move_to(P2(X(5), -0.78))
        cur = [None]
        say = self.talk(-3.3, -2.7, 24)

        def count(v):
            def f():
                c = [bisect.bisect_right(row, v) for row in MED]
                under = [(i, j) for i in range(3) for j in range(3) if MED[i][j] <= v]
                labs = VGroup(*[Text(f"{c[i]}", font_size=28, color=GLD).move_to(G.c(i, 2) + RIGHT * 0.75) for i in range(3)])
                out = G.paint(gold=under) + [mk.animate.set_x(X(v)), cp.show(10)] + say(f"mid = {v}: {' + '.join(map(str, c))} = {sum(c)}")()
                if cur[0] is not None:
                    out.append(FadeOut(cur[0]))
                cur[0] = labs
                return out + [FadeIn(labs)]
            return f

        def move(a, b, small_):
            return lambda: [Transform(win, band(a, b)), cp.show(12 if small_ else 13)]
        self.nar("First find the value range: the smallest first element and the largest last element.",
                 [FadeIn(title), FadeIn(G.g), FadeIn(cp.g)], lambda: cp.show(4), lambda: [cp.show(5), Create(line), FadeIn(nums), FadeIn(win)])
        self.nar("Here lo is one and hi is nine.", say("lo = 1, hi = 9"))
        self.nar("Mid is five. The rows have two, one and two cells at most five.", [FadeIn(mk), cp.show(8)], count(5))
        self.nar("Five cells is more than four, so hi becomes five.", say("5 > 4: hi = 5", GRNc), move(1, 5, False))
        self.nar("Mid is three, and only three cells are at most three, so lo becomes four.", count(3), move(4, 5, True))
        self.nar("Mid is four, and four cells are still not more than half, so lo becomes five.", count(4), move(5, 5, True))
        self.nar("lo equals hi, and the median is five.",
                 lambda: [cp.show(15), mk.animate.set_x(X(5))] + G.paint(green=[(0, 1)]) + say("return 5", GRNc)())

    def sc05d_median_edges(self):
        title = self.title_bar("Median of a row-wise sorted matrix", "edge cases and cost")
        rows = self.cases([
            (small([[0]], on=[(0, 0)]), "One cell: lo = hi, the loop never runs"),
            (small([[0] * 5], on=[(0, 2)]), "One row: the answer is its middle element"),
            (mini([2, 2, 2], green=(0, 1, 2)), "All equal: lo = hi from the start"),
            (mini([-9, 9], red=(0, 1), w=0.6), "Huge ranges: hi - lo can overflow an int, so use long long"),
        ])
        cost_ = self.costs(r"O(R \log C \cdot \log V)", r"O(1)", -2.7)
        vnote = txt("V = largest value minus smallest value", 0, -3.35, 22, GREY_B, 10)
        self.nar("With one cell the loop is skipped.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("With one row it finds the middle element.", FadeIn(rows[1]))
        self.nar("When all values are equal, that value is the median.", FadeIn(rows[2]))
        self.nar("If values span nearly the whole int range, the subtraction needs a wider type.", FadeIn(rows[3]))
        self.nar("Each of the log V steps does one upper bound per row, with constant extra space.", FadeIn(cost_), FadeIn(vnote))

    def sc90_recap(self):
        title = self.title_bar("Recap")
        z = [[0] * 4 for _ in range(3)]
        rows = self.recap_rows([
            (small(z, on=[(0, 2), (0, 3), (1, 1), (1, 2), (1, 3), (2, 3)]), "Most ones: one lower bound per row"),
            (small([[0] * 8], on=[(0, j) for j in range(4, 8)]), "Chained rows flatten into one sorted array"),
            (small(z, on=[(0, 3), (0, 2), (1, 2), (1, 1), (2, 1)]), "Sorted rows and columns: staircase walk"),
            (small(z, on=[(0, 1), (1, 1), (2, 1)]), "Peak: climb from the column maximum"),
            (small([[0] * 3 for _ in range(3)], on=[(1, 1)]), "Median: binary search on the value"),
        ])
        self.nar("To recap.", FadeIn(title))
        self.nar("Count ones with a lower bound per row.", FadeIn(rows[0]))
        self.nar("A fully chained matrix flattens into one array.", FadeIn(rows[1]))
        self.nar("A staircase walk handles sorted rows and columns.", FadeIn(rows[2]))
        self.nar("Climbing through the column maximum finds a peak.", FadeIn(rows[3]))
        self.nar("A median can be searched by value.", FadeIn(rows[4]))

    def sc99_end(self):
        self.end_card("DSA 5.0", "Strings: basics and easy problems")
