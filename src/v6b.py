from v6a import *


class Wb:
    def sc05_contract(self):
        title = ttl("Five rules we kept while joining the parts")
        rules = [("Only five fields go in", "id, event time, arrival time, user, amount", "stream", BLUEc),
                 ("Labels use their own door", "only after their delay, never at scoring time", "document", GLD),
                 ("One call, one decision", "process(event) returns act, ignore or ask", "gear", GRNc),
                 ("Every part has an exact twin", "same stream in, answers compared", "database", PUR),
                 ("Tests come first", "written before the code that must pass them", "chip", REDc)]
        rows = VGroup()
        ticks = VGroup()
        for i, (a, b, ic, col) in enumerate(rules):
            icon_m = icon(ic, col, 0.9)
            t1 = small(a, WHITE, 28)
            t2 = small(b, GREY_B, 22)
            txt = VGroup(t1, t2).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            r = VGroup(icon_m, txt).arrange(RIGHT, buff=0.5)
            rows.add(r)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.4).shift(LEFT * 0.8 + DOWN * 0.45)
        for r in rows:
            ticks.add(tick(GRNc, 0.35).move_to(np.array([5.2, r.get_center()[1], 0])))
        self.nar("Joining parts is where mistakes hide, so we set five rules before writing any glue.", [FadeIn(title)])
        self.nar("Rule one: the engine receives only five fields.", [FadeIn(rows[0]), FadeIn(ticks[0])])
        self.nar("The truth label is not among them, and a test checks that the engine never asks for it.", still())
        self.nar("Rule two: a label reaches the learner only through its own door, and only after its delay has passed.", [FadeIn(rows[1]), FadeIn(ticks[1])])
        self.nar("Rule three: the whole engine is one call.", [FadeIn(rows[2]), FadeIn(ticks[2])])
        self.nar("You hand it an event, and it hands back one decision.", still())
        self.nar("Rule four: the exact twin from the earlier videos is rebuilt for the whole engine, and the two are compared on the same stream.", [FadeIn(rows[3]), FadeIn(ticks[3])])
        self.nar("Rule five: tests first.", [FadeIn(rows[4]), FadeIn(ticks[4])])
        self.nar("The twin comparison, the labels, the restart and the memory bound all had a test before they had code.", still())
        self.nar("All twenty nine tests pass, and the next scenes show what the twin comparison found.", still())

    def sc06_twin_idea(self):
        T = MEAS["twin"]
        title = ttl("The exact twin of the whole engine")
        src = node("Same stream", "stream", BLUEc, w=2.3, h=1.4, fs=22).shift(LEFT * 5.0 + UP * 0.2)
        fast = node("Engine", "gear", GLD, w=2.3, h=1.4, fs=22).shift(LEFT * 1.4 + UP * 1.5)
        slow = node("Exact twin", "database", GREY_B, w=2.3, h=1.4, fs=22).shift(LEFT * 1.4 + DOWN * 1.2)
        cmp_ = node("Compare", "document", GRNc, w=2.3, h=1.4, fs=22).shift(RIGHT * 2.4 + UP * 0.2)
        a1 = arrow_c(src.get_right(), fast.get_left(), GREY_B, 3, 0.2)
        a2 = arrow_c(src.get_right(), slow.get_left(), GREY_B, 3, 0.2)
        a3 = arrow_c(fast.get_right(), cmp_.get_left() + UP * 0.2, GREY_B, 3, 0.2)
        a4 = arrow_c(slow.get_right(), cmp_.get_left() + DOWN * 0.2, GREY_B, 3, 0.2)
        items = VGroup(*[small(t, WHITE, 20) for t in ["minute totals", "repeat ids", "user counts", "typical amount", "probabilities", "decisions", "learner weights"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(np.array([5.2, 0.2, 0]))
        keep = small("keeps every event in the window and scans it", GREY_B, 22).next_to(slow, DOWN, buff=0.2).shift(RIGHT * 0.9)
        tb = bars_from([T["default"]["engine_seconds"], T["twin_seconds"]], BLUEc, 2.0, 1.3, np.array([-6.5, -3.4, 0]), vmax=T["twin_seconds"])
        tb[0].set_fill(GLD, 0.85)
        tb[1].set_fill(GREY_B, 0.85)
        tl = small("%.1f s" % T["default"]["engine_seconds"], GLD, 20).next_to(tb[0], UP, buff=0.05)
        tl2 = small("%.1f s" % T["twin_seconds"], GREY_B, 20).next_to(tb[1], UP, buff=0.05)
        tcap = small("time for %s events: engine and twin" % comma(T["events"]), GREY_B, 20).move_to(np.array([-1.6, -3.1, 0]))
        self.nar("Each earlier video had an exact twin for its part.", [FadeIn(title), FadeIn(src)])
        self.nar("Now we need a twin for the whole engine.", still())
        self.nar("The same stream goes into two engines at once.", [FadeIn(fast), FadeIn(slow), Create(a1), Create(a2)])
        self.nar("The fast one is the engine we just built, with its sketches and its fixed memory.", Indicate(fast, color=GLD))
        self.nar("The twin is written separately, keeps every event of the window in a plain list, and answers every question by scanning it.", [Indicate(slow, color=GREY_B), FadeIn(keep)])
        self.nar("It is slow, but it has no approximation, so it is the reference.", [FadeIn(tb), FadeIn(tl), FadeIn(tl2), FadeIn(tcap)])
        self.nar("Both engines write their outputs into a comparison.", [FadeIn(cmp_), Create(a3), Create(a4)])
        self.nar("We compare the minute totals, the repeat ids, the user counts, the typical amount, the probabilities, the decisions, and finally the learner weights.", FadeIn(items))
        self.nar("The stream has thirty thousand events and one percent of them are delivered twice, because duplicates are a real thing.", still())
        self.nar("We run it three times with three sketch sizes: big, the default, and a tiny one that should break.", still())

    def sc07_twin_grid(self):
        T = MEAS["twin"]
        B, D, S = T["big"], T["default"], T["small"]
        title = ttl("Same stream, two engines, three sketch sizes")
        head = ["check", "big sketches", "default sketches", "tiny sketches"]
        sizes = ["columns, bits", "%s, %s" % (comma(B["cm_w"]), comma(B["bloom_m"])), "%s, %s" % (comma(D["cm_w"]), comma(D["bloom_m"])), "%d, %d" % (S["cm_w"], S["bloom_m"])]
        rows = [head, sizes,
                ["minute totals", "identical", "1 minute off by %.0f" % D["window_totals_max_abs_diff"], "off by up to %s" % comma(S["window_totals_max_abs_diff"])],
                ["repeat calls agree", "%.2f%%" % B["duplicate_decisions_same_pct"], "%.2f%%" % D["duplicate_decisions_same_pct"], "%.2f%%" % S["duplicate_decisions_same_pct"]],
                ["user count equal", "%.2f%%" % B["count_equal_pct"], "%.2f%%" % D["count_equal_pct"], "%.2f%%" % S["count_equal_pct"]],
                ["typical amount gap", "%.2f%%" % B["median_feature_max_rel_diff_pct"], "%.2f%%" % D["median_feature_max_rel_diff_pct"], "%.2f%%" % S["median_feature_max_rel_diff_pct"]],
                ["same decision", "%.2f%%" % B["action_same_pct"], "%.2f%%" % D["action_same_pct"], "%.2f%%" % S["action_same_pct"]],
                ["same final alert", "%.2f%%" % B["final_same_pct"], "%.2f%%" % D["final_same_pct"], "%.2f%%" % S["final_same_pct"]],
                ["weights, largest gap", "%.4f" % B["weights_max_abs_diff"], "%.4f" % D["weights_max_abs_diff"], "%.4f" % S["weights_max_abs_diff"]]]
        G, Y, R = GRNc, GLD, REDc
        cc = [None, [None, GREY_B, GREY_B, GREY_B], [None, G, Y, R], [None, G, G, R], [None, G, Y, R], [None, Y, Y, R], [None, G, G, Y], [None, G, G, G], [None, G, Y, R]]
        tab = grid_table(rows, [3.4, 2.8, 3.2, 3.0], 0.5, 22, GLD, cc, 0.0, 1.9)
        key = VGroup(small("green: agrees", GRNc, 20), small("gold: small, explained gap", GLD, 20), small("red: broken", REDc, 20)).arrange(RIGHT, buff=0.6).shift(DOWN * 2.8)
        shown_rows = VGroup(*[VGroup(*[tab[i * 4 + j] for j in range(4)]) for i in range(len(rows))])
        self.nar("Here are the results of the twin comparison, one row per check.", [FadeIn(title), FadeIn(shown_rows[0]), FadeIn(shown_rows[1])])
        self.nar("With big sketches, the minute totals are identical to the last digit, all fifty one of them.", FadeIn(shown_rows[2]))
        self.nar("The repeat ids found are the same as the twin's, and the user counts match on all but nine events out of thirty thousand.", [FadeIn(shown_rows[3]), FadeIn(shown_rows[4])])
        self.nar("The typical amount is allowed to be off by one percent, because that is the promise of the quantile sketch, and it sits exactly on that limit.", FadeIn(shown_rows[5]))
        self.nar("Decisions agree on almost every event, and the final alerts agree on all but a handful.", [FadeIn(shown_rows[6]), FadeIn(shown_rows[7])])
        self.nar("The learner weights end up within two thousandths of the twin's.", FadeIn(shown_rows[8]))
        self.nar("With the default sizes, user counts match on ninety five percent of events, and one minute total is off.", [Indicate(shown_rows[4][2], color=GLD), Indicate(shown_rows[2][2], color=GLD)])
        self.nar("The tiny sketches really do break: only a few counts match, and repeat ids are mostly wrong.", [Indicate(shown_rows[4][3], color=REDc), Indicate(shown_rows[3][3], color=REDc)])
        self.nar("The next scene explains each gap, because a gap we cannot explain is a bug.", FadeIn(key))

    def sc08_twin_why(self):
        T = MEAS["twin"]
        B, D, S = T["big"], T["default"], T["small"]
        title = ttl("Where the engine differs, and why")
        n = D["events_compared"]
        eq = D["count_equal_pct"]
        ov = D["count_over_events"]
        bar_eq = Rectangle(width=5.0 * eq / 100.0, height=0.7, color=GRNc, stroke_width=0).set_fill(GRNc, 0.85)
        bar_ov = Rectangle(width=max(5.0 * (100 - eq) / 100.0, 0.05), height=0.7, color=GLD, stroke_width=0).set_fill(GLD, 0.85)
        bars = VGroup(bar_eq, bar_ov).arrange(RIGHT, buff=0).move_to(np.array([-3.4, 1.3, 0]))
        l1 = small("same count: %.1f%%" % eq, GRNc, 22).next_to(bars, DOWN, buff=0.15).align_to(bars, LEFT)
        l2 = small("too high by 1 or 2: %.1f%% (%s events)" % (100 - eq, comma(ov)), GLD, 22).next_to(l1, DOWN, buff=0.12).align_to(bars, LEFT)
        l3 = small("too low: %d events" % D["count_under_events"], GRNc, 22).next_to(l2, DOWN, buff=0.12).align_to(bars, LEFT)
        p1 = small("user counts, default sketches", GREY_B, 22).next_to(bars, UP, buff=0.2).align_to(bars, LEFT)
        why1 = small("two users shared a column in every row", PUR, 22).next_to(l3, DOWN, buff=0.35).align_to(bars, LEFT)
        dup = VGroup(small("repeat calls: engine %d, twin %d" % (D["dups_engine"], D["dups_twin"]), WHITE, 24),
                     small("one new event was taken for a repeat", GLD, 22),
                     small("so one minute total is short by %.1f" % D["window_totals_max_abs_diff"], GLD, 22),
                     small("(the Bloom filter's false positive)", PUR, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(np.array([3.4, 1.4, 0]))
        names = ["twin", "big", "default", "tiny"]
        costs = [D["twin"]["cost"], B["engine"]["cost"], D["engine"]["cost"], S["engine"]["cost"]]
        cb = bars_from(costs, BLUEc, 4.4, 1.0, np.array([-6.4, -3.2, 0]), vmax=max(costs))
        for i, c in enumerate([GREY_B, GRNc, GLD, REDc]):
            cb[i].set_fill(c, 0.85)
        cl = VGroup(*[small(names[i], GREY_B, 20).move_to(np.array([-6.4 + 4.4 / 4 * (i + 0.5), -3.4, 0])) for i in range(4)])
        cv = VGroup(*[small(comma(c), WHITE, 20).next_to(cb[i], UP, buff=0.04) for i, c in enumerate(costs)])
        ccap = small("total cost, same stream, %s" % ASSUME, GREY_B, 20).move_to(np.array([-3.4, -1.5, 0])).align_to(np.array([-6.6, 0, 0]), LEFT)
        rec = VGroup(small("tiny sketches: %s events dropped as repeats" % comma(S["dups_engine"]), REDc, 22),
                     small("(the twin found %d), so recall fell to %.0f%%, twin %.0f%%" % (S["dups_twin"], S["engine"]["recall_pct"], S["twin"]["recall_pct"]), REDc, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(np.array([3.3, -2.8, 0]))
        self.nar("Let us explain each gap, starting with the default sketches.", [FadeIn(title), FadeIn(p1), Create(bars)])
        self.nar("The user count was the same as the twin's on about ninety five percent of events.", [FadeIn(l1)])
        self.nar("On the other five percent it was too high, by one or two, and never too low.", [FadeIn(l2), FadeIn(l3)])
        self.nar("That is exactly what Count-Min promises: collisions can only add, so the estimate can only be too high.", FadeIn(why1))
        self.nar("The one surprise was a repeat call that the twin did not make.", FadeIn(dup[0]))
        self.nar("A Bloom filter can say yes by accident, so one brand new event was thrown away as a repeat.", [FadeIn(dup[1]), FadeIn(dup[3])])
        self.nar("Its amount is missing from one minute total, which is why that total is short.", FadeIn(dup[2]))
        self.nar("The cost of all decisions, in our made up units, is almost the same for the engine and for the twin.", [FadeIn(cb), FadeIn(cl), FadeIn(cv), FadeIn(ccap)])
        self.nar("The default engine is even a little cheaper here, by chance.", Indicate(cb[2], color=GLD))
        self.nar("The sketches did not hurt the decisions.", still())
        self.nar("With tiny sketches the Bloom filter fills up, and legitimate events are thrown away as repeats, so the cost doubles.", [Indicate(cb[3], color=REDc), FadeIn(rec)])
        self.nar("So the rule is simple: the engine may differ from its twin only in the directions the theory allows, and we measure how often.", still())

    def sc09_simulator(self):
        title = ttl("This is a simulator, not the real world")
        left = node("Our simulator", "stream", BLUEc, w=2.8, h=1.6, fs=22).shift(LEFT * 4.2 + UP * 1.3)
        right = node("A real dataset", "database", GREY_B, w=2.8, h=1.6, fs=22).shift(RIGHT * 4.2 + UP * 1.3)
        qm = Text("?", font_size=60, color=GREY_B).move_to(right.get_center() + DOWN * 0.0)
        knobs = VGroup(small("known truth for every event", GRNc, 22), small("late events up to 30 s", BLUEc, 22), small("one percent bad", REDc, 22),
                       small("one planned change of behaviour", GLD, 22), small("a helper we assumed is right 95%", PUR, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).next_to(left, DOWN, buff=0.35)
        tests = VGroup(small("burst patterns and daily cycles", WHITE, 22), small("a few users who dominate", WHITE, 22), small("labels that are wrong or disputed", WHITE, 22),
                       small("changes nobody planned", WHITE, 22), small("far more events and users", WHITE, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).next_to(right, DOWN, buff=0.35)
        t1 = small("what a real dataset would test", GOLD_E, 24).next_to(right, UP, buff=0.2)
        t2 = small("what the simulator gives us", GOLD_E, 24).next_to(left, UP, buff=0.2)
        ch = VGroup(small("likely to change:", GLD, 24), small("sketch sizes, features, thresholds", WHITE, 22), small("and every number in this video", REDc, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(np.array([0.0, -3.0, 0]))
        self.nar("Before the benchmarks, we must be honest about what they are.", [FadeIn(title), FadeIn(left), FadeIn(t2)])
        self.nar("Every number in this video comes from a simulator that we wrote, and it knows the truth about every event.", [FadeIn(knobs[0]), FadeIn(knobs[1])])
        self.nar("It plants one percent bad events, delays some events by up to thirty seconds, and changes the behaviour of the bad ones once.", [FadeIn(knobs[2]), FadeIn(knobs[3])])
        self.nar("Even the helper is simulated, and we assumed it is right ninety five times out of a hundred.", FadeIn(knobs[4]))
        self.nar("We did not download any real dataset for this series.", [FadeIn(right), FadeIn(qm), FadeIn(t1)])
        self.nar("Before using one we would check its terms of use.", still())
        self.nar("What would a real dataset test that the simulator cannot?", still())
        self.nar("Real streams have bursts and daily cycles, and a few users who produce a huge share of the events.", [FadeIn(tests[0]), FadeIn(tests[1])])
        self.nar("Real labels can be wrong or disputed, and real changes are not planned for our convenience.", [FadeIn(tests[2]), FadeIn(tests[3])])
        self.nar("And real volumes are much larger, which stresses the sketches and the clock.", FadeIn(tests[4]))
        self.nar("So what would likely change?", FadeIn(ch))
        self.nar("The sketch sizes, the features and the thresholds, and surely the numbers themselves.", still())
        self.nar("The design, the tests and the method carry over, but the results are a measurement of a simulator and nothing more.", still())

    def sc05b_tests(self):
        title = ttl("What the tests check")
        items = [("no truth label in, and the engine still works", "stream", BLUEc), ("every repeated event inside the window is caught", "database", PUR),
                 ("very late events counted as too old, like the twin", "document", GLD), ("memory after 24,000 events within 15% of the middle", "chip", GRNc),
                 ("a saved and restored engine decides the same", "gear", GRNc), ("labels change nothing until they are delivered", "bell", REDc),
                 ("the cost adds up: miss, wrong alert, call", "document", GLD), ("copied parts keep their old promises", "database", PUR)]
        rows = VGroup()
        for i, (t, ic, col) in enumerate(items):
            row = VGroup(icon(ic, col, 0.5), small(t, WHITE, 22), tick(GRNc, 0.3)).arrange(RIGHT, buff=0.35)
            rows.add(row)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.2).shift(DOWN * 0.3).align_to(np.array([-6.0, 0, 0]), LEFT)
        self.nar("What do the tests actually check?", [FadeIn(title)])
        self.nar("Here are the main ones.", still())
        self.nar("One test gives the engine events with no truth label at all, so it cannot be cheating.", [FadeIn(rows[0])])
        self.nar("One test injects repeated events and checks that every repeat inside the window is caught.", [FadeIn(rows[1])])
        self.nar("One test delays some events by more than two minutes, and checks that the engine counts them as too old, exactly as the twin does.", [FadeIn(rows[2])])
        self.nar("One test runs twenty four thousand events, and checks that memory at the end is close to memory in the middle.", [FadeIn(rows[3])])
        self.nar("One test saves the engine in the middle of a stream, restores a copy, and checks that both make the same decisions afterwards.", [FadeIn(rows[4])])
        self.nar("One test checks that a label changes nothing until it is delivered.", [FadeIn(rows[5])])
        self.nar("One test checks that the cost adds up: a hundred per miss, five per wrong alert, one per call.", [FadeIn(rows[6])])
        self.nar("And the copied parts keep their old promises, such as Count-Min never counting too low, and the quantile sketch staying within one percent.", [FadeIn(rows[7])])
        self.nar("Every one of these tests was run by hand, and all passed on the last run.", still())

    def sc09b_carry(self):
        title = ttl("What carries over, and what does not")
        cols = [("Likely to carry over", GRNc, ["the twin comparison", "tests first", "thresholds from prices", "error rules of the sketches"]),
                ("Likely to change", GLD, ["sketch sizes", "the features", "the numbers in this video", "the best wait for late events"]),
                ("Unknown until tried", REDc, ["how real labels arrive", "how real changes look", "the real helper's skill", "the real event rate"])]
        cards = VGroup()
        for head, col, items in cols:
            r = RoundedRectangle(corner_radius=0.15, width=3.9, height=3.6, color=col, stroke_width=3).set_fill(col, 0.08)
            h = small(head, col, 26)
            ls = VGroup(*[small(t, WHITE, 22) for t in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            g = VGroup(h, ls).arrange(DOWN, buff=0.4).move_to(r)
            cards.add(VGroup(r, g))
        cards.arrange(RIGHT, buff=0.3).shift(DOWN * 0.2)
        self.nar("So which of our results would survive a move to real data?", [FadeIn(title)])
        self.nar("The method should survive.", [FadeIn(cards[0])])
        self.nar("The twin comparison, the tests first, and the habit of measuring before claiming.", still())
        self.nar("The formulas should survive too: thresholds that come from prices, and the rules for how far each sketch can be wrong.", Indicate(cards[0], color=GRNc))
        self.nar("The numbers will change.", [FadeIn(cards[1])])
        self.nar("Sizes, features and waits have to be chosen again for the new data, and every figure in this video will move.", still())
        self.nar("And some things are simply unknown until we try: how real labels arrive, how real changes look, and how good a real helper is.", [FadeIn(cards[2])])
        self.nar("We keep that third list in mind, so we do not mistake a clean simulation for a promise.", still())
