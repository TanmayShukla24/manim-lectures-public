from dsa_up_l import *

CODE_FREQ = [
    "int cnt[256] = {0};",
    "for (char c : s) cnt[c]++;",
    "vector<pair<int,char>> v;",
    "for (int i = 0; i < 256; i++)",
    "  if (cnt[i])",
    "    v.push_back({cnt[i], (char)i});",
    "sort(v.rbegin(), v.rend());",
    "string res;",
    "for (auto &p : v)",
    "  res += string(p.first, p.second);",
]
CODE_DEPTH = [
    "int d = 0, best = 0;",
    "for (char c : s) {",
    "  if (c == '(') {",
    "    d++;",
    "    best = max(best, d);",
    "  }",
    "  else if (c == ')') d--;",
    "}",
]
CODE_ROM = [
    "map<char,int> m = {{'I',1},{'V',5},",
    "  {'X',10},{'L',50},{'C',100},",
    "  {'D',500},{'M',1000}};",
    "int res = 0;",
    "for (int i = 0; i < s.size(); i++) {",
    "  if (i + 1 < s.size() &&",
    "      m[s[i]] < m[s[i+1]])",
    "    res -= m[s[i]];",
    "  else res += m[s[i]];",
    "}",
]
CODE_TOR = [
    "vector<int> v = {1000,900,500,400,",
    "  100,90,50,40,10,9,5,4,1};",
    'vector<string> r = {"M","CM","D",',
    '  "CD","C","XC","L","XL","X",',
    '  "IX","V","IV","I"};',
    "string res;",
    "for (int i = 0; i < 13; i++)",
    "  while (n >= v[i]) {",
    "    res += r[i];",
    "    n -= v[i];",
    "  }",
]
CODE_ATOI = [
    "int i = 0, n = s.size(), sign = 1;",
    "long long x = 0;",
    "while (i < n && s[i] == ' ') i++;",
    "if (i<n && (s[i]=='+'||s[i]=='-')) {",
    "  if (s[i] == '-') sign = -1;",
    "  i++;",
    "}",
    "while (i<n && s[i]>='0'&&s[i]<='9') {",
    "  x = x * 10 + (s[i] - '0');",
    "  if (sign * x > INT_MAX)",
    "    return INT_MAX;",
    "  if (sign * x < INT_MIN)",
    "    return INT_MIN;",
    "  i++;",
    "}",
    "return sign * x;",
]

VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


class D51(Talk):
    def sc00_title(self):
        self.title_card("DSA 5.1", "Strings: medium problems I")

    def sc00b_recap(self):
        h = tx("Where we are", 0, 3.0, 32, GLD)
        cnt = VGroup(cells(list("abcd"), -3.4, 1.6, 0.7), cells([2, 0, 1, 3], -3.4, 0.9, 0.7, PUR),
                     tx("count arrays", -3.4, 0.2, 22, GREY_B))
        br = VGroup(mono("( ( ) )", 3.4, 1.7, 36), mono("1 2 1 0", 3.4, 1.0, 32, GLD), tx("depth", 3.4, 0.35, 22, GREY_B))
        rot = VGroup(cells(list("abcabc"), 0, -0.5, 0.6, GREY_B, {1: GRNc, 2: GRNc, 3: GRNc}), tx("doubled string", 0, -1.1, 22, GREY_B))
        self.nar("Last time characters became indices into small count arrays.", lambda: [FadeIn(h), FadeIn(cnt)])
        self.nar("Depth tracked brackets, and doubled strings caught rotations.",
                 lambda: FadeIn(br), lambda: FadeIn(rot))
        chips = VGroup(*[badge(s, PUR, 24) for s in ["sort by frequency", "nesting depth", "Roman numerals", "atoi"]]).arrange(RIGHT, buff=0.35).move_to(P2(0, -2.5))
        self.nar("Today we take medium problems on counting and careful state.",
                 lambda: cont(LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.3), 3))

    def sc01_freq(self):
        title = self.title_bar("Sort characters by frequency")
        A = AV(list("tree"), cx=-3.3, y=2.1, w=0.9, fs=36, idx=False)
        want = tx("most frequent first, equal letters together", -3.3, 1.2, 24, GREY_B, w=6.4)
        ex = VGroup(mono("tree  ->  eetr", -3.3, 0.4, 34, GRNc), mono("aaabcc  ->  aaaccb", -3.3, -0.4, 30, GRNc))
        self.nar("We are given a string, and we must rebuild it with the most frequent letters first.",
                 lambda: [FadeIn(title), FadeIn(A.g)], lambda: FadeIn(want))
        self.nar("For tree, the two e's come first, then t and r.",
                 lambda: FadeIn(ex[0]))
        self.nar("All copies of one letter must stay together.", lambda: FadeIn(ex[1]))
        naive = VGroup(tx("simple way", 3.5, 2.5, 30, REDc),
                       mono("for each position:", 3.5, 1.7, 26),
                       mono("  count its letter by scanning", 3.5, 1.2, 26),
                       mono("  the whole string again", 3.5, 0.7, 26))
        nc = cost("time", r"O(n^2)", REDc, P2(3.5, -0.3), 40)
        self.nar("The simple way counts every letter by scanning the whole string again for each position.",
                 lambda: FadeIn(naive), *[lambda i=i: box(A, i, REDc) for i in range(4)])
        big = tx("n = 100,000 gives 10,000,000,000 letter checks", 0, -1.6, 28, REDc)
        self.nar("For a hundred thousand letters that is ten billion checks, far too slow.",
                 lambda: FadeIn(nc), lambda: FadeIn(big))
        key = tx("one pass can count everything: one counter per character code", 0, -2.3, 28, GLD)
        self.nar("The key idea is that a single pass can count all letters, using one counter for each character code.",
                 lambda: [*[plain(A, i) for i in range(4)], FadeIn(key)])
        self.nar("After that we only sort the few different letters, not the whole string.", still())

    def sc01b_freqrun(self):
        title = self.title_bar("Count, sort, rebuild")
        A = AV(list("tree"), cx=-3.3, y=2.3, w=0.9, fs=36, idx=False)
        cp = CP(CODE_FREQ, 0.4, 2.4, fs=22, lh=0.44, w=6.4)
        cl = tx("cnt", -6.0, 0.9, 26, GREY_B)
        K = cells(list("ert"), -3.3, 1.1, 0.9, PUR, None, 32)
        C = [cell(0, -3.3 + 0.9 * (k - 1), 0.2, 0.9, GREY_B, None, 32) for k in range(3)]
        pos = {"e": 0, "r": 1, "t": 2}
        seen = {"e": 0, "r": 0, "t": 0}
        self.nar("The table has one slot per character code; only the three letters used here are drawn.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(cp.g), cp.show(0), FadeIn(cl), FadeIn(K), FadeIn(VGroup(*C))])

        def count(i):
            c = "tree"[i]
            seen[c] += 1
            k, v = pos[c], seen[c]

            def f():
                return [cp.show(1), *[(box(A, q, GLD) if q == i else plain(A, q)) for q in range(4)],
                        Transform(C[k][1], Text(str(v), font_size=32, color=WHITE).move_to(C[k][0]))]
            return f
        self.nar("We read t and add one to its slot.", count(0))
        self.nar("Then r, then e.", count(1), count(2))
        self.nar("The second e raises the count of e to two.", count(3))
        vl = tx("v", -6.0, -1.1, 26, GREY_B)
        xs = [-4.8, -3.3, -1.8]

        def pair(s, x):
            r = RoundedRectangle(corner_radius=0.1, width=1.25, height=0.7, color=PUR).set_fill(PUR, 0.25)
            return VGroup(r, mono(s, 0, 0, 30)).move_to(P2(x, -1.1))
        P = {"e": pair("2 e", xs[0]), "r": pair("1 r", xs[1]), "t": pair("1 t", xs[2])}
        self.nar("Next we collect a pair of count and letter for every slot that is not zero.",
                 lambda: [plain(A, 3), cp.show(4), FadeIn(vl), FadeIn(P["e"])],
                 lambda: [cp.show(5), FadeIn(P["r"])], lambda: FadeIn(P["t"]))
        self.nar("Sorting from the largest pair gives e with two, then t, then r.",
                 lambda: [cp.show(6), P["t"].animate.move_to(P2(xs[1], -1.1)), P["r"].animate.move_to(P2(xs[2], -1.1))])
        self.nar("The two letters with one copy are ordered by the letter itself, larger first, which is allowed.",
                 still())
        rl = tx("res", -6.0, -2.4, 26, GRNc)
        R = AV([""] * 4, cx=-3.3, y=-2.4, w=0.9, fs=36, idx=False)

        def fill(k, c):
            def f():
                new = Text(c, font_size=36, color=WHITE).move_to(R.c[k])
                R.t[k] = new
                return [cp.show(9), TransformFromCopy(P[c][1], new), box(R, k, GRNc)]
            return f
        self.nar("Finally we append each letter as many times as its count.",
                 lambda: [cp.show(7), FadeIn(rl), FadeIn(VGroup(*R.r))],
                 fill(0, "e"), fill(1, "e"), fill(2, "t"), fill(3, "r"))
        self.nar("The result is eetr.", lambda: cp.off())

    def sc01c_freqedges(self):
        title = self.title_bar("Edge cases and cost")
        rows = [eg_row(2.2, '""', '""', "nothing to count, nothing to build"),
                eg_row(1.1, '"zzz"', '"zzz"', "one letter only"),
                eg_row(0.0, '"Aabb"', '"bbaA"', "capital A and small a are different letters"),
                eg_row(-1.1, '"cab"', '"cba"', "all counts equal: any order is correct")]
        self.nar("An empty string simply gives an empty string.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("A single repeated letter comes back unchanged.", lambda: FadeIn(rows[1]))
        self.nar("Capital and small letters are counted separately.", lambda: FadeIn(rows[2]))
        self.nar("With equal counts, any order of the groups is a correct answer.", lambda: FadeIn(rows[3]))
        c = costs(r"O(n + k\log k)", r"O(n + k)", -2.3)
        note_ = tx("k = number of different characters, at most 256 here", 0, -3.1, 24, GREY_B)
        self.nar("Counting and rebuilding take n steps, and sorting k different letters takes k log k.",
                 lambda: FadeIn(c), lambda: FadeIn(note_))
        self.nar("Since k is at most a few hundred, the whole method is effectively linear.", still())

    def sc02_depth(self):
        title = self.title_bar("Maximum nesting depth")
        s = "(()(()))"
        A = AV(list(s), cx=-3.3, y=2.0, w=0.75, fs=34, idx=False)
        defn = tx("depth of a position = brackets still open there", -3.3, 2.9, 24, GREY_B, w=6.4)
        ex = VGroup(mono("()()", 3.5, 2.2, 38), tx("depth 1", 5.5, 2.2, 28, GRNc),
                    mono("((()))", 3.5, 1.4, 38), tx("depth 3", 5.5, 1.4, 28, GRNc))
        self.nar("The nesting depth of a string is the largest number of brackets that are open at once.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(defn)])
        self.nar("Two pairs side by side have depth one, while three pairs inside each other have depth three.",
                 lambda: FadeIn(ex[:2]), lambda: FadeIn(ex[2:]))
        naive = VGroup(tx("simple way: for every position, recount from the start", 0, 0.4, 28, REDc),
                       mt(r"\text{open} - \text{closed in } s[0..i]", 0, -0.4, 38))
        self.nar("The simple way takes every position and counts the open and closed brackets before it again.",
                 lambda: FadeIn(naive),
                 *[lambda i=i: [box(A, q, REDc) for q in range(i + 1)] for i in (1, 3, 5)])
        nc = cost("time", r"1 + 2 + \dots + n = O(n^2)", REDc, P2(0, -1.5), 40)
        self.nar("That repeats almost the same work each time, which adds up to order n squared.",
                 lambda: FadeIn(nc))
        idea = tx("keep the running count: '(' adds 1, ')' removes 1", 0, -2.4, 30, GLD)
        self.nar("But the count for one position is the previous count, plus or minus one.",
                 lambda: [*[plain(A, q) for q in range(6)], FadeIn(idea)])
        self.nar("So one counter that we update while reading is enough, and we remember its largest value.", still())
        self.nar("Why only after an opening bracket?",
                 self.ask("When can a new maximum appear?"))
        self.nar("The count only rises on an opening bracket, so that is the only moment a new maximum can appear.",
                 self.hush())

    def sc02b_depthrun(self):
        title = self.title_bar("Depth: dry run")
        s = "(1+(2*3)+((8)/4))+1"
        A = AV(list(s), cx=0, y=1.15, w=0.5, fs=28, idx=False)
        dep, deps = 0, []
        for c in s:
            dep += (c == "(") - (c == ")")
            deps.append(dep)
        assert max(deps) == 3

        def bar(i):
            h = 0.36 * deps[i]
            if not deps[i]:
                return Line(P2(A.c[i][0] - 0.2, 1.47), P2(A.c[i][0] + 0.2, 1.47), color=GREY_D, stroke_width=3)
            return Rectangle(width=0.4, height=h, stroke_width=0).set_fill(GRNc if deps[i] == 3 else BLUEc, 0.8).move_to(P2(A.c[i][0], 1.46 + h / 2))
        self.nar("Now trace the code on a longer expression, where digits and signs are ignored.",
                 lambda: [FadeIn(title), FadeIn(A.g)],
                 lambda: [box(A, i, GLD) for i in (0, 9, 10)])
        cp = CP(CODE_DEPTH, -5.9, 0.25, fs=22, lh=0.42, w=6.0)
        d = Var("d", 0, P2(2.0, -0.6), GLD, 40)
        best = Var("best", 0, P2(2.0, -1.7), GRNc, 40)
        prev = [None]

        def scan(i, j):
            def f():
                o = []
                if prev[0] is not None:
                    o += [plain(A, k) for k in range(*prev[0]) if not i <= k < j]
                prev[0] = (i, j)
                c = s[j - 1]
                line = 4 if "(" in s[i:j] else (6 if ")" in s[i:j] else 1)
                o += [cp.show(line), d.set(deps[j - 1]), best.set(max(deps[:j]))]
                for k in range(i, j):
                    o += [box(A, k, GLD), FadeIn(bar(k))]
                return o
            return f
        self.nar("One counter goes up on an opening bracket and down on a closing one.",
                 lambda: [*[plain(A, i) for i in (0, 9, 10)], FadeIn(cp.g), FadeIn(d.t), FadeIn(best.t)])
        self.nar("The first bracket raises d to one, and best becomes one.", scan(0, 1))
        self.nar("The digit and the plus sign change nothing.", scan(1, 2), scan(2, 3))
        self.nar("The second bracket raises d to two, which is a new best.", scan(3, 4))
        self.nar("More digits pass, and the closing bracket brings d back to one.",
                 scan(4, 5), scan(5, 6), scan(6, 7), scan(7, 8))
        self.nar("Now two opening brackets in a row raise d to three.", scan(8, 9), scan(9, 10), scan(10, 11))
        ans = bdg("maximum depth = 3", 3.2, -2.8, GRNc, 28)
        self.nar("The closing brackets bring d down to zero, but best stays three.",
                 scan(11, 14), scan(14, 17), scan(17, 19),
                 lambda: [cp.off(), FadeIn(ans), *[plain(A, k) for k in range(17, 19)]])

    def sc02c_depthedges(self):
        title = self.title_bar("Edge cases and cost")
        rows = [eg_row(2.0, '""', "0", "no characters at all"),
                eg_row(0.9, '"1+2"', "0", "no brackets"),
                eg_row(-0.2, '"()()()"', "1", "side by side, never inside"),
                eg_row(-1.3, '"((x))"', "2", "other characters change nothing")]
        self.nar("An empty string, or one without brackets, has depth zero.",
                 [FadeIn(title), FadeIn(rows[0])], lambda: FadeIn(rows[1]))
        self.nar("Pairs side by side never go above one.", lambda: FadeIn(rows[2]))
        self.nar("Letters, digits and signs are skipped.", lambda: FadeIn(rows[3]))
        c = costs(r"O(n)", r"O(1)", -2.5)
        self.nar("One pass takes order n time and needs only two integers.", lambda: FadeIn(c))
        self.nar("We assume the brackets are balanced, as the problem promises.", still())

    def sc03_roman(self):
        title = self.title_bar("Roman to integer")
        tab = VGroup(*[VGroup(cell(k, x, 2.0, 0.95, PUR, None, 34), cell(v, x, 1.05, 0.95, GREY_B, None, 24))
                       for (k, v), x in zip(VAL.items(), [-2.85 + 0.95 * i for i in range(7)])])
        ex = VGroup(mono("VI = 5 + 1 = 6", -3.2, -0.2, 32, GRNc), mono("IV = 5 - 1 = 4", 3.2, -0.2, 32, REDc))
        self.nar("We are given a Roman numeral and must return its value as an ordinary integer.",
                 lambda: [FadeIn(title), FadeIn(tab)])
        self.nar("Letters usually add, so V then I means six.", lambda: FadeIn(ex[0]))
        self.nar("But I before V means four, because the smaller letter is taken away.", lambda: FadeIn(ex[1]))
        six = VGroup(*[badge(p, PUR, 28) for p in ["IV 4", "IX 9", "XL 40", "XC 90", "CD 400", "CM 900"]]).arrange(RIGHT, buff=0.3).move_to(P2(0, -1.3))
        self.nar("One simple way is to test for six special pairs one by one, then handle single letters.",
                 lambda: FadeIn(six))
        bad = tx("same speed, but six special cases that are easy to get wrong", 0, -1.95, 28, REDc)
        self.nar("It runs in linear time too, but it is long, and it is easy to forget one of the cases.",
                 lambda: FadeIn(bad))
        idea = tx("one rule: smaller than the next letter means subtract", 0, -2.45, 30, GLD)
        self.nar("All six pairs share one feature, which is a smaller letter standing before a larger one.",
                 lambda: FadeIn(idea))
        self.nar("So one rule covers them: subtract a letter that is smaller than the next one, otherwise add it.", still())
        self.nar("Why is subtracting the small letter the same as taking the pair?",
                 self.ask("Is that the same as 5 - 1?"))
        self.nar("Yes, because minus one now and plus five on the next step gives four in total.",
                 self.hush(), lambda: [ex[1].animate.scale(1.15)])

    def sc03b_romanrun(self):
        title = self.title_bar("Roman to integer: dry run")
        s = "MCMXCIV"
        A = AV(list(s), cx=-3.3, y=1.9, w=0.85, fs=34, idx=False)
        tab = VGroup(*[VGroup(cell(k, x, 0.0, 0.8, PUR, None, 30), cell(v, x, -0.8, 0.8, GREY_B, None, 22))
                       for (k, v), x in zip(VAL.items(), [-5.7 + 0.8 * i for i in range(7)])])
        vals = [tx(str(VAL[c]), A.c[i][0], 1.15, 24, GLD) for i, c in enumerate(s)]
        self.nar("Now trace the code on M C M X C I V.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(tab)],
                 lambda: cont(LaggedStart(*[FadeIn(v) for v in vals], lag_ratio=0.3), 2))
        cp = CP(CODE_ROM, 0.4, 2.2, fs=22, lh=0.44, w=6.2)
        tot = Var("res", 0, P2(-4.0, -2.0), GRNc, 40)
        msg = [mt(m, -3.3, -2.8, 36, c) for m, c in [(r"\text{add }1000", GRNc), (r"100<1000:\ \text{subtract}", REDc), (r"\text{add }1000", GRNc),
               (r"10<100:\ \text{subtract}", REDc), (r"\text{add }100", GRNc), (r"1<5:\ \text{subtract}", REDc), (r"\text{add }5", GRNc)]]
        totals = []
        r = 0
        for i, c in enumerate(s):
            r += -VAL[c] if i + 1 < len(s) and VAL[c] < VAL[s[i + 1]] else VAL[c]
            totals.append(r)
        assert totals == [1000, 900, 1900, 1890, 1990, 1989, 1994]

        def step(i):
            sub = i + 1 < len(s) and VAL[s[i]] < VAL[s[i + 1]]

            def f():
                o = [cp.show(7 if sub else 8), box(A, i, REDc if sub else GRNc), tot.set(totals[i]), FadeIn(msg[i])]
                if i:
                    o.append(FadeOut(msg[i - 1]))
                return o
            return f
        self.nar("The first letter, M, is not smaller than the next one, C, so we add a thousand.", lambda: [FadeOut(tab), FadeIn(cp.g), FadeIn(tot.t)], step(0))
        self.nar("Then C is smaller than M, so we subtract a hundred and reach nine hundred.", step(1))
        self.nar("M is added, which gives nineteen hundred.", step(2))
        self.nar("X is smaller than C, so we subtract ten.", step(3))
        self.nar("C is not smaller than I, so we add a hundred.", step(4))
        self.nar("I is smaller than V, so we subtract one.", step(5))
        self.nar("The last letter, V, has no neighbour, so we add five.", step(6))
        ans = bdg("MCMXCIV = 1994", -3.3, -0.2, GRNc, 34)
        self.nar("This reads as nineteen hundred and ninety four.", lambda: [cp.off(), FadeOut(msg[6]), FadeIn(ans)])

    def sc03c_romanedges(self):
        title = self.title_bar("Edge cases and cost")
        rows = [eg_row(2.0, "III", "3", "equal letters are all added"),
                eg_row(0.9, "X", "10", "one letter: there is no next letter"),
                eg_row(-0.2, "XL", "40", "a single pair"),
                eg_row(-1.3, "MMMCMXCIX", "3999", "the largest usual numeral")]
        self.nar("Equal letters are not smaller than their neighbours, so they all add.",
                 [FadeIn(title), FadeIn(rows[0])])
        self.nar("The test for a next letter stops us reading past the end of the string.", lambda: FadeIn(rows[1]))
        self.nar("A single pair works the same way.", lambda: FadeIn(rows[2]))
        self.nar("The longest inputs need nothing special.", lambda: FadeIn(rows[3]))
        c = costs(r"O(n)", r"O(1)", -2.5)
        self.nar("The loop visits each letter once, and the table of seven values is constant memory.", lambda: FadeIn(c))
        self.nar("We assume the input is a valid Roman numeral.", still())

    def sc04_toroman(self):
        title = self.title_bar("Integer to Roman")
        ex = mono("1994  ->  MCMXCIV", 0, 2.3, 40, GRNc)
        self.nar("The reverse problem gives a number from one to three thousand nine hundred and ninety nine.",
                 lambda: FadeIn(title))
        self.nar("We must write it as a Roman numeral, so nineteen ninety four becomes M C M X C I V.",
                 lambda: FadeIn(ex))
        naive = VGroup(tx("simple idea: use only the seven letters, largest first", 0, 1.1, 28, REDc),
                       mono("4  ->  IIII", 0, 0.3, 36, REDc),
                       mono("900  ->  DCCCC", 0, -0.5, 36, REDc))
        self.nar("A first idea is to subtract the seven letter values, always taking the largest that fits.",
                 lambda: FadeIn(naive[0]))
        self.nar("That writes four as I I I I and nine hundred as D C C C C, which is not the standard form.",
                 lambda: FadeIn(naive[1]), lambda: FadeIn(naive[2]))
        six = VGroup(*[badge(p, GRNc, 28) for p in ["CM 900", "CD 400", "XC 90", "XL 40", "IX 9", "IV 4"]]).arrange(RIGHT, buff=0.3).move_to(P2(0, -1.6))
        self.nar("The fix is to treat the six pairs as extra symbols with their own values.",
                 lambda: FadeIn(six))
        why = tx("then taking the largest value that fits writes each digit correctly", 0, -2.6, 28, GLD)
        self.nar("With thirteen symbols in order, taking the largest that fits writes thousands, hundreds, tens and ones correctly.",
                 lambda: FadeIn(why))

    def sc04b_torun(self):
        title = self.title_bar("Integer to Roman: dry run")
        tb = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
              (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
        ent = [VGroup(cell(r, -5.7 + 0.95 * i, 2.45, 0.95, PUR, None, 28), cell(v, -5.7 + 0.95 * i, 1.55, 0.95, GREY_B, None, 22))
               for i, (v, r) in enumerate(tb)]
        num = Var("n", 1994, P2(-5.0, 0.2), GLD, 44)
        self.nar("We keep the table from large to small, and trace the number nineteen ninety four.",
                 lambda: [FadeIn(title), FadeIn(num.t)],
                 lambda: cont(LaggedStart(*[FadeIn(e) for e in ent], lag_ratio=0.2), 3),
                 lambda: [ent[1][0][0].animate.set_fill(GLD, 0.6), ent[11][0][0].animate.set_fill(GLD, 0.6)])
        cp = CP(CODE_TOR, 0.4, 0.55, fs=20, lh=0.37, w=6.2)
        out = tx("result:", -5.6, -0.9, 26, GRNc)
        steps = []
        n, res, x = 1994, [], -4.3
        for i, (v, r) in enumerate(tb):
            while n >= v:
                n -= v
                res.append(r)
                piece = mono(r, x, -0.9, 40, GRNc)
                piece.move_to(P2(x, -0.9), aligned_edge=LEFT)
                x = piece.get_right()[0] + 0.12
                steps.append((i, v, n, piece))
        assert "".join(res) == "MCMXCIV"
        last = [None]

        def step(i, v, left, piece):
            def f():
                o = [cp.show(8), ent[i][0][0].animate.set_fill(GRNc, 0.6), num.set(left), TransformFromCopy(ent[i][0][1], piece)]
                if last[0] is not None:
                    o.append(ent[last[0]][0][0].animate.set_fill(BG, 1))
                last[0] = i
                return o
            return f
        self.nar("The first entry, one thousand, fits, so we write M and have nine hundred and ninety four left.",
                 lambda: [ent[1][0][0].animate.set_fill(BG, 1), ent[11][0][0].animate.set_fill(BG, 1), FadeIn(cp.g), cp.show(7), FadeIn(out)],
                 step(*steps[0]))
        self.nar("The next entry that fits is nine hundred, so we write C M and have ninety four left.", step(*steps[1]))
        self.nar("Then ninety fits, so we write X C and have four left.", step(*steps[2]))
        self.nar("Finally four fits, so we write I V and nothing remains.", step(*steps[3]))
        ans = bdg("1994 = MCMXCIV", -3.3, -2.3, GRNc, 34)
        self.nar("We rebuild M C M X C I V.", lambda: [cp.off(), FadeIn(ans)])

    def sc04c_toedges(self):
        title = self.title_bar("Edge cases and cost")
        rows = [eg_row(2.0, "1", "I", "the smallest input"),
                eg_row(0.9, "4", "IV", "a pair, not four strokes"),
                eg_row(-0.2, "3888", "MMMDCCCLXXXVIII", "longest: 15 letters"),
                eg_row(-1.3, "3999", "MMMCMXCIX", "the largest input")]
        rows[2][1].scale_to_fit_width(3.6).move_to(P2(-1.2, -0.2))
        self.nar("One gives a single I, and four gives I V.", [FadeIn(title), FadeIn(rows[0])], lambda: FadeIn(rows[1]))
        self.nar("The longest answer in range has fifteen letters.", lambda: FadeIn(rows[2]))
        self.nar("The largest input is three thousand nine hundred and ninety nine.", lambda: FadeIn(rows[3]))
        c = costs(r"O(1)", r"O(1)", -2.5)
        self.nar("Because the input is bounded, both the time and the memory are constant.", lambda: FadeIn(c))

    def sc05_atoi(self):
        title = self.title_bar("String to integer (atoi)")
        ex = VGroup(mono('"  -042abc"  ->  -42', 0, 2.3, 36, GRNc))
        steps = VGroup(*[badge(t, PUR, 28) for t in ["skip spaces", "read sign", "read digits", "clamp"]]).arrange(RIGHT, buff=0.5).move_to(P2(0, 1.2))
        self.nar("Atoi turns a piece of text into an integer.",
                 lambda: [FadeIn(title), FadeIn(ex)])
        self.nar("It skips leading spaces, reads an optional sign, reads digits, and keeps the result inside the int range.",
                 *[lambda i=i: FadeIn(steps[i]) for i in range(4)])
        naive = VGroup(tx("simple idea: read all digits into a long long, clamp at the end", 0, 0.1, 28, REDc),
                       mono('"99999999999999999999"', 0, -0.7, 34),
                       tx("twenty digits: even long long overflows", 0, -1.5, 28, REDc))
        self.nar("A simple idea is to collect all digits in a long long and clamp only at the end.",
                 lambda: FadeIn(naive[0]))
        self.nar("But the text may hold twenty or more digits, and then even a long long overflows.",
                 lambda: FadeIn(naive[1]), lambda: FadeIn(naive[2]))
        idea = tx("check the limit after every digit and stop at once", 0, -2.4, 30, GLD)
        self.nar("The fix is to check the limits after every single digit and return as soon as one is passed.",
                 lambda: FadeIn(idea))
        self.nar("Then x never grows beyond ten times the int limit plus nine, which a long long holds easily.", still())

    def sc05b_atoirun(self):
        title = self.title_bar("String to integer: dry run")
        s = "  -042abc"
        A = AV([c if c != " " else "_" for c in s], cx=-3.4, y=2.0, w=0.65, fs=30, idx=False)
        for i in (0, 1):
            A.t[i].set_opacity(0)
            A.r[i].set_fill(GREY_D, 0.9)
        lab = tx("grey cells are spaces", -3.4, 2.75, 22, GREY_C)
        x = Var("x", 0, P2(-5.4, 0.6), BLUEc, 34)
        sg = Var("sign", 1, P2(-3.0, 0.6), PUR, 34)
        self.nar("Now trace the code on a string with spaces, a sign, digits and letters.", lambda: [FadeIn(title), FadeIn(A.g), FadeIn(lab)],
                 lambda: [FadeIn(x.t), FadeIn(sg.t)])
        cp = CP(CODE_ATOI, 0.2, 2.75, fs=20, lh=0.37, w=6.45)
        mark = Triangle(color=GLD).set_fill(GLD, 1).scale(0.13).move_to(P2(A.c[0][0], 1.42))

        def to(i):
            return mark.animate.move_to(P2(A.c[i][0], 1.42))
        self.nar("Skip leading spaces.",
                 lambda: [FadeIn(cp.g), cp.show(2), FadeIn(mark)],
                 lambda: [box(A, 0, edge=PUR), to(1)],
                 lambda: [box(A, 1, edge=PUR), to(2)])
        self.nar("Read one optional sign.",
                 lambda: [cp.show(4), box(A, 2, PUR), sg.set(-1)],
                 lambda: [cp.show(5), to(3)])
        stop = tx("'a' is not a digit: stop", -3.4, -0.2, 24, REDc)
        self.nar("Read digits until something else appears.",
                 lambda: [cp.show(8), box(A, 3, BLUEc), x.set(0)],
                 lambda: [cp.show(8), box(A, 4, BLUEc), to(4), x.set(4)],
                 lambda: [cp.show(8), box(A, 5, BLUEc), to(5), x.set(42)],
                 lambda: [cp.show(7), box(A, 6, REDc), to(6), FadeIn(stop)])
        line = VGroup(Line(P2(-5.6, -1.4), P2(-1.2, -1.4), color=GREY_B, stroke_width=5),
                      Line(P2(-5.6, -1.65), P2(-5.6, -1.15), color=REDc, stroke_width=5),
                      Line(P2(-1.2, -1.65), P2(-1.2, -1.15), color=REDc, stroke_width=5),
                      mt(r"-2^{31}", -5.6, -2.05, 34, REDc), mt(r"2^{31}-1", -1.3, -2.05, 34, REDc))
        dot = Dot(P2(-3.45, -1.4), color=GRNc, radius=0.12)
        dl = tx("-42", -3.45, -0.9, 24, GRNc)
        self.nar("Clamp the result if it leaves the int range.",
                 lambda: [FadeOut(stop), cp.show(9), FadeIn(line)],
                 lambda: [cp.show(11), FadeIn(dot), FadeIn(dl)])
        ans = bdg("answer = -42", -3.4, -2.9, GRNc, 30)
        self.nar("The answer is minus forty two.", lambda: [cp.show(15), FadeIn(ans)])

    def sc05c_overflow(self):
        title = self.title_bar("Dry run: overflow")
        s = "2147483648"
        A = AV(list(s), cx=-3.35, y=2.0, w=0.62, fs=30, idx=False)
        cp = CP(CODE_ATOI, 0.2, 2.75, fs=20, lh=0.37, w=6.45)
        lim = mono("INT_MAX = 2147483647", -3.35, 0.9, 28, GREY_B)
        say = self.swapper(P2(-3.35, -0.1), 34)
        why = self.swapper(P2(-3.35, -1.0), 28)
        self.nar("Here the digits are one more than the largest int.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(cp.g), FadeIn(lim)])

        def digit(i):
            return lambda: [cp.show(8), *[(box(A, k, BLUEc) if k <= i else plain(A, k)) for k in range(len(s))],
                            *say(f"x = {s[:i + 1]}")()]
        self.nar("Nine digits are read with no trouble.", *[digit(i) for i in range(9)])
        self.nar("The last digit makes x larger than the limit.",
                 lambda: [*digit(9)(), box(A, 9, REDc)])
        self.nar("The check after the digit catches it, and we return INT_MAX.",
                 lambda: cp.show(9),
                 lambda: [cp.show(10), *why("return 2147483647", REDc)()])
        self.nar("With a minus sign the same number is exactly INT_MIN, so it is allowed.",
                 lambda: [cp.show(11), *why("")(), *say("-2147483648 is not below INT_MIN", GRNc)()])

    def sc05d_atoiedges(self):
        title = self.title_bar("Edge cases and cost")
        rows = [eg_row(2.2, '"+-12"', "0", "only one sign is read, then no digit"),
                eg_row(1.2, '"words 5"', "0", "a letter comes first: stop at once"),
                eg_row(0.2, '""', "0", "nothing to read"),
                eg_row(-0.8, '"91283472332"', "2147483647", "clamped to INT_MAX"),
                eg_row(-1.8, '"-91283472332"', "-2147483648", "clamped to INT_MIN")]
        self.nar("A second sign is not a digit, so the answer stays zero.", [FadeIn(title), FadeIn(rows[0])])
        self.nar("If a letter comes first, we stop immediately with zero.", lambda: FadeIn(rows[1]))
        self.nar("An empty string also gives zero.", lambda: FadeIn(rows[2]))
        self.nar("Values beyond the range are clamped to the nearest limit.",
                 lambda: FadeIn(rows[3]), lambda: FadeIn(rows[4]))
        c = costs(r"O(n)", r"O(1)", -2.9)
        self.nar("We read each character at most once and use constant memory.", lambda: FadeIn(c))
        self.nar("Why test the index before reading a character?",
                 lambda: [FadeOut(c), *self.ask("What if the string ends early?")()])
        self.nar("Every loop checks that i is below n first, so we never read past the end.", self.hush())

    def sc90_recap(self):
        h = tx("Recap", 0, 3.1, 34, GLD)
        stairs = VGroup(*[Rectangle(width=0.35, height=0.22 * d, stroke_width=0).set_fill(BLUEc, 0.8).move_to(P2(0.4 * i, 0.11 * d)) for i, d in enumerate([1, 2, 3, 2, 1])])
        rows = [
            recap_row(cells(list("eetr"), 0, 0, 0.6, GREY_B, {0: PUR, 1: PUR}), "Sort by counts", 2.0),
            recap_row(stairs, "Depth is a running counter", 0.9),
            recap_row(MathTex(r"IV = 5-1", color=GLD), "Roman: subtract when a smaller letter leads", -0.2),
            recap_row(mono("1994 -> MCMXCIV", 0, 0, 24, GRNc), "Building Roman numerals is greedy", -1.3),
            recap_row(mono('"  -042abc" -> -42', 0, 0, 24, BLUEc), "Atoi: steps in order, then clamp", -2.4),
        ]
        self.nar("To recap. Sort by counts. Depth is a running counter. Roman numerals subtract when a smaller letter leads. Building them is greedy. Atoi follows the steps in order and clamps.",
                 lambda: FadeIn(h), lambda: FadeIn(rows[0]), lambda: FadeIn(rows[1]), lambda: FadeIn(rows[2]),
                 lambda: FadeIn(rows[3]), lambda: FadeIn(rows[4]))

    def sc99_end(self):
        self.end_card("DSA 5.2", "Strings: medium problems II")
