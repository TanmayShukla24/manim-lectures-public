from dsalib import *
from chelp import *

CODE_ATM = [
    "long long atMost(string &s, int k) {",
    "  int cnt[26] = {0}, d = 0, l = 0;",
    "  long long res = 0;",
    "  for (int r = 0; r < s.size(); r++) {",
    "    if (cnt[s[r]-'a']++ == 0) d++;",
    "    while (d > k) {",
    "      if (--cnt[s[l]-'a'] == 0) d--;",
    "      l++;",
    "    }",
    "    res += r - l + 1;",
    "  }",
    "  return res;",
    "}",
]
CODE_CEN = [
    "int best = 0, st = 0, n = s.size();",
    "for (int c = 0; c < 2*n - 1; c++) {",
    "  int l = c / 2, r = l + c % 2;",
    "  while (l>=0 && r<n && s[l]==s[r]) {",
    "    if (r - l + 1 > best) {",
    "      best = r - l + 1;",
    "      st = l;",
    "    }",
    "    l--; r++;",
    "  }",
    "}",
    "return s.substr(st, best);",
]
CODE_BEAUTY = [
    "int res = 0, n = s.size();",
    "for (int i = 0; i < n; i++) {",
    "  int f[26] = {0};",
    "  for (int j = i; j < n; j++) {",
    "    f[s[j] - 'a']++;",
    "    int hi = 0, lo = n;",
    "    for (int x : f)",
    "      if (x > 0) {",
    "        hi = max(hi, x);",
    "        lo = min(lo, x);",
    "      }",
    "    res += hi - lo;",
    "  }",
    "}",
]
CODE_REV = [
    "int st = 0, n = s.size();",
    "for (int i = 0; i <= n; i++) {",
    "  if (i == n || s[i] == ' ') {",
    "    int l = st, r = i - 1;",
    "    while (l < r)",
    "      swap(s[l++], s[r--]);",
    "    st = i + 1;",
    "  }",
    "}",
]


def at_most(s, k):
    cnt, l, res, out = {}, 0, 0, []
    for r, c in enumerate(s):
        cnt[c] = cnt.get(c, 0) + 1
        while len(cnt) > k:
            cnt[s[l]] -= 1
            if not cnt[s[l]]:
                del cnt[s[l]]
            l += 1
        res += r - l + 1
        out.append((l, r, res))
    return out


def centres(s):
    """one entry per expansion: (centre, l, r, best, start); l is None when nothing matches"""
    best, st, out = 0, 0, []
    n = len(s)
    for c in range(2 * n - 1):
        l = c // 2
        r = l + c % 2
        found = False
        while l >= 0 and r < n and s[l] == s[r]:
            if r - l + 1 > best:
                best, st = r - l + 1, l
            out.append((c, l, r, best, st))
            found = True
            l -= 1
            r += 1
        if not found:
            out.append((c, None, None, best, st))
    return out


def beauty(s):
    res, rows = 0, []
    for i in range(len(s)):
        f, row = {}, []
        for j in range(i, len(s)):
            f[s[j]] = f.get(s[j], 0) + 1
            b = max(f.values()) - min(f.values())
            res += b
            row.append((j, dict(f), b, res))
        rows.append(row)
    return rows


class D52(DS):
    nar = lazy_nar

    def sc00_title(self):
        self.title_card("DSA 5.2", "Strings: medium problems II")

    def sc00b_recap(self):
        h = tx("Where we are", 0, 3.0, 32, GLD)
        fr = VGroup(cells(list("tree"), -3.2, 1.5, 0.7), cells(["e:2", "r:1", "t:1"], -3.2, 0.6, 0.8, PUR), tx("frequencies", -3.2, -0.1, 22, GREY_B))
        pa = VGroup(cells(list("-042"), 3.2, 1.5, 0.7), mono("-42", 3.2, 0.6, 40, GRNc), tx("parsing", 3.2, -0.1, 22, GREY_B))
        self.nar("Last time we counted frequencies and parsed numbers one character at a time.",
                 lambda: [FadeIn(h), FadeIn(fr)], lambda: FadeIn(pa))
        S = AV(list("substring"), cx=0, y=-1.5, w=0.8, fs=34, idx=False)
        br = BraceBetweenPoints(P2(S.c[2][0] - 0.35, -1.9), P2(S.c[5][0] + 0.35, -1.9), DOWN, color=GLD)
        bt = tx("contiguous piece", (S.c[2][0] + S.c[5][0]) / 2, -2.6, 26, GLD)
        self.nar("Today we study substrings, which are contiguous pieces of a string.",
                 lambda: FadeIn(S.g),
                 lambda: [*[box(S, i, GLD) for i in range(2, 6)], FadeIn(br), FadeIn(bt)])

    def sc01_kdistinct(self):
        title = self.title_bar("1. Substrings with exactly K distinct")
        s = "pqpqs"
        A = AV(list(s), cx=-3.3, y=2.0, w=0.85, fs=34)
        kb = bdg("K = 2", -0.4, 2.0, GLD, 24)
        br = BraceBetweenPoints(P2(A.c[0][0] - 0.38, 2.45), P2(A.c[2][0] + 0.38, 2.45), UP, color=GRNc)
        bt = tx("pqp: 2 letters", A.c[1][0], 3.1, 22, GRNc)
        self.nar("Count the substrings with exactly K different letters.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(kb)],
                 lambda: [FadeIn(br), FadeIn(bt)])
        bru = VGroup(bdg("brute: every substring", -3.3, 0.2, REDc), cost("time", r"O(n^2)", REDc, P2(-3.3, -0.5), 40))
        self.nar("Checking every substring costs order n squared.",
                 lambda: [FadeOut(br), FadeOut(bt), FadeIn(bru)])
        cp = CP(CODE_ATM, 0.3, 2.75, fs=20, lh=0.38, w=6.35)
        win = Rectangle(width=0.85, height=0.9, color=GLD, stroke_width=6).move_to(A.c[0])
        self.nar("A window can count those with at most K letters.",
                 lambda: [FadeOut(bru), FadeIn(cp.g), cp.show(5)],
                 lambda: FadeIn(win))
        rv = Var("res", 0, P2(-5.4, 0.4), GRNc, 36)
        lv = Var("length", 0, P2(-3.0, 0.4), GLD, 36)
        tr = at_most(s, 2)
        assert [t[2] for t in tr] == [1, 3, 6, 10, 12]

        def wrect(l, r):
            return Rectangle(width=(r - l + 1) * 0.85, height=0.9, color=GLD, stroke_width=6).move_to((A.c[l] + A.c[r]) / 2)

        def step(l, r, res):
            return lambda: [cp.show(9), Transform(win, wrect(l, r)), lv.set(r - l + 1), rv.set(res)]
        self.nar("For each right end, we add the window length.",
                 lambda: [FadeIn(rv.t), FadeIn(lv.t)], *[step(*t) for t in tr])
        f = mt(r"\text{exact}(K)=\text{atMost}(K)-\text{atMost}(K-1)", -3.3, -0.8, 36, GLD, w=6.3)
        tr1 = at_most(s, 1)
        assert tr1[-1][2] == 5
        f2 = mt(r"\text{atMost}(2)=12,\quad \text{atMost}(1)=5", -3.3, -1.7, 36)
        self.nar("Exactly K is at most K minus at most K minus one.",
                 lambda: [cp.off(), FadeOut(win), FadeOut(lv.t), FadeOut(rv.t), FadeIn(f)],
                 lambda: FadeIn(f2))
        ans = mt(r"12-5=7", -3.3, -2.8, 54, GRNc)
        self.nar("The answer here is seven.", lambda: FadeIn(ans))

    def sc02_palindrome(self):
        title = self.title_bar("2. Longest palindromic substring")
        s = "babad"
        A = AV(list(s), cx=-3.3, y=2.0, w=0.95, fs=38)
        self.nar("Find the longest palindromic substring without dynamic programming.",
                 lambda: [FadeIn(title), FadeIn(A.g)])
        mark = Triangle(color=GLD).set_fill(GLD, 1).scale(0.14).rotate(PI).move_to(P2(A.c[1][0], 2.72))
        ct = tx("centre", A.c[1][0], 3.1, 22, GLD)
        self.nar("Every palindrome has a centre.",
                 lambda: [*[box(A, i, GRNc) for i in range(3)], FadeIn(mark), FadeIn(ct)])
        cx = [A.c[0][0] + k * 0.475 for k in range(9)]
        dots = VGroup(*[Dot(P2(x, 0.8), radius=0.08, color=GLD if k % 2 == 0 else PUR) for k, x in enumerate(cx)])
        f = mt(r"2n-1 = 9", -3.3, 0.25, 38, GLD)
        self.nar("There are two n minus one centres, on letters and between them.",
                 lambda: [*[plain(A, i) for i in range(3)], FadeOut(mark), FadeOut(ct), FadeIn(dots[0::2])],
                 lambda: [FadeIn(dots[1::2]), FadeIn(f)])
        cp = CP(CODE_CEN, 0.3, 2.5, fs=20, lh=0.4, w=6.35)
        mk = Triangle(color=GLD).set_fill(GLD, 1).scale(0.14).move_to(P2(cx[0], 0.48))
        best = Var("best", '""', P2(-4.4, -1.1), GRNc, 36)
        tr = centres(s)
        assert tr[-1][3:] == (3, 0)

        def step(c, l, r, b, st):
            def f_():
                o = [cp.show(3 if l is not None else 2), mk.animate.move_to(P2(cx[c], 0.48)), best.set(f'"{s[st:st + b]}"')]
                for i in range(5):
                    o.append(box(A, i, GLD) if l is not None and l <= i <= r else plain(A, i))
                return o
            return f_
        steps = [step(*t) for t in tr]
        self.nar("From each we expand while both sides match.",
                 lambda: [FadeOut(f), FadeIn(cp.g), FadeIn(mk), FadeIn(best.t)], *steps)
        cst = VGroup(cost("time", r"O(n^2)", GRNc, P2(-4.4, -2.0), 40), cost("extra space", r"O(1)", GRNc, P2(-1.7, -2.0), 40))
        self.nar("The cost is order n squared with constant memory.",
                 lambda: [cp.off(), *[plain(A, i) for i in range(5)], FadeOut(mk), FadeIn(cst)])
        b1 = BraceBetweenPoints(P2(A.c[0][0] - 0.4, 2.45), P2(A.c[2][0] + 0.4, 2.45), UP, color=GRNc)
        t1 = tx("bab", A.c[1][0], 3.1, 26, GRNc)
        b2 = BraceBetweenPoints(P2(A.c[1][0] - 0.4, 1.08), P2(A.c[3][0] + 0.4, 1.08), DOWN, color=BLUEc)
        t2 = tx("aba", A.c[2][0], 0.45, 26, BLUEc)
        self.nar("We get bab, and aba is equally long.",
                 lambda: [FadeOut(dots), FadeIn(b1), FadeIn(t1), *[box(A, i, GRNc) for i in range(3)]],
                 lambda: [FadeIn(b2), FadeIn(t2)])

    def sc03_beauty(self):
        title = self.title_bar("3. Sum of beauty of all substrings")
        s = "aabcb"
        rows = beauty(s)
        assert rows[-1][-1][3] == 5
        ex = VGroup(cells(list("aab"), -3.3, 1.9, 0.85, GREY_B, None, 34), mt(r"a:2,\quad b:1", -3.3, 0.8, 38),
                    mt(r"\text{beauty}=2-1=1", -3.3, -0.1, 40, GRNc))
        self.nar("The beauty of a string is the highest letter count minus the lowest count among present letters.",
                 lambda: [FadeIn(title), FadeIn(ex[0])], lambda: [FadeIn(ex[1]), FadeIn(ex[2])])
        A = AV(list(s), cx=-3.3, y=2.1, w=0.85, fs=34)
        sm = mt(r"\text{total}=\sum \text{beauty of each substring}", -3.3, 0.5, 34, GLD, w=6.2)
        self.nar("We add it over all substrings.", lambda: [FadeOut(ex), FadeIn(A.g), FadeIn(sm)])
        cp = CP(CODE_BEAUTY, 0.4, 2.55, fs=20, lh=0.39, w=6.2)
        K = cells(list("abc"), -3.3, 0.3, 0.9, PUR, None, 30)
        C = [cell(0, -3.3 + 0.9 * (k - 1), -0.6, 0.9, GREY_B, None, 30) for k in range(3)]
        kl = tx("counts (3 of the 26 shown)", -3.3, 1.0, 22, GREY_C)
        bv = Var("beauty", 0, P2(-5.6, -1.6), GLD, 34)
        tv = Var("res", 0, P2(-2.6, -1.6), GRNc, 34)

        def setc(k, v):
            return Transform(C[k][1], Text(str(v), font_size=30, color=WHITE).move_to(C[k][0]))
        last = [()]

        def step(i, j, f, b, res):
            def f_():
                o = [cp.show(11)]
                for k in range(5):
                    o.append(box(A, k, BLUEc) if i <= k <= j else plain(A, k))
                o += [setc(k, f.get(c, 0)) for k, c in enumerate("abc")]
                o += [bv.set(b), tv.set(res)]
                return o
            return f_
        self.nar("Fix the start and extend the end, updating twenty six counts.",
                 lambda: [FadeOut(sm), FadeIn(cp.g), FadeIn(K), FadeIn(VGroup(*C)), FadeIn(kl), FadeIn(bv.t), FadeIn(tv.t), cp.show(4)],
                 *[step(0, *t) for t in rows[0]])
        self.nar("Each step scans the counts for the maximum and minimum.",
                 lambda: cp.show(6), *[step(1, *t) for t in rows[1]])
        ans = bdg("total beauty = 5", -3.3, -2.6, GRNc, 34)
        self.nar("The total here is five.",
                 *[step(2, *t) for t in rows[2]], *[step(3, *t) for t in rows[3]], step(4, *rows[4][0]),
                 lambda: [cp.off(), FadeIn(ans)])

    def sc04_revwords(self):
        title = self.title_bar("4. Reverse every word")
        s = "Let us learn"
        A = AV([c if c != " " else "_" for c in s], cx=-3.35, y=1.7, w=0.5, fs=30, idx=False)
        for i, c in enumerate(s):
            if c == " ":
                A.t[i].set_opacity(0)
                A.r[i].set_fill(GREY_D, 0.9)
        lab = tx("grey cells are spaces", -3.35, 2.6, 22, GREY_C)
        words = [(0, 2), (4, 5), (7, 11)]
        unders = VGroup(*[Line(P2(A.c[a][0] - 0.2, 1.3), P2(A.c[b][0] + 0.2, 1.3), color=PUR, stroke_width=6) for a, b in words])
        self.nar("Reverse the letters of each word but keep the word order.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(lab)], lambda: FadeIn(unders))
        cp = CP(CODE_REV, 0.4, 2.1, fs=22, lh=0.46, w=6.2)
        pl = Ptr(A, "l", 0, GLD)
        pr = Ptr(A, "r", 2, GRNc)
        cur = list(s)
        steps = [lambda: [FadeIn(cp.g), cp.show(2)]]
        st = 0
        for i in range(len(s) + 1):
            if i == len(s) or cur[i] == " ":
                l, r = st, i - 1
                first = True
                while l < r:
                    def sw(l=l, r=r):
                        return [cp.show(5), *A.swap(l, r), box(A, l, GRNc), box(A, r, GRNc)]

                    def move(l=l, r=r, start=(st == 0 and first)):
                        if start:
                            pl.jumpto(l)
                            pr.jumpto(r)
                            return [cp.show(3), FadeIn(pl.g), FadeIn(pr.g)]
                        return [cp.show(3), pl.to(l), pr.to(r)]
                    steps += [move, sw]
                    cur[l], cur[r] = cur[r], cur[l]
                    l += 1
                    r -= 1
                    first = False
                st = i + 1
        assert "".join(cur) == "teL su nrael"
        self.nar("Walk to each space, and reverse the piece before it with two pointers.", *steps)
        ans = bdg("teL su nrael", -3.35, -1.6, GRNc, 34)
        self.nar("We get teL su nrael.",
                 lambda: [cp.off(), FadeOut(pl.g), FadeOut(pr.g), *[box(A, i, GRNc) for i, c in enumerate(s) if c != " "], FadeIn(ans)])

    def sc90_recap(self):
        h = tx("Recap", 0, 3.1, 34, GLD)
        bars = VGroup(*[Rectangle(width=0.4, height=v * 0.3, stroke_width=0).set_fill(PUR, 0.8).move_to(P2(0.5 * i, v * 0.15)) for i, v in enumerate([2, 1, 1])])
        rows = [
            recap_row(MathTex(r"f(K)-f(K-1)", color=GLD), "Exactly K: difference of two at most counts", 1.9),
            recap_row(cells(list("bab"), 0, 0, 0.6, GREY_B, {1: GLD}), "Palindromes grow from centres", 0.6),
            recap_row(bars, "Beauty keeps running counts", -0.7),
            recap_row(mono("Let -> teL", 0, 0, 28, GRNc), "Words reverse in place with two pointers", -2.0),
        ]
        self.nar("To recap. Exactly K equals a difference of two at most counts. Palindromes grow from centres. Beauty keeps running counts. Words reverse in place with two pointers.",
                 lambda: FadeIn(h), lambda: FadeIn(rows[0]), lambda: FadeIn(rows[1]), lambda: FadeIn(rows[2]),
                 lambda: FadeIn(rows[3]))

    def sc99_end(self):
        self.end_card("DSA 6.1", "Linked lists")
