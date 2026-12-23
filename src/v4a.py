import json
import math
from common import *
from kit.layout import LayoutMixin
from components.primitives import *

MEAS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine_code", "measured_v4.json")))


def ttl(s, col=GLD, fs=36):
    return Text(s, font_size=fs, color=col).to_edge(UP, buff=0.5)


def vbar(v, vmax, col, w=0.6, h=2.4, base=ORIGIN, op=0.85):
    hh = max(abs(h * v / vmax), 0.03)
    sgn = 1.0 if v >= 0 else -1.0
    r = Rectangle(width=w, height=hh, color=col, stroke_width=0).set_fill(col, op)
    r.move_to(base + UP * sgn * hh / 2)
    return r


def pct(v, d=1):
    return ("%." + str(d) + "f") % (100 * v)


def rows_table(rows, xs, y0, dy, fs=22, cols=None, head_col=GLD, left_cols=(0,)):
    g = VGroup()
    for i, row in enumerate(rows):
        rg = VGroup()
        for j, cell in enumerate(row):
            c = head_col if i == 0 else (cols[j] if cols else WHITE)
            t = Text(str(cell), font_size=fs, color=c)
            t.move_to(RIGHT * xs[j] + UP * (y0 - dy * i))
            if j in left_cols:
                t.align_to(RIGHT * xs[j], LEFT)
            rg.add(t)
        g.add(rg)
    return g


class Wa:
    def sc00_title(self):
        t = Text("Thinking while the events arrive", font_size=44, color=GLD).shift(UP * 0.5)
        sub = Text("Video 4: Learning on the stream", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
        base = DOWN * 1.8 + LEFT * 2.0
        bs = VGroup(*[vbar(v, 3.0, c, w=0.5, h=1.2, base=base + RIGHT * 1.3 * i) for i, (v, c) in enumerate([(1.0, BLUEc), (2.6, GRNc), (0.5, PUR), (-1.8, REDc)])])
        ln = Line(base + LEFT * 0.6, base + RIGHT * 4.5, color=GREY_B, stroke_width=3)
        self.play(FadeIn(t), run_time=1.5)
        self.play(FadeIn(sub), Create(ln), run_time=1.5)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN if b.get_center()[1] > base[1] else UP) for b in bs], lag_ratio=0.2), run_time=1.5)
        self.wait(1.5)

    def sc01_recap(self):
        title = ttl("Where we are")
        names = [("Ingest", "stream", GRNc), ("Windows", "database", GRNc), ("Sketches", "chip", GRNc), ("Learner", "brain", GLD), ("Drift", "bell", GLD), ("Decide", "gear", GREY_B)]
        ns = [node(n, k, c, w=1.9, h=1.6, fs=22) for n, k, c in names]
        row = VGroup(*ns).arrange(RIGHT, buff=0.35).shift(UP * 0.3)
        links = [link(ns[i], ns[i + 1]) for i in range(5)]
        key = VGroup(Text("built and tested", font_size=22, color=GRNc), Text("today", font_size=22, color=GLD), Text("next video", font_size=22, color=GREY_B)).arrange(RIGHT, buff=0.8).shift(DOWN * 1.6)
        goal = Text("one event at a time, fixed memory, checked against an exact twin", font_size=24, color=WHITE).shift(DOWN * 2.5)
        self.nar("In the first three videos we built the front half of the engine.", [FadeIn(title), LaggedStart(*[FadeIn(n) for n in ns[:3]], lag_ratio=0.15), LaggedStart(*[Create(l) for l in links[:2]], lag_ratio=0.2)])
        self.nar("Video one set the problem and the simulator, video two handled time and windows, and video three added sketches.", [FadeIn(key[0]), Indicate(ns[0], color=GRNc), Indicate(ns[1], color=GRNc), Indicate(ns[2], color=GRNc)])
        self.nar("Together they turn a stream that never ends into a few small numbers, using memory that does not grow.", [Create(links[2]), still()])
        self.nar("Today we use those numbers, and we build the next two boxes.", [FadeIn(ns[3]), FadeIn(ns[4]), FadeIn(key[1])])
        self.nar("The fourth box is a learner that gives every event a score for how bad it looks.", [Create(links[3]), Indicate(ns[3], color=GLD)])
        self.nar("The fifth box notices the moment when that score stops being trustworthy, because the world has changed.", [Create(links[4]), Indicate(ns[4], color=GLD)])
        self.nar("The last box, which decides what to do with a score, is the subject of the next video.", [FadeIn(ns[5]), FadeIn(key[2])])
        self.nar("Both boxes must work on one event at a time, with a fixed amount of memory.", FadeIn(goal))
        self.nar("As before, every part is written from scratch and tested against a slow exact version.", still())

    def sc02_loop(self):
        title = ttl("What the learner does")
        ev = node("Event", "stream", BLUEc, w=1.9, h=1.5, fs=22)
        fe = node("Features", "chip", PUR, w=1.9, h=1.5, fs=22)
        mo = node("Model", "brain", GLD, w=1.9, h=1.5, fs=22)
        al = node("Alert?", "bell", REDc, w=1.9, h=1.5, fs=22)
        row = VGroup(ev, fe, mo, al).arrange(RIGHT, buff=0.8).shift(UP * 0.7)
        ls = [link(row[i], row[i + 1]) for i in range(3)]
        lab_node = node("Label", "document", GRNc, w=1.9, h=1.5, fs=22).shift(DOWN * 1.9 + RIGHT * 1.2)
        back = DashedLine(lab_node.get_top(), mo.get_bottom(), color=GRNc, stroke_width=4)
        later = Text("arrives later", font_size=24, color=GRNc).next_to(lab_node, LEFT, buff=0.4)
        nudge = Text("a small nudge to the model", font_size=24, color=GRNc).next_to(back, RIGHT, buff=0.3)
        d1, a1 = packet(ev.get_center(), fe.get_center(), BLUEc, 0.12)
        d2, a2 = packet(fe.get_center(), mo.get_center(), PUR, 0.12)
        d3, a3 = packet(mo.get_center(), al.get_center(), GLD, 0.12)
        self.nar("Every event goes through the same short loop.", [FadeIn(title), FadeIn(ev)])
        self.nar("First we turn the raw event into a few numbers called features.", [Create(ls[0]), FadeIn(fe), FadeIn(d1)])
        self.nar("The model combines the features into one score, a number that says how suspicious the event looks.", [a1, Create(ls[1]), FadeIn(mo)])
        self.nar("If the score is above a fixed threshold, the engine raises an alert.", [Transform(d1, d2), Create(ls[2]), FadeIn(al)])
        self.nar("That is all that must happen in the moment, and it costs a handful of multiplications.", [FadeOut(d1), FadeOut(d2), still()])
        self.nar("Later, sometimes much later, we find out whether the event was really bad.", [FadeIn(lab_node), FadeIn(later)])
        self.nar("That true answer is called the label.", Indicate(lab_node, color=GRNc))
        self.nar("When the label arrives, the model nudges itself, so that it would have scored that event a little better.", [Create(back), FadeIn(nudge)])
        self.nar("One event, one nudge, and then the event is forgotten, so the memory stays fixed.", still())
        self.nar("Notice that the score is needed now, but the label comes later, and we will measure what that gap costs before the end.", Indicate(later, color=GRNc))

    def sc03_feat_amount(self):
        title = ttl("Feature one: the amount")
        h = MEAS["features"]["log_amount_hist"]
        nb = len(h["normal"])
        sn = sum(h["normal"])
        sb = sum(h["bad"])
        base = DOWN * 1.2 + LEFT * 4.3
        bw = 0.4
        top = 0.45
        bars_n = VGroup()
        bars_b = VGroup()
        for i in range(nb):
            x = 0.78 * i
            bars_n.add(vbar(h["normal"][i] / sn, top, BLUEc, w=bw, h=3.0, base=base + RIGHT * x))
            bars_b.add(vbar(h["bad"][i] / sb, top, REDc, w=bw, h=3.0, base=base + RIGHT * (x + 0.38)))
        axis = Line(base + LEFT * 0.4, base + RIGHT * 8.9, color=GREY_B, stroke_width=3)
        xl = Text("log of the amount", font_size=22, color=GREY_B).next_to(axis, DOWN, buff=0.15)
        yl = Text("share of events of that kind", font_size=22, color=GREY_B).move_to(UP * 2.2 + LEFT * 3.0)
        k1 = Text("ordinary events", font_size=24, color=BLUEc).move_to(UP * 1.6 + RIGHT * 3.5)
        k2 = Text("bad events", font_size=24, color=REDc).next_to(k1, DOWN, buff=0.2)
        tag = Text("measured, 200,000 events", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        f1 = M(r"x_1 = \frac{\ln(\text{amount})}{5}", 36, col=GLD).shift(DOWN * 2.6 + LEFT * 3.5)
        self.nar("Features are the numbers we compute from each event before the model ever sees it.", [FadeIn(title), Create(axis)])
        self.nar("The first one is the simplest, the logarithm of the amount.", [FadeIn(xl), FadeIn(yl)])
        self.nar("A logarithm turns a long tail of large amounts into a compact bell shape, which is easier to work with.", [FadeIn(bars_n), FadeIn(k1), FadeIn(tag)])
        self.nar("Ordinary events cluster around three, which is the logarithm of about twenty.", Indicate(bars_n[4], color=BLUEc))
        self.nar("Bad events have amounts six times larger, and the logarithm of six is about one point eight, so they sit further to the right.", [FadeIn(bars_b), FadeIn(k2)])
        self.nar("The two shapes overlap, so an amount alone can never separate them perfectly.", [Indicate(bars_n[6], color=BLUEc), Indicate(bars_b[6], color=REDc)])
        self.nar("Our first feature is this logarithm divided by five, which only keeps the numbers moderate so that learning stays steady.", FadeIn(f1))

    def sc04_feat_relative(self):
        title = ttl("Feature two: unusual compared with now")
        e1 = M(r"m \leftarrow m + \alpha\,(x - m)", 34, col=BLUEc)
        e2 = M(r"q \leftarrow q + \alpha\,(x^2 - q)", 34, col=PUR)
        e3 = M(r"\text{var} = q - m^2", 34, col=WHITE)
        e4 = M(r"z = \frac{x - m}{\sqrt{\text{var}}}", 38, col=GLD)
        col1 = VGroup(e1, e2, e3).arrange(DOWN, aligned_edge=LEFT, buff=0.4).shift(LEFT * 3.2 + UP * 1.2)
        e4.shift(LEFT * 3.2 + DOWN * 1.2)
        pts = [(-0.2, 0.3), (0.3, -0.2), (0.8, 0.4), (1.3, -0.1), (1.8, 0.2), (2.3, 0.5), (2.8, 0.0), (3.3, -0.3), (3.8, 0.1), (4.3, 2.0)]
        yb = 1.3
        ax = Line(RIGHT * 1.2 + UP * yb, RIGHT * 6.0 + UP * yb, color=GREY_B, stroke_width=3)
        dots = VGroup(*[Dot(RIGHT * (2.0 + 0.45 * i) + UP * (yb + 0.35 * v), radius=0.09, color=(REDc if v > 1.5 else BLUEc)) for i, (u, v) in enumerate(pts)])
        band = Rectangle(width=4.6, height=0.9, color=BLUEc, stroke_width=1).set_fill(BLUEc, 0.12).move_to(RIGHT * 3.9 + UP * yb)
        ill = Text("illustration", font_size=22, color=GOLD_E).move_to(RIGHT * 4.0 + UP * 2.5)
        zb = vbar(MEAS["features"]["feature_means"]["bad"][1], 3.0, REDc, w=0.8, h=1.4, base=RIGHT * 4.4 + DOWN * 2.2)
        zn = vbar(MEAS["features"]["feature_means"]["normal"][1], 3.0, BLUEc, w=0.8, h=1.4, base=RIGHT * 5.4 + DOWN * 2.2)
        zl = Line(RIGHT * 3.8 + DOWN * 2.2, RIGHT * 6.0 + DOWN * 2.2, color=GREY_B, stroke_width=3)
        zt1 = Text("bad: %.2f" % MEAS["features"]["feature_means"]["bad"][1], font_size=22, color=REDc).next_to(zb, UP, buff=0.1)
        zt2 = Text("ordinary: %.2f" % MEAS["features"]["feature_means"]["normal"][1], font_size=22, color=BLUEc).next_to(zl, DOWN, buff=0.15).shift(RIGHT * 0.9)
        zh = Text("average of z, measured", font_size=22, color=GREY_B).move_to(RIGHT * 4.9 + DOWN * 0.1)
        self.nar("What counts as a large amount today may be ordinary tomorrow, so the second feature asks how unusual this amount is compared with the recent past.", [FadeIn(title), Create(ax), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.1), FadeIn(ill)])
        self.nar("We keep two running numbers, the average of the log amount, called m, and the average of its square, called q.", FadeIn(band))
        self.nar("After every event, m moves a small step toward the new value x.", FadeIn(e1))
        self.nar("The step size alpha is two thousandths, so the average remembers roughly the last five hundred events and slowly forgets older ones.", Indicate(e1, color=BLUEc))
        self.nar("The same trick keeps the average of the square.", FadeIn(e2))
        self.nar("The variance, which says how spread out the amounts are, is the average of the square minus the square of the average.", FadeIn(e3))
        self.nar("Then z measures how many typical spreads the new amount lies away from the recent average.", FadeIn(e4))
        self.nar("We compute z with the values from before this event, so that a strange event cannot hide itself by dragging the average toward it.", [Indicate(dots[9], color=REDc), still()])
        self.nar("Only two numbers are kept, however long the stream runs.", Indicate(col1[:2], color=GLD))
        self.nar("A test compares this running average with the long exact formula that adds up the whole history, and they agree to nine decimals.", still())
        self.nar("On our stream the average of z is two point eight three for bad events and about zero for ordinary ones.", [FadeIn(zl), FadeIn(zh), GrowFromEdge(zb, DOWN), GrowFromEdge(zn, DOWN), FadeIn(zt1), FadeIn(zt2)])

    def sc05_feat_rate(self):
        title = ttl("Feature three: how busy is this user")
        us = VGroup(*[icon("person", c, 0.7) for c in (BLUEc, GRNc, PUR, REDc)]).arrange(DOWN, buff=0.4).shift(LEFT * 5.0 + UP * 0.1)
        cells = VGroup(*[Square(0.42, color=GREY_B, stroke_width=1.5) for _ in range(40)]).arrange_in_grid(5, 8, buff=0.06).shift(RIGHT * 0.5 + UP * 0.2)
        tab = Text("table of 16,384 slots, never grows", font_size=22, color=GREY_B).next_to(cells, UP, buff=0.2)
        targets = [3, 17, 17, 28]
        cols = [BLUEc, GRNc, PUR, REDc]
        arrows = VGroup(*[Arrow(us[i].get_right(), cells[targets[i]].get_left(), buff=0.1, color=cols[i], stroke_width=3, max_tip_length_to_length_ratio=0.12) for i in range(4)])
        hlab = Text("hash: user number to slot number", font_size=22, color=GREY_B).move_to(LEFT * 3.2 + DOWN * 2.2)
        fills = [cells[3].copy().set_fill(BLUEc, 0.9), cells[28].copy().set_fill(REDc, 0.9), cells[17].copy().set_fill(GRNc, 0.5)]
        both = cells[17].copy().set_fill(PUR, 0.9)
        e1 = M(r"v \leftarrow v\,e^{-\Delta t/\tau}", 34, col=BLUEc)
        e2 = M(r"+\,1", 34, col=GRNc)
        eq = VGroup(e1, e2).arrange(RIGHT, buff=0.15).shift(RIGHT * 3.0 + DOWN * 1.9)
        n1 = Text("fade", font_size=22, color=BLUEc).next_to(e1, DOWN, buff=0.15)
        n2 = Text("one new event", font_size=22, color=GRNc).next_to(e2, DOWN, buff=0.15).shift(RIGHT * 0.6)
        coll = Text("two users, one slot: the counter counts both", font_size=22, color=PUR).move_to(RIGHT * 0.5 + DOWN * 3.0)
        self.nar("The third feature is about the user, namely how many events this user produced in the last half minute or so.", [FadeIn(title), LaggedStart(*[FadeIn(u) for u in us], lag_ratio=0.15)])
        self.nar("A burst of events from one user is a classic sign of trouble.", Indicate(us[3], color=REDc))
        self.nar("Keeping every event of every user would grow without limit, so we keep one number per slot of a table with a fixed size.", [FadeIn(cells), FadeIn(tab)])
        self.nar("Our table has sixteen thousand three hundred and eighty four slots, two to the power fourteen, whatever the number of users.", Indicate(cells, color=GLD, scale_factor=1.05))
        self.nar("A simple hash function turns a user number into a slot number.", [FadeIn(hlab), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2)])
        self.nar("Each slot holds a counter that fades with time and goes up by one for every event.", [FadeIn(fills[0]), FadeIn(fills[1])])
        self.nar("The update first fades the old counter by a factor that depends on the time that has passed.", [FadeIn(e1), FadeIn(n1)])
        self.nar("Then it adds one for the new event.", [FadeIn(e2), FadeIn(n2)])
        self.nar("The fading time tau is thirty seconds, so a counter has halved after about twenty one seconds, and a test checks exactly that.", fills[0].animate.set_fill(BLUEc, 0.4))
        self.nar("We read the counter before adding the new event, so the feature means how busy this user was just before now.", still())
        self.nar("Two users may land in the same slot, and then the counter counts both of them.", [FadeIn(both), FadeIn(coll)])
        self.nar("A collision can only make the counter too large, never too small, and a test confirms that.", still())

    def sc06_feat_measured(self):
        title = ttl("Fixed memory against the exact twin")
        F = MEAS["features"]
        sw = F["table_size_sweep"]
        exact_n = F["distinct_users_seen"]
        left_t = Text("numbers kept", font_size=24, color=GREY_B).move_to(LEFT * 4.2 + UP * 2.0)
        b_ex = vbar(exact_n, exact_n, REDc, w=1.0, h=2.2, base=LEFT * 5.2 + DOWN * 1.7)
        b_fx = vbar(F["table_slots"], exact_n, BLUEc, w=1.0, h=2.2, base=LEFT * 3.6 + DOWN * 1.7)
        base_l = Line(LEFT * 6.0 + DOWN * 1.7, LEFT * 2.8 + DOWN * 1.7, color=GREY_B, stroke_width=3)
        t_ex = Text("exact: %s users" % format(exact_n, ","), font_size=22, color=REDc).next_to(base_l, DOWN, buff=0.15).shift(LEFT * 0.3)
        t_fx = Text("table: %s slots" % format(F["table_slots"], ","), font_size=22, color=BLUEc).next_to(t_ex, DOWN, buff=0.1)
        mx = sw[0]["mean_abs_diff_log1p_rate"]
        bars = VGroup(*[vbar(s["mean_abs_diff_log1p_rate"], mx, GLD, w=0.55, h=2.0, base=RIGHT * (1.2 + 1.1 * i) + DOWN * 1.7) for i, s in enumerate(sw)])
        base_r = Line(RIGHT * 0.6 + DOWN * 1.7, RIGHT * 6.0 + DOWN * 1.7, color=GREY_B, stroke_width=3)
        labs = VGroup(*[Text(format(s["slots"], ","), font_size=20, color=GREY_B).move_to(RIGHT * (1.2 + 1.1 * i) + DOWN * 1.95) for i, s in enumerate(sw)])
        vals = VGroup(*[Text("%.3f" % s["mean_abs_diff_log1p_rate"], font_size=20, color=GLD).move_to(RIGHT * (1.2 + 1.1 * i) + DOWN * 1.7 + UP * (max(2.0 * s["mean_abs_diff_log1p_rate"] / mx, 0.03) + 0.25)) for i, s in enumerate(sw)])
        rt = Text("average gap in the feature, by table size", font_size=22, color=GREY_B).move_to(RIGHT * 3.6 + UP * 2.0)
        sel = SurroundingRectangle(VGroup(bars[2], labs[2]), color=GLD, buff=0.15)
        bot = Text("at 16,384 slots: gap above 0.1 on %.1f percent of events, %d of 100,000 decisions differ" % (F["table_size_sweep"][2]["pct_events_diff_over_0_1"], F["decisions_that_differ_second_half_hashed_vs_exact_features"]), font_size=22, color=WHITE).move_to(DOWN * 2.75)
        self.nar("Now the question that matters, which is how close the fixed memory features are to the exact ones.", [FadeIn(title)])
        self.nar("The exact twin keeps a dictionary with every user it has ever seen, and after our 200,000 events that is nearly forty seven thousand entries.", [FadeIn(left_t), Create(base_l), GrowFromEdge(b_ex, DOWN), FadeIn(t_ex)])
        self.nar("The table never holds more than its sixteen thousand slots, whatever happens.", [GrowFromEdge(b_fx, DOWN), FadeIn(t_fx)])
        self.nar("First we check the twin itself, by comparing its fast counters with a slow sum over each user's full history. The largest gap is below one in a trillion.", still(), still())
        self.nar("Then we compare the table with the twin, for five table sizes.", [Create(base_r), FadeIn(rt), FadeIn(labs)])
        self.nar("A table of a thousand slots is clearly too small, with an average gap of about a fifth of a unit.", [GrowFromEdge(bars[0], DOWN), FadeIn(vals[0])])
        self.nar("The gap shrinks quickly as the table grows, to five hundredths and then to under one hundredth.", [GrowFromEdge(bars[1], DOWN), GrowFromEdge(bars[2], DOWN), FadeIn(vals[1]), FadeIn(vals[2])])
        self.nar("From sixty five thousand slots on, the two agree to the precision we recorded.", [GrowFromEdge(bars[3], DOWN), GrowFromEdge(bars[4], DOWN), FadeIn(vals[3]), FadeIn(vals[4])])
        self.nar("We chose sixteen thousand slots, where the gap is small on most events but not zero.", Create(sel))
        self.nar("Only thirty four decisions out of one hundred thousand changed, and the three counts we use later came out identical.", FadeIn(bot))
