from v3a import *


class Wd:
    def sc20_dd_why(self):
        title = ttl("Quantile sketch: how large is large?")
        dd = MEAS["ddsketch"]
        r = dd["rows"][0]["quantiles"]
        ln = NumberLine(x_range=[0, 600, 100], length=11.0, include_numbers=True, font_size=20, color=GREY_B).shift(UP * 0.8)
        mk = VGroup(*[Line(ln.n2p(x) + UP * 0.25, ln.n2p(x) + DOWN * 0.25, color=GLD, stroke_width=4) for x in [r["0.5"]["exact"], r["0.99"]["exact"], r["0.999"]["exact"]]])
        ml = VGroup(*[lab(t, 22, GLD).next_to(mk[i], UP, buff=0.15) for i, t in enumerate(["median %.1f" % r["0.5"]["exact"], "p99 %.1f" % r["0.99"]["exact"], "p99.9 %.1f" % r["0.999"]["exact"]])])
        ml[1].shift(UP * 0.5)
        ml[0].shift(LEFT * 0.0)
        eq = VGroup(*[Line(ln.n2p(x) + UP * 0.45, ln.n2p(x) + DOWN * 0.1, color=REDc, stroke_width=3) for x in range(0, 601, 10)])
        lg = VGroup(*[Line(ln.n2p(x) + DOWN * 0.45, ln.n2p(x) + DOWN * 0.95, color=GRNc, stroke_width=3) for x in [1.7 * 1.2 ** i for i in range(0, 30) if 1.7 * 1.2 ** i < 600]])
        l1 = lab("equal width: 10 per bucket", 22, REDc).shift(DOWN * 1.2 + LEFT * 3.5)
        l2 = lab("log spacing: each edge a fixed factor above the last", 22, GRNc).shift(DOWN * 1.9 + LEFT * 1.8)
        cap = lab("illustration: the green ticks use factor 1.2", 20, GOLD_E).shift(DOWN * 2.5 + LEFT * 3.0)
        want = lab("wanted: error proportional to the value, 1% of 20 is 0.2, 1% of 500 is 5", 24, WHITE).shift(DOWN * 3.1)
        self.nar("The third sketch answers a different question: how large is a large amount?", [FadeIn(title)])
        self.nar("In practice that means a percentile, such as the p99, the value that ninety nine percent of amounts stay below.", [Create(ln)])
        self.nar("The exact way is to keep every amount in a sorted list and read off the right position, so the memory grows with the stream.", still())
        self.nar("The median is 20.2, the p99 is 99.9, and the p99.9 is 264.1, as the exact twin found.", [FadeIn(mk), FadeIn(ml)])
        self.nar("A first idea is buckets of equal width, here ten units wide, drawn in red.", [FadeIn(eq), FadeIn(l1)])
        self.nar("Then the median lands in a bucket that can be off by five, which on a value of twenty is a quarter of the value.", still())
        self.nar("What we want is an error that scales with the value: one percent of twenty is 0.2, and one percent of five hundred is five.", FadeIn(want))
        self.nar("So buckets must be narrow for small values and wide for large ones.", still())
        self.nar("The natural way is to space the edges so that each is a fixed factor above the one before, which is a logarithmic scale.", [FadeIn(lg), FadeIn(l2), FadeIn(cap)])

    def sc21_dd_buckets(self):
        title = ttl("Bucket edges on a log scale")
        e = EX["ddsketch"]
        g1 = M(r"\gamma=\frac{1+\alpha}{1-\alpha}", 42, col=GLD)
        g2 = M(r"i=\left\lceil\frac{\ln x}{\ln\gamma}\right\rceil", 42, col=WHITE)
        g3 = M(r"\left(\gamma^{\,i-1},\ \gamma^{\,i}\right]", 42, col=GRNc)
        eqs = VGroup(g1, g2, g3).arrange(DOWN, buff=0.35, aligned_edge=LEFT).shift(LEFT * 4.2 + UP * 0.7)
        n1 = lab("alpha: the relative error we allow", 22, GREY_B).next_to(g1, RIGHT, buff=0.3)
        n2 = lab("the bucket number of value x", 22, GREY_B).next_to(g2, RIGHT, buff=0.3)
        n3 = lab("the values that land in bucket i", 22, GREY_B).next_to(g3, RIGHT, buff=0.3)
        ex = VGroup(lab("alpha = 0.1, so gamma = %.4f" % e["gamma"], 24, GLD), *[lab("amount %.1f goes to bucket %d" % (v["amount"], v["index"]), 22, WHITE) for v in e["values"][:3]]).arrange(DOWN, aligned_edge=LEFT, buff=0.14).shift(RIGHT * 4.0 + UP * 1.2)
        h5 = MEAS["ddsketch"]["hist_alpha5"]
        mx = max(h5["counts"])
        base_x = -6.0
        wbar = 12.0 / len(h5["counts"])
        hist = VGroup(*[Rectangle(width=wbar * 0.8, height=0.01 + 1.5 * c / mx, color=PUR, stroke_width=0).set_fill(PUR, 0.85).move_to(np.array([base_x + wbar * (i + 0.5), -3.0 + (0.01 + 1.5 * c / mx) / 2, 0])) for i, c in enumerate(h5["counts"])])
        grown = VGroup(*[Rectangle(width=wbar * 0.8, height=0.01, color=PUR, stroke_width=0).set_fill(PUR, 0.85).move_to(np.array([base_x + wbar * (i + 0.5), -3.0 + 0.005, 0])) for i in range(len(h5["counts"]))])
        hl = lab("all 100,000 amounts, alpha = 5%%: %d buckets, taller means more amounts" % len(h5["counts"]), 22, GREY_B).shift(DOWN * 1.2)
        self.nar("Pick a relative error alpha that we can live with, say five percent.", [FadeIn(title), FadeIn(g1), FadeIn(n1)])
        self.nar("From alpha we compute gamma, which is the ratio between neighbouring bucket edges.", Indicate(g1, color=GLD))
        self.nar("The edges are then gamma to the power of i, for whole numbers i, so each edge is gamma times the one before.", FadeIn(g3))
        self.nar("To find the bucket of a value x, we take its logarithm and divide by the logarithm of gamma, then round up.", [FadeIn(g2), FadeIn(n2)])
        self.nar("That whole number i is the bucket, and it covers the values just above gamma to the i minus one, up to gamma to the i.", FadeIn(n3))
        self.nar("A small example with alpha equal to ten percent gives a gamma of one point two two two two.", FadeIn(ex[0]))
        self.nar("Amount 7.8 goes to bucket 11, amount 12.8 to bucket 13, and amount 15.6 to bucket 14.", [FadeIn(ex[1]), FadeIn(ex[2]), FadeIn(ex[3])])
        self.nar("Here are all hundred thousand amounts of our stream, with alpha five percent, falling into their buckets.", [FadeIn(grown), FadeIn(hl)])
        self.nar("The bars grow as the amounts arrive, and the shape is the familiar lopsided hump of amounts.", cont(Transform(grown, hist), 4.0))
        self.nar("Only fifty nine buckets were used for a hundred thousand amounts.", still())

    def sc22_dd_guarantee(self):
        title = ttl("Why the error stays within alpha")
        tag = lab("textbook result, derived here", 22, GOLD_E).to_corner(DR, buff=0.5)
        ln = Line(LEFT * 5.0, RIGHT * 5.0, color=GREY_B, stroke_width=3).shift(UP * 1.4)
        lo = Dot(LEFT * 3.0 + UP * 1.4, radius=0.1, color=BLUEc)
        hi = Dot(RIGHT * 3.0 + UP * 1.4, radius=0.1, color=BLUEc)
        rep = Dot(UP * 1.4 + RIGHT * 0.3, radius=0.14, color=GLD)
        l_lo = M(r"\gamma^{i-1}", 34, col=BLUEc).next_to(lo, DOWN, buff=0.2)
        l_hi = M(r"\gamma^{i}", 34, col=BLUEc).next_to(hi, DOWN, buff=0.2)
        l_rep = M(r"\hat x_i=\frac{2\gamma^{i}}{\gamma+1}", 34, col=GLD).next_to(rep, UP, buff=0.25)
        top = M(r"\frac{\gamma^{i}-\hat x_i}{\gamma^{i}}=1-\frac{2}{\gamma+1}=\frac{\gamma-1}{\gamma+1}", 36, col=WHITE).shift(DOWN * 0.7)
        bot = M(r"\frac{\hat x_i-\gamma^{i-1}}{\gamma^{i-1}}=\frac{2\gamma}{\gamma+1}-1=\frac{\gamma-1}{\gamma+1}", 36, col=WHITE).shift(DOWN * 1.8)
        fin = M(r"\frac{\gamma-1}{\gamma+1}=\alpha\quad\text{when}\quad\gamma=\frac{1+\alpha}{1-\alpha}", 38, col=GRNc).shift(DOWN * 2.9)
        ex = EX["ddsketch"]
        self.nar("Each bucket is an interval, and the sketch must answer with one number for the whole interval.", [FadeIn(title), FadeIn(tag), Create(ln), FadeIn(lo), FadeIn(hi), FadeIn(l_lo), FadeIn(l_hi)])
        self.nar("We choose the answer so that the worst relative error at both ends is the same, which puts it a little below the middle of the bucket.", [FadeIn(rep), FadeIn(l_rep)])
        self.nar("The value is two gamma to the i, divided by gamma plus one.", Indicate(l_rep, color=GLD))
        self.nar("Check the top end first, where the true value is gamma to the i.", Write(top))
        self.nar("The relative gap simplifies to gamma minus one, over gamma plus one.", still())
        self.nar("Now the bottom end, where the true value is gamma to the i minus one.", Write(bot))
        self.nar("A value in the middle of the bucket has a smaller gap, so the gap is largest at the two ends, and that is the case we checked.", still())
        self.nar("Finally put in our gamma, and the fraction collapses to alpha.", Write(fin))
        self.nar("That is the guarantee: whatever the bucket, the answer is within alpha of every value that fell into it.", Indicate(fin, color=GRNc))
        self.nar("For the small example, amount 10.2 was answered as 10.00, a gap of about 2 percent, inside the allowed ten.", still())

    def sc23_dd_query(self):
        title = ttl("Reading a percentile")
        e = EX["ddsketch"]
        keys = sorted(int(k) for k in e["counts"])
        bars_ = VGroup()
        for i, k in enumerate(keys):
            c = e["counts"][str(k)]
            r = Rectangle(width=0.9, height=0.6 * c, color=PUR, stroke_width=2).set_fill(PUR, 0.5)
            bars_.add(r)
        bars_.arrange(RIGHT, buff=0.1, aligned_edge=DOWN).shift(LEFT * 1.0 + UP * 0.5)
        kl = VGroup(*[lab(str(k), 22, GREY_B).next_to(bars_[i], DOWN, buff=0.1) for i, k in enumerate(keys)])
        cl = VGroup(*[lab(str(e["counts"][str(k)]), 22, WHITE).move_to(bars_[i]) for i, k in enumerate(keys)])
        hd = lab("ten amounts, bucket numbers below, counts inside", 22, GREY_B).shift(UP * 2.4)
        run = lab("running total: 1, 3, 4, 6, ...", 24, GLD).shift(DOWN * 1.5 + LEFT * 3.5)
        rank = lab("p50 of 10 values: rank int(0.5 x 9) = 4, the fifth value", 24, WHITE).shift(DOWN * 2.2 + LEFT * 2.0)
        stop = SurroundingRectangle(bars_[3], color=GLD, buff=0.08)
        a1 = lab("total passes 4 at bucket 14: answer %.2f, exact %.1f" % (e["p50_sketch"], e["p50_exact"]), 24, GRNc).shift(DOWN * 2.9 + LEFT * 1.5)
        rk9 = lab("p90: rank int(0.9 x 9) = 8, total passes 8 at bucket 17: answer %.2f, exact %.1f" % (e["p90_sketch"], e["p90_exact"]), 22, BLUEc).shift(DOWN * 3.4 + LEFT * 0.5)
        self.nar("To read a percentile, we first turn it into a rank, a position in the sorted list.", [FadeIn(title), FadeIn(hd)])
        self.nar("The sketch has no list, only counts per bucket, shown here for ten amounts.", [FadeIn(bars_), FadeIn(kl), FadeIn(cl)])
        self.nar("For the median of ten values, the rank is the integer part of one half times nine, which is four.", FadeIn(rank))
        self.nar("We walk through the buckets from the smallest, adding their counts into a running total.", FadeIn(run))
        self.nar("The first bucket where the total exceeds the rank is bucket 14.", Create(stop))
        self.nar("Its representative value is 14.94, and the exact median from the sorted list is 15.2.", FadeIn(a1))
        self.nar("The same walk for the ninetieth percentile stops at bucket 17.", [FadeOut(stop), Create(SurroundingRectangle(bars_[5], color=BLUEc, buff=0.08)), FadeIn(rk9)])
        self.nar("Cost: one pass over the used buckets, which is at most a few hundred numbers, however many amounts came in.", still())

    def sc24_dd_measured(self):
        title = ttl("Measured: error at p50, p90 and p99")
        rows = MEAS["ddsketch"]["rows"]
        cols = [BLUEc, GRNc, PUR]
        base = np.array([-5.2, -2.3, 0.0])
        allbars = VGroup()
        labs = VGroup()
        vals = VGroup()
        grp = []
        for gi, r in enumerate(rows):
            vs = [r["quantiles"][q]["rel_error_pct"] for q in ["0.5", "0.9", "0.99"]]
            b = VGroup()
            for qi, v in enumerate(vs):
                h = 0.65 * v
                x = -5.2 + gi * 3.6 + qi * 0.8
                rc = Rectangle(width=0.6, height=h, color=cols[qi], stroke_width=0).set_fill(cols[qi], 0.85).move_to(np.array([x, -2.3 + h / 2, 0]))
                b.add(rc)
                vals.add(lab("%.1f" % v, 20, WHITE).next_to(rc, UP, buff=0.05))
            allbars.add(b)
            labs.add(lab("alpha %d%%" % r["alpha_pct"], 22, GREY_B).move_to(np.array([-5.2 + gi * 3.6 + 0.8, -2.65, 0])))
        lines = VGroup(*[DashedLine(np.array([-5.5 + gi * 3.6, -2.3 + 0.65 * r["alpha_pct"], 0]), np.array([-3.1 + gi * 3.6, -2.3 + 0.65 * r["alpha_pct"], 0]), color=GLD) for gi, r in enumerate(rows)])
        key = VGroup(lab("p50", 22, BLUEc), lab("p90", 22, GRNc), lab("p99", 22, PUR), lab("gold: the promise", 22, GLD)).arrange(RIGHT, buff=0.4).shift(UP * 2.6)
        info = VGroup(lab("relative error in percent, 100,000 amounts", 22, GREY_B), lab("worst of 999 quantiles: %.3f, %.3f, %.3f" % tuple(r["worst_rel_error_over_999_quantiles_pct"] for r in rows), 24, GRNc), lab("never above the promise", 24, GRNc)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        info.move_to(np.array([-2.2, 0.9, 0]))
        self.nar("We built the sketch with three values of alpha, one, two and five percent, and fed it all hundred thousand amounts.", [FadeIn(title), FadeIn(key)])
        self.nar("Then we asked for three percentiles, and compared each answer with the sorted list of the exact twin.", FadeIn(info[0]))
        self.nar("With alpha one percent, the errors were 0.29, 0.70 and 0.59 percent.", [FadeIn(allbars[0]), FadeIn(vals[0:3]), FadeIn(labs[0]), Create(lines[0])])
        self.nar("With two percent, they were 1.32, 1.74 and 1.63.", [FadeIn(allbars[1]), FadeIn(vals[3:6]), FadeIn(labs[1]), Create(lines[1])])
        self.nar("With five percent, they were 4.52, 4.99 and 4.96.", [FadeIn(allbars[2]), FadeIn(vals[6:9]), FadeIn(labs[2]), Create(lines[2])])
        self.nar("We did not stop at three quantiles: we checked 999 evenly spaced ones for each alpha.", FadeIn(info[1]))
        self.nar("The worst error found was just under alpha every time, so the bound is tight, and it was never broken.", FadeIn(info[2]))

    def sc25_dd_memory(self):
        title = ttl("Measured: memory, and a use")
        rows = MEAS["ddsketch"]["rows"]
        base = np.array([-5.5, -1.2, 0.0])
        vals = [r["buckets_used"] for r in rows]
        bs = bars(vals, col=PUR, width=1.1, gap=0.6, maxh=2.4, base=base)
        bl = VGroup(*[lab("alpha %d%%" % r["alpha_pct"], 20, GREY_B).next_to(bs[i], DOWN, buff=0.1) for i, r in enumerate(rows)])
        vl = VGroup(*[lab("%d" % v, 22, WHITE).next_to(bs[i], UP, buff=0.06) for i, v in enumerate(vals)])
        ex = lab("exact sorted list: 100,000 values", 24, REDc).shift(UP * 2.2 + LEFT * 3.5)
        hd = lab("buckets used", 22, GREY_B).shift(UP * 1.4 + LEFT * 3.5)
        rb = lab("buckets needed: set by the range, at most %d, %d, %d" % tuple(r["buckets_range_bound"] for r in rows), 22, GRNc).shift(DOWN * 2.1 + LEFT * 1.8)
        ap = MEAS["ddsketch"]["above_p99"]
        use = VGroup(
            lab("use: flag an amount above the sketch's p99", 24, GLD),
            lab("threshold %.2f, %d events flagged" % (ap["threshold"], ap["flagged"]), 22, WHITE),
            lab("%d of them were planted bad events" % ap["flagged_that_are_bad"], 22, WHITE),
            lab("precision %.1f%%, recall %.1f%%" % (ap["precision_pct"], ap["recall_pct"]), 24, GRNc),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(RIGHT * 3.0 + UP * 1.1)
        df = lab("precision: of those flagged, how many were bad. recall: of all bad, how many were flagged.", 20, GREY_B).shift(DOWN * 2.9)
        cm = lab("one number says amount alone is a clue, not an answer; the learner will combine clues", 22, GLD).shift(DOWN * 3.4)
        self.nar("How many buckets does the sketch use?", [FadeIn(title), FadeIn(ex), FadeIn(hd)])
        self.nar("We counted them for each alpha.", still())
        self.nar("At alpha one percent, two hundred seventy eight buckets held the hundred thousand amounts.", [FadeIn(bs[0]), FadeIn(bl[0]), FadeIn(vl[0])])
        self.nar("At two percent, a hundred forty three, and at five percent, fifty nine.", [FadeIn(bs[1]), FadeIn(bl[1]), FadeIn(vl[1]), FadeIn(bs[2]), FadeIn(bl[2]), FadeIn(vl[2])])
        self.nar("A looser promise buys a smaller sketch, which is the trade in every sketch we build.", still())
        self.nar("The number of buckets depends on the spread between the smallest and the largest value, not on how many values arrived.", FadeIn(rb))
        self.nar("Let us use it for the question that opened the scene, which amounts are unusually large?", FadeIn(use[0]))
        self.nar("We set the threshold at the sketch's p99, which was 100.49.", FadeIn(use[1]))
        self.nar("Of the 985 flagged amounts, 639 came from the bad events that the simulator planted.", FadeIn(use[2]))
        self.nar("Precision is the share of flagged events that were really bad, and recall is the share of bad events that were flagged.", FadeIn(df))
        self.nar("Here that is about sixty five percent and sixty one percent.", FadeIn(use[3]))
        self.nar("So a large amount is a useful clue, but only a clue, and the learner in the next video will weigh it with others.", FadeIn(cm))

    def sc26_merge(self):
        title = ttl("Sketches can be merged")
        mg = MEAS["merge"]
        a = EX["countmin"]["table"]
        cla, txa, ga = tbl(2, 4, 0.55, 0.45, [[1, 0, 2, 0], [0, 1, 1, 3]], PUR, 20)
        clb, txb, gb = tbl(2, 4, 0.55, 0.45, [[2, 1, 0, 1], [1, 0, 2, 0]], PUR, 20)
        clc, txc, gc = tbl(2, 4, 0.55, 0.45, [[3, 1, 2, 1], [1, 1, 3, 3]], GRNc, 20)
        ga.shift(LEFT * 5.0 + UP * 1.2)
        gb.shift(LEFT * 1.8 + UP * 1.2)
        gc.shift(RIGHT * 4.5 + UP * 1.2)
        plus = lab("+", 34, WHITE).move_to((ga.get_right() + gb.get_left()) / 2)
        eq = lab("=", 34, WHITE).move_to((gb.get_right() + gc.get_left()) / 2 + LEFT * 0.4 + RIGHT * 0.4)
        la = lab("first half of the stream", 20, GREY_B).next_to(ga, UP, buff=0.15)
        lb = lab("second half", 20, GREY_B).next_to(gb, UP, buff=0.15)
        lc = lab("merged: add cell by cell", 20, GRNc).next_to(gc, UP, buff=0.15)
        ill = lab("illustration: tiny tables", 20, GOLD_E).shift(UP * 2.5 + RIGHT * 4.5)
        rules = VGroup(lab("Count-Min: add the counters", 22, PUR), lab("Bloom filter: OR the bits", 22, PUR), lab("DDSketch: add the bucket counts", 22, PUR)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).shift(DOWN * 0.7 + LEFT * 3.5)
        res = VGroup(
            lab("measured on the two halves of 100,000 events:", 22, GREY_B),
            lab("Count-Min tables equal to the whole stream's: %s" % mg["countmin_tables_equal"], 22, GRNc),
            lab("Bloom bits equal: %s" % mg["bloom_bits_equal"], 22, GRNc),
            lab("DDSketch counts equal: %s, quantiles equal: %s" % (mg["ddsketch_counts_equal"], mg["ddsketch_quantiles_equal"]), 22, GRNc),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(DOWN * 1.0 + RIGHT * 2.2)
        need = lab("both parts must have the same shape and the same seeds, else merging is refused (tested)", 22, GLD).shift(DOWN * 3.1)
        self.nar("All three sketches share a useful property: two sketches built on different pieces of the stream can be merged.", [FadeIn(title)])
        self.nar("Take a Count-Min table built on the first half of the stream, and another built on the second half.", [FadeIn(ga), FadeIn(la), FadeIn(gb), FadeIn(lb), FadeIn(ill)])
        self.nar("Add them cell by cell, and the result is exactly the table we would have built from the whole stream.", [FadeIn(plus), FadeIn(eq), FadeIn(gc), FadeIn(lc)])
        self.nar("It works because every cell is a sum, and sums do not care how the events were split.", still())
        self.nar("For a Bloom filter, merging means taking the OR of the bits, since a bit is one if either part set it.", FadeIn(rules[1]))
        self.nar("For a DDSketch, merging adds the counts of equal buckets.", FadeIn(rules[2]))
        self.nar("And for Count-Min, as we said, it adds the counters.", FadeIn(rules[0]))
        self.nar("We tested this on the real stream, splitting a hundred thousand events in half.", FadeIn(res[0]))
        self.nar("The merged Count-Min table is identical to the table of the whole stream.", FadeIn(res[1]))
        self.nar("The merged Bloom filter has exactly the same bits.", FadeIn(res[2]))
        self.nar("The merged DDSketch has the same counts, and so gives the same percentiles.", FadeIn(res[3]))
        self.nar("The two parts must be built the same way, with equal sizes and seeds, and our code refuses to merge anything else.", FadeIn(need))
