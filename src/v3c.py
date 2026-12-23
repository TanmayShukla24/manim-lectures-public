from v3a import *


def bitrow(m, per=12, sz=0.5, on=None, col=PUR):
    g = VGroup()
    for p in range(m):
        r = p // per
        c = p % per
        sq = Square(sz, color=col, stroke_width=2).move_to(RIGHT * c * sz + DOWN * r * (sz + 0.42))
        g.add(sq)
    idx = VGroup(*[Text(str(p), font_size=20, color=GREY_B).next_to(g[p], DOWN, buff=0.05) for p in range(m)])
    return g, idx


class Wc:
    def sc13_bloom_idea(self):
        title = ttl("Bloom filter: have we seen this key?")
        b = EX["bloom"]
        sq, idx = bitrow(24)
        grp = VGroup(sq, idx).shift(LEFT * 1.0 + UP * 0.5)
        zero = VGroup(*[Text("0", font_size=22, color=GREY_B).move_to(sq[p]) for p in range(24)])
        keys = b["added"]
        cols = [GLD, BLUEc, GRNc, REDc]
        st = MEAS["bloom"]["stream_seen_before"]
        ex = lab("exact: a set of every key. In Python, the set object for %s users takes %s bytes." % (format(MEAS["stream"]["distinct_users"], ","), format(st["python_set_bytes"], ",")), 22, REDc).shift(UP * 2.4)
        info = lab("m = 24 bits, k = 3 hashes (a tiny example)", 24, PUR).shift(DOWN * 2.2)
        tags = []
        for i, u in enumerate(keys):
            tags.append(lab("user %d: bits %d, %d, %d" % (u, b["positions"][str(u)][0], b["positions"][str(u)][1], b["positions"][str(u)][2]), 22, cols[i]))
        tg = VGroup(*tags).arrange(RIGHT, buff=0.4).shift(DOWN * 3.0)
        if tg.width > 12.0:
            tg.scale_to_fit_width(12.0)

        def flip(u, col):
            out = []
            for p in b["positions"][str(u)]:
                out.append(sq[p].animate.set_fill(col, 0.55))
                out.append(Transform(zero[p], Text("1", font_size=22, color=WHITE).move_to(sq[p])))
            return out

        self.nar("The second sketch answers a yes or no question: have we seen this key before?", [FadeIn(title), FadeIn(ex)])
        self.nar("A Bloom filter keeps only a row of bits, all of them zero at the start.", [FadeIn(grp), FadeIn(zero)])
        self.nar("It has two sizes: m, the number of bits, and k, the number of hash functions.", FadeIn(info))
        self.nar("To add a key, we hash it k times, and set those k bits to one.", still())
        self.nar("User 7 hashes to bits 2, 20 and 10, and all three flip to one.", [flip(7, cols[0]), FadeIn(tg[0])])
        self.nar("User 113 sets bits 5, 17 and 9.", [flip(113, cols[1]), FadeIn(tg[1])])
        self.nar("User 163 wants bit 2, which is already one, so it stays one, and it sets 18 and 13 as well.", [flip(163, cols[2]), FadeIn(tg[2])])
        self.nar("User 212 shares bits 2 and 20 with others, and adds bit 4.", [flip(212, cols[3]), FadeIn(tg[3])])
        self.nar("Four keys are now stored, using nine bits, and no bit remembers which key set it.", still())
        self.nar("That is the trick and the cost: keys are blended into a shared pattern, so they cannot be listed or removed.", still())

    def sc14_bloom_query(self):
        title = ttl("Asking the filter")
        b = EX["bloom"]
        sq, idx = bitrow(24)
        grp = VGroup(sq, idx).shift(LEFT * 1.0 + UP * 0.9)
        on = b["bits"]
        ones = VGroup(*[Text(str(on[p]), font_size=22, color=WHITE if on[p] else GREY_B).move_to(sq[p]) for p in range(24)])
        for p in range(24):
            if on[p]:
                sq[p].set_fill(PUR, 0.55)

        def boxes(pos, col):
            return VGroup(*[SurroundingRectangle(sq[p], color=col, buff=0.0, stroke_width=5) for p in sorted(set(pos))])

        yes = boxes(b["positions"]["113"], GRNc)
        no = boxes(b["tn_positions"], REDc)
        fp = boxes(b["fp_positions"], GLD)
        y1 = lab("user 113: bits 5, 17, 9 are all one: probably yes", 24, GRNc).shift(DOWN * 1.6)
        n1 = lab("user %d: bits %d, %d, %d: bit %d is zero: definitely no" % (b["true_negative_user"], b["tn_positions"][0], b["tn_positions"][1], b["tn_positions"][2], b["tn_positions"][0]), 24, REDc).shift(DOWN * 1.6)
        f1 = lab("user %d was never added: bits %d, %d, %d are all one" % (b["false_positive_user"], b["fp_positions"][0], b["fp_positions"][1], b["fp_positions"][2]), 24, GLD).shift(DOWN * 1.6)
        f2 = lab("so the filter says yes by mistake: a false positive", 24, GLD).shift(DOWN * 2.3)
        rule = VGroup(lab("a zero bit: the answer is certainly no", 24, REDc), lab("all ones: the answer is probably yes", 24, GRNc)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(DOWN * 2.45)
        nofn = MEAS["bloom"]["best_k_by_ratio"]
        fn = sum(r["false_negatives"] for r in nofn)
        t1 = lab("measured: 7 filter sizes, missed users: %d" % fn, 22, GRNc).shift(DOWN * 3.35)
        self.nar("To ask whether a key was seen, we hash it k times and look at the k bits.", [FadeIn(title), FadeIn(grp), FadeIn(ones)])
        self.nar("User 113 was added, and its bits 5, 17 and 9 are all one.", [Create(yes), FadeIn(y1)])
        self.nar("When all k bits are one, the answer is probably yes.", still())
        self.nar("Now a user we never added, number 1000, whose bits include a zero.", [FadeOut(yes), FadeOut(y1), Create(no), FadeIn(n1)])
        self.nar("One zero bit is proof, because adding the key would have set it, so the answer is certainly no.", Indicate(no, color=REDc))
        self.nar("And now a user we also never added, number 1029.", [FadeOut(no), FadeOut(n1), Create(fp), FadeIn(f1)])
        self.nar("Its three bits were set by other users, so the filter says yes, which is wrong.", still())
        self.nar("That mistake is called a false positive, and it is the only kind of mistake a Bloom filter makes.", FadeIn(f2))
        self.nar("A no is always right and a yes is only probably right.", [FadeOut(f1), FadeOut(f2), FadeOut(fp), FadeIn(rule)])
        self.nar("Why can it never miss a key that was added?", still())
        self.nar("Because bits are only ever turned on, never off.", still())
        self.nar("We tested that on real streams, and in all the measured filters not one added user was missed.", FadeIn(t1))
        self.nar("How often does the yes come out wrong?", still())
        self.nar("That is a formula, and we build it step by step.", still())

    def sc15_bloom_derive1(self):
        title = ttl("How full is the filter?")
        tag = lab("textbook result, derived here", 22, GOLD_E).to_corner(DR, buff=0.5)
        bit = Square(0.9, color=PUR, stroke_width=3).set_fill(PUR, 0.1).shift(LEFT * 5.0 + UP * 1.2)
        bl = lab("one particular bit, out of m", 22, GREY_B).next_to(bit, DOWN, buff=0.15)
        f1 = M(r"1-\frac{1}{m}", 40, col=WHITE).shift(LEFT * 1.0 + UP * 1.6)
        n1 = lab("one hash misses my bit", 22, GREY_B).next_to(f1, DOWN, buff=0.1)
        f2 = M(r"\left(1-\frac{1}{m}\right)^{kn}", 40, col=WHITE).shift(RIGHT * 3.2 + UP * 1.6)
        n2 = lab("k n hashes in total, all miss", 22, GREY_B).next_to(f2, DOWN, buff=0.1)
        f3 = M(r"\approx e^{-kn/m}", 40, col=GLD).shift(RIGHT * 3.2 + DOWN * 0.1)
        n3 = lab("because (1 - 1/m) to the power m is about 1/e", 22, GREY_B).next_to(f3, DOWN, buff=0.1)
        f4 = M(r"P(\text{bit is one})=1-e^{-kn/m}", 42, col=GRNc).shift(DOWN * 2.0)
        ex = MEAS["bloom"]["best_k_by_ratio"][4]
        n4 = lab("check: 10 bits per key, k 7: about %.0f%% of bits set, measured %.1f%%" % (100 * (1 - math.exp(-7 / 10)), 100 * ex["fraction_bits_set"]), 22, WHITE).shift(DOWN * 3.0)
        self.nar("To know how often the filter lies, we first need to know how full it is.", [FadeIn(title), FadeIn(tag)])
        self.nar("Pick one particular bit out of the m bits.", [FadeIn(bit), FadeIn(bl)])
        self.nar("One hash function lands on a random bit, so it misses ours with chance one minus one over m.", [FadeIn(f1), FadeIn(n1)])
        self.nar("We add n keys, each using k hashes, which is k times n hashes in total.", [FadeIn(f2), FadeIn(n2)])
        self.nar("For our bit to stay zero, all of them must miss it, so we multiply the chances, which gives a power of k n.", Indicate(f2, color=GLD))
        self.nar("A standard limit says one minus one over m, raised to the power m, is close to one over e, when m is large.", [FadeIn(f3), FadeIn(n3)])
        self.nar("So the chance of staying zero is about e to the minus k n over m.", Indicate(f3, color=GLD))
        self.nar("And the chance that the bit is one is one minus that.", FadeIn(f4))
        self.nar("With ten bits per key and seven hashes, about half of all bits should be one, and the measured filter agrees.", FadeIn(n4))

    def sc16_bloom_derive2(self):
        title = ttl("The false positive rate, and the best k")
        tag = lab("textbook result, derived here", 22, GOLD_E).to_corner(DR, buff=0.5)
        f1 = M(r"f=\left(1-e^{-kn/m}\right)^{k}", 42, col=GLD).shift(UP * 2.0)
        n1 = lab("a false positive needs all k bits to be one", 22, GREY_B).move_to(np.array([0, 1.35, 0]))
        f2 = M(r"p=e^{-kn/m}", 38, col=PUR).shift(LEFT * 4.2 + UP * 0.6)
        f3 = M(r"k=-\frac{m}{n}\ln p", 38, col=WHITE).shift(LEFT * 0.2 + UP * 0.6)
        f4 = M(r"\ln f=-\frac{m}{n}\,\ln p\,\ln(1-p)", 38, col=WHITE).shift(DOWN * 0.7)
        n4 = lab("the same if p and 1 - p swap places", 22, GREY_B).next_to(f4, DOWN, buff=0.1)
        f5 = M(r"p=\tfrac12\;\Rightarrow\;k=\frac{m}{n}\ln 2", 40, col=GRNc).shift(DOWN * 1.9)
        f6 = M(r"f=2^{-k}\approx 0.6185^{\,m/n}", 40, col=GRNc).shift(DOWN * 2.9)
        self.nar("A false positive happens when all k of the key's bits are one by chance.", [FadeIn(title), FadeIn(tag), FadeIn(f1)])
        self.nar("Each bit is one with chance one minus e to the minus k n over m.", FadeIn(n1))
        self.nar("We need k of them to be one, so the rate f is that chance to the power k.", still())
        self.nar("This is the formula we will test against measurements in a moment.", Indicate(f1, color=GLD))
        self.nar("Give the chance of a zero bit a short name, p.", FadeIn(f2))
        self.nar("Solving that for k gives k equals minus m over n, times the natural logarithm of p.", FadeIn(f3))
        self.nar("Put that into f and take logarithms, and f depends on p only through p times one minus p, in the logarithm.", FadeIn(f4))
        self.nar("That expression is the same if p and one minus p swap places, so it has its extreme exactly at one half.", FadeIn(n4))
        self.nar("So the best filter has half its bits set, which means k equals m over n times the natural log of two.", FadeIn(f5))
        self.nar("Then each of the k bits is a coin flip, so f is two to the minus k.", FadeIn(f6))
        self.nar("That is about zero point six one eight five, raised to the number of bits per key.", still())
        self.nar("More hashes check more bits, but they also fill the array, and the best k balances the two.", still())

    def sc17_bloom_k(self):
        title = ttl("Measured: false positives against k")
        rows = MEAS["bloom"]["k_sweep_at_8_bits_per_item"]
        ax = Axes(x_range=[0, 13, 1], y_range=[0, 12, 2], x_length=7.5, y_length=3.6, axis_config={"include_numbers": True, "font_size": 20, "color": GREY_B}, tips=False).shift(LEFT * 1.8 + DOWN * 0.3)
        th = VMobject(color=GLD, stroke_width=4).set_points_smoothly([ax.c2p(r["k"], r["theory_fp_pct"]) for r in rows])
        ms = VGroup(*[Dot(ax.c2p(r["k"], r["measured_fp_pct"]), radius=0.09, color=BLUEc) for r in rows])
        xl = lab("k, number of hashes", 22, GREY_B).next_to(ax, DOWN, buff=0.15)
        yl = lab("false positives, percent", 22, GREY_B).next_to(ax, UP, buff=0.1).shift(LEFT * 1.8)
        key = VGroup(lab("measured", 22, BLUEc), lab("formula", 22, GLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(RIGHT * 4.6 + UP * 2.0)
        best = min(rows, key=lambda r: r["measured_fp_pct"])
        bd = Dot(ax.c2p(best["k"], best["measured_fp_pct"]), radius=0.17, color=GRNc)
        info = VGroup(lab("5,000 users, 8 bits per key", 22, WHITE), lab("100,000 unseen keys tried", 22, WHITE), lab("k = 1: %.1f%% wrong" % rows[0]["measured_fp_pct"], 22, REDc), lab("k = %d: %.2f%% wrong, the lowest" % (best["k"], best["measured_fp_pct"]), 22, GRNc), lab("k = 12: %.1f%% wrong" % rows[11]["measured_fp_pct"], 22, REDc)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(np.array([4.3, -0.6, 0]))
        fm = lab("formula says k = 8 x 0.693 = 5.5, so 5 or 6", 24, GLD).shift(DOWN * 3.2 + LEFT * 2.5)
        self.nar("Here is the formula against reality, for a filter with eight bits per key.", [FadeIn(title), Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("The gold curve is the formula, and the blue dots are what we measured with a hundred thousand keys that were never added.", [Create(th), FadeIn(key)])
        self.nar("We varied k from one to twelve, with the filter size fixed.", cont(LaggedStart(*[FadeIn(d) for d in ms], lag_ratio=0.1), 3.0))
        self.nar("With one hash, about twelve percent of the answers were wrong.", FadeIn(info[2]))
        self.nar("Adding hashes helps at first, because a false yes now needs several coincidences.", still())
        self.nar("The lowest measured rate is 2.1 percent, at k equal to 6.", [FadeIn(bd), FadeIn(info[3])])
        self.nar("Past that point the filter fills up, and the rate climbs again, to 5 percent at twelve hashes.", FadeIn(info[4]))
        self.nar("The rule k equals m over n times the log of two predicts five and a half, and the best measured k is six.", FadeIn(fm))
        self.nar("Both the shape and the best value of k were confirmed by our own code.", FadeIn(VGroup(info[0], info[1])))

    def sc18_bloom_size(self):
        title = ttl("Measured: how many bits per key?")
        rows = MEAS["bloom"]["best_k_by_ratio"]
        hdr = VGroup(*[lab(t, 22, GREY_B) for t in ["bits per key", "best k", "bytes", "measured wrong", "formula"]])
        xs = [-5.2, -2.9, -0.9, 1.7, 4.6]
        for h_, x in zip(hdr, xs):
            h_.move_to(np.array([x, 2.3, 0]))
        trs = VGroup()
        for i, r in enumerate(rows):
            y = 1.6 - 0.55 * i
            cells = [str(r["bits_per_item"]), str(r["best_k"]), format(r["bytes"], ","), "%.2f%%" % r["measured_fp_pct"], "%.2f%%" % r["theory_fp_pct"]]
            rr = VGroup(*[lab(c, 24, WHITE if j < 3 else (BLUEc if j == 3 else GLD)).move_to(np.array([xs[j], y, 0])) for j, c in enumerate(cells)])
            trs.add(rr)
        h10 = rows[4]
        note = lab("every row: zero missed users. n = 5,000.", 24, GRNc).shift(DOWN * 2.8)
        s10 = lab("10 bits per key: %s bytes against %s for the Python set" % (format(h10["bytes"], ","), format(MEAS["bloom"]["stream_seen_before"]["python_set_bytes"], ",")), 24, GLD).shift(DOWN * 3.4)
        self.nar("How big should the filter be?", FadeIn(title))
        self.nar("We measured seven sizes, each with its best k.", FadeIn(hdr))
        self.nar("With two bits per key, nearly forty percent of the unseen keys were wrongly accepted.", FadeIn(trs[0]))
        self.nar("Four bits per key brings that to about fifteen percent, and six bits to under six.", [FadeIn(trs[1]), FadeIn(trs[2])])
        self.nar("Eight bits give about two percent.", FadeIn(trs[3]))
        self.nar("Ten bits give under one percent, and the filter takes only 6,250 bytes.", FadeIn(trs[4]))
        self.nar("Twelve and sixteen bits give a third of a percent and about five hundredths of a percent.", [FadeIn(trs[5]), FadeIn(trs[6])])
        self.nar("Nobody was ever missed, in any of the seven filters.", FadeIn(note))
        self.nar("For comparison, the Python set object for the same users was over eighty times larger than the ten bit filter.", FadeIn(s10))

    def sc19_bloom_use(self):
        title = ttl("Use: is this a new user?")
        st = MEAS["bloom"]["stream_seen_before"]
        ev_row = VGroup(*[Dot(radius=0.11, color=BLUEc) for _ in range(8)]).arrange(RIGHT, buff=0.3).shift(LEFT * 4.5 + UP * 1.5)
        gate = node("Bloom filter", "chip", PUR, w=2.6, h=1.6, fs=22).shift(UP * 1.5)
        newb = card("new user", GRNc, w=2.4, h=0.8, fs=22).shift(RIGHT * 4.4 + UP * 2.3)
        oldb = card("seen before", GREY_B, w=2.4, h=0.8, fs=22).shift(RIGHT * 4.4 + UP * 0.8)
        a1 = arrow_c(ev_row.get_right(), gate.get_left(), GREY_B, 3, 0.2)
        a2 = arrow_c(gate.get_right() + UP * 0.3, newb.get_left(), GRNc, 3, 0.2)
        a3 = arrow_c(gate.get_right() + DOWN * 0.3, oldb.get_left(), GREY_B, 3, 0.2)
        res = VGroup(
            lab("first-time users: %s" % format(st["first_time_users"], ","), 24, WHITE),
            lab("called seen by mistake: %d, which is %.2f%%" % (st["first_timers_wrongly_called_seen"], st["wrongly_seen_pct"]), 24, GLD),
            lab("repeat events: %s, missed: %d" % (format(st["repeat_events"], ","), st["repeats_missed"]), 24, GRNc),
            lab("filter: %s bytes (10 bits per user, k = %d)" % (format(st["filter_bytes"], ","), st["k"]), 24, PUR),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 1.0 + LEFT * 2.5)
        m_, k_, n2 = 50000, 7, 10000
        f2 = (1 - math.exp(-k_ * n2 / m_)) ** k_
        wn = lab("formula, not measured: if n doubles to %s, the rate becomes %.0f%%" % (format(n2, ","), 100 * f2), 24, REDc).shift(DOWN * 2.8)
        self.nar("Here is the use case we care about, a filter that asks of every event, have we seen this user before?", [FadeIn(title), FadeIn(ev_row), FadeIn(gate), Create(a1)])
        self.nar("We ran all hundred thousand events through a filter with ten bits per user.", cont(LaggedStart(*[ev_row[i].animate.shift(RIGHT * 0.3) for i in range(8)], lag_ratio=0.1), 2.0))
        self.nar("For each event we first ask the filter, and then add the user.", [Create(a2), Create(a3), FadeIn(newb), FadeIn(oldb)])
        self.nar("Our exact twin knew the truth: 5,000 users appeared for the first time.", FadeIn(res[0]))
        self.nar("The filter wrongly called 8 of them seen before, which is 0.16 percent.", FadeIn(res[1]))
        self.nar("It was lower than the formula's rate because the filter starts empty and fills up as users arrive.", still())
        self.nar("Among the ninety five thousand repeat events, the filter missed none, which is the no-false-negative promise at work.", FadeIn(res[2]))
        self.nar("All that for 6,250 bytes.", FadeIn(res[3]))
        self.nar("One warning: the filter must be sized for the number of keys it will hold at the end.", still())
        self.nar("If the user count doubled, the same filter would be wrong far more often, by the formula.", FadeIn(wn))
