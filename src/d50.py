from dsalib import *
from chelp import *
from dsa_up_l import Talk

CODE_STR = [
    'string s = "code";',
    "int n = s.size();",
    "char c = s[0];",
    "string t = s.substr(1, 2);",
    "string u = s + \"r\";",
    "int cnt[26] = {0};",
    "for (char x : s) cnt[x - 'a']++;",
]
CODE_PAR = [
    "string res;",
    "int d = 0;",
    "for (char c : s) {",
    "  if (c == '(') {",
    "    if (d > 0) res += c;",
    "    d++;",
    "  } else {",
    "    d--;",
    "    if (d > 0) res += c;",
    "  }",
    "}",
]
CODE_WORDS = [
    "string res;",
    "int i = s.size() - 1;",
    "while (i >= 0) {",
    "  while (i>=0 && s[i]==' ') i--;",
    "  if (i < 0) break;",
    "  int j = i;",
    "  while (i>=0 && s[i]!=' ') i--;",
    "  if (!res.empty()) res += ' ';",
    "  res += s.substr(i + 1, j - i);",
    "}",
]
CODE_PAL = [
    "int l = 0, r = s.size() - 1;",
    "while (l < r) {",
    "  if (!isalnum(s[l])) l++;",
    "  else if (!isalnum(s[r])) r--;",
    "  else if (tolower(s[l]) !=",
    "           tolower(s[r])) return false;",
    "  else l++, r--;",
    "}",
    "return true;",
]
CODE_ODD = [
    "for (int i=s.size()-1; i>=0; i--)",
    "  if ((s[i] - '0') % 2 == 1)",
    "    return s.substr(0, i + 1);",
    'return "";',
]
CODE_LCP = [
    "string res;",
    "for (int i=0; i<v[0].size(); i++) {",
    "  for (auto &w : v)",
    "    if (i >= w.size() ||",
    "        w[i] != v[0][i]) return res;",
    "  res += v[0][i];",
    "}",
    "return res;",
]
CODE_ISO = [
    "if (s.size()!=t.size()) return false;",
    "int a[256] = {0}, b[256] = {0};",
    "for (int i = 0; i < s.size(); i++) {",
    "  if (a[s[i]] != b[t[i]])",
    "    return false;",
    "  a[s[i]] = i + 1;",
    "  b[t[i]] = i + 1;",
    "}",
    "return true;",
]
CODE_ROT = [
    "return s.size() == g.size() &&",
    "  (s + s).find(g) != string::npos;",
]
CODE_ANA = [
    "if (s.size()!=t.size()) return false;",
    "int c[26] = {0};",
    "for (int i = 0; i < s.size(); i++) {",
    "  c[s[i] - 'a']++;",
    "  c[t[i] - 'a']--;",
    "}",
    "for (int x : c)",
    "  if (x != 0) return false;",
    "return true;",
]

PAL = "A man, a plan, a canal: Panama"


def pal_trace(s):
    l, r = 0, len(s) - 1
    out = []
    while l < r:
        if not s[l].isalnum():
            l += 1
        elif not s[r].isalnum():
            r -= 1
        else:
            assert s[l].lower() == s[r].lower()
            out.append((l, r))
            l += 1
            r -= 1
    return out


def code(lines, y=2.2, fs=22, lh=0.44, x=0.4, w=6.2):
    return CP(lines, x, y, fs=fs, lh=lh, w=w)


class D50(DS):
    nar = lazy_nar
    _om = None
    ask = Talk.ask
    hush = Talk.hush

    def sc00_title(self):
        self.title_card("DSA 5.0", "Strings: basics and easy problems")

    def sc00b_recap(self):
        h = tx("From numbers to characters", 0, 3.0, 32, GLD)
        nums = AV([5, 2, 9, 1, 7, 3], cx=0, y=1.6, w=0.9, fs=32)
        self.nar("So far we worked with arrays of numbers.", lambda: [FadeIn(h), FadeIn(nums.g)])
        self.nar("A string is simply an array of characters.",
                 lambda: [nums.setv(i, c) for i, c in enumerate("string")])
        tools = VGroup(badge("indexing", BLUEc), badge("two pointers", GLD), badge("sorting", GRNc), badge("counting", PUR)).arrange(RIGHT, buff=0.4).move_to(P2(0, 0.2))
        self.nar("Most array tools carry over.", lambda: cont(LaggedStart(*[FadeIn(t) for t in tools], lag_ratio=0.3), 2))
        names = ["outer brackets", "reverse words", "bonus: palindrome", "odd number", "common prefix", "isomorphic", "rotation", "anagrams"]
        chips = [badge(n, GLD if n.startswith("bonus") else PUR, 22) for n in names]
        r1 = VGroup(*chips[:4]).arrange(RIGHT, buff=0.3).move_to(P2(0, -1.3))
        r2 = VGroup(*chips[4:]).arrange(RIGHT, buff=0.3).move_to(P2(0, -2.2))
        self.nar("Today we learn how characters behave and solve seven easy problems.",
                 lambda: cont(LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.2), 3))

    def sc01_chars(self):
        title = self.title_bar("Basics: characters")
        A = AV(list("code"), cx=0, y=2.0, w=0.9, fs=34)
        nums = [tx(str(ord(c)), A.c[i][0], 0.95, 28, GLD) for i, c in enumerate("code")]
        self.nar("A computer stores each character as a number.",
                 lambda: [FadeIn(title), FadeIn(A.g)],
                 lambda: cont(LaggedStart(*[TransformFromCopy(A.t[i], nums[i]) for i in range(4)], lag_ratio=0.3), 2))
        ab = VGroup(VGroup(cell("a", -1.2, -0.3, 0.9, BLUEc, None, 34), tx("97", -1.2, -1.15, 30, GLD)),
                    VGroup(cell("b", 1.2, -0.3, 0.9, BLUEc, None, 34), tx("98", 1.2, -1.15, 30, GLD)))
        self.nar("Small a is ninety seven, and b is ninety eight.", lambda: FadeIn(ab[0]), lambda: FadeIn(ab[1]))
        f = mt(r"\text{'c'}-\text{'a'}=99-97=2", 0, -2.2, 42, GRNc)
        rng = tx("index 0 (for a) up to 25 (for z)", 0, -3.0, 24, GREY_B)
        self.nar("So a letter minus a gives an index from zero to twenty five.",
                 lambda: FadeIn(f), lambda: FadeIn(rng))
        letters = "abcdefghijklmnopqrstuvwxyz"
        C = AV([0] * 26, cx=0, y=-0.6, w=0.48, fs=24, idx=False)
        labs = VGroup(*[tx(c, C.c[i][0], -1.2, 22, PUR) for i, c in enumerate(letters)])
        head = tx("cnt[26] for the word code", 0, 0.2, 24, PUR)
        self.nar("An array of twenty six counts can then replace a map.",
                 lambda: [FadeOut(ab), FadeOut(f), FadeOut(rng), FadeIn(C.g), FadeIn(labs), FadeIn(head)],
                 *[(lambda i=i, k=ord(c) - 97: [box(A, i, GLD), C.setv(k, 1), box(C, k, GLD)]) for i, c in enumerate("code")])
        self.nar("What if the string has capital letters too?", self.ask("What about a capital A?", "doubtful"))
        neg = mt(r"\text{'A'}-\text{'a'}=65-97=-32", 0, -2.2, 38, REDc)
        self.nar("Capital A is sixty five, so A minus small a is negative, outside our array.", lambda: FadeIn(neg))
        self.nar("For mixed text, use two hundred and fifty six counts and index by the character itself.", lambda: Indicate(neg))
        cp = CP(CODE_STR, -3.3, 1.9, fs=22, lh=0.46, w=6.6)
        out = [('n = 4', 1), ("c = 'c'", 2), ('t = "od"', 3), ('u = "coder"', 4)]
        res = [mono(s, 4.9, cp.top - cp.lh * k, 26, GRNc) for s, k in out]
        self.nar("The string type gives us size, indexing, substr and plus.",
                 lambda: [*self.hush()(), FadeOut(neg), FadeOut(A.g), FadeOut(VGroup(*nums)), FadeOut(C.g), FadeOut(labs), FadeOut(head), FadeIn(cp.g)],
                 lambda: [cp.show(1), FadeIn(res[0])],
                 lambda: [cp.show(2), FadeIn(res[1])],
                 lambda: [cp.show(3), FadeIn(res[2])],
                 lambda: [cp.show(4), FadeIn(res[3])])

    def sc02_outer(self):
        title = self.title_bar("Remove outer parentheses")
        s = "(()())(())"
        A = AV(list(s), cx=-3.3, y=1.9, w=0.6, fs=32)

        def br(i, j, txt):
            b = BraceBetweenPoints(P2(A.c[i][0] - 0.27, 2.3), P2(A.c[j][0] + 0.27, 2.3), UP, color=PUR)
            t = tx(txt, (A.c[i][0] + A.c[j][0]) / 2, 2.85, 22, PUR)
            return VGroup(b, t)
        b1, b2 = br(0, 5, "block 1"), br(6, 9, "block 2")
        self.nar("A valid string of brackets splits into primitive blocks.",
                 lambda: [FadeIn(title), FadeIn(A.g)],
                 lambda: FadeIn(b1), lambda: FadeIn(b2))
        self.nar("We remove the outer pair of each block.",
                 lambda: [box(A, i, REDc) for i in (0, 5, 6, 9)])
        cp = code(CODE_PAR, y=2.2, lh=0.44)
        d = Var("depth", 0, P2(-4.2, 0.4), GLD, 34)
        out = AV([""] * 6, cx=-3.3, y=-1.2, w=0.6, fs=32, idx=False)
        ol = tx("result", -3.3, -0.55, 24, GRNc)
        self.nar("Track the depth as we walk.",
                 lambda: [*[plain(A, i) for i in (0, 5, 6, 9)], FadeIn(cp.g), FadeIn(d.t), FadeIn(VGroup(*out.r)), FadeIn(ol)],
                 lambda: cp.show(2))
        mark = Triangle(color=GLD).set_fill(GLD, 1).scale(0.13).move_to(P2(A.c[0][0], 1.08))
        trace = []
        dep, n = 0, 0
        for i, c in enumerate(s):
            if c == "(":
                keep = dep > 0
                dep += 1
                line = 4 if keep else 5
            else:
                dep -= 1
                keep = dep > 0
                line = 8 if keep else 7
            trace.append((i, line, dep, keep, n))
            if keep:
                n += 1

        def step(k):
            i, line, dep, keep, n = trace[k]

            def f():
                o = [cp.show(line), d.set(dep), box(A, i, GRNc if keep else REDc),
                     FadeIn(mark) if i == 0 else mark.animate.move_to(P2(A.c[i][0], 1.08))]
                if keep:
                    o += [out.setv(n, s[i])]
                return o
            return f
        self.nar("An opening bracket is kept only if the depth is already above zero.", step(0), step(1))
        self.nar("A closing bracket is kept only if the depth stays above zero after it.",
                 step(2), step(3), step(4), step(5))
        ans = bdg("result = ()()()", -3.3, -2.3, GRNc, 28)
        self.nar("The result is ()()().",
                 step(6), step(7), step(8), step(9),
                 lambda: [FadeIn(ans), cp.off(), FadeOut(mark)])

    def sc03_reverse(self):
        title = self.title_bar("Reverse words")
        s = " the sky is blue "
        A = AV([c if c != " " else "_" for c in s], cx=-3.3, y=1.9, w=0.37, fs=24, idx=False)
        for i, c in enumerate(s):
            if c == " ":
                A.t[i].set_opacity(0)
                A.r[i].set_fill(GREY_D, 0.9)
        lab = tx("grey cells are spaces", -3.3, 2.6, 22, GREY_C)
        self.nar("Reverse the order of words and drop extra spaces.",
                 lambda: [FadeIn(title), FadeIn(A.g), FadeIn(lab)])
        cp = code(CODE_WORDS, y=2.2)
        ptr = Ptr(A, "i", 16, GLD)
        self.nar("We read words from the end.",
                 lambda: [FadeIn(cp.g), cp.show(1), FadeIn(ptr.g)],
                 lambda: [cp.show(3), ptr.to(15)])
        target = "blue is sky the"
        R = AV([""] * 15, cx=-3.3, y=-0.9, w=0.4, fs=24, idx=False)
        rl = tx("result", -3.3, -0.3, 24, GRNc)
        words = [(12, 15, 0), (9, 10, 5), (5, 7, 8), (1, 3, 12)]

        def copy(a, b, at):
            def f():
                o = [cp.show(8), ptr.to(a - 1)]
                if at:
                    o.append(box(R, at - 1, GREY_D, op=0.9))
                for k in range(b - a + 1):
                    o.append(box(A, a + k, GRNc))
                    t = A.t[a + k].copy()
                    R.t[at + k] = t
                    o.append(t.animate.move_to(R.c[at + k]))
                return o
            return f
        for a, b, at in words:
            assert s[a:b + 1] == target[at:at + b - a + 1]
        self.nar("Each word is copied with one space between.",
                 lambda: [FadeIn(VGroup(*R.r)), FadeIn(rl), cp.show(6), box(A, 15, GLD)],
                 copy(*words[0]), copy(*words[1]), copy(*words[2]), copy(*words[3]))
        ans = bdg('"blue is sky the"', -3.3, -2.0, GRNc, 28)
        self.nar("The result is blue is sky the.", lambda: [cp.off(), FadeOut(ptr.g), FadeIn(ans)])

    def sc04_palindrome(self):
        title = self.title_bar("Bonus: palindrome check")
        s = PAL
        A = AV(list(s), cx=0, y=2.1, w=0.42, fs=24, idx=False)
        for i, c in enumerate(s):
            if c == " ":
                A.t[i] = Dot(A.c[i], radius=0.03, color=GREY_D)
                A.g = VGroup(*A.r, *A.t)
        both = VGroup(arr(P2(-4.6, 1.3), P2(-1.9, 1.3), BLUEc), arr(P2(4.6, 1.3), P2(1.9, 1.3), PUR),
                      tx("same both ways", 0, 1.3, 24, GREY_B))
        self.nar("A palindrome reads the same both ways.",
                 lambda: [FadeIn(title), FadeIn(A.g)], lambda: FadeIn(both))
        cp = CP(CODE_PAL, -6.3, 0.15, fs=22, lh=0.4, w=6.4)
        pl = Ptr(A, "l", 0, GLD)
        pr = Ptr(A, "r", len(s) - 1, GRNc)
        self.nar("Two pointers start at the ends.",
                 lambda: [FadeOut(both), FadeIn(pl.g), FadeIn(pr.g), FadeIn(cp.g), cp.show(0)])
        junk = [i for i, c in enumerate(s) if not c.isalnum()]
        self.nar("They skip anything that is not a letter or digit.",
                 lambda: [cp.show(2), *[box(A, i, GREY_D, op=0.9) for i in junk]],
                 lambda: cp.show(3))

        def cmp(l, r):
            msg = mono(f"{s[l].lower()} == {s[r].lower()}", 3.4, -1.0, 40, GRNc)

            def f():
                o = [cp.show(6), pl.to(l), pr.to(r), box(A, l, GRNc), box(A, r, GRNc)]
                if self.pmsg is not None:
                    o.append(FadeOut(self.pmsg))
                o.append(FadeIn(msg))
                self.pmsg = msg
                return o
            return f
        self.pmsg = None
        self.nar("Compare in lower case and move inward.", *[cmp(l, r) for l, r in pal_trace(s)])
        ans = bdg("palindrome: true", 3.4, -2.2, GRNc, 28)
        self.nar("This string is a palindrome.", lambda: [cp.show(8), FadeIn(ans), FadeOut(pl.g), FadeOut(pr.g)])

    def sc05_odd(self):
        title = self.title_bar("Largest odd number in a string")
        s = "35420"
        A = AV(list(s), cx=-3.3, y=1.6, w=1.0, fs=40)
        self.nar("The largest odd substring ends at the last odd digit.",
                 lambda: [FadeIn(title), FadeIn(A.g)],
                 lambda: box(A, 1, GLD, GLD))
        br = BraceBetweenPoints(P2(A.c[0][0] - 0.45, 2.15), P2(A.c[1][0] + 0.45, 2.15), UP, color=GRNc)
        bt = tx("keep the whole prefix", (A.c[0][0] + A.c[1][0]) / 2, 2.75, 24, GRNc)
        self.nar("Longer is bigger, so we keep the whole prefix.", lambda: [FadeIn(br), FadeIn(bt)])
        self.nar("Why does only the ending digit matter?", self.ask("Why only the last digit?", "thinking"))
        self.nar("A number is odd exactly when its last digit is odd, whatever digits come before.", lambda: Indicate(A.t[4]))
        cp = code(CODE_ODD, y=2.0, lh=0.5)
        ptr = Ptr(A, "i", 4, GLD)
        msg = [tx(m, -3.3, -1.5, 28, col) for m, col in (("0 is even", REDc), ("2 is even", REDc), ("4 is even", REDc), ("5 is odd", GRNc))]

        def scan(k):
            i = 4 - k

            def f():
                o = [cp.show(1), FadeIn(msg[k])]
                if k:
                    o += [ptr.to(i), FadeOut(msg[k - 1]), box(A, i + 1, REDc)]
                else:
                    o += [FadeIn(ptr.g)]
                o.append(box(A, i, GRNc if k == 3 else GLD, GLD))
                return o
            return f
        self.nar("We scan from the right.",
                 lambda: [*self.hush()(), FadeOut(br), FadeOut(bt), plain(A, 1), FadeIn(cp.g), cp.show(0)],
                 scan(0), scan(1), scan(2), scan(3))
        ans = bdg('answer = "35"', -3.3, -2.5, GRNc, 34)
        self.nar("For three five four two zero, the last odd digit is five, so the answer is thirty five.",
                 lambda: [cp.show(2), box(A, 0, GRNc), box(A, 1, GRNc), FadeIn(ans)])

    def sc06_prefix(self):
        title = self.title_bar("Longest common prefix")
        words = ["flower", "flow", "flight"]
        ys = [2.0, 1.2, 0.4]
        rows = [cells(list(w), -5.4 + (len(w) - 1) * 0.35, y, 0.7, GREY_B, None, 30) for w, y in zip(words, ys)]

        def col(k, c, op=0.5):
            return [r[k][0].animate.set_fill(c, op) for r in rows if k < len(r)]
        cp = code(CODE_LCP, y=2.2, lh=0.46)
        res = Var("res", '""', P2(-5.7, -1.0), GRNc, 34)
        self.nar("Compare the words column by column.",
                 lambda: [FadeIn(title), *[FadeIn(r) for r in rows], FadeIn(cp.g), FadeIn(res.t)],
                 lambda: [cp.show(1), *col(0, GRNc), res.set('"f"')],
                 lambda: [cp.show(5), *col(1, GRNc), res.set('"fl"')])
        stop = tx("column 2: o, o, i differ", -3.6, -1.8, 26, REDc)
        self.nar("Stop at the first mismatch or the end of any word.",
                 lambda: [cp.show(4), *col(2, REDc), FadeIn(stop)])
        fl = VGroup(tx("first", -0.6, 2.0, 22, GLD), tx("last", -0.6, 0.4, 22, GLD))
        self.nar("Sorting and comparing only the first and last word also works.",
                 lambda: [cp.off(), FadeOut(stop),
                          rows[2].animate.set_y(2.0), rows[1].animate.set_y(1.2), rows[0].animate.set_y(0.4)],
                 lambda: [FadeIn(fl), rows[1].animate.set_opacity(0.25)])
        ans = bdg('prefix = "fl"', -3.6, -2.4, GRNc, 34)
        self.nar("The prefix is f l.", lambda: [FadeIn(ans)])
        self.nar("What if one of the words is empty?", self.ask("And an empty word?", "surprised", x=6.35, side=-1))
        self.nar("The size check fails at column zero, so we return an empty prefix without reading past the end.", lambda: cp.show(3))

    def sc07_isomorphic(self):
        title = self.title_bar("Isomorphic strings")

        def pair(s, t):
            S = AV(list(s), cx=-3.9, y=2.0, w=0.8, fs=32, idx=False)
            T = AV(list(t), cx=-3.9, y=0.6, w=0.8, fs=32, idx=False)
            return S, T
        S, T = pair("egg", "add")
        ls = tx("s", -5.8, 2.0, 30, BLUEc)
        lt = tx("t", -5.8, 0.6, 30, PUR)
        ars = [arr(P2(S.c[i][0], 1.55), P2(T.c[i][0], 1.05), GLD, 4, 0.15) for i in range(3)]
        m = VGroup(mono("e -> a", -1.3, 1.7, 28, GLD), mono("g -> d", -1.3, 1.0, 28, GLD))
        self.nar("Two strings are isomorphic if letters map one to one.",
                 lambda: [FadeIn(title), FadeIn(S.g), FadeIn(T.g), FadeIn(ls), FadeIn(lt)],
                 lambda: [FadeIn(VGroup(*ars)), FadeIn(m)])
        cp = code(CODE_ISO, y=2.2, lh=0.44)

        def table(keys, x, name, c):
            g = VGroup(tx(name, x, -0.35, 24, c))
            vals = []
            for k, ch in enumerate(keys):
                k_ = cell(ch, x - 0.4, -0.95 - 0.7 * k, 0.7, c, None, 28)
                v = cell(0, x + 0.3, -0.95 - 0.7 * k, 0.7, GREY_B, None, 28)
                g.add(k_, v)
                vals.append(v)
            return g, vals
        ga, va = table("eg", -5.0, "last in s", BLUEc)
        gb, vb = table("ad", -2.8, "last in t", PUR)
        self.nar("We remember, for each letter in both strings, the last position where it appeared.",
                 lambda: [FadeOut(VGroup(*ars)), FadeOut(m), FadeIn(cp.g), cp.show(1)],
                 lambda: [FadeIn(ga), FadeIn(gb)])

        def setc(v, n):
            return Transform(v[1], Text(str(n), font_size=28, color=WHITE).move_to(v[0]))

        def chk(k, S, T, va, vb, a, b, ok):
            def f():
                return [cp.show(3), box(S, k, GLD), box(T, k, GLD), va[a][0].animate.set_fill(GLD, 0.6), vb[b][0].animate.set_fill(GLD if ok else REDc, 0.6)]
            return f

        def put(k, S, T, va, vb, a, b):
            def f():
                return [cp.show(5), setc(va[a], k + 1), setc(vb[b], k + 1), box(S, k, GRNc), box(T, k, GRNc),
                        va[a][0].animate.set_fill(BG, 1), vb[b][0].animate.set_fill(BG, 1)]
            return f
        self.nar("At every index those two records must agree.",
                 chk(0, S, T, va, vb, 0, 0, True), put(0, S, T, va, vb, 0, 0),
                 chk(1, S, T, va, vb, 1, 1, True), put(1, S, T, va, vb, 1, 1),
                 chk(2, S, T, va, vb, 1, 1, True), put(2, S, T, va, vb, 1, 1))
        ok = bdg("egg, add: true", -0.95, 1.3, GRNc, 24)
        self.nar("Egg and add pass.", lambda: [cp.show(8), FadeIn(ok)])
        self.nar("Why store a position instead of a simple seen flag?", self.ask("Why not just mark seen?", x=6.35, side=-1))
        self.nar("A flag says both letters appeared before, but not that they appeared together.", lambda: [Indicate(ga), Indicate(gb)])
        self.nar("Equal last positions mean the two letters were paired at that same index.", lambda: [Indicate(va[1][1]), Indicate(vb[1][1])])
        S2, T2 = pair("foo", "bar")
        ha, wa = table("fo", -5.0, "last in s", BLUEc)
        hb, wb = table("bar", -2.8, "last in t", PUR)
        bad = bdg("foo, bar: false", -0.95, 1.3, REDc, 24)
        self.nar("Foo and bar fail.",
                 lambda: [*self.hush()(), FadeOut(S.g), FadeOut(T.g), FadeOut(ga), FadeOut(gb), FadeOut(ok), FadeIn(S2.g), FadeIn(T2.g), FadeIn(ha), FadeIn(hb), cp.show(1)],
                 chk(0, S2, T2, wa, wb, 0, 0, True), put(0, S2, T2, wa, wb, 0, 0),
                 chk(1, S2, T2, wa, wb, 1, 1, True), put(1, S2, T2, wa, wb, 1, 1),
                 chk(2, S2, T2, wa, wb, 1, 2, False),
                 lambda: [cp.show(4), box(S2, 2, REDc), box(T2, 2, REDc), FadeIn(bad)])

    def sc08_rotation(self):
        title = self.title_bar("Rotate string")
        S = AV(list("abcde"), cx=-3.3, y=2.2, w=0.7, fs=30, idx=False)
        G = AV(list("cdeab"), cx=-3.3, y=1.0, w=0.7, fs=30, idx=False)
        ls = tx("s", -5.8, 2.2, 30, BLUEc)
        lg = tx("goal", -5.8, 1.0, 26, PUR)
        self.nar("Is one string a rotation of the other?",
                 lambda: [FadeIn(title), FadeIn(S.g), FadeIn(ls)], lambda: [FadeIn(G.g), FadeIn(lg)])

        def rot(word):
            return lambda: [S.setv(i, c) for i, c in enumerate(word)]
        cst = cost("time", r"O(n^2)", REDc, P2(-3.3, -0.4), 40)
        br = tx("brute: try every rotation", -3.3, 0.15, 24, REDc)
        self.nar("Trying every rotation costs order n squared.",
                 lambda: [FadeIn(br), FadeIn(cst)], rot("bcdea"), rot("cdeab"), rot("deabc"), rot("eabcd"))
        D = AV(list("abcdeabcde"), cx=-3.3, y=-1.2, w=0.6, fs=28)
        dl = tx("s + s", -3.3, -0.45, 26, GLD)
        self.nar("Every rotation of s appears inside s joined with itself.",
                 lambda: [FadeOut(br), FadeOut(cst), *rot("abcde")()],
                 lambda: [FadeIn(D.g), FadeIn(dl)])
        cp = code(CODE_ROT, y=2.0, lh=0.55)
        win = Rectangle(width=5 * 0.6, height=0.7, color=GLD, stroke_width=6).move_to(D.c[2])
        ln = mt(r"\text{lengths: }5=5", 3.5, 0.3, 36, GRNc)

        def slide(k):
            return lambda: win.animate.move_to(D.c[k + 2])
        ans = bdg("found at index 2: true", -3.3, -2.6, GRNc, 26)
        self.nar("So we check the lengths, then search in the doubled string.",
                 lambda: [FadeIn(cp.g), cp.show(0), FadeIn(ln)],
                 lambda: [cp.show(1), FadeIn(win.move_to(D.c[2]))], slide(1), slide(2),
                 lambda: [*[box(D, k, GRNc) for k in range(2, 7)], FadeIn(ans)])
        self.nar("What breaks if we skip the length check?", self.ask("Do lengths really matter?", "doubtful", x=6.35, side=-1))
        self.nar("A short goal like c d also sits inside the doubled string, and would wrongly pass.", lambda: cp.show(0))

    def sc09_anagram(self):
        title = self.title_bar("Valid anagram")
        s, t = "listen", "silent"
        S = AV(list(s), cx=-3.3, y=2.3, w=0.7, fs=30, idx=False)
        T = AV(list(t), cx=-3.3, y=1.4, w=0.7, fs=30, idx=False)
        ls = tx("s", -5.9, 2.3, 30, BLUEc)
        lt = tx("t", -5.9, 1.4, 30, PUR)
        self.nar("Anagrams use the same letters the same number of times.",
                 lambda: [FadeIn(title), FadeIn(S.g), FadeIn(T.g), FadeIn(ls), FadeIn(lt)])
        c1 = cost("sort both", r"O(n\log n)", GLD, P2(-3.3, 0.4), 40)
        self.nar("Sorting both works in order n log n.",
                 lambda: [*[S.setv(i, c) for i, c in enumerate(sorted(s))], *[T.setv(i, c) for i, c in enumerate(sorted(t))], FadeIn(c1)])
        keys = "eilnst"
        K = AV(list(keys), cx=-3.3, y=-0.6, w=0.7, fs=30, idx=False, gap=0.05)
        C = AV([0] * 6, cx=-3.3, y=-1.35, w=0.7, fs=30, idx=False, gap=0.05)
        note_ = tx("6 of the 26 counts", -3.3, -2.0, 22, GREY_C)
        c2 = cost("count", r"O(n)", GRNc, P2(-3.3, 0.4), 40)
        self.nar("Counting letters is order n.",
                 lambda: [*[S.setv(i, c) for i, c in enumerate(s)], *[T.setv(i, c) for i, c in enumerate(t)], FadeOut(c1), FadeIn(c2)],
                 lambda: [FadeIn(K.g), FadeIn(C.g), FadeIn(note_)])
        cp = code(CODE_ANA, y=2.2, lh=0.44)
        cnt = [0] * 6
        steps = [lambda: [FadeIn(cp.g), cp.show(1)]]
        for i in range(6):
            a, b = keys.index(s[i]), keys.index(t[i])
            cnt[a] += 1
            va = cnt[a]
            steps.append(lambda i=i, a=a, va=va: [cp.show(3), box(S, i, GRNc), C.setv(a, va), box(C, a, GRNc)] + ([plain(S, i - 1), plain(T, i - 1)] if i else []))
            cnt[b] -= 1
            vb = cnt[b]
            steps.append(lambda i=i, b=b, vb=vb: [cp.show(4), box(T, i, REDc), C.setv(b, vb), box(C, b, REDc)])
        assert cnt == [0] * 6
        self.nar("Add counts for one string and subtract for the other.", *steps)
        ans = bdg("anagrams: true", -3.3, -2.8, GRNc, 28)
        self.nar("All counts end at zero.",
                 lambda: [cp.show(7), plain(S, 5), plain(T, 5), *[box(C, k, GRNc) for k in range(6)], FadeIn(ans)])

    def sc90_recap(self):
        h = tx("Recap", 0, 3.2, 34, GLD)
        pal = VGroup(cells(list("noon"), 0, 0, 0.6), arr(P2(-1.75, 0), P2(-1.3, 0), GLD), arr(P2(1.75, 0), P2(1.3, 0), GLD))
        rows = [
            recap_row(mono("'c' - 'a' = 2", 0, 0, 24, GLD), "Letters become indices", 2.3),
            recap_row(cells(list("(())"), 0, 0, 0.6, GREY_B, {1: GRNc, 2: GRNc}), "Depth tracks brackets", 1.35),
            recap_row(mono("blue <- sky", 0, 0, 24, BLUEc), "Words can be read backwards", 0.4),
            recap_row(pal, "Palindromes use two pointers", -0.55),
            recap_row(cells(list("abcabc"), 0, 0, 0.55, GREY_B, {1: GRNc, 2: GRNc, 3: GRNc}), "Rotations live in the doubled string", -1.5),
            recap_row(cells([0, 0, 0, 0], 0, 0, 0.6, PUR), "Frequency arrays settle anagrams", -2.45),
        ]
        self.nar("To recap. Letters become indices. Depth tracks brackets. Words can be read backwards. Palindromes use two pointers. Rotations live in the doubled string. Frequency arrays settle anagrams.",
                 lambda: FadeIn(h), lambda: FadeIn(rows[0]), lambda: FadeIn(rows[1]), lambda: FadeIn(rows[2]),
                 lambda: FadeIn(rows[3]), lambda: FadeIn(rows[4]), lambda: FadeIn(rows[5]))

    def sc99_end(self):
        self.end_card("DSA 5.1", "Strings: medium problems I")
