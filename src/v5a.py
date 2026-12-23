import json
from common import *
from kit.layout import LayoutMixin
from components.primitives import *

MEAS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine_code", "measured_v5.json")))
ASSUME = "ASSUMPTION: made-up cost units"


def ttl(s, col=GLD, fs=36):
    return Text(s, font_size=fs, color=col).to_edge(UP, buff=0.5)


def tag(s, col=GOLD_E, corner=DR):
    return Text(s, font_size=20, color=col).to_corner(corner, buff=0.4)


def MP(parts, fs=36, col=WHITE, cmap=None):
    return MathTex(*parts, font_size=fs, color=col, tex_to_color_map=cmap or {})


def axes(xr, yr, w, h, shift=ORIGIN):
    return Axes(x_range=xr, y_range=yr, x_length=w, y_length=h, axis_config={"color": GREY_B, "include_ticks": False, "include_numbers": False}).shift(shift)


def fit(m, w=12.0):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def comma(x):
    return "{:,.0f}".format(x)


def bars_from(counts, col, width, height, origin, vmax=None):
    mx = vmax or max(counts)
    bw = width / len(counts)
    g = VGroup()
    for i, c in enumerate(counts):
        h = max(height * c / mx, 0.02)
        r = Rectangle(width=bw * 0.9, height=h, color=col, stroke_width=0).set_fill(col, 0.85)
        r.move_to(np.array([origin[0] + bw * (i + 0.5), origin[1] + h / 2, 0]))
        g.add(r)
    return g


class Wa:
    def sc00_title(self):
        t = Text("Thinking while the events arrive", font_size=44, color=GLD).shift(UP * 0.5)
        sub = Text("Video 5: Deciding and measuring", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
        ln = Line(LEFT * 5, RIGHT * 5, color=GREY_B, stroke_width=3).shift(DOWN * 1.4)
        dots = VGroup(*[Dot(LEFT * 5 + RIGHT * 1.25 * i + DOWN * 1.4, radius=0.11, color=(REDc if i == 5 else BLUEc)) for i in range(9)])
        self.play(FadeIn(t), run_time=1.5)
        self.play(FadeIn(sub), Create(ln), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.2), run_time=1.5)
        self.wait(1.5)

    def sc01_recap(self):
        title = ttl("Where we are")
        names = [("Ingest", "stream", BLUEc), ("Windows", "database", BLUEc), ("Sketches", "chip", PUR), ("Learner", "brain", GRNc), ("Drift", "bell", REDc), ("Decide", "gear", GLD)]
        ns = [node(n, k, c, w=1.9, h=1.6, fs=22) for n, k, c in names]
        row = VGroup(*ns).arrange(RIGHT, buff=0.35).shift(UP * 0.7)
        links = [link(ns[i], ns[i + 1]) for i in range(5)]
        meas = node("Measure", "document", GRNc, w=2.4, h=1.6, fs=22).shift(DOWN * 1.6 + RIGHT * 3.2)
        arrow = Arrow(ns[5].get_bottom(), meas.get_top(), color=GREY_B, buff=0.1, stroke_width=3)
        own = Text("today: our own tiny scorer, so this video stands alone", font_size=24, color=GLD).shift(DOWN * 1.6 + LEFT * 2.2)
        q = Text("what do we DO with a score, and how do we MEASURE the result?", font_size=26, color=WHITE).shift(DOWN * 3.0)
        self.nar("Our engine has six boxes, and the last one is called decide.", [FadeIn(title), LaggedStart(*[FadeIn(n) for n in ns], lag_ratio=0.15), LaggedStart(*[Create(l) for l in links], lag_ratio=0.1)])
        self.nar("Everything before it turns a stream of events into numbers that describe what is going on.", Indicate(ns[0], color=BLUEc))
        self.nar("The decide box takes a number and turns it into an action, and that is the first half of today.", Indicate(ns[5], color=GLD))
        self.nar("The second half is measuring, which means judging the whole engine honestly, the way it would have run live.", [FadeIn(meas), Create(arrow)])
        self.nar("This video does not depend on the others being finished, so we build our own very small scorer here.", FadeIn(own))
        self.nar("It is simple on purpose, because today the topic is what to do with a score, and not how to make the score better.", still())
        self.nar("Everything we show comes from code that we wrote, tested first, and ran on the simulated stream.", still())
        self.nar("So there are two questions for today.", FadeIn(q))
        self.nar("First, what should the engine do with a score, and what will a mistake cost.", Indicate(ns[5], color=GLD))
        self.nar("Second, how do we measure the result without fooling ourselves.", Indicate(meas, color=GRNc))

    def sc02_score_to_action(self):
        title = ttl("From a score to an action")
        gear = node("Scorer", "gear", GLD, w=2.2, h=1.6, fs=22).shift(LEFT * 2.6 + UP * 0.8)
        src = Line(LEFT * 6.2 + UP * 0.8, gear.get_left(), color=GREY_B, stroke_width=3)
        evs = VGroup(*[Dot(LEFT * (5.6 - 0.9 * i) + UP * 0.8, radius=0.1, color=(REDc if i == 3 else BLUEc)) for i in range(4)])
        bar = Rectangle(width=4.0, height=0.35, color=GREY_B, stroke_width=3).shift(RIGHT * 2.8 + UP * 1.6)
        lo = Text("0", font_size=22, color=GREY_B).next_to(bar, LEFT, buff=0.15)
        hi = Text("1", font_size=22, color=GREY_B).next_to(bar, RIGHT, buff=0.15)
        pl = Text("score p: how likely this event is bad", font_size=24, color=GLD).next_to(bar, UP, buff=0.2)
        marker = Triangle(color=GLD, fill_opacity=1).scale(0.12).rotate(PI).move_to(bar.get_left() + RIGHT * 0.3 + UP * 0.35)
        lanes = VGroup(card("ignore", GREY_B, w=2.6, h=0.9), card("ask for help", PUR, w=2.9, h=0.9), card("raise an alert", REDc, w=3.2, h=0.9)).arrange(RIGHT, buff=0.4).shift(DOWN * 1.0)
        cut1 = DashedLine(bar.get_left() + RIGHT * 0.5 + DOWN * 0.3, lanes[0].get_top() + RIGHT * 1.0, color=GREY_B)
        cut2 = DashedLine(bar.get_left() + RIGHT * 2.6 + DOWN * 0.3, lanes[2].get_top() + LEFT * 0.4, color=GREY_B)
        note = Text("where to cut the bar is the whole question", font_size=26, color=WHITE).shift(DOWN * 2.4)
        helper = Text("helper = a stand-in for a language model, no real model is called", font_size=22, color=GOLD_E).shift(DOWN * 3.0)
        self.nar("An event arrives, and a scorer looks at it and gives back one number between zero and one.", [FadeIn(title), Create(src), FadeIn(gear), LaggedStart(*[FadeIn(d) for d in evs], lag_ratio=0.2)])
        self.nar("We call the number p, and read it as how likely this event is to be bad.", [Create(bar), FadeIn(lo), FadeIn(hi), FadeIn(pl)])
        self.nar("A low p means the event looks like all the ordinary ones.", marker.animate.move_to(bar.get_left() + RIGHT * 0.3 + UP * 0.35))
        self.nar("A high p means it looks like the bad ones we saw before.", marker.animate.move_to(bar.get_right() + LEFT * 0.3 + UP * 0.35))
        self.nar("But a number is not an action, so the engine needs a rule that turns the bar into three choices.", FadeIn(lanes))
        self.nar("Low scores are ignored, high scores raise an alert for a person to look at, and the middle is the interesting part.", [Create(cut1), Create(cut2)])
        self.nar("In the middle the engine is unsure, so it can ask a helper, which in the real system would be a language model.", [Indicate(lanes[1], color=PUR), FadeIn(helper)])
        self.nar("In this video the helper is only a stand-in with an assumed chance of being right, and we never call a real language model.", still())
        self.nar("Where exactly to cut the bar is the whole question, and we will answer it with a price tag on every mistake.", FadeIn(note))

    def sc03_our_scorer(self):
        title = ttl("Our tiny scorer, kept simple on purpose")
        eq = MP(["z", "=", "b", "+", "w_1", r"\ln(\text{amount})", "+", "w_2", r"\ln(1+n_{\text{recent}})"], 38).shift(UP * 1.7)
        p_eq = MP(["p", "=", r"\frac{1}{1+e^{-z}}"], 38).shift(UP * 0.4)
        upd = MP(["w", r"\leftarrow", "w", "-", r"\eta", r"\cdot", r"\text{weight}", r"\cdot", "(p-y)", r"\cdot", "x"], 34, col=WHITE).shift(DOWN * 1.0)
        wt = MP([r"\text{weight}=10\ \text{if bad},\quad 1\ \text{if not}"], 30, col=GLD).shift(DOWN * 2.0)
        fw = MEAS["scorer"]["final_weights_bias_logamount_userrate"]
        res = Text("after the replay: b = %.2f, w1 = %.2f, w2 = %.2f" % tuple(fw), font_size=24, color=GRNc).shift(DOWN * 2.9)
        read = Text("the recent-rate weight is near zero: in the simulator only the amount carries the signal", font_size=22, color=GOLD_E).shift(DOWN * 3.4)
        self.nar("The scorer has two inputs, the size of the payment and how many events the same user sent in the last minute.", [FadeIn(title), Write(eq[0:3])])
        self.nar("It takes the logarithm of the amount, because bad amounts are several times larger and a logarithm turns a ratio into a distance.", Write(eq[3:6]))
        self.nar("The second input is the recent count, with one added so that a quiet user gives zero and not a mathematical error.", Write(eq[6:9]))
        self.nar("The weights b, w one, and w two are numbers the scorer learns, and z is a raw score that can be any size.", Indicate(VGroup(eq[2], eq[4], eq[7]), color=GLD))
        self.nar("The logistic curve squeezes z into a probability between zero and one.", Write(p_eq))
        self.nar("Learning is stochastic gradient descent: each time a label arrives, nudge every weight a little against the error.", Write(upd))
        self.nar("Bad events are rare, so a bad event counts ten times as much as a normal one, which is called a class weight.", Write(wt))
        self.nar("We checked this update against a numeric slope of the loss, and against a slow twin that recomputes everything the long way.", still())
        self.nar("After the whole replay the weights came out as you see.", FadeIn(res))
        self.nar("The weight on the recent count is close to zero.", FadeIn(read))
        self.nar("In this simulator only the amount tells bad from good, and the learner found that out by itself.", still())

    def sc04_histograms(self):
        title = ttl("Two crowds of scores, one moving line")
        H = MEAS["histogram_log10_p"]
        good = H["good"]
        bad = H["bad"]
        W = 7.4
        x0 = -6.0
        gb = bars_from(good, BLUEc, W, 1.5, np.array([x0, 0.55, 0]))
        bb = bars_from(bad, REDc, W, 1.5, np.array([x0, -2.0, 0]))
        base1 = Line(np.array([x0, 0.55, 0]), np.array([x0 + W, 0.55, 0]), color=GREY_B, stroke_width=2)
        base2 = Line(np.array([x0, -2.0, 0]), np.array([x0 + W, -2.0, 0]), color=GREY_B, stroke_width=2)
        l1 = Text("normal events, 160,000 scored", font_size=22, color=BLUEc).move_to(np.array([x0 + 2.6, 2.35, 0]))
        l2 = Text("bad events, 1,661 (own height scale)", font_size=22, color=REDc).move_to(np.array([x0 + 3.0, -0.2, 0]))
        ex = Text("score p from tiny to near one (log scale)", font_size=22, color=GREY_B).move_to(np.array([x0 + 3.7, -2.45, 0]))
        k = ValueTracker(0)
        bw = W / 20.0

        def xline():
            return x0 + bw * k.get_value()

        line = always_redraw(lambda: DashedLine(np.array([xline(), 2.0, 0]), np.array([xline(), -2.1, 0]), color=GLD, stroke_width=4))

        def cum(hist, above):
            i = int(round(k.get_value()))
            return sum(hist[i:]) if above else sum(hist[:i])

        def cnt(label, fn, col, y):
            return always_redraw(lambda: Text("%s  %s" % (label, comma(fn())), font_size=26, color=col).move_to(np.array([4.1, y, 0])))

        c1 = cnt("caught", lambda: cum(bad, True), GRNc, 1.6)
        c2 = cnt("wrongly raised", lambda: cum(good, True), REDc, 0.8)
        c3 = cnt("missed", lambda: cum(bad, False), GLD, 0.0)
        thr = always_redraw(lambda: Text("alert if p is above %.3g" % (10 ** (-5.0 + 0.25 * int(round(k.get_value()))) if int(round(k.get_value())) < 20 else 1.0), font_size=24, color=GLD).move_to(np.array([4.1, -1.2, 0])))
        note = Text("counts from the measured replay, per bar", font_size=20, color=GOLD_E).to_corner(DR, buff=0.4)
        self.nar("This picture comes from our replay of a hundred and sixty thousand events, each with a score.", [FadeIn(title), FadeIn(gb), Create(base1), FadeIn(l1), FadeIn(note)])
        self.nar("The blue bars show where the scores of normal events fall, and most of them sit far to the left at tiny values.", still())
        self.nar("The red bars show the scores of the bad events, which sit mostly on the right, but a few hide among the normal ones.", [FadeIn(bb), Create(base2), FadeIn(l2), FadeIn(ex)])
        self.nar("Now place a threshold line, and alert on everything to its right.", [Create(line), FadeIn(thr)])
        self.nar("Every event to the right of the line is either caught, if it was bad, or wrongly raised, if it was normal.", [FadeIn(c1), FadeIn(c2)])
        self.nar("Every bad event to the left of the line is missed.", FadeIn(c3))
        self.nar("With the line far to the left we catch nearly every bad event, but we raise a huge number of wrong alerts.", k.animate.set_value(8))
        self.nar("Slide the line to the right and the wrong alerts fall quickly, while the missed events slowly grow.", k.animate.set_value(15))
        self.nar("Push it too far and we alert on almost nothing, so almost every bad event is missed.", k.animate.set_value(18))
        self.nar("No position makes all three counts small at once, so we need a rule to choose, and that rule needs prices.", k.animate.set_value(13))

    def sc05_replay_idea(self):
        title = ttl("Replay: pretend it is live")
        tape = Line(LEFT * 6.2 + DOWN * 0.2, RIGHT * 6.2 + DOWN * 0.2, color=GREY_B, stroke_width=3)
        cols = [BLUEc, BLUEc, BLUEc, REDc, BLUEc, BLUEc, REDc, BLUEc, BLUEc, BLUEc, BLUEc]
        dots = VGroup(*[Dot(LEFT * 5.5 + RIGHT * 1.1 * i + DOWN * 0.2, radius=0.13, color=cols[i]) for i in range(11)])
        now = Triangle(color=GLD, fill_opacity=1).scale(0.2).rotate(PI).move_to(dots[3].get_center() + UP * 0.6)
        nowl = Text("now", font_size=22, color=GLD).next_to(now, UP, buff=0.1)
        curtain = Rectangle(width=6.2, height=1.3, color=GREY_B, stroke_width=3).set_fill(BG, 1.0).move_to(dots[8].get_center() + DOWN * 0.0)
        cl = Text("the future is hidden", font_size=22, color=GREY_B).move_to(curtain)
        eng = node("Engine", "gear", GLD, w=2.2, h=1.5, fs=22).shift(DOWN * 2.0 + LEFT * 3.5)
        shown = Text("sees: time, user, amount", font_size=24, color=GRNc).next_to(eng, RIGHT, buff=0.4)
        hid = Text("never sees: the label bad or normal", font_size=24, color=REDc).next_to(shown, DOWN, buff=0.2).align_to(shown, LEFT)
        why = Text("a record of the past, played back in arrival order", font_size=26, color=WHITE).shift(UP * 2.3)
        self.nar("To judge the engine honestly we must test it the way it will really be used, one event at a time.", [FadeIn(title), Create(tape), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.05)])
        self.nar("So we keep a recorded stream, where the truth about every event is known, and play it back in the order it arrived.", FadeIn(why))
        self.nar("That is a replay, and it has a clock that moves along the tape.", [FadeIn(now), FadeIn(nowl)])
        self.nar("Everything to the left of the clock has already happened, and the engine may use it.", Indicate(dots[0:3], color=GLD))
        self.nar("Everything to the right is the future, and we hide it behind a curtain.", [FadeIn(curtain), FadeIn(cl)])
        self.nar("The engine gets a copy of the event with only the fields a real system would have, which are the time, the user, and the amount.", [FadeIn(eng), FadeIn(shown)])
        self.nar("The label that says bad or normal is kept by the evaluator, outside the engine, and the engine never gets to look at it.", FadeIn(hid))
        self.nar("We even test that rule, by checking the exact set of fields handed over, and that the word bad is not one of them.", still())
        self.nar("When the replay is over, we compare what the engine decided with the truth, and that gives the scores.", still())

    def sc06_replay_loop(self):
        title = ttl("One turn of the replay loop")
        steps = ["1. take the next event, in arrival order", "2. release labels whose delay has passed, and learn from them", "3. show the engine the event without its label", "4. store the score the engine gave", "5. put this event's label in the queue for later"]
        cols = [BLUEc, GRNc, GLD, PUR, REDc]
        boxes = VGroup(*[card(s, cols[i], w=8.4, h=0.72, fs=22) for i, s in enumerate(steps)]).arrange(DOWN, buff=0.18).shift(LEFT * 1.8 + DOWN * 0.1)
        q = VGroup(*[Rectangle(width=1.4, height=0.5, color=REDc, stroke_width=3) for _ in range(3)]).arrange(DOWN, buff=0.1).shift(RIGHT * 5.0 + DOWN * 0.1)
        ql = Text("label queue", font_size=22, color=REDc).next_to(q, UP, buff=0.15)
        qt = VGroup(*[Text(t, font_size=20, color=WHITE).move_to(q[i]) for i, t in enumerate(["t+D", "t+D", "t+D"])])
        end = Text("after the last event: score everything at once", font_size=26, color=GRNc).shift(DOWN * 3.0)
        qarrow = Arrow(boxes[4].get_right(), q[2].get_left(), color=REDc, buff=0.1, stroke_width=3)
        self.nar("Here is one turn of the loop, and the same five steps run for every event in the recording.", [FadeIn(title), FadeIn(boxes[0])])
        self.nar("First, take the next event in arrival order, which is the order a live system would see.", Indicate(boxes[0], color=BLUEc))
        self.nar("Second, look in the label queue, and for every label whose waiting time is over, hand it to the learner.", [FadeIn(boxes[1]), FadeIn(q), FadeIn(ql), FadeIn(qt)])
        self.nar("The learner can only learn from labels that a real system would already have received by now.", Indicate(boxes[1], color=GRNc))
        self.nar("Third, show the engine the event without its label and ask for a score.", FadeIn(boxes[2]))
        self.nar("Fourth, write the score down next to the true label, which the evaluator keeps for the final comparison.", FadeIn(boxes[3]))
        self.nar("Fifth, put this event's own label into the queue, marked with the time at which it may be released.", [FadeIn(boxes[4]), Create(qarrow)])
        self.nar("The order of these steps matters, because scoring before learning means an event can never teach the engine about itself.", Indicate(boxes[1], color=GRNc))
        self.nar("When the recording ends, we score all the stored pairs of decision and truth in one go.", FadeIn(end))
        self.nar("We wrote this loop quickly with a priority queue, and again slowly, by rescanning all earlier events for every event.", still())
        self.nar("The two versions gave exactly the same scores and the same order of learning, which is test number one for the replay.", still())
