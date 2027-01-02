from dsalib import *
from chelp import *
from dsa_up_l import Talk, eg_row, costs, pnote

CODE_ELEM = [
    "long long res = 1;",
    "for (int i = 0; i < c - 1; i++) {",
    "  res *= (r - 1 - i);",
    "  res /= (i + 1);",
    "}",
]
CODE_ROW = [
    "long long res = 1;",
    "row.push_back(res);",
    "for (int i = 1; i < r; i++) {",
    "  res = res * (r - i) / i;",
    "  row.push_back(res);",
    "}",
]
CODE_MAJ = [
    "int e1 = 0, e2 = 0;",
    "int c1 = 0, c2 = 0;",
    "for (int x : a) {",
    "  if (c1 > 0 && x == e1) c1++;",
    "  else if (c2 > 0 && x == e2) c2++;",
    "  else if (c1 == 0) e1 = x, c1 = 1;",
    "  else if (c2 == 0) e2 = x, c2 = 1;",
    "  else c1--, c2--;",
    "}",
]
CODE_VER = [
    "int n1 = 0, n2 = 0;",
    "for (int x : a) {",
    "  if (c1 > 0 && x == e1) n1++;",
    "  else if (c2 > 0 && x == e2) n2++;",
    "}",
    "if (n1 > a.size() / 3)",
    "  res.push_back(e1);",
    "if (n2 > a.size() / 3)",
    "  res.push_back(e2);",
]
CODE_3SUM = [
    'sort(a.begin(), a.end());',
    'for (int i = 0; i < n; i++) {',
    ' if (i && a[i]==a[i-1]) continue;',
    '  int l = i + 1, r = n - 1;',
    '  while (l < r) {',
    '    int s = a[i]+a[l]+a[r];',
    '    if (s < 0) l++;',
    '    else if (s > 0) r--;',
    '    else {',
    '      res.push_back(',
    '        {a[i], a[l], a[r]});',
    '      l++; r--;',
    '      while (l<r && a[l]==a[l-1])',
    '        l++;',
    '      while (l<r && a[r]==a[r+1])',
    '        r--;',
    '}}}',
]
CODE_4SUM = [
    'sort(a.begin(), a.end());',
    'for (int i = 0; i < n; i++) {',
    ' if (i && a[i]==a[i-1]) continue;',
    ' for (int j = i+1; j < n; j++) {',
    '  if (j > i+1 && a[j]==a[j-1])',
    '    continue;',
    '  int l = j+1, r = n-1;',
    '  while (l < r) {',
    '   long long s = (long long)a[i]',
    '       + a[j] + a[l] + a[r];',
    '   if (s < target) l++;',
    '   else if (s > target) r--;',
    '   else {',
    '    res.push_back(',
    '     {a[i],a[j],a[l],a[r]});',
    '    l++; r--;',
    '    while (l<r && a[l]==a[l-1]) l++;',
    '    while (l<r && a[r]==a[r+1]) r--;',
    '}}}}',
]
CODE_ZERO = [
    "unordered_map<long long,int> first;",
    "first[0] = -1;",
    "long long p = 0;",
    "int best = 0;",
    "for (int i = 0; i < n; i++) {",
    "  p += a[i];",
    "  if (first.count(p))",
    "    best = max(best, i - first[p]);",
    "  else first[p] = i;",
    "}",
]
CODE_XOR = [
    "unordered_map<int,int> cnt;",
    "cnt[0] = 1;",
    "int p = 0;",
    "long long res = 0;",
    "for (int x : a) {",
    "  p ^= x;",
    "  res += cnt[p ^ K];",
    "  cnt[p]++;",
    "}",
]


class D35(Talk):

    def sc00_title(self):
        self.title_card("DSA 3.5", "Arrays: hard problems I")

    def sc00b_recap(self):
        h = tx("Where we are", 0, 3.0, 32, GLD)
        perm = cells([1, 2, 3], -4.2, 1.4, 0.6)
        grid = VGroup(*[cell(v, -0.6 + (v - 1) % 3 * 0.55, 1.95 - (v - 1) // 3 * 0.55, 0.55) for v in range(1, 10)])
        pref = cells([2, 5, 9, 10], 3.9, 1.4, 0.6, PUR)
        l1 = VGroup(tx("permutations", -4.2, 0.35, 22, GREY_B), tx("matrices", -0.05, 0.1, 22, GREY_B),
                    tx("prefix sums", 3.9, 0.35, 22, GREY_B))
        pas = VGroup(cell(1, -4.5, -1.1, 0.5, GLD), cell(1, -4.75, -1.6, 0.5, GLD), cell(1, -4.25, -1.6, 0.5, GLD),
                     cell(1, -5.0, -2.1, 0.5, GLD), cell(2, -4.5, -2.1, 0.5, GLD), cell(1, -4.0, -2.1, 0.5, GLD))
        vote = VGroup(badge("1 : 3", PUR, 22).move_to(P2(-1.5, -1.3)), badge("2 : 3", PUR, 22).move_to(P2(-1.5, -2.0)))
        two = VGroup(cells([-1, 0, 1, 2], 1.6, -1.4, 0.55), arr(P2(0.78, -2.3), P2(0.78, -1.75), GLD),
                     arr(P2(2.42, -2.3), P2(2.42, -1.75), GLD))
        xo = mt(r"P_r \oplus K", 4.9, -1.6, 40, PUR)
        l2 = VGroup(tx("Pascal", -4.5, -2.8, 22, GLD), tx("voting", -1.5, -2.8, 22, GLD),
                    tx("pointer sweeps", 1.6, -2.8, 22, GLD), tx("prefix tricks", 4.9, -2.8, 22, GLD))
        self.nar("Last time we built permutations, walked matrices and counted blocks with prefix sums.",
                 lambda: [FadeIn(h), FadeIn(perm), FadeIn(l1[0])],
                 lambda: [FadeIn(grid), FadeIn(l1[1])],
                 lambda: [FadeIn(pref), FadeIn(l1[2])])
        self.nar("Today the hard set begins with Pascal's triangle, voting, pointer sweeps and prefix tricks.",
                 lambda: [FadeIn(pas), FadeIn(l2[0])],
                 lambda: [FadeIn(vote), FadeIn(l2[1])],
                 lambda: [FadeIn(two), FadeIn(l2[2])],
                 lambda: [FadeIn(xo), FadeIn(l2[3])])

    def sc01_element(self):
        title = self.title_bar("Pascal element")
        rows = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
        tri = [cells(v, -3.2, 2.35 - 0.7 * k, 0.7, GREY_B, None, 26) for k, v in enumerate(rows)]
        rl = VGroup(*[tx(f"row {k+1}", -5.8, 2.35 - 0.7 * k, 22, GREY_C) for k in range(5)])
        a1 = arr(tri[3][1].get_bottom(), tri[4][2].get_top() + LEFT * 0.12, GLD, 4, 0.15)
        a2 = arr(tri[3][2].get_bottom(), tri[4][2].get_top() + RIGHT * 0.12, GLD, 4, 0.15)
        self.nar("Pascal's triangle starts with one, and every number is the sum of the two above.",
                 lambda: [FadeIn(title), FadeIn(tri[0]), FadeIn(rl[0])],
                 lambda: cont(LaggedStart(*[FadeIn(VGroup(tri[k], rl[k])) for k in range(1, 5)], lag_ratio=0.5), 3),
                 lambda: [FadeIn(a1), FadeIn(a2), tri[3][1][0].animate.set_stroke(GLD, 5),
                          tri[3][2][0].animate.set_stroke(GLD, 5), tri[4][2][0].animate.set_fill(GRNc, 0.5)])
        f = mt(r"\text{element}(r,c)=\binom{r-1}{c-1}", -3.2, -1.55, 36, GLD)
        f2 = mt(r"(5,3):\ \binom{4}{2}=6", -3.2, -2.6, 36, GRNc)
        col = tx("column 3", -3.2, -0.95, 22, GLD)
        self.nar("The element in row r and column c is a binomial coefficient.",
                 lambda: [FadeOut(a1), FadeOut(a2), tri[3][1][0].animate.set_stroke(GREY_B, 2.5),
                          tri[3][2][0].animate.set_stroke(GREY_B, 2.5), FadeIn(col), FadeIn(f), rl[4].animate.set_color(GLD)])
        fac = VGroup(bdg("factorials first", 3.4, 1.6, REDc),
                     mt(r"20!\approx 2.4\times 10^{18}", 3.4, 0.6, 36),
                     mt(r"21!\approx 5.1\times 10^{19}", 3.4, -0.2, 36, REDc),
                     mt(r"\text{long long max}\approx 9.2\times 10^{18}", 3.4, -1.1, 32, GREY_B))
        self.nar("Building factorials overflows quickly.", lambda: FadeIn(fac[0:2]), lambda: FadeIn(fac[2:]))
        cp = CP(CODE_ELEM, 0.4, 2.1, fs=22, lh=0.46, w=6.2)
        cp.hl.set_opacity(0)
        res = Var("res", 1, P2(1.0, -0.8), GRNc, 32)
        iv = Var("i", "-", P2(4.2, -0.8), GLD, 32)
        self.nar("Instead, multiply and divide one factor at a time.",
                 lambda: [FadeOut(fac)],
                 lambda: [FadeIn(cp.g), FadeIn(res.t), FadeIn(iv.t)],
                 lambda: cp.show(2),
                 lambda: cp.show(3))
        s1 = mt(r"i=0:\ \ 1\times 4\,/\,1=4", 3.4, -1.7, 34)
        s2 = mt(r"i=1:\ \ 4\times 3\,/\,2=6", 3.4, -2.5, 34)
        self.nar("The fifth row, third column, is six.",
                 lambda: [cp.show(2), iv.set(0), FadeIn(s1)],
                 lambda: [cp.show(3), res.set(4)],
                 lambda: [cp.show(2), iv.set(1), FadeIn(s2)],
                 lambda: [cp.show(3), res.set(6)],
                 lambda: [FadeIn(f2), tri[4][2][0].animate.set_fill(GRNc, 0.8).set_stroke(GRNc, 6)])

    def sc02_row(self):
        title = self.title_bar("Pascal row and triangle")
        vals = [1, 5, 10, 10, 5, 1]
        row = AV(["1", "", "", "", "", ""], cx=-3.3, y=1.7, w=0.85, fs=30, idx=False)
        lab = tx("row 6", -3.3, 2.55, 24, GLD)
        cp = CP(CODE_ROW, 0.4, 2.1, fs=22, lh=0.46, w=6.2)
        self.nar("A whole row follows the same rule.",
                 lambda: [FadeIn(title), FadeIn(row.g), FadeIn(lab), FadeIn(cp.g)])
        f = mt(r"v_i = v_{i-1}\times\frac{r-i}{i},\quad r=6", -3.3, 0.35, 36, GLD)
        self.nar("Each value is the previous one times the remaining count, divided by the position.",
                 lambda: [FadeIn(f), cp.show(3)])
        muls = [r"1\times 5/1=5", r"5\times 4/2=10", r"10\times 3/3=10", r"10\times 2/4=5", r"5\times 1/5=1"]
        lines = [mt(s, -3.3, -0.65 - 0.5 * k, 32) for k, s in enumerate(muls)]
        cst = cost("time", r"O(r)", GRNc, P2(3.4, -1.2), 38)
        steps = []
        for k in range(5):
            steps.append(lambda k=k: [FadeIn(lines[k]), row.setv(k + 1, vals[k + 1]), box(row, k + 1, BLUEc)])
        steps.append(lambda: FadeIn(cst))
        self.nar("That gives one, five, ten, ten, five, one in linear time.", *steps)
        rows = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1], [1, 5, 10, 10, 5, 1]]
        tri = [cells(v, -3.3, 2.2 - 0.62 * k, 0.62, GREY_B, {i: GRNc for i in range(len(v))} if k == 5 else None, 24)
               for k, v in enumerate(rows)]
        cst2 = cost("time", r"O(n^2)", GRNc, P2(3.4, -1.9), 38)
        nl = tx("repeat for r = 1 .. n", 3.4, -1.1, 24, GLD)
        self.nar("The full triangle just builds every row.",
                 lambda: [FadeOut(row.g), FadeOut(lab), FadeOut(f), FadeOut(VGroup(*lines)), FadeOut(cst), cp.off()],
                 lambda: cont(LaggedStart(*[FadeIn(t) for t in tri], lag_ratio=0.5), 3),
                 lambda: [FadeIn(nl), FadeIn(cst2)])

    def sc03_majority(self):
        title = self.title_bar("Majority over n/3")
        a = [1, 1, 1, 3, 3, 2, 2, 2]
        A = AV(a, cx=-3.3, y=1.75, w=0.74, fs=28)
        th = mt(r"\text{count}>\lfloor 8/3\rfloor = 2", -3.3, 2.75, 34, GLD)
        self.nar("Now find every value that appears more than a third of the time.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(th)])
        why = mt(r"3\ \text{values}\times 3 = 9 > 8", -3.3, 0.1, 36, REDc)
        self.nar("At most two such values exist.", lambda: FadeIn(why))

        def slot(x, name):
            r = RoundedRectangle(corner_radius=0.15, width=2.8, height=1.7, color=PUR, stroke_width=3).set_fill(PUR, 0.08).move_to(P2(x, -0.75))
            t = tx(name, x, -0.2, 22, PUR)
            return VGroup(r, t).shift(DOWN * 0.45)
        s1, s2 = slot(-4.9, "slot 1"), slot(-1.7, "slot 2")
        e1 = Var("e1", "-", P2(-5.9, -1.15), BLUEc, 28)
        c1 = Var("c1", 0, P2(-5.9, -1.65), GLD, 28)
        e2 = Var("e2", "-", P2(-2.7, -1.15), BLUEc, 28)
        c2 = Var("c2", 0, P2(-2.7, -1.65), GLD, 28)
        cp = CP(CODE_MAJ, 0.4, 2.1, fs=22, lh=0.46, w=6.2)
        self.nar("So we keep two candidates and two counts.",
                 lambda: [FadeOut(why), FadeIn(s1), FadeIn(s2), FadeIn(e1.t), FadeIn(c1.t), FadeIn(e2.t), FadeIn(c2.t), FadeIn(cp.g)])
        ptr = Ptr(A, "x", 0, GLD)

        def go(i, line, *ups):
            def f():
                out = [cp.show(line + 1), box(A, i, BLUEc)]
                if i:
                    out += [ptr.to(i), plain(A, i - 1)]
                else:
                    out += [FadeIn(ptr.g)]
                return out + [v.set(val) for v, val in ups]
            return f
        self.nar("A match raises its count.",
                 go(0, 4, (e1, 1), (c1, 1)), go(1, 2, (c1, 2)), go(2, 2, (c1, 3)))
        self.nar("An empty slot takes a new candidate.",
                 go(3, 5, (e2, 3), (c2, 1)), go(4, 3, (c2, 2)))
        self.nar("Otherwise both counts fall together.",
                 go(5, 6, (c1, 2), (c2, 1)), go(6, 6, (c1, 1), (c2, 0)), go(7, 5, (e2, 2), (c2, 1)))
        cp2 = CP(CODE_VER, 0.4, 2.1, fs=22, lh=0.46, w=6.2)
        n1 = Var("n1", 0, P2(-5.9, -2.6), GRNc, 28)
        n2 = Var("n2", 0, P2(-2.7, -2.6), GRNc, 28)
        self.nar("A final pass verifies the survivors.",
                 lambda: [FadeOut(cp.g), FadeOut(ptr.g), plain(A, 7)],
                 lambda: [FadeIn(cp2.g), FadeIn(n1.t), FadeIn(n2.t)],
                 lambda: [cp2.show(2), box(A, 0, GRNc), box(A, 1, GRNc), box(A, 2, GRNc), n1.set(3)],
                 lambda: [cp2.show(3), box(A, 5, PUR), box(A, 6, PUR), box(A, 7, PUR), n2.set(3)],
                 lambda: cp2.show(5))
        ans = bdg("answer: 1 and 2", -3.3, -3.45, GRNc, 28)
        self.nar("The answer is one and two.", lambda: [cp2.show(7), FadeIn(ans)])

    def sc04_threesum(self):
        title = self.title_bar("Three sum")
        raw = [-1, 0, 1, 2, -1, -4]
        A = AV(raw, cx=-3.3, y=1.5, w=0.85, fs=28)
        eq = mt(r"a+b+c=0", -3.3, 2.65, 38, GLD)
        self.nar("Find all unique triplets that add to zero.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(eq)])
        br = VGroup(bdg("brute: three loops", -3.3, -0.1, REDc), cost("time", r"O(n^3)", REDc, P2(-3.3, -0.8), 38))
        self.nar("Three loops cost order n cubed.", lambda: FadeIn(br))
        bt = VGroup(bdg("better: set for the third value", -3.3, -1.7, GLD),
                    cost("time", r"O(n^2)", GLD, P2(-4.4, -2.4), 36), cost("space", r"O(n)", GLD, P2(-1.9, -2.4), 36))
        self.nar("A set for the third value gives order n squared with extra memory.", lambda: FadeIn(bt))
        srt = sorted(raw)
        best = bdg("best: sort, then two pointers", 3.5, 0.4, GRNc, 26)
        self.nar("The best way sorts first.",
                 lambda: [FadeOut(br), FadeOut(bt), FadeIn(best)],
                 lambda: [A.setv(i, v) for i, v in enumerate(srt)])
        cp = CP(CODE_3SUM, 0.3, 2.9, fs=23, lh=0.37, w=6.6)
        pi = Ptr(A, "i", 0, PUR)
        pl = Ptr(A, "l", 1, GLD)
        pr = Ptr(A, "r", 5, GLD)
        sm = Var("sum", -3, P2(-4.0, -1.15), GLD, 32)
        found = tx("triplets:", -5.6, -2.0, 24, GREY_B)
        self.nar("Fix one value, then close two pointers inward.",
                 lambda: [FadeOut(best), FadeIn(cp.g), FadeIn(pi.g), box(A, 0, PUR)],
                 lambda: [cp.show(3), FadeIn(pl.g), FadeIn(pr.g)],
                 lambda: [cp.show(5), FadeIn(sm.t)])
        ssmall = mt(r"\text{sum}<0:\ l\to", -4.7, -2.75, 34, GLD)
        slarge = mt(r"\text{sum}>0:\ \leftarrow r", -1.8, -2.75, 34, GLD)

        def mv(line, l=None, r=None, s=None):
            def f():
                out = [cp.show(line)]
                if l is not None:
                    out.append(pl.to(l))
                if r is not None:
                    out.append(pr.to(r))
                if s is not None:
                    out.append(sm.set(s))
                return out
            return f
        self.nar("A sum too small moves the left pointer, and a sum too large moves the right one.",
                 lambda: [cp.show(6), FadeIn(ssmall)], mv(6, l=2, s=-3), mv(6, l=3, s=-2), mv(6, l=4, s=-1),
                 lambda: [cp.show(7), FadeIn(slarge)])
        t1 = bdg("-1, -1, 2", -3.9, -2.0, GRNc, 24)
        t2 = bdg("-1, 0, 1", -1.5, -2.0, GRNc, 24)
        self.nar("Skipping equal neighbours removes repeated triplets.",
                 lambda: [FadeOut(ssmall), FadeOut(slarge), cp.show(1), plain(A, 0), box(A, 1, PUR), pi.to(1), pl.to(2), pr.to(5), sm.set(0), FadeIn(found)],
                 lambda: [cp.show(9), box(A, 2, GRNc), box(A, 5, GRNc), FadeIn(t1)],
                 lambda: [cp.show(11), plain(A, 2), plain(A, 5), pl.to(3), pr.to(4)],
                 lambda: [cp.show(9), box(A, 3, GRNc), box(A, 4, GRNc), FadeIn(t2)],
                 lambda: [cp.show(2), plain(A, 1), plain(A, 3), plain(A, 4), box(A, 2, REDc), pi.to(2), FadeOut(pl.g), FadeOut(pr.g)])

        def third():
            pl.jumpto(4)
            pr.jumpto(5)
            return [cp.show(5), plain(A, 2), box(A, 3, PUR), pi.to(3), FadeIn(pl.g), FadeIn(pr.g), sm.set(3)]
        self.nar("At zero, the sum is too large, so the right pointer moves.",
                 third,
                 lambda: [cp.show(7), pr.to(4), FadeOut(pl.g)])
        self.nar("We find minus one, minus one, two, and minus one, zero, one.",
                 lambda: [cp.off(), FadeOut(pr.g), FadeOut(pi.g), plain(A, 3), t1.animate.scale(1.12)],
                 lambda: t2.animate.scale(1.12))

    def sc05_foursum(self):
        title = self.title_bar("Four sum")
        raw = [1, 0, -1, 0, -2, 2]
        A = AV(raw, cx=-3.45, y=0.9, w=0.82, fs=28, idx=False)
        tg = tx("target = 0", -3.45, 2.85, 26, GLD)
        cp = CP(CODE_4SUM, -0.2, 2.95, fs=22, lh=0.335, w=6.9)
        pi = Ptr(A, "i", 0, PUR, up=True)
        pj = Ptr(A, "j", 1, PUR, up=True)
        pl = Ptr(A, "l", 2, GLD)
        pr = Ptr(A, "r", 5, GLD)
        srt = sorted(raw)
        self.nar("Four sum fixes two values and closes two pointers on the rest.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(tg), FadeIn(cp.g)],
                 lambda: [A.setv(i, v) for i, v in enumerate(srt)],
                 lambda: [cp.show(3), FadeIn(pi.g), FadeIn(pj.g), box(A, 0, PUR), box(A, 1, PUR)],
                 lambda: [cp.show(6), FadeIn(pl.g), FadeIn(pr.g)])
        dup = tx("equal neighbours: skip", -3.45, -1.55, 24, REDc)
        self.nar("Skip duplicates at all four positions.",
                 lambda: [cp.show(2), FadeIn(dup), box(A, 2, REDc), box(A, 3, REDc)],
                 lambda: cp.show(4), lambda: cp.show(16), lambda: cp.show(17))
        ov = VGroup(mt(r"4\times 10^9 > 2^{31}-1", -3.45, -2.1, 34, REDc))
        self.nar("Use long long, since four ints can overflow.",
                 lambda: [FadeOut(dup), plain(A, 2), plain(A, 3), cp.show(8), FadeIn(ov)])
        cst = cost("time", r"O(n^3)", GRNc, P2(-3.45, -2.9), 38)
        self.nar("The cost is order n cubed.", lambda: [cp.show(3), FadeIn(cst)])

        def quad(i, j, l, r):
            def f():
                out = [cp.show(13), pi.to(i), pj.to(j), pl.to(l), pr.to(r)]
                for k in range(6):
                    if k in (i, j):
                        out.append(box(A, k, PUR))
                    elif k in (l, r):
                        out.append(box(A, k, GRNc))
                    else:
                        out.append(plain(A, k))
                return out
            return f
        q = [bdg("-2, -1, 1, 2", -3.45, -1.65, GRNc, 24), bdg("-2, 0, 0, 2", -3.45, -2.3, GRNc, 24),
             bdg("-1, 0, 0, 1", -3.45, -2.95, GRNc, 24)]
        self.nar("The answers are minus two, minus one, one, two, then minus two, zero, zero, two, then minus one, zero, zero, one.",
                 lambda: [FadeOut(ov), FadeOut(cst), *quad(0, 1, 4, 5)()], lambda: FadeIn(q[0]),
                 quad(0, 2, 3, 5), lambda: FadeIn(q[1]),
                 quad(1, 2, 3, 4), lambda: FadeIn(q[2]))

    def sc06_zerosum(self):
        title = self.title_bar("Largest zero sum block")
        a = [15, -2, 2, -8, 1, 7, 10, 23]
        pre = [15, 13, 15, 7, 8, 15, 25, 48]
        A = AV(a, cx=-3.3, y=2.0, w=0.74, fs=26)
        self.nar("Find the longest block that sums to zero.", lambda: [FadeIn(title), FadeIn(A.g)])
        P = AV([""] * 8, cx=-3.3, y=0.55, w=0.74, fs=26, idx=False)
        pl = tx("prefix sum", -3.3, -0.1, 22, PUR)
        br = BraceBetweenPoints(P2(A.c[1][0] - 0.33, 2.45), P2(A.c[2][0] + 0.33, 2.45), UP, color=GRNc)
        brt = tx("sum 0", (A.c[1][0] + A.c[2][0]) / 2, 2.95, 22, GRNc)
        self.nar("If a prefix sum repeats, the block in between sums to zero.",
                 lambda: [FadeIn(VGroup(*P.r)), FadeIn(pl), P.setv(0, 15), P.setv(1, 13), P.setv(2, 15)],
                 lambda: [box(P, 0, GLD), box(P, 2, GLD)],
                 lambda: [box(A, 1, GRNc), box(A, 2, GRNc), FadeIn(br), FadeIn(brt)])
        cp = CP(CODE_ZERO, 0.4, 2.2, fs=22, lh=0.44, w=6.2)
        mh = tx("first index of each prefix", -3.3, -1.1, 22, PUR)
        best = Var("best", 0, P2(1.4, -2.75), GRNc, 34)
        keys = [(0, -1), (15, 0), (13, 1), (7, 3), (8, 4), (25, 6), (48, 7)]
        xs = [-5.95, -5.05, -4.15, -3.25, -2.35, -1.45, -0.55]
        ent = [VGroup(cell(k, x, -1.65, 0.8, PUR, None, 24), cell(v, x, -2.4, 0.8, GREY_B, None, 24)) for (k, v), x in zip(keys, xs)]
        mark = Triangle(color=GLD).set_fill(GLD, 1).scale(0.13).move_to(P2(A.c[0][0], 1.13))

        def at(i):
            return mark.animate.move_to(P2(A.c[i][0], 1.13))
        row_clear = lambda: [plain(A, 1), plain(A, 2), plain(P, 0), plain(P, 2), FadeOut(br), FadeOut(brt), *blank(P, (0, 1, 2))]
        self.nar("So we store the first index of every prefix.",
                 lambda: row_clear() + [FadeIn(cp.g), FadeIn(mh), FadeIn(ent[0]), FadeIn(best.t)],
                 lambda: [cp.show(8), FadeIn(mark), P.setv(0, 15), FadeIn(ent[1])],
                 lambda: [cp.show(8), at(1), P.setv(1, 13), FadeIn(ent[2])],
                 lambda: [cp.show(7), at(2), P.setv(2, 15), box(P, 2, GLD), ent[1][0][0].animate.set_fill(GLD, 0.5), best.set(2)])
        self.nar("The longest such block has length five.",
                 lambda: [cp.show(8), at(3), plain(P, 2), ent[1][0][0].animate.set_fill(BG, 1), P.setv(3, 7), FadeIn(ent[3])],
                 lambda: [cp.show(8), at(4), P.setv(4, 8), FadeIn(ent[4])],
                 lambda: [cp.show(7), at(5), P.setv(5, 15), box(P, 0, GLD), box(P, 5, GLD), ent[1][0][0].animate.set_fill(GLD, 0.5), best.set(5),
                          *[box(A, k, GRNc) for k in range(1, 6)]],
                 lambda: [cp.show(8), at(6), P.setv(6, 25), FadeIn(ent[5])],
                 lambda: [cp.show(8), at(7), P.setv(7, 48), FadeIn(ent[6])])

    def sc07_xor(self):
        title = self.title_bar("Count blocks with XOR K")
        a = [4, 2, 2, 6, 4]
        A = AV(a, cx=-3.3, y=2.0, w=0.85, fs=30)
        kb = bdg("K = 6", -0.45, 2.0, GLD, 24)
        self.nar("Count the blocks whose XOR equals K.", lambda: [FadeIn(title), FadeIn(A.g), FadeIn(kb)])
        bits = VGroup(mono("4 = 100", -3.3, 0.45), mono("2 = 010", -3.3, -0.05),
                      Line(P2(-4.4, -0.35), P2(-2.2, -0.35), color=GREY_B), mono("6 = 110", -3.3, -0.7, 28, GRNc))
        self.nar("XOR is the bitwise exclusive or.", lambda: FadeIn(bits[:2]), lambda: FadeIn(bits[2:]))
        f1 = mt(r"\text{xor}(l..r)=P_r\oplus P_{l-1}", -3.3, -1.7, 36, PUR)
        self.nar("A block's XOR is the XOR of two prefixes.", lambda: [FadeIn(f1)])
        f2 = mt(r"P_{l-1}=P_r\oplus K", -3.3, -2.5, 36, GRNc)
        cp = CP(CODE_XOR, 0.4, 2.2, fs=22, lh=0.44, w=6.2)
        self.nar("So we look for earlier prefixes equal to the current prefix XOR K.",
                 lambda: [FadeIn(f2), FadeIn(cp.g)], lambda: cp.show(6))
        P = AV([""] * 5, cx=-3.3, y=0.45, w=0.85, fs=30, idx=False)
        pl = tx("prefix XOR", -3.3, -0.25, 22, PUR)
        mh = tx("prefix : times seen", -3.3, -1.0, 22, PUR)
        res = Var("res", 0, P2(1.4, -2.85), GRNc, 34)

        def ent(k, v, x):
            return VGroup(cell(k, x, -1.55, 0.8, PUR, None, 26), cell(v, x, -2.3, 0.8, GREY_B, None, 26))
        e0, e4, e6, e2 = ent(0, 1, -4.65), ent(4, 1, -3.75), ent(6, 1, -2.85), ent(2, 1, -1.95)

        def count(e, v):
            new = Text(str(v), font_size=26, color=WHITE).move_to(e[1][0])
            return Transform(e[1][1], new)
        want = [mt(s, 3.5, -2.15, 34, GLD) for s in [r"4\oplus 6=2:\ \text{none}", r"6\oplus 6=0:\ \text{1 block}",
                r"4\oplus 6=2:\ \text{none}", r"2\oplus 6=4:\ \text{2 blocks}", r"6\oplus 6=0:\ \text{1 block}"]]
        self.nar("A map counts them.",
                 lambda: [FadeOut(bits), FadeOut(f1), FadeOut(f2), FadeIn(P.g), FadeIn(pl), FadeIn(mh), FadeIn(e0), FadeIn(res.t), cp.show(1)],
                 lambda: [cp.show(6), box(A, 0, BLUEc), P.setv(0, 4), FadeIn(want[0])],
                 lambda: [cp.show(7), FadeIn(e4)],
                 lambda: [cp.show(6), plain(A, 0), box(A, 1, BLUEc), P.setv(1, 6), FadeOut(want[0]), FadeIn(want[1]), e0[0][0].animate.set_fill(GLD, 0.5), res.set(1)],
                 lambda: [cp.show(7), FadeIn(e6), e0[0][0].animate.set_fill(BG, 1)])
        self.nar("There are four such blocks.",
                 lambda: [cp.show(6), plain(A, 1), box(A, 2, BLUEc), P.setv(2, 4), FadeOut(want[1]), FadeIn(want[2])],
                 lambda: [cp.show(7), count(e4, 2)],
                 lambda: [cp.show(6), plain(A, 2), box(A, 3, BLUEc), P.setv(3, 2), FadeOut(want[2]), FadeIn(want[3]), e4[0][0].animate.set_fill(GLD, 0.5), res.set(3)],
                 lambda: [cp.show(7), FadeIn(e2), e4[0][0].animate.set_fill(BG, 1)],
                 lambda: [cp.show(6), plain(A, 3), box(A, 4, BLUEc), P.setv(4, 6), FadeOut(want[3]), FadeIn(want[4]), e0[0][0].animate.set_fill(GLD, 0.5), res.set(4)],
                 lambda: [cp.show(7), count(e6, 2), e0[0][0].animate.set_fill(BG, 1)])

    def sc01b_why(self):
        title = self.title_bar("Pascal element: why and edges")
        br = mono("simple: build all rows up to row r", 0, 2.6, 28, REDc, w=11)
        self.nar("The simple way builds the whole triangle up to row r, which takes order r squared.",
                 [FadeIn(title), FadeIn(br)])
        a = mt(r"\binom{4}{1}=\frac{4}{1}=4,\qquad \binom{4}{2}=4\cdot\frac{3}{2}=6", 0, 1.6, 38, GLD)
        self.nar("Why is every division exact?", self.ask("Why no fractions?"))
        self.nar("After each step the result is itself a binomial coefficient, so it is a whole number.",
                 self.hush(), lambda: FadeIn(a))
        r = [eg_row(0.4, "c = 1", "1", "the loop never runs"),
             eg_row(-0.4, "c = r", "1", "the right edge"),
             eg_row(-1.2, "r = 100000", "overflow", "the value itself can be huge", REDc)]
        self.nar("The first and last column are always one.", lambda: FadeIn(r[0]), lambda: FadeIn(r[1]))
        self.nar("For large rows even the answer may not fit, and then a modulus is needed.", lambda: FadeIn(r[2]))
        c = costs(r"O(c)", r"O(1)", -2.5)
        self.nar("The loop runs c minus one times and uses constant memory.", lambda: FadeIn(c))

    def sc02b_why(self):
        title = self.title_bar("Pascal rows: why and edges")
        f = mt(r"\binom{n}{i}=\binom{n}{i-1}\cdot\frac{n-i+1}{i},\quad n=r-1", 0, 2.4, 40, GLD)
        br = pnote("simple: compute every element from scratch, order r squared per row", 1.2, REDc)
        self.nar("This step works because neighbouring binomial coefficients differ by one simple factor.",
                 [FadeIn(title), FadeIn(f)])
        self.nar("Computing each element on its own would repeat that work and cost order r squared per row.",
                 lambda: FadeIn(br))
        r = [eg_row(0.2, "row 1", "[1]", "the loop never runs"),
             eg_row(-0.6, "row 2", "[1,1]", "one step"),
             eg_row(-1.4, "row 35", "over 2^31", "use long long", REDc)]
        self.nar("The first row is just one, and the second is one, one.", lambda: FadeIn(r[0]), lambda: FadeIn(r[1]))
        self.nar("Middle values outgrow an int around row thirty five, so we keep them in long long.",
                 lambda: FadeIn(r[2]))
        c = costs(r"O(r^2)\ \text{for } r \text{ rows}", r"O(1)\ \text{extra}", -2.6)
        self.nar("The full triangle holds about half r squared numbers, so no method can be faster.",
                 lambda: FadeIn(c))

    def sc03b_why(self):
        title = self.title_bar("Majority: why cancelling is safe")
        br = pnote("simple: count every value, order n squared or extra memory", 2.6, REDc)
        self.nar("Counting every value takes order n squared, or a map with extra memory.",
                 [FadeIn(title), FadeIn(br)])
        a = cells([1, 2, 3], 0, 1.4, 0.9, GLD, None, 32)
        self.nar("When both counts fall, we throw away three different values at once.", lambda: FadeIn(a))
        m = mt(r"\text{groups of three}\le\lfloor n/3\rfloor<\text{count of a winner}", 0, 0.2, 36, GRNc)
        self.nar("That can happen at most n over three times, fewer than a winner appears.", lambda: FadeIn(m))
        self.nar("So every real winner is still held at the end.",
                 lambda: a.animate.set_opacity(0.3))
        self.nar("What breaks if we skip the second pass?", self.ask("Skip the check?", "doubtful"))
        b = cells([1, 2, 3, 4], 0, -1.1, 0.9, REDc, None, 32)
        self.nar("For one, two, three, four, a slot still holds four, which appears only once.",
                 lambda: FadeIn(b), lambda: b[3][0].animate.set_fill(REDc, 0.6))
        n = pnote("candidates are only possible winners until counted", -2.1, GLD)
        self.nar("The slots hold only possible winners until we count them.", self.hush(), lambda: FadeIn(n))
        c = costs(r"O(n)", r"O(1)", -3.0)
        self.nar("Two passes give linear time with constant extra memory.", lambda: FadeIn(c))

    def sc04b_why(self):
        title = self.title_bar("Three sum: why and edges")
        A = AV([-4, -1, -1, 0, 1, 2], cx=0, y=2.2, w=0.85, fs=30, idx=False)
        self.nar("Why may a pointer move without losing a triplet?",
                 [FadeIn(title), FadeIn(A.g)], self.ask("Do we skip answers?"))
        t = pnote("sum too small: even the largest partner cannot save this left value", 1.1, GLD)
        self.nar("If the sum is too small, the left value fails even with the largest partner.",
                 self.hush(), lambda: [FadeIn(t), box(A, 1, REDc), box(A, 5, GLD)])
        u = pnote("sum too large: even the smallest partner cannot save this right value", 0.4, GLD)
        self.nar("If the sum is too large, the right value fails even with the smallest partner.",
                 lambda: [FadeIn(u), plain(A, 1), plain(A, 5), box(A, 5, REDc)])
        r = [eg_row(-0.5, "[0,0,0,0]", "[0,0,0]", "one triplet only"),
             eg_row(-1.25, "[1,-1]", "none", "fewer than three"),
             eg_row(-2.0, "[1,2,3]", "none", "all positive")]
        self.nar("Four zeros give just one triplet, thanks to the skipping.", lambda: FadeIn(r[0]))
        self.nar("Fewer than three values, or all positive ones, give nothing.",
                 lambda: FadeIn(r[1]), lambda: FadeIn(r[2]))
        c = costs(r"O(n^2)", r"O(1)\ \text{besides output}", -2.9)
        self.nar("Each fixed value needs one linear sweep, so the total is order n squared.", lambda: FadeIn(c))

    def sc05b_edges(self):
        title = self.title_bar("Four sum: why and edges")
        br = pnote("simple: four loops, order n to the fourth", 2.6, REDc)
        self.nar("Four loops would cost order n to the fourth.", [FadeIn(title), FadeIn(br)])
        m = pnote("fix two values, then the same two pointer argument finds the other two", 1.7, GLD)
        self.nar("After fixing two values we need a pair with a known sum, so the same argument applies.",
                 lambda: FadeIn(m))
        r = [eg_row(0.6, "[1,2,3] t=6", "none", "fewer than four"),
             eg_row(-0.2, "[2,2,2,2,2] t=8", "[2,2,2,2]", "reported once"),
             eg_row(-1.0, "four of 10^9", "4 x 10^9", "needs long long", REDc)]
        self.nar("Fewer than four values give no answer.", lambda: FadeIn(r[0]))
        self.nar("Five twos still give a single answer, because equal neighbours are skipped.", lambda: FadeIn(r[1]))
        self.nar("Four large values overflow an int, which is why the sum starts as long long.", lambda: FadeIn(r[2]))
        c = costs(r"O(n^3)", r"O(1)\ \text{besides output}", -2.4)
        self.nar("There are about n squared fixed pairs, each with a linear sweep.", lambda: FadeIn(c))

    def sc06b_why(self):
        title = self.title_bar("Zero sum block: why and edges")
        br = pnote("simple: add up every block, order n squared", 2.7, REDc)
        f = mt(r"\text{sum}(l..r)=P_r-P_{l-1}=0\iff P_r=P_{l-1}", 0, 1.8, 40, GLD, w=12)
        self.nar("Trying every block takes order n squared.", [FadeIn(title), FadeIn(br)])
        self.nar("A block sums to zero exactly when the prefix sums at both ends are equal.", lambda: FadeIn(f))
        self.nar("For the longest block we keep the earliest index of each prefix, never a later one.",
                 lambda: f.animate.set_color(GRNc))
        self.nar("What breaks without the entry for prefix zero at index minus one?",
                 self.ask("Why minus one?"))
        r = [eg_row(0.5, "[1,-1]", "2", "the block starts at index 0"),
             eg_row(-0.3, "[0,0,0]", "3", "all zeros: whole array"),
             eg_row(-1.1, "[1,2,3]", "0", "no prefix repeats")]
        self.nar("Blocks starting at the first element would be missed.", lambda: FadeIn(r[0]))
        self.nar("All zeros give the whole array, and no repeat gives zero.",
                 self.hush(), lambda: FadeIn(r[1]), lambda: FadeIn(r[2]))
        c = costs(r"O(n)\ \text{average}", r"O(n)", -2.5)
        self.nar("With a hash map this is linear on average, using linear memory.", lambda: FadeIn(c))

    def sc07b_why(self):
        title = self.title_bar("XOR blocks: why and edges")
        f = mt(r"P_r\oplus P_{l-1}=\text{xor}(l..r)\quad\text{since}\quad x\oplus x=0", 0, 2.5, 40, GLD, w=12)
        self.nar("A value XORed with itself is zero, so the shared prefix cancels out.",
                 [FadeIn(title), FadeIn(f)])
        br = pnote("simple: extend every start, order n squared", 1.5, REDc)
        self.nar("Extending every starting point costs order n squared.", lambda: FadeIn(br))
        self.nar("Why does the map start with prefix zero seen once?", self.ask("Why start with 0?"))
        r = [eg_row(0.5, "[6], K=6", "1", "needs the empty prefix"),
             eg_row(-0.3, "[5,5], K=0", "1", "the pair cancels"),
             eg_row(-1.1, "[1,2], K=7", "0", "no block matches")]
        self.nar("It stands for the empty prefix, so blocks from the start are counted.",
                 self.hush(), lambda: FadeIn(r[0]))
        self.nar("With K zero we count blocks that cancel, and some inputs have no match.",
                 lambda: FadeIn(r[1]), lambda: FadeIn(r[2]))
        o = pnote("many blocks can match, so the count is long long", -2.0, REDc)
        self.nar("The count can reach about n squared over two, so it is long long.", lambda: FadeIn(o))
        c = costs(r"O(n)\ \text{average}", r"O(n)", -2.9)
        self.nar("One pass with a hash map is linear on average.", lambda: FadeIn(c))

    def sc90_recap(self):
        h = tx("Recap", 0, 3.1, 34, GLD)
        rows = [
            recap_row(cells([1, 4, 6, 4, 1], 0, 0, 0.6), "Pascal values: one factor at a time", 2.0),
            recap_row(VGroup(badge("e1 : c1", PUR), badge("e2 : c2", PUR)).arrange(RIGHT), "Third majority: two candidates", 0.9),
            recap_row(VGroup(cells([-1, 0, 1, 2], 0, 0, 0.6), arr(P2(-1.9, 0), P2(-1.3, 0), GLD), arr(P2(1.9, 0), P2(1.3, 0), GLD)),
                      "Three and four sum: sort, two pointers", -0.2),
            recap_row(cells([15, 13, 15], 0, 0, 0.6, PUR, {0: GRNc, 2: GRNc}), "Repeated prefix: zero sum block", -1.3),
            recap_row(MathTex(r"P_{l-1}=P_r\oplus K", color=PUR), "XOR prefixes count XOR blocks", -2.4),
        ]
        self.nar("To recap. Pascal values come from one factor at a time. A third majority needs two candidates. Sorting enables two pointers for three and four sum. Repeated prefixes mean zero sum. XOR prefixes count XOR blocks.",
                 lambda: FadeIn(h), lambda: FadeIn(rows[0]), lambda: FadeIn(rows[1]), lambda: FadeIn(rows[2]),
                 lambda: FadeIn(rows[3]), lambda: FadeIn(rows[4]))

    def sc99_end(self):
        self.end_card("DSA 3.6", "Arrays: hard problems II")
