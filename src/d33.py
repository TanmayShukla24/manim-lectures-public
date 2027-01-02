from dsalib import *
from a3h import *
from dsa_up_p import Om


class D33(Om):
    def sc00_title(self):
        self.title_card("DSA 3.3", "Arrays: medium problems I")

    def sc00b_recap(self):
        h = self.title_bar("Where we are")
        A = mini([1, 2, 3, 4], {0: GLD, 2: GLD}, 0.7).move_to(P2(-4.4, 1.3))
        la = txt("merge", -4.4, 0.55, GLD, 26)
        x = mt(r"x \oplus x = 0", 0, 1.3, WHITE, 44)
        lx = txt("XOR", 0, 0.55, GLD, 26)
        W = AV([2, 3, 1, 1, 1], cx=4.3, y=1.3, w=0.7, fs=28, idx=False)
        win = frame(W, 0, 2, GRNc)
        lw = txt("window", 4.3, 0.55, GLD, 26)
        P = AV([1, 0, 5, 3, 6], cx=-2.0, y=-1.0, w=0.8, fs=30, idx=False, col=PUR)
        lp = txt("prefix sums", -2.0, -1.8, PUR, 26)
        mp = badge("map: 0 : -1", PUR, 26).move_to(P2(2.6, -1.0))
        seven = VGroup(*[badge(s, BLUEc, 22) for s in ["two sum", "0 1 2 sort", "majority", "max sum", "that block", "stock", "alternate"]]).arrange(RIGHT, buff=0.18).move_to(P2(0, -2.9))
        self.nar("Last time we merged sorted arrays, cancelled pairs with XOR and slid a window. Prefix sums with a hash map handled negative numbers. Today seven medium problems, each with one key observation.",
                 Q([FadeIn(h), FadeIn(A), FadeIn(la)], [Write(x), FadeIn(lx)], [FadeIn(W.g), Create(win), FadeIn(lw)], lambda: Transform(win, frame(W, 1, 3, GRNc))),
                 [FadeIn(P.g), FadeIn(lp), FadeIn(mp)],
                 LaggedStart(*[FadeIn(s, shift=UP * 0.3) for s in seven], lag_ratio=0.25))

    def sc01_twosum(self):
        h = self.title_bar("Two sum")
        vals = [2, 6, 5, 8, 11]
        A = AV(vals, cx=-3.2, y=1.1, w=1.0, fs=34)
        tg = txt("target = 14", -3.2, 1.95, GLD, 30)
        br = tag("brute force", "check every pair", REDc)
        arcs = VGroup(*[ArcBetweenPoints(A.c[j] + UP * 0.5, A.c[i] + UP * 0.5, angle=PI * 0.14, color=REDc, stroke_width=3)
                        for i in range(5) for j in range(i + 1, 5)])
        bc = cost("time", r"O(n^2)", REDc, P2(-3.2, -3.0))
        eq = mt(r"\text{partner} = 14 - a_i", -3.2, -0.9, GLD, 40)
        g = tag("best", "remember with a hash map", GRNc)
        code = CP(["unordered_map<int,int> pos;",
                   "for (int i = 0; i < n; i++) {",
                   "    int need = target - a[i];",
                   "    if (pos.count(need))",
                   "        return {pos[need], i};",
                   "    pos[a[i]] = i;",
                   "}",
                   "return {-1, -1};"], 0.55, 1.7, lh=0.45)
        ml = txt("map: value -> index", -3.2, -0.65, PUR, 24)
        E = [badge(f"{v} : {k}", PUR, 26, w=1.3).move_to(P2(-5.0 + 1.5 * k, -1.3)) for k, v in enumerate(vals[:3])]
        need = [txt(f"at {v}: need 14 - {v} = {14 - v}", -3.2, -2.15, GLD, 28) for v in vals[:4]]
        msg = need[0].copy()
        ans = txt("answer: indices 1 and 3", -3.2, -2.75, GRNc, 30)
        c = cost("time", r"O(n)\ \text{average}", GRNc, P2(3.55, -2.6))
        seen = {}
        for i, v in enumerate(vals):
            if 14 - v in seen:
                assert (seen[14 - v], i) == (1, 3)
                break
            seen[v] = i

        def look(i):
            return lambda: [code.show(2), A.fill(i, GLD), Transform(msg, need[i].copy())] + ([A.clr(i - 1)] if i else [])

        def store(i):
            return lambda: [code.show(5), FadeIn(E[i], shift=DOWN * 0.4)]

        self.nar("First, find two elements that add up to the target. Checking every pair costs order n squared. For each value we know exactly what partner it needs, the target minus itself. A hash map remembers values already seen and their positions. At eight we need six, which we stored earlier. So one pass finds the pair at indices one and three. Why do we store a value only after looking for its partner? Otherwise a single seven could match itself when the target is fourteen.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(tg)],
                 [FadeIn(br), Create(arcs), FadeIn(bc)],
                 [FadeOut(br), FadeOut(arcs), FadeOut(bc), Write(eq)],
                 Q(lambda: [FadeOut(eq), FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(ml)],
                   lambda: [FadeIn(msg), code.show(2), A.fill(0, GLD)], store(0), look(1), store(1), look(2), store(2)),
                 Q(look(3), lambda: [code.show(3), E[1][0].animate.set_stroke(GRNc, 6), E[1][0].animate.set_fill(GRNc, 0.5)]),
                 lambda: [code.show(4), A.fill(1, GRNc, 0.7), A.fill(3, GRNc, 0.7), FadeIn(ans), FadeIn(c)],
                 self.ask("Why store after checking?", y=-3.4),
                 lambda: [code.show(5)])

    def sc02_flag(self):
        h = self.title_bar("Sort an array of 0, 1 and 2")
        vals = [2, 0, 2, 1, 1, 0]
        cmap = {0: REDc, 1: GREY_B, 2: BLUEc}
        A = AV(vals, cx=-3.2, y=0.5, w=0.95, fs=34)
        br = tag("first idea", "count, then rewrite", GLD)
        counts = VGroup(*[badge(f"{v} : {vals.count(v)}", PUR, 26).move_to(P2(-4.8 + 1.6 * v, -1.3)) for v in range(3)])
        g = tag("best", "Dutch national flag", GRNc)
        # schematic of a moment in the middle of a run
        S = AV([0, 0, 1, 1, 0, 1, 2, 1, 2, 2], cx=-3.2, y=0.5, w=0.6, fs=26, idx=False)
        zc = [GRNc, GRNc, GLD, GLD, GREY_D, GREY_D, GREY_D, GREY_D, PUR, PUR]
        for r, col in zip(S.r, zc):
            r.set_fill(col, 0.45)
        sl = txt("a moment in the middle of a run", -3.2, 1.95, GREY_B, 24)
        zones = VGroup(txt("0s", S.c[0][0] + 0.3, -0.15, GRNc, 24), txt("1s", S.c[2][0] + 0.3, -0.15, GLD, 24),
                       txt("unseen", S.c[5][0] + 0.3, -0.15, GREY_B, 24), txt("2s", S.c[8][0] + 0.3, -0.15, PUR, 24))

        def small(name, i, col, up):
            a = arr(P2(0, 0.4), P2(0, 0), col) if up else arr(P2(0, -0.4), P2(0, 0), col)
            t = Text(name, font_size=22, color=col).next_to(a, UP if up else DOWN, buff=0.05)
            gg = VGroup(a, t)
            off = S.c[0][1] + (0.33 if up else -0.85)
            gg.shift(P2(S.c[i][0], off))
            return gg

        lo = small("low", 2, GRNc, True)
        mid = small("mid", 4, GLD, False)
        hi = small("high", 7, PUR, True)
        code = CP(["int low = 0, mid = 0, high = n - 1;",
                   "while (mid <= high) {",
                   "    if (a[mid] == 0)",
                   "        swap(a[low++], a[mid++]);",
                   "    else if (a[mid] == 1)",
                   "        mid++;",
                   "    else",
                   "        swap(a[mid], a[high--]);",
                   "}"], 0.55, 1.9, lh=0.43)
        L = Ptr(A, "low", 0, GRNc, up=True)
        M_ = Ptr(A, "mid", 0, GLD)
        H = Ptr(A, "high", 5, PUR, up=True)
        c = cost("time", r"O(n),\ \text{one pass}", GRNc, P2(-3.2, -3.0))
        state = txt("low = 0   mid = 0   high = 5", -3.2, -2.45, WHITE, 26)

        def sfill(i, col):
            return S.r[i].animate.set_fill(col, 0.45)

        def move(p, i):
            return p.animate.set_x(S.c[i][0])

        # real run
        a, lw, md, hg, run = list(vals), 0, 0, len(vals) - 1, []
        while md <= hg:
            if a[md] == 0:
                run.append(("z", lw, md, hg))
                a[lw], a[md] = a[md], a[lw]
                lw += 1
                md += 1
            elif a[md] == 1:
                run.append(("o", lw, md, hg))
                md += 1
            else:
                run.append(("t", lw, md, hg))
                a[md], a[hg] = a[hg], a[md]
                hg -= 1
        assert a == [0, 0, 1, 1, 2, 2]

        def act(k, l0, m0, h0):
            def go():
                if k == "z":
                    nl, nm, nh, line = l0 + 1, m0 + 1, h0, 3
                    out = arcswap(A, l0, m0) if l0 != m0 else []
                elif k == "o":
                    nl, nm, nh, line = l0, m0 + 1, h0, 5
                    out = []
                else:
                    nl, nm, nh, line = l0, m0, h0 - 1, 7
                    out = arcswap(A, m0, h0) if m0 != h0 else []
                out += [code.show(line), L.to(nl), M_.to(min(nm, 5)), H.to(max(nh, 0)),
                        Transform(state, txt(f"low = {nl}   mid = {nm}   high = {nh}", -3.2, -2.45, WHITE, 26))]
                return out
            return go

        def paint():
            return [A.fill(i, cmap[int(v)], 0.45) for i, v in enumerate(a)]

        self.nar("Next, sort an array of zeros, ones and twos. Counting them and rewriting takes two passes. The Dutch national flag method takes one. Three pointers, low, mid and high, split the array into four zones.",
                 [FadeIn(h), FadeIn(A.g)],
                 [FadeIn(br), FadeIn(counts)],
                 lambda: [FadeOut(br), FadeOut(counts), FadeOut(A.g), FadeIn(g), FadeIn(code.g)],
                 [FadeIn(S.g), FadeIn(sl), FadeIn(zones), FadeIn(lo), FadeIn(mid), FadeIn(hi)])
        self.nar("A zero at mid is swapped to low, and both move right. A one stays, and mid moves right. A two is swapped to high, and high moves left, while mid waits to inspect the new value. Why does mid move after a swap with low, but not with high? The value arriving from high has never been examined, while the one from low was already seen.",
                 Q(lambda: [code.show(3), S.r[4].animate.set_stroke(WHITE, 6)],
                   lambda: arcswap(S, 2, 4),
                   lambda: [sfill(2, GRNc), sfill(4, GLD), move(lo, 3), move(mid, 5), S.r[4].animate.set_stroke(GREY_B, 3)]),
                 Q(lambda: [code.show(5), S.r[5].animate.set_stroke(WHITE, 6)],
                   lambda: [sfill(5, GLD), move(mid, 6), S.r[5].animate.set_stroke(GREY_B, 3)]),
                 Q(lambda: [code.show(7), S.r[6].animate.set_stroke(WHITE, 6)],
                   lambda: arcswap(S, 6, 7),
                   lambda: [sfill(7, PUR), move(hi, 6)]),
                 self.ask("Why does mid wait here?", "thinking"),
                 lambda: [S.r[6].animate.set_stroke(WHITE, 6)])
        self.nar("Here is the whole run on our example.",
                 Q(self.hush(), lambda: [FadeOut(S.g), FadeOut(sl), FadeOut(zones), FadeOut(lo), FadeOut(mid), FadeOut(hi), code.show(0)],
                   lambda: [FadeIn(A.g), FadeIn(L.g), FadeIn(M_.g), FadeIn(H.g), FadeIn(state)],
                   *[act(*e) for e in run],
                   lambda: [code.off(), FadeOut(M_.g), FadeOut(L.g), FadeOut(H.g), FadeIn(c)] + paint()))

    def sc03_majority(self):
        h = self.title_bar("Majority element (more than n/2 times)")
        vals = [7, 7, 5, 7, 5, 1, 7]
        A = AV(vals, cx=-3.2, y=0.8, w=0.85, fs=32)
        br = tag("first idea", "count with a map", GLD)
        counts = VGroup(*[badge(s, PUR, 26).move_to(P2(-4.8 + 1.6 * k, -1.0)) for k, s in enumerate(["7 : 4", "5 : 2", "1 : 1"])])
        em = cost("time and memory", r"O(n)", GLD, P2(-3.2, -2.3))
        g = tag("best", "Moore's voting", GRNc)
        om = cost("extra memory", r"O(1)", GRNc, P2(-3.2, -3.0))
        code = CP(["int cand = 0, cnt = 0;",
                   "for (int x : a) {",
                   "    if (cnt == 0) cand = x;",
                   "    if (x == cand) cnt++;",
                   "    else cnt--;",
                   "}",
                   "int c = 0;",
                   "for (int x : a)",
                   "    if (x == cand) c++;",
                   "return c > n / 2 ? cand : -1;"], 0.55, 2.1, lh=0.43)
        cand = Var("cand", "?", P2(-4.8, -1.1), GLD, 34)
        cnt = Var("count", 0, P2(-2.0, -1.1), GRNc, 34)
        P = Ptr(A, "x", 0, BLUEc, up=True)
        pairs = [(0, 2), (1, 4), (3, 5)]
        arcs = VGroup(*[ArcBetweenPoints(A.c[i] + DOWN * 0.85, A.c[j] + DOWN * 0.85, angle=PI * 0.4, color=col, stroke_width=4)
                        for (i, j), col in zip(pairs, [REDc, GLD, PUR])])
        ptxt = txt("each arc: two different values cancel", -3.2, -2.25, GREY_B, 24)
        ver = txt("7 appears 4 times, and 4 > 7 / 2", -3.2, -2.3, GRNc, 28)
        st, cd, ct = [], None, 0
        for x in vals:
            took = ct == 0
            if took:
                cd = x
            ct += 1 if x == cd else -1
            st.append((took, cd, ct))
        assert cd == 7 and vals.count(7) == 4

        def step(i):
            took, c_, n_ = st[i]

            def a_():
                out = [P.to(i), A.fill(i, GRNc if vals[i] == c_ else REDc, 0.5), code.show(2 if took else (3 if vals[i] == c_ else 4))]
                if took:
                    out.append(cand.set(c_))
                return out

            def b_():
                return [code.show(3 if vals[i] == c_ else 4), cnt.set(n_)]
            return [a_, b_]

        self.nar("Now find the element that appears more than half the time. A map counts in order n time and order n memory. Moore's voting needs constant memory. Keep a candidate and a count.",
                 [FadeIn(h), FadeIn(A.g)],
                 [FadeIn(br), FadeIn(counts), FadeIn(em)],
                 lambda: [FadeOut(br), FadeOut(counts), FadeOut(em), FadeIn(g), FadeIn(om)],
                 [FadeIn(code.g), code.show(0), FadeIn(cand.t), FadeIn(cnt.t)])
        self.nar("The same value raises the count, and a different value lowers it. When the count is zero, we take a new candidate. Different values cancel in pairs, and a majority cannot be fully cancelled.",
                 Q(lambda: [FadeIn(P.g), code.show(1)], *step(0), *step(1), *step(2), *step(3), *step(4)),
                 Q(*step(5), *step(6)),
                 lambda: [FadeOut(P.g), FadeOut(om), Create(arcs), FadeIn(ptxt)] + clrs(A) + [A.fill(6, GRNc)])
        self.nar("Here seven survives. What if there is no majority at all? The vote still leaves some candidate, so a second pass must count it and check.",
                 lambda: [A.edge(6, GRNc), code.off()],
                 self.ask("What if there is no majority?", "doubtful"),
                 Q(self.hush(), lambda: [FadeOut(arcs), FadeOut(ptxt), code.show(7)] + clrs(A),
                   lambda: fills(A, [0, 1, 3, 6], GRNc) + [code.show(8), FadeIn(ver)],
                   lambda: [code.show(9)]))

    def sc04_kadane(self):
        h = self.title_bar("Largest subarray sum (Kadane)")
        vals = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        A = AV(vals, cx=-3.25, y=1.1, w=0.7, fs=28)
        br = tag("brute force", "every block", REDc, -3.2, 2.85)
        bc = cost("time", r"O(n^2)", REDc, P2(-3.2, -3.1))
        g = tag("best", "one running sum", GRNc, -3.2, 2.85)
        code = CP(["long long sum = 0, best = LLONG_MIN;",
                   "for (int i = 0; i < n; i++) {",
                   "    sum += a[i];",
                   "    best = max(best, sum);",
                   "    if (sum < 0) sum = 0;",
                   "}",
                   "return best;"], 0.55, 1.8, lh=0.46)
        base, unit = -1.25, 0.21
        axis = Line(P2(-6.45, base), P2(-0.05, base), color=GREY_D, stroke_width=2)
        al = txt("running sum", -5.6, 0.05, BLUEc, 22)
        sums, bests, s, b = [], [], 0, -10 ** 9
        for x in vals:
            s += x
            sums.append(s)
            b = max(b, s)
            bests.append(b)
            if s < 0:
                s = 0
        assert b == 6
        bars, labs = [], []
        for i, v in enumerate(sums):
            col = REDc if v < 0 else BLUEc
            r = Rectangle(width=0.46, height=max(abs(v) * unit, 0.02), color=col, stroke_width=2).set_fill(col, 0.5)
            r.move_to(P2(A.c[i][0], base + v * unit / 2))
            bars.append(r)
            labs.append(txt(str(v), A.c[i][0], base + v * unit + (0.2 if v >= 0 else -0.2), col, 22))
        sv = Var("sum", 0, P2(-4.8, -2.4), BLUEc, 30)
        bv = Var("best", "none", P2(-2.6, -2.4), GRNc, 30)
        P = Ptr(A, "i", 0, GLD, up=True)
        c = cost("time", r"O(n)", GRNc, P2(-3.2, -3.1))
        win = frame(A, 0, 3, REDc)

        def add(i):
            def a_():
                return [P.to(i), code.show(2), GrowFromEdge(bars[i], DOWN if sums[i] >= 0 else UP), FadeIn(labs[i]), sv.set(sums[i])]

            def b_():
                return [code.show(3), bv.set(bests[i])]
            return [a_, b_]

        def reset():
            return [code.show(4), sv.set(0)]

        self.nar("Next, the largest sum of any contiguous block. All blocks cost order n squared. Walk once, adding each value to a running sum. If the running sum drops below zero, it can only hurt what comes next, so we reset it. We record the best sum after each addition, before any reset. The answer is six. What if every number is negative? Best is recorded before each reset, so the answer is then the largest single element.",
                 [FadeIn(h), FadeIn(A.g)],
                 Q([FadeIn(br), FadeIn(bc), Create(win)], lambda: Transform(win, frame(A, 2, 6, REDc)), lambda: Transform(win, frame(A, 4, 8, REDc))),
                 Q(lambda: [FadeOut(br), FadeOut(bc), FadeOut(win), FadeIn(g), FadeIn(code.g), code.show(0), FadeIn(axis), FadeIn(al), FadeIn(sv.t), FadeIn(bv.t)],
                   lambda: [FadeIn(P.g), *add(0)[0]()]),
                 Q(add(0)[1], reset, *add(1), *add(2), reset),
                 Q(*add(3), *add(4), *add(5), *add(6), *add(7), *add(8)),
                 lambda: [code.show(6), FadeOut(P.g), Create(frame(A, 3, 6, GRNc)), labs[6].animate.set_color(GRNc), bars[6].animate.set_fill(GRNc, 0.7).set_stroke(GRNc), FadeIn(c)],
                 self.ask("All numbers negative?"),
                 lambda: [code.show(3)])

    def sc05_block(self):
        h = self.title_bar("Print the block with the largest sum")
        vals = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        A = AV(vals, cx=-3.25, y=1.0, w=0.7, fs=28)
        code = CP(["long long sum = 0, best = LLONG_MIN;",
                   "int s = 0, L = 0, R = 0;",
                   "for (int i = 0; i < n; i++) {",
                   "    if (sum == 0) s = i;",
                   "    sum += a[i];",
                   "    if (sum > best) {",
                   "        best = sum; L = s; R = i;",
                   "    }",
                   "    if (sum < 0) sum = 0;",
                   "}",
                   "for (int i = L; i <= R; i++)",
                   "    cout << a[i] << ' ';"], 0.55, 2.3, lh=0.42)
        S = Ptr(A, "s", 0, PUR)
        P = Ptr(A, "i", 0, GLD, up=True)
        sv = Var("sum", 0, P2(-5.2, -1.4), BLUEc, 30)
        bv = Var("best", "none", P2(-2.9, -1.4), GRNc, 30)
        lr = Var("saved L, R", "none", P2(-5.2, -2.1), GLD, 30)
        out = txt("block:  4  -1  2  1", -3.2, -2.9, GRNc, 34)
        tr, s, b, st, L, R = [], 0, -10 ** 9, 0, 0, 0
        for i, x in enumerate(vals):
            started = s == 0
            if started:
                st = i
            s += x
            better = s > b
            if better:
                b, L, R = s, st, i
            shown = s
            reset = s < 0
            if s < 0:
                s = 0
            tr.append((started, st, shown, better, b, L, R, reset))
        assert (L, R, b) == (3, 6, 6)

        def step(i):
            started, st_, shown, better, b_, L_, R_, reset = tr[i]
            steps = []
            steps.append(lambda: [P.to(i), code.show(3)] + ([S.to(st_)] if started else []))
            steps.append(lambda: [code.show(4), sv.set(shown)])
            if better:
                steps.append(lambda: [code.show(6), bv.set(b_), lr.set(f"{L_}, {R_}")])
            if reset:
                steps.append(lambda: [code.show(8), sv.set(0)])
            return steps

        self.nar("Now suppose we want the block itself. We remember where the current run started. That happens whenever the running sum restarts from zero. When we improve the best, we save both ends. The block is four, minus one, two, one.",
                 [FadeIn(h), FadeIn(A.g)],
                 [FadeIn(code.g), code.show(1), FadeIn(S.g), FadeIn(sv.t), FadeIn(bv.t), FadeIn(lr.t)],
                 Q(lambda: [FadeIn(P.g), code.show(3)], *step(0), *step(1), *step(2), *step(3)),
                 Q(*step(4), *step(5), *step(6), *step(7), *step(8)),
                 lambda: [code.show(10), FadeOut(P.g), FadeOut(S.g), Create(frame(A, 3, 6, GRNc)), FadeIn(out)])

    def sc06_stock(self):
        h = self.title_bar("Best time to buy and sell")
        p = [7, 1, 5, 3, 6, 4]
        x = [-5.7 + 1.0 * i for i in range(6)]
        base, unit = -1.1, 0.4
        bars = [Rectangle(width=0.62, height=v * unit, color=BLUEc, stroke_width=2).set_fill(BLUEc, 0.35).move_to(P2(x[i], base + v * unit / 2)) for i, v in enumerate(p)]
        nums = [txt(str(v), x[i], base + v * unit + 0.22, WHITE, 26) for i, v in enumerate(p)]
        days = [txt(f"day {i}", x[i], base - 0.3, GREY_B, 22) for i in range(6)]
        br = tag("brute force", "every pair of days", REDc)
        arcs = VGroup(*[ArcBetweenPoints(P2(x[j], -1.6), P2(x[i], -1.6), angle=-PI * 0.3, color=REDc, stroke_width=2)
                        for i in range(6) for j in range(i + 1, 6)])
        bc = cost("time", r"O(n^2)", REDc, P2(-3.2, -3.1))
        g = tag("best", "track the cheapest day", GRNc)
        code = CP(["int low = a[0], best = 0;",
                   "for (int i = 1; i < n; i++) {",
                   "    best = max(best, a[i] - low);",
                   "    low = min(low, a[i]);",
                   "}",
                   "return best;"], 0.55, 1.5, lh=0.5)
        line = DashedLine(P2(-6.3, base + 7 * unit), P2(-0.1, base + 7 * unit), color=GLD, stroke_width=3)
        lv = Var("low", 7, P2(-4.9, -2.3), GLD, 32)
        bv = Var("best", 0, P2(-2.5, -2.3), GRNc, 32)
        c = cost("time", r"O(n)", GRNc, P2(-3.2, -3.1))
        low, best, tr = p[0], 0, []
        for i in range(1, 6):
            best = max(best, p[i] - low)
            prof = p[i] - low
            low = min(low, p[i])
            tr.append((i, prof, best, low))
        assert best == 5

        def day(i, prof, b_, l_):
            def a_():
                return [bars[i].animate.set_fill(GLD, 0.6), code.show(2), bv.set(b_)] + ([bars[i - 1].animate.set_fill(BLUEc, 0.35)] if i > 1 else [])

            def b():
                return [code.show(3), lv.set(l_), line.animate.set_y(base + l_ * unit)]
            return [a_, b]

        buy = txt("buy", x[1], -1.75, GRNc, 26)
        sell = txt("sell", x[4], -1.75, GRNc, 26)
        prof = arr(P2(x[1], base + 1 * unit + 0.5), P2(x[4] - 0.35, base + 6 * unit), GRNc, 6)
        pt = txt("profit = 6 - 1 = 5", -2.9, 1.95, GRNc, 26)
        self.nar("Next, buy on one day and sell later, once. The brute force tries every pair of days. On each day, the best sale uses the cheapest price seen before it. So we keep that minimum as we walk. Buy at one and sell at six, a profit of five. What if the prices only fall? Then no trade can gain, so best stays at zero and we simply do not trade.",
                 [FadeIn(h), *[GrowFromEdge(b, DOWN) for b in bars], *[FadeIn(t) for t in nums + days]],
                 [FadeIn(br), Create(arcs), FadeIn(bc)],
                 lambda: [FadeOut(br), FadeOut(arcs), FadeOut(bc), FadeIn(g), Create(line)],
                 Q(lambda: [FadeIn(code.g), code.show(0), FadeIn(lv.t), FadeIn(bv.t)], *[s for e in tr for s in day(*e)]),
                 lambda: [code.show(5), bars[5].animate.set_fill(BLUEc, 0.35), bars[1].animate.set_fill(GRNc, 0.7), bars[4].animate.set_fill(GRNc, 0.7),
                          FadeIn(buy), FadeIn(sell), Create(prof), FadeIn(pt), FadeIn(c)],
                 self.ask("What if prices only fall?", "doubtful"),
                 lambda: [code.show(0)])

    def sc07_alternate(self):
        h = self.title_bar("Alternate positives and negatives")
        vals = [3, 1, -2, -5, 2, -4]
        A = AV(vals, cx=-3.2, y=1.3, w=0.95, fs=32, idx=False)
        for i, v in enumerate(vals):
            A.r[i].set_fill(GRNc if v > 0 else REDc, 0.3)
        al = txt("a", -6.4, 1.3, BLUEc, 30)
        B = AV([" "] * 6, cx=-3.2, y=-0.7, w=0.95, fs=32)
        rl = txt("r", -6.4, -0.7, BLUEc, 30)
        even = txt("positives: even positions 0, 2, 4", -3.2, -2.35, GRNc, 26)
        odd = txt("negatives: odd positions 1, 3, 5", -3.2, -2.85, REDc, 26)
        code = CP(["vector<int> r(n);",
                   "int p = 0, q = 1;",
                   "for (int x : a) {",
                   "    if (x > 0) { r[p] = x; p += 2; }",
                   "    else { r[q] = x; q += 2; }",
                   "}",
                   "return r;"], 0.55, 1.6, lh=0.48)
        pv = Var("p", 0, P2(-4.6, 0.3), GRNc, 30)
        qv = Var("q", 1, P2(-2.4, 0.3), REDc, 30)
        out, pp, qq, tr = [0] * 6, 0, 1, []
        for i, x in enumerate(vals):
            if x > 0:
                tr.append((i, pp, True, pp + 2))
                out[pp] = x
                pp += 2
            else:
                tr.append((i, qq, False, qq + 2))
                out[qq] = x
                qq += 2
        assert out == [3, -2, 1, -5, 2, -4]

        def put(i, d, pos, nxt):
            def go():
                new = A.t[i].copy()
                col = GRNc if pos else REDc
                return [new.animate.move_to(B.c[d]), B.fill(d, col, 0.3), code.show(3 if pos else 4), (pv if pos else qv).set(nxt)]
            return go

        self.nar("Last, equal numbers of positives and negatives must alternate, starting positive, keeping their order. Positives belong at even positions, and negatives at odd positions. We write each element straight into the next free slot of its kind. That gives three, minus two, one, minus five, two, minus four.",
                 [FadeIn(h), FadeIn(A.g), FadeIn(al)],
                 Q([FadeIn(B.g), FadeIn(rl), FadeIn(even)] + fills(B, [0, 2, 4], GRNc, 0.15), [FadeIn(odd)] + fills(B, [1, 3, 5], REDc, 0.15)),
                 Q(lambda: [FadeIn(code.g), code.show(1), FadeIn(pv.t), FadeIn(qv.t)], *[put(*e) for e in tr]),
                 lambda: [code.show(6), FadeIn(cost("time and memory", r"O(n)", GRNc, P2(3.55, -2.6)))])

    def sc90_recap(self):
        h = self.title_bar("Recap")
        lines = ["Two sum remembers with a map.", "The flag problem keeps three pointers.", "Majority elements cancel in pairs.",
                 "Kadane drops a negative prefix.", "The stock problem tracks the cheapest day.", "Alternation fills even and odd slots."]
        pics = [mini([2, 6, 8], {1: GRNc, 2: GRNc}), mini([0, 1, 2], {0: REDc, 2: BLUEc}), mini([7, 5, 7], {0: GRNc, 2: GRNc}),
                mini([-3, 4, 2], {0: REDc, 1: GRNc, 2: GRNc}), mini([7, 1, 6], {1: GRNc, 2: GRNc}), mini([3, -2, 1, -5], {0: GRNc, 1: REDc, 2: GRNc, 3: REDc})]
        rows = self.recap("", lines, pics)
        self.nar("To recap. Two sum remembers with a map. The flag problem keeps three pointers. Majority elements cancel in pairs. Kadane drops a negative prefix. The stock problem tracks the cheapest day. Alternation fills even and odd slots.",
                 FadeIn(h), FadeIn(rows[0]), FadeIn(rows[1]), FadeIn(rows[2]), FadeIn(rows[3]), FadeIn(rows[4]), FadeIn(rows[5]))

    def sc99_end(self):
        self.end_card("DSA 3.4", "Arrays: medium problems II")
