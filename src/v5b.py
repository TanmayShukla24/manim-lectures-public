from v5a import *
import math


def interp(vals, s):
    i = int(s)
    if i >= len(vals):
        return vals[-1]
    a = vals[i - 1] if i > 0 else 0.0
    b = vals[i]
    return a + (b - a) * (s - i)


def line_upto(ax, vals, s, col):
    pts = [ax.c2p(0, 0)]
    for i in range(min(int(s), len(vals))):
        pts.append(ax.c2p(i + 1, vals[i]))
    if int(s) < len(vals):
        pts.append(ax.c2p(s, interp(vals, s)))
    m = VMobject()
    if len(pts) >= 2:
        m.set_points_as_corners(pts)
    m.set_stroke(col, 5)
    m.set_fill(opacity=0)
    return m


class Wb:
    def sc07_replay_counters(self):
        title = ttl("The replay, with three counters")
        RC = MEAS["running_counts"]
        cv = [r["caught"] for r in RC]
        rv = [r["raised"] for r in RC]
        mv = [r["missed"] for r in RC]
        ax = axes([0, 16, 1], [0, 3800, 500], 7.0, 3.6, LEFT * 2.2 + DOWN * 0.3)
        xl = Text("events replayed, 0 to 160,000", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.2)
        s = ValueTracker(0)
        l1 = always_redraw(lambda: line_upto(ax, cv, s.get_value(), GRNc))
        l2 = always_redraw(lambda: line_upto(ax, rv, s.get_value(), REDc))
        l3 = always_redraw(lambda: line_upto(ax, mv, s.get_value(), GLD))

        def ctr(label, vals, col, y):
            return always_redraw(lambda: Text("%s  %s" % (label, comma(interp(vals, s.get_value()))), font_size=28, color=col).move_to(np.array([4.0, y, 0])))

        c1 = ctr("caught", cv, GRNc, 1.5)
        c2 = ctr("wrongly raised", rv, REDc, 0.6)
        c3 = ctr("missed", mv, GLD, -0.3)
        thr = Text("alert if p is at least 0.0476", font_size=24, color=WHITE).move_to(np.array([4.0, -1.4, 0]))
        done = Text("final: caught %s, wrongly raised %s, missed %s" % (comma(cv[-1]), comma(rv[-1]), comma(mv[-1])), font_size=24, color=WHITE).shift(DOWN * 3.2)
        self.nar("Now we run the replay and watch three counters, one for each kind of result.", [FadeIn(title), Create(ax), FadeIn(xl)])
        self.nar("For now, the engine alerts when the score is at least about five percent, and the next scenes explain where that number comes from.", FadeIn(thr))
        self.nar("The green count goes up each time we alert on an event that really was bad, which we call a catch.", [FadeIn(c1), Create(l1)])
        self.nar("The red count goes up each time we alert on a normal event, a wrong alert.", [FadeIn(c2), Create(l2)])
        self.nar("The gold count goes up each time a bad event passes quietly, which is a miss.", [FadeIn(c3), Create(l3)])
        self.nar("Here the replay runs, and all three counters climb while the events go by.", cont(s.animate.set_value(16).build(), 4.5))
        self.nar("The red line climbs much faster than the green one, so most of our alerts are wrong.", Indicate(l2, color=REDc))
        self.nar("The gold line stays low, which means very few bad events slipped through.", Indicate(l3, color=GLD))
        self.nar("These are the final counts for the whole replay.", FadeIn(done))
        self.nar("Most alerts being wrong sounds bad, but we will see that it can be the cheapest way to run, because missing a bad event hurts far more.", still())

    def sc08_metrics(self):
        title = ttl("Precision, recall, and the system that does nothing")
        T = MEAS["three_counts_at_formula_threshold"]
        S = MEAS["stream"]
        cards = VGroup(card("caught %s" % comma(T["caught"]), GRNc, w=3.4, h=0.9, fs=26), card("wrongly raised %s" % comma(T["raised"]), REDc, w=4.2, h=0.9, fs=26), card("missed %s" % comma(T["missed"]), GLD, w=3.2, h=0.9, fs=26)).arrange(RIGHT, buff=0.3).shift(UP * 1.9)
        pe = MP(["\\text{precision}", "=", r"\frac{\text{caught}}{\text{caught}+\text{wrongly raised}}", "=", r"\frac{%d}{%d+%d}" % (T["caught"], T["caught"], T["raised"]), "=", "%.2f\\%%" % T["precision_pct"]], 32).shift(UP * 0.4)
        re = MP(["\\text{recall}", "=", r"\frac{\text{caught}}{\text{caught}+\text{missed}}", "=", r"\frac{%d}{%d+%d}" % (T["caught"], T["caught"], T["missed"]), "=", "%.2f\\%%" % T["recall_pct"]], 32).shift(DOWN * 1.0)
        dn = Text("a system that never alerts is judged correct on %.2f percent of events" % S["do_nothing_correct_pct"], font_size=24, color=REDc).shift(DOWN * 2.2)
        dn2 = Text("but it catches 0 of %s bad events and its cost is %s" % (comma(S["bad_events"]), comma(S["do_nothing_cost"])), font_size=24, color=REDc).shift(DOWN * 2.8)
        mine = Text("ours: cost %s" % comma(T["cost"]), font_size=24, color=GRNc).shift(DOWN * 3.4)
        self.nar("From the three counts we compute two summary numbers, called precision and recall.", [FadeIn(title), LaggedStart(*[FadeIn(c) for c in cards], lag_ratio=0.2)])
        self.nar("Precision asks, of all the alerts we raised, what share were real.", Write(pe[0:3]))
        self.nar("Put the caught count on top, and the caught plus the wrongly raised on the bottom.", Write(pe[3:5]))
        self.nar("About twenty seven percent of our alerts were real, so about three of every four alerts were wrong.", Write(pe[5:7]))
        self.nar("Recall asks, of all the bad events that happened, what share did we catch.", Write(re[0:3]))
        self.nar("Here the bottom is the caught plus the missed, which is every bad event in the replay.", Write(re[3:5]))
        self.nar("We caught about eighty two percent of them.", Write(re[5:7]))
        self.nar("Now compare with a system that never raises any alert.", FadeIn(dn))
        self.nar("Only one event in a hundred is bad, so doing nothing is judged correct almost every time, and still it catches nothing.", FadeIn(dn2))
        self.nar("That is why we never judge by the share of correct decisions, and we use counts, precision, recall, and later the cost.", FadeIn(mine))

    def sc09_no_peeking(self):
        title = ttl("No peeking at the future")
        n = 14
        cut_x = -0.6
        xs = [-5.8 + 0.88 * i for i in range(n)]
        la = [0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0]
        lb = [0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0]
        rowA = VGroup(*[Dot(RIGHT * xs[i] + UP * 1.5, radius=0.14, color=(REDc if la[i] else BLUEc)) for i in range(n)])
        rowB = VGroup(*[Dot(RIGHT * xs[i] + DOWN * 0.7, radius=0.14, color=(REDc if lb[i] else BLUEc)) for i in range(n)])
        ha = [0.2, 0.25, 0.9, 0.3, 0.2, 0.35, 0.8, 0.3, 0.7, 0.2, 0.3, 0.8, 0.25, 0.3]
        hb = [0.2, 0.25, 0.9, 0.3, 0.2, 0.35, 0.8, 0.5, 0.4, 0.6, 0.2, 0.3, 0.9, 0.15]

        def bars_row(h, y0, col):
            g = VGroup()
            for i in range(n):
                r = Rectangle(width=0.4, height=0.55 * h[i], color=col, stroke_width=0).set_fill(col, 0.85)
                r.move_to(np.array([xs[i], y0 + 0.55 * h[i] / 2, 0]))
                g.add(r)
            return g

        sa = bars_row(ha, 0.35, GLD)
        sb = bars_row(hb, -1.85, GLD)
        cut = DashedLine(np.array([cut_x, 2.2, 0]), np.array([cut_x, -2.2, 0]), color=GREY_B, stroke_width=3)
        t1 = Text("recording A", font_size=22, color=BLUEc).move_to(np.array([-5.2, 2.15, 0]))
        t2 = Text("recording B: labels after the line flipped", font_size=22, color=REDc).move_to(np.array([-2.5, -0.2, 0]))
        same = Text("scores before the line: identical", font_size=22, color=GRNc).move_to(np.array([-3.4, -2.55, 0]))
        diff = Text("after: free to differ", font_size=22, color=GOLD_E).move_to(np.array([3.3, -2.55, 0]))
        ill = tag("picture, not data")
        res = Text("test: 3,000 earlier scores of 6,000 stayed identical", font_size=24, color=GRNc).shift(DOWN * 3.2)
        self.nar("The most dangerous mistake in testing is a leak, where the answer sneaks into the engine from the future.", [FadeIn(title), FadeIn(rowA), FadeIn(t1)])
        self.nar("A leaky test looks wonderful, and then the real system disappoints, so we test against leaks directly.", still())
        self.nar("Take the recording, and make a second copy where all the labels after a chosen moment are flipped.", [FadeIn(rowB), FadeIn(t2), Create(cut)])
        self.nar("Replay both copies, and write down the score the engine gave to each event.", [FadeIn(sa), FadeIn(sb), FadeIn(ill)])
        self.nar("An honest engine cannot know the future labels, so every score before the line must be exactly the same in both copies.", FadeIn(same))
        self.nar("After the line the scores are allowed to differ, because the engine slowly learns from the changed labels.", FadeIn(diff))
        self.nar("We ran this with three different label delays, and every score before the line matched to the last digit.", FadeIn(res))
        self.nar("And we checked the opposite as well, to be sure the test itself can fail, since some scores after the line did change.", Indicate(sb[8:], color=GLD))
        self.nar("A test that cannot fail proves nothing, so this second check matters as much as the first.", still())

    def sc10_delayed_labels(self):
        title = ttl("Labels arrive late")
        ax = Arrow(LEFT * 6.2, RIGHT * 6.2, color=GREY_B, buff=0, stroke_width=3).shift(UP * 1.4)
        ev = Dot(LEFT * 4.5 + UP * 1.4, radius=0.16, color=REDc)
        evl = Text("event arrives", font_size=22, color=REDc).next_to(ev, UP, buff=0.2)
        lab = Rectangle(width=0.5, height=0.35, color=GLD, stroke_width=3).set_fill(GLD, 0.3).move_to(RIGHT * 2.5 + UP * 1.4)
        labl = Text("its label arrives", font_size=22, color=GLD).next_to(lab, UP, buff=0.2)
        br = Brace(Line(LEFT * 4.5 + UP * 1.4, RIGHT * 2.5 + UP * 1.4), DOWN, color=BLUEc)
        brl = Text("delay D", font_size=26, color=BLUEc).next_to(br, DOWN, buff=0.1)
        ex = Text("for example a payment disputed weeks later (a typical case, not measured)", font_size=22, color=GREY_B).shift(DOWN * 0.1)
        rules = VGroup(*[card(t, c, w=11.4, h=0.62, fs=22) for t, c in [("never learned before arrival + D (tested at D = 0, 5, 120 s)", GRNc), ("flip every label not yet released: no earlier score changes (tested)", BLUEc), ("even at D = 0 an event never teaches the engine about itself (tested)", PUR), ("fast replay equals the slow rescanning twin (tested)", GLD)]]).arrange(DOWN, buff=0.14).shift(DOWN * 2.3)
        self.nar("In real life the truth about an event often comes much later than the event itself.", [FadeIn(title), Create(ax), FadeIn(ev), FadeIn(evl)])
        self.nar("A payment is judged bad only after a customer disputes it, which may take days or weeks.", [FadeIn(lab), FadeIn(labl), FadeIn(ex)])
        self.nar("We call the waiting time the label delay, and write it as D.", [Create(br), FadeIn(brl)])
        self.nar("So a learner running today can only learn from events that are at least D old.", Indicate(lab, color=GLD))
        self.nar("The replay copies this exactly, with the label queue we saw before.", still())
        self.nar("We wrote four tests for it, and each one can fail.", FadeIn(rules[0]))
        self.nar("The second test flips every label that has not yet been released, and demands that no earlier score changes.", FadeIn(rules[1]))
        self.nar("The third test covers the edge case of zero delay, where the label could easily leak to its own event.", FadeIn(rules[2]))
        self.nar("The fourth test replays a short stream with the slow twin and the fast version, and demands identical results.", FadeIn(rules[3]))
        self.nar("Later we measure what a long delay really costs, and the answer surprised us a little.", still())

    def sc11_price_formula(self):
        title = ttl("Putting a price on mistakes")
        eq = MP(["C", "=", r"c_{\text{miss}}\,m", "+", r"c_{\text{alarm}}\,a", "+", r"c_{\text{call}}\,q"], 40).shift(UP * 1.9)
        i1 = icon("document", REDc, 1.0).shift(LEFT * 4.2 + UP * 0.1)
        i2 = icon("bell", GLD, 1.0).shift(UP * 0.1)
        i3 = icon("chip", PUR, 1.0).shift(RIGHT * 4.2 + UP * 0.1)
        d1 = Text("a miss: a bad event passes", font_size=22, color=REDc).next_to(i1, DOWN, buff=0.4)
        d2 = Text("a wrong alert: a person checks for nothing", font_size=22, color=GLD).next_to(i2, DOWN, buff=0.4)
        d3 = Text("a helper call", font_size=22, color=PUR).next_to(i3, DOWN, buff=0.4)
        v1 = Text("100", font_size=30, color=REDc).next_to(d1, DOWN, buff=0.15)
        v2 = Text("5", font_size=30, color=GLD).next_to(d2, DOWN, buff=0.15)
        v3 = Text("1", font_size=30, color=PUR).next_to(d3, DOWN, buff=0.15)
        T = MEAS["three_counts_at_formula_threshold"]
        ar = MP([r"100\times%d" % T["missed"], "+", r"5\times%d" % T["raised"], "=", comma(T["cost_of_misses"]), "+", comma(T["cost_of_alarms"]), "=", comma(T["cost"])], 30).shift(DOWN * 2.7)
        at = tag(ASSUME, corner=DL)
        self.nar("To choose a threshold we need to say how much each kind of mistake costs.", [FadeIn(title), Write(eq[0:2])])
        self.nar("The first term is the number of misses, called m, times the price of one miss.", [Write(eq[2]), FadeIn(i1), FadeIn(d1)])
        self.nar("The second is the number of wrong alerts, called a, times the price of the work of checking one for nothing.", [Write(eq[3:5]), FadeIn(i2), FadeIn(d2)])
        self.nar("The third is the number of helper calls, called q, times the price of one call.", [Write(eq[5:7]), FadeIn(i3), FadeIn(d3)])
        self.nar("Real prices come from the business, so we simply assume some, in made up cost units.", [FadeIn(v1), FadeIn(v2), FadeIn(v3), FadeIn(at)])
        self.nar("We assume a miss costs one hundred, a wrong alert costs five, and a helper call costs one.", Indicate(VGroup(v1, v2, v3), color=GLD))
        self.nar("Only the ratios matter for the shape of the answers, and every price is labelled as an assumption on screen.", still())
        self.nar("With these prices, the replay we just watched cost this much, with no helper calls yet.", Write(ar))
        self.nar("A system that never alerts would have paid one hundred for each of the sixteen hundred and sixty one bad events, a hundred and sixty six thousand.", still())

    def sc12_two_choices(self):
        title = ttl("One event, one score, two choices")
        ax = axes([0, 0.2, 0.05], [0, 20, 5], 7.0, 3.4, LEFT * 1.8 + DOWN * 0.2)
        xl = Text("score p (zoomed: 0 to 0.2)", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.2)
        yl = Text("expected cost", font_size=22, color=GREY_B).next_to(ax, LEFT, buff=0.2).rotate(PI / 2)
        ig = ax.plot(lambda p: 100 * p, x_range=[0, 0.2], color=REDc, stroke_width=5)
        al = ax.plot(lambda p: 5 * (1 - p), x_range=[0, 0.2], color=BLUEc, stroke_width=5)
        t1 = MP([r"\text{ignore: }", r"p\,c_{\text{miss}}"], 30, col=REDc).move_to(np.array([4.2, 1.9, 0]))
        t2 = MP([r"\text{alert: }", r"(1-p)\,c_{\text{alarm}}"], 30, col=BLUEc).move_to(np.array([4.2, 0.7, 0]))
        cross = Dot(ax.c2p(5.0 / 105.0, 100 * 5.0 / 105.0), radius=0.13, color=GLD)
        cl = Text("equal at p = 0.0476", font_size=22, color=GLD).move_to(ax.c2p(0.045, 15.5))
        at = tag(ASSUME, corner=DL)
        why1 = Text("bad with chance p:\nignoring costs one miss", font_size=22, color=REDc).move_to(np.array([4.4, -0.5, 0]))
        why2 = Text("normal with chance 1 - p:\nalerting wastes one check", font_size=22, color=BLUEc).move_to(np.array([4.4, -1.7, 0]))
        self.nar("Think about one single event whose score is p, and imagine we must choose between ignoring it and alerting.", [FadeIn(title), Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("If we ignore it, the event is bad with chance p, and then we pay the price of a miss.", [FadeIn(why1), Write(t1)])
        self.nar("So the expected cost of ignoring is p times the price of a miss, which grows as the score grows.", Create(ig))
        self.nar("If we alert, the event is normal with chance one minus p, and then we pay for a useless check.", [FadeIn(why2), Write(t2)])
        self.nar("So the expected cost of alerting is one minus p times the price of a check, which shrinks as the score grows.", Create(al))
        self.nar("Expected cost means the average we would pay if we met this same situation again and again.", still())
        self.nar("At a low score ignoring is cheaper, at a high score alerting is cheaper, and the lines cross exactly once.", [FadeIn(cross), FadeIn(cl), FadeIn(at)])
        self.nar("The cheapest policy is to follow whichever line is lower, so the crossing point is our threshold.", Indicate(cross, color=GLD))

    def sc13_derive(self):
        title = ttl("Deriving the threshold, two lines")
        l1 = MP([r"\text{alert if}", r"(1-p)\,c_{\text{alarm}}", r"\le", r"p\,c_{\text{miss}}"], 40, cmap={}).shift(UP * 1.9)
        l1b = Text("alerting costs no more than ignoring", font_size=24, color=GREY_B).next_to(l1, DOWN, buff=0.2)
        l2 = MP([r"c_{\text{alarm}}", r"\le", r"p\,(c_{\text{miss}}+c_{\text{alarm}})"], 40).shift(UP * 0.3)
        l2b = Text("move the p terms to one side", font_size=24, color=GREY_B).next_to(l2, DOWN, buff=0.2)
        l3 = MP([r"p", r"\ge", r"\frac{c_{\text{alarm}}}{c_{\text{alarm}}+c_{\text{miss}}}"], 44, col=GLD).shift(DOWN * 1.4)
        box = SurroundingRectangle(l3, color=GLD, buff=0.2)
        num = MP([r"\frac{5}{5+100}", "=", "0.0476"], 36, col=GRNc).shift(DOWN * 2.9)
        at = tag(ASSUME, corner=DL)
        self.nar("Here is the derivation, and it takes two lines.", FadeIn(title))
        self.nar("Line one says to alert when the expected cost of alerting is at most the expected cost of ignoring.", Write(l1))
        self.nar("Write that with the two expressions from the last scene, and nothing else.", FadeIn(l1b))
        self.nar("Multiply out the bracket on the left, and collect every term with p on the right side.", Write(l2))
        self.nar("What stands in the bracket is the miss price plus the alarm price.", FadeIn(l2b))
        self.nar("Divide both sides by that bracket, and the rule appears.", Write(l3))
        self.nar("Alert exactly when the score is at least the alarm price divided by the alarm price plus the miss price.", Create(box))
        self.nar("With our assumed prices, five over a hundred and five gives a threshold of about zero point zero four seven six.", [Write(num), FadeIn(at)])
        self.nar("This is a textbook result and not our invention, but we still tested it on a grid of prices against a brute force comparison of costs.", still())
        self.nar("It agreed on every price set we tried, apart from points where the two costs tie exactly.", still())

    def sc14_meaning(self):
        title = ttl("What the threshold is telling us")
        ax = axes([0, 2.5, 0.5], [0, 0.55, 0.1], 7.0, 3.3, LEFT * 1.8 + DOWN * 0.1)
        xl = Text("how many times a miss costs more than a wrong alert (log scale)", font_size=20, color=GREY_B).next_to(ax, DOWN, buff=0.2)
        yl = Text("threshold", font_size=22, color=GREY_B).next_to(ax, LEFT, buff=0.2).rotate(PI / 2)
        cur = ax.plot(lambda x: 1.0 / (1.0 + 10 ** x), x_range=[0, 2.5], color=GLD, stroke_width=5)
        fl = Text("the curve is the formula, not measured", font_size=20, color=GOLD_E).move_to(np.array([4.2, 1.6, 0]))
        d1 = Dot(ax.c2p(0.0, 0.5), radius=0.12, color=GRNc)
        d2 = Dot(ax.c2p(math.log10(20.0), 1 / 21.0), radius=0.12, color=GRNc)
        d3 = Dot(ax.c2p(math.log10(100.0), 1 / 101.0), radius=0.12, color=GRNc)
        n1 = Text("same price: 0.5", font_size=22, color=GRNc).next_to(d1, RIGHT, buff=0.3)
        n2 = Text("20 times: 0.0476", font_size=22, color=GRNc).next_to(d2, UP, buff=0.5)
        n3 = Text("100 times: 0.0099", font_size=22, color=GRNc).next_to(d3, UP, buff=0.5).shift(RIGHT * 0.3)
        key = Text("the threshold follows the prices, not habit", font_size=26, color=WHITE).shift(DOWN * 2.9)
        warn = Text("this assumes p is a true probability: calibration comes later", font_size=24, color=GOLD_E).shift(DOWN * 3.35)
        self.nar("The formula holds a lesson about habits.", FadeIn(title))
        self.nar("Many people alert when the score is above one half, but that is right only when both mistakes cost the same.", [Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("Look at the curve, where the horizontal side shows how many times a miss costs more than a wrong alert.", [Create(cur), FadeIn(fl)])
        self.nar("At a ratio of one, the threshold is exactly one half.", [FadeIn(d1), FadeIn(n1)])
        self.nar("At a ratio of twenty, which is our case, the threshold falls to about five percent.", [FadeIn(d2), FadeIn(n2)])
        self.nar("At a ratio of one hundred, it falls to about one percent, so we alert on even faint suspicion.", [FadeIn(d3), FadeIn(n3)])
        self.nar("So a cheap alarm and a costly miss push the threshold down, and the engine becomes nervous on purpose.", FadeIn(key))
        self.nar("One warning before we continue, because the whole derivation assumed that p is a true probability.", FadeIn(warn))
        self.nar("If a score of five percent does not really mean five in a hundred, the formula gives wrong thresholds, and we measure that soon.", still())
