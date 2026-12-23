from v5a import *
from v5d import stack
import math


class We:
    def sc28_calib_effect(self):
        title = ttl("What miscalibration does to the optimum")
        MI = MEAS["miscalibration"]
        F = MEAS["formula_vs_grid"]
        nh = MEAS["no_helper_cost"]
        vals = [F["formula_cost"], MI["formula_on_raw_cost"], MI["band_on_raw_cost"]]
        scale = 3.0 / max(vals)
        b1 = stack([vals[0]], [GRNc], -4.6, -2.3, scale, 1.5)
        b2 = stack([vals[1]], [REDc], -2.4, -2.3, scale, 1.5)
        b3 = stack([vals[2]], [PUR], -0.2, -2.3, scale, 1.5)
        base = Line(LEFT * 5.6 + DOWN * 2.3, RIGHT * 1.0 + DOWN * 2.3, color=GREY_B)
        n1 = Text("fixed p", font_size=22, color=WHITE).move_to(np.array([-4.6, -2.65, 0]))
        n2 = Text("raw p", font_size=22, color=WHITE).move_to(np.array([-2.4, -2.65, 0]))
        n3 = Text("raw p + band", font_size=22, color=WHITE).move_to(np.array([-0.2, -2.65, 0]))
        t1 = Text(comma(vals[0]), font_size=22, color=WHITE).next_to(b1, UP, buff=0.1)
        t2 = Text(comma(vals[1]), font_size=22, color=WHITE).next_to(b2, UP, buff=0.1)
        t3 = Text(comma(vals[2]), font_size=22, color=WHITE).next_to(b3, UP, buff=0.1)
        nl = Line(np.array([2.2, 1.5, 0]), np.array([6.0, 1.5, 0]), color=GREY_B, stroke_width=3)
        xa = 2.2 + 3.8 * (math.log10(0.0476) + 2.0) / 2.0
        xb = 2.2 + 3.8 * (math.log10(MI["best_threshold_on_raw"]) + 2.0) / 2.0
        da = Dot(np.array([xa, 1.5, 0]), radius=0.12, color=GRNc)
        db = Dot(np.array([xb, 1.5, 0]), radius=0.12, color=REDc)
        la = Text("formula 0.0476", font_size=20, color=GRNc).next_to(da, UP, buff=0.2).shift(LEFT * 0.3)
        lb = Text("best on raw: %.2f" % MI["best_threshold_on_raw"], font_size=20, color=REDc).next_to(db, UP, buff=0.2).shift(RIGHT * 0.2)
        hint = Text("the odds rule predicts %.3f" % MI["expected_raw_threshold_from_odds"], font_size=20, color=GOLD_E).next_to(nl, DOWN, buff=0.15)
        extra = Text("wrong alerts: %s on raw p, against %s" % (comma(MI["raised_with_formula_on_raw"]), comma(MEAS["three_counts_at_formula_threshold"]["raised"])), font_size=22, color=REDc).move_to(np.array([3.6, -0.3, 0]))
        shr = Text("band on raw p asks %.0f%% of events, not 6%%" % MI["band_on_raw_share_asked_pct"], font_size=22, color=PUR).move_to(np.array([3.6, -1.0, 0]))
        worse = Text("worse than not asking at all (%s)" % comma(F["formula_cost"]), font_size=22, color=PUR).move_to(np.array([3.6, -1.6, 0]))
        at = tag(ASSUME, corner=DL)
        self.nar("What happens if we apply the formula to scores that are not calibrated?", [FadeIn(title), FadeIn(base), FadeIn(at)])
        self.nar("This green bar is the formula's threshold on the fixed scores, which we already know.", [FadeIn(b1), FadeIn(n1), FadeIn(t1)])
        self.nar("This red bar is the same threshold, five percent, applied to the raw scores of the weighted learner.", [FadeIn(b2), FadeIn(n2), FadeIn(t2)])
        self.nar("The cost nearly doubles, because the raw scores are too high and we alert on far too many normal events.", FadeIn(extra))
        self.nar("The wrong alerts grow almost five times over, from about thirty seven hundred to about seventeen thousand.", Indicate(extra, color=REDc))
        self.nar("The optimum itself moved, and on the number line you can see where, since a search on the raw scores finds a threshold near thirty one percent.", [Create(nl), FadeIn(da), FadeIn(db), FadeIn(la), FadeIn(lb)])
        self.nar("That matches the odds rule, which says the old five percent turns into about thirty three percent for scores inflated tenfold in odds.", FadeIn(hint))
        self.nar("The helper band suffers even more, since it is built from probabilities, and on raw scores it sends about nineteen percent of events to the helper.", [FadeIn(b3), FadeIn(n3), FadeIn(t3), FadeIn(shr)])
        self.nar("That costs more than using no helper at all, so a helper on uncalibrated scores can make things worse.", FadeIn(worse))
        self.nar("So the rule is simple, check the reliability table first, repair the scores if needed, and only then trust the formulas.", still())

    def sc29_segments(self):
        title = ttl("Different thresholds for different groups")
        S = MEAS["segments"]
        ax = axes([-3, 0, 1], [0, 1, 1], 7.0, 0.1, LEFT * 1.5 + UP * 1.6)
        la = math.log10(S["threshold_big"])
        lb = math.log10(S["threshold_small"])
        pa = Dot(ax.c2p(la, 0), radius=0.14, color=REDc)
        pb = Dot(ax.c2p(lb, 0), radius=0.14, color=BLUEc)
        ta = Text("big accounts %.4f" % S["threshold_big"], font_size=22, color=REDc).next_to(pa, UP, buff=0.25).shift(LEFT * 0.4)
        tb = Text("everyone else %.4f" % S["threshold_small"], font_size=22, color=BLUEc).next_to(pb, UP, buff=0.25).shift(RIGHT * 0.9)
        rule = MP([r"t_{\text{big}}=\frac{5}{5+500}", ",", r"\quad t_{\text{rest}}=\frac{5}{5+100}"], 32).move_to(np.array([-1.5, 0.5, 0]))
        vals = [S["cost_one_threshold_formula_of_small"], S["cost_one_threshold_best_global"], S["cost_per_segment_thresholds"]]
        scale = 2.0 / max(vals)
        bs = [stack([v], [c], x, -2.5, scale, 1.3) for v, c, x in zip(vals, [REDc, GLD, GRNc], [-4.6, -2.6, -0.6])]
        names = ["one threshold\n(the rest's)", "one best\nthreshold", "one per\ngroup"]
        nl = VGroup(*[Text(nm, font_size=20, color=WHITE).move_to(np.array([x, -2.95, 0])) for nm, x in zip(names, [-4.6, -2.6, -0.6])])
        vl = VGroup(*[Text(comma(v), font_size=22, color=WHITE).next_to(bs[i], UP, buff=0.08) for i, v in enumerate(vals)])
        info = Text("big accounts: user id below 500\n(%s of %s events)" % (comma(S["big_events"]), comma(MEAS["stream"]["scored_events"])), font_size=22, color=GOLD_E).move_to(np.array([3.8, -0.2, 0]))
        info2 = Text("assumed: a miss costs 500 there,\n100 elsewhere", font_size=22, color=GOLD_E).move_to(np.array([3.8, -1.4, 0]))
        sav = Text("per group: %.0f%% below the best single" % (100.0 * (vals[1] - vals[2]) / vals[1]), font_size=22, color=GRNc).move_to(np.array([3.8, -2.5, 0]))
        at = tag(ASSUME, corner=DL)
        self.nar("So far every event cost the same, but in practice some customers matter more than others.", [FadeIn(title), FadeIn(at)])
        self.nar("Suppose a miss on one of our biggest accounts costs five hundred, while a miss elsewhere still costs one hundred.", [FadeIn(info), FadeIn(info2)])
        self.nar("The formula then gives each group its own threshold, since every group has its own prices.", Write(rule))
        self.nar("The big accounts get a threshold near one percent, which means we alert on much fainter suspicion.", [Create(ax), FadeIn(pa), FadeIn(ta)])
        self.nar("Everyone else keeps the five percent threshold we already had.", [FadeIn(pb), FadeIn(tb)])
        self.nar("We measured three policies on the replay, and the red bar is one threshold chosen for the ordinary events.", [FadeIn(bs[0]), FadeIn(nl[0]), FadeIn(vl[0])])
        self.nar("The gold bar is the best single threshold a search could find for the mix, and it is much better.", [FadeIn(bs[1]), FadeIn(nl[1]), FadeIn(vl[1])])
        self.nar("The green bar uses a separate threshold for each group, and it is cheaper again.", [FadeIn(bs[2]), FadeIn(nl[2]), FadeIn(vl[2])])
        self.nar("That is about fifteen percent below the best single threshold.", FadeIn(sav))
        self.nar("The price is more settings to maintain, and each group needs enough labelled events before we trust its own numbers.", still())

    def sc30_monitoring(self):
        title = ttl("A health number: the share sent to the helper")
        runs = MEAS["drift_stream"]["runs"]
        a = [b["share_asked_pct"] for b in runs[0]["blocks"]]
        c = [b["share_asked_pct"] for b in runs[2]["blocks"]]
        ax = axes([0, 16, 1], [0, 20, 5], 7.4, 3.2, LEFT * 1.6 + DOWN * 0.1)
        xl = Text("blocks of 10,000 events", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.2)
        yl = Text("percent asked", font_size=22, color=GREY_B).next_to(ax, LEFT, buff=0.2).rotate(PI / 2)

        def ln(v, col):
            m = VMobject()
            m.set_points_as_corners([ax.c2p(i + 0.5, x) for i, x in enumerate(v)])
            m.set_stroke(col, 5)
            m.set_fill(opacity=0)
            return m

        l1 = ln(a, GRNc)
        l3 = ln(c, GLD)
        dr = DashedLine(ax.c2p(6, 0), ax.c2p(6, 20), color=REDc)
        drl = Text("the world changes here", font_size=20, color=REDc).next_to(dr, UP, buff=0.05)
        t1 = Text("labels without delay", font_size=22, color=GRNc).move_to(np.array([4.6, 1.8, 0]))
        t2 = Text("labels one hour late", font_size=22, color=GLD).move_to(np.array([4.6, 1.2, 0]))
        pre = sum(a[:6]) / 6.0
        post = sum(a[6:]) / len(a[6:])
        t3 = Text("before: %.1f%% on average, after: %.1f%%" % (pre, post), font_size=22, color=WHITE).move_to(np.array([4.0, 0.2, 0]))
        t4 = Text("it needs no labels, so it reacts at once", font_size=22, color=GRNc).move_to(np.array([4.0, -0.5, 0]))
        t5 = Text("but it cannot say why it moved", font_size=22, color=GOLD_E).move_to(np.array([4.0, -1.2, 0]))
        t6 = Text("calibration gap needs labels: the slow check", font_size=22, color=PUR).move_to(np.array([4.0, -1.9, 0]))
        at = tag(ASSUME + "; changed stream, see video text", corner=DL)
        self.nar("Once the engine runs for real, we need a number that tells us when something has changed.", [FadeIn(title), Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("One good candidate is the share of events that land in the helper's band, because each call costs money.", FadeIn(at))
        self.nar("On the stream without a change, the green line wobbles around six or seven percent.", [Create(l1), FadeIn(t1)])
        self.nar("Then we halved the bad amounts, and at the dashed line the world changes.", [Create(dr), FadeIn(drl)])
        self.nar("The share roughly doubles within a few blocks, as the scores of bad events slide into the uncertain middle.", Indicate(l1, color=GRNc))
        self.nar("The gold line is the same engine with labels an hour late, and its share also rises, only a little later.", [Create(l3), FadeIn(t2)])
        self.nar("The big strength of this number is that it needs no labels, so it reacts at once, however late the truth arrives.", [FadeIn(t3), FadeIn(t4)])
        self.nar("The weakness is that it only says something moved, and not why, since a busier hour could do the same.", FadeIn(t5))
        self.nar("So we use it as a smoke alarm, and the calibration check on delayed labels as the slow, careful follow up.", FadeIn(t6))

    def sc31_limits(self):
        title = ttl("What this does not tell you")
        items = [
            ("The helper is a stand-in with a fixed chance of being right, and the same chance for every event.", REDc),
            ("A real helper may be weakest on exactly the unsure events that we send it.", REDc),
            ("All prices are assumptions, and real prices may differ by event or by time.", GLD),
            ("One simulated world, a fast learner, and one gentle change. Six seeds, not hundreds.", GLD),
            ("The scorer is tiny, and a better scorer would change every number, not the method.", BLUEc),
            ("The labels all arrive eventually in our replay, and in real life some never do.", BLUEc),
        ]
        cards = VGroup(*[card(t, c, w=12.0, h=0.62, fs=20) for t, c in items]).arrange(DOWN, buff=0.15).shift(DOWN * 0.1)
        self.nar("Every honest report needs a list of what it does not show, so here is ours.", [FadeIn(title)])
        self.nar("The helper is a stand-in, with one fixed chance of being right, and we never called a real language model.", FadeIn(cards[0]))
        self.nar("A real helper may be weakest on exactly the unsure events we send it, so the savings could be smaller.", FadeIn(cards[1]))
        self.nar("All the prices were assumed, and a different business would have different prices and different thresholds.", FadeIn(cards[2]))
        self.nar("We used one kind of simulated world, a fast learner, and one gentle change, and repeated the main result in six worlds only.", FadeIn(cards[3]))
        self.nar("The scorer is tiny on purpose, and a better one would change the numbers but not the method.", FadeIn(cards[4]))
        self.nar("And in our replay every label eventually arrives, while in real life some never do.", FadeIn(cards[5]))
        self.nar("None of this breaks the method, but it limits how far the numbers can be carried over to a real system.", still())
        self.nar("The real test is the same replay on real data, which is part of what the last video prepares.", still())

    def sc32_tests(self):
        title = ttl("Tests we wrote first")
        groups = [
            ("Decision rules, 8 tests", "formula equals brute force costs, band edges tie,\nno band when help is too dear, fast equals slow", GRNc),
            ("Scorer, 4 tests", "stable logistic curve, update follows the slope,\nequals the slow twin, separates the classes", BLUEc),
            ("Replay, 7 tests", "allowed fields only, labels wait, equals the slow twin,\ntwo leak tests, zero delay, calibration fix", PUR),
            ("Counts and calibration, 6 tests", "counts equal a set version, do-nothing system,\nreliability equals slow version, odds divided", GLD),
        ]
        cs = VGroup(*[VGroup(card(a, c, w=4.4, h=0.9, fs=22), Text(b, font_size=20, color=WHITE)) for a, b, c in groups])
        for g in cs:
            g[1].next_to(g[0], RIGHT, buff=0.25)
        cs.arrange(DOWN, buff=0.3, aligned_edge=LEFT).shift(DOWN * 0.1 + LEFT * 0.3)
        ok = Text("25 tests, all pass, run by hand", font_size=30, color=GRNc).shift(DOWN * 3.0)
        self.nar("As in every video, each part has a test, and each test was written before the code it checks.", [FadeIn(title)])
        self.nar("Eight tests cover the decision rules, including the threshold, the band, and the fast sweep against slow loops.", FadeIn(cs[0]))
        self.nar("Four tests cover the scorer, including a check of the update against a numeric slope.", FadeIn(cs[1]))
        self.nar("Seven tests cover the replay, and two of them are the leak tests.", FadeIn(cs[2]))
        self.nar("Six tests cover the counts, precision and recall, and the reliability table with its fix.", FadeIn(cs[3]))
        self.nar("Whenever a fast part exists, we also wrote a slow twin in a different way, and the tests demand identical answers.", still())
        self.nar("All twenty five pass.", FadeIn(ok))
        self.nar("The measured numbers in this video come from one script that runs the whole replay, so anyone can reproduce them.", still())

    def sc33_recap(self):
        title = ttl("What we built and learned")
        T = MEAS["three_counts_at_formula_threshold"]
        M = MEAS["main_helper_case"]
        rows = [
            ("Alert when p is at least c_alarm / (c_alarm + c_miss)", "within 1.4 percent of the best search", GRNc),
            ("Ask when p is inside the band", "about a third lower cost, 6 events in 100 asked", PUR),
            ("Replay with delayed labels, no peeking", "leak tests pass, both ways", BLUEc),
            ("Check the reliability table first", "raw scores nearly doubled the cost", REDc),
            ("Watch the share sent to the helper", "it doubled when the world changed", GLD),
        ]
        cs = VGroup(*[VGroup(card(a, c, w=7.0, h=0.7, fs=20), Text(b, font_size=20, color=WHITE)) for a, b, c in rows])
        for g in cs:
            g[1].next_to(g[0], RIGHT, buff=0.25)
        cs.arrange(DOWN, buff=0.22, aligned_edge=LEFT).shift(DOWN * 0.2 + LEFT * 0.5)
        self.nar("Let us pull it together in five lines.", [FadeIn(title)])
        self.nar("First, a score becomes an action through prices, and the threshold is the alarm price over the alarm price plus the miss price.", FadeIn(cs[0]))
        self.nar("Second, asking for help pays only inside a band whose two edges come from the same prices and from how reliable the helper is.", FadeIn(cs[1]))
        self.nar("Third, we judge an engine with a replay that hides the future and delays the labels, and we tested that it cannot peek.", FadeIn(cs[2]))
        self.nar("Fourth, the formulas assume honest probabilities, so we check calibration, and our weighted scorer needed a repair before we could trust them.", FadeIn(cs[3]))
        self.nar("Fifth, the share of events sent to the helper is a label-free health number that moved when the world changed.", FadeIn(cs[4]))
        self.nar("And every helper number is a stand-in result, which says what a helper of that strength would be worth, and nothing more.", still())

    def sc34_bridge(self):
        title = ttl("Next: the whole engine")
        names = [("Ingest", "stream", BLUEc), ("Windows", "database", BLUEc), ("Sketches", "chip", PUR), ("Learner", "brain", GRNc), ("Drift", "bell", REDc), ("Decide", "gear", GLD)]
        ns = [node(n, k, c, w=1.9, h=1.6, fs=22) for n, k, c in names]
        row = VGroup(*ns).arrange(RIGHT, buff=0.35).shift(UP * 0.7)
        links = [link(ns[i], ns[i + 1]) for i in range(5)]
        frame = SurroundingRectangle(row, color=GLD, buff=0.25)
        bench = VGroup(card("how fast per event", BLUEc, w=3.6, h=0.8, fs=22), card("how much memory", GRNc, w=3.6, h=0.8, fs=22), card("cost per correct decision", GLD, w=4.6, h=0.8, fs=22)).arrange(RIGHT, buff=0.3).shift(DOWN * 1.8)
        real = Text("and a real public dataset, once its terms are checked", font_size=24, color=GREY_B).shift(DOWN * 2.9)
        self.nar("We now have every box of the engine, built and tested one at a time.", [FadeIn(title), LaggedStart(*[FadeIn(n) for n in ns], lag_ratio=0.1), LaggedStart(*[Create(l) for l in links], lag_ratio=0.1)])
        self.nar("In the last video we join them into one engine that reads events at one end and decides at the other.", Create(frame))
        self.nar("Then we benchmark the whole thing, starting with how long one event takes from arrival to decision.", FadeIn(bench[0]))
        self.nar("We measure the memory it holds while the stream runs, and see whether it stays flat as promised.", FadeIn(bench[1]))
        self.nar("And we compute the cost per correct decision for the full engine, with the same replay we built today.", FadeIn(bench[2]))
        self.nar("We also try a real public dataset, but only after reading its terms of use.", FadeIn(real))
        self.nar("We will also look at how the engine can fail, and what it does when it does.", still())

    def sc35_endcard(self):
        t = Text("Next: the whole engine, joined and benchmarked", font_size=40, color=GLD).shift(UP * 0.5)
        s = Text("Video 6 of 6", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
        d = VGroup(*[Dot(LEFT * 3 + RIGHT * 1.0 * i + DOWN * 1.2, radius=0.12, color=(GLD if i == 6 else BLUEc)) for i in range(7)])
        self.play(FadeIn(t), run_time=1.5)
        self.play(FadeIn(s), LaggedStart(*[FadeIn(x) for x in d], lag_ratio=0.15), run_time=1.5)
        self.wait(6)
