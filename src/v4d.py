from common import *
from kit.layout import LayoutMixin
from components.primitives import *
from v4a import ttl, MEAS, vbar, pct, rows_table
from v4b import axes
from v4c import cnt
import math


def poly(ax, pts, col, sw=4):
    m = VMobject(color=col, stroke_width=sw)
    m.set_points_as_corners([ax.c2p(x, y) for x, y in pts])
    return m


class Wd:
    def sc22_stale_curve(self):
        title = ttl("A model goes stale")
        rows = MEAS["drift_curve_seed7"]["rows"]
        ch = MEAS["drift_curve_seed7"]["change_position"]
        ax = axes([0, 200000, 50000], [0, 40, 10], 8.6, 2.6, DOWN * 0.1 + LEFT * 0.8)
        s1 = poly(ax, [(r["start"] + 2500, r["settled_missed"]) for r in rows], BLUEc)
        s2 = poly(ax, [(r["start"] + 2500, r["constant_missed"]) for r in rows], GRNc)
        cut = DashedLine(ax.c2p(ch, 0), ax.c2p(ch, 42), color=GLD, stroke_width=3)
        cl = Text("the change", font_size=22, color=GLD).next_to(cut.get_top() + DOWN * 0.3, LEFT, buff=0.1)
        yl = Text("bad events missed per 5,000 events", font_size=22, color=GREY_B).next_to(ax, UP, buff=0.05).shift(LEFT * 1.8 + DOWN * 0.1)
        xl = Text("event number", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.1).shift(RIGHT * 3.0)
        k1 = Text("shrinking step", font_size=22, color=BLUEc).move_to(RIGHT * 4.7 + UP * 1.2)
        k2 = Text("steady step", font_size=22, color=GRNc).move_to(RIGHT * 4.7 + UP * 0.7)
        tag = Text("measured, one stream", font_size=22, color=GOLD_E).to_corner(UR, buff=0.5).shift(DOWN * 0.7)
        e = VGroup(M(r"\eta_k", 34, col=GLD), M(r"=\frac{\eta_0}{1 + k/T}", 34, col=WHITE)).arrange(RIGHT, buff=0.15).shift(DOWN * 2.1 + LEFT * 4.0)
        S = MEAS["drift_miss_share_8_seeds"]
        r1 = Text("shrinking step, 8 streams: %s%% missed before, %s%% in the next 10,000 events, then %s%%" % (pct(S["settled"]["before_change_30000"]), pct(S["settled"]["first_10000_after"]), pct(S["settled"]["next_20000_after"])), font_size=22, color=BLUEc).move_to(DOWN * 2.75)
        r2 = Text("steady step, 8 streams: %s%% missed before, %s%%, then %s%%" % (pct(S["constant"]["before_change_30000"]), pct(S["constant"]["first_10000_after"]), pct(S["constant"]["next_20000_after"])), font_size=22, color=GRNc).move_to(DOWN * 3.2)
        self.nar("Here is a stale model in action, drawn from the measured stream, with the change in the middle.", [FadeIn(title), Create(ax), FadeIn(yl), FadeIn(xl), FadeIn(tag)])
        self.nar("The settled learner uses a step that shrinks as it ages, following this formula, where k counts the updates so far.", [FadeIn(e[0]), FadeIn(e[1])])
        self.nar("It starts at eta zero of one hundredth, and the constant T of five thousand sets how fast it shrinks.", still())
        self.nar("Before the change, it misses only a few bad events in every window of five thousand.", [cont(Create(s1), 3.0), FadeIn(k1)])
        self.nar("At the change the curve shoots up, and the model misses about four in ten of the bad events. Only its few remaining updates can teach it the new pattern.", [Create(cut), FadeIn(cl)], still())
        self.nar("The learner with a steady step size, in green, hardly notices the change, because it has never stopped being flexible.", [cont(Create(s2), 3.0), FadeIn(k2)])
        self.nar("Over eight different streams the settled learner missed six and a half percent before the change and a third in the next ten thousand events.", FadeIn(r1))
        self.nar("The steady learner moved from seven percent to under ten.", FadeIn(r2))
        self.nar("There is a trade between being stable and being quick to adapt, and a drift detector lets us have both.", still())

    def sc23_delay_drift(self):
        title = ttl("Delayed labels and a change together")
        D = MEAS["delay_after_drift_constant_step_6_seeds_summed"]
        rec = [d["first_10000_after_change"]["recall"] for d in D]
        rec30 = [d["first_30000_after_change"]["recall"] for d in D]
        cols = [BLUEc, GOLD_E, REDc]
        lab = ["D = 0", "D = 60 s", "D = 600 s"]
        base = DOWN * 1.1 + LEFT * 5.0
        b1 = VGroup(*[vbar(v, 1.0, cols[i], w=0.8, h=2.8, base=base + RIGHT * 1.2 * i) for i, v in enumerate(rec)])
        ax1 = Line(base + LEFT * 0.6, base + RIGHT * 3.2, color=GREY_B, stroke_width=3)
        v1 = VGroup(*[Text(pct(v) + "%", font_size=24, color=cols[i]).next_to(b1[i], UP, buff=0.08) for i, v in enumerate(rec)])
        n1 = VGroup(*[Text(lab[i], font_size=20, color=cols[i]).move_to(base + RIGHT * 1.2 * i + DOWN * 0.3) for i in range(3)])
        h1 = Text("caught, first 10,000 events after the change", font_size=22, color=WHITE).move_to(LEFT * 3.3 + UP * 2.2)
        base2 = DOWN * 1.1 + RIGHT * 1.6
        b2 = VGroup(*[vbar(v, 1.0, cols[i], w=0.8, h=2.8, base=base2 + RIGHT * 1.2 * i) for i, v in enumerate(rec30)])
        ax2 = Line(base2 + LEFT * 0.6, base2 + RIGHT * 3.2, color=GREY_B, stroke_width=3)
        v2 = VGroup(*[Text(pct(v) + "%", font_size=24, color=cols[i]).next_to(b2[i], UP, buff=0.08) for i, v in enumerate(rec30)])
        n2 = VGroup(*[Text(lab[i], font_size=20, color=cols[i]).move_to(base2 + RIGHT * 1.2 * i + DOWN * 0.3) for i in range(3)])
        h2 = Text("caught, first 30,000 events", font_size=22, color=WHITE).move_to(RIGHT * 3.2 + UP * 2.2)
        tag = Text("measured, steady step, 6 streams added up", font_size=22, color=GOLD_E).move_to(DOWN * 2.8)
        self.nar("Now we combine the two problems, a change in the world and labels that arrive late.", [FadeIn(title), FadeIn(tag)])
        self.nar("With no delay it catches ninety percent of the bad events in the first ten thousand events after the change.", [FadeIn(h1), Create(ax1), GrowFromEdge(b1[0], DOWN), FadeIn(v1[0]), FadeIn(n1[0])])
        self.nar("With a delay of one minute it catches sixty one percent.", [GrowFromEdge(b1[1], DOWN), FadeIn(v1[1]), FadeIn(n1[1])])
        self.nar("With a delay of ten minutes it catches fifteen percent, which is a poor result.", [GrowFromEdge(b1[2], DOWN), FadeIn(v1[2]), FadeIn(n1[2])])
        self.nar("The reason is the burst, because it lasts only about a second and a half, which is much shorter than even the shortest delay.", still())
        self.nar("With a delay, the whole burst is over before its first label arrives, so the model is blind exactly when it matters.", still())
        self.nar("Later bursts are caught better, as the right panel shows, where the gap narrows.", [FadeIn(h2), Create(ax2), GrowFromEdge(b2[0], DOWN), GrowFromEdge(b2[1], DOWN), GrowFromEdge(b2[2], DOWN), FadeIn(v2), FadeIn(n2)])
        self.nar("What we can do is notice the change earlier, from the labels that do arrive, and that is the job of a drift detector.", still())

    def sc24_ph_idea(self):
        title = ttl("What should a detector watch?")
        S = MEAS["drift_miss_share_8_seeds"]["settled"]
        sq = VGroup(*[Square(0.42, color=GREY_B, stroke_width=2) for _ in range(26)]).arrange(RIGHT, buff=0.08).shift(UP * 0.6)
        pattern = [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0]
        fills = VGroup(*[sq[i].copy().set_fill(REDc if pattern[i] else GRNc, 0.8) for i in range(26)])
        cut = DashedLine(sq[14].get_corner(UL) + LEFT * 0.04 + UP * 0.3, sq[14].get_corner(DL) + LEFT * 0.04 + DOWN * 0.3, color=GLD, stroke_width=3)
        k1 = Text("caught: 0", font_size=22, color=GRNc).move_to(LEFT * 4.2 + DOWN * 0.5)
        k2 = Text("missed: 1", font_size=22, color=REDc).move_to(LEFT * 1.8 + DOWN * 0.5)
        ill = Text("illustration of the signal", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        m1 = Text("average of the signal before the change: %s percent" % pct(S["before_change_30000"]), font_size=24, color=GRNc).move_to(DOWN * 1.4)
        m2 = Text("average in the next 10,000 events after it: %s percent" % pct(S["first_10000_after"]), font_size=24, color=REDc).move_to(DOWN * 2.0)
        meas = Text("measured, 8 streams", font_size=22, color=GOLD_E).move_to(DOWN * 2.6)
        self.nar("A detector needs a number to watch, and the choice of that number matters more than the detector.", [FadeIn(title)])
        self.nar("We watch what happens to the real bad events, one number for each of them.", [FadeIn(sq), still()])
        self.nar("The number is zero if the model caught the event, and one if it missed it.", [FadeIn(fills[:14]), FadeIn(k1), FadeIn(k2)])
        self.nar("Before the change, almost all the squares are green, and the share of red is small.", still())
        self.nar("After the change, red squares become frequent, and the average of the signal rises.", [Create(cut), FadeIn(fills[14:])])
        self.nar("The squares here are an illustration, but the two averages below are measured.", FadeIn(ill))
        self.nar("Before the change the model missed six and a half percent of the bad events, over eight streams.", FadeIn(m1))
        self.nar("In the ten thousand events after it, that share jumped to thirty two and a half percent.", [FadeIn(m2), FadeIn(meas)])
        self.nar("This signal needs labels, so it is available only for events whose label has arrived.", still())

    def sc25_ph_formula(self):
        title = ttl("Page-Hinkley, built term by term")
        seq = [0, 0, 1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 1]
        delta = 0.05
        lam = 1.5
        mm = []
        gap = []
        run = 0.0
        tot = 0.0
        low = 0.0
        for t, x in enumerate(seq):
            tot += x
            mean = tot / (t + 1)
            run += x - mean - delta
            if run < low:
                low = run
            mm.append(run)
            gap.append(run - low)
        alarm = [i for i in range(len(seq)) if gap[i] > lam][0]
        e1 = VGroup(M(r"\bar x_t", 32, col=BLUEc), M(r"=\frac{1}{t}\sum_{s\le t} x_s", 32, col=WHITE)).arrange(RIGHT, buff=0.15)
        e2 = VGroup(M(r"m_t", 32, col=GRNc), M(r"=\sum_{s\le t}\,(x_s - \bar x_s - \delta)", 32, col=WHITE)).arrange(RIGHT, buff=0.15)
        e3 = VGroup(M(r"M_t", 32, col=PUR), M(r"=\min_{s\le t} m_s", 32, col=WHITE)).arrange(RIGHT, buff=0.15)
        e4 = VGroup(M(r"m_t - M_t", 32, col=GLD), M(r"> \lambda\ \Rightarrow\ \text{alarm}", 32, col=WHITE)).arrange(RIGHT, buff=0.15)
        eqs = VGroup(e1, e2, e3, e4).arrange(DOWN, aligned_edge=LEFT, buff=0.25).shift(LEFT * 3.6 + UP * 0.4)
        base = DOWN * 1.3 + RIGHT * 0.5
        bars = VGroup(*[vbar(gap[i], 3.0, (REDc if gap[i] > lam else BLUEc), w=0.28, h=2.0, base=base + RIGHT * 0.4 * i) for i in range(len(seq))])
        sqs = VGroup(*[Square(0.34, color=(REDc if seq[i] else GRNc), stroke_width=2).set_fill(REDc if seq[i] else GRNc, 0.5).move_to(base + RIGHT * 0.4 * i + DOWN * 0.45) for i in range(len(seq))])
        thr = DashedLine(base + LEFT * 0.3 + UP * 2.0 * lam / 3.0, base + RIGHT * 5.6 + UP * 2.0 * lam / 3.0, color=GLD, stroke_width=3)
        tl = Text("threshold", font_size=20, color=GLD).next_to(thr, UP, buff=0.05).align_to(thr, RIGHT)
        ill = Text("worked example, made-up signal", font_size=22, color=GOLD_E).move_to(RIGHT * 3.0 + UP * 2.3)
        par = Text("delta = 0.05, lambda = 1.5", font_size=22, color=GREY_B).move_to(RIGHT * 3.0 + UP * 1.8)
        self.nar("The Page-Hinkley test is a classic that goes back to work by Page in the nineteen fifties. It looks for a rise in the average of a signal.", [FadeIn(title)], still())
        self.nar("First we keep the running average of the signal so far, which needs only a count and a sum.", FadeIn(e1))
        self.nar("Then we add up, event after event, how far each value lies above that running average, minus a small allowance delta.", FadeIn(e2))
        self.nar("We remember the lowest value this sum has ever had.", FadeIn(e3))
        self.nar("If the signal rises, the sum starts climbing away from its lowest value, and the gap between them grows.", still())
        self.nar("When the gap passes a threshold lambda, the test raises an alarm.", FadeIn(e4))
        self.nar("The picture shows a made-up signal of fourteen events with the gap computed by our own code, as red and green squares and blue bars.", [FadeIn(ill), FadeIn(par), FadeIn(sqs), Create(thr), FadeIn(tl)])
        self.nar("The gap stays small while the red squares are rare, and then it climbs as they become frequent.", LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.12))
        self.nar("The bars turn red at the first event where the gap passes the threshold.", Indicate(bars[alarm], color=REDc))
        self.nar("A test compares this fast version with a slow one that recomputes everything from scratch at each step, and the alarm is raised at the same event.", still())

    def sc26_ph_trace(self):
        title = ttl("Page-Hinkley on the measured stream")
        T = MEAS["detector_traces_seed7"]
        ch = T["change_position"]
        pts = [(p, v) for p, v in T["ph_stat"]][::5]
        ax = axes([30000, 200000, 50000], [0, 30, 10], 9.0, 3.0, DOWN * 0.1 + LEFT * 0.5)
        ln = poly(ax, pts, BLUEc, 4)
        thr = DashedLine(ax.c2p(30000, 4), ax.c2p(200000, 4), color=GLD, stroke_width=3)
        tl = Text("threshold 4", font_size=22, color=GLD).next_to(thr, UP, buff=0.05).align_to(thr, LEFT)
        cut = DashedLine(ax.c2p(ch, 0), ax.c2p(ch, 31), color=REDc, stroke_width=3)
        cl = Text("the change", font_size=22, color=REDc).next_to(cut.get_top() + DOWN * 0.3, LEFT, buff=0.1)
        first = [p for p, v in T["ph_stat"] if v > 4 and p >= ch][0]
        al = Dot(ax.c2p(first, 4), radius=0.12, color=REDc)
        at = Text("alarm, %s events after the change" % cnt(first - ch), font_size=22, color=REDc).move_to(RIGHT * 3.0 + UP * 2.2)
        yl = Text("gap between the sum and its lowest value", font_size=22, color=GREY_B).next_to(ax, UP, buff=0.1).shift(LEFT * 2.0)
        xl = Text("event number", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.1).shift(RIGHT * 3.5)
        tag = Text("measured", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        self.nar("Now we run the test on a measured stream, whose change comes at event number one hundred thousand.", [FadeIn(title), Create(ax), FadeIn(yl), FadeIn(xl), FadeIn(tag)])
        self.nar("The curve is the gap between the running sum and its lowest value, computed from the model's real misses.", cont(Create(ln), 4.0))
        self.nar("Before the change it wanders at a low level, and never gets close to the threshold of four.", [Create(thr), FadeIn(tl)])
        self.nar("The change happens here.", [Create(cut), FadeIn(cl)])
        self.nar("The curve shoots up at once and crosses the threshold shortly after the change.", [FadeIn(al), FadeIn(at)])
        self.nar("The alarm comes thirteen hundred events after the change, which is about two minutes of simulated time.", still())
        self.nar("Most of that wait is the wait for the first bad event, because nothing can be learned about a change before a bad event shows up.", still())
        self.nar("Across eight streams, the alarm came a median of nineteen hundred and forty five events after the change. The first bad event came at nineteen hundred and forty.", still(), still())
        self.nar("So the test noticed the change about five events after it first had a chance to.", still())

    def sc27_tw_idea(self):
        title = ttl("Two windows and a bound")
        T = MEAS["detector_traces_seed7"]
        n = 100
        dl = 0.01
        eps = T["tw_epsilon"]
        wr = Rectangle(width=3.4, height=0.9, color=BLUEc, stroke_width=4).move_to(LEFT * 3.0 + UP * 1.4)
        wc = Rectangle(width=3.4, height=0.9, color=REDc, stroke_width=4).next_to(wr, RIGHT, buff=0.05)
        tr = Text("reference window", font_size=22, color=BLUEc).next_to(wr, UP, buff=0.1)
        tc = Text("recent window", font_size=22, color=REDc).next_to(wc, UP, buff=0.1)
        sqs = VGroup(*[Square(0.2, color=GREY_B, stroke_width=1) for _ in range(30)]).arrange(RIGHT, buff=0.04).move_to((wr.get_center() + wc.get_center()) / 2)
        m1 = Text("average A", font_size=22, color=BLUEc).move_to(wr.get_center() + DOWN * 0.9)
        m2 = Text("average B", font_size=22, color=REDc).move_to(wc.get_center() + DOWN * 0.9)
        h1 = M(r"P\bigl(|B - A| \ge \varepsilon\bigr) \le 2\exp\!\Bigl(\frac{-2\varepsilon^2}{1/n_0 + 1/n_1}\Bigr)", 30, col=WHITE).shift(DOWN * 0.8)
        h2 = M(r"2\exp(\cdots) = \delta", 32, col=GLD).shift(DOWN * 1.7 + LEFT * 3.0)
        h3 = M(r"\varepsilon = \sqrt{\frac{1}{2}\Bigl(\frac{1}{n_0}+\frac{1}{n_1}\Bigr)\ln\frac{2}{\delta}}", 32, col=GLD).shift(DOWN * 1.7 + RIGHT * 2.6)
        tx = Text("textbook result (Hoeffding), not proved here", font_size=22, color=GOLD_E).move_to(DOWN * 2.6)
        ex = Text("n = 100 in each window, delta = 0.01 gives epsilon = %.4f" % eps, font_size=24, color=GRNc).move_to(DOWN * 3.15)
        self.nar("The second detector uses a different idea, which is simply to compare two windows of the signal.", [FadeIn(title), Create(wr), Create(wc), FadeIn(tr), FadeIn(tc)])
        self.nar("The reference window holds the older observations, and the recent window holds the newest, and both slide forward by one at each step.", [FadeIn(sqs), still()])
        self.nar("We compute the average of the signal in each window, called A and B.", [FadeIn(m1), FadeIn(m2)])
        self.nar("Hoeffding's inequality answers that for any signal between zero and one. It bounds the chance of a gap of at least epsilon by this expression.", FadeIn(h1), still())
        self.nar("We choose an allowed chance delta of false alarm, and set the bound equal to it.", FadeIn(h2))
        self.nar("Solving for epsilon gives the threshold, which shrinks when the windows get bigger and grows when delta gets smaller.", FadeIn(h3))
        self.nar("This is a standard result, so we mark it as textbook, but a test does check our code against the formula.", FadeIn(tx))
        self.nar("With one hundred observations in each window and delta of one in a hundred, the threshold is about point two three.", FadeIn(ex))
        self.nar("An alarm is raised when the two averages differ by more than that, in either direction.", still())

    def sc28_tw_trace(self):
        title = ttl("Two windows on the measured stream")
        T = MEAS["detector_traces_seed7"]
        ch = T["change_position"]
        eps = T["tw_epsilon"]
        pts = T["tw_diff"][::4]
        ax = axes([30000, 200000, 50000], [0, 0.6, 0.2], 9.0, 3.0, DOWN * 0.1 + LEFT * 0.5)
        ln = poly(ax, pts, GRNc, 4)
        thr = DashedLine(ax.c2p(30000, eps), ax.c2p(200000, eps), color=GLD, stroke_width=3)
        tl = Text("epsilon = %.2f" % eps, font_size=22, color=GLD).next_to(thr, UP, buff=0.05).align_to(thr, LEFT)
        cut = DashedLine(ax.c2p(ch, 0), ax.c2p(ch, 0.62), color=REDc, stroke_width=3)
        cl = Text("the change", font_size=22, color=REDc).next_to(cut.get_top() + DOWN * 0.3, LEFT, buff=0.1)
        first = [p for p, v in T["tw_diff"] if v > eps and p >= ch][0]
        al = Dot(ax.c2p(first, eps), radius=0.12, color=REDc)
        at = Text("alarm, %s events after the change" % cnt(first - ch), font_size=22, color=REDc).move_to(RIGHT * 3.0 + UP * 2.2)
        yl = Text("difference between the two averages", font_size=22, color=GREY_B).next_to(ax, UP, buff=0.1).shift(LEFT * 2.3)
        tag = Text("measured, same stream as before", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        D = MEAS["detectors_drift_8_seeds"]
        last = D[-1]
        res = Text("n = 100, delta = 0.01 over 8 streams: found %d of 8, worst delay %s events" % (last["found"], cnt(last["delay_events_max"])), font_size=22, color=WHITE).move_to(DOWN * 2.85)
        self.nar("Here is the second detector on the same measured stream.", [FadeIn(title), Create(ax), FadeIn(yl), FadeIn(tag)])
        self.nar("The curve is the absolute difference between the two window averages.", cont(Create(ln), 4.0))
        self.nar("The dashed line is the threshold epsilon from the bound.", [Create(thr), FadeIn(tl)])
        self.nar("After the change it rises and crosses.", [Create(cut), FadeIn(cl), FadeIn(al), FadeIn(at)])
        self.nar("The alarm comes later than the Page-Hinkley alarm, because the recent window has to fill with enough observations before the difference is big enough.", still())
        self.nar("The reason is that the bound has to hold for any signal, so it is cautious and it needs a big difference.", still())
        self.nar("Over eight streams with these settings, the test found the change in seven, and missed one within the stretch we watched.", FadeIn(res))
        self.nar("Its worst delay was nearly twenty thousand events, which is more than half an hour of simulated time.", still())

    def sc29_detect_measured(self):
        title = ttl("False alarms against delay")
        N = MEAS["detectors_no_drift"]["rows"]
        Dd = MEAS["detectors_drift_8_seeds"]
        rows = [["detector and settings", "false alarms per 100,000", "median delay", "worst delay"]]
        for i in range(len(N)):
            n = N[i]
            d = Dd[i]
            p = n["params"]
            if n["detector"] == "PH":
                nm = "Page-Hinkley, lambda %g" % p["lambda"]
            else:
                nm = "two windows, n %d, delta %g" % (p["n_each"], p["delta"])
            md = cnt(int(d["delay_events_median"]))
            rows.append([nm, "%.2f" % n["false_alarms_per_100k_events"], md, cnt(d["delay_events_max"])])
        tb = rows_table(rows, [-6.3, -0.4, 2.7, 5.2], 2.2, 0.43, 20, [WHITE, GOLD_E, GRNc, REDc])
        tag = Text("measured: 570,000 events without a change, 8 streams with a change", font_size=22, color=GOLD_E).move_to(DOWN * 2.8)
        hl = SurroundingRectangle(tb[3], color=GLD, buff=0.06)
        E = MEAS["two_window_on_all_event_error_stream"]
        b1 = vbar(E["mean_error_rate_before"], 0.1, REDc, w=1.0, h=1.6, base=LEFT * 1.0 + DOWN * 1.5)
        b2 = vbar(E["mean_error_rate_first_20000_after"], 0.1, BLUEc, w=1.0, h=1.6, base=RIGHT * 1.0 + DOWN * 1.5)
        axb = Line(LEFT * 2.0 + DOWN * 1.5, RIGHT * 2.0 + DOWN * 1.5, color=GREY_B, stroke_width=3)
        t1 = Text("before: %s%%" % pct(E["mean_error_rate_before"]), font_size=22, color=REDc).next_to(b1, UP, buff=0.08)
        t2 = Text("after: %s%%" % pct(E["mean_error_rate_first_20000_after"]), font_size=22, color=BLUEc).next_to(b2, UP, buff=0.08)
        cap = Text("share of all events judged wrongly, whole stream", font_size=22, color=GREY_B).move_to(UP * 1.4)
        self.nar("Detectors are judged by two numbers that pull in opposite directions, how often they cry wolf, and how long they take to notice a real change.", [FadeIn(title), FadeIn(tb[0])])
        self.nar("To measure false alarms, we ran each detector over a stream of six hundred thousand events with no change at all, after a warm up.", [FadeIn(tb[1:5]), FadeIn(tag)])
        self.nar("Page-Hinkley with a low threshold, lambda of one, cried wolf sixteen times per hundred thousand events.", Indicate(tb[1], color=GLD))
        self.nar("Raising lambda to four cut that to about a third of an alarm, and eight gave none.", Create(hl))
        self.nar("The delay column barely moves with lambda, because the sum jumps quickly once misses arrive, so a higher threshold is cheap here.", still())
        self.nar("The two window test raised no false alarm at all, in every setting, which shows how cautious the bound is.", FadeIn(tb[5:10]))
        self.nar("But its delay is longer. With the smallest delta it was more than four times slower than Page-Hinkley, and once it did not find the change in time.", still(), still())
        self.nar("In our setting, Page-Hinkley with a threshold of eight matched the zero false alarms of the bound, and was just as quick as with lower thresholds.", still())
        self.nar("One more lesson concerns the signal, because we first tried watching the share of all events judged wrongly.", [FadeOut(tb), FadeOut(hl), FadeOut(tag)])
        self.nar("That share went from seven point three percent to four point two after the change, so it fell.", [Create(axb), FadeIn(cap), GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), FadeIn(t1), FadeIn(t2)])
        self.nar("The misses rose, so the false alarms must have fallen by more, and the false alarms are so many that they hide the misses.", still())

    def sc30_recovery(self):
        title = ttl("Reacting to the alarm")
        C = MEAS["recovery_curve_seed7"]
        ch = MEAS["drift_curve_seed7"]["change_position"]
        rn = C["none"]["rows"][16:30]
        rb = C["boost"]["rows"][16:30]
        ax = axes([80000, 150000, 10000], [0, 40, 10], 8.6, 2.6, DOWN * 0.0 + LEFT * 0.8)
        l1 = poly(ax, [(r["start"] + 2500, r["missed"]) for r in rn], REDc)
        l2 = poly(ax, [(r["start"] + 2500, r["missed"]) for r in rb], GRNc)
        cut = DashedLine(ax.c2p(ch, 0), ax.c2p(ch, 42), color=GLD, stroke_width=3)
        cl = Text("the change", font_size=22, color=GLD).next_to(cut.get_top() + DOWN * 0.3, LEFT, buff=0.1)
        alarm = C["boost"]["alarms"][0]
        am = Dot(ax.c2p(alarm, 0), radius=0.12, color=GRNc)
        at = Text("alarm", font_size=22, color=GRNc).next_to(am, DOWN, buff=0.15)
        k1 = Text("do nothing", font_size=22, color=REDc).move_to(RIGHT * 4.8 + UP * 1.3)
        k2 = Text("restart the step after the alarm", font_size=22, color=GRNc).move_to(RIGHT * 4.3 + UP * 0.8)
        yl = Text("bad events missed per 5,000 events", font_size=22, color=GREY_B).next_to(ax, UP, buff=0.05).shift(LEFT * 1.8)
        tag = Text("measured, one stream", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        R = MEAS["recovery_8_seeds_first_40000_events_after_change"]["strategies"]
        names = [("do nothing", "none", REDc), ("restart step", "boost", GRNc), ("restart and wipe", "reset", PUR), ("restart at the true change", "oracle", GOLD_E)]
        base = DOWN * 1.2 + LEFT * 5.6
        bars = VGroup(*[vbar(R[k]["missed"], 60.0, c, w=0.8, h=2.4, base=base + RIGHT * 2.9 * i) for i, (nm, k, c) in enumerate(names)])
        axb = Line(base + LEFT * 0.7, base + RIGHT * 11.0, color=GREY_B, stroke_width=3)
        vt = VGroup(*[Text("%.1f" % R[k]["missed"], font_size=24, color=c).next_to(bars[i], UP, buff=0.08) for i, (nm, k, c) in enumerate(names)])
        nt = VGroup(*[Text(nm, font_size=20, color=c).move_to(base + RIGHT * 2.9 * i + DOWN * 0.3) for i, (nm, k, c) in enumerate(names)])
        st = VGroup(*[Text("%d wrongly raised" % round(R[k]["wrongly_raised"]), font_size=20, color=GREY_B).move_to(base + RIGHT * 2.9 * i + DOWN * 0.7) for i, (nm, k, c) in enumerate(names)])
        cap = Text("bad events missed in the 40,000 events after the change, average of 8 streams", font_size=22, color=GREY_B).move_to(UP * 2.3)
        self.nar("An alarm is only useful if something happens because of it, so we tried three reactions.", [FadeIn(title), Create(ax), FadeIn(yl), FadeIn(tag)])
        self.nar("The first is to do nothing, which gives the red curve, with a tall peak after the change.", [Create(cut), FadeIn(cl), cont(Create(l1), 2.5), FadeIn(k1)])
        self.nar("The second restarts the shrinking schedule of the step size when the alarm fires, which lets the model move quickly again, keeping its weights.", [FadeIn(am), FadeIn(at), cont(Create(l2), 2.5), FadeIn(k2)])
        self.nar("The green curve is much lower, because the model learns the bursts almost at once.", Indicate(l2, color=GRNc))
        self.nar("Now the same comparison over eight streams.", [FadeOut(ax), FadeOut(yl), FadeOut(cut), FadeOut(cl), FadeOut(l1), FadeOut(l2), FadeOut(am), FadeOut(at), FadeOut(k1), FadeOut(k2), FadeOut(tag), FadeIn(cap), Create(axb)])
        self.nar("Doing nothing misses fifty five of the bad events in the forty thousand events after the change.", [GrowFromEdge(bars[0], DOWN), FadeIn(vt[0]), FadeIn(nt[0]), FadeIn(st[0])])
        self.nar("Restarting the step after the alarm halves that to twenty seven and a half. It also cuts the wrongly raised alerts from nine hundred and fifty to three hundred and thirty three.", [GrowFromEdge(bars[1], DOWN), FadeIn(vt[1]), FadeIn(nt[1])], FadeIn(st[1]))
        self.nar("Restarting and also wiping the weights does just as well on misses, but it raises more wrongly raised alerts, because it forgets everything useful.", [GrowFromEdge(bars[2], DOWN), FadeIn(vt[2]), FadeIn(nt[2]), FadeIn(st[2])])
        self.nar("The last bar is a cheat that restarts at the true moment of the change, which a real engine cannot know.", [GrowFromEdge(bars[3], DOWN), FadeIn(vt[3]), FadeIn(nt[3]), FadeIn(st[3])])
        self.nar("That is the full loop, a settled model for calm times, a detector watching its misses, and a restart when the world moves.", still())
