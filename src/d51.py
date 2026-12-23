from dsalib import *
from chelp import *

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


class D51(DS):
    nar = lazy_nar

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
        self.nar("Today four medium problems on counting and careful state.",
                 lambda: cont(LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.3), 3))

    def sc01_freq(self):
        title = self.title_bar("1. Sort characters by frequency")
        A = AV(list("tree"), cx=-3.3, y=2.1, w=0.9, fs=36, idx=False)
        self.nar("Order characters by how often they appear.", lambda: [FadeIn(title), FadeIn(A.g)])
        cp = CP(CODE_FREQ, 0.4, 2.2, fs=22, lh=0.44, w=6.2)

        def col(ch, n, x):
            b = VGroup(*[Rectangle(width=0.7, height=0.45, stroke_width=2, color=PUR).set_fill(PUR, 0.35).move_to(P2(x, -0.4 + 0.47 * k)) for k in range(n)])
            return VGroup(b, mono(ch, x, -0.95, 34), tx(str(n), x, -1.45, 26, GLD))
        xs = [-4.5, -3.3, -2.1]
        cols = {c: col(c, n, x) for c, n, x in zip("ert", [2, 1, 1], xs)}
        R = AV([""] * 4, cx=-3.3, y=-2.6, w=0.9, fs=36, idx=False)
        rl = tx("result", -5.7, -2.6, 24, GRNc)

        def fill(k, c):
            def f():
                new = Text(c, font_size=36, color=WHITE).move_to(R.c[k])
                R.t[k] = new
                return [TransformFromCopy(cols[c][1], new), box(R, k, GRNc)]
            return f
        self.nar("Count the letters, sort them by count, and rebuild the string.",
                 lambda: [FadeIn(cp.g), cp.show(1), FadeIn(cols["e"]), FadeIn(cols["r"]), FadeIn(cols["t"])],
                 lambda: [cp.show(6), cols["t"].animate.shift(P2(xs[1] - xs[2], 0)), cols["r"].animate.shift(P2(xs[2] - xs[1], 0))],
                 lambda: [cp.show(9), FadeIn(VGroup(*R.r)), FadeIn(rl)])
        self.nar("Here e comes twice, so the answer starts with two e's.",
                 fill(0, "e"), fill(1, "e"), fill(2, "t"), fill(3, "r"))
        alt = VGroup(mono("eetr", -4.3, -3.3, 30, GRNc), tx("or", -3.3, -3.3, 24, GREY_B), mono("eert", -2.3, -3.3, 30, GRNc))
        self.nar("Equal counts may come in either order.", lambda: [cp.off(), FadeIn(alt)])

    def sc02_depth(self):
        title = self.title_bar("2. Maximum nesting depth")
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
        self.nar("The nesting depth is the largest number of open brackets at once.",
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
                 lambda: [*[plain(A, i) for i in (0, 9, 10)], FadeIn(cp.g), FadeIn(d.t), FadeIn(best.t)],
                 *[scan(i, i + 1) for i in range(8)])
        ans = bdg("maximum depth = 3", 3.2, -2.8, GRNc, 28)
        self.nar("We keep its maximum, which is three.",
                 scan(8, 9), scan(9, 10), scan(10, 11), scan(11, 14), scan(14, 17), scan(17, 19),
                 lambda: [cp.off(), FadeIn(ans), *[plain(A, k) for k in range(17, 19)]])

    def sc03_roman(self):
        title = self.title_bar("3. Roman to integer")
        s = "MCMXCIV"
        A = AV(list(s), cx=-3.3, y=1.9, w=0.85, fs=34, idx=False)
        tab = VGroup(*[VGroup(cell(k, x, 0.0, 0.8, PUR, None, 30), cell(v, x, -0.8, 0.8, GREY_B, None, 22))
                       for (k, v), x in zip(VAL.items(), [-5.7 + 0.8 * i for i in range(7)])])
        vals = [tx(str(VAL[c]), A.c[i][0], 1.15, 24, GLD) for i, c in enumerate(s)]
        self.nar("Each Roman letter has a value.",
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
        self.nar("Normally we add them.", lambda: [FadeOut(tab), FadeIn(cp.g), FadeIn(tot.t)], step(0))
        self.nar("When a smaller value comes before a larger one, we subtract it.", *[step(i) for i in range(1, 7)])
        ans = bdg("MCMXCIV = 1994", -3.3, -0.2, GRNc, 34)
        self.nar("This reads as nineteen hundred and ninety four.", lambda: [cp.off(), FadeOut(msg[6]), FadeIn(ans)])

    def sc04_toroman(self):
        title = self.title_bar("3b. Integer to Roman")
        tb = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
              (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
        ent = [VGroup(cell(r, -5.7 + 0.95 * i, 2.45, 0.95, PUR, None, 28), cell(v, -5.7 + 0.95 * i, 1.55, 0.95, GREY_B, None, 22))
               for i, (v, r) in enumerate(tb)]
        num = Var("n", 1994, P2(-5.0, 0.2), GLD, 44)
        self.nar("For the reverse, keep a table from large to small, including pairs like CM and IV.",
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
        self.nar("Greedily take the largest value that fits, append its letters and subtract.",
                 lambda: [ent[1][0][0].animate.set_fill(BG, 1), ent[11][0][0].animate.set_fill(BG, 1), FadeIn(cp.g), cp.show(7), FadeIn(out)],
                 *[step(*s) for s in steps])
        ans = bdg("1994 = MCMXCIV", -3.3, -2.3, GRNc, 34)
        self.nar("We rebuild M C M X C I V.", lambda: [cp.off(), FadeIn(ans)])

    def sc05_atoi(self):
        title = self.title_bar("4. String to integer (atoi)")
        s = "  -042abc"
        A = AV([c if c != " " else "_" for c in s], cx=-3.4, y=2.0, w=0.65, fs=30, idx=False)
        for i in (0, 1):
            A.t[i].set_opacity(0)
            A.r[i].set_fill(GREY_D, 0.9)
        lab = tx("grey cells are spaces", -3.4, 2.75, 22, GREY_C)
        x = Var("x", 0, P2(-5.4, 0.6), BLUEc, 34)
        sg = Var("sign", 1, P2(-3.0, 0.6), PUR, 34)
        self.nar("Atoi turns text into an integer.", lambda: [FadeIn(title), FadeIn(A.g), FadeIn(lab)],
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
