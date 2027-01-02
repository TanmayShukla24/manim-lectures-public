from dsa_up_l import *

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
CODE_EXACT = [
    "return atMost(s, k)",
    "     - atMost(s, k - 1);",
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


class D52(Talk):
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
        title = self.title_bar("Substrings with exactly K distinct")
        s = "pqpqs"
        A = AV(list(s), cx=-3.3, y=2.0, w=0.85, fs=34)
        kb = bdg("K = 2", -0.4, 2.0, GLD, 24)
        br = BraceBetweenPoints(P2(A.c[0][0] - 0.38, 2.45), P2(A.c[2][0] + 0.38, 2.45), UP, color=GRNc)
        bt = tx("pqp: 2 letters", A.c[1][0], 3.1, 22, GRNc)
        self.nar("We are given a string and a number K, and we count substrings with exactly K different letters.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(kb)])
        self.nar("For K equal to two, pqp counts, because it uses only p and q.",
                 lambda: [FadeIn(br), FadeIn(bt)])
        st = self.swapper(P2(3.5, 2.0), 30)
        ct = self.swapper(P2(3.5, 1.0), 30)
        self.nar("The simple way fixes a start, extends the end, and keeps a set of letters seen.",
                 lambda: [FadeOut(br), FadeOut(bt), *st("start at 0", REDc)()],
                 lambda: [*[box(A, i, REDc) for i in range(2)], *ct("{p, q}: count it", REDc)()],
                 lambda: [box(A, 2, REDc), *ct("pqp {p, q}: count it", REDc)()],
                 lambda: [box(A, 3, REDc), *ct("pqpq {p, q}: count it", REDc)()])
        self.nar("Then it moves to the next start and does the whole walk again.",
                 lambda: [plain(A, 0), *st("start at 1", REDc)(), *ct("qp {p, q}: count it", REDc)(), plain(A, 3)])
        bru = cost("time", r"O(n^2)", REDc, P2(0, -0.6), 44)
        big = tx("n = 100,000: about 5,000,000,000 substrings", 0, -1.5, 30, REDc)
        self.nar("That is order n squared, about five billion substrings for a hundred thousand letters.",
                 lambda: [*[plain(A, i) for i in range(4)], FadeIn(bru)], lambda: FadeIn(big))
        self.nar("A sliding window can avoid repeating that work, but exactly K is awkward for a window.",
                 self.ask("Why is exactly K awkward?"))
        aw = tx("several starts can work, and one pointer cannot count them", 0, -2.35, 26, GLD)
        self.nar("For one right end, the good starts lie between two borders, so one left pointer is not enough.",
                 self.hush(), lambda: FadeIn(aw))

    def sc01b_atmost(self):
        title = self.title_bar("The idea: count at most K")
        f = mt(r"\text{exact}(K)=\text{atMost}(K)-\text{atMost}(K-1)", 0, 2.3, 44, GLD, w=11)
        sets = VGroup(
            RoundedRectangle(corner_radius=0.3, width=8.0, height=2.0, color=BLUEc, stroke_width=4).move_to(P2(0, 0.2)),
            RoundedRectangle(corner_radius=0.3, width=4.4, height=1.1, color=GREY_B, stroke_width=4).move_to(P2(-1.3, 0.1)),
            tx("at most K", 2.6, 0.75, 28, BLUEc), tx("at most K-1", -1.3, 0.1, 28, GREY_B),
            tx("exactly K", 2.5, -0.1, 28, GRNc))
        self.nar("Substrings with at most K letters include every one with at most K minus one letters.",
                 [FadeIn(title), FadeIn(sets[:4])])
        self.nar("What is left after removing those has exactly K letters.",
                 lambda: FadeIn(sets[4]), lambda: FadeIn(f))
        A = AV(list("pqpqs"), cx=0, y=-1.6, w=0.8, fs=32, idx=False)
        br = BraceBetweenPoints(P2(A.c[1][0] - 0.35, -2.0), P2(A.c[3][0] + 0.35, -2.0), DOWN, color=GLD)
        t = tx("right end 3: every start from l = 0 to 3 works", 0, -2.9, 28, GLD)
        self.nar("At most is easy for a window, because shrinking a good window keeps it good.",
                 lambda: [FadeOut(sets), FadeIn(A.g)],
                 lambda: [box(A, i, GLD) for i in range(4)])
        self.nar("So if l is the smallest valid start for a right end, every later start is valid too.",
                 lambda: [FadeIn(br), FadeIn(t)])
        t2 = tx("count = r - l + 1", 0, -3.5, 30, GRNc)
        self.nar("That is r minus l plus one substrings ending at r.", lambda: FadeIn(t2))
        self.nar("Also, adding a letter never removes a letter, so l only moves forward.", still())

    def sc01c_run(self):
        title = self.title_bar("Dry run: atMost with K = 2")
        s = "pqpqs"
        A = AV(list(s), cx=-3.3, y=2.2, w=0.85, fs=34)
        cp = CP(CODE_ATM, 0.3, 2.9, fs=21, lh=0.39, w=6.5)
        win = Rectangle(width=0.85, height=0.9, color=GLD, stroke_width=6).move_to(A.c[0])
        cnt = self.swapper(P2(-3.3, 0.55), 30, 6.2)
        info = self.swapper(P2(-3.3, -0.35), 28, 6.4)
        rv = Var("res", 0, P2(-5.4, -1.3), GRNc, 36)
        lv = Var("length", 0, P2(-3.0, -1.3), GLD, 36)
        tr = at_most(s, 2)
        assert [t[2] for t in tr] == [1, 3, 6, 10, 12]

        def wrect(l, r):
            return Rectangle(width=(r - l + 1) * 0.85, height=0.9, color=GLD, stroke_width=6).move_to((A.c[l] + A.c[r]) / 2)

        def grow(l, r, text):
            return lambda: [cp.show(4), Transform(win, wrect(l, r)), *cnt(text, BLUEc)()]

        def add(l, r, res):
            return lambda: [cp.show(9), lv.set(r - l + 1), rv.set(res)]
        self.nar("We trace the function with two arrays of facts: letter counts and d, the number of different letters.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(cp.g), cp.show(1), FadeIn(rv.t), FadeIn(lv.t)],
                 cnt("p:0  q:0  s:0    d = 0", BLUEc))
        self.nar("The first letter is p, so d becomes one, and one substring ends here.",
                 lambda: [FadeIn(win), *grow(0, 0, "p:1  q:0  s:0    d = 1")()], add(0, 0, 1))
        self.nar("Then q arrives, d is two, still allowed, so we add two.",
                 grow(0, 1, "p:1  q:1  s:0    d = 2"), add(0, 1, 3))
        self.nar("The third letter p adds nothing new, and the window of three adds three.",
                 grow(0, 2, "p:2  q:1  s:0    d = 2"), add(0, 2, 6))
        self.nar("The fourth letter q is also known, so we add four and reach ten.",
                 grow(0, 3, "p:2  q:2  s:0    d = 2"), add(0, 3, 10))
        self.nar("Now s arrives, and d becomes three, which is more than K.",
                 lambda: [*grow(0, 4, "p:2  q:2  s:1    d = 3")(), *info("too many letters: shrink", REDc)()])
        self.nar("We drop the left p, but another p remains, so d stays three.",
                 lambda: [cp.show(6), Transform(win, wrect(1, 4)), *cnt("p:1  q:2  s:1    d = 3", BLUEc)()])
        self.nar("We drop q, and one q remains, so d is still three.",
                 lambda: [cp.show(7), Transform(win, wrect(2, 4)), *cnt("p:1  q:1  s:1    d = 3", BLUEc)()])
        self.nar("Dropping the next p removes the last p, so d falls to two.",
                 lambda: [cp.show(6), Transform(win, wrect(3, 4)), *cnt("p:0  q:1  s:1    d = 2", BLUEc)(), *info("l = 3: window qs is valid", GRNc)()])
        self.nar("The window qs has length two, so the total becomes twelve.", add(3, 4, 12))
        self.nar("The left pointer only moved forward, so the whole scan is linear.",
                 lambda: [cp.off(), *info("atMost(2) = 12", GRNc)()])

    def sc01d_subtract(self):
        title = self.title_bar("Subtracting the two counts")
        s = "pqpqs"
        A = AV(list(s), cx=-3.3, y=2.2, w=0.85, fs=34)
        cp = CP(CODE_ATM, 0.3, 2.9, fs=21, lh=0.39, w=6.5)
        cp2 = CP(CODE_EXACT, 0.3, -2.65, fs=22, lh=0.42, w=6.5)
        rv = Var("atMost(1)", 0, P2(-4.6, 0.6), GRNc, 36)
        info = self.swapper(P2(-3.3, -0.3), 28, 6.4)
        tr1 = at_most(s, 1)
        assert [t[2] for t in tr1] == [1, 2, 3, 4, 5]
        self.nar("For K minus one, which is one, every new letter here differs from the previous one.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(cp.g), FadeIn(rv.t)],
                 info("K = 1", GLD))

        def one(i):
            return lambda: [cp.show(9), *[(box(A, k, GLD) if k == i else plain(A, k)) for k in range(5)], rv.set(i + 1)]
        self.nar("So the window keeps length one, and each right end adds just one.", *[one(i) for i in range(5)])
        ans = mt(r"\text{exact}(2)=12-5=7", -3.3, -1.3, 44, GRNc, w=6.2)
        self.nar("Subtracting five from twelve gives seven substrings with exactly two letters.",
                 lambda: [cp.off(), FadeIn(cp2.g), cp2.show(0), FadeIn(ans)])
        lst = mono("pq qp pq qs pqp qpq pqpq", -3.3, -2.5, 26, GLD, w=6.2)
        self.nar("Listing them confirms seven: pq, qp, pq, qs, pqp, qpq and pqpq.",
                 lambda: FadeIn(lst))

    def sc01e_kedges(self):
        title = self.title_bar("Edge cases and cost")
        rows = [eg_row(2.0, '"aaaa", K=1', "10", "every substring has one letter"),
                eg_row(0.9, '"abc", K=1', "3", "only the single letters"),
                eg_row(-0.2, '"abc", K=4', "0", "not enough different letters"),
                eg_row(-1.3, "K = 1", "atMost(0) = 0", "the window empties each time")]
        self.nar("A string of four equal letters has ten substrings, and all of them count for K equal to one.",
                 [FadeIn(title), FadeIn(rows[0])])
        self.nar("For abc with K one, only the three single letters qualify.", lambda: FadeIn(rows[1]))
        self.nar("If K is larger than the number of letters present, both counts agree and the answer is zero.",
                 lambda: FadeIn(rows[2]))
        self.nar("When K is one, the call for zero letters gives zero, because the window becomes empty.",
                 lambda: FadeIn(rows[3]))
        c = costs(r"O(n)", r"O(1)", -2.35)
        self.nar("Two linear passes with twenty six counters give order n time and constant memory.", lambda: FadeIn(c))
        n_ = tx("use long long: the count can reach about n squared / 2", 0, -3.1, 26, GLD)
        self.nar("The answer can be near n squared over two, so we keep it in a long long.", lambda: FadeIn(n_))
        self.nar("We assume lowercase letters and K at least one.", still())

    def sc02_palindrome(self):
        title = self.title_bar("Longest palindromic substring")
        s = "babad"
        A = AV(list(s), cx=-3.3, y=2.0, w=0.95, fs=38)
        ex = mono("racecar  reads the same both ways", 3.4, 2.0, 24, GRNc, w=6.2)
        self.nar("A palindrome reads the same forwards and backwards.",
                 lambda: [FadeIn(title), FadeIn(ex)])
        self.nar("Given a string, we want its longest substring that is a palindrome.",
                 lambda: FadeIn(A.g))
        st = self.swapper(P2(-3.3, 0.4), 30)
        self.nar("The simple way takes every substring and compares its two ends moving inwards.",
                 lambda: [*[box(A, i, REDc) for i in range(4)], *st('"baba": check b and a, fail', REDc)()],
                 lambda: [box(A, 0, REDc, op=0.1), *[box(A, i, REDc) for i in range(1, 4)], *st('"aba": check a and a, then b', REDc)()])
        c = cost("time", r"O(n^2)\text{ substrings}\times O(n)=O(n^3)", REDc, P2(0, -0.8), 40)
        self.nar("There are order n squared substrings, each needing up to n comparisons, so order n cubed.",
                 lambda: [*[plain(A, i) for i in range(5)], FadeIn(c)])
        dp = tx("a table of all substrings: O(n^2) time, but O(n^2) memory too", 0, -1.8, 28, GREY_B)
        self.nar("A dynamic programming table reaches order n squared time, but also uses order n squared memory.",
                 lambda: FadeIn(dp))
        key = tx("grow palindromes outwards from their centres", 0, -2.5, 30, GLD)
        self.nar("We can keep the same time with constant memory by growing palindromes from their centres.",
                 lambda: FadeIn(key))

    def sc02b_centres(self):
        title = self.title_bar("Every palindrome has a centre")
        s = "babad"
        A = AV(list(s), cx=-3.3, y=2.0, w=0.95, fs=38)
        mark = Triangle(color=GLD).set_fill(GLD, 1).scale(0.14).rotate(PI).move_to(P2(A.c[1][0], 2.72))
        ct = tx("centre", A.c[1][0], 3.1, 22, GLD)
        self.nar("The palindrome bab is centred on its middle letter, the a.",
                 lambda: [FadeIn(title), FadeIn(A.g), *[box(A, i, GRNc) for i in range(3)], FadeIn(mark), FadeIn(ct)])
        ex = VGroup(mono("abba", 3.4, 2.0, 40, GRNc), tx("centre between the two b's", 3.4, 1.3, 26, GLD))
        self.nar("An even length palindrome like abba has its centre between two letters.", lambda: FadeIn(ex))
        cx = [A.c[0][0] + k * 0.475 for k in range(9)]
        dots = VGroup(*[Dot(P2(x, 0.8), radius=0.08, color=GLD if k % 2 == 0 else PUR) for k, x in enumerate(cx)])
        f = mt(r"n + (n-1) = 2n-1 = 9", -3.3, 0.25, 38, GLD)
        self.nar("So there are n centres on letters and n minus one between letters, two n minus one in all.",
                 lambda: [*[plain(A, i) for i in range(3)], FadeOut(mark), FadeOut(ct), FadeIn(dots[0::2])],
                 lambda: [FadeIn(dots[1::2]), FadeIn(f)])
        why = VGroup(tx("grow while s[l] == s[r]", 0, -0.9, 30, GRNc),
                     tx("first mismatch: no longer palindrome has this centre", 0, -1.7, 28, REDc))
        self.nar("From a centre we move two pointers outwards while the two letters match.", lambda: FadeIn(why[0]))
        self.nar("At the first mismatch we stop, since any longer palindrome would contain that mismatched pair.",
                 lambda: FadeIn(why[1]))
        self.nar("Can a palindrome be missed?",
                 self.ask("Could one hide from every centre?", "doubtful"))
        self.nar("No, each palindrome has exactly one centre, and growing from it passes through that palindrome.",
                 self.hush())

    def sc02c_run(self):
        title = self.title_bar("Dry run: babad")
        s = "babad"
        A = AV(list(s), cx=-3.3, y=2.2, w=0.95, fs=38)
        cp = CP(CODE_CEN, 0.3, 2.7, fs=21, lh=0.4, w=6.5)
        cx = [A.c[0][0] + k * 0.475 for k in range(9)]
        mk = Triangle(color=GLD).set_fill(GLD, 1).scale(0.14).move_to(P2(cx[0], 0.9))
        pos = self.swapper(P2(-3.3, 0.1), 28, 6.4)
        best = Var("best", '""', P2(-4.4, -0.9), GRNc, 36)
        note_ = self.swapper(P2(-3.3, -1.9), 28, 6.4)
        tr = centres(s)
        assert tr[-1][3:] == (3, 0)

        def step(k):
            c, l, r, b, st = tr[k]

            def f_():
                line = 3 if l is not None else 2
                o = [cp.show(line), mk.animate.move_to(P2(cx[c], 0.9)), best.set(f'"{s[st:st + b]}"')]
                for i in range(5):
                    o.append(box(A, i, GLD) if l is not None and l <= i <= r else plain(A, i))
                o += pos(f"centre {c}: " + ("no match" if l is None else f"l = {l}, r = {r}"), GLD)()
                return o
            return f_
        self.nar("We start at centre zero, the first b, and the best becomes b.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(cp.g), FadeIn(mk), FadeIn(best.t), cp.show(2)], step(0))
        self.nar("Centre one lies between b and a, which differ, so nothing grows.", step(1))
        self.nar("Centre two is the a, a single letter that always matches.", step(2))
        self.nar("Moving outwards, b and b match, so the best becomes bab.",
                 step(3), lambda: [cp.show(5), *note_("r - l + 1 = 3 > 1: new best", GRNc)()])
        self.nar("The next move would leave the string, so this centre is finished.",
                 lambda: [cp.show(8), *note_("l = -1: stop", REDc)()])
        self.nar("Centre three has different neighbours again.", step(4), note_(" "))
        self.nar("Centre four is the b, and growing gives aba, which also has length three.",
                 step(5), step(6))
        self.nar("It is not longer than bab, so the best is not replaced.",
                 note_("3 > 3 is false: keep bab", GREY_B))
        self.nar("After that, a mismatch between b and d stops the growth.",
                 lambda: [cp.show(3), *note_("s[0] = b, s[4] = d: differ", REDc)()])
        self.nar("The remaining centres only find single letters.",
                 note_(" "), step(7), step(8), step(9), step(10))
        self.nar("The longest palindrome is bab, and aba would be an equally good answer.",
                 lambda: [cp.show(11), *pos("answer: bab", GRNc)(), *[box(A, i, GRNc) if i < 3 else plain(A, i) for i in range(5)], FadeOut(mk)])

    def sc02d_paledges(self):
        title = self.title_bar("Edge cases and cost")
        rows = [eg_row(2.0, '""', '""', "no centres at all"),
                eg_row(0.9, '"a"', '"a"', "one letter is a palindrome"),
                eg_row(-0.2, '"abcd"', '"a"', "no pair matches: first letter"),
                eg_row(-1.3, '"aaaa"', '"aaaa"', "the slowest kind of input")]
        self.nar("An empty string has no centres, so the result is empty.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("A single letter is already a palindrome.", lambda: FadeIn(rows[1]))
        self.nar("If no neighbours match, we keep the first letter found.", lambda: FadeIn(rows[2]))
        self.nar("All equal letters make every centre grow as far as it can.", lambda: FadeIn(rows[3]))
        c = costs(r"O(n^2)", r"O(1)", -2.5)
        self.nar("There are about two n centres, each growing at most about n over two steps.", lambda: FadeIn(c))
        self.nar("So the time is order n squared, and apart from the returned string the memory is constant.", still())

    def sc03_beauty(self):
        title = self.title_bar("Sum of beauty of all substrings")
        ex = VGroup(cells(list("aab"), -3.3, 1.9, 0.85, GREY_B, None, 34), mt(r"a:2,\quad b:1", -3.3, 0.8, 38),
                    mt(r"\text{beauty}=2-1=1", -3.3, -0.1, 40, GRNc))
        self.nar("The beauty of a string is its highest letter count minus its lowest count among letters present.",
                 lambda: [FadeIn(title), FadeIn(ex[0])], lambda: [FadeIn(ex[1]), FadeIn(ex[2])])
        ex2 = VGroup(mono('"abc"  beauty 0', 3.5, 1.9, 30), mono('"aaaa" beauty 0', 3.5, 1.1, 30))
        self.nar("Equal counts, or a single letter, give zero.", lambda: FadeIn(ex2))
        sm = mt(r"\text{total}=\sum \text{beauty over all substrings}", 0, -1.0, 36, GLD, w=9)
        self.nar("We must add up this value over every substring.", lambda: FadeIn(sm))
        bru = tx("simple way: build and count every substring from scratch", 0, -1.8, 28, REDc)
        bc = cost("time", r"O(n^2)\text{ substrings}\times O(n)=O(n^3)", REDc, P2(0, -2.5), 38)
        self.nar("The simple way counts the letters of each substring from scratch, which is order n cubed.",
                 lambda: FadeIn(bru), lambda: FadeIn(bc))
        self.nar("But the next substring differs from the last one by a single letter.",
                 self.ask("Must we count again?"))
        self.nar("No, we keep the counts and add one for the new letter.", self.hush())

    def sc03b_beautyrun(self):
        title = self.title_bar("Beauty: dry run on aabcb")
        s = "aabcb"
        rows = beauty(s)
        assert rows[-1][-1][3] == 5
        A = AV(list(s), cx=-3.3, y=2.1, w=0.85, fs=34)
        self.nar("Trace the code on aabcb, starting every substring at a fixed left position.", lambda: [FadeIn(title), FadeIn(A.g)])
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
        self.nar("Fix the start at the first letter, and keep twenty six counts that begin at zero.",
                 lambda: [FadeIn(cp.g), FadeIn(K), FadeIn(VGroup(*C)), FadeIn(kl), FadeIn(bv.t), FadeIn(tv.t), cp.show(2)])
        self.nar("One a, then two a's, have only one kind of letter, so both score zero.",
                 step(0, *rows[0][0]), step(0, *rows[0][1]))
        self.nar("Adding b gives counts two and one, so this substring scores one.", step(0, *rows[0][2]))
        self.nar("The next two extensions also score one each, so the total is now three.",
                 step(0, *rows[0][3]), step(0, *rows[0][4]))
        self.nar("For the second start we clear the counts and extend again.",
                 *[step(1, *t) for t in rows[1][:3]])
        self.nar("Only abcb scores, with two b's against one a, so the total becomes four.",
                 step(1, *rows[1][3]))
        self.nar("From the third start, bcb scores one, and the total reaches five.",
                 *[step(2, *t) for t in rows[2]])
        ans = bdg("total beauty = 5", -3.3, -2.6, GRNc, 34)
        self.nar("The last two starts only give substrings with equal counts, so they add nothing.",
                 *[step(3, *t) for t in rows[3]], step(4, *rows[4][0]),
                 lambda: [cp.off(), FadeIn(ans)])

    def sc03c_beautyedges(self):
        title = self.title_bar("Edge cases and cost")
        rows = [eg_row(2.0, '"a"', "0", "one substring, one letter"),
                eg_row(0.9, '"abc"', "0", "all counts are always equal"),
                eg_row(-0.2, '"aaaa"', "0", "one kind of letter: max equals min"),
                eg_row(-1.3, '"aab"', "1", "only the whole string scores")]
        self.nar("A single letter, or a string with all different letters, totals zero.",
                 [FadeIn(title), FadeIn(rows[0])], lambda: FadeIn(rows[1]))
        self.nar("One repeated letter also totals zero.", lambda: FadeIn(rows[2]))
        self.nar("In aab only the full string has unequal counts.", lambda: FadeIn(rows[3]))
        skip = tx("the minimum must skip letters with count zero", 0, -2.1, 28, GLD)
        self.nar("The test for a positive count matters, or the minimum would always be zero.", lambda: FadeIn(skip))
        c = costs(r"O(26\,n^2)", r"O(1)", -3.0)
        self.nar("Each of the order n squared substrings scans twenty six counts, with constant memory.", lambda: FadeIn(c))

    def sc04_revwords(self):
        title = self.title_bar("Reverse every word")
        ex = mono('"Let us learn"  ->  "teL su nrael"', 0, 2.2, 36, GRNc)
        self.nar("We reverse the letters inside each word but keep the words in their order.",
                 lambda: [FadeIn(title), FadeIn(ex)])
        naive = VGroup(tx("simple way: collect each word, reverse a copy, glue it to a new string", 0, 0.9, 28, REDc),
                       cost("time", r"O(n)", GREY_B, P2(-2.6, 0.1), 40), cost("extra memory", r"O(n)", REDc, P2(2.6, 0.1), 40))
        self.nar("The simple way copies each word out, reverses it and appends it to a new string.",
                 lambda: FadeIn(naive[0]))
        self.nar("It is linear in time, but it needs a second string as large as the first.",
                 lambda: FadeIn(naive[1]), lambda: FadeIn(naive[2]))
        A = AV(list("Let"), cx=0, y=-1.5, w=0.9, fs=36, idx=False)
        key = tx("swap the two ends, then move both inwards", 0, -2.6, 30, GLD)
        self.nar("We can do it in place, by swapping the two ends of a word and moving inwards.",
                 lambda: FadeIn(A.g), lambda: [*A.swap(0, 2), FadeIn(key)])
        self.nar("A word ends at a space or at the end of the string.", still())

    def sc04b_revrun(self):
        title = self.title_bar("Reverse words: dry run")
        s = "Let us learn"
        A = AV([c if c != " " else "_" for c in s], cx=-3.35, y=1.7, w=0.5, fs=30, idx=False)
        for i, c in enumerate(s):
            if c == " ":
                A.t[i].set_opacity(0)
                A.r[i].set_fill(GREY_D, 0.9)
        lab = tx("grey cells are spaces", -3.35, 2.6, 22, GREY_C)
        words = [(0, 2), (4, 5), (7, 11)]
        unders = VGroup(*[Line(P2(A.c[a][0] - 0.2, 1.3), P2(A.c[b][0] + 0.2, 1.3), color=PUR, stroke_width=6) for a, b in words])
        self.nar("Trace the code on three words.",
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
        self.nar("The variable st marks where the current word starts, and i scans for its end.", steps[0])
        self.nar("At the first space, l is on L and r is on t, and one swap gives teL.", *steps[1:3])
        self.nar("The next word is us, and swapping its two letters gives su.", *steps[3:5])
        self.nar("For learn, which ends at the end of the string, we first swap l and n.", *steps[5:7])
        self.nar("Then we swap e and r, and the pointers meet at a, which stays.", *steps[7:])
        ans = bdg("teL su nrael", -3.35, -1.6, GRNc, 34)
        self.nar("We get teL su nrael.",
                 lambda: [cp.off(), FadeOut(pl.g), FadeOut(pr.g), *[box(A, i, GRNc) for i, c in enumerate(s) if c != " "], FadeIn(ans)])

    def sc04c_revedges(self):
        title = self.title_bar("Edge cases and cost")
        rows = [eg_row(2.0, '""', '""', "the loop runs once and does nothing"),
                eg_row(0.9, '"a b"', '"a b"', "one letter words stay the same"),
                eg_row(-0.2, '"  ab  "', '"  ba  "', "extra spaces are empty words"),
                eg_row(-1.3, '"abc"', '"cba"', "no space: the end closes the word")]
        self.nar("An empty string is handled without any swap.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("One letter words do not change.", lambda: FadeIn(rows[1]))
        self.nar("Several spaces in a row just give empty words, and the spaces stay put.", lambda: FadeIn(rows[2]))
        self.nar("The condition that i equals n closes the last word.", lambda: FadeIn(rows[3]))
        c = costs(r"O(n)", r"O(1)", -2.5)
        self.nar("Each character is scanned once and swapped at most once, with constant extra memory.", lambda: FadeIn(c))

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
