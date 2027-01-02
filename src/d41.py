from dsa_up_m import *

ROT = [4, 5, 6, 7, 0, 1, 2]


class D41(Deep):
    def sc00_title(self):
        self.title_card("DSA 4.1", "Binary search on arrays")

    def sc00b_recap(self):
        W = Win([1, 2, 4, 4, 4, 7, 9], 0, 1.0, w=1.0, fs=32)
        lb = Ptr(W.A, "lower bound", 2, GRNc)
        ub = Ptr(W.A, "upper bound", 5, GLD)

        def bars(vals, pos):
            g = VGroup(*[Rectangle(width=0.3, height=0.22 * v, stroke_width=1.5, color=BLUEc).set_fill(BLUEc, 0.4) for v in vals])
            g.arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
            return g.move_to(pos)
        rot = VGroup(bars([4, 5, 6, 7, 1, 2, 3], P2(0, 0.4)), txt("rotated", 0, -1.0, 26, GLD)).shift(LEFT * 4.2)
        pair = VGroup(mini([1, 1, 2, 2, 3, 4, 4], P2(0, 0.4)), txt("paired", 0, -1.0, 26, GLD))
        bump = VGroup(bars([1, 2, 3, 5, 4, 2, 6, 1], P2(0, 0.4)), txt("bumpy", 0, -1.0, 26, GLD)).shift(RIGHT * 4.2)
        self.nar("Last time we halved a sorted array and built lower and upper bound.",
                 FadeIn(W.g), lambda: W.paint(4, 6), [FadeIn(lb.g), FadeIn(ub.g)])
        self.nar("Today the arrays are rotated, paired or bumpy, yet halving still works.",
                 [FadeOut(W.g), FadeOut(lb.g), FadeOut(ub.g), FadeIn(rot)], FadeIn(pair), FadeIn(bump),
                 FadeIn(tex(r"O(\log n)", 0, -2.4, 46, GRNc)))

    # ---------------- rotated array ----------------
    def rotcode(self):
        return code(["int search(vector<int>& a, int t) {",
                     "    int lo = 0, hi = a.size() - 1;",
                     "    while (lo <= hi) {",
                     "        int mid = lo + (hi - lo) / 2;",
                     "        if (a[mid] == t) return mid;",
                     "        if (a[lo] <= a[mid]) {",
                     "            if (a[lo] <= t && t < a[mid])",
                     "                hi = mid - 1;",
                     "            else lo = mid + 1;",
                     "        } else {",
                     "            if (a[mid] < t && t <= a[hi])",
                     "                lo = mid + 1;",
                     "            else hi = mid - 1;",
                     "        }",
                     "    }",
                     "    return -1;",
                     "}"], y=2.55, lh=0.345)

    def sc01a_rotated(self):
        title = self.title_bar("Search in a rotated array", "the problem")
        W = Win([0, 1, 2, 4, 5, 6, 7], 0, 1.4, w=1.0, fs=32)
        A = W.A
        tgt = txt("find the index of 0", 0, 2.75, 28, PUR)

        def rotate():
            old = list(A.t)
            anims = [old[i].animate(path_arc=-PI / 3).move_to(A.c[(i + 4) % 7]) for i in range(7)]
            A.t = [old[(i - 4) % 7] for i in range(7)]
            return anims

        def look(i):
            return lambda: W.paint(0, 6, i) + say(f"look at index {i}: value {ROT[i]}", REDc if ROT[i] else GRNc)()
        say = self.talk(0, -0.3)
        cost_ = tex(r"\text{scan: up to } n \text{ looks}, \; O(n)", 0, -1.3, 40, REDc, 10)
        big = tex(r"n = 1{,}000{,}000: \; 10^6 \text{ looks against about } 20", 0, -2.35, 38, GLD, 11)
        self.nar("Start with a sorted array of distinct numbers.", [FadeIn(title), FadeIn(W.g)])
        self.nar("Now rotate it: the last four values wrap around to the front.", rotate)
        self.nar("We are given a target, here zero, and must return its index, or minus one if it is missing.", FadeIn(tgt))
        self.nar("The simple approach checks every element, one after another.",
                 look(0), look(1), look(2), look(3), look(4))
        self.nar("That is correct, but it costs order n, and it ignores all the order that survived the rotation.", FadeIn(cost_))
        self.nar("For a million values, that is a million looks, while halving would need about twenty.", FadeIn(big))

    def sc01b_rotated_idea(self):
        title = self.title_bar("Search in a rotated array", "the idea")
        W = Win(ROT, 0, 1.0, w=1.0, fs=32)
        W.place(0, 6, 3)
        left = SurroundingRectangle(VGroup(*W.A.r[:4]), color=GRNc, stroke_width=6, buff=0.08)
        right = SurroundingRectangle(VGroup(*W.A.r[4:]), color=REDc, stroke_width=6, buff=0.08)
        ls = txt("sorted: 4 to 7", -1.5, 2.9, 26, GRNc, 4)
        rs = txt("holds the break", 2.0, 2.9, 26, REDc, 4)
        say = self.talk(0, -1.9, 28, 12)
        self.nar("Look at the middle element, seven, at index three.",
                 [FadeIn(title), FadeIn(W.g)], lambda: [FadeIn(W.md.g)] + W.paint(0, 6, 3))
        self.nar("The rotation left only one break, where a large value is followed by a small one.",
                 say("only one drop: 7 then 0", REDc))
        self.nar("That break can be on only one side of mid, so the other side is perfectly sorted.",
                 [Create(left), FadeIn(ls)], [Create(right), FadeIn(rs)])
        self.nar("We find the sorted side by comparing its ends: if a lo is at most a mid, the left side has no drop.",
                 lambda: W.inp() + say("a[lo] = 4 <= a[mid] = 7, so the left side is sorted")())
        self.nar("Why not just compare the target with a mid, as usual?",
                 [self.ask("Is 0 < 7 not enough to go left?", "doubtful")], W.A.r[3].animate.set_fill(GLD, 0.5))
        self.nar("No. Zero is smaller than seven, yet it sits on the right, because the order is broken.",
                 W.A.r[4].animate.set_fill(GRNc, 0.5), say("0 < 7, but 0 is on the right", REDc))
        self.nar("A sorted side is different: its two ends tell us exactly which values it contains.",
                 [self.hush(), say("sorted side: it contains t only if first <= t and t < a[mid]", GRNc)])
        self.nar("So if the target is inside that range we keep this side, and otherwise we keep the other.",
                 say("keep the side that can hold t, throw away the rest", GLD))
        self.nar("Either way half of the window disappears, and the target, if present, stays inside.",
                 lambda: W.paint(4, 6) + [FadeOut(left), FadeOut(right), FadeOut(ls), FadeOut(rs)] + W.lh(4, 6))

    def sc01c_rotated_code(self):
        title = self.title_bar("Search in a rotated array", "dry run and code")
        W = Win(ROT)
        cp = self.rotcode()
        tgt = txt("target = 0", -3.25, 2.95, 28, PUR)
        say = self.talk(-3.25, -1.9)
        say2 = self.talk(-3.25, -2.45)

        def step(lo, hi, m, ln, s, col=GLD):
            return lambda: [cp.show(ln), W.mid(m)] + W.lh(lo, hi) + W.paint(lo, hi, m) + say(s, col)()
        self.nar("Here is the code next to the array, and we look for zero.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(cp.g), FadeIn(tgt)])
        self.nar("The window starts as the whole array, lo at zero and hi at six.",
                 lambda: [cp.show(1)] + W.inp())
        self.nar("While the window is not empty, take the middle, index three.",
                 lambda: [cp.show(2), FadeIn(W.md.g)] + say("lo = 0, hi = 6")(), step(0, 6, 3, 3, "mid = 3, a[mid] = 7"))
        self.nar("Seven is not the target.", lambda: [cp.show(4)] + say2("7 is not 0", REDc)())
        self.nar("a lo is four, at most seven, so the left side is sorted.",
                 lambda: [cp.show(5)] + say2("4 <= 7: left side sorted", GRNc)())
        self.nar("Zero is not between four and seven, so we drop the left side: lo becomes four.",
                 lambda: [cp.show(6)] + say2("0 in [4, 7)? no", REDc)(),
                 lambda: [cp.show(8)] + say2("lo = mid + 1 = 4")(),
                 lambda: W.lh(4, 6) + W.paint(4, 6))
        self.nar("Now mid is index five, holding one.", step(4, 6, 5, 3, "mid = 5, a[mid] = 1"), lambda: say2("1 is not 0", REDc)())
        self.nar("The left side, zero and one, is sorted, and zero lies inside it, so hi becomes four.",
                 lambda: [cp.show(5)] + say2("0 <= 1: left side sorted", GRNc)(),
                 lambda: [cp.show(6)] + say2("0 in [0, 1)? yes", GRNc)(),
                 lambda: [cp.show(7)] + W.lh(4, 4) + W.paint(4, 4) + say2("hi = mid - 1 = 4")())
        self.nar("One element remains. Mid is four, and it holds the target.",
                 step(4, 4, 4, 3, "mid = 4, a[mid] = 0"),
                 lambda: [cp.show(4)] + W.paint(4, 4, ans=(4,)) + say2("return 4", GRNc)())

    def sc01d_rotated_more(self):
        title = self.title_bar("Search in a rotated array", "the other branch")
        a = [6, 7, 0, 1, 2, 4, 5]
        W = Win(a)
        W.place(0, 6, 3)
        cp = self.rotcode()
        tgt = txt("target = 6", -3.25, 2.95, 28, PUR)
        tgt2 = txt("target = 3 (absent)", -3.25, 2.95, 28, PUR)
        say = self.talk(-3.25, -1.9)
        say2 = self.talk(-3.25, -2.45)

        def step(lo, hi, m, ln, s, col=GLD):
            return lambda: [cp.show(ln), W.mid(m)] + W.lh(lo, hi) + W.paint(lo, hi, m) + say(s, col)()
        self.nar("Try another rotation, where the sorted side is on the right.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(cp.g), FadeIn(tgt)],
                 lambda: [FadeIn(W.md.g)] + W.inp() + W.paint(0, 6, 3))
        self.nar("Mid holds one, and a lo, six, is larger, so the right side must be the sorted one.",
                 step(0, 6, 3, 5, "a[lo] = 6 > a[mid] = 1: right side sorted"))
        self.nar("Six is not between one and five, so we keep the left side.",
                 lambda: [cp.show(10)] + say2("6 in (1, 5]? no", REDc)(),
                 lambda: [cp.show(12)] + say2("hi = mid - 1 = 2")(),
                 lambda: W.lh(0, 2) + W.paint(0, 2))
        self.nar("Then seven is at mid, the left side is sorted, and six lies in it.",
                 step(0, 2, 1, 6, "mid = 1: 6 in [6, 7)"), lambda: [cp.show(7)] + W.lh(0, 0) + W.paint(0, 0, 1) + say2("hi = 0")())
        self.nar("Index zero holds six, and we return it.",
                 step(0, 0, 0, 4, "a[0] = 6"), lambda: W.paint(0, 0, ans=(0,)) + say2("return 0", GRNc)())
        self.nar("Now search for three, which is not in the array.",
                 lambda: [FadeOut(tgt), FadeIn(tgt2), cp.show(1), W.mid(3)] + W.lh(0, 6) + W.paint(0, 6) + say("start again")() + say2("")())
        self.nar("The right side is sorted and three lies between one and five, so lo moves to four.",
                 step(0, 6, 3, 10, "3 in (1, 5]: go right"), lambda: [cp.show(11)] + W.lh(4, 6) + W.paint(4, 6))
        self.nar("Next, two to four is sorted and contains three, so hi moves to four.",
                 step(4, 6, 5, 6, "3 in [2, 4): go left"), lambda: [cp.show(7)] + W.lh(4, 4) + W.paint(4, 4))
        self.nar("Only two is left. Three is not in the empty range from two up to two, so lo passes hi.",
                 step(4, 4, 4, 8, "3 in [2, 2)? no: lo = 5"), lambda: W.lh(5, 4) + W.paint(5, 4))
        self.nar("The loop ends and we return minus one, which means the value is absent.",
                 lambda: [cp.show(15), FadeOut(W.md.g)] + say2("return -1", REDc)())

    def sc01e_rotated_edges(self):
        title = self.title_bar("Search in a rotated array", "edge cases and cost")
        rows = self.cases([
            (mini([1, 2, 3, 4, 5]), "Not rotated: left side always sorted, plain binary search"),
            (mini([9], green=(0,)), "One element: lo, mid and hi are the same index"),
            (mini([2, 1], on=(0,)), "Two elements: mid equals lo, so the test needs <=, not <"),
            (mini([3, 3, 1, 3], red=(0, 1, 3)), "Repeated values break the test: that is the next problem"),
        ])
        cost_ = self.costs(r"O(\log n)", r"O(1)", -2.7)
        self.nar("If the array was never rotated, the code still works as ordinary binary search.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("A single element is checked once.", FadeIn(rows[1]))
        self.nar("What breaks with a strict less than? With two elements mid equals lo.",
                 self.ask("What if we wrote a[lo] < a[mid]?"), FadeIn(rows[2]))
        self.nar("We would call the one element left side unsorted and then trust the wrong half.",
                 [FadeIn(txt("[2, 1], target 1: '<' takes the right branch, sets hi = -1 and misses it", 0, -1.85, 24, REDc, 11))])
        self.nar("Repeated values need more care, as we see next.", [self.hush(), FadeIn(rows[3])])
        self.nar("Each round halves the window, so the time is order log n, with constant extra space.", FadeIn(cost_))

    # ---------------- duplicates ----------------
    def dupcode(self):
        return code(["bool search(vector<int>& a, int t) {",
                     "    int lo = 0, hi = a.size() - 1;",
                     "    while (lo <= hi) {",
                     "        int mid = lo + (hi - lo) / 2;",
                     "        if (a[mid] == t) return true;",
                     "        if (a[lo] == a[mid] && a[mid] == a[hi]) {",
                     "            lo++; hi--;",
                     "            continue;",
                     "        }",
                     "        if (a[lo] <= a[mid]) {",
                     "            if (a[lo] <= t && t < a[mid]) hi = mid - 1;",
                     "            else lo = mid + 1;",
                     "        } else {",
                     "            if (a[mid] < t && t <= a[hi]) lo = mid + 1;",
                     "            else hi = mid - 1;",
                     "        }",
                     "    }",
                     "    return false;",
                     "}"], y=2.65, lh=0.31)

    def sc02a_dups(self):
        title = self.title_bar("Rotated array with duplicates", "the problem")
        a = Win([3, 1, 3, 3, 3], -3.3, 0.9, w=0.9, fs=32)
        b = Win([3, 3, 3, 1, 3], 3.3, 0.9, w=0.9, fs=32)
        ask = txt("is 1 in the array? answer true or false", 0, 2.65, 28, PUR, 10)
        for W in (a, b):
            W.place(0, 4, 2)
        say = self.talk(0, -1.9, 28, 12)
        self.nar("Now values may repeat, and we only need to say whether the target exists.",
                 [FadeIn(title), FadeIn(a.g), FadeIn(ask)])
        self.nar("A linear scan answers it in order n, and we hope to do better.",
                 say("scan: correct, but O(n)", REDc))
        self.nar("Here is the trouble: compare these two rotated arrays.", FadeIn(b.g))
        self.nar("In both, the left end, the middle and the right end are three.",
                 lambda: [FadeIn(a.md.g), FadeIn(b.md.g)] + a.inp() + b.inp() + a.paint(0, 4, 2) + b.paint(0, 4, 2))
        self.nar("Yet the one hides left of mid in the first, and right of mid in the second.",
                 [a.A.r[1].animate.set_fill(GRNc, 0.6), b.A.r[3].animate.set_fill(GRNc, 0.6)],
                 say("same three values at lo, mid, hi: no way to pick a side", REDc))
        self.nar("What can we safely do then?", [self.ask("Can we still throw something away?", "thinking")])
        self.nar("The two end values equal a mid, and a mid is not the target, so neither end is the target.",
                 [self.hush(), say("a[lo] = a[hi] = a[mid] != t: both ends are useless", GRNc)])
        self.nar("So we shrink the window by one from each end, which can never lose the target.",
                 lambda: a.lh(1, 3) + b.lh(1, 3) + a.paint(1, 3, 2) + b.paint(1, 3, 2))

    def sc02b_dups_code(self):
        title = self.title_bar("Rotated array with duplicates", "dry run and code")
        W = Win([3, 1, 3, 3, 3], w=0.9, fs=32)
        cp = self.dupcode()
        tgt = txt("target = 1", -3.25, 2.95, 28, PUR)
        say = self.talk(-3.25, -1.9)
        say2 = self.talk(-3.25, -2.45)

        def step(lo, hi, m, ln, s, col=GLD):
            return lambda: [cp.show(ln), W.mid(m)] + W.lh(lo, hi) + W.paint(lo, hi, m) + say(s, col)()
        self.nar("The code is the previous one with a single new block.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(cp.g), FadeIn(tgt)],
                 lambda: [cp.show(5), FadeIn(W.md.g)] + W.inp())
        self.nar("We look for one. Mid is index two and holds three, not the target.",
                 step(0, 4, 2, 3, "mid = 2, a[mid] = 3"), lambda: [cp.show(4)] + say2("3 is not 1", REDc)())
        self.nar("All three probes are three, so we move both ends inward and start the loop again.",
                 lambda: [cp.show(5)] + say2("a[lo] = a[mid] = a[hi] = 3", REDc)(),
                 lambda: [cp.show(6)] + W.lh(1, 3) + W.paint(1, 3, 2) + say2("lo = 1, hi = 3")(),
                 lambda: cp.show(7))
        self.nar("The window now runs from one to three, with mid at two.", step(1, 3, 2, 3, "mid = 2, a[mid] = 3"))
        self.nar("a lo is one, at most three, so the left side is sorted and holds the target.",
                 lambda: [cp.show(9)] + say2("1 <= 3: left side sorted", GRNc)(),
                 lambda: [cp.show(10)] + say2("1 in [1, 3): hi = 1", GRNc)() + W.lh(1, 1) + W.paint(1, 1, 2))
        self.nar("Mid is now index one, which holds one, so we return true.",
                 step(1, 1, 1, 4, "mid = 1, a[mid] = 1"), lambda: W.paint(1, 1, ans=(1,)) + say2("return true", GRNc)())

    def sc02c_dups_edges(self):
        title = self.title_bar("Rotated array with duplicates", "edge cases and cost")
        W = Win([3, 3, 3, 3, 3, 3, 3], 0, 1.2, w=0.9, fs=30)
        say = self.talk(0, -1.6, 28, 12)
        t1 = tex(r"\text{usual input: } O(\log n)", 0, -3.0, 40, GRNc, 10)
        t2 = tex(r"\text{worst case: about } n/2 \text{ shrink steps} = O(n)", 0, -2.35, 40, REDc, 11)
        self.nar("The worst case is an array of all threes while we look for one.", [FadeIn(title), FadeIn(W.g)])
        self.nar("Each round only removes the two ends.",
                 lambda: [FadeIn(W.md.g)] + W.inp() + W.paint(0, 6, 3) + say("round 1")(),
                 lambda: W.lh(1, 5) + W.paint(1, 5, 3) + say("round 2")(),
                 lambda: W.lh(2, 4) + W.paint(2, 4, 3) + say("round 3")(),
                 lambda: W.lh(3, 3) + W.paint(3, 3, 3) + say("round 4, then the window is empty")())
        self.nar("So in the worst case the time is order n.", FadeIn(t2))
        self.nar("Could a smarter rule avoid that?", self.ask("Is there a faster trick?", "curious"))
        self.nar("No. A lone different value can hide anywhere among equal ones, so every position may need a look.",
                 say("any of these threes could have been the 1", REDc), say("the single 1 could be at any index", GLD))
        self.nar("When repeats are few, it stays logarithmic, and the extra space is constant.", [self.hush(), FadeIn(t1)])

    # ---------------- minimum ----------------
    def mincode(self):
        return code(["int findMin(vector<int>& a) {",
                     "    int lo = 0, hi = a.size() - 1;",
                     "    int best = INT_MAX;",
                     "    while (lo <= hi) {",
                     "        int mid = lo + (hi - lo) / 2;",
                     "        if (a[lo] <= a[hi]) {",
                     "            best = min(best, a[lo]);",
                     "            break;",
                     "        }",
                     "        if (a[lo] <= a[mid]) {",
                     "            best = min(best, a[lo]);",
                     "            lo = mid + 1;",
                     "        } else {",
                     "            best = min(best, a[mid]);",
                     "            hi = mid - 1;",
                     "        }",
                     "    }",
                     "    return best;",
                     "}"], y=2.55, lh=0.32)

    def sc03a_min(self):
        title = self.title_bar("Minimum of a rotated array", "the problem and the idea")
        W = Win(ROT, 0, 1.2, w=1.0, fs=32)
        left = SurroundingRectangle(VGroup(*W.A.r[:4]), color=GRNc, stroke_width=6, buff=0.08)
        say = self.talk(0, -0.5, 28, 12)
        scan = tex(r"\text{scan and keep the smallest: } O(n)", 0, -1.5, 40, REDc, 10)
        self.nar("The values are distinct and rotated, and we want the smallest one.", [FadeIn(title), FadeIn(W.g)])
        self.nar("Scanning every element and keeping the smallest works, but costs order n.", FadeIn(scan))
        self.nar("Again one side of mid is sorted.",
                 lambda: [FadeIn(W.md.g), Create(left)] + W.paint(0, 6, 3) + say("left side 4 5 6 7 is sorted", GRNc)())
        self.nar("A sorted stretch needs no search: its smallest value is simply its first one.",
                 [W.A.r[0].animate.set_fill(GLD, 0.5), say("its minimum is a[lo] = 4")])
        self.nar("So we record four as a candidate and throw the whole stretch away.",
                 lambda: [FadeOut(left), FadeOut(W.md.g)] + W.paint(4, 6) + say("best = 4, search indices 4 to 6")())
        self.nar("Nothing is lost, because no value in that stretch can beat its first value.",
                 say("every discarded value is at least 4", GRNc))

    def sc03b_min_code(self):
        title = self.title_bar("Minimum of a rotated array", "dry run and code")
        W = Win(ROT)
        W2 = Win([6, 7, 0, 1, 2, 4, 5])
        cp = self.mincode()
        best = Var("best", "INT_MAX", P2(-4.6, 2.75), GRNc, 30)
        say = self.talk(-3.25, -1.9)

        def step(W, lo, hi, m, ln, s, col=GLD):
            return lambda: [cp.show(ln), W.mid(m)] + W.lh(lo, hi) + W.paint(lo, hi, m) + say(s, col)()
        self.nar("The code keeps the best value seen so far.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(cp.g), FadeIn(best.t)], lambda: [cp.show(2), FadeIn(W.md.g)] + W.inp())
        self.nar("Mid is three. The window is not sorted, but its left side is.",
                 step(W, 0, 6, 3, 4, "mid = 3, a[mid] = 7"), lambda: [cp.show(5)] + say("a[lo] = 4 > a[hi] = 2")(),
                 lambda: [cp.show(9)] + say("4 <= 7: left side sorted", GRNc)())
        self.nar("So best becomes four and lo jumps past mid.",
                 lambda: [cp.show(10), best.set(4)], lambda: [cp.show(11)] + W.lh(4, 6) + W.paint(4, 6))
        self.nar("Now the whole window, zero to two, is already sorted.",
                 step(W, 4, 6, 5, 5, "a[lo] = 0 <= a[hi] = 2", GRNc))
        self.nar("So best becomes zero, we break, and return zero.",
                 lambda: [cp.show(6), best.set(0)] + W.paint(4, 6, ans=(4,)), lambda: cp.show(7),
                 lambda: [cp.show(17)] + say("return 0", GRNc)())
        self.nar("A second rotation exercises the other branch.",
                 lambda: [FadeOut(W.g), FadeOut(W.lo.g), FadeOut(W.hi.g), FadeOut(W.md.g), FadeIn(W2.g), best.set("INT_MAX")] + say("6 7 0 1 2 4 5")())
        self.nar("Here a lo is six and a mid is one, so the left side has the drop and the right side is sorted.",
                 lambda: (W2.place(0, 6, 3), [FadeIn(W2.md.g)] + W2.inp())[1],
                 step(W2, 0, 6, 3, 12, "a[lo] = 6 > a[mid] = 1", REDc))
        self.nar("The sorted right side starts at mid, so mid is its smallest, and we search left of it.",
                 lambda: [cp.show(13), best.set(1)], lambda: [cp.show(14)] + W2.lh(0, 2) + W2.paint(0, 2))
        self.nar("Then the left side six and seven is sorted, giving six, which does not beat one.",
                 step(W2, 0, 2, 1, 10, "min(1, 6) = 1"), lambda: [cp.show(11)] + W2.lh(2, 2) + W2.paint(2, 2))
        self.nar("The last element is zero, and that is the answer.",
                 step(W2, 2, 2, 2, 6, "a[2] = 0"), lambda: [best.set(0)] + W2.paint(2, 2, ans=(2,)),
                 lambda: [cp.show(17)] + say("return 0", GRNc)())

    def sc03c_min_edges(self):
        title = self.title_bar("Minimum of a rotated array", "edge cases and cost")
        rows = self.cases([
            (mini([1, 2, 3, 4], green=(0,)), "Not rotated: the first test fires at once, answer a[0]"),
            (mini([2, 1], green=(1,)), "Two elements: mid = lo, best = 2, then 1 wins"),
            (mini([7], green=(0,)), "One element: it is the minimum"),
            (mini([2, 2, 0, 2], red=(0, 1, 3)), "With repeats, shrink equal ends first, worst case O(n)"),
        ])
        cost_ = self.costs(r"O(\log n)", r"O(1)", -2.7)
        self.nar("If the array is not rotated, we finish in one round.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("With two elements the code still records both candidates.", FadeIn(rows[1]))
        self.nar("One element returns immediately.", FadeIn(rows[2]))
        self.nar("Repeated values hit the same problem as before, and this code assumes distinct values.", FadeIn(rows[3]))
        self.nar("The time is order log n and the extra space is constant.", FadeIn(cost_))

    # ---------------- rotation count ----------------
    def sc04a_count(self):
        title = self.title_bar("How many rotations?", "the problem and the idea")
        A = AV([0, 1, 2, 4, 5, 6, 7], cx=0, y=0.9, w=1.0, fs=32)
        cnt = Var("rotations to the right", 0, P2(-2.4, 2.5), GLD, 32)
        mark = Ptr(A, "minimum", 0, GRNc)
        say = self.talk(0, -1.9, 28, 12)
        eq = tex(r"\text{rotations} = \text{index of the minimum} = 4", 0, -2.8, 42, GRNc, 12)

        def rot(k):
            def f():
                old = list(A.t)
                anims = [old[i].animate(path_arc=-PI / 4).move_to(A.c[(i + 1) % 7]) for i in range(7)]
                A.t = [old[(i - 1) % 7] for i in range(7)]
                return anims + [cnt.set(k), mark.to(k)]
            return f
        self.nar("A sorted array of distinct values was rotated to the right some number of times.",
                 [FadeIn(title), FadeIn(A.g), FadeIn(mark.g), FadeIn(cnt.t)])
        self.nar("Watch the smallest value as we rotate once, twice, three and four times.",
                 rot(1), rot(2), rot(3), rot(4))
        self.nar("Every rotation moves it one step right, so its index counts the rotations.",
                 [A.r[4].animate.set_fill(GRNc, 0.5), FadeIn(eq)])
        self.nar("Scanning for it costs order n, but binary search finds its position in order log n.",
                 say("find the position of the minimum, not just its value"))
        self.nar("We compare a mid with a hi: if a mid is larger, the drop is to the right of mid.",
                 say("a[mid] > a[hi]: minimum is right of mid", GLD))
        self.nar("Otherwise mid to hi is sorted, so the minimum is mid or something before it.",
                 say("a[mid] <= a[hi]: minimum is at mid or left", BLUEc))

    def sc04b_count_code(self):
        title = self.title_bar("How many rotations?", "dry run and code")
        W = Win(ROT)
        cp = code(["int rotations(vector<int>& a) {",
                   "    int lo = 0, hi = a.size() - 1;",
                   "    while (lo < hi) {",
                   "        int mid = lo + (hi - lo) / 2;",
                   "        if (a[mid] > a[hi])",
                   "            lo = mid + 1;",
                   "        else hi = mid;",
                   "    }",
                   "    return lo;",
                   "}"], y=1.9, lh=0.42)
        say = self.talk(-3.25, -1.9)

        def step(lo, hi, m, ln, s, col=GLD):
            return lambda: [cp.show(ln), W.mid(m)] + W.lh(lo, hi) + W.paint(lo, hi, m) + say(s, col)()
        self.nar("The loop runs while at least two candidates remain.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(cp.g)], lambda: [cp.show(2), FadeIn(W.md.g)] + W.inp())
        self.nar("Seven is larger than two, so the minimum is to the right, and lo becomes four.",
                 step(0, 6, 3, 4, "7 > 2"), lambda: [cp.show(5)] + W.lh(4, 6) + W.paint(4, 6))
        self.nar("Mid is five, one is not larger than two, so hi becomes five.",
                 step(4, 6, 5, 4, "1 <= 2"), lambda: [cp.show(6)] + W.lh(4, 5) + W.paint(4, 5))
        self.nar("Mid is four, zero is not larger than one, so hi becomes four.",
                 step(4, 5, 4, 4, "0 <= 1"), lambda: [cp.show(6)] + W.lh(4, 4) + W.paint(4, 4))
        self.nar("The two ends meet, and we return index four.",
                 lambda: [cp.show(8), FadeOut(W.md.g)] + W.paint(4, 4, ans=(4,)) + say("return 4", GRNc)())
        self.nar("Why compare with a hi rather than a lo?", [self.ask("Would comparing with a[lo] work?", "thinking")])
        self.nar("In a sorted window a mid exceeds a lo, just as when the drop is on the right, so it is ambiguous.",
                 say("[1,2,3], [2,3,1]: a[mid] > a[lo] in both", REDc))
        self.nar("Comparing with a hi separates the two cases cleanly.", [self.hush(), say("[1, 2, 3]: 2 <= 3    [2, 3, 1]: 3 > 1", GRNc)])

    def sc04c_count_edges(self):
        title = self.title_bar("How many rotations?", "edge cases and cost")
        rows = self.cases([
            (mini([1, 2, 3, 4], green=(0,)), "Not rotated: the answer is 0"),
            (mini([2, 3, 4, 1], green=(3,)), "Rotated n - 1 times: the answer is n - 1"),
            (mini([9], green=(0,)), "One element: the loop never runs, answer 0"),
            (mini([1, 1, 0, 1], red=(0, 1, 3)), "Repeats can hide the true drop: assume distinct"),
        ])
        cost_ = self.costs(r"O(\log n)", r"O(1)", -2.7)
        self.nar("An unrotated array gives zero, because hi keeps moving down to lo.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("The largest possible rotation puts the minimum at the end.", FadeIn(rows[1]))
        self.nar("A single element needs no comparison.", FadeIn(rows[2]))
        self.nar("This code assumes the values are distinct.", FadeIn(rows[3]))
        self.nar("The time is order log n with constant extra space.", FadeIn(cost_))

    # ---------------- single element ----------------
    def sc05a_single(self):
        title = self.title_bar("The single element", "the problem")
        A = AV([1, 1, 2, 2, 3, 4, 4], cx=0, y=1.2, w=1.0, fs=32)
        say = self.talk(0, -0.5, 28, 12)
        acc = [1, 0, 2, 0, 3, 7, 3]
        scan = [A.r[i].animate.set_stroke(GLD, 6) for i in range(7)]
        cost_ = tex(r"\text{XOR of everything: correct, but } O(n)", 0, -1.6, 40, REDc, 11)

        def xor(i):
            return lambda: [scan[i]] + say(f"XOR so far: {acc[i]}")()
        self.nar("In this sorted array every value appears exactly twice, except one that appears once.",
                 [FadeIn(title), FadeIn(A.g)], A.r[4].animate.set_fill(GLD, 0.45))
        self.nar("A simple method XORs all values: each pair cancels to zero and the single one survives.",
                 xor(0), xor(1), xor(2), xor(3), xor(4), xor(5), xor(6))
        self.nar("It is short and correct, but it reads every element.", FadeIn(cost_))
        self.nar("It never uses the fact that the array is sorted, which is what lets us do better.",
                 say("sorted: equal values sit side by side", GRNc))

    def sc05b_single_idea(self):
        title = self.title_bar("The single element", "the idea")
        A = AV([1, 1, 2, 2, 3, 4, 4], cx=0, y=0.8, w=1.0, fs=32)

        def pair(i, col):
            return SurroundingRectangle(VGroup(A.r[i], A.r[i + 1]), color=col, stroke_width=5, buff=0.04)
        p0, p2, p5 = pair(0, GRNc), pair(2, GRNc), pair(5, REDc)
        ev = txt("pairs start at even 0, 2", -2.0, 2.2, 26, GRNc, 4.5)
        od = txt("pair starts at odd 5", 2.4, 2.2, 26, REDc, 4)
        say = self.talk(0, -1.1, 28, 12)
        say2 = self.talk(0, -1.9, 28, 12)
        self.nar("Number the positions from zero and look at where the pairs begin.", [FadeIn(title), FadeIn(A.g)])
        self.nar("Before the single value, every pair starts at an even index.", [Create(p0), Create(p2), FadeIn(ev)])
        self.nar("The single value takes one seat, so every later pair starts at an odd index.",
                 [A.r[4].animate.set_fill(GLD, 0.5), Create(p5), FadeIn(od)])
        self.nar("So an even index answers a yes or no question: does its partner sit just to the right?",
                 say("even i: is a[i] == a[i+1] ?"))
        self.nar("Yes means the single value is further right. No means it is here or further left.",
                 say("yes: go right, past both", GRNc), say2("no: keep i and everything left", GLD))
        self.nar("The answers read yes, yes, then no forever, so binary search finds the first no.",
                 say("index 0 yes, index 2 yes, index 4 no"), say2("the first no is the single element", GRNc))

    def sc05c_single_code(self):
        title = self.title_bar("The single element", "dry run and code")
        W = Win([1, 1, 2, 2, 3, 4, 4])
        cp = code(["int single(vector<int>& a) {",
                   "    int lo = 0, hi = a.size() - 1;",
                   "    while (lo < hi) {",
                   "        int mid = lo + (hi - lo) / 2;",
                   "        if (mid % 2 == 1) mid--;",
                   "        if (a[mid] == a[mid + 1])",
                   "            lo = mid + 2;",
                   "        else hi = mid;",
                   "    }",
                   "    return a[lo];",
                   "}"], y=1.95, lh=0.4)
        say = self.talk(-3.25, -1.9)

        def step(lo, hi, m, ln, s, col=GLD):
            return lambda: [cp.show(ln), W.mid(m)] + W.lh(lo, hi) + W.paint(lo, hi, m) + say(s, col)()
        self.nar("The code keeps lo and hi on even positions.",
                 [FadeIn(title), FadeIn(W.g), FadeIn(cp.g)], lambda: [cp.show(1), FadeIn(W.md.g)] + W.inp())
        self.nar("The middle is three. What if mid is odd?",
                 step(0, 6, 3, 3, "mid = 3"), [self.ask("What if mid is odd?")])
        self.nar("We step back one, to the even index two, so we are testing the start of a pair.",
                 [self.hush()], step(0, 6, 2, 4, "3 is odd, use mid = 2"))
        self.nar("Both values are two, so the pair is intact and lo jumps to four.",
                 step(0, 6, 2, 5, "a[2] = a[3] = 2", GRNc), lambda: [cp.show(6)] + W.lh(4, 6) + W.paint(4, 6, 2))
        self.nar("Now mid is five, odd again, so we use four.",
                 step(4, 6, 5, 3, "mid = 5"), step(4, 6, 4, 4, "5 is odd, use mid = 4"))
        self.nar("Three and four differ, so the single value is at four or before, and hi becomes four.",
                 step(4, 6, 4, 5, "a[4] = 3, a[5] = 4 differ", REDc), lambda: [cp.show(7)] + W.lh(4, 4) + W.paint(4, 4, 4))
        self.nar("The ends meet, and we return three.",
                 lambda: [cp.show(9), FadeOut(W.md.g)] + W.paint(4, 4, ans=(4,)) + say("return a[4] = 3", GRNc)())

    def sc05d_single_edges(self):
        title = self.title_bar("The single element", "edge cases and cost")
        rows = self.cases([
            (mini([1, 2, 2, 3, 3], green=(0,)), "Single at the front: mid 2, then mid 0, both say no"),
            (mini([1, 1, 2, 2, 3], green=(4,)), "Single at the end: every test says yes"),
            (mini([5], green=(0,)), "One element: the loop never runs"),
            (mini([1, 1, 2, 2], red=(0, 1, 2, 3)), "Even length cannot happen: pairs plus one is odd"),
        ])
        cost_ = self.costs(r"O(\log n)", r"O(1)", -2.7)
        self.nar("If the single value is first, every test says no and hi falls to zero.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("If it is last, every test says yes and lo climbs to the end.", FadeIn(rows[1]))
        self.nar("With one element we return it directly.", FadeIn(rows[2]))
        self.nar("Since mid is below hi, the neighbour mid plus one always exists.", FadeIn(rows[3]))
        self.nar("The time is order log n with constant extra space.", FadeIn(cost_))

    # ---------------- peak ----------------
    def hill(self, x0=-5.75):
        vals = [1, 2, 3, 5, 4, 2, 6, 1]
        x = lambda i: x0 + i * 0.75
        base, unit = -0.65, 0.4
        bars = [Rectangle(width=0.55, height=v * unit, color=BLUEc, stroke_width=2.5).set_fill(BLUEc, 0.35).move_to(P2(x(i), base + v * unit / 2)) for i, v in enumerate(vals)]
        labs = [Text(str(v), font_size=24).move_to(P2(x(i), base + v * unit + 0.22)) for i, v in enumerate(vals)]
        ix = [Text(str(i), font_size=20, color=GREY_C).move_to(P2(x(i), base - 0.25)) for i in range(8)]

        def paint(a, b, m=None, ans=()):
            out = []
            for i in range(8):
                on = a <= i <= b
                col = GRNc if i in ans else (GLD if i == m else (BLUEc if on else REDc))
                out.append(bars[i].animate.set_fill(col, 0.65 if (i in ans or i == m) else (0.35 if on else 0.15)).set_stroke(col, 2.5, opacity=1 if (on or i in ans) else 0.5))
            return out
        return vals, x, base, unit, bars, labs, ix, paint

    def sc06a_peak(self):
        title = self.title_bar("Find a peak element", "the problem")
        vals, x, base, unit, bars, labs, ix, paint = self.hill(-2.6)
        inf = [tex(r"-\infty", -3.35, base + 0.35, 32, GREY_B), tex(r"-\infty", 3.4, base + 0.35, 32, GREY_B)]
        say = self.talk(0, -1.7, 28, 12)
        cost_ = tex(r"\text{check every element against its neighbours: } O(n)", 0, -2.65, 38, REDc, 12)
        self.nar("A peak is an element larger than both of its neighbours.",
                 [FadeIn(title), *[FadeIn(m) for m in bars + labs + ix]], lambda: paint(0, 7, ans=(3, 6)))
        self.nar("Outside the array counts as minus infinity, and neighbouring values are never equal.",
                 [FadeIn(inf[0]), FadeIn(inf[1])])
        self.nar("We may return the index of any peak. This array has two, at three and at six.",
                 say("any peak is a correct answer"), say("peaks at index 3 and index 6"))
        self.nar("The simple approach walks along until the values stop rising, which takes order n.", FadeIn(cost_))
        self.nar("The array is not sorted, so can halving work at all?",
                 FadeOut(cost_), self.ask("Binary search on unsorted data?", "surprised", y=-3.35))
        self.nar("Yes, because we only need one peak, and the slope at mid points towards one.",
                 [self.hush(), say("follow the uphill direction", GRNc)])

    def sc06b_peak_idea(self):
        title = self.title_bar("Find a peak element", "the idea")
        vals, x, base, unit, bars, labs, ix, paint = self.hill(-2.6)
        up = arr(P2(x(3) + 0.1, 2.3), P2(x(4) + 0.5, 1.8), GLD, 6)
        say = self.talk(0, -1.7, 28, 12)
        say2 = self.talk(0, -2.4, 28, 12)
        self.nar("Take mid and compare it with its right neighbour.",
                 [FadeIn(title), *[FadeIn(m) for m in bars + labs + ix]], lambda: paint(0, 7, 1))
        self.nar("If the right neighbour is bigger, we are climbing, so walk uphill to the right.",
                 say("a[1] = 2 < a[2] = 3: rising", GLD))
        self.nar("That climb cannot go on forever: it either tops out, or reaches the last element.",
                 say2("the last element beats minus infinity", GRNc), lambda: paint(2, 7))
        self.nar("Either way there is a peak strictly to the right of mid, so we drop the rest.",
                 say("keep indices mid + 1 to hi", GRNc))
        self.nar("If the right neighbour is smaller, mid itself already beats it.",
                 lambda: paint(0, 7, 3) + say("a[3] = 5 > a[4] = 4: falling", GLD)() + say2("")())
        self.nar("Climbing leftwards from mid then ends in a peak at mid or before it.",
                 lambda: paint(0, 3) + say("keep indices lo to mid", GRNc)())
        self.nar("So the window always contains a peak, and when one element is left, it is that peak.",
                 say2("invariant: a peak lives inside the window", GRNc))

    def sc06c_peak_code(self):
        title = self.title_bar("Find a peak element", "dry run and code")
        vals, x, base, unit, bars, labs, ix, paint = self.hill(-5.75)

        def ptr(name, col):
            a = arrow_c(P2(0, -0.45), P2(0, 0.0), col, 4, 0.18)
            t = Text(name, font_size=24, color=col).next_to(a, DOWN, buff=0.05)
            return VGroup(a, t)
        lo, hi = ptr("lo", GLD), ptr("hi", GLD)
        at = lambda g, i, dx=0.0: g.animate.move_to(P2(x(i) + dx, -1.45))
        lo.move_to(P2(x(0), -1.45))
        hi.move_to(P2(x(7), -1.45))
        mm = Triangle(color=BLUEc).set_fill(BLUEc, 1).scale(0.14).rotate(PI)
        mm.move_to(P2(x(3), base + 5 * unit + 0.65))
        md = VGroup(mm, Text("mid", font_size=22, color=BLUEc).next_to(mm, UP, buff=0.05))
        mid = lambda i: md.animate.move_to(P2(x(i), base + vals[i] * unit + 0.8))
        cp = code(["int peak(vector<int>& a) {",
                   "    int lo = 0, hi = a.size() - 1;",
                   "    while (lo < hi) {",
                   "        int mid = lo + (hi - lo) / 2;",
                   "        if (a[mid] < a[mid + 1])",
                   "            lo = mid + 1;",
                   "        else hi = mid;",
                   "    }",
                   "    return lo;",
                   "}"], y=1.9, lh=0.4, x=0.6, w=5.9)
        say = self.talk(-3.0, -2.35)
        self.nar("The code is very short.",
                 [FadeIn(title), *[FadeIn(m) for m in bars + labs + ix], FadeIn(cp.g)])
        self.nar("lo starts at zero and hi at seven.", lambda: [cp.show(1), FadeIn(lo), FadeIn(hi)])
        self.nar("Mid is three, and five is not smaller than four, so hi moves to three.",
                 lambda: [cp.show(3), FadeIn(md)] + paint(0, 7, 3) + say("mid = 3: 5 > 4")(),
                 lambda: [cp.show(6), at(hi, 3)] + paint(0, 3, 3))
        self.nar("Mid is one, two is smaller than three, so lo moves to two.",
                 lambda: [mid(1), cp.show(4)] + paint(0, 3, 1) + say("mid = 1: 2 < 3")(),
                 lambda: [cp.show(5), at(lo, 2)] + paint(2, 3))
        self.nar("Mid is two, three is smaller than five, so lo moves to three.",
                 lambda: [mid(2), cp.show(4)] + paint(2, 3, 2) + say("mid = 2: 3 < 5")(),
                 lambda: [cp.show(5), at(lo, 3, -0.2), at(hi, 3, 0.2), FadeOut(md)] + paint(3, 3))
        self.nar("The loop ends with lo equal to hi, and index three is a peak.",
                 lambda: [cp.show(8)] + paint(3, 3, ans=(3,)) + say("return 3", GRNc)())
        self.nar("It never looked at index six, and that is fine, because any peak is accepted.",
                 lambda: paint(3, 3, ans=(3, 6)) + say("index 6 is also a peak")())

    def sc06d_peak_edges(self):
        title = self.title_bar("Find a peak element", "edge cases and cost")
        rows = self.cases([
            (mini([1, 2, 3, 4], green=(3,)), "Always rising: the last element is the peak"),
            (mini([4, 3, 2, 1], green=(0,)), "Always falling: the first element is the peak"),
            (mini([8], green=(0,)), "One element: it is a peak"),
            (mini([2, 2, 2], red=(0, 1, 2)), "Equal neighbours: the guarantee is gone"),
        ])
        cost_ = self.costs(r"O(\log n)", r"O(1)", -2.7)
        self.nar("A rising array ends in its peak.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("A falling array starts with it.", FadeIn(rows[1]))
        self.nar("A single element is a peak.", FadeIn(rows[2]))
        self.nar("What breaks if neighbours are equal?", [self.ask("What about 1 1 1 1 3?", "doubtful")])
        self.nar("A flat stretch gives no direction, so halving may walk away from the only peak.",
                 [FadeIn(rows[3]), FadeIn(txt("1 1 1 1 3: ties send us left, and index 0 is returned, not a peak", 0, -1.85, 24, GLD, 11))])
        self.nar("The time is order log n with constant extra space.", [self.hush(), FadeIn(cost_)])

    def sc90_recap(self):
        title = self.title_bar("Recap")
        rows = self.recap_rows([
            (mini(ROT, on=(0, 1, 2, 3)), "Rotated: one side is sorted, keep it if it can hold t"),
            (mini([3, 1, 3, 3, 3], on=(0, 4)), "Equal ends and middle: trim both ends"),
            (mini(ROT, green=(4,)), "Minimum: take a sorted side's first value, search the other"),
            (mini(ROT, green=(4,)), "Rotation count = index of the minimum"),
            (mini([1, 1, 2, 2, 3, 4, 4], green=(4,)), "Single element: pairs shift from even to odd starts"),
            (mini([1, 2, 3, 5, 4, 2, 6], green=(3, 6)), "Peak: follow the uphill side"),
        ])
        self.nar("To recap.", FadeIn(title))
        self.nar("In a rotated array one side is always sorted.", FadeIn(rows[0]))
        self.nar("Duplicates may force us to trim both ends.", FadeIn(rows[1]))
        self.nar("For the minimum, a sorted side offers its first value.", FadeIn(rows[2]))
        self.nar("The minimum's index is the rotation count.", FadeIn(rows[3]))
        self.nar("Pair positions locate a single element.", FadeIn(rows[4]))
        self.nar("Following the slope finds a peak.", FadeIn(rows[5]))

    def sc99_end(self):
        self.end_card("DSA 4.2", "Binary search on answers I")
