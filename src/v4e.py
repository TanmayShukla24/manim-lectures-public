from common import *
from kit.layout import LayoutMixin
from components.primitives import *
from v4a import ttl, MEAS, vbar, pct, rows_table
from v4c import cnt


class We:
    def sc31_limits(self):
        title = ttl("What this does not show")
        items = [
            ("The stream is simulated, so real data will be messier.", GREY_B),
            ("Only one kind of change was tried, an abrupt one.", GREY_B),
            ("The model is a straight line over three features.", GREY_B),
            ("Features one and two are almost copies of each other.", GREY_B),
            ("Class weights and the 0.5 threshold were not tuned.", GREY_B),
            ("Labels are always right, and the delay is a fixed number.", GREY_B),
            ("Detectors were judged on 8 changes, and no more.", GREY_B),
            ("Hoeffding's bound is a textbook result we did not prove.", GREY_B),
            ("No library solver was used as a cross check.", GREY_B),
        ]
        cards = VGroup(*[VGroup(Dot(radius=0.1, color=GLD), Text(t, font_size=24, color=WHITE)).arrange(RIGHT, buff=0.25) for t, c in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(DOWN * 0.1 + LEFT * 0.0)
        self.nar("A good result needs an honest list of what it does not show, so here are the limits of this video.", [FadeIn(title)])
        self.nar("The stream is simulated, with amounts drawn from a neat distribution, and real data will be messier.", FadeIn(cards[0]))
        self.nar("We tried only one kind of change, a sudden one, while real change can be slow, seasonal or partial.", FadeIn(cards[1]))
        self.nar("The model is a straight line through three features, and nothing guarantees that a bent boundary would not do better.", FadeIn(cards[2]))
        self.nar("Features one and two are nearly copies of each other, with a correlation of point nine nine seven, so the weights are not unique.", FadeIn(cards[3]))
        self.nar("The class weights and the threshold of one half were chosen by reasoning, and they were not tuned for the best result.", FadeIn(cards[4]))
        self.nar("The labels were always correct and the delay was a fixed number, while real labels can be wrong, missing or slower for some cases.", FadeIn(cards[5]))
        self.nar("The detectors were judged on eight changes, so their medians are rough, and we gave no confidence intervals.", FadeIn(cards[6]))
        self.nar("Hoeffding's bound is a textbook result that we used but did not prove, and our tests check only our arithmetic.", FadeIn(cards[7]))
        self.nar("And we wrote the batch solver ourselves, and a ready made library was not installed, so no library was used as a cross check.", FadeIn(cards[8]))
        self.nar("The next videos will not remove these limits, but they will keep saying where they are.", still())

    def sc32_tests(self):
        title = ttl("Every part has a twin")
        Tt = MEAS["tests"]
        rows = [["part", "checked against", "tests"]]
        rows.append(["simulator copy", "the original simulator", "%d of %d" % (Tt["test_events4"]["passed"], Tt["test_events4"]["total"])])
        rows.append(["features", "per-user history sums, explicit weights", "%d of %d" % (Tt["test_features"]["passed"], Tt["test_features"]["total"])])
        rows.append(["online learner", "numpy twin, numerical gradient, exact solver", "%d of %d" % (Tt["test_learner"]["passed"], Tt["test_learner"]["total"])])
        rows.append(["drift detectors", "recompute-from-scratch versions", "%d of %d" % (Tt["test_drift"]["passed"], Tt["test_drift"]["total"])])
        rows.append(["whole pipeline", "plain loop, restart behaviour", "%d of %d" % (Tt["test_pipeline"]["passed"], Tt["test_pipeline"]["total"])])
        tb = rows_table(rows, [-6.3, -3.4, 5.3], 1.8, 0.65, 22, [WHITE, GREY_B, GRNc], left_cols=(0, 1))
        tot = sum(v["passed"] for v in Tt.values())
        tt = sum(v["total"] for v in Tt.values())
        foot = Text("%d of %d tests pass, all written before the code they check" % (tot, tt), font_size=26, color=GLD).move_to(DOWN * 2.5)
        self.nar("As in the earlier videos, every part was written together with a slow, independent twin, and the tests came first.", [FadeIn(title), FadeIn(tb[0])])
        self.nar("The simulator copy must produce exactly the same events as the original when its new options are off.", FadeIn(tb[1]))
        self.nar("The features are checked against sums over each user's full history and against explicit formulas for the weighted averages.", FadeIn(tb[2]))
        self.nar("The learner is checked against a second implementation, a numerical derivative, and an exact solver, and the delayed version against a retrain from scratch.", FadeIn(tb[3]))
        self.nar("The two detectors are checked against versions that recompute everything at every step.", FadeIn(tb[4]))
        self.nar("The whole loop is checked too, including that restarting after an alarm really reduces misses on a fixed stream.", FadeIn(tb[5]))
        self.nar("All of them pass, and we ran them by hand because the usual test tool is not installed.", FadeIn(foot))
        self.nar("One test deserves a mention, because it caught nothing, which is the one that compares our weights with an exact solver.", still())
        self.nar("It showed that the weights could differ while the loss agreed, and that is how we learned the first two features nearly duplicate each other.", still())

    def sc33_summary(self):
        title = ttl("The numbers to remember")
        M_ = MEAS["model"]
        T = M_["table"]
        D = MEAS["delay_after_drift_constant_step_6_seeds_summed"]
        S = MEAS["drift_miss_share_8_seeds"]["settled"]
        det = MEAS["detectors_no_drift"]["rows"]
        dd = MEAS["detectors_drift_8_seeds"]
        R = MEAS["recovery_8_seeds_first_40000_events_after_change"]["strategies"]
        rows = [
            ("fixed table against exact dictionary", "%d of 100,000 decisions differ" % MEAS["features"]["decisions_that_differ_second_half_hashed_vs_exact_features"]),
            ("online against batch, same threshold", "%d and %d caught, %s and %s wrongly raised" % (T["online_weighted_thr0.5"]["caught"], T["batch_weighted_first_half_thr0.5"]["caught"], cnt(T["online_weighted_thr0.5"]["wrongly_raised"]), cnt(T["batch_weighted_first_half_thr0.5"]["wrongly_raised"]))),
            ("precision at the same recall", "online %s%%, batch %s%%" % (pct(M_["online_at_amount_rule_recall"]["counts"]["precision"], 0), pct(M_["batch_at_amount_rule_recall"]["counts"]["precision"], 0))),
            ("label delay of ten minutes, after a change", "%s%% caught against %s%% with no delay" % (pct(D[2]["first_10000_after_change"]["recall"], 0), pct(D[0]["first_10000_after_change"]["recall"], 0))),
            ("settled model after a change", "%s%% of bad events missed, from %s%%" % (pct(S["first_10000_after"], 0), pct(S["before_change_30000"], 1))),
            ("Page-Hinkley, threshold 4", "%.2f false alarms per 100,000, median delay %s events" % (det[2]["false_alarms_per_100k_events"], cnt(int(dd[2]["delay_events_median"])))),
            ("restart of the step after the alarm", "%.0f misses instead of %.0f" % (R["boost"]["missed"], R["none"]["missed"])),
        ]
        g = VGroup()
        for a, b in rows:
            g.add(VGroup(Text(a, font_size=22, color=GREY_B), Text(b, font_size=22, color=WHITE)))
        for r_ in g:
            r_.arrange(DOWN, aligned_edge=LEFT, buff=0.04)
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.2).shift(DOWN * 0.1)
        tag = Text("all measured, on the simulated stream", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        self.nar("Here are the results of the video in one place, each one measured by the code you have seen.", [FadeIn(title), FadeIn(tag)])
        self.nar("A fixed memory table changes only thirty four decisions out of a hundred thousand, compared with the exact dictionary.", FadeIn(g[0]))
        self.nar("An online learner and a batch learner reach nearly the same counts, at the same threshold.", FadeIn(g[1]))
        self.nar("At equal recall the online learner is about nine points less precise, which is the price of its noisy steps.", FadeIn(g[2]))
        self.nar("A ten minute delay in labels leaves the model nearly blind after a change, since a burst is over before its label arrives.", FadeIn(g[3]))
        self.nar("A model with a shrinking step goes from missing six and a half percent of the bad events to a third of them.", FadeIn(g[4]))
        self.nar("The Page-Hinkley test notices the change with a median delay of nineteen hundred and forty five events, and few false alarms.", FadeIn(g[5]))
        self.nar("And restarting the step after its alarm halves the misses that follow.", FadeIn(g[6]))
        self.nar("The delay is mostly the time it takes for the first bad event to appear, which no detector can shorten.", still())

    def sc34_recap(self):
        title = ttl("Recap")
        pts = [
            ("Features", "three numbers per event, in fixed memory", BLUEc, "chip"),
            ("Learner", "one nudge per label, with class weights", GRNc, "brain"),
            ("Delay", "labels wait in a queue, and a delay blinds the model after a change", GOLD_E, "document"),
            ("Drift", "watch the misses on bad events, and restart the step on an alarm", REDc, "bell"),
        ]
        rows = VGroup(*[VGroup(icon(k, c, 0.8), Text(a, font_size=28, color=c), Text(b, font_size=22, color=WHITE)).arrange(RIGHT, buff=0.35) for a, b, c, k in pts]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).shift(DOWN * 0.1)
        self.nar("Let us recap the video in four lines.", [FadeIn(title)])
        self.nar("Features turn each event into three numbers using fixed memory, and a table of counters stood in for a dictionary of users.", FadeIn(rows[0]))
        self.nar("The learner updates its weights with one small nudge each time a label arrives, and class weights keep the rare bad events from being drowned.", FadeIn(rows[1]))
        self.nar("Labels wait in a queue, and a long wait is harmless in calm times but blinding right after a change.", FadeIn(rows[2]))
        self.nar("A detector watches the misses among the bad events, and when it raises an alarm the step size is restarted, which halves the misses that follow.", FadeIn(rows[3]))
        self.nar("All of this is tested against slow exact twins, and the numbers come from the code, including the disappointing ones.", still())

    def sc35_bridge(self):
        title = ttl("Next: from a score to a decision")
        sc = Rectangle(width=9.0, height=0.5, color=GREY_B, stroke_width=3).shift(UP * 1.4)
        gr = Rectangle(width=3.6, height=0.5, color=GRNc, stroke_width=0).set_fill(GRNc, 0.5).align_to(sc, LEFT).shift(UP * 1.4)
        gr.move_to(sc.get_left() + RIGHT * 1.8)
        mid = Rectangle(width=2.0, height=0.5, color=GLD, stroke_width=0).set_fill(GLD, 0.5).next_to(gr, RIGHT, buff=0)
        rd = Rectangle(width=3.4, height=0.5, color=REDc, stroke_width=0).set_fill(REDc, 0.5).next_to(mid, RIGHT, buff=0)
        l1 = Text("let it pass", font_size=22, color=GRNc).next_to(gr, DOWN, buff=0.15)
        l2 = Text("not sure: ask for help", font_size=22, color=GLD).next_to(mid, DOWN, buff=0.15)
        l3 = Text("raise an alert", font_size=22, color=REDc).next_to(rd, DOWN, buff=0.15)
        ill = Text("illustration", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        f = VGroup(M(r"\text{cost} = m\,c_{\text{miss}} + a\,c_{\text{alert}}", 36, col=GLD)).shift(DOWN * 1.5)
        self.nar("We now have a score for every event, and a way to keep it fresh, but a score is not a decision.", [FadeIn(title), Create(sc)])
        self.nar("The threshold of one half raised thousands of alerts, and moving it trades alerts for misses.", [FadeIn(gr), FadeIn(rd), FadeIn(l1), FadeIn(l3)])
        self.nar("In the next video we price each kind of mistake, and choose the threshold that costs the least.", FadeIn(f))
        self.nar("We will also give the engine a middle zone, where it is not sure, and only there pay a language model to take a closer look.", [FadeIn(mid), FadeIn(l2), FadeIn(ill)])
        self.nar("And we will build a replay tool, so that past events and their late labels can be used to test every choice.", still())
        self.nar("See you in video five.", still())

    def sc36_end(self):
        t = Text("Next: Deciding and measuring", font_size=40, color=GLD).shift(UP * 0.5)
        s = Text("Video 5 of 6", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
        self.play(FadeIn(t), FadeIn(s), run_time=1.5)
        self.wait(8.0)
