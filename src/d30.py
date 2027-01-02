from dsalib import *
from a3h import *
from dsa_up_p import Om


class D30(Om):
    def sc00_title(self):
        self.title_card("DSA 3.0", "Arrays: how to think about them")

    def sc01_memory(self):
        self.head_in("What an array is")
        vals = [12, 7, 9, 4, 15, 3]
        A = AV(vals, cx=-0.55, y=0.5, w=1.1, fs=32, idx=False)
        ids = VGroup(*[txt(f"i = {i}", A.c[i][0], 1.3, GREY_B, 22) for i in range(6)])
        adr = VGroup(*[txt(str(1000 + 4 * i), A.c[i][0], -0.3, GLD, 24) for i in range(6)])
        br = VGroup(Line(P2(A.c[0][0], -0.65), P2(A.c[1][0], -0.65), color=GLD, stroke_width=4),
                    txt("+4 bytes", (A.c[0][0] + A.c[1][0]) / 2, -0.95, GLD, 22))
        f = mt(r"\text{address}(i) = 1000 + 4i", -0.55, -1.8, WHITE, 44)
        P = Ptr(A, "read", 0, GRNc, up=True, lvl=0)
        P.g.shift(UP * 0.4)
        one = mt(r"i = 4:\quad 1000 + 4 \cdot 4 = 1016", -0.55, -1.8, GRNc, 44)
        o1 = cost("read by index", r"O(1)", GRNc, P2(-3.2, -2.9))
        on = cost("insert in the middle", r"O(n)", REDc, P2(3.0, -2.9))
        extra = Square(side_length=1.1 * 0.94, color=GREY_B, stroke_width=3).set_fill(BG, 1).move_to(A.c[5] + RIGHT * 1.1)
        new = Text("8", font_size=32, color=PUR).move_to(A.c[2] + UP * 1.7).set_z_index(2)
        a24 = txt("1024", A.c[5][0] + 1.1, -0.3, GLD, 24).set_opacity(0.35)
        ghost = VGroup(DashedVMobject(Square(side_length=1.03, color=REDc, stroke_width=4), num_dashes=20),
                       Text("?", font_size=36, color=REDc)).move_to(A.c[5] + RIGHT * 1.1)
        self.nar("An array is a row of boxes sitting next to each other in memory. Every box holds one value of the same type. An int takes four bytes, so the boxes sit four addresses apart. To reach box number i, the machine multiplies i by four and adds it to the start. That is one step, no matter how long the array is. This is why reading by index costs constant time. But what if i points past the last box? C++ does not check it, so you would read memory that is not part of your array. Inserting in the middle is different, because every later value has to move one place.",
                 LaggedStart(*[FadeIn(r) for r in A.r], lag_ratio=0.2),
                 LaggedStart(*[FadeIn(t) for t in A.t], lag_ratio=0.2),
                 [FadeIn(adr), FadeIn(br)],
                 Q([FadeIn(ids), Write(f)]),
                 Q(FadeIn(P.g), lambda: [P.g.animate.shift(RIGHT * 4 * 1.1), A.fill(4, GRNc), ReplacementTransform(f, one)]),
                 FadeIn(o1),
                 self.ask("What if i = 6?", "doubtful"),
                 FadeIn(ghost),
                 Q(self.hush(), lambda: [FadeOut(ghost), FadeOut(P.g), FadeOut(ids), FadeOut(br), A.clr(4), FadeIn(extra), FadeIn(new, shift=DOWN * 0.3), FadeOut(one), FadeIn(a24)],
                   lambda: [A.t[i].animate.shift(RIGHT * 1.1) for i in [2, 3, 4, 5]] + [A.fill(3, REDc, 0.35), A.fill(4, REDc, 0.35), A.fill(5, REDc, 0.35), extra.animate.set_fill(REDc, 0.35)],
                   lambda: [new.animate.move_to(A.c[2]), A.fill(2, PUR), FadeIn(on), adr.animate.set_opacity(0.35)]))

    def sc02_growth(self):
        self.head_in("Counting operations")
        ax, g = growth(pos=P2(-3.4, 0.0), w=4.8, h=3.8)
        xl = txt("size n", -3.4, -2.3, GREY_B, 22)
        yl = txt("operations", -5.2, 2.25, GREY_B, 22)
        e1 = mt(r"3n^2 + 5n + 7", 3.5, 2.1, WHITE, 44)
        e2 = mt(r"O(n^2)", 3.5, 2.1, REDc, 48)
        A = AV([4, 7, 2, 9, 5, 1], cx=3.5, y=0.7, w=0.7, fs=28, idx=False)
        P = Ptr(A, "i", 0, BLUEc)
        cap = lambda s, c: txt(s, 3.5, -1.55, c, 24)
        c1 = cap("one pass: n steps", BLUEc)
        c2 = cap("loop in a loop: n times n", REDc)
        c3 = cap("halve each time", GRNc)
        c4 = cap("sorting", GLD)
        big = mt(r"n = 10^5 \;\Rightarrow\; n^2 = 10^{10}", 3.5, -2.8, REDc, 42)
        half = VGroup(*[Rectangle(width=w, height=0.3, color=GRNc, stroke_width=2).set_fill(GRNc, 0.4).move_to(P2(1.5 + w / 2, 1.4 - 0.5 * k)) for k, w in enumerate([4.0, 2.0, 1.0, 0.5])])
        bars = VGroup(*[Rectangle(width=0.35, height=h, color=GLD, stroke_width=2).set_fill(GLD, 0.4).move_to(P2(2.0 + 0.5 * k, -0.6 + h / 2)) for k, h in enumerate([1.4, 0.5, 1.9, 0.9, 1.1, 0.3, 1.6])])
        order = sorted(range(7), key=lambda k: bars[k].height)
        self.nar("To compare algorithms we count operations as the size n grows. We keep only the fastest growing term and drop constant factors. Why can we drop them? A faster machine changes the constant, but not the way the count grows when n grows. One pass over the array costs order n. A loop inside a loop costs order n squared. Cutting the problem in half each step costs order log n. Sorting costs order n log n. At a hundred thousand elements, n squared means ten billion operations, far too slow.",
                 [Create(ax), FadeIn(xl), FadeIn(yl)],
                 Q(Write(e1), ReplacementTransform(e1, e2)),
                 self.ask("Why drop the constants?"),
                 Wait(0.1),
                 Q(self.hush(), [FadeOut(e2), FadeIn(A.g), FadeIn(P.g), FadeIn(c1), Create(g["n"][0]), FadeIn(g["n"][1])], lambda: P.to(2), lambda: P.to(5)),
                 Q([ReplacementTransform(c1, c2), Create(g["n2"][0]), FadeIn(g["n2"][1]), P.g.animate.shift(LEFT * 3.5)],
                   lambda: P.to(5), lambda: P.g.animate.shift(LEFT * 3.5), lambda: P.to(5)),
                 Q([FadeOut(A.g), FadeOut(P.g), ReplacementTransform(c2, c3), Create(g["logn"][0]), FadeIn(g["logn"][1]), FadeIn(half[0])],
                   FadeIn(half[1]), FadeIn(half[2]), FadeIn(half[3])),
                 Q([FadeOut(half), ReplacementTransform(c3, c4), FadeIn(bars), Create(g["nlogn"][0]), FadeIn(g["nlogn"][1])],
                   lambda: [bars[k].animate.set_x(2.0 + 0.5 * p) for p, k in enumerate(order)]),
                 [Write(big), g["n2"][0].animate.set_stroke(width=9), FadeOut(bars), FadeOut(c4)])

    def sc03_vector(self):
        self.head_in("The vector in C++")
        code = CP(["vector<int> a;",
                   "a.push_back(4);",
                   "a.push_back(7);",
                   "a.push_back(2);",
                   "int n = a.size();",
                   "for (int i = 0; i < n; i++)",
                   "    cout << a[i] << \" \";",
                   "sort(a.begin(), a.end());"], 0.55, 1.7, lh=0.44)
        A = AV([4, 7, 2], cx=-3.2, y=0.6, w=1.0, fs=34)
        size = Var("size", 0, P2(-4.1, 2.2), GLD, 30)
        out = txt("output:", -4.9, -2.3, GREY_B, 24, left=True)
        nums = [txt(s, -3.3 + 0.6 * k, -2.3, GRNc, 30) for k, s in enumerate(["4", "7", "2"])]
        P = Ptr(A, "i", 0, GLD)
        c = cost("sort", r"O(n \log n)", GLD, P2(-3.2, -3.0))

        def push(k):
            return lambda: [code.show(1 + k), FadeIn(A.r[k]), FadeIn(A.t[k], shift=LEFT * 0.6), FadeIn(A.ix[k]), size.set(k + 1)]

        def visit(k):
            return lambda: [code.show(6), P.to(k), FadeIn(nums[k])] + ([A.clr(k - 1)] if k else []) + [A.fill(k, GLD)]

        self.nar("In C++ we use the vector from the standard library. It is an array that remembers its own size. push back adds a value at the end. A for loop with an index visits every element in order. We can also sort it with one call, at a cost of order n log n.",
                 [FadeIn(code.g), code.show(0)],
                 FadeIn(size.t),
                 Q(push(0), push(1), push(2)),
                 Q(lambda: [code.show(5), FadeIn(P.g), FadeIn(out)], visit(0), visit(1), visit(2)),
                 Q(lambda: [code.show(7), FadeOut(P.g), A.clr(2)],
                   lambda: [A.t[2].animate(path_arc=PI * 0.6).move_to(A.c[0]), A.t[0].animate(path_arc=-PI * 0.3).move_to(A.c[1]), A.t[1].animate(path_arc=-PI * 0.3).move_to(A.c[2]), FadeIn(c)]))

    def sc04_patterns(self):
        self.head_in("Five ideas that keep coming back")
        cen = [P2(-4.4, 1.15), P2(0, 1.15), P2(4.4, 1.15), P2(-2.2, -1.85), P2(2.2, -1.85)]
        names = ["single pass", "two pointers", "sliding window", "prefix sum", "hash map"]
        box = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.15, width=4.1, height=2.7, color=GREY_D, stroke_width=2).move_to(c),
                              txt(n, c[0], c[1] + 1.0, PUR, 24)) for c, n in zip(cen, names)])
        As = [AV([3, 1, 4, 1, 5], cx=c[0], y=c[1] + 0.2, w=0.55, fs=24, idx=False) for c in cen]
        tri = lambda A, i, col: Triangle(color=col).set_fill(col, 1).scale(0.13).move_to(A.c[i] + DOWN * 0.48)
        p = tri(As[0], 0, GLD)
        best = Var("best", 3, P2(-5.1, 0.45), GRNc, 24)
        l, r = tri(As[1], 0, GLD), tri(As[1], 4, BLUEc)
        win = frame(As[2], 0, 1)
        pre = VGroup(*[txt(str(v), As[3].c[i][0], As[3].y - 0.55, GLD, 22) for i, v in enumerate([3, 4, 8, 9, 14])])
        blk = frame(As[3], 1, 3, GRNc)
        sub = mt(r"9 - 3 = 6", cen[3][0], cen[3][1] - 0.95, GRNc, 34)
        h = tri(As[4], 0, GLD)
        ent = [txt(s, 1.0 + 1.2 * k, -2.7, PUR, 22) for k, s in enumerate(["3 at 0", "1 at 1", "4 at 2"])]

        def mv(m, A, i):
            return lambda: m.animate.move_to(A.c[i] + DOWN * 0.48)

        self.nar("Array problems look endless, but they reuse a few ideas. A single pass keeps a few running values. Two pointers walk the array together. A sliding window grows and shrinks over a block. A prefix sum turns any block sum into one subtraction. A hash map remembers what we have already seen.",
                 [FadeIn(box)] + [FadeIn(A.g) for A in As],
                 Q([FadeIn(p), FadeIn(best.t)], mv(p, As[0], 2), lambda: [p.animate.move_to(As[0].c[2] + DOWN * 0.48), best.set(4)], lambda: [p.animate.move_to(As[0].c[4] + DOWN * 0.48), best.set(5)]),
                 Q([FadeIn(l), FadeIn(r)], lambda: [mv(l, As[1], 1)(), mv(r, As[1], 3)()], lambda: mv(l, As[1], 2)()),
                 Q(FadeIn(win), lambda: Transform(win, frame(As[2], 0, 3)), lambda: Transform(win, frame(As[2], 2, 3)), lambda: Transform(win, frame(As[2], 2, 4))),
                 Q(FadeIn(pre), [Create(blk), pre[3].animate.set_color(GRNc), pre[0].animate.set_color(REDc)], Write(sub)),
                 Q([FadeIn(h), FadeIn(ent[0])], lambda: [mv(h, As[4], 1)(), FadeIn(ent[1])], lambda: [mv(h, As[4], 2)(), FadeIn(ent[2])]))

    def sc05_duplicate(self):
        self.head_in("The habit: does the array have a duplicate?")
        vals = [4, 7, 2, 9, 7]
        A = AV(vals, cx=-2.6, y=0.5, w=1.0, fs=34)
        plan = VGroup(badge("brute force", REDc), badge("better", GLD), badge("best", GRNc)).arrange(RIGHT, buff=0.9).move_to(P2(0, 0.5))
        b1 = tag("brute force", "every pair", REDc, -2.6, 2.3)
        b2 = tag("better", "sort first", GLD, -2.6, 2.3)
        b3 = tag("best", "one pass with a set", GRNc, -2.6, 2.3)
        i, j = Ptr(A, "i", 0, GLD, up=True), Ptr(A, "j", 1, BLUEc)
        c1 = cost("pairs", r"O(n^2)", REDc, P2(-4.6, -2.9))
        c2 = cost("sort", r"O(n \log n)", GLD, P2(-0.6, -2.9))
        c3 = cost("set", r"O(n)\ \text{average}", GRNc, P2(3.8, -2.9))
        mem = cost("memory", r"O(n)", PUR, P2(3.8, -2.3))
        setbox = RoundedRectangle(corner_radius=0.15, width=3.4, height=2.2, color=PUR, stroke_width=3).set_fill(PUR, 0.1).move_to(P2(3.9, 0.3))
        slab = txt("seen (a set)", 3.9, 1.75, PUR, 24)
        ent = [txt(str(v), 2.85 + 0.7 * k, 0.3, WHITE, 32) for k, v in enumerate([4, 7, 2, 9])]
        stop = txt("7 is already there: stop", 3.9, -1.1, GRNc, 24)

        def pair(a, b):
            return lambda: [i.to(a), j.to(b)] + [A.fill(k, GLD if k == a else BLUEc) if k in (a, b) else A.clr(k) for k in range(5)]

        def put(k):
            return lambda: [j.to(k), A.fill(k, GRNc, 0.3), TransformFromCopy(A.t[k], ent[k])]

        order = [2, 0, 1, 4, 3]
        self.nar("Here is the habit we will practise on every problem. Ask whether an array contains a duplicate. The brute force compares every pair, which costs order n squared. A better way sorts first, so equal values become neighbours. That costs order n log n. The best way walks once and stores each value in a set. When a value is already in the set, we stop. So why not always use a set? The set needs extra memory, so when memory is tight, sorting in place can be the better trade. The set does order n work on average, paid for with order n memory.",
                 LaggedStart(*[FadeIn(b) for b in plan], lag_ratio=0.4),
                 [FadeOut(plan), FadeIn(A.g)],
                 Q([FadeIn(b1), FadeIn(i.g), FadeIn(j.g), A.fill(0, GLD), A.fill(1, BLUEc)], pair(0, 2), pair(0, 3), pair(0, 4), pair(1, 2), pair(1, 3), pair(1, 4),
                   lambda: [A.fill(1, REDc, 0.8), A.fill(4, REDc, 0.8), FadeIn(c1)]),
                 Q(lambda: [FadeOut(b1), FadeIn(b2), FadeOut(i.g), FadeOut(j.g)] + clrs(A),
                   lambda: [A.t[k].animate(path_arc=PI * 0.4).move_to(A.c[p]) for p, k in enumerate(order)],
                   lambda: [A.fill(2, GLD), A.fill(3, GLD)]),
                 FadeIn(c2),
                 Q(lambda: [FadeOut(b2), FadeIn(b3)] + clrs(A) + [A.t[k].animate.move_to(A.c[k]) for k in range(5)],
                   lambda: [FadeIn(setbox), FadeIn(slab), FadeIn(j.jumpto(0) or j.g)],
                   put(0), put(1), put(2), put(3)),
                 Q(lambda: [j.to(4), A.fill(4, REDc, 0.8)], lambda: [ent[1].animate.set_color(REDc), A.fill(1, REDc, 0.8), FadeIn(stop)]),
                 self.ask("Always use a set?", "thinking"),
                 Wait(0.1),
                 Q(self.hush(), [FadeIn(c3), FadeIn(mem)]))

    def sc90_recap(self):
        h = self.title_bar("Keep these")
        A = mini([4, 7, 2], {1: GRNc})
        ax, g = growth(pos=P2(0, 0), w=1.2, h=0.8, show=("n2", "n"))
        p1 = A
        p2 = VGroup(ax, g["n2"][0], g["n"][0])
        p3 = mini([1, 2, 3, 4], {1: GLD, 2: GLD})
        p4 = VGroup(badge("brute", REDc, 20), badge("best", GRNc, 20)).arrange(RIGHT, buff=0.15)
        rows = self.recap("", ["Reading by index is instant.", "Count operations by how they grow.", "Look for a running value, two pointers,\na window, a prefix sum or a map.", "Start with brute force, then remove the repeated work."], [p1, p2, p3, p4])
        self.nar("Here is what to keep. Reading by index is instant. Count operations by how they grow. Look for a running value, two pointers, a window, a prefix sum or a map. Start with brute force, then remove the repeated work.",
                 FadeIn(h), FadeIn(rows[0]), FadeIn(rows[1]), FadeIn(rows[2]), FadeIn(rows[3]))

    def sc99_end(self):
        self.end_card("DSA 3.1", "Arrays: easy problems I")
