from dsalib import *
from a3h import *
from dsa_up_p import Om


class D32(Om):
    def sc00_title(self):
        self.title_card("DSA 3.2", "Arrays: easy problems II")

    def sc00b_recap(self):
        h = self.title_bar("Where we are")
        A = AV([1, 2, 3, 4, 5], cx=-3.2, y=1.2, w=0.9)
        S = Ptr(A, "slow", 0, PUR, up=True)
        F = Ptr(A, "fast", 1, GLD)
        keep = Var("largest", 5, P2(2.2, 1.2), GRNc, 36)
        rev = txt("three reversals", 3.2, 0.2, GLD, 28)
        names = ["merging", "arithmetic tricks", "XOR", "windows", "prefix sums"]
        tiles = VGroup(*[badge(n, BLUEc, 24) for n in names]).arrange(RIGHT, buff=0.35).move_to(P2(0, -2.4))
        self.nar("Last time we kept running values and used two pointers to edit an array in place. Three reversals rotated an array. Today we meet merging, arithmetic tricks, XOR, windows and prefix sums.",
                 Q([FadeIn(h), FadeIn(A.g), FadeIn(keep.t), FadeIn(S.g), FadeIn(F.g)], lambda: [S.to(1), F.to(3)]),
                 Q(lambda: [FadeOut(S.g), FadeOut(F.g), FadeIn(rev)] + arcswap(A, 0, 1),
                   lambda: arcswap(A, 2, 4), lambda: arcswap(A, 0, 4) + arcswap(A, 1, 3)),
                 LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in tiles], lag_ratio=0.35))

    def sc01_union(self):
        h = self.title_bar("Union of two sorted arrays")
        a, b = [1, 2, 2, 3, 5], [2, 3, 4, 6]
        A = AV(a, cx=-3.35, y=1.4, w=0.7, fs=28, idx=False)
        B = AV(b, cx=-3.7, y=-0.1, w=0.7, fs=28, idx=False)
        U = AV([1, 2, 3, 4, 5, 6], cx=-3.0, y=-2.2, w=0.7, fs=28, idx=False)
        for t in U.t:
            t.set_color(GRNc)
        la = txt("a", -5.9, 1.4, BLUEc, 30)
        lb = txt("b", -5.9, -0.1, PUR, 30)
        lu = txt("u", -5.9, -2.2, GRNc, 30)
        P = Ptr(A, "i", 0, GLD)
        R = Ptr(B, "j", 0, GLD)
        for p in (P, R):
            p.target = (lambda p: lambda i: p.A.c[i] + DOWN * 0.79)(p)
            p.jumpto(0)
        br = tag("first idea", "throw everything in a set", GLD, -3.2, 2.55)
        bc = cost("set", r"O((n+m)\log(n+m))", GLD, P2(-3.2, -3.1))
        g = tag("best", "merge with two pointers", GRNc, -3.2, 2.55)
        code = CP(["int i = 0, j = 0;",
                   "vector<int> u;",
                   "while (i < n && j < m) {",
                   "    int x;",
                   "    if (a[i] <= b[j]) x = a[i++];",
                   "    else x = b[j++];",
                   "    if (u.empty() || u.back() != x)",
                   "        u.push_back(x);",
                   "}",
                   "while (i < n) {",
                   "    if (u.empty() || u.back() != a[i])",
                   "        u.push_back(a[i]);",
                   "    i++;",
                   "}",
                   "while (j < m) {",
                   "    if (u.empty() || u.back() != b[j])",
                   "        u.push_back(b[j]);",
                   "    j++;",
                   "}"], 0.55, 2.9, lh=0.335)
        c = cost("time", r"O(n+m)", GRNc, P2(-3.2, -3.1))
        # trace of the merge
        trace, u, i, j = [], [], 0, 0
        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                src, k = "a", i
                x = a[i]
                i += 1
            else:
                src, k = "b", j
                x = b[j]
                j += 1
            new = not u or u[-1] != x
            if new:
                u.append(x)
            trace.append((src, k, new, len(u) - 1))
        tail = []
        for src, arr2, start in (("a", a, i), ("b", b, j)):
            for k in range(start, len(arr2)):
                new = not u or u[-1] != arr2[k]
                if new:
                    u.append(arr2[k])
                tail.append((src, k, new, len(u) - 1))
        assert u == [1, 2, 3, 4, 5, 6] and len(trace) == 8 and len(tail) == 1

        arrow1 = arr(P2(-5.0, 2.0), P2(-1.7, 2.0), BLUEc)
        arrow2 = arr(P2(-5.0, 0.45), P2(-2.4, 0.45), PUR)

        def take(src, k, new, pos, line=None):
            def go():
                X, Pt = (A, P) if src == "a" else (B, R)
                ln = line if line is not None else (4 if src == "a" else 5)
                out = [code.show(ln), X.fill(k, GLD)]
                if k + 1 < X.n:
                    out.append(Pt.to(k + 1))
                else:
                    out.append(FadeOut(Pt.g))
                if new:
                    out += [TransformFromCopy(X.t[k], U.t[pos]), U.fill(pos, GRNc, 0.25)]
                else:
                    out.append(X.fill(k, REDc, 0.6))
                return out
            return go

        self.nar("First, the union of two sorted arrays. A set collects every value, at a cost of order n log n. But both arrays are already sorted. We put a pointer at the start of each. We take the smaller value and advance that pointer. We skip a value if it equals the last one we wrote. Why is checking only the last one enough? The output grows in sorted order, so an equal value can only be sitting at its end. After the twos, three is written once, then four and five. When one array ends, we copy the rest of the other. The union is one, two, three, four, five, six.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(B.g), FadeIn(la), FadeIn(lb)],
                 [FadeIn(br), FadeIn(bc)],
                 LaggedStart(Create(arrow1), Create(arrow2), lag_ratio=0.4),
                 lambda: [FadeOut(br), FadeOut(bc), FadeOut(arrow1), FadeOut(arrow2), FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(P.g), FadeIn(R.g), FadeIn(lu), FadeIn(VGroup(*U.r))],
                 Q(*[take(*s) for s in trace[:2]]),
                 Q(*[take(*s) for s in trace[2:4]]),
                 self.ask("Why only check the last one?", x=-6.35, y=-3.25, side=1),
                 Wait(0.1),
                 Q(self.hush(), *[take(*s) for s in trace[4:]]),
                 Q(*[take(*s, line=15) for s in tail]),
                 lambda: [code.off(), FadeIn(c)] + fills(U, range(6), GRNc))

    def sc02_missing(self):
        h = self.title_bar("The missing number")
        A = AV([1, 2, 4, 5, 6], cx=-3.2, y=0.9, w=0.9, fs=32, idx=False)
        N = txt("N = 6, one of 1 to 6 is missing", -3.2, 1.9, GLD, 26)
        br = tag("brute force", "search for each number", REDc)
        bc = cost("time", r"O(n^2)", REDc, P2(-3.2, -3.0))
        g = tag("best", "compare two sums", GRNc)
        f = MathTex(r"1 + 2 + \cdots + N", r"=", r"\frac{N(N+1)}{2}", font_size=40).move_to(P2(-3.2, -0.4))
        v = mt(r"\frac{6 \cdot 7}{2} = 21", -3.2, -1.5, GLD, 40)
        d = mt(r"21 - 18 = 3", -3.2, -2.5, GRNc, 44)
        code = CP(["long long s = N * (N + 1LL) / 2;",
                   "for (int x : a)",
                   "    s -= x;",
                   "return s;"], 0.55, 1.5, lh=0.5)
        code2 = CP(["int x = 0;",
                    "for (int i = 1; i <= N; i++)",
                    "    x ^= i;",
                    "for (int v : a)",
                    "    x ^= v;",
                    "return x;"], 0.55, 1.5, lh=0.5)
        over = txt("N(N+1) can pass the int limit", 3.55, -1.0, REDc, 24)
        x1 = MathTex(r"1", r"\oplus", r"2", r"\oplus", r"3", r"\oplus", r"4", r"\oplus", r"5", r"\oplus", r"6", font_size=40).move_to(P2(-3.2, -0.6))
        x2 = MathTex(r"1", r"\oplus", r"2", r"\oplus", r"4", r"\oplus", r"5", r"\oplus", r"6", font_size=40).move_to(P2(-3.2, -1.5))
        x3 = mt(r"\text{all of it XORed together} = 3", -3.2, -2.5, GRNc, 40)

        def hunt(k):
            def go():
                have = [1, 2, 4, 5, 6]
                if k in have:
                    return clrs(A) + [A.fill(have.index(k), GLD)]
                return fills(A, range(5), REDc, 0.4)
            return go

        self.nar("Next, one number from one to N is missing. Searching for each number costs order n squared. The sum of one to N is N times N plus one over two. Here that is twenty one. The array sums to eighteen, so three is missing. For large N the sum can overflow an int, so use long long. XOR of all indices and all values gives the same answer without overflow. Why does only the missing number survive? Every other number appears twice, once as an index and once as a value, and a pair cancels to zero.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(N)],
                 Q([FadeIn(br), FadeIn(bc)], hunt(1), hunt(2), hunt(3)),
                 lambda: [FadeOut(br), FadeOut(bc), FadeIn(g), Write(f)] + clrs(A),
                 FadeIn(v),
                 Q(lambda: fills(A, range(5), BLUEc), lambda: [FadeIn(d), FadeIn(code.g), code.show(1)], lambda: code.show(2)),
                 lambda: [code.show(0), FadeIn(over)],
                 Q(lambda: [FadeOut(over), FadeOut(code.g), FadeOut(f), FadeOut(v), FadeOut(d), FadeIn(code2.g)] + clrs(A),
                   lambda: [FadeIn(x1), code2.show(2)], lambda: [FadeIn(x2), code2.show(4)],
                   lambda: [x1[k].animate.set_color(GREY_D) for k in (0, 2, 6, 8, 10)] + [x2[k].animate.set_color(GREY_D) for k in (0, 2, 4, 6, 8)] + [x1[4].animate.set_color(GRNc), FadeIn(x3), code2.show(5)]),
                 self.ask("Why does only 3 survive?"),
                 lambda: [x1[4].animate.scale(1.5)])

    def sc03_ones(self):
        h = self.title_bar("Most consecutive ones")
        vals = [1, 1, 0, 1, 1, 1, 0, 1]
        A = AV(vals, cx=-3.25, y=0.9, w=0.76, fs=30)
        g = tag("best", "a counter that resets", GRNc)
        code = CP(["int cur = 0, best = 0;",
                   "for (int x : a) {",
                   "    if (x == 1) cur++;",
                   "    else cur = 0;",
                   "    best = max(best, cur);",
                   "}",
                   "return best;"], 0.55, 1.8, lh=0.46)
        cur = Var("cur", 0, P2(-4.8, -1.6), GLD, 34)
        best = Var("best", 0, P2(-2.6, -1.6), GRNc, 34)
        P = Ptr(A, "x", 0, BLUEc)
        c = cost("time", r"O(n)", GRNc, P2(-3.2, -2.9))
        states, cu, be = [], 0, 0
        for x in vals:
            cu = cu + 1 if x == 1 else 0
            be = max(be, cu)
            states.append((cu, be))
        assert be == 3

        def step(i):
            def go():
                return [P.to(i), code.show(2 if vals[i] else 3), A.fill(i, GRNc if vals[i] else REDc, 0.45), cur.set(states[i][0])]

            def go2():
                return [code.show(4), best.set(states[i][1])]
            return [go, go2]

        self.nar("Now, the longest run of ones. We keep a current count. A one increases it, and a zero resets it. After every step we update the best. The answer here is three.",
                 [FadeIn(h), FadeIn(A.g)],
                 [FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(cur.t), FadeIn(best.t)],
                 Q(lambda: [FadeIn(P.g), code.show(1)], *step(0), *step(1), *step(2)),
                 Q(*step(3), *step(4), *step(5), *step(6), *step(7)),
                 lambda: [code.show(6), FadeOut(P.g), Create(frame(A, 3, 5, GLD)), FadeIn(c)])

    def sc04_single(self):
        h = self.title_bar("The single number")
        vals = [4, 1, 2, 1, 2]
        A = AV(vals, cx=-3.2, y=1.1, w=1.0, fs=34, idx=False)
        br = tag("first idea", "count with a hash map", GLD)
        counts = VGroup(*[badge(s, PUR, 24).move_to(P2(x, -0.7)) for s, x in [("4 : 1", -4.8), ("1 : 2", -3.2), ("2 : 2", -1.6)]])
        em = cost("extra memory", r"O(n)", GLD, P2(-3.2, -2.9))
        g = tag("best", "XOR everything", GRNc)
        r1 = mt(r"x \oplus x = 0", -4.4, -0.6, WHITE, 44)
        r2 = mt(r"x \oplus 0 = x", -1.8, -0.6, WHITE, 44)
        code = CP(["int x = 0;",
                   "for (int v : a)",
                   "    x ^= v;",
                   "return x;"], 0.55, 1.4, lh=0.55)
        x = Var("x", "0", P2(-4.5, -1.7), GRNc, 40)
        bits = lambda v: MathTex(r"\text{bits: }" + format(v, "03b"), font_size=40, color=GLD).move_to(P2(-1.9, -1.7))
        bt = bits(0)
        fin = mt(r"(1 \oplus 1) \oplus (2 \oplus 2) \oplus 4 = 4", -3.2, -0.6, GRNc, 42)
        c = cost("time", r"O(n),\ \text{extra memory } O(1)", GRNc, P2(-3.2, -2.9))
        order = [0, 1, 3, 2, 4]

        def xr(i):
            val = 0
            for k in range(i + 1):
                val ^= vals[k]
            return lambda: [A.fill(i, GLD), code.show(2), x.set(val), Transform(bt, bits(val))] + ([A.clr(i - 1)] if i else [])

        self.nar("Here every number appears twice except one. A hash map counts them, using extra memory. XOR does better. A number XOR itself is zero, and XOR with zero changes nothing. The order does not matter. So XOR of all elements cancels the pairs and leaves four.",
                 [FadeIn(h), FadeIn(A.g)],
                 [FadeIn(br), FadeIn(counts), FadeIn(em)],
                 [FadeOut(br), FadeOut(counts), FadeOut(em), FadeIn(g), FadeIn(code.g), code.show(0)],
                 Q(FadeIn(r1), FadeIn(r2)),
                 Q(lambda: [A.t[k].animate(path_arc=PI * 0.5).move_to(A.c[p]) for p, k in enumerate(order)],
                   lambda: [A.t[k].animate(path_arc=PI * 0.5).move_to(A.c[k]) for k in range(5)]),
                 Q(lambda: [FadeOut(r1), FadeOut(r2), FadeIn(x.t), FadeIn(bt)], xr(0), xr(1), xr(2), xr(3), xr(4),
                   lambda: [code.show(3), FadeIn(fin), A.clr(4), A.fill(0, GRNc)] + fills(A, [1, 2, 3, 4], GREY_D) + [FadeIn(c)]))

    def sc05_window(self):
        h = self.title_bar("Longest subarray with sum K (positives)")
        vals = [2, 3, 1, 1, 1, 4, 2]
        K = 6
        A = AV(vals, cx=-3.2, y=0.8, w=0.85, fs=30)
        kt = txt("K = 6", -5.6, 1.85, GLD, 30)
        br = tag("brute force", "every block", REDc, -2.9, 2.6)
        bc = cost("time", r"O(n^2)", REDc, P2(-3.2, -2.9))
        blocks = [(0, 1), (0, 4), (2, 6)]
        g = tag("best", "sliding window", GRNc, -2.9, 2.6)
        up = txt("add an element: sum goes up", -3.2, -0.7, GRNc, 26)
        dn = txt("remove an element: sum goes down", -3.2, -0.7, REDc, 26)
        code = CP(["int l = 0, best = 0;",
                   "long long s = 0;",
                   "for (int r = 0; r < n; r++) {",
                   "    s += a[r];",
                   "    while (s > K)",
                   "        s -= a[l++];",
                   "    if (s == K)",
                   "        best = max(best, r - l + 1);",
                   "}",
                   "return best;"], 0.55, 2.2, lh=0.43)
        s = Var("s", 2, P2(-4.8, -1.7), GLD, 34)
        best = Var("best", 0, P2(-2.6, -1.7), GRNc, 34)
        c = cost("time", r"O(n)", GRNc, P2(-3.2, -2.9))
        win = frame(A, 0, 0)
        tr, l, total, bst = [], 0, 0, 0
        for r in range(len(vals)):
            total += vals[r]
            tr.append(("add", r, l, total, bst))
            while total > K:
                total -= vals[l]
                l += 1
                tr.append(("del", r, l, total, bst))
            if total == K:
                bst = max(bst, r - l + 1)
                tr.append(("hit", r, l, total, bst))
        assert bst == 4
        by_r = lambda lo, hi: [e for e in tr if lo <= e[1] <= hi]

        def ev(e):
            kind, r, l, total, bst = e

            def go():
                line = {"add": 3, "del": 5, "hit": 7}[kind]
                out = [code.show(line)]
                if l <= r:
                    out.append(Transform(win, frame(A, l, r, GRNc if kind == "hit" else GLD)))
                out.append(best.set(bst) if kind == "hit" else s.set(total))
                return out
            return go

        def show_block(k):
            return lambda: [Transform(win, frame(A, *blocks[k], REDc))]

        self.nar("Next, find the longest block of positive numbers with sum K. Trying every block costs order n squared. Because all values are positive, growing a window only raises its sum. Shrinking it only lowers the sum. So we extend the right edge. While the sum exceeds K, we move the left edge. Whenever the sum equals K, we record the length. Each element enters and leaves once, so the cost is order n. Why does the left edge never move back? A block that was too big only gets bigger as the right edge moves on, because every value is positive.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(kt)],
                 Q(lambda: [FadeIn(br), FadeIn(bc), FadeIn(win.become(frame(A, *blocks[0], REDc)))], show_block(1), show_block(2)),
                 Q(lambda: [FadeOut(br), FadeOut(bc), FadeIn(g), FadeIn(up), Transform(win, frame(A, 0, 1))], lambda: Transform(win, frame(A, 0, 3))),
                 lambda: [FadeOut(up), FadeIn(dn), Transform(win, frame(A, 2, 3))],
                 Q(lambda: [FadeOut(dn), FadeIn(code.g), code.show(2), FadeIn(s.t), FadeIn(best.t), Transform(win, frame(A, 0, 0))], *[ev(e) for e in by_r(0, 2)]),
                 Q(*[ev(e) for e in by_r(3, 3)]),
                 Q(*[ev(e) for e in by_r(4, 6)]),
                 lambda: [code.show(9), Transform(win, frame(A, 1, 4, GRNc)), FadeIn(c)],
                 self.ask("Why never move l back?", "thinking"),
                 lambda: [code.show(5)])

    def sc06_prefix(self):
        h = self.title_bar("Sum K with negative numbers")
        vals = [1, -1, 5, -2, 3]
        A = AV(vals, cx=-3.0, y=1.5, w=0.9, fs=30, idx=False)
        kt = txt("K = 3", -5.9, 2.55, GLD, 28)
        g = tag("best", "prefix sums and a map", GRNc, -2.4, 2.55)
        win = frame(A, 0, 0)
        down = txt("window [1]: sum 1", -3.0, -0.6, GLD, 26)
        down2 = txt("grow to [1, -1]: sum 0, it went down", -3.0, -0.6, REDc, 26)
        pre = [1, 0, 5, 3, 6]
        pl = txt("prefix", -5.9, 0.4, PUR, 24)
        PT = [txt(str(v), A.c[i][0], 0.4, PUR, 30) for i, v in enumerate(pre)]
        eq = mt(r"P_i - P_j = K \iff P_j = P_i - K", -3.0, -0.55, WHITE, 40)
        ml = txt("map: prefix -> first index", -3.0, -1.35, PUR, 24)
        need = [txt(s, -3.4, -2.55, GLD, 22) for s in
                ["i = 0: need 1 - 3 = -2, not stored", "i = 1: need 0 - 3 = -3, not stored", "i = 2: need 5 - 3 = 2, not stored",
                 "i = 3: need 3 - 3 = 0, stored at -1: length 4", "i = 4: need 6 - 3 = 3, stored at 3: length 1"]]
        ent = lambda k, v, p: badge(f"{k} : {v}", PUR, 24, w=1.15).move_to(P2(-5.5 + 1.25 * p, -1.9))
        E = [ent(0, -1, 0), ent(1, 0, 1), ent(5, 2, 2), ent(3, 3, 3), ent(6, 4, 4)]
        best = Var("best", 0, P2(-5.7, -3.15), GRNc, 30)
        keep = txt("0 already at -1: keep it", -1.7, -3.15, GLD, 22)
        code = CP(["unordered_map<long long,int> pos;",
                   "pos[0] = -1;",
                   "long long p = 0;",
                   "int best = 0;",
                   "for (int i = 0; i < n; i++) {",
                   "    p += a[i];",
                   "    if (pos.count(p - K))",
                   "        best = max(best, i - pos[p - K]);",
                   "    if (!pos.count(p))",
                   "        pos[p] = i;",
                   "}",
                   "return best;"], 0.55, 2.2, lh=0.4)
        c = cost("time", r"O(n)\ \text{average}", GRNc, P2(3.55, -3.15))
        b, seen, p = 0, {0: -1}, 0
        for i, x in enumerate(vals):
            p += x
            if p - 3 in seen:
                b = max(b, i - seen[p - 3])
            seen.setdefault(p, i)
        assert b == 4 and seen == {0: -1, 1: 0, 5: 2, 3: 3, 6: 4}

        def look(i, extra=None):
            def go():
                out = [code.show(6), Transform(msg, need[i].copy()), PT[i].animate.set_color(GLD), A.fill(i, GLD)]
                if i:
                    out += [A.clr(i - 1), PT[i - 1].animate.set_color(PUR)]
                return out
            return go

        def store(i, k):
            return lambda: [code.show(9), FadeIn(E[k], shift=DOWN * 0.3)]

        def upd(val):
            return lambda: [code.show(7), best.set(val)]

        msg = need[0].copy()
        self.nar("Now allow negative numbers, and the window trick fails. Growing the window can now lower the sum. We use prefix sums, the total from the start up to each index. A block ending here has sum K exactly when an earlier prefix equals the current prefix minus K. A hash map stores the first index of every prefix sum. Why do we put zero at index minus one before we start? It stands for the empty prefix, so a block that begins at index zero can be found. We keep only the first index, because it gives the longest block. At index two the prefix is five, so we need two. Two is not stored, so we only store five. At index three the prefix is three, so we need zero, stored at index minus one. That block runs from index zero to three, so best becomes four. At index four the prefix is six, and we need three, stored at index three. That block has length one, so best stays four. The best block is one, minus one, five, minus two, with length four.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(kt)],
                 Q([Create(win), FadeIn(down)], lambda: [Transform(win, frame(A, 0, 1, REDc)), Transform(down, down2)]),
                 lambda: [FadeOut(win), FadeOut(down), FadeIn(g), FadeIn(pl), LaggedStart(*[FadeIn(t, shift=DOWN * 0.3) for t in PT], lag_ratio=0.4)],
                 Write(eq),
                 Q(lambda: [FadeIn(code.g), code.show(1), FadeIn(ml), FadeIn(E[0]), FadeIn(best.t)],
                   lambda: [code.show(6), FadeIn(msg), PT[0].animate.set_color(GLD), A.fill(0, GLD)], store(0, 1)),
                 self.ask("Why pos[0] = -1?"),
                 lambda: [code.show(1), E[0][0].animate.set_stroke(GLD, 5)],
                 Q(self.hush(), lambda: [E[0][0].animate.set_stroke(PUR, 2.5)], look(1), lambda: [code.show(8), FadeIn(keep), E[0][0].animate.set_stroke(GLD, 5)]),
                 Q(lambda: [FadeOut(keep), E[0][0].animate.set_stroke(PUR, 2.5)], look(2)),
                 store(2, 2),
                 look(3),
                 Q(upd(4), store(3, 3)),
                 look(4),
                 Q(upd(4), store(4, 4)),
                 lambda: [Create(frame(A, 0, 3, GRNc)), A.clr(4), code.show(11), FadeIn(c)])

    def sc90_recap(self):
        h = self.title_bar("Recap")
        lines = ["Sorted inputs merge with two pointers.", "A missing number falls to a sum or XOR.", "A run is a counter that resets.",
                 "XOR cancels pairs.", "Positive values allow a sliding window.", "Negative values need prefix sums and a map."]
        pics = [mini([1, 2, 3, 4], {0: GLD, 2: GLD}), mini([1, 2, 4], {2: GRNc}), mini([1, 1, 0, 1], {0: GRNc, 1: GRNc}),
                mini([4, 1, 1], {0: GRNc}), mini([2, 3, 1, 1], {1: GLD, 2: GLD, 3: GLD}), mini([1, -1, 5], {0: PUR, 1: PUR, 2: PUR})]
        rows = self.recap("", lines, pics)
        self.nar("To recap. Sorted inputs merge with two pointers. A missing number falls to a sum or XOR. A run is a counter that resets. XOR cancels pairs. Positive values allow a sliding window. Negative values need prefix sums and a map.",
                 FadeIn(h), FadeIn(rows[0]), FadeIn(rows[1]), FadeIn(rows[2]), FadeIn(rows[3]), FadeIn(rows[4]), FadeIn(rows[5]))

    def sc99_end(self):
        self.end_card("DSA 3.3", "Arrays: medium problems I")
