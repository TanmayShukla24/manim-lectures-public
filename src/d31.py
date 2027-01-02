from dsalib import *
from a3h import *
from dsa_up_p import Om


class D31(Om):
    def sc00_title(self):
        self.title_card("DSA 3.1", "Arrays: easy problems I")

    def sc00b_recap(self):
        h = self.title_bar("Where we are")
        A = AV([4, 7, 2, 9, 5], cx=-3.4, y=1.4, w=0.85)
        P = Ptr(A, "a[2]", 2, GLD, up=True)
        ax, g = growth(pos=P2(3.0, 1.3), w=3.6, h=2.0, show=("n2", "n"))
        br = badge("brute force", REDc, 24).move_to(P2(-2.0, -0.7))
        be = badge("remove repeated work", GRNc, 24).move_to(P2(2.4, -0.7))
        ar = arr(br.get_right() + RIGHT * 0.15, be.get_left() + LEFT * 0.15, GREY_B)
        tiles = VGroup()
        for k, n in enumerate(["largest", "second largest", "is it sorted", "remove duplicates", "rotate by one", "rotate by D", "move zeros", "linear search"]):
            r = RoundedRectangle(corner_radius=0.1, width=2.9, height=0.65, color=BLUEc, stroke_width=2).set_fill(BLUEc, 0.12)
            r.move_to(P2(-4.65 + 3.1 * (k % 4), -1.95 - 0.85 * (k // 4)))
            tiles.add(VGroup(r, txt(n, r.get_x(), r.get_y(), WHITE, 22).fit(2.7)))
        self.nar("Last time we met the array, a row of boxes read by index. We count cost by how it grows with n. And we start with brute force, then remove repeated work. Today we solve eight easy problems that build the basic habits.",
                 Q([FadeIn(h), FadeIn(A.g)], [FadeIn(P.g), A.fill(2, GLD)]),
                 [Create(ax), Create(g["n2"][0]), FadeIn(g["n2"][1]), Create(g["n"][0]), FadeIn(g["n"][1])],
                 Q(FadeIn(br), [Create(ar), FadeIn(be)]),
                 LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tiles], lag_ratio=0.15))

    def sc01_largest(self):
        h = self.title_bar("Largest element")
        vals = [3, 8, 1, 10, 6]
        A = AV(vals, cx=-3.2, y=0.7, w=1.0, fs=34)
        ask = txt("largest = ?", -3.2, -2.0, GLD, 32)
        br = tag("brute force", "sort, take the last", REDc)
        bc = cost("sorting", r"O(n \log n)", REDc, P2(-3.2, -3.0))
        g = tag("best", "one running maximum", GRNc)
        code = CP(["int best = a[0];",
                   "for (int i = 1; i < n; i++) {",
                   "    if (a[i] > best)",
                   "        best = a[i];",
                   "}",
                   "return best;"], 0.55, 1.8, lh=0.45)
        best = Var("best", 3, P2(-4.0, -2.0), GRNc, 36)
        P = Ptr(A, "i", 1, GLD)
        c = cost("time", r"O(n)", GRNc, P2(-3.2, -3.0))
        order = [2, 0, 4, 1, 3]

        def look(i):
            return lambda: [code.show(2), P.to(i), A.fill(i, GLD)] + ([A.clr(i - 1)] if i > 1 else [])

        def take(i):
            return lambda: [code.show(3), best.set(vals[i]), A.edge(i, GRNc)]

        self.nar("First, find the largest value. Sorting works, but it costs order n log n and does far more than we need. Instead, keep one variable called best, starting with the first element. Walk along the array. Whenever the current value beats best, replace it. At the end best holds ten, after a single pass.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(ask)],
                 Q([FadeIn(br)], lambda: [A.t[k].animate(path_arc=PI * 0.4).move_to(A.c[p]) for p, k in enumerate(order)] + [FadeIn(bc)],
                   lambda: [A.t[k].animate.move_to(A.c[k]) for k in range(5)]),
                 [FadeOut(br), FadeOut(bc), FadeOut(ask), FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(best.t), A.edge(0, GRNc)],
                 Q(lambda: [FadeIn(P.g), code.show(1), A.fill(1, GLD)]),
                 Q(look(1), take(1), look(2), look(3), take(3), look(4)),
                 lambda: [code.show(5), FadeOut(P.g), A.clr(4), A.edge(0, GREY_B), A.edge(1, GREY_B), A.fill(3, GRNc, 0.7), FadeIn(c)])

    def sc02_second(self):
        h = self.title_bar("Second largest")
        vals = [5, 9, 2, 9, 7]
        A = AV(vals, cx=-3.2, y=0.9, w=1.0, fs=34)
        g = tag("best", "two running values", GRNc)
        code = CP(["int first = INT_MIN, second = INT_MIN;",
                   "for (int x : a) {",
                   "    if (x > first) {",
                   "        second = first;",
                   "        first = x;",
                   "    } else if (x < first && x > second)",
                   "        second = x;",
                   "}"], 0.55, 1.9, lh=0.45)
        first = Var("first", "INT_MIN", P2(-4.6, -1.7), GRNc, 30)
        sec = Var("second", "INT_MIN", P2(-4.6, -2.3), GLD, 30)
        P = Ptr(A, "x", 0, BLUEc, up=True)
        say = lambda s, col=GREY_B: txt(s, -3.2, -3.0, col, 24)
        n2 = say("answer: 7, not 9", GLD)
        m1 = say("2 is not above second = 5: no change")
        m2 = say("9 equals first: no change")
        m3 = say("first = 9, second = 7", GRNc)

        def at(i, line):
            return lambda: [P.to(i), code.show(line), A.fill(i, BLUEc)] + ([A.clr(i - 1)] if i else [])

        self.nar("Next, find the second largest distinct value without sorting. Notice the two nines, so the answer is seven, not nine. We keep two variables, first and second. When a value beats first, the old first slides down to second. Otherwise, if it is below first but above second, it becomes second. A value equal to first changes nothing. One pass gives nine and seven. But what if all the values are equal? Then second is never updated, and INT_MIN tells us there is no second largest.",
                 [FadeIn(h), FadeIn(A.g)],
                 [A.fill(1, GLD), A.fill(3, GLD), FadeIn(n2)],
                 [FadeOut(n2), A.clr(1), A.clr(3), FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(first.t), FadeIn(sec.t)],
                 Q(lambda: [FadeIn(P.g), code.show(2), A.fill(0, BLUEc)], lambda: [code.show(4), first.set(5)],
                   at(1, 2), lambda: [code.show(3), sec.set(5), TransformFromCopy(first.t, sec.t.copy(), remover=True)], lambda: [code.show(4), first.set(9)]),
                 Q(at(2, 5), FadeIn(m1)),
                 Q(lambda: [FadeOut(m1)], at(3, 5), FadeIn(m2)),
                 Q(lambda: [FadeOut(m2)], at(4, 5), lambda: [code.show(6), sec.set(7)],
                   lambda: [FadeOut(P.g), A.clr(4), A.fill(1, GRNc), A.fill(4, GLD), FadeIn(m3)]),
                 self.ask("What if all values are equal?"),
                 lambda: [FadeOut(m3), FadeIn(say("all equal: second stays INT_MIN", REDc))])

    def sc03_sorted(self):
        h = self.title_bar("Is the array sorted?")
        vals = [1, 3, 3, 6, 5]
        A = AV(vals, cx=-3.2, y=0.5, w=1.0, fs=34)
        br = tag("brute force", "compare every pair", REDc)
        arcs = VGroup(*[ArcBetweenPoints(A.c[j] + UP * 0.55, A.c[i] + UP * 0.55, angle=PI * 0.55, color=REDc, stroke_width=3)
                        for i in range(5) for j in range(i + 1, 5)])
        le = VGroup(*[mt(r"\le" if k < 3 else r">", (A.c[k][0] + A.c[k + 1][0]) / 2, 1.35, GRNc if k < 3 else REDc, 40) for k in range(4)])
        g = tag("best", "compare neighbours", GRNc)
        code = CP(["for (int i = 1; i < n; i++) {",
                   "    if (a[i] < a[i - 1])",
                   "        return false;",
                   "}",
                   "return true;"], 0.55, 1.6, lh=0.48)
        P = Ptr(A, "i", 1, GLD)
        res = txt("return false", -3.2, -2.5, REDc, 34)
        c = cost("time", r"O(n)", GRNc, P2(-3.2, -3.1))

        def pair(i, col):
            return lambda: [P.to(i), code.show(1), A.fill(i, col), A.fill(i - 1, col)] + ([A.clr(i - 2)] if i > 1 else [])

        self.nar("Now check that the array never decreases. Comparing every pair is wasteful. If each element is at least as big as the one before it, the whole array is sorted. So we compare neighbours only. At six and five the rule breaks, and we return false immediately.",
                 [FadeIn(h), FadeIn(A.g)],
                 [FadeIn(br), Create(arcs)],
                 Q([FadeOut(arcs), FadeOut(br)], LaggedStart(*[FadeIn(x) for x in le[:3]], lag_ratio=0.5)),
                 Q(lambda: [FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(P.g)], pair(1, GRNc), pair(2, GRNc), pair(3, GRNc)),
                 Q(pair(4, REDc), FadeIn(le[3]), lambda: [code.show(2), FadeIn(res), FadeIn(c)]))

    def sc04_dedup(self):
        h = self.title_bar("Remove duplicates from a sorted array")
        vals = [1, 1, 2, 2, 2, 3, 4, 4]
        A = AV(vals, cx=-3.25, y=0.4, w=0.76, fs=30)
        br = tag("better", "a set", GLD)
        st = txt("set = { 1, 2, 3, 4 }   extra memory", -3.2, -1.6, PUR, 26)
        gtag = tag("best", "two pointers in place", GRNc)
        code = CP(["int slow = 0;",
                   "for (int fast = 1; fast < n; fast++) {",
                   "    if (a[fast] != a[slow]) {",
                   "        slow++;",
                   "        a[slow] = a[fast];",
                   "    }",
                   "}",
                   "return slow + 1;"], 0.55, 1.8, lh=0.45)
        S = Ptr(A, "slow", 0, PUR, up=True)
        F = Ptr(A, "fast", 1, GLD)
        cnt = Var("unique count", 1, P2(-4.7, -2.4), GRNc, 30)
        c = cost("time", r"O(n),\ \text{extra memory } O(1)", GRNc, P2(-3.2, -3.1))
        steps = []
        slow = 0
        arr_ = list(vals)

        def same(f, s):
            return lambda: [F.to(f), code.show(2)]

        def found(f, s):
            def go():
                new = A.t[f].copy().move_to(A.c[s])
                old = A.t[s]
                A.t[s] = new
                return [FadeOut(old), TransformFromCopy(A.t[f], new), code.show(4)]
            return go

        for f in range(2, 8):
            if arr_[f] != arr_[slow]:
                slow += 1
                arr_[slow] = arr_[f]
                steps.append(same(f, slow))
                steps.append((lambda s: lambda: [S.to(s), code.show(3), cnt.set(s + 1)])(slow))
                steps.append(found(f, slow))
            else:
                steps.append(same(f, slow))
        assert arr_[:4] == [1, 2, 3, 4] and len(steps) == 12
        groups = [(0, 2, BLUEc), (2, 5, GLD), (5, 6, PUR), (6, 8, GRNc)]

        self.nar("Here the array is sorted, and we must keep each value once, in place. A set would work, but it uses extra memory. Since the array is sorted, copies sit side by side. A slow pointer marks the last unique value. A fast pointer scans ahead. When fast finds a new value, we move slow forward and copy it there. At index two, fast sees a two, which differs from the one under slow. So slow moves to index one, and the two is written there. The next two values are also two, so fast walks past them and slow stays. Three and then four are new, so each is copied into the next free cell. The last four equals the value under slow, so it is skipped. The first four cells now hold one, two, three, four. What if the array is empty? This code assumes at least one element, so an empty array needs its own check that returns zero.",
                 [FadeIn(h), FadeIn(A.g)],
                 [FadeIn(br), FadeIn(st)],
                 [FadeOut(br), FadeOut(st)] + [A.fill(i, col, 0.4) for a, b, col in groups for i in range(a, b)],
                 lambda: clrs(A) + [FadeIn(gtag), FadeIn(code.g), code.show(0), FadeIn(S.g), FadeIn(cnt.t)],
                 Q(lambda: [FadeIn(F.g), code.show(1)], lambda: code.show(2)),
                 Q(lambda: code.show(3), lambda: code.show(4)),
                 steps[0],
                 Q(steps[1], steps[2]),
                 Q(*steps[3:5]),
                 Q(*steps[5:11]),
                 Q(*steps[11:]),
                 lambda: [FadeOut(F.g), FadeOut(S.g), code.show(7)] + fills(A, range(4), GRNc) + [A.t[i].animate.set_opacity(0.25) for i in range(4, 8)] + [FadeIn(c)],
                 self.ask("What if the array is empty?", "doubtful"),
                 lambda: [code.show(0)])

    def sc05_rotate_one(self):
        h = self.title_bar("Rotate left by one place")
        A = AV([1, 2, 3, 4, 5], cx=-3.2, y=0.0, w=1.0, fs=34)
        g = tag("best", "one temporary", GRNc)
        code = CP(["int t = a[0];",
                   "for (int i = 1; i < n; i++)",
                   "    a[i - 1] = a[i];",
                   "a[n - 1] = t;"], 0.55, 1.2, lh=0.5)
        box = Square(side_length=0.94, color=PUR, stroke_width=3).move_to(P2(A.c[0][0], 1.45))
        lab = txt("temp t", A.c[0][0] + 1.3, 1.45, PUR, 26)
        c = cost("time", r"O(n),\ \text{extra memory } O(1)", GRNc, P2(-3.2, -2.4))

        def move(i):
            def go():
                t = A.t[i]
                A.t[i - 1] = t
                return [t.animate.move_to(A.c[i - 1]), code.show(2)]
            return go

        def save():
            saved["t"] = A.t[0]
            return [saved["t"].animate.move_to(box), code.show(0)]

        def drop():
            A.t[4] = saved["t"]
            return [saved["t"].animate(path_arc=-PI * 0.35).move_to(A.c[4]), code.show(3)]
        saved = {}
        self.nar("Now rotate left by one place. We save the first element in a temporary variable. Every other element shifts one step left. Then the saved value drops into the last cell. That is order n time and constant memory.",
                 [FadeIn(h), FadeIn(A.g)],
                 Q([FadeIn(g), FadeIn(code.g), FadeIn(box), FadeIn(lab)], save),
                 Q(move(1), move(2), move(3), move(4)),
                 drop,
                 lambda: fills(A, range(5), GRNc, 0.35) + [FadeIn(c)])

    def sc06_rotate_d(self):
        h = self.title_bar("Rotate left by D places")
        A = AV([1, 2, 3, 4, 5, 6, 7], cx=-3.25, y=0.2, w=0.85, fs=32)
        dl = txt("D = 3", -3.2, -1.1, GLD, 30)
        br = tag("brute force", "one step, D times", REDc)
        bc = cost("time", r"O(n \cdot D)", REDc, P2(-3.2, -2.4))
        be = tag("better", "temporary array of D", GLD)
        tmp = VGroup(*[Square(side_length=0.8, color=PUR, stroke_width=3).move_to(A.c[i] + UP * 1.3) for i in range(3)])
        em = cost("extra memory", r"O(D)", GLD, P2(-3.2, -2.4))
        g = tag("best", "three reversals", GRNc)
        code = CP(["D %= n;",
                   "reverse(a.begin(), a.begin() + D);",
                   "reverse(a.begin() + D, a.end());",
                   "reverse(a.begin(), a.end());"], 0.55, 1.2, lh=0.55)
        c = cost("time", r"O(n),\ \text{extra memory } O(1)", GRNc, P2(-3.2, -3.1))
        mod = mt(r"D = 10 \;\Rightarrow\; 10 \bmod 7 = 3", -3.2, -2.2, GLD, 40)
        copies = VGroup()

        def one_step():
            return [A.t[i].animate(path_arc=PI * 0.35).move_to(A.c[(i - 1) % 7]) for i in range(7)]

        def up():
            copies.add(*[A.t[i].copy() for i in range(3)])
            return [TransformFromCopy(A.t[i], copies[i].shift(UP * 1.3)) for i in range(3)]

        def rev(l, r, line):
            steps = []
            i, j = l, r
            first = True
            while i < j:
                steps.append((lambda i, j, first: lambda: arcswap(A, i, j) + ([code.show(line)] + clrs(A) + fills(A, [], GLD) if False else [code.show(line)]))(i, j, first))
                i, j = i + 1, j - 1
                first = False
            return steps

        def mark(l, r, line):
            return lambda: [code.show(line)] + [A.fill(k, GLD, 0.4) if l <= k <= r else A.clr(k) for k in range(7)]

        self.nar("Next, rotate the array left by D places. Rotating one step D times costs order n times D. A temporary array of D elements is faster but uses extra memory. There is a neater trick. First reverse the first D elements. Then reverse the rest. Finally reverse the whole array. We get four, five, six, seven, one, two, three. Why do three reversals work? The first two turn each block backwards, and the last one swaps the blocks and turns them forward again. If D is larger than n, take D modulo n first.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(dl)],
                 Q([FadeIn(br), FadeIn(bc)], one_step, lambda: [A.t[i].animate.move_to(A.c[i]) for i in range(7)]),
                 Q(lambda: [FadeOut(br), FadeOut(bc)], lambda: [FadeIn(be), FadeIn(tmp), FadeIn(em)], up),
                 Q(lambda: [FadeOut(be), FadeOut(tmp), FadeOut(copies), FadeOut(em)], lambda: [FadeIn(g), FadeIn(code.g)]),
                 Q(mark(0, 2, 1), *rev(0, 2, 1)),
                 Q(mark(3, 6, 2), *rev(3, 6, 2)),
                 Q(mark(0, 6, 3), *rev(0, 6, 3)),
                 lambda: fills(A, range(7), GRNc) + [FadeIn(c), code.off()],
                 self.ask("Why do three reversals work?", "thinking"),
                 lambda: fills(A, range(4), BLUEc, 0.6) + fills(A, range(4, 7), PUR, 0.6),
                 Q(self.hush(), lambda: [code.show(0), FadeIn(mod)]))

    def sc07_zeros(self):
        h = self.title_bar("Move zeros to the end")
        vals = [0, 1, 0, 3, 12]
        A = AV(vals, cx=-3.2, y=0.4, w=1.0, fs=34)
        be = tag("better", "copy into a second array", GLD)
        B = AV([1, 3, 12, 0, 0], cx=-3.2, y=-1.5, w=1.0, fs=34, idx=False)
        em = cost("extra memory", r"O(n)", GLD, P2(-3.2, -2.8))
        g = tag("best", "one write pointer", GRNc)
        code = CP(["int place = 0;",
                   "for (int i = 0; i < n; i++) {",
                   "    if (a[i] != 0) {",
                   "        swap(a[i], a[place]);",
                   "        place++;",
                   "    }",
                   "}"], 0.55, 1.8, lh=0.45)
        W = Ptr(A, "place", 0, PUR, up=True)
        P = Ptr(A, "i", 0, GLD)
        c = cost("time", r"O(n),\ \text{extra memory } O(1)", GRNc, P2(-3.2, -3.1))
        steps = []
        a = list(vals)
        place = 0
        for i in range(1, 5):
            steps.append((lambda i: lambda: [P.to(i), code.show(2)])(i))
            if a[i] != 0:
                a[i], a[place] = a[place], a[i]
                steps.append((lambda i, p: lambda: arcswap(A, i, p) + [code.show(3)])(i, place))
                place += 1
                steps.append((lambda p: lambda: [W.to(p) if p < 5 else FadeOut(W.g), code.show(4)])(place))
        assert a == [1, 3, 12, 0, 0]

        self.nar("Now push every zero to the end and keep the order of the others. A second array works but costs memory. Instead, a pointer called place marks the next spot for a non zero. We scan the array. Each non zero is swapped into place, and place moves forward. The result is one, three, twelve, zero, zero. Can a swap lose a value? No, a swap only exchanges two cells, and every cell from place up to i holds a zero.",
                 [FadeIn(h), FadeIn(A.g), A.fill(0, REDc, 0.4), A.fill(2, REDc, 0.4)],
                 Q([FadeIn(be), FadeIn(VGroup(*B.r))],
                   [TransformFromCopy(A.t[s], B.t[d]) for s, d in [(1, 0), (3, 1), (4, 2), (0, 3), (2, 4)]] + [FadeIn(em)]),
                 lambda: [FadeOut(be), FadeOut(*B.r, *B.t), FadeOut(em), FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(W.g)] + clrs(A),
                 Q(lambda: [FadeIn(P.g), code.show(1)], lambda: code.show(2)),
                 Q(*steps),
                 lambda: [FadeOut(P.g), code.off()] + fills(A, range(3), GRNc) + fills(A, [3, 4], GREY_D) + [FadeIn(c)],
                 self.ask("Can a swap lose a value?"),
                 lambda: [code.show(3)])

    def sc08_linear(self):
        h = self.title_bar("Linear search")
        vals = [7, 4, 9, 2]
        A = AV(vals, cx=-3.2, y=0.4, w=1.1, fs=36)
        tg = Var("target", 9, P2(-4.2, 2.0), GLD, 36)
        code = CP(["for (int i = 0; i < n; i++) {",
                   "    if (a[i] == target)",
                   "        return i;",
                   "}",
                   "return -1;"], 0.55, 1.4, lh=0.5)
        P = Ptr(A, "i", 0, GLD)
        r2 = txt("9 found: return 2", -3.2, -2.3, GRNc, 30)
        r1 = txt("no match anywhere: return -1", -3.2, -2.3, REDc, 30)
        c = cost("time", r"O(n)", GRNc, P2(-3.2, -3.1))

        def look(i, col=REDc):
            return lambda: [P.to(i), code.show(1), A.fill(i, col, 0.5)]

        self.nar("Last, find where a target first appears. We check each element from the left. When it matches, we return its index. If we reach the end, we return minus one. Unsorted data leaves no shortcut, so order n is the best possible.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(tg.t)],
                 Q(lambda: [FadeIn(code.g), code.show(0), FadeIn(P.g)], look(0), look(1)),
                 Q(look(2, GRNc), lambda: [code.show(2), FadeIn(r2)]),
                 Q(lambda: [FadeOut(r2), tg.set(5), P.to(0), code.show(0)] + clrs(A), look(0), look(1), look(2), look(3), lambda: [code.show(4), FadeIn(r1)]),
                 [FadeIn(c), FadeOut(P.g)])

    def sc90_recap(self):
        h = self.title_bar("Recap")
        lines = ["Largest and second largest keep running values.", "Sortedness needs only neighbour checks.", "Duplicates in a sorted array fall to two pointers.",
                 "Rotation is three reversals.", "Moving zeros is one write pointer.", "Linear search simply looks."]
        pics = [mini([3, 10, 6], {1: GRNc}), mini([1, 3, 6], {0: GLD, 1: GLD}), mini([1, 2, 3, 4], {0: GRNc, 1: GRNc, 2: GRNc, 3: GRNc}),
                mini([4, 5, 1, 2], {0: GLD, 1: GLD}), mini([1, 3, 0, 0], {0: GRNc, 1: GRNc}), mini([7, 4, 9], {2: GRNc})]
        rows = self.recap("", lines, pics)
        self.nar("To recap. Largest and second largest keep running values. Sortedness needs only neighbour checks. Duplicates in a sorted array fall to two pointers. Rotation is three reversals. Moving zeros is one write pointer. Linear search simply looks.",
                 FadeIn(h), FadeIn(rows[0]), FadeIn(rows[1]), FadeIn(rows[2]), FadeIn(rows[3]), FadeIn(rows[4]), FadeIn(rows[5]))

    def sc99_end(self):
        self.end_card("DSA 3.2", "Arrays: easy problems II")
