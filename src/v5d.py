from v5a import *
import math


def stack(parts, cols, x, y0, scale, w=1.4):
    g = VGroup()
    y = y0
    for v, c in zip(parts, cols):
        h = v * scale
        r = Rectangle(width=w, height=max(h, 0.01), color=c, stroke_width=1).set_fill(c, 0.85)
        r.move_to(np.array([x, y + h / 2, 0]))
        g.add(r)
        y += h
    return g


class Wd:
    def sc21_formula_vs_grid(self):
        title = ttl("Does the formula agree with a search?")
        F = MEAS["formula_vs_grid"]
        H = MEAS["tuned_on_first_half"]
        seeds = MEAS["five_other_seeds"]
        grid = Text("grid search: try 1,800 thresholds and keep the cheapest", font_size=24, color=WHITE).shift(UP * 2.2)
        c1 = card("search: %.3f, cost %s" % (F["grid_best_threshold"], comma(F["grid_best_cost"])), BLUEc, w=5.2, h=0.8, fs=24).shift(LEFT * 3.2 + UP * 1.0)
        c2 = card("formula: %.4f, cost %s" % (F["formula_threshold"], comma(F["formula_cost"])), GRNc, w=5.4, h=0.8, fs=24).shift(RIGHT * 3.2 + UP * 1.0)
        gap = Text("extra cost of the formula: %.2f percent" % F["formula_extra_cost_pct"], font_size=28, color=GLD).shift(UP * 0.0)
        xs = [0.0] + [s["formula_extra_pct"] for s in seeds]
        names = ["this run"] + ["seed %d" % s["seed"] for s in seeds]
        vals = [F["formula_extra_cost_pct"]] + [s["formula_extra_pct"] for s in seeds]
        bars = bars_from(vals, GRNc, 6.4, 1.0, np.array([-5.8, -3.1, 0]), vmax=2.0)
        labs = VGroup(*[Text(n, font_size=20, color=GREY_B).move_to(np.array([-5.8 + 6.4 / 6 * (i + 0.5), -3.3, 0])) for i, n in enumerate(names)])
        vl = VGroup(*[Text("%.2f" % v, font_size=20, color=WHITE).next_to(bars[i], UP, buff=0.05) for i, v in enumerate(vals)])
        cap = Text("extra cost of the formula, percent,\nin six different simulated worlds", font_size=20, color=GREY_B).move_to(np.array([3.6, -2.7, 0]))
        spread = [s["grid_best_threshold"] for s in seeds]
        sp = Text("search's best threshold: %.3f to %.3f" % (min(spread), max(spread)), font_size=20, color=GOLD_E).move_to(np.array([3.6, -1.8, 0]))
        hl = Text("tuned on the first half, tested on the second: %s against %s for the formula" % (comma(H["second_half_cost_with_tuned"]), comma(H["second_half_cost_with_formula"])), font_size=22, color=WHITE).shift(DOWN * 0.8)
        self.nar("The formula predicts a threshold, so let us ask whether a plain search over thresholds finds something different.", [FadeIn(title), FadeIn(grid)])
        self.nar("The search tries every threshold in small steps, computes the cost of each, and keeps the cheapest.", FadeIn(c1))
        self.nar("The formula needs no search, only the prices.", FadeIn(c2))
        self.nar("The search found a slightly lower threshold, and the formula costs only about one and a third percent more.", FadeIn(gap))
        self.nar("One run could be luck, so we repeated everything in five other simulated worlds, each with a different random seed.", [FadeIn(bars), FadeIn(labs), FadeIn(vl), FadeIn(cap)])
        self.nar("In all six worlds the formula was within about one and a third percent of the cheapest threshold found.", Indicate(bars, color=GLD))
        self.nar("The search is not the truth either, because its best threshold wanders from one world to the next.", FadeIn(sp))
        self.nar("We also tuned the threshold on the first half of the events and tested it on the second, to avoid fooling ourselves.", FadeIn(hl))
        self.nar("The tuned threshold and the formula cost the same on the unseen half, so the formula gives up almost nothing.", Indicate(hl, color=GLD))
        self.nar("So yes, they agree, and the formula is far cheaper to use, because it needs no labels to find the threshold.", still())

    def sc22_helper_run(self):
        title = ttl("Measured: sending the middle band to the helper")
        M = MEAS["main_helper_case"]
        P = MEAS["main_helper_cost_parts"]
        T = MEAS["three_counts_at_formula_threshold"]
        scale = 3.3 / MEAS["no_helper_cost"]
        b1 = stack([T["cost_of_misses"], T["cost_of_alarms"]], [REDc, GLD], -3.6, -2.3, scale)
        b2 = stack([P["misses"], P["alarms"], P["calls"]], [REDc, GLD, PUR], -0.8, -2.3, scale)
        base = Line(LEFT * 5.0 + DOWN * 2.3, RIGHT * 0.8 + DOWN * 2.3, color=GREY_B)
        n1 = Text("no helper", font_size=22, color=WHITE).move_to(np.array([-3.6, -2.65, 0]))
        n2 = Text("with the band", font_size=22, color=WHITE).move_to(np.array([-0.8, -2.65, 0]))
        t1 = Text(comma(MEAS["no_helper_cost"]), font_size=24, color=WHITE).next_to(b1, UP, buff=0.1)
        t2 = Text(comma(M["cost_with_band"]), font_size=24, color=WHITE).next_to(b2, UP, buff=0.1)
        l1 = Text("misses", font_size=20, color=REDc).next_to(b2[0], RIGHT, buff=0.15)
        l2 = Text("wrong alerts", font_size=20, color=GLD).next_to(b2[1], RIGHT, buff=0.15)
        l3 = Text("helper calls", font_size=20, color=PUR).next_to(b2[2], RIGHT, buff=0.15)
        dots = VGroup(*[Dot(radius=0.08, color=(PUR if i < 6 else GREY_B)) for i in range(100)]).arrange_in_grid(rows=10, cols=10, buff=0.2).shift(RIGHT * 4.6 + UP * 0.6)
        dl = Text("100 events: about %.0f asked" % M["share_asked_pct"], font_size=22, color=PUR).next_to(dots, UP, buff=0.2)
        sv = Text("cost falls by %.1f percent" % M["saving_pct"], font_size=26, color=GRNc).move_to(np.array([4.6, -1.5, 0]))
        cn = MEAS["main_helper_counts"]
        ct = Text("caught %s, wrong alerts %s, missed %s" % (comma(cn["caught"]), comma(cn["raised"]), comma(cn["missed"])), font_size=22, color=WHITE).move_to(np.array([-1.0, -3.15, 0]))
        at = tag(ASSUME + "; helper is a STAND-IN, r = 0.95", corner=DL)
        self.nar("Now we switch the helper on, with the band we derived, for a stand-in helper that is right ninety five times in a hundred.", [FadeIn(title), FadeIn(base), FadeIn(at)])
        self.nar("This is the cost without any helper, split into misses in red and wrong alerts in gold.", [FadeIn(b1), FadeIn(n1), FadeIn(t1)])
        self.nar("Only events with a score inside the band, about six in every hundred, are sent to the helper.", FadeIn(dots))
        self.nar("The other ninety four are decided at once from the score alone.", FadeIn(dl))
        self.nar("With the band, the bar has a new purple piece, which is what we paid for the calls.", [FadeIn(b2), FadeIn(n2), FadeIn(t2)])
        self.nar("The calls cost about ten thousand, but the misses and the wrong alerts shrink by much more than that.", [FadeIn(l1), FadeIn(l2), FadeIn(l3)])
        self.nar("Misses fall from two hundred and ninety five to a hundred and seventy five, and wrong alerts from thirty six hundred to under eight hundred.", FadeIn(ct))
        self.nar("In total the cost falls by about a third.", FadeIn(sv))
        self.nar("In five other simulated worlds the saving was between twenty seven and thirty three percent, so this is not a lucky draw.", still())

    def sc23_helper_grid(self):
        title = ttl("When does the helper pay?")
        tab = MEAS["helper_table"]
        rs = [0.8, 0.9, 0.95, 0.99]
        cs = [0.2, 0.5, 1.0, 2.0, 5.0]
        cw, ch = 1.45, 0.78
        x0 = -2.9
        y0 = 1.5
        cells = VGroup()
        mx = max(r["saving_pct"] for r in tab)
        cmap = {}
        for r in tab:
            cmap[(r["r"], r["c_call"])] = r
        for i, r in enumerate(rs):
            for j, c in enumerate(cs):
                row = cmap[(r, c)]
                if row["band"] is None:
                    col = GREY_B
                    txt = "no band"
                    op = 0.1
                else:
                    col = PUR
                    txt = "%.1f%%" % row["saving_pct"]
                    op = 0.15 + 0.7 * row["saving_pct"] / mx
                rect = Rectangle(width=cw, height=ch, color=col, stroke_width=2).set_fill(col, op).move_to(np.array([x0 + j * cw, y0 - i * ch, 0]))
                tx = Text(txt, font_size=22, color=WHITE).move_to(rect)
                cells.add(VGroup(rect, tx))
        rl = VGroup(*[Text("r = %s" % r, font_size=22, color=GREY_B).move_to(np.array([x0 - 1.7, y0 - i * ch, 0])) for i, r in enumerate(rs)])
        cl = VGroup(*[Text("call %s" % c, font_size=22, color=GREY_B).move_to(np.array([x0 + j * cw, y0 + 0.7, 0])) for j, c in enumerate(cs)])
        cap = Text("saving against not asking, percent of total cost", font_size=22, color=GOLD_E).move_to(np.array([x0 + 2.9, y0 - 4 * ch - 0.1, 0]))
        at = tag(ASSUME + "; helper is a STAND-IN", corner=DL)
        side = VGroup(Text("a better helper saves more", font_size=22, color=GRNc), Text("a cheaper call saves more", font_size=22, color=GRNc), Text("if a call costs as much as a check, no band", font_size=22, color=REDc)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(np.array([2.3, -3.1, 0]))
        self.nar("The saving depends on two things we assumed, how often the helper is right, and what a call costs.", [FadeIn(title), FadeIn(rl), FadeIn(cl), FadeIn(at)])
        self.nar("So we ran the same replay for four helper strengths and five call prices, twenty cases in all.", LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.05))
        self.nar("Each cell shows how much total cost falls compared with not asking at all, using the band from the formula.", FadeIn(cap))
        self.nar("Move down the table to a better helper, and the saving grows, up to about three quarters for a helper that is almost always right and cheap.", Indicate(cells[15], color=GLD))
        self.nar("Move to the right, where calls are dearer, and the saving shrinks.", Indicate(cells[15:20], color=GLD))
        self.nar("A weak helper with an expensive call saves only a few percent, and it is hardly worth the trouble.", Indicate(cells[3], color=GLD))
        self.nar("At a call price of five, the same as a wrong alert, no helper pays for itself, and the band is empty.", Indicate(VGroup(cells[4], cells[9], cells[14], cells[19]), color=REDc))
        self.nar("In every case where a band exists, the formula's band beat not asking.", FadeIn(side[0:2]))
        self.nar("Where the helper is weak or dear, the engine should simply not use it, and the formula tells us so before we spend anything.", FadeIn(side[2]))

    def sc24_ask_everything(self):
        title = ttl("Why not ask about every event?")
        M = MEAS["main_helper_case"]
        n = MEAS["stream"]["scored_events"]
        nh = MEAS["no_helper_cost"]
        allc = M["ask_everything_cost"]
        scale = 3.2 / allc
        b1 = stack([nh], [BLUEc], -5.0, -2.4, scale, 1.6)
        b2 = stack([M["cost_with_band"]], [PUR], -3.0, -2.4, scale, 1.6)
        b3 = stack([n * 1.0, allc - n * 1.0], [PUR, REDc], -1.0, -2.4, scale, 1.6)
        base = Line(LEFT * 6.0 + DOWN * 2.4, RIGHT * 0.0 + DOWN * 2.4, color=GREY_B)
        n1 = Text("no helper", font_size=22, color=WHITE).move_to(np.array([-5.0, -2.75, 0]))
        n2 = Text("band", font_size=22, color=WHITE).move_to(np.array([-3.0, -2.75, 0]))
        n3 = Text("ask every event", font_size=22, color=WHITE).move_to(np.array([-1.0, -2.75, 0]))
        t1 = Text(comma(nh), font_size=22, color=WHITE).next_to(b1, UP, buff=0.1)
        t2 = Text(comma(M["cost_with_band"]), font_size=22, color=WHITE).next_to(b2, UP, buff=0.1)
        t3 = Text(comma(allc), font_size=22, color=WHITE).next_to(b3, UP, buff=0.1)
        calls = Text("%s calls" % comma(n), font_size=20, color=PUR).next_to(b3[0], RIGHT, buff=0.15)
        errs = Text("helper's wrong verdicts", font_size=20, color=REDc).next_to(b3[1], RIGHT, buff=0.15)
        pc = VGroup(Text("cost per correct decision", font_size=24, color=GLD), Text("no helper: %.4f" % MEAS["no_helper_cost_per_correct"], font_size=24, color=BLUEc), Text("band: %.4f" % M["cost_per_correct"], font_size=24, color=PUR), Text("ask every event: %.4f" % M["ask_everything_cost_per_correct"], font_size=24, color=REDc)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(np.array([4.4, -1.1, 0]))
        cheap = [r for r in MEAS["helper_table"] if r["r"] == 0.99 and r["c_call"] == 0.2][0]
        note = Text("even a 0.2 call with r = 0.99: ask-all %s, band %s" % (comma(cheap["ask_everything_cost"]), comma(cheap["cost_with_band"])), font_size=22, color=GOLD_E).shift(DOWN * 3.1)
        at = tag(ASSUME + "; STAND-IN helper", corner=DL)
        self.nar("In the first video we met a simpler plan, which is to ask the helper about every single event.", [FadeIn(title), FadeIn(base), FadeIn(at)])
        self.nar("Its cost is the number of events times the price of a call, plus whatever the helper gets wrong.", [FadeIn(b3), FadeIn(n3), FadeIn(t3), FadeIn(calls), FadeIn(errs)])
        self.nar("Here that comes to about two hundred and nine thousand, more than four times what we pay with no helper.", Indicate(b3, color=REDc))
        self.nar("The band approach is the purple bar in the middle, and it costs about thirty one thousand.", [FadeIn(b2), FadeIn(n2), FadeIn(t2)])
        self.nar("For reference, the plain score-only system is the blue bar, at about forty eight thousand.", [FadeIn(b1), FadeIn(n1), FadeIn(t1)])
        self.nar("We also compute the cost per correct decision, which is the total cost divided by the number of events handled right.", FadeIn(pc[0]))
        self.nar("It is about thirty one hundredths of a unit without a helper, twenty hundredths with the band, and a unit and a third when asking about everything.", FadeIn(pc[1:4]))
        self.nar("Asking about everything only wins when calls are almost free and the helper is nearly perfect.", FadeIn(note))
        self.nar("Even then the band is cheaper, because most events are so clear that no second opinion can change them.", Indicate(note, color=GOLD_E))

    def sc25_label_delay(self):
        title = ttl("What a long label delay costs")
        DT = MEAS["delay_stationary"]
        pick = [DT[0], DT[2], DT[3], DT[4]]
        cols = [GRNc, BLUEc, GLD, REDc]
        ax = axes([0, 10, 1], [0, 100000, 25000], 7.2, 3.4, LEFT * 1.8 + DOWN * 0.1)
        xl = Text("20,000-event blocks of the replay (10 blocks)", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.2)
        yl = Text("cost per block", font_size=22, color=GREY_B).next_to(ax, LEFT, buff=0.2).rotate(PI / 2)
        lines = []
        for d, c in zip(pick, cols):
            m = VMobject()
            m.set_points_as_corners([ax.c2p(i + 0.5, min(v, 100000)) for i, v in enumerate(d["block_costs_per_20000"])])
            m.set_stroke(c, 5)
            m.set_fill(opacity=0)
            lines.append(m)
        labs = VGroup(*[Text("D = %s s" % comma(d["delay_s"]), font_size=22, color=c) for d, c in zip(pick, cols)]).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(np.array([4.8, 1.6, 0]))
        warm = Text("untrained: alerts on everything, about 99,000 per block", font_size=22, color=REDc).move_to(np.array([-1.0, 2.6, 0]))
        flat = Text("afterwards all four lines sit near 4,500 to 7,000", font_size=22, color=WHITE).move_to(np.array([2.6, -2.7, 0]))
        Dd = MEAS["drift_threshold_tuned_before"]
        dr = Text("after a change in the stream: threshold tuned before costs %s, formula %s, best possible %s" % (comma(Dd["cost_after_with_old_threshold"]), comma(Dd["cost_after_with_formula"]), comma(Dd["cost_after_best_possible"])), font_size=20, color=GOLD_E).shift(DOWN * 3.15)
        at = tag(ASSUME, corner=DL)
        self.nar("Now the question we promised, which is how much a long label delay really hurts.", [FadeIn(title), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(at)])
        self.nar("We replayed the same stream with labels delayed by zero, ten minutes, one hour, and two hours.", FadeIn(labs))
        self.nar("The picture shows the cost in each block of twenty thousand events, using the formula's threshold throughout.", [Create(lines[0]), Create(lines[1])])
        self.nar("With a short delay the engine learns quickly, and the cost drops after the first block.", Indicate(lines[0], color=GRNc))
        self.nar("With a long delay it has no labels at all for a long while, so it stays untrained, and the cost stays near ninety nine thousand.", [Create(lines[2]), Create(lines[3]), FadeIn(warm)])
        self.nar("An untrained scorer says one half for everything, which is far above the threshold, so it alerts on every event.", still())
        self.nar("After the first labels arrive, all four lines fall to the same low level, and the delay no longer matters on a stream that never changes.", FadeIn(flat))
        self.nar("We then made the world change, by halving the size of the bad amounts halfway through, and ran the same tests.", still())
        self.nar("The threshold tuned before the change cost almost the same as the formula afterwards, so the threshold did not go stale.", FadeIn(dr))
        self.nar("The cost still rose after the change, but because bad events became harder to see, and not because of a wrong threshold or a delay.", still())
        self.nar("This is one gentle change and a fast learner, so do not read it as proof that delays are harmless in general.", still())

    def sc26_calib_why(self):
        title = ttl("The formula needs honest probabilities")
        d1 = VGroup(*[Dot(radius=0.09, color=(REDc if i < 5 else BLUEc)) for i in range(100)]).arrange_in_grid(rows=10, cols=10, buff=0.18).shift(LEFT * 4.0 + DOWN * 0.1)
        d2 = VGroup(*[Dot(radius=0.09, color=(REDc if i < 1 else BLUEc)) for i in range(100)]).arrange_in_grid(rows=10, cols=10, buff=0.18).shift(RIGHT * 2.2 + DOWN * 0.1)
        h1 = Text("100 events scored 5%", font_size=24, color=WHITE).next_to(d1, UP, buff=0.25)
        h2 = Text("100 events scored 5%", font_size=24, color=WHITE).next_to(d2, UP, buff=0.25)
        g1 = Text("5 bad: calibrated", font_size=24, color=GRNc).next_to(d1, DOWN, buff=0.25)
        g2 = Text("1 bad: overconfident", font_size=24, color=REDc).next_to(d2, DOWN, buff=0.25)
        ill = tag("illustration: made-up counts")
        rule = Text("a score is calibrated when, among events scored p, about p of them are bad", font_size=24, color=GLD).shift(DOWN * 3.2)
        q = Text("why might ours be off? we gave bad events 10 times the weight", font_size=24, color=GOLD_E).shift(DOWN * 3.2)
        self.nar("Our derivation used p as a real chance, and that is a promise the scorer must keep.", [FadeIn(title)])
        self.nar("Take a hundred events that all received a score of five percent.", [FadeIn(d1), FadeIn(h1)])
        self.nar("If the scorer is calibrated, about five of them will be bad.", [Indicate(d1[0:5], color=REDc), FadeIn(g1)])
        self.nar("A different scorer might also give five percent, but only one of its hundred events is bad, so it is overconfident.", [FadeIn(d2), FadeIn(h2), FadeIn(g2), FadeIn(ill)])
        self.nar("We check this with a reliability table, which sorts events into score bins and compares the average score with the real share of bad events.", FadeIn(rule))
        self.nar("The check needs no model inside, only scores and true labels, so we can run it on anything.", still())
        self.nar("Our scorer has a good reason to be off, because we trained it with a class weight of ten on the bad events.", [FadeOut(rule), FadeIn(q)])
        self.nar("Weighting tells the learner that a miss is worse than a false alarm, and that is useful for learning, but it inflates every probability.", still())
        self.nar("So we should expect probabilities that are too high, and we measure by how much.", still())

    def sc27_calib_measure(self):
        title = ttl("Measured: is our scorer calibrated?")
        R = MEAS["reliability_raw"]
        C = MEAS["reliability_corrected"]
        ax = axes([0, 4.2, 1], [0, 5, 1], 5.2, 4.0, LEFT * 2.3 + DOWN * 0.2)
        xl = Text("average score in bin (log scale)", font_size=20, color=GREY_B).next_to(ax, DOWN, buff=0.2)
        yl = Text("real share bad (log scale)", font_size=20, color=GREY_B).next_to(ax, LEFT, buff=0.2).rotate(PI / 2)
        diag = Line(ax.c2p(0, 0.8), ax.c2p(4.2, 5.0), color=GREY_B, stroke_width=3)
        dl = Text("calibrated", font_size=22, color=GREY_B).move_to(ax.c2p(1.2, 3.0))

        def pts(bins, col):
            g = VGroup()
            for b in bins:
                if b["n"] > 0 and b["rate"] > 0:
                    g.add(Dot(ax.c2p(math.log10(b["mean_p"]) + 4.2, max(math.log10(b["rate"]), -5) + 5), radius=0.1, color=col))
            return g

        pr = pts(R, REDc)
        pc = pts(C, GRNc)
        lr = Text("as trained", font_size=22, color=REDc).move_to(ax.c2p(3.3, 1.6))
        lc = Text("after the fix", font_size=22, color=GRNc).move_to(ax.c2p(1.0, 4.2))
        MI = MEAS["miscalibration"]
        t1 = Text("average score %.2f%%, real rate %.2f%%" % (100 * MI["mean_raw_p"], 100 * MI["true_rate"]), font_size=22, color=REDc).move_to(np.array([3.4, 1.8, 0]))
        eq1 = MP(["\\text{odds}", "=", r"\frac{p}{1-p}"], 30).move_to(np.array([3.4, 0.7, 0]))
        eq2 = MP([r"\text{odds}_{\text{true}}", "=", r"\frac{\text{odds}_{\text{trained}}}{10}"], 30, col=GLD).move_to(np.array([3.4, -0.5, 0]))
        eq3 = MP([r"p_{\text{fixed}}", "=", r"\frac{p}{p+10\,(1-p)}"], 30, col=GRNc).move_to(np.array([3.4, -1.7, 0]))
        t2 = Text("after: average %.2f%%, gap %.4f instead of %.4f" % (100 * MI["mean_corrected_p"], MI["gap_corrected"], MI["gap_raw"]), font_size=22, color=GRNc).move_to(np.array([3.4, -2.8, 0]))
        self.nar("Here is the reliability check, measured on our hundred and sixty thousand replayed events.", [FadeIn(title), Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("Each dot is one score bin, and a calibrated scorer has all its dots on the grey diagonal.", [Create(diag), FadeIn(dl)])
        self.nar("The red dots are the scores as the scorer learned them, and every one sits far below the diagonal.", [FadeIn(pr), FadeIn(lr)])
        self.nar("Overall the average score was three and a half percent, while the real share of bad events was a little over one percent.", FadeIn(t1))
        self.nar("The fix follows from the weight, because weighting bad events by ten multiplies the odds by ten.", Write(eq1))
        self.nar("Odds are the chance of bad divided by the chance of normal, so to undo the weight we divide the odds by ten.", Write(eq2))
        self.nar("Solving for p gives the green formula, and we tested that it divides the odds exactly.", Write(eq3))
        self.nar("The green dots, after the fix, lie close to the diagonal across the whole range.", [FadeIn(pc), FadeIn(lc)])
        self.nar("The average gap between score and real rate fell by a factor of about forty, from two and a half points to about six hundredths of a point.", FadeIn(t2))
