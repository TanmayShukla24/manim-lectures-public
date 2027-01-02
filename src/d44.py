from dsa_up_l import *

INF = 10 ** 9


class Cut:
    """a sorted array with a movable cut; index i means i values on the left side"""
    def __init__(s, vals, y, name, w=0.7, x0=-5.9):
        s.v, s.y, s.w, s.x0 = vals, y, w, x0
        cx = x0 + len(vals) * w / 2
        s.A = AV(vals, cx=cx, y=y, w=w, fs=28, idx=False)
        s.name = Text(name, font_size=28, color=BLUEc).move_to(P2(x0 - 0.45, y))
        s.line = Line(P2(x0, y - 0.55), P2(x0, y + 0.55), color=GLD, stroke_width=8)
        s.g = VGroup(s.A.g, s.name)

    def cut(s, i, bad=False):
        col = REDc if bad else GLD
        out = [s.line.animate.set_x(s.x0 + i * s.w).set_color(col)]
        for k in range(len(s.v)):
            out.append(s.A.r[k].animate.set_fill(col if k < i else BG, 0.35 if k < i else 1))
        return out

    def near(s, i):
        """outline the two values that touch the cut"""
        out = []
        for k in range(len(s.v)):
            on = k in (i - 1, i)
            out.append(s.A.r[k].animate.set_stroke(GRNc if on else GREY_B, 7 if on else 3))
        return out


def val(v):
    return "-inf" if v == -INF else ("inf" if v == INF else str(v))


def four(a, b, i, j):
    return (a[i - 1] if i else -INF, a[i] if i < len(a) else INF,
            b[j - 1] if j else -INF, b[j] if j < len(b) else INF)


def checks(a, b, i, j, pos):
    l1, r1, l2, r2 = four(a, b, i, j)

    def one(l, r, ln, rn, dy):
        ok = l <= r
        t = f"{ln} = {val(l)}  {'<=' if ok else '>'}  {rn} = {val(r)}"
        return Text(t, font_size=26, color=GRNc if ok else REDc).move_to(pos + DOWN * dy)
    return VGroup(one(l1, r2, "left a", "right b", 0), one(l2, r1, "left b", "right a", 0.48))


SETUP_MED = ["double median(vector<int>& a,",
             "              vector<int>& b) {",
             "    if (a.size() > b.size())",
             "        return median(b, a);",
             "    int n = a.size(), m = b.size();",
             "    int half = (n + m + 1) / 2;",
             "    int lo = 0, hi = n;"]
LOOP_MED = ["while (lo <= hi) {",
            "    int i = (lo + hi) / 2;",
            "    int j = half - i;",
            "    int l1 = i > 0 ? a[i-1] : INT_MIN;",
            "    int r1 = i < n ? a[i] : INT_MAX;",
            "    int l2 = j > 0 ? b[j-1] : INT_MIN;",
            "    int r2 = j < m ? b[j] : INT_MAX;",
            "    if (l1 > r2) hi = i - 1;",
            "    else if (l2 > r1) lo = i + 1;",
            "    else if ((n + m) % 2)",
            "        return max(l1, l2);",
            "    else return (max(l1, l2)",
            "        + (double)min(r1, r2)) / 2;",
            "}",
            "return 0;  // never reached",
            "}"]
SETUP_KTH = ["int kth(vector<int>& a,",
             "        vector<int>& b, int k) {",
             "    if (a.size() > b.size())",
             "        return kth(b, a, k);",
             "    int n = a.size(), m = b.size();",
             "    int lo = max(0, k - m);",
             "    int hi = min(k, n);"]
LOOP_KTH = ["while (lo <= hi) {",
            "    int i = (lo + hi) / 2;",
            "    int j = k - i;",
            "    int l1 = i > 0 ? a[i-1] : INT_MIN;",
            "    int r1 = i < n ? a[i] : INT_MAX;",
            "    int l2 = j > 0 ? b[j-1] : INT_MIN;",
            "    int r2 = j < m ? b[j] : INT_MAX;",
            "    if (l1 > r2) hi = i - 1;",
            "    else if (l2 > r1) lo = i + 1;",
            "    else return max(l1, l2);",
            "}",
            "return -1;  // never reached",
            "}"]


def setup_panel(lines):
    return CP(lines, 0.3, 2.3, fs=24, lh=0.46, w=6.6)


def loop_panel(lines):
    return CP(lines, 0.3, 2.9, fs=22, lh=0.38, w=6.6)


class D44(Talk):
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

    # ---------------------------------------------------------------- median
    def sc01_median(self):
        title = self.title_bar("Median of two sorted arrays")
        a, b = [7, 12, 14, 15], [1, 2, 3, 4, 9, 11]
        A, B = Cut(a, 2.2, "a"), Cut(b, 0.85, "b")
        merged = sorted(a + b)
        assert merged == [1, 2, 3, 4, 7, 9, 11, 12, 14, 15]
        M = AV(merged, cx=0, y=-0.8, w=0.72, fs=28, idx=False)
        ml = tx("all ten values together, sorted", 0, -0.1, 24, GREY_B)
        mid = tx("median = (7 + 9) / 2 = 8", 0, -1.9, 34, GRNc)
        odd = tx("odd count: the middle value", 2.9, 1.9, 24, GREY_B, w=6.4)
        even = tx("even count: average the middle two", 2.9, 1.3, 24, GREY_B, w=6.4)
        self.nar("We are given two arrays, each already sorted, and we want the median of all their values.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(B.g)])
        self.nar("The median is the middle value when everything is written in order.",
                 lambda: [FadeIn(M.g), FadeIn(ml)], lambda: FadeIn(odd))
        self.nar("Here there are ten values, so we average the fifth and the sixth, and get eight.",
                 lambda: [FadeIn(even), box(M, 4, GRNc), box(M, 5, GRNc)], lambda: FadeIn(mid))
        walk = mono("while (count <= middle) take the smaller front", 0, -2.5, 24, REDc)
        c1 = cost("time", r"O(n+m)", REDc, P2(-2.0, -3.25), 40)
        c2 = cost("two million values", r"\approx 10^6 \text{ steps}", REDc, P2(2.6, -3.25), 38)
        self.nar("The simple way is to merge the arrays, as in merge sort, until we reach the middle.",
                 lambda: [FadeOut(odd), FadeOut(even), FadeIn(walk), *[plain(M, k) for k in (4, 5)]],
                 *[lambda k=k: box(M, k, REDc) for k in range(6)])
        self.nar("That walks through about half of all values, one at a time.",
                 lambda: FadeIn(c1), lambda: FadeIn(c2))
        self.nar("The arrays are sorted, and we are ignoring most of that order.",
                 lambda: [FadeOut(c1), FadeOut(c2), *self.ask("Can we avoid walking?")()])
        self.nar("We can, because we never need the merged list, only the boundary in its middle.",
                 self.hush(), lambda: [FadeOut(walk),
                                       *[box(M, k, GLD) for k in range(5)], plain(M, 5)])

    def sc01b_idea(self):
        title = self.title_bar("The idea: choose where to cut")
        a, b = [7, 12, 14, 15], [1, 2, 3, 4, 9, 11]
        A, B = Cut(a, 2.2, "a"), Cut(b, 0.85, "b")
        head = tx("left part: 5 values", 3.4, 2.2, 30, GLD)
        eq = mt(r"i + j = \text{half} = \frac{n+m+1}{2} = 5", 3.4, 1.1, 40, w=6.2)
        self.nar("Split all values into a left half and a right half, with five values on the left.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(B.g)], lambda: FadeIn(head))
        self.nar("The left half takes the first i values of a, and the first j values of b.",
                 lambda: [FadeIn(A.line), FadeIn(B.line)], lambda: A.cut(2) + B.cut(3))
        self.nar("Since i plus j must be five, choosing i fixes j.",
                 lambda: FadeIn(eq), lambda: A.cut(3) + B.cut(2), lambda: A.cut(1) + B.cut(4))
        nm = VGroup(tx("left a", -5.2, -0.2, 24, GRNc), tx("right a", -3.6, -0.2, 24, GRNc),
                    tx("left b", -2.0, -0.2, 24, GRNc), tx("right b", -0.4, -0.2, 24, GRNc))
        vs = VGroup(*[tx(s, x, -0.65, 32) for s, x in zip(["7", "12", "4", "9"], [-5.2, -3.6, -2.0, -0.4])])
        cross = checks(a, b, 1, 4, P2(-3.0, -1.45))
        self.nar("Only four values touch the cuts, one on each side of each cut.",
                 lambda: A.near(1) + B.near(4), lambda: [FadeIn(nm), FadeIn(vs)])
        why = VGroup(tx("inside one array:", 3.4, -0.25, 26, GREY_B),
                     mt(r"\text{left a}\le\text{right a}", 3.4, -0.85, 34, BLUEc),
                     mt(r"\text{left b}\le\text{right b}", 3.4, -1.45, 34, BLUEc))
        self.nar("Inside one array the left value can never exceed the right value, because the array is sorted.",
                 lambda: FadeIn(why))
        self.nar("So the cut is correct exactly when each left value is no larger than the other right value.",
                 lambda: FadeIn(cross))
        both = tx("then every left value <= every right value", -3.0, -2.45, 26, GRNc, w=6.6)
        self.nar("Then every value on the left is at most every value on the right.",
                 lambda: FadeIn(both))
        self.nar("Here seven is at most nine, and four is at most twelve, so this cut is correct.",
                 lambda: [box(A.A, 0, GRNc), *[box(B.A, k, GRNc) for k in range(4)]])

    def sc01c_search(self):
        title = self.title_bar("Why we can binary search on i")
        xs = [-4.4 + 2.2 * i for i in range(5)]
        row = VGroup(*[cell(i, x, 1.5, 1.2, GREY_B, None, 40) for i, x in enumerate(xs)])
        lab = tx("i = how many values come from a", 0, 2.6, 28, BLUEc)
        tags = ["left b > right a", "correct", "left a > right b", "left a > right b", "left a > right b"]
        cols = [REDc, GRNc, REDc, REDc, REDc]
        tg = VGroup(*[tx(s, x, 0.55, 20, c, w=2.05) for s, x, c in zip(tags, xs, cols)])
        big = tx("too few from a  |  correct  |  too many from a", 0, -0.2, 28, GLD)
        self.nar("Now look at every possible i, from zero to the length of a.",
                 [FadeIn(title), FadeIn(row), FadeIn(lab)])
        self.nar("If left a is larger than right b, we took too many values from a.",
                 lambda: [FadeIn(tg[2]), row[2][0].animate.set_fill(REDc, 0.4)])
        self.nar("A larger i makes left a even larger and right b even smaller, so it also fails.",
                 lambda: [FadeIn(tg[3]), row[3][0].animate.set_fill(REDc, 0.4)],
                 lambda: [FadeIn(tg[4]), row[4][0].animate.set_fill(REDc, 0.4)])
        self.nar("In the same way, if left b is larger than right a, every smaller i also fails.",
                 lambda: [FadeIn(tg[0]), row[0][0].animate.set_fill(REDc, 0.4)],
                 lambda: [FadeIn(tg[1]), row[1][0].animate.set_fill(GRNc, 0.5)])
        self.nar("So the answers go too few, then correct, then too many, and binary search fits.",
                 lambda: FadeIn(big))
        proof = mt(r"\text{left a} > \text{right b} \ge \text{left b} > \text{right a} \ge \text{left a}", 0, -1.4, 38, REDc)
        self.nar("What if both checks failed at once?",
                 self.ask("Which way would we move then?", "doubtful"))
        self.nar("It cannot happen, because the four values would then give left a larger than itself.",
                 lambda: FadeIn(proof))
        self.nar("So at every step there is one clear direction.", self.hush())

    def sc01d_setup(self):
        title = self.title_bar("Code: setting up")
        cp = setup_panel(SETUP_MED + [""])
        A, B = Cut([7, 12, 14, 15], 2.2, "a"), Cut([1, 2, 3, 4, 9, 11], 0.85, "b")
        say = self.swapper(P2(-3.3, -0.5), 28)
        info = self.swapper(P2(-3.3, -1.3), 28)
        self.nar("First we make sure a is the shorter array, by swapping the two if needed.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(B.g), FadeIn(cp.g)],
                 lambda: [cp.show(2), *say("n = 4, m = 6, no swap needed", GREY_B)()])
        self.nar("This keeps the search short, and it also keeps j inside b.",
                 lambda: cp.show(3), info("0 <= half - i <= m for every i from 0 to n", GRNc))
        self.nar("The left half has half of the total, rounded up, here five values.",
                 lambda: cp.show(5), say("half = (4 + 6 + 1) / 2 = 5"))
        self.nar("The number taken from a can be anything from zero to four.",
                 lambda: cp.show(6), info("lo = 0, hi = 4"))
        self.nar("Why search the shorter array?",
                 self.ask("What if a were the longer one?"))
        self.nar("Then half minus i could be negative or beyond the end of b, and reading b would be invalid.",
                 say("j could fall outside b: invalid reads", REDc))
        self.nar("Swapping once at the start removes that danger.", self.hush())

    def trace(self, a, b, lines):
        """the shared stage of a dry run: arrays, loop code and changing text"""
        A, B = Cut(a, 2.2, "a"), Cut(b, 0.85, "b")
        cp = loop_panel(lines)
        vars_ = self.swapper(P2(-3.3, -0.15), 28)
        nums = self.swapper(P2(-3.3, -0.75), 24, 6.6)
        verdict = self.swapper(P2(-3.3, -2.35), 28)
        cur = [None]

        def check(i, j):
            def f():
                new = checks(a, b, i, j, P2(-3.3, -1.35)) if i is not None else VGroup(Dot(P2(-3.3, -1.35), radius=0.001).set_opacity(0))
                old, cur[0] = cur[0], new
                return ([FadeOut(old)] if old is not None else []) + [FadeIn(new)]
            return f
        return A, B, cp, vars_, nums, verdict, check

    def sc01e_dry(self):
        title = self.title_bar("Dry run: a = 4 values, b = 6 values")
        a, b = [7, 12, 14, 15], [1, 2, 3, 4, 9, 11]
        A, B, cp, vars_, nums, verdict, check = self.trace(a, b, LOOP_MED)
        self.nar("Now follow the loop line by line, starting with low zero and high four.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(B.g), FadeIn(cp.g)],
                 lambda: [cp.show(0), *vars_("lo = 0   hi = 4")()])
        self.nar("The middle i is two, so j is five minus two, which is three.",
                 lambda: [cp.show(1), FadeIn(A.line), FadeIn(B.line), *vars_("lo = 0   hi = 4   i = 2   j = 3")()],
                 lambda: [cp.show(2), *A.cut(2), *B.cut(3)])
        self.nar("The four neighbours are twelve, fourteen, three and four.",
                 lambda: [cp.show(3), *A.near(2), *B.near(3)],
                 lambda: [cp.show(6), *nums("left a 12   right a 14   left b 3   right b 4", GREY_B)()])
        self.nar("Left a is twelve, which is larger than right b, four, so we took too many from a.",
                 lambda: [cp.show(7), *check(2, 3)()],
                 lambda: A.cut(2, True) + verdict("too many from a: hi = i - 1", REDc)())
        self.nar("High becomes one, and every cut with two or more values from a is gone.",
                 lambda: [*vars_("lo = 0   hi = 1")(), *verdict("")()])
        self.nar("Next, i is zero and j is five.",
                 lambda: [cp.show(1), *check(None, None)(), *nums("")(), *vars_("lo = 0   hi = 1   i = 0   j = 5")(), *A.cut(0), *B.cut(5)])
        self.nar("Nothing comes from a, so left a is minus infinity, a value that never breaks a check.",
                 lambda: [cp.show(3), *A.near(0), *B.near(5)],
                 lambda: [cp.show(6), *nums("left a -inf   right a 7   left b 9   right b 11", GREY_B)()])
        self.nar("This time nine, from b, is larger than seven, from a, so we took too few from a.",
                 lambda: [cp.show(8), *check(0, 5)()],
                 lambda: B.cut(5, True) + verdict("too few from a: lo = i + 1", REDc)())
        self.nar("Low becomes one.",
                 lambda: [*vars_("lo = 1   hi = 1")(), *verdict("")()])
        self.nar("Now i is one and j is four, and the neighbours are seven, twelve, four and nine.",
                 lambda: [cp.show(1), *check(None, None)(), *vars_("lo = 1   hi = 1   i = 1   j = 4")(), *A.cut(1), *B.cut(4)],
                 lambda: [cp.show(3), *A.near(1), *B.near(4), *nums("left a 7   right a 12   left b 4   right b 9", GREY_B)()])
        self.nar("Both checks pass, so this cut is correct.",
                 lambda: [cp.show(7), *check(1, 4)()])
        self.nar("The count is even, so we average the largest left value, seven, and the smallest right value, nine.",
                 lambda: [cp.show(11), *verdict("(max(7, 4) + min(12, 9)) / 2", GLD)()],
                 lambda: cp.show(12))
        self.nar("The median is eight, which matches the merged list, after only three cuts.",
                 verdict("median = (7 + 9) / 2 = 8", GRNc))
        self.nar("Why the largest of the left values?",
                 self.ask("Why max, then min?"))
        self.nar("The median sits at the border, so we need the last value before it and the first value after it.",
                 still())
        self.nar("The last left value is the larger of the two, and the first right value is the smaller.",
                 self.hush())

    def sc01f_edges(self):
        title = self.title_bar("Edge cases and cost")

        def row(y, head, x, z, i, j, result, col=GRNc):
            h = tx(head, -4.7, y, 24, BLUEc, w=3.6)
            ca = cells(x if x else [" "], -1.5, y + 0.28, 0.46, GREY_B, {k: GLD for k in range(i)}, 20)
            cb = cells(z, -1.5, y - 0.28, 0.46, GREY_B, {k: GLD for k in range(j)}, 20)
            r = tx(result, 3.6, y, 26, col, w=6.0)
            return VGroup(h, ca, cb, r)
        rows = [row(2.3, "odd total", [7, 12, 14], [1, 2, 3, 4, 9, 11], 1, 4, "largest left value: 7"),
                row(0.9, "a is empty", [], [1, 2, 3], 0, 2, "i = 0, j = 2: median 2"),
                row(-0.5, "a entirely smaller", [1, 2], [3, 4], 2, 0, "(2 + 3) / 2 = 2.5"),
                row(-1.9, "many equal values", [5, 5], [5, 5, 5], 1, 2, "5 <= 5 passes: median 5")]
        self.nar("With an odd total, for example nine values, we return just the largest left value, here seven.",
                 [FadeIn(title), FadeIn(rows[0])])
        self.nar("If a is empty, i can only be zero, and the answer comes straight from b.",
                 lambda: FadeIn(rows[1]))
        self.nar("If all of a is smaller than all of b, the cut takes all of a, and right a is infinity.",
                 lambda: FadeIn(rows[2]))
        self.nar("Equal values are fine, because the checks allow equality.",
                 lambda: FadeIn(rows[3]))
        c = VGroup(cost("time", r"O(\log \min(n, m))", GRNc, P2(-2.6, -3.15), 38),
                   cost("extra memory", r"O(1)", GRNc, P2(2.9, -3.15), 38))
        self.nar("The time is the logarithm of the shorter length, and the extra memory is constant.",
                 lambda: FadeIn(c))
        self.nar("Both arrays empty has no median, so we assume there is at least one value.", still())

    # ---------------------------------------------------------------- kth
    def sc02_kth(self):
        title = self.title_bar("Kth element of two sorted arrays")
        a, b = [1, 8, 10, 13], [2, 3, 4, 6, 7, 9]
        A, B = Cut(a, 2.2, "a"), Cut(b, 0.85, "b")
        merged = sorted(a + b)
        assert merged[4] == 6 and merged[7] == 9
        M = AV(merged, cx=0, y=-0.8, w=0.72, fs=28, idx=False)
        k = tx("k = 5: the 5th smallest value", 3.4, 1.6, 30, PUR, w=6.2)
        self.nar("The second problem asks for the kth smallest value of the two arrays together.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(B.g)], lambda: FadeIn(k))
        self.nar("For k equal to five, merging shows that the answer is six.",
                 lambda: FadeIn(M.g), *[lambda i=i: box(M, i, REDc) for i in range(4)], lambda: box(M, 4, GRNc))
        c1 = cost("merge up to k", r"O(k)", REDc, P2(0, -2.0), 40)
        self.nar("Merging until the kth value costs order k, which can be as large as n plus m.",
                 lambda: FadeIn(c1))
        idea = tx("same cut, but the left part has exactly k values", 0, -3.0, 28, GLD)
        self.nar("It is the same cut as before, except that the left part now has exactly k values.",
                 lambda: FadeIn(idea), lambda: [FadeIn(A.line), FadeIn(B.line), *A.cut(1), *B.cut(4)])
        self.nar("Once the cut is correct, the kth value is simply the largest value on the left.",
                 lambda: A.near(1) + B.near(4))

    def sc02b_range(self):
        title = self.title_bar("Which values of i are allowed?")
        a, b = [1, 8, 10, 13], [2, 3, 4, 6, 7, 9]
        A, B = Cut(a, 2.2, "a"), Cut(b, 0.85, "b")
        cp = setup_panel(SETUP_KTH + [""])
        lo = self.swapper(P2(-3.3, -0.35), 30)
        hi = self.swapper(P2(-3.3, -1.15), 30)
        why = self.swapper(P2(-3.3, -2.0), 26)
        self.nar("We again search on i, the count taken from the shorter array a.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(B.g), FadeIn(cp.g)],
                 lambda: [cp.show(3), FadeIn(A.line), FadeIn(B.line)])
        self.nar("Now i cannot exceed n, and it cannot exceed k either.",
                 lambda: [cp.show(6), *hi("hi = min(k, n) = min(5, 4) = 4", BLUEc)()],
                 lambda: A.cut(4) + B.cut(1))
        self.nar("And b can supply at most m values, so a must supply at least k minus m.",
                 lambda: [cp.show(5), *lo("lo = max(0, k - m) = max(0, -1) = 0", BLUEc)()],
                 lambda: A.cut(0) + B.cut(5))
        self.nar("What happens when k is larger than b?",
                 self.ask("Can lo be above zero?"))
        self.nar("With k equal to eight, b has only six values, so a must give at least two.",
                 lambda: [*lo("k = 8:  lo = max(0, 8 - 6) = 2", GLD)(), *hi("hi = min(8, 4) = 4", GLD)(), *A.cut(2), *B.cut(6)])
        self.nar("Those limits keep j between zero and m, so every read is valid.",
                 self.hush(), why("so 0 <= j = k - i <= m", GRNc))

    def sc02c_dry(self):
        title = self.title_bar("Dry run: k = 5")
        a, b = [1, 8, 10, 13], [2, 3, 4, 6, 7, 9]
        A, B, cp, vars_, nums, verdict, check = self.trace(a, b, LOOP_KTH)
        self.nar("We trace the search for the fifth value, with low zero and high four.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(B.g), FadeIn(cp.g)],
                 lambda: [cp.show(0), *vars_("lo = 0   hi = 4")()])
        self.nar("The middle i is two, so j is three, and the neighbours are eight, ten, four and six.",
                 lambda: [cp.show(1), FadeIn(A.line), FadeIn(B.line), *vars_("lo = 0   hi = 4   i = 2   j = 3")(), *A.cut(2), *B.cut(3)],
                 lambda: [cp.show(3), *A.near(2), *B.near(3), *nums("left a 8   right a 10   left b 4   right b 6", GREY_B)()])
        self.nar("Eight is larger than six, so a gave too many, and high becomes one.",
                 lambda: [cp.show(7), *check(2, 3)(), *A.cut(2, True)],
                 lambda: [*verdict("hi = i - 1 = 1", REDc)()])
        self.nar("Next, i is zero and j is five, and the neighbours are minus infinity, one, seven and nine.",
                 lambda: [cp.show(1), *check(None, None)(), *verdict("")(), *vars_("lo = 0   hi = 1   i = 0   j = 5")(), *A.cut(0), *B.cut(5)],
                 lambda: [cp.show(3), *A.near(0), *B.near(5), *nums("left a -inf   right a 1   left b 7   right b 9", GREY_B)()])
        self.nar("Seven is larger than one, so a gave too few, and low becomes one.",
                 lambda: [cp.show(8), *check(0, 5)(), *B.cut(5, True)],
                 lambda: [*verdict("lo = i + 1 = 1", REDc)()])
        self.nar("Now i is one and j is four, with neighbours one, eight, six and seven.",
                 lambda: [cp.show(1), *check(None, None)(), *verdict("")(), *vars_("lo = 1   hi = 1   i = 1   j = 4")(), *A.cut(1), *B.cut(4)],
                 lambda: [cp.show(3), *A.near(1), *B.near(4), *nums("left a 1   right a 8   left b 6   right b 7", GREY_B)()])
        self.nar("Both checks pass, and the larger left value is six, which is the fifth smallest.",
                 lambda: [cp.show(7), *check(1, 4)()],
                 lambda: [cp.show(9), *verdict("5th smallest = max(1, 6) = 6", GRNc)()])

    def sc02d_edges(self):
        title = self.title_bar("Edge cases and cost")
        rows = VGroup()
        data = [("k = 1", "lo = 0, hi = 1: the smaller of the two first values"),
                ("k = n + m", "every value is on the left: the overall maximum"),
                ("a is empty", "i = 0 and j = k: the answer is b[k-1]"),
                ("duplicates", "equal values pass the checks, so nothing changes")]
        for r, (h, t) in enumerate(data):
            y = 2.0 - r * 1.0
            rows.add(VGroup(bdg(h, -4.8, y, PUR, 26), tx(t, 1.4, y, 27, WHITE, w=8.6)))
        self.nar("For k equal to one, the search returns the smaller of the two first values.",
                 [FadeIn(title), FadeIn(rows[0])])
        self.nar("For k equal to n plus m, it returns the overall largest value.", lambda: FadeIn(rows[1]))
        self.nar("If one array is empty, the answer is read directly from the other.", lambda: FadeIn(rows[2]))
        self.nar("Duplicates need no special care.", lambda: FadeIn(rows[3]))
        c = VGroup(cost("time", r"O(\log \min(n, m))", GRNc, P2(-2.6, -2.6), 38),
                   cost("extra memory", r"O(1)", GRNc, P2(2.9, -2.6), 38))
        self.nar("The cost is the same as for the median, a logarithm in the shorter length.", lambda: FadeIn(c))

    def sc03_fast(self):
        title = self.title_bar("Why it is fast")
        small = mini([7, 12, 14, 15], P2(0, 1.9), w=0.75)
        big = mini([""] * 20, P2(0, 0.6), w=0.55)
        sl = Text("shorter: n", font_size=26, color=GRNc).move_to(P2(-4.2, 1.9))
        bl = Text("longer: m", font_size=26, color=GREY_B).move_to(P2(0, -0.0))
        cuts = VGroup(*[Line(P2(-1.5 + 0.75 * i, 1.45), P2(-1.5 + 0.75 * i, 2.35), color=GLD, stroke_width=6) for i in range(5)])
        c1 = tx("merging a million and a million: about 1,000,000 steps", 0, -0.9, 28, REDc)
        c2 = tx("binary search on the cut: about 20 steps", 0, -1.7, 28, GRNc)
        self.nar("We only search the positions of one cut in the shorter array.",
                 [FadeIn(title), FadeIn(small), FadeIn(big), FadeIn(sl), FadeIn(bl)], FadeIn(cuts))
        self.nar("Each round halves those positions.",
                 FadeOut(VGroup(cuts[0], cuts[1])), FadeOut(VGroup(cuts[3], cuts[4])))
        self.nar("With a million values in each array, merging needs about a million steps to reach the middle.",
                 lambda: FadeIn(c1))
        self.nar("Searching the cut needs about twenty.", lambda: FadeIn(c2))

    def sc90_recap(self):
        title = self.title_bar("Recap")

        def cutpic(vals, i):
            g = mini(vals, ORIGIN, on=tuple(range(i)), w=0.5)
            x = g[i - 1].get_right()[0] + 0.015
            return VGroup(g, Line(P2(x, -0.33), P2(x, 0.33), color=GLD, stroke_width=6))
        data = [
            (cutpic([2, 3, 6, 15], 2), "A median is a cut into two halves"),
            (VGroup(cutpic([2, 3, 6, 15], 2), cutpic([1, 3, 4, 7], 3).shift(DOWN * 0.55)), "Cut one array, the other cut is forced"),
            (mini(["<=", "", "<="], ORIGIN, green=(0, 2), w=0.62), "Compare across the cut to know which way to move"),
            (mini([""] * 5, ORIGIN, green=(4,)), "The same method finds any kth element"),
        ]
        rows = []
        for r, (pic, t) in enumerate(data):
            y = 2.0 - r * 1.2
            pic.move_to(P2(-4.3, y))
            lab = Text(t, font_size=26, color=WHITE).fit(8.2)
            lab.move_to(P2(-1.9, y), aligned_edge=LEFT)
            rows.append(VGroup(pic, lab))
        self.nar("To recap.", FadeIn(title))
        self.nar("A median is a cut into two halves.", FadeIn(rows[0]))
        self.nar("Cut one array, and the other cut is forced.", FadeIn(rows[1]))
        self.nar("Compare across the cut to know which way to move.", FadeIn(rows[2]))
        self.nar("The same method finds any kth element.", FadeIn(rows[3]))

    def sc99_end(self):
        self.end_card("DSA 4.5", "Binary search in two dimensions")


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
