from common import *
from kit.layout import LayoutMixin
from components.primitives import *
from v4a import ttl, MEAS, vbar, pct, rows_table
import math


def cnt(v):
    return format(v, ",")


class Wc:
    def sc15_setup(self):
        title = ttl("A fair test")
        bar1 = Rectangle(width=4.4, height=0.6, color=BLUEc, stroke_width=3).set_fill(BLUEc, 0.2).move_to(LEFT * 2.2 + UP * 1.5)
        bar2 = Rectangle(width=4.4, height=0.6, color=GLD, stroke_width=3).set_fill(GLD, 0.2).next_to(bar1, RIGHT, buff=0)
        t1 = Text("first half: 100,000 events", font_size=22, color=BLUEc).move_to(bar1)
        t2 = Text("second half: 100,000 events", font_size=22, color=GLD).move_to(bar2)
        on = Text("online learner: predicts, then learns, all the way", font_size=24, color=GRNc).move_to(UP * 0.4)
        onl = Arrow(LEFT * 4.4 + UP * 0.8, RIGHT * 4.4 + UP * 0.8, color=GRNc, buff=0, stroke_width=4)
        ba = Text("batch learner: studies the first half only", font_size=24, color=PUR).move_to(DOWN * 0.6)
        bal = Arrow(LEFT * 4.4 + DOWN * 0.2, LEFT * 0.0 + DOWN * 0.2, color=PUR, buff=0, stroke_width=4)
        ev = Text("both are scored on the second half, with the same fixed threshold of one half", font_size=24, color=WHITE).move_to(DOWN * 1.6)
        c = [Text("caught", font_size=24, color=GRNc), Text("wrongly raised", font_size=24, color=GOLD_E), Text("missed", font_size=24, color=REDc)]
        cs = VGroup(*c).arrange(RIGHT, buff=1.0).move_to(DOWN * 2.5)
        base = Text("two yardsticks: do nothing, and a plain amount rule", font_size=24, color=GREY_B).move_to(DOWN * 3.1)
        self.nar("Now we can compare systems, but only if the comparison is fair.", [FadeIn(title), Create(bar1), Create(bar2), FadeIn(t1), FadeIn(t2)])
        self.nar("Our stream has two hundred thousand events, and we score every system on the second half, one hundred thousand events with a thousand and eighteen bad ones.", Indicate(bar2, color=GLD))
        self.nar("The online learner is tested first and trained second on every event, so it never sees an event before it must score it.", [FadeIn(on), GrowArrow(onl)])
        self.nar("The batch learner studies the first half all at once and is then frozen, as a normal offline model would be.", [FadeIn(ba), GrowArrow(bal)])
        self.nar("Both use the same fixed threshold of one half, chosen before looking at any result.", FadeIn(ev))
        self.nar("We count three things, using the same words as in the first video.", FadeIn(cs))
        self.nar("Caught means a bad event that raised an alert, wrongly raised means an ordinary event that raised an alert, and missed means a bad event that did not.", [Indicate(cs[0], color=GRNc), Indicate(cs[1], color=GOLD_E), Indicate(cs[2], color=REDc)])
        self.nar("Precision is the share of alerts that were real, and recall is the share of bad events that were caught.", still())
        self.nar("We add two yardsticks, a system that does nothing, and a rule that alerts on any amount above the ninety ninth percentile of the first twenty thousand events.", FadeIn(base))

    def sc16_table(self):
        title = ttl("Six systems, same test")
        T = MEAS["model"]["table"]
        names = [("do nothing", "do_nothing"), ("amount rule", "amount_rule"), ("online, no class weights", "online_unweighted_thr0.5"), ("online, class weights", "online_weighted_thr0.5"), ("batch, class weights", "batch_weighted_first_half_thr0.5"), ("batch, no class weights", "batch_unweighted_first_half_thr0.5")]
        rows = [["system", "caught", "wrongly raised", "missed", "precision", "recall"]]
        for nm, k in names:
            r = T[k]
            rows.append([nm, cnt(r["caught"]), cnt(r["wrongly_raised"]), cnt(r["missed"]), pct(r["precision"]) + "%", pct(r["recall"]) + "%"])
        tb = rows_table(rows, [-6.3, -1.6, 0.6, 2.5, 4.2, 5.7], 1.9, 0.62, 22, [WHITE, GRNc, GOLD_E, REDc, WHITE, WHITE])
        tag = Text("measured, 100,000 events, 1,018 of them bad, threshold 0.5", font_size=22, color=GOLD_E).move_to(DOWN * 2.8)
        hl = SurroundingRectangle(tb[4], color=GLD, buff=0.08)
        hl2 = SurroundingRectangle(tb[5], color=GLD, buff=0.08)
        self.nar("Here is the measured table, one row per system.", [FadeIn(title), FadeIn(tb[0]), FadeIn(tag)])
        self.nar("The first row does nothing, and it misses all one thousand and eighteen bad events, although it looks right on ninety nine events in a hundred.", FadeIn(tb[1]))
        self.nar("The amount rule catches almost two thirds of them, with three hundred and fifty seven wrongly raised alerts.", FadeIn(tb[2]))
        self.nar("The online learner without class weights is careful, with high precision but under half of the bad events caught.", FadeIn(tb[3]))
        self.nar("With class weights it catches ninety four percent, and pays with nearly seven thousand wrongly raised alerts.", [FadeIn(tb[4]), Create(hl)])
        self.nar("Now the batch model, which studied the first half with plain gradient descent.", FadeIn(tb[5]))
        self.nar("With class weights it is almost identical to the online learner, with two more caught and about four hundred and fifty more wrongly raised.", Create(hl2))
        self.nar("Without class weights the batch model also lands next to its online twin, with precision of eighty two percent and recall of forty seven.", FadeIn(tb[6]))
        self.nar("So at the same threshold and the same weights, learning one event at a time ends up where the batch model does.", still())

    def sc17_matched(self):
        title = ttl("The same recall, a fairer comparison")
        M_ = MEAS["model"]
        T = M_["table"]
        pr = [("amount rule", T["amount_rule"]["precision"], GRNc), ("batch", M_["batch_at_amount_rule_recall"]["counts"]["precision"], PUR), ("online", M_["online_at_amount_rule_recall"]["counts"]["precision"], BLUEc)]
        base = DOWN * 1.2 + LEFT * 4.2
        bars = VGroup(*[vbar(v, 1.0, c, w=0.9, h=3.0, base=base + RIGHT * 1.5 * i) for i, (n, v, c) in enumerate(pr)])
        ax = Line(base + LEFT * 0.7, base + RIGHT * 4.0, color=GREY_B, stroke_width=3)
        vt = VGroup(*[Text(pct(v) + "%", font_size=24, color=c).next_to(bars[i], UP, buff=0.1) for i, (n, v, c) in enumerate(pr)])
        nt = VGroup(*[Text(n, font_size=22, color=c).move_to(base + RIGHT * 1.5 * i + DOWN * 0.35) for i, (n, v, c) in enumerate(pr)])
        yl = Text("precision when recall is about 63 percent", font_size=22, color=GREY_B).move_to(LEFT * 2.0 + UP * 2.1)
        sw = M_["threshold_sweep"]
        rows = [["threshold", "wrongly raised", "missed"]]
        for s in sw[:5]:
            rows.append([str(s["thr"]), cnt(s["online"]["wrongly_raised"]), cnt(s["online"]["missed"])])
        tb = rows_table(rows, [1.2, 3.9, 5.7], 1.7, 0.5, 22, [WHITE, GOLD_E, REDc])
        tt = Text("online learner, moving the threshold", font_size=22, color=GREY_B).move_to(RIGHT * 4.0 + UP * 2.3)
        chk = Text("batch fit checked against a second exact solver: loss %.4f against %.4f" % (M_["weighted_loss_gd"], M_["weighted_loss_irls"]), font_size=22, color=GRNc).move_to(DOWN * 2.8)
        self.nar("Those two rows used one threshold, which hides how good each system could be, so let us compare them at the same recall.", [FadeIn(title), FadeIn(yl), Create(ax)])
        self.nar("We moved the threshold of each learner until it caught the same share of bad events as the amount rule, about sixty three percent.", still())
        self.nar("The amount rule has a precision of sixty four percent.", [GrowFromEdge(bars[0], DOWN), FadeIn(vt[0]), FadeIn(nt[0])])
        self.nar("The batch model reaches sixty three percent, a little below the plain amount rule.", [GrowFromEdge(bars[1], DOWN), FadeIn(vt[1]), FadeIn(nt[1])])
        self.nar("The online learner reaches only fifty four percent, which is about nine points worse than the batch model.", [GrowFromEdge(bars[2], DOWN), FadeIn(vt[2]), FadeIn(nt[2])])
        self.nar("This is the honest price of learning from one noisy event at a time, with a step that never shrinks.", still())
        self.nar("It also says that on this steady stream the amount carries nearly all the signal, so a learner has little to add.", still())
        self.nar("The table on the right shows the same learner at five thresholds, and the false alarms fall quickly while misses rise slowly.", [FadeIn(tt), FadeIn(tb)])
        self.nar("The batch fit was checked against a second, exact solver, and their losses agree to within one percent.", FadeIn(chk))

    def sc18_delay_idea(self):
        title = ttl("Labels arrive late")
        line = Line(LEFT * 6.0 + UP * 1.5, RIGHT * 6.0 + UP * 1.5, color=GREY_B, stroke_width=3)
        evs = VGroup(*[Dot(LEFT * (5.2 - 1.3 * i) + UP * 1.5, radius=0.12, color=(REDc if i == 2 else BLUEc)) for i in range(5)])
        score = Text("score now", font_size=22, color=BLUEc).move_to(LEFT * 3.0 + UP * 2.2)
        lb = Dot(RIGHT * 2.4 + UP * 1.5, radius=0.12, color=GRNc)
        lbt = Text("label of the red event arrives", font_size=22, color=GRNc).move_to(RIGHT * 3.4 + UP * 2.2)
        br = Line(evs[2].get_center() + DOWN * 0.4, lb.get_center() + DOWN * 0.4, color=GLD, stroke_width=4)
        dl = M(r"D", 36, col=GLD).next_to(br, DOWN, buff=0.15)
        q = Rectangle(width=6.5, height=0.7, color=GRNc, stroke_width=3).move_to(DOWN * 0.7 + LEFT * 1.5)
        qt = Text("queue of waiting events, with their features", font_size=22, color=GRNc).next_to(q, UP, buff=0.12)
        qd = VGroup(*[Dot(LEFT * (4.4 - 0.5 * i) + DOWN * 0.7, radius=0.1, color=BLUEc) for i in range(10)])
        D = MEAS["delay_stationary"]
        rows = [["delay D", "largest queue"]]
        for d in D:
            rows.append(["%d seconds" % d["D_s"], cnt(d["queue_max_events"]) + " events"])
        tb = rows_table(rows, [1.4, 4.6], -0.3, 0.5, 22, [WHITE, GOLD_E]).shift(RIGHT * 0.0 + DOWN * 0.1)
        tag = Text("measured", font_size=22, color=GOLD_E).next_to(tb, DOWN, buff=0.15)
        rule = Text("update only when the label time has come", font_size=24, color=GRNc).move_to(DOWN * 2.8)
        self.nar("So far the learner knew the true answer right after each event, which is not how life works.", [FadeIn(title), Create(line), LaggedStart(*[FadeIn(e) for e in evs], lag_ratio=0.1)])
        self.nar("A payment is judged bad only after a customer complains or a bank reports a chargeback, which can take days.", [FadeIn(score), FadeIn(lb), FadeIn(lbt)])
        self.nar("We call the wait D, and in the simulator it is a fixed number of seconds.", [Create(br), FadeIn(dl)])
        self.nar("The engine must score each event at once, so it cannot wait for the label.", Indicate(score, color=BLUEc))
        self.nar("It stores the event, with its features, in a queue until the label is due.", [Create(q), FadeIn(qt), LaggedStart(*[FadeIn(d) for d in qd], lag_ratio=0.05)])
        self.nar("When the clock passes the event time plus D, the event leaves the queue and the model learns from it.", FadeIn(rule))
        self.nar("We measured the largest queue for three delays, and it follows that rule closely.", [FadeIn(tb), FadeIn(tag)])
        self.nar("Two tests guard this part, and in the first, a delay of zero gives exactly the same predictions as the plain learner.", still())
        self.nar("In the second, the queue version equals a slow twin that retrains a fresh model from scratch for each prediction, using only the labels due by then.", still())

    def sc19_delay_measured(self):
        title = ttl("What delay costs on a steady stream")
        D = MEAS["delay_stationary"]
        cold = [d["cold_start_0_20000"]["wrongly_raised"] for d in D]
        steady = [d["steady_100000_200000"]["wrongly_raised"] for d in D]
        mx = max(cold)
        cols = [BLUEc, GOLD_E, REDc]
        lab = ["D = 0", "D = 60 s", "D = 600 s"]

        def panel(vals, x0, mxv, head):
            base = DOWN * 1.2 + RIGHT * x0
            g = VGroup(*[vbar(v, mxv, cols[i], w=0.8, h=2.6, base=base + RIGHT * 1.15 * i) for i, v in enumerate(vals)])
            ax = Line(base + LEFT * 0.6, base + RIGHT * 3.0, color=GREY_B, stroke_width=3)
            vt = VGroup(*[Text(cnt(v), font_size=22, color=cols[i]).next_to(g[i], UP, buff=0.08) for i, v in enumerate(vals)])
            nt = VGroup(*[Text(lab[i], font_size=20, color=cols[i]).move_to(base + RIGHT * 1.15 * i + DOWN * 0.3) for i in range(3)])
            hd = Text(head, font_size=22, color=WHITE).move_to(base + RIGHT * 1.15 + UP * 3.4)
            return g, ax, vt, nt, hd
        g1, a1, v1, n1, h1 = panel(cold, -5.7, mx, "wrongly raised, first 20,000 events")
        g2, a2, v2, n2, h2 = panel(steady, 0.6, mx, "wrongly raised, last 100,000 events")
        tag = Text("measured", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        rec = Text("recall in the last 100,000 events: %s, %s and %s percent" % tuple(pct(d["steady_100000_200000"]["recall"]) for d in D), font_size=22, color=WHITE).move_to(DOWN * 2.8)
        self.nar("Now we measure what delayed labels cost, first on the steady stream, with delays of zero, sixty and six hundred seconds.", [FadeIn(title), FadeIn(tag)])
        self.nar("The left panel counts wrongly raised alerts during the first twenty thousand events, while the model is still learning.", [FadeIn(h1), Create(a1), FadeIn(n1)])
        self.nar("With no delay there are nineteen hundred and sixty of them.", [GrowFromEdge(g1[0], DOWN), FadeIn(v1[0])])
        self.nar("With a delay of a minute the number grows by a quarter.", [GrowFromEdge(g1[1], DOWN), FadeIn(v1[1])])
        self.nar("With a delay of ten minutes it nearly quadruples, because for the first six thousand events the model has learned nothing at all.", [GrowFromEdge(g1[2], DOWN), FadeIn(v1[2])])
        self.nar("The right panel shows the last hundred thousand events, long after the start.", [FadeIn(h2), Create(a2), FadeIn(n2)])
        self.nar("The three bars are almost the same height, so on a steady stream the delay costs almost nothing.", [GrowFromEdge(g2[0], DOWN), GrowFromEdge(g2[1], DOWN), GrowFromEdge(g2[2], DOWN), FadeIn(v2)])
        self.nar("Recall slips a little too, by about one percentage point.", FadeIn(rec))
        self.nar("The reason is simple, since the world does not change, labels that are ten minutes old teach the same lesson as fresh ones.", still())

    def sc20_world_changes(self):
        title = ttl("When the world changes")
        ax1 = Line(LEFT * 6.0 + DOWN * 0.8, LEFT * 0.4 + DOWN * 0.8, color=GREY_B, stroke_width=3)
        ax2 = Line(RIGHT * 0.4 + DOWN * 0.8, RIGHT * 6.0 + DOWN * 0.8, color=GREY_B, stroke_width=3)
        import random
        rg = random.Random(5)
        d1 = VGroup(*[Dot(LEFT * (5.8 - 0.2 * i) + UP * (-0.7 + 0.55 * rg.random()), radius=0.06, color=BLUEc) for i in range(26)])
        b1 = VGroup(*[Dot(LEFT * (5.5 - 1.1 * i) + UP * (1.2 + 0.25 * rg.random()), radius=0.1, color=REDc) for i in range(4)])
        d2 = VGroup(*[Dot(RIGHT * (0.6 + 0.2 * i) + UP * (-0.7 + 0.55 * rg.random()), radius=0.06, color=BLUEc) for i in range(26)])
        b2 = VGroup(*[Dot(RIGHT * (3.4 + 0.07 * i) + UP * (-0.6 + 0.45 * rg.random()), radius=0.08, color=REDc) for i in range(14)])
        l1 = Text("before: bad amounts six times larger", font_size=22, color=BLUEc).move_to(LEFT * 3.2 + UP * 2.1)
        l2 = Text("after: a burst from one user", font_size=22, color=REDc).move_to(RIGHT * 3.2 + UP * 2.1)
        ill = Text("illustration", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        sep = DashedLine(UP * 1.7, DOWN * 0.95, color=GREY_B, stroke_width=2)
        mid = Text("the change", font_size=22, color=GLD).move_to(DOWN * 1.15)
        sim = VGroup(Text("simulator copy, events4.py:", font_size=22, color=GLD), Text("same defaults as before, checked by a test", font_size=22, color=GRNc), Text("from event number change_at, bad events are bursts of 30 events", font_size=22, color=WHITE), Text("about 0.05 seconds apart, from one user, with ordinary amounts", font_size=22, color=WHITE), Text("the share of bad events stays near one percent, also tested", font_size=22, color=GRNc)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).shift(DOWN * 2.1)
        self.nar("Fraudsters, faulty devices and customers all change their behavior, and then the old pattern stops being true.", [FadeIn(title), Create(ax1), Create(ax2), FadeIn(d1), FadeIn(d2)])
        self.nar("Before the change, a bad event is a large amount, six times the usual, and the amount feature spots it.", [FadeIn(l1), LaggedStart(*[FadeIn(b) for b in b1], lag_ratio=0.2)])
        self.nar("After the change, bad events look ordinary in size, but they come in bursts of many events from the same user.", [Create(sep), FadeIn(mid), FadeIn(l2), LaggedStart(*[FadeIn(b) for b in b2], lag_ratio=0.05)])
        self.nar("The user rate feature, which was useless until now, is suddenly the only thing that gives them away.", Indicate(b2, color=REDc))
        self.nar("These two pictures are an illustration, but the stream behind them is real simulator output.", FadeIn(ill))
        self.nar("To make it, we wrote a copy of the simulator, which keeps the old behaviour whenever the new options are off.", FadeIn(sim[0]))
        self.nar("A test proves that, with default settings, the copy produces exactly the same events as the original, down to the last digit.", FadeIn(sim[1]))
        self.nar("The new option says at which event the change happens, and after it every bad event is part of a burst of thirty.", [FadeIn(sim[2]), FadeIn(sim[3])])
        self.nar("The share of bad events stays near one percent, so the comparison with the earlier results stays fair.", FadeIn(sim[4]))

    def sc21_frozen(self):
        title = ttl("Who survives the change")
        R = MEAS["after_change_first_60000_events_seed7"]
        items = [("amount rule", R["amount_rule_fixed"], GREY_B), ("batch, frozen", R["batch_frozen_at_change"], PUR), ("online, steady step", R["online_constant_step"], GRNc), ("online, shrinking step", R["online_settled_step"], BLUEc)]
        base = DOWN * 1.2 + LEFT * 5.0
        bars = VGroup(*[vbar(it[1]["recall"], 1.0, it[2], w=0.9, h=3.0, base=base + RIGHT * 2.9 * i) for i, it in enumerate(items)])
        ax = Line(base + LEFT * 0.8, base + RIGHT * 9.2, color=GREY_B, stroke_width=3)
        vt = VGroup(*[Text(pct(it[1]["recall"]) + "%", font_size=26, color=it[2]).next_to(bars[i], UP, buff=0.08) for i, it in enumerate(items)])
        nt = VGroup(*[Text(it[0], font_size=22, color=it[2]).move_to(base + RIGHT * 2.9 * i + DOWN * 0.35) for i, it in enumerate(items)])
        sub = VGroup(*[Text("%s wrongly raised" % cnt(it[1]["wrongly_raised"]), font_size=20, color=GREY_B).move_to(base + RIGHT * 2.9 * i + DOWN * 0.8) for i, it in enumerate(items)])
        yl = Text("share of bad events caught in the 60,000 events after the change", font_size=22, color=GREY_B).move_to(UP * 2.2)
        tag = Text("measured, one stream, 420 bad events", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        self.nar("What happens to our systems when the change arrives?", [FadeIn(title), Create(ax), FadeIn(yl), FadeIn(tag)])
        self.nar("The amount rule has no hope, because bad events no longer have large amounts, and it caught one of four hundred and twenty.", [GrowFromEdge(bars[0], DOWN), FadeIn(vt[0]), FadeIn(nt[0]), FadeIn(sub[0])])
        self.nar("The frozen batch model, trained before the change, catches about a fifth of them, and it wrongly raises over five thousand alerts.", [GrowFromEdge(bars[1], DOWN), FadeIn(vt[1]), FadeIn(nt[1]), FadeIn(sub[1])])
        self.nar("Before the change the same frozen model caught ninety two percent, so it was not a bad model, the world simply moved.", still())
        self.nar("The online learner that keeps a steady step size catches ninety four percent, because it learns the new pattern from the first bursts.", [GrowFromEdge(bars[2], DOWN), FadeIn(vt[2]), FadeIn(nt[2]), FadeIn(sub[2])])
        self.nar("A second online learner has a step that shrinks as it ages, and we will call it settled.", [GrowFromEdge(bars[3], DOWN), FadeIn(vt[3]), FadeIn(nt[3]), FadeIn(sub[3])])
        self.nar("It catches eighty four percent overall, with nearly four times as many wrongly raised alerts as its steady twin.", Indicate(vt[3], color=BLUEc))
