from dsa_up_m import *
import math

COWS = [0, 3, 4, 7, 9, 10]
BOOKS = [25, 46, 28, 49, 24]
PCOL = [BLUEc, GRNc, GLD, PUR]


def verdict(s, ok, x, y, fs=22):
    return txt(s, x, y, fs, GRNc if ok else REDc, 6)


def greedy(books, lim):
    out, load = [[]], 0
    for i, v in enumerate(books):
        if load + v > lim:
            out.append([])
            load = 0
        out[-1].append(i)
        load += v
    return out


class Shelf:
    """books as rectangles with width by pages; paint(groups) colours each student's run"""
    def __init__(s, vals, x0, y, unit=0.033, h=0.75):
        s.vals, s.y = vals, y
        wd = [v * unit for v in vals]
        s.xs, x = [], x0
        for w in wd:
            s.xs.append(x + w / 2)
            x += w + 0.06
        s.r = [Rectangle(width=w, height=h, color=GREY_B, stroke_width=3).set_fill(BG, 1).move_to(P2(s.xs[i], y)) for i, w in enumerate(wd)]
        s.t = [Text(str(v), font_size=26).move_to(s.r[i]) for i, v in enumerate(vals)]
        s.g = VGroup(*s.r, *s.t)
        s.tags = []

    def paint(s, groups, who="S"):
        def f():
            out = [FadeOut(t) for t in s.tags]
            s.tags.clear()
            for g, idx in enumerate(groups):
                col = PCOL[g] if g < 4 else REDc
                for i in idx:
                    out.append(s.r[i].animate.set_fill(col, 0.45).set_stroke(col, 4))
                cx = (s.xs[idx[0]] + s.xs[idx[-1]]) / 2
                t = Text(f"{who}{g + 1}: {sum(s.vals[i] for i in idx)}", font_size=22, color=col).move_to(P2(cx, s.y - 0.7))
                s.tags.append(t)
                out.append(FadeIn(t))
            return out
        return f


class D43(Deep):
    def sc00_title(self):
        self.title_card("DSA 4.3", "Binary search on answers II")

    def sc00b_recap(self):
        cells_ = mini(["NO", "NO", "NO", "YES", "YES", "YES"], P2(0, 2.0), green=(3, 4, 5), w=0.85)
        sw = DashedLine(P2(0, 2.65), P2(0, 1.35), color=GLD, stroke_width=5)
        maxmin = VGroup(badge("maximise the minimum", BLUEc, fs=30), badge("minimise the maximum", PUR, fs=30)).arrange(RIGHT, buff=1.0).move_to(P2(0, -1.0))
        dots = VGroup(*[Dot(P2(-4.8 + x * 0.42, -2.2), radius=0.14, color=BLUEc) for x in (0, 3, 7)])
        ln = Line(P2(-4.9, -2.45), P2(-1.7, -2.45), color=GREY_B)
        blocks = VGroup(*[Rectangle(width=w, height=0.5, color=PUR).set_fill(PUR, 0.35) for w in (0.9, 1.1, 0.8)]).arrange(RIGHT, buff=0.08).move_to(P2(3.0, -2.25))
        self.nar("Last time we searched over answers with a test that switches once.", FadeIn(cells_), Create(sw))
        self.nar("Today we meet its famous patterns, maximising a minimum and minimising a maximum.",
                 FadeIn(maxmin), [FadeIn(dots), FadeIn(ln)], FadeIn(blocks))

    # ---------------- kth missing ----------------
    def numline(self, y, gone, top=11):
        sq = VGroup(*[Square(0.45, color=GREY_B, stroke_width=2).set_fill(BG, 1).move_to(P2(-2.75 + (v - 1) * 0.55, y)) for v in range(1, top + 1)])
        lb = VGroup(*[Text(str(v), font_size=20).move_to(sq[v - 1]) for v in range(1, top + 1)])
        return sq, lb

    def sc01a_kth(self):
        title = self.title_bar("Kth missing positive number", "the problem")
        a = [2, 3, 4, 7, 11]
        A = AV(a, cx=0, y=1.6, w=1.0, fs=32)
        gone = [1, 5, 6, 8, 9]
        sq, lb = self.numline(-0.2, gone)
        ask = txt("k = 5: find the 5th missing positive number", 0, 2.75, 28, PUR, 12)
        say = self.talk(0, -1.15, 28, 12)
        cost_ = tex(r"\text{count upward: } O(n + \text{answer})", 0, -2.15, 40, REDc, 10)

        def mark(v, k):
            return lambda: [sq[v - 1].animate.set_fill(REDc, 0.75)] + say(f"{v} is missing number {k}", REDc)()

        def skip(v):
            return lambda: [sq[v - 1].animate.set_fill(GRNc, 0.35)] + say(f"{v} is in the array", GRNc)()
        self.nar("Here is a sorted array of distinct positive integers.", [FadeIn(title), FadeIn(A.g)])
        self.nar("Given k equal to five, return the fifth positive integer that is not in the array.",
                 [FadeIn(ask), FadeIn(sq), FadeIn(lb)])
        self.nar("The simple approach counts upwards from one and skips the numbers we have.",
                 mark(1, 1), skip(2), skip(3), skip(4))
        self.nar("Five, six, eight and nine are the next missing ones, so the answer is nine.",
                 mark(5, 2), mark(6, 3), skip(7), mark(8, 4), mark(9, 5))
        self.nar("It is correct, but if k or the values are huge, we walk through every one of those numbers.",
                 FadeIn(cost_))

    def sc01b_kth_idea(self):
        title = self.title_bar("Kth missing positive number", "the idea")
        a = [2, 3, 4, 7, 11]
        A = AV(a, cx=0, y=1.5, w=1.1, fs=32)
        miss = [a[i] - i - 1 for i in range(len(a))]
        mt = [Text(str(v), font_size=32, color=GLD).move_to(A.c[i] + DOWN * 1.45) for i, v in enumerate(miss)]
        ml = txt("missing below a[i]", -5.2, 0.05, 24, GREY_B, 3.6)
        form = tex(r"\text{missing}(i) = a_i - (i + 1)", 0, 2.75, 42, GLD, 10)
        say = self.talk(0, -1.2, 28, 12)
        ans = tex(r"\text{answer} = lo + k = 4 + 5 = 9", 0, -2.4, 44, GRNc, 10)
        self.nar("Without gaps, the value at index i would be exactly i plus one.",
                 [FadeIn(title), FadeIn(A.g)], say("no gaps: 1 2 3 4 5"))
        self.nar("Whatever it exceeds that by is the count of positive numbers missing below it.",
                 FadeIn(form), [FadeIn(ml), *[FadeIn(t) for t in mt]])
        self.nar("These counts never decrease as we move right, because values grow at least as fast as indices.",
                 say("1 1 1 3 6: never decreasing", GRNc))
        self.nar("So binary search for the first index whose count reaches k, and call it lo.",
                 [A.r[4].animate.set_fill(GLD, 0.5), say("first count >= 5 is at index 4, so lo = 4")])
        self.nar("Exactly lo array values lie below the answer, so the answer is the k missing numbers plus those lo.",
                 say("lo array values + k missing values fill 1 to lo + k", GRNc), FadeIn(ans))
        self.nar("Check: nine is four array values, two, three, four and seven, plus five missing ones.",
                 [A.r[i].animate.set_fill(GRNc, 0.5) for i in range(4)])

    def sc01c_kth_code(self):
        title = self.title_bar("Kth missing positive number", "dry run and code")
        a, k = [2, 3, 4, 7, 11], 5
        W = Win(a, -3.25, 1.2, w=1.0, fs=32)
        cp = code(["int findKthPositive(vector<int>& a, int k) {",
                   "    int lo = 0, hi = a.size() - 1;",
                   "    while (lo <= hi) {",
                   "        int mid = lo + (hi - lo) / 2;",
                   "        int missing = a[mid] - mid - 1;",
                   "        if (missing < k) lo = mid + 1;",
                   "        else hi = mid - 1;",
                   "    }",
                   "    return lo + k;",
                   "}"], y=1.9, lh=0.42)
        tgt = txt("k = 5", -5.8, 2.75, 28, PUR)
        say = self.talk(-3.25, -1.85)

        def step(lo, hi, m, ln, s, col=GLD):
            return lambda: [cp.show(ln), W.mid(m)] + W.lh(lo, hi) + W.paint(lo, hi, m) + say(s, col)()
        self.nar("We search over indices zero to four.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(cp.g), FadeIn(tgt)], lambda: [cp.show(1), FadeIn(W.md.g)] + W.inp())
        self.nar("Mid is two, where three numbers are present below four, so only one is missing.",
                 step(0, 4, 2, 4, "missing = 4 - 2 - 1 = 1"))
        self.nar("One is less than five, so the answer lies further right and lo becomes three.",
                 lambda: [cp.show(5)] + W.lh(3, 4) + W.paint(3, 4))
        self.nar("Mid is three, with three missing, still too few, so lo becomes four.",
                 step(3, 4, 3, 4, "missing = 7 - 3 - 1 = 3"), lambda: [cp.show(5)] + W.lh(4, 4) + W.paint(4, 4))
        self.nar("Mid is four, with six missing, which is enough, so hi drops to three.",
                 step(4, 4, 4, 4, "missing = 11 - 4 - 1 = 6"), lambda: [cp.show(6)] + W.lh(4, 3) + W.paint(4, 3))
        self.nar("Now lo passes hi with lo equal to four, and we return four plus five, which is nine.",
                 lambda: [cp.show(8), FadeOut(W.md.g)] + say("return lo + k = 4 + 5 = 9", GRNc)())

    def sc01d_kth_edges(self):
        title = self.title_bar("Kth missing positive number", "edge cases and cost")
        rows = self.cases([
            (mini([5, 6, 7], red=(0, 1, 2)), "k = 2, before the first value: lo = 0, answer k = 2"),
            (mini([1, 2, 3], green=(2,)), "k = 2, nothing missing inside: lo = n = 3, answer 5"),
            (mini([2], on=(0,)), "k = 1 with one element: counts 1, so lo = 0, answer 1"),
        ], dy=1.2)
        cost_ = self.costs(r"O(\log n)", r"O(1)", -2.0)
        self.nar("If k is smaller than the very first count, lo stays at zero and the answer is k itself.",
                 [FadeIn(title), FadeIn(rows[0])])
        self.nar("If k exceeds every count, lo reaches n and the answer lies beyond the array.", FadeIn(rows[1]))
        self.nar("What if we returned a hi plus something instead?", [self.ask("Why lo + k, not a[hi] + ...?")])
        self.nar("That works too, but hi can be minus one, and lo plus k never reads outside the array.",
                 self.talk(0, -1.15, 26, 12)("lo + k = hi + 1 + k: no array access needed", GRNc))
        self.nar("The smallest case follows the same rule.", [self.hush(), FadeIn(rows[2])])
        self.nar("The time is order log n and the extra space is constant.", FadeIn(cost_))

    # ---------------- aggressive cows ----------------
    def stalls(self, y=1.3, x0=-5.9, step=0.52):
        X = lambda v: x0 + v * step
        ground = Line(P2(X(0), y), P2(X(10), y), color=GREY_B, stroke_width=4)
        st = VGroup(*[Square(0.34, color=BLUEc, stroke_width=3).set_fill(BG, 1).move_to(P2(X(v), y)) for v in COWS])
        labs = VGroup(*[Text(str(v), font_size=22).move_to(P2(X(v), y - 0.45)) for v in COWS])
        cows = []

        def cow(v):
            return VGroup(Dot(P2(X(v), y + 0.42), radius=0.2, color=GLD), Text("C", font_size=20, color=BG).move_to(P2(X(v), y + 0.42)))

        def one(v):
            def f():
                c = cow(v)
                cows.append(c)
                return [FadeIn(c)]
            return f

        def show(vals):
            def f():
                out = [FadeOut(c) for c in cows]
                cows.clear()
                for v in vals:
                    c = cow(v)
                    cows.append(c)
                    out.append(FadeIn(c))
                return out
            return f
        return VGroup(ground, st, labs), one, show

    def sc02a_cows(self):
        title = self.title_bar("Aggressive cows", "the problem")
        road, one, show = self.stalls(0.9, -5.0, 1.0)
        ask = txt("place 4 cows: make the closest pair as far apart as possible", 0, 2.75, 28, PUR, 12.5)
        say = self.talk(0, -0.6, 30, 12)
        cost_ = tex(r"\binom{n}{c} \text{ placements: far too many for large } n", 0, -1.8, 40, REDc, 11)
        self.nar("We have stalls on a line and four cows to put in different stalls.", [FadeIn(title), FadeIn(road), FadeIn(ask)])
        self.nar("Each placement is scored by the smallest distance between any two cows.",
                 show([0, 3, 4, 7]), say("cows at 0 3 4 7: closest pair 3 and 4, score 1", REDc))
        self.nar("Spreading them out does better: this placement scores three.",
                 show([0, 3, 7, 10]), say("cows at 0 3 7 10: score 3", GRNc))
        self.nar("The brute force approach tries every set of four stalls and keeps the best score.",
                 say("6 stalls: 15 sets. 100000 stalls: astronomically many"))
        self.nar("That grows far too fast to be usable.", FadeIn(cost_))

    def sc02b_cows_idea(self):
        title = self.title_bar("Aggressive cows", "the idea")
        road, one, show = self.stalls(1.6, -5.0, 1.0)
        yn = mini(["1", "2", "3", "4", "5", "6"], P2(0, -0.4), green=(0, 1, 2), red=(3, 4, 5), w=0.8)
        yl = txt("distance d:  green = four cows fit", 0, 0.25, 24, GREY_B, 8)
        say = self.talk(0, -1.4, 28, 12)
        say2 = self.talk(0, -2.2, 28, 12)
        self.nar("Turn the question around: fix a distance d and ask whether four cows fit.", [FadeIn(title), FadeIn(road)],
                 say("can we keep every pair at least d apart?"))
        self.nar("If they fit with distance d, the same placement also works for any smaller distance.",
                 [FadeIn(yl), FadeIn(yn)])
        self.nar("So the answers read yes, yes, yes, then no forever, and we binary search for the last yes.",
                 say2("find the last yes", GRNc))
        self.nar("To test one d, put a cow in the leftmost stall, then each next cow as early as allowed.",
                 say("greedy: place as early as possible", GLD), show([0, 3, 7, 10]))
        self.nar("Why is placing early never a mistake?", [self.ask("Could waiting fit more cows?", "doubtful")])
        self.nar("An earlier cow leaves at least as much room for the ones after it, so greedy fits the most.",
                 [self.hush(), say2("any valid placement can be shifted left to the greedy one", GRNc)])

    def sc02c_cows_fits(self):
        title = self.title_bar("Aggressive cows", "the test, d = 3")
        road, one, show = self.stalls(1.0)
        cp = code(["bool fits(vector<int>& x, int d, int c) {",
                   "    int placed = 1, last = x[0];",
                   "    for (int i = 1; i < x.size(); i++)",
                   "        if (x[i] - last >= d) {",
                   "            placed++;",
                   "            last = x[i];",
                   "        }",
                   "    return placed >= c;",
                   "}"], y=1.9, lh=0.45, fs=22)
        srt = txt("x must be sorted first", -3.25, 2.75, 26, GLD)
        say = self.talk(-3.25, -0.4, 28)
        cnt = self.talk(-3.25, -1.2, 28)

        def try_(ln, s, col=GLD, n=None, v=None):
            def f():
                out = [cp.show(ln)] + say(s, col)()
                if v is not None:
                    out += one(v)()
                if n is not None:
                    out += cnt(f"placed = {n}", BLUEc)()
                return out
            return f
        self.nar("The test walks the sorted stalls once.", [FadeIn(title), FadeIn(road), FadeIn(cp.g), FadeIn(srt)])
        self.nar("The first cow goes in the first stall, and we remember its position as last.",
                 try_(1, "last = 0", n=1, v=0))
        self.nar("Stall three is three away from last, so it gets a cow.",
                 try_(3, "3 - 0 = 3 >= 3", GRNc), try_(4, "place at 3", GRNc, 2, 3))
        self.nar("Stall four is only one away, so we skip it.", try_(3, "4 - 3 = 1 < 3: skip", REDc))
        self.nar("Seven is four away, so we place, then nine is only two away.",
                 try_(4, "7 - 3 = 4: place", GRNc, 3, 7), try_(3, "9 - 7 = 2: skip", REDc))
        self.nar("Ten is three away, so the fourth cow goes there.", try_(4, "10 - 7 = 3: place", GRNc, 4, 10))
        self.nar("Four cows were placed, so the test returns true for d equal to three.",
                 try_(7, "4 >= 4: true", GRNc))

    def sc02d_cows_search(self):
        title = self.title_bar("Aggressive cows", "the search")
        road, one, show = self.stalls(1.6)
        cp = code(["int aggressive(vector<int>& x, int c) {",
                   "    sort(x.begin(), x.end());",
                   "    int lo = 1, hi = x.back() - x[0], ans = 0;",
                   "    while (lo <= hi) {",
                   "        int d = lo + (hi - lo) / 2;",
                   "        if (fits(x, d, c)) {",
                   "            ans = d;",
                   "            lo = d + 1;",
                   "        } else hi = d - 1;",
                   "    }",
                   "    return ans;",
                   "}"], y=2.3, lh=0.42, fs=22)
        say = self.talk(-3.25, 0.4, 26)

        def probe(d, s, ok, put, row, lo, hi):
            return (lambda: [cp.show(4)] + say(f"lo = {lo}, hi = {hi}: try d = {d}")(),
                    lambda: [cp.show(5)] + show(put)(),
                    lambda: [cp.show(7 if ok else 8), FadeIn(verdict(s, ok, -3.25, -0.25 - 0.45 * row, 24))])
        self.nar("The distance lies between one and the gap from first to last stall.",
                 [FadeIn(title), FadeIn(road), FadeIn(cp.g)], lambda: [cp.show(2)] + say("lo = 1, hi = 10")())
        self.nar("We try five. Only two cows fit, so hi drops to four.", *probe(5, "d = 5: 2 cows, fails, hi = 4", False, [0, 7], 0, 1, 10), *[])
        self.nar("We try two. Four cows fit, so we record two and look higher.", *probe(2, "d = 2: 4 cows, ans = 2, lo = 3", True, [0, 3, 7, 9], 1, 1, 4), *[])
        self.nar("We try three. It fits again, so the answer improves to three.", *probe(3, "d = 3: 4 cows, ans = 3, lo = 4", True, [0, 3, 7, 10], 2, 3, 4), *[])
        self.nar("We try four. Only three cows fit, so hi becomes three.", *probe(4, "d = 4: 3 cows, fails, hi = 3", False, [0, 4, 9], 3, 4, 4), *[])
        self.nar("The range is empty, and we return three.",
                 lambda: [cp.show(10)] + say("return 3", GRNc)() + show([0, 3, 7, 10])())

    def sc02e_cows_edges(self):
        title = self.title_bar("Aggressive cows", "edge cases and cost")
        rows = self.cases([
            (mini(["C", "", "", "C"], on=(0, 3)), "Two cows: the answer is last minus first"),
            (mini(["C", "C", "C", "C"], on=(0, 1, 2, 3)), "Cows equal stalls: answer is the smallest neighbour gap"),
            (mini([7, 1, 4], red=(0, 1, 2)), "Unsorted input: the greedy test is wrong without sorting"),
        ], dy=1.2)
        cost_ = self.costs(r"O(n \log n + n \log D)", r"O(1)", -2.0)
        dnote = txt("D = last stall minus first stall. Sorting itself needs a little stack space.", 0, -2.7, 22, GREY_B, 12)
        self.nar("With two cows we simply use both end stalls.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("With as many cows as stalls, every stall is used.", FadeIn(rows[1]))
        self.nar("What if we skip the sort?", [self.ask("Is sorting really needed?")])
        self.nar("Then distances from last can be negative or jumbled, and the greedy count means nothing.",
                 [self.hush(), FadeIn(rows[2])])
        self.nar("Sorting costs n log n, and each of the log D tests costs n.", FadeIn(cost_), FadeIn(dnote))

    # ---------------- book allocation ----------------
    def sc03a_books(self):
        title = self.title_bar("Book allocation", "the problem")
        S = Shelf(BOOKS, -3.0, 1.6)
        ask = txt("4 students, neighbouring books: shrink the largest total", 0, 2.75, 26, PUR, 12.5)
        say = self.talk(0, -0.35, 30, 12)
        cost_ = tex(r"\binom{n-1}{m-1} \text{ ways to cut: explodes as } n \text{ grows}", 0, -3.1, 40, REDc, 11)
        res = [txt(s, 0, -1.1 - 0.4 * k, 24, GRNc if k == 0 else WHITE, 8) for k, s in enumerate(
            ["cuts give 71, 28, 49, 24: largest 71", "cuts give 25, 74, 49, 24: largest 74",
             "cuts give 25, 46, 77, 24: largest 77", "cuts give 25, 46, 28, 73: largest 73"])]
        self.nar("The numbers are page counts of books standing in a fixed order.", [FadeIn(title), FadeIn(S.g)])
        self.nar("Four students each take a block of neighbouring books, and we minimise the heaviest load.", FadeIn(ask))
        self.nar("With five books and four students, one student takes two books, in four possible places.",
                 [S.paint([[0, 1], [2], [3], [4]]), FadeIn(res[0])],
                 [S.paint([[0], [1, 2], [3], [4]]), FadeIn(res[1])],
                 [S.paint([[0], [1], [2, 3], [4]]), FadeIn(res[2])],
                 [S.paint([[0], [1], [2], [3, 4]]), FadeIn(res[3])])
        self.nar("The best is seventy one, but trying every set of cuts grows out of control.", FadeIn(cost_))

    def sc03b_books_idea(self):
        title = self.title_bar("Book allocation", "the idea")
        S = Shelf(BOOKS, -3.0, 1.8)
        rng = tex(r"49 \le \text{limit} \le 172", 0, 0.35, 44, GLD, 10)
        yn = mini(["49", "..", "70", "71", "..", "172"], P2(0, -0.6), red=(0, 1, 2), green=(3, 4, 5), w=0.9)
        say = self.talk(0, -1.6, 28, 12)
        say2 = self.talk(0, -2.4, 28, 12)
        self.nar("Fix a limit on pages per student and count how many students we then need.",
                 [FadeIn(title), FadeIn(S.g)], say("limit = 100"))
        self.nar("Greedy filling gives each student books until the next one would break the limit.",
                 S.paint(greedy(BOOKS, 100)), say2("2 students are enough at limit 100", GRNc))
        self.nar("Fewer than four is fine, since splitting a block further never raises the largest load.",
                 say("up to 4 students counts as success"), say2("requires at least as many books as students", GLD))
        self.nar("A larger limit never needs more students, so the answers read no, no, then yes forever.",
                 FadeIn(yn), say("binary search for the first yes", GRNc))
        self.nar("The limit is at least the biggest book, and at most all the pages together.", FadeIn(rng))
        self.nar("Why is greedy right?", [self.ask("Could a cleverer split need fewer?", "doubtful")])
        self.nar("Greedy pushes every cut as far right as the limit allows, so no valid split can stay ahead of it.",
                 [self.hush(), say2("greedy uses the fewest students possible", GRNc)])

    def sc03c_books_test(self):
        title = self.title_bar("Book allocation", "the test, limit 71")
        S = Shelf(BOOKS, -6.2, 1.5)
        cp = code(["int students(vector<int>& a, int lim) {",
                   "    int s = 1, load = 0;",
                   "    for (int x : a) {",
                   "        if (load + x > lim) {",
                   "            s++;",
                   "            load = 0;",
                   "        }",
                   "        load += x;",
                   "    }",
                   "    return s;",
                   "}"], y=2.0, lh=0.43, fs=22, x=0.55, w=6.0)
        say = self.talk(-3.25, -0.4, 28)
        st = self.talk(-3.25, -1.2, 28)

        def go(i, ln, s, col, k, load):
            def f():
                c = PCOL[(k - 1) % 4]
                return [cp.show(ln), S.r[i].animate.set_fill(c, 0.45).set_stroke(c, 4)] + say(s, col)() + st(f"s = {k}, load = {load}", c)()
            return f
        self.nar("This helper counts students for one limit.", [FadeIn(title), FadeIn(S.g), FadeIn(cp.g)],
                 lambda: [cp.show(1)] + st("s = 1, load = 0")())
        self.nar("Student one takes twenty five and then forty six, reaching exactly seventy one.",
                 go(0, 7, "0 + 25 <= 71", GRNc, 1, 25), go(1, 7, "25 + 46 = 71 <= 71", GRNc, 1, 71))
        self.nar("Twenty eight would push past the limit, so a second student starts with it.",
                 go(2, 3, "71 + 28 > 71: new student", REDc, 2, 28))
        self.nar("Forty nine does not fit next to twenty eight, so student three starts.",
                 go(3, 4, "28 + 49 = 77 > 71", REDc, 3, 49))
        self.nar("And twenty four does not fit next to forty nine, so student four starts.",
                 go(4, 4, "49 + 24 = 73 > 71", REDc, 4, 24))
        self.nar("It returns four, so seventy one works.", lambda: [cp.show(9)] + say("return 4", GRNc)())

    def sc03d_books_search(self):
        title = self.title_bar("Book allocation", "the search")
        S = Shelf(BOOKS, -6.2, 2.0, h=0.65)
        cp = code(["int allocate(vector<int>& a, int m) {",
                   "    if (m > a.size()) return -1;",
                   "    int lo = *max_element(a.begin(), a.end());",
                   "    int hi = accumulate(a.begin(), a.end(), 0);",
                   "    while (lo <= hi) {",
                   "        int mid = lo + (hi - lo) / 2;",
                   "        if (students(a, mid) <= m)",
                   "            hi = mid - 1;",
                   "        else lo = mid + 1;",
                   "    }",
                   "    return lo;",
                   "}"], y=2.3, lh=0.42, fs=22, x=0.55, w=6.0)
        say = self.talk(-3.25, 0.7, 24)

        def probe(k):
            lo, hi, mid, n = trace[k]
            ok = n <= 4
            return (lambda: [cp.show(5)] + say(f"lo = {lo}, hi = {hi}, mid = {mid}")(),
                    lambda: [cp.show(6)] + S.paint(greedy(BOOKS, mid))(),
                    lambda: [cp.show(7 if ok else 8), FadeIn(verdict(f"limit {mid}: {n} students, {'works' if ok else 'fails'}", ok, -3.25, 0.25 - 0.4 * k))])
        trace, lo, hi = [], max(BOOKS), sum(BOOKS)
        while lo <= hi:
            mid = (lo + hi) // 2
            n = len(greedy(BOOKS, mid))
            trace.append((lo, hi, mid, n))
            if n <= 4:
                hi = mid - 1
            else:
                lo = mid + 1
        self.nar("The main function rejects the impossible case of more students than books.",
                 [FadeIn(title), FadeIn(S.g), FadeIn(cp.g)], lambda: cp.show(1))
        self.nar("The search runs from forty nine to one hundred seventy two.",
                 lambda: [cp.show(2)] + say("lo = 49 (largest book)")(), lambda: [cp.show(3)] + say("hi = 172 (all pages)")())
        self.nar("One hundred ten needs two students, which is fine, so we look lower.", *probe(0))
        self.nar("Seventy nine needs three, also fine, so we go lower again.", *probe(1))
        self.nar("Sixty three needs five students, too many, so the limit must rise.", *probe(2))
        self.nar("Seventy one needs exactly four, which works, so we try below it.", *probe(3))
        self.nar("Sixty seven, sixty nine and seventy all need five students.", *probe(4), *probe(5), *probe(6))
        self.nar("Now lo has reached seventy one, the first limit that works, and we return it.",
                 lambda: [cp.show(10)] + say("return lo = 71", GRNc)() + S.paint(greedy(BOOKS, 71))())

    def sc03e_books_edges(self):
        title = self.title_bar("Book allocation", "edge cases and cost")
        rows = self.cases([
            (mini([25, 46], red=(0, 1), w=0.6), "More students than books: return -1"),
            (mini([25, 46, 28], on=(0, 1, 2), w=0.6), "One student: the answer is the total"),
            (mini([25, 46, 28], on=(1,), w=0.6), "As many students as books: the answer is the largest book"),
            (mini([30, 90], red=(1,), w=0.6), "Limit below a book: the helper would count it anyway"),
        ])
        cost_ = self.costs(r"O(n \log S)", r"O(1)", -2.7)
        self.nar("If there are more students than books, someone gets nothing, so we return minus one.",
                 [FadeIn(title), FadeIn(rows[0])])
        self.nar("With one student the only choice is the whole shelf.", FadeIn(rows[1]))
        self.nar("With one book each, the largest book decides.", FadeIn(rows[2]))
        self.nar("What if lo started at zero?", [self.ask("Why not start lo at 0?")])
        self.nar("A book larger than the limit would still be handed over, and an impossible limit could pass.",
                 [self.hush(), FadeIn(rows[3])])
        self.nar("S is the total of the pages, so the time is n log S, with constant extra space.", FadeIn(cost_))

    # ---------------- split array and painters ----------------
    def sc04a_split(self):
        title = self.title_bar("Split array, smallest largest sum", "same problem, new story")
        vals = [7, 2, 5, 10, 8]
        S = Shelf(vals, -3.6, 1.7, unit=0.21)
        ask = txt("k = 2 non-empty parts: shrink the larger sum", 0, 2.75, 26, PUR, 12)
        say = self.talk(0, 0.2, 26, 12)
        tr, lo, hi = [], max(vals), sum(vals)
        while lo <= hi:
            mid = (lo + hi) // 2
            n = len(greedy(vals, mid))
            tr.append((lo, hi, mid, n))
            if n <= 2:
                hi = mid - 1
            else:
                lo = mid + 1

        def probe(k):
            lo, hi, mid, n = tr[k]
            ok = n <= 2
            return (lambda: say(f"lo = {lo}, hi = {hi}, try {mid}")() + S.paint(greedy(vals, mid), "P")(),
                    FadeIn(verdict(f"limit {mid}: {n} parts, {'works' if ok else 'fails'}", ok, 0, -0.35 - 0.4 * k, 24)))
        ans = badge("return allocate(nums, k) gives 18", GRNc, fs=28).move_to(P2(0, -2.75))
        self.nar("Here we must split an array into two blocks and keep the larger block sum small.",
                 [FadeIn(title), FadeIn(S.g), FadeIn(ask)])
        self.nar("Students become parts and pages become values, so the same two functions solve it.",
                 say("lo = 10 (largest value), hi = 32 (total)"))
        self.nar("Twenty one works with two parts, and fifteen needs three.", *probe(0), *probe(1))
        self.nar("Eighteen works, while sixteen and seventeen need three parts.", *probe(2), *probe(3), *probe(4))
        self.nar("So the answer is eighteen, made by seven, two and five, then ten and eight.",
                 [S.paint(greedy(vals, 18), "P"), FadeIn(ans)])

    def sc04b_painters(self):
        title = self.title_bar("Painter's partition", "same problem, new story")
        vals = [10, 20, 30, 40]
        S = Shelf(vals, -3.4, 1.4, unit=0.065)
        ask = txt("2 painters, neighbouring boards, 1 time unit per length", 0, 2.75, 26, PUR, 12.5)
        say = self.talk(0, -0.6, 28, 12)
        t = tex(r"\text{time} = (\text{smallest largest block}) \times \text{time per unit}", 0, -1.6, 38, GLD, 11)
        cost_ = self.costs(r"O(n \log S)", r"O(1)", -2.6)
        self.nar("Painters each paint a block of neighbouring boards and all work at once.", [FadeIn(title), FadeIn(S.g), FadeIn(ask)])
        self.nar("The job ends when the busiest painter finishes, so again we minimise the largest block.",
                 S.paint([[0, 1], [2, 3]], "W"), say("blocks 30 and 70: finishes at 70", REDc))
        self.nar("Moving one board to the first painter balances it better.",
                 S.paint([[0, 1, 2], [3]], "W"), say("blocks 60 and 40: finishes at 60", GRNc))
        self.nar("Binary search gives sixty, and if each unit takes longer, multiply at the end.", FadeIn(t))
        self.nar("Why does this need non-negative lengths?", [self.ask("What if a value were negative?", "thinking")])
        self.nar("Then a bigger block could have a smaller sum, and the greedy count would no longer be safe.",
                 [say("the test assumes adding an element never lowers a sum", REDc)])
        self.nar("The cost matches book allocation.", [self.hush(), FadeIn(cost_)])

    # ---------------- gas stations ----------------
    def road(self, y=1.4, x0=-5.0, unit=1.0):
        s = [0, 4, 10]
        X = lambda v: x0 + v * unit
        g = VGroup(Line(P2(X(0), y), P2(X(10), y), color=GREY_B, stroke_width=5),
                   *[Square(0.3, color=BLUEc, stroke_width=3).set_fill(BLUEc, 0.7).move_to(P2(X(v), y)) for v in s],
                   *[Text(str(v), font_size=24).move_to(P2(X(v), y - 0.45)) for v in s])
        new = []

        def place(cnt):
            def f():
                out = [FadeOut(d) for d in new]
                new.clear()
                for i, c in enumerate(cnt):
                    for j in range(1, c + 1):
                        d = Dot(P2(X(s[i] + j * (s[i + 1] - s[i]) / (c + 1)), y), radius=0.12, color=GLD)
                        new.append(d)
                        out.append(FadeIn(d))
                return out
            return f
        return g, place

    def sc05a_gas(self):
        title = self.title_bar("Smallest maximum gas station gap", "the problem")
        g, place = self.road()
        ask = txt("stations at 0, 4, 10: add k = 3 anywhere, make the biggest gap small", 0, 2.75, 28, PUR, 12)
        say = self.talk(0, -0.1, 28, 12)
        cost_ = tex(r"\text{one station at a time: } O(nk)", 0, -1.6, 40, REDc, 10)
        self.nar("Three stations stand on a road and we may add three more at any real position.", [FadeIn(title), FadeIn(g), FadeIn(ask)])
        self.nar("The simple approach adds one station at a time to the section whose pieces are longest.",
                 say("sections 4 and 6"))
        self.nar("The first goes into the six, leaving pieces of three.", place([0, 1]), say("pieces 4 and 3"))
        self.nar("The second goes into the four, making pieces of two.", place([1, 1]), say("pieces 2 and 3"))
        self.nar("The third goes back to the right section, which now splits into three pieces of two.",
                 place([1, 2]), say("every piece is 2: answer 2", GRNc))
        self.nar("This is correct, but it repeats k times, which is slow when k is enormous.", FadeIn(cost_))

    def sc05b_gas_idea(self):
        title = self.title_bar("Smallest maximum gas station gap", "the idea")
        g, place = self.road()
        form = tex(r"\text{need}(x) = \sum \left( \left\lceil \frac{\text{gap}}{x} \right\rceil - 1 \right)", 0, -0.1, 40, GLD, 10)
        say = self.talk(0, -1.5, 28, 12)
        say2 = self.talk(0, -2.3, 28, 12)
        self.nar("Fix a limit x and ask how many new stations keep every gap at most x.", [FadeIn(title), FadeIn(g)])
        self.nar("A gap must be cut into the ceiling of gap over x pieces, which needs one station fewer.", FadeIn(form))
        self.nar("For x equal to two, the four needs one station and the six needs two.",
                 place([1, 2]), say("need(2) = 1 + 2 = 3, allowed", GRNc))
        self.nar("For x equal to one point nine, they need two and three, which is too many.",
                 place([2, 3]), say2("need(1.9) = 2 + 3 = 5 > 3", REDc))
        self.nar("A larger x never needs more stations, so the test switches from no to yes exactly once.",
                 say("no for x < 2, yes for x >= 2"), say2("binary search on a real number", GRNc))

    def sc05c_gas_code(self):
        title = self.title_bar("Smallest maximum gas station gap", "dry run and code")
        g, place = self.road(2.0, -6.0, 0.55)
        cp = code(["double minGap(vector<int>& s, int k) {",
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
                   "}"], y=2.55, lh=0.37)
        say = self.talk(-3.25, 0.75, 24)

        def probe(k, x, cnt, ok):
            return (lambda: [cp.show(5)] + say(f"x = {x:g}")(),
                    lambda: [cp.show(8)] + place(cnt)(),
                    lambda: [cp.show(9 if ok else 10), FadeIn(verdict(f"x = {x:g}: need {sum(cnt)}, {'works, hi = x' if ok else 'fails, lo = x'}", ok, -3.25, 0.2 - 0.42 * k))])
        probes = []
        lo, hi = 0.0, 6.0
        for _ in range(5):
            x = (lo + hi) / 2
            cnt = [math.ceil(4 / x) - 1, math.ceil(6 / x) - 1]
            probes.append((x, cnt, sum(cnt) <= 3))
            if sum(cnt) <= 3:
                hi = x
            else:
                lo = x
        n = 0
        while 6 / 2 ** n > 1e-6:
            n += 1
        more = txt(f"{n} halvings in total, k = 3", -3.25, -2.1, 24, GREY_B)
        fin = tex(r"\text{return} \approx 2.000000", -3.25, -2.8, 40, GRNc)
        self.nar("The largest existing gap, six, already works with no new stations, so it starts as hi.",
                 [FadeIn(title), FadeIn(g), FadeIn(cp.g)], lambda: [cp.show(3)] + say("lo = 0, hi = 6")())
        self.nar("The first guess is three, needing two stations, so three works.", *probe(0, *probes[0]), *[])
        self.nar("One and a half needs five, so it fails and becomes the new lo.", *probe(1, *probes[1]), *[])
        self.nar("Then two point two five works, and one point eight seven five fails.", *probe(2, *probes[2]), *probe(3, *probes[3]), *[])
        self.nar("The next guess works too, and the range keeps closing in on two.", *probe(4, *probes[4]), *[])
        self.nar("We stop when the range is narrower than a millionth, and return hi, which always works.",
                 FadeIn(more), lambda: [cp.show(12), FadeIn(fin)] + place([1, 2])())

    def sc05d_gas_edges(self):
        title = self.title_bar("Smallest maximum gas station gap", "edge cases and cost")
        rows = self.cases([
            (mini(["S", "", "", "S"], on=(0, 3)), "k = 0: the answer is the largest existing gap"),
            (mini(["S"], on=(0,)), "One station: there is no gap, the answer is 0"),
            (mini(["S", "S", "S"], red=(0, 1, 2)), "Huge coordinates: use a fixed number of halvings"),
        ], dy=1.2)
        cost_ = self.costs(r"O(n \log (G / \varepsilon))", r"O(1)", -2.0)
        gnote = txt("G = largest gap, epsilon = the tolerance 1e-6", 0, -2.7, 22, GREY_B, 12)
        self.nar("With no new stations the search climbs back up to the largest gap.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("A single station has no gaps at all.", FadeIn(rows[1]))
        self.nar("Why not loop until lo equals hi?", [self.ask("Why not wait for lo == hi?", "doubtful")])
        self.nar("Real halving may never make them exactly equal, so we stop at a tolerance or after a fixed count.",
                 [self.hush(), FadeIn(rows[2])])
        self.nar("Each test costs n, and the number of halvings grows with the log of G over the tolerance.",
                 FadeIn(cost_), FadeIn(gnote))

    def sc90_recap(self):
        title = self.title_bar("Recap")
        rows = self.recap_rows([
            (mini([2, 3, 4, 7, 11], green=(4,)), "Kth missing: search the count a[i] - i - 1"),
            (mini(["C", "", "C", "", "C"], on=(0, 2, 4)), "Cows: last distance that still fits"),
            (mini(BOOKS, on=(0, 1), w=0.5), "Books, painters, split array: first limit that fits"),
            (mini([".5", ".5", ".5", ".5"], green=(0, 1, 2, 3), w=0.5), "Gas stations: real numbers, stop at a tolerance"),
        ])
        self.nar("To recap.", FadeIn(title))
        self.nar("The kth missing number searches a count.", FadeIn(rows[0]))
        self.nar("Cows maximise the smallest distance.", FadeIn(rows[1]))
        self.nar("Books, painters and array splitting minimise the largest load.", FadeIn(rows[2]))
        self.nar("Gas stations search real numbers to a tolerance.", FadeIn(rows[3]))

    def sc99_end(self):
        self.end_card("DSA 4.4", "Binary search: hard problems")
