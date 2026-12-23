import json
from common import *
from kit.layout import LayoutMixin
from components.primitives import *

HERE = os.path.dirname(os.path.abspath(__file__))
MEAS = json.load(open(os.path.join(HERE, "engine_code", "measured_v6.json")))
PRIOR = {}
for _k in ("1", "2", "3", "4", "5"):
    PRIOR[_k] = json.load(open(os.path.join(HERE, "engine_code", "prior_measured_v%s.json" % _k)))
ASSUME = "ASSUMPTION: made-up cost units"
ILLU = "illustration"


def ttl(s, col=GLD, fs=36):
    return Text(s, font_size=fs, color=col).to_edge(UP, buff=0.5)


def tag(s, col=GOLD_E, corner=DR):
    return Text(s, font_size=20, color=col).to_corner(corner, buff=0.4)


def comma(x):
    return "{:,.0f}".format(x)


def axes(xr, yr, w, h, shift=ORIGIN):
    return Axes(x_range=xr, y_range=yr, x_length=w, y_length=h, axis_config={"color": GREY_B, "include_ticks": False, "include_numbers": False}).shift(shift)


def bars_from(counts, col, width, height, origin, vmax=None):
    mx = vmax or max(counts)
    bw = width / len(counts)
    g = VGroup()
    for i, c in enumerate(counts):
        h = max(height * c / mx, 0.02)
        r = Rectangle(width=bw * 0.8, height=h, color=col, stroke_width=0).set_fill(col, 0.85)
        r.move_to(np.array([origin[0] + bw * (i + 0.5), origin[1] + h / 2, 0]))
        g.add(r)
    return g


def small(txt, col=WHITE, fs=22):
    return Text(txt, font_size=fs, color=col)


def pill(txt, col, w=2.4, h=0.6, fs=22):
    r = RoundedRectangle(corner_radius=0.2, width=w, height=h, color=col, stroke_width=3).set_fill(col, 0.15)
    t = Text(txt, font_size=fs, color=WHITE).move_to(r)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    return VGroup(r, t)


def tick(col=GRNc, s=0.22):
    return VGroup(Line(LEFT * s * 0.6 + UP * 0.0, LEFT * s * 0.15 + DOWN * s * 0.5, color=col, stroke_width=6),
                  Line(LEFT * s * 0.15 + DOWN * s * 0.5, RIGHT * s * 0.7 + UP * s * 0.6, color=col, stroke_width=6))


def vlink(a, b, col=GREY_B, w=3):
    return arrow_c(a.get_bottom(), b.get_top(), col, w, 0.2)


def uplink(a, b, col=GREY_B, w=3):
    return arrow_c(a.get_top(), b.get_bottom(), col, w, 0.2)


def leftlink(a, b, col=GREY_B, w=3):
    return arrow_c(a.get_left(), b.get_right(), col, w, 0.2)


def grid_table(rows, col_w, row_h, fs=22, header_col=GLD, cell_cols=None, x0=0.0, y0=0.0):
    g = VGroup()
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            c = header_col if i == 0 else WHITE
            if cell_cols is not None and i > 0 and cell_cols[i][j] is not None:
                c = cell_cols[i][j]
            t = Text(str(txt), font_size=fs, color=c)
            if t.width > col_w[j] - 0.15:
                t.scale_to_fit_width(col_w[j] - 0.15)
            xc = x0 + sum(col_w[:j]) + col_w[j] / 2 - sum(col_w) / 2
            t.move_to(np.array([xc, y0 - i * row_h, 0]))
            g.add(t)
    return g


class Wa:
    def sc00_title(self):
        t = Text("Thinking while the events arrive", font_size=44, color=GLD).shift(UP * 0.5)
        sub = Text("Video 6: The whole engine", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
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
        row = VGroup(*ns).arrange(RIGHT, buff=0.35).shift(UP * 0.8)
        vids = ["video 1 and 2", "video 2", "video 3", "video 4", "video 4", "video 5"]
        tags = VGroup(*[small(v, GREY_B, 20).next_to(ns[i], DOWN, buff=0.15) for i, v in enumerate(vids)])
        links = [link(ns[i], ns[i + 1]) for i in range(5)]
        one = node("One engine", "gear", GLD, w=3.2, h=1.6, fs=26).shift(DOWN * 2.0)
        arrows = VGroup(*[arrow_c(ns[i].get_bottom() + DOWN * 0.45, one.get_top() + RIGHT * (i - 2.5) * 0.45, GREY_B, 2, 0.12) for i in range(6)])
        self.nar("In five videos we built the parts of a real-time engine, one at a time.", [FadeIn(title), LaggedStart(*[FadeIn(n) for n in ns], lag_ratio=0.12)])
        self.nar("Video one gave us the simulator and the exact store, which keeps every event and so never forgets.", [Indicate(ns[0], color=BLUEc), FadeIn(tags[0])])
        self.nar("Video two gave us time and windows, so memory stays fixed.", [Indicate(ns[1], color=BLUEc), FadeIn(tags[1])])
        self.nar("Video three gave us sketches, which are small tables that count, remember and measure.", [Indicate(ns[2], color=PUR), FadeIn(tags[2])])
        self.nar("Video four gave us a learner that updates on every event, and a detector that notices when the world changes.", [Indicate(ns[3], color=GRNc), Indicate(ns[4], color=REDc), FadeIn(tags[3]), FadeIn(tags[4])])
        self.nar("Video five gave us the decision layer, which turns a score into act, ignore or ask, and a replay that measures the result.", [Indicate(ns[5], color=GLD), FadeIn(tags[5])])
        self.nar("So far every part lived in its own folder and was tested alone.", [Create(l) for l in links])
        self.nar("Today we join them into one engine that reads one event at a time and decides.", [FadeIn(one), LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.1)])
        self.nar("Then we try to break it, and we measure honestly what it costs and where it fails.", still())
        self.nar("We will also say plainly what a simulator can and cannot tell us about the real world.", still())
        self.nar("Let us start with the blueprint.", still())

    def sc02_blueprint(self):
        title = ttl("The blueprint")
        X = [-5.1, -1.7, 1.7, 5.1]
        yA, yB, yC = 1.8, -0.05, -1.95
        spec = [("Events", "stream", BLUEc, X[0], yA), ("Ingest", "stream", BLUEc, X[1], yA), ("Windows", "database", PUR, X[2], yA), ("Features", "document", BLUEc, X[3], yA),
                ("Learner", "brain", GRNc, X[3], yB), ("Decide", "gear", GLD, X[2], yB), ("Helper", "person", PUR, X[1], yB), ("Alert", "bell", REDc, X[0], yB),
                ("Labels", "document", GREY_B, X[3], yC), ("Drift", "bell", REDc, X[2], yC)]
        n = {}
        for lab, ic, col, x, y in spec:
            n[lab] = node(lab, ic, col, w=2.1, h=1.3, fs=22).move_to(np.array([x, y, 0]))
        l1 = link(n["Events"], n["Ingest"])
        l2 = link(n["Ingest"], n["Windows"])
        l3 = link(n["Windows"], n["Features"])
        l4 = vlink(n["Features"], n["Learner"])
        l5 = leftlink(n["Learner"], n["Decide"])
        l6 = leftlink(n["Decide"], n["Helper"])
        l7 = leftlink(n["Helper"], n["Alert"])
        l8 = uplink(n["Labels"], n["Learner"])
        l9 = leftlink(n["Labels"], n["Drift"])
        l10 = arrow_c(n["Drift"].get_right() + UP * 0.2, n["Learner"].get_bottom() + LEFT * 0.7, REDc, 3, 0.18)
        cap = VGroup(small("13 cells of 5 seconds, each with", PUR, 20), small("Count-Min, Bloom, quantile sketch", PUR, 20)).arrange(DOWN, buff=0.08).move_to(np.array([-3.4, -1.95, 0]))
        self.nar("Here is the blueprint of the whole engine.", [FadeIn(title), FadeIn(n["Events"])])
        self.nar("Events come in from the left, one at a time, in the order they arrive.", [FadeIn(n["Ingest"]), Create(l1)])
        self.nar("The first stage reads the event time and finds the five second cell the event belongs to.", [Indicate(n["Ingest"], color=BLUEc), Create(l2)])
        self.nar("Each cell holds three small sketches: a Count-Min table for how often a user appeared, a Bloom filter for ids already seen, and a quantile sketch for amounts.", [FadeIn(n["Windows"]), FadeIn(cap)])
        self.nar("Thirteen cells cover the last minute, and an old cell is reused for a new one, so this memory never grows.", Indicate(n["Windows"], color=PUR))
        self.nar("From the window we read two things: how many events this user had in the last minute, and how large this amount is compared with the usual amount.", [FadeIn(n["Features"]), Create(l3)])
        self.nar("Those two numbers and a constant are the three features the learner sees.", [FadeIn(n["Learner"]), Create(l4)])
        self.nar("The learner outputs a probability that the event is bad.", Indicate(n["Learner"], color=GRNc))
        self.nar("The decision layer compares it with two thresholds that come from the cost of each kind of mistake.", [FadeIn(n["Decide"]), Create(l5)])
        self.nar("Below the first threshold we ignore, above the second we alert, and in between we ask a helper.", [FadeIn(n["Helper"]), Create(l6), FadeIn(n["Alert"]), Create(l7)])
        self.nar("Much later, the true label arrives.", [FadeIn(n["Labels"]), Create(l8)])
        self.nar("The label teaches the learner, and a drift detector watches whether the misses are rising.", [FadeIn(n["Drift"]), Create(l9)])
        self.nar("If the detector fires, the learner's step size is restarted, so it adapts faster.", Create(l10))

    def sc03_one_event(self):
        W = MEAS["walk"]
        title = ttl("One event, from arrival to label")
        dots = VGroup(*[Circle(radius=0.17, color=GREY_B, stroke_width=3) for _ in range(10)]).arrange(RIGHT, buff=0.91).shift(UP * 2.35)
        dots.shift(RIGHT * 0.0)
        step_lab = ["arrive", "cell", "seen?", "count", "amount", "features", "learner", "decide", "helper", "label"]
        cur = {"g": None}

        def show(k, grp):
            a = [FadeIn(grp), dots[k].animate.set_fill(GLD, 0.9).set_stroke(GLD)]
            if cur["g"] is not None:
                a.append(FadeOut(cur["g"]))
            cur["g"] = grp
            return a

        s0 = VGroup(small("event id %d" % W["id"], BLUEc, 28), small("user %d, amount %.2f" % (W["user"], W["amount"]), WHITE, 28),
                    small("happened at %.2f s, arrived %.2f s" % (W["event_time"], W["arrival_time"]), GREY_B, 24),
                    small("(a bad event, but the engine cannot see that)", REDc, 22)).arrange(DOWN, buff=0.25).shift(DOWN * 0.2)
        cells = VGroup(*[Square(0.62, color=GREY_B, stroke_width=3) for _ in range(13)]).arrange(RIGHT, buff=0.08).shift(DOWN * 0.1)
        cells[12].set_stroke(GLD, 6).set_fill(GLD, 0.25)
        s1 = VGroup(cells, small("event time %.2f s falls in the cell that starts at %d s" % (W["event_time"], W["bucket_start_s"]), WHITE, 24).next_to(cells, DOWN, buff=0.4),
                    small("13 cells = the last 60 seconds", GREY_B, 22).next_to(cells, UP, buff=0.35))
        bits = VGroup(*[Square(0.5, color=(GRNc if i < 4 else GREY_B), stroke_width=3).set_fill((GRNc if i < 4 else BG), 0.4) for i in range(7)]).arrange(RIGHT, buff=0.1).shift(UP * 0.4)
        s2 = VGroup(bits, small("7 hash positions for this id, checked in each cell", WHITE, 24).next_to(bits, UP, buff=0.35),
                    small("at most %d of 7 bits are set in any cell, so the id is new" % W["bloom_bits_set_per_cell_max"], GRNc, 24).next_to(bits, DOWN, buff=0.4))
        tb = VGroup()
        for j in range(3):
            frame = Rectangle(width=8.0, height=0.38, color=GREY_B, stroke_width=2).move_to(np.array([0.6, 0.85 - 0.6 * j, 0]))
            mx = -3.4 + 8.0 * W["count_columns"][j] / 1024.0
            mk = Rectangle(width=0.1, height=0.38, color=GLD, stroke_width=0).set_fill(GLD, 1).move_to(np.array([mx, 0.85 - 0.6 * j, 0]))
            lab = small("row %d" % (j + 1), GREY_B, 20).move_to(np.array([-5.4, 0.85 - 0.6 * j, 0]))
            val = small("%d" % W["count_row_sums"][j], GLD if W["count_row_sums"][j] == min(W["count_row_sums"]) else WHITE, 26).next_to(frame, RIGHT, buff=0.3)
            tb.add(VGroup(frame, mk, lab, val))
        s3 = VGroup(tb, small("take the smallest: user %d had %d events in the last minute" % (W["user"], W["count"]), GLD, 26).shift(DOWN * 1.35),
                    small("row 2 collided with other users, the minimum ignores it (1,024 columns, marker at the user's column)", GREY_B, 20).shift(DOWN * 1.95))
        s4 = VGroup(small("amount %.2f" % W["amount"], WHITE, 30), small("typical amount in the window: %.2f (quantile sketch)" % W["median_amount"], PUR, 26),
                    small("log(%.2f / %.2f) = %.3f" % (W["amount"], W["median_amount"], W["features"][1]), GLD, 30)).arrange(DOWN, buff=0.4).shift(DOWN * 0.2)
        s5 = VGroup(small("features  x = [ %.1f ,  %.3f ,  %.1f ]" % tuple(W["features"]), GLD, 34), small("constant, amount against typical, log(1 + count)", GREY_B, 22)).arrange(DOWN, buff=0.4).shift(DOWN * 0.2)
        s6 = VGroup(small("weights  [ %.3f ,  %.3f ,  %.3f ]" % (W["weights_before"][0], W["weights_before"][1], W["weights_before"][2]), WHITE, 28),
                    small("score z = %.3f   so   p = %.3f" % (W["z"], W["p_raw"]), WHITE, 28),
                    small("corrected for the extra weight on bad events: p = %.4f" % W["p_calibrated"], GRNc, 26)).arrange(DOWN, buff=0.4).shift(DOWN * 0.2)
        lo, hi = W["band"]
        bar = Line(LEFT * 4.5, RIGHT * 4.5, color=GREY_B, stroke_width=6).shift(DOWN * 0.1)
        lx = -4.5 + 9.0 * lo / 0.5
        hx = -4.5 + 9.0 * hi / 0.5
        seg1 = Line(LEFT * 4.5, np.array([lx, -0.1, 0]), color=BLUEc, stroke_width=10)
        seg2 = Line(np.array([lx, -0.1, 0]), np.array([hx, -0.1, 0]), color=GLD, stroke_width=10)
        seg3 = Line(np.array([hx, -0.1, 0]), RIGHT * 4.5, color=REDc, stroke_width=10)
        pm = Triangle(color=WHITE, stroke_width=3).set_fill(WHITE, 1).scale(0.15).rotate(PI).move_to(np.array([-4.5 + 9.0 * W["p_calibrated"] / 0.5, 0.25, 0]))
        l_ig = small("ignore", BLUEc, 22).move_to(np.array([-4.5 + 0.45, -0.6, 0]))
        l_ask = small("ask", GLD, 22).move_to(np.array([(lx + hx) / 2, -0.6, 0]))
        l_al = small("alert", REDc, 22).move_to(np.array([3.5, -0.6, 0]))
        s7 = VGroup(bar, seg1, seg2, seg3, pm, l_ig, l_ask, l_al, small("thresholds %.4f and %.4f (scale 0 to 0.5)" % (lo, hi), GREY_B, 22).shift(DOWN * 1.5),
                    small("p = %.4f sits in the ask band" % W["p_calibrated"], GLD, 28).shift(UP * 1.0))
        s8 = VGroup(small("the helper looks at the event", WHITE, 28), small("it says: bad (it is right %d percent of the time, an ASSUMPTION)" % round(100 * W["helper_right_prob"]), PUR, 24),
                    small("final decision: ALERT, and the alert was right", GRNc, 30)).arrange(DOWN, buff=0.4).shift(DOWN * 0.2)
        s9 = VGroup(small("%d seconds later the true label arrives: bad" % W["label_arrives_after_s"], WHITE, 28),
                    small("weights before  [ %.3f , %.3f , %.3f ]" % (W["weights_before"][0], W["weights_before"][1], W["weights_before"][2]), GREY_B, 24),
                    small("weights after   [ %.3f , %.3f , %.3f ]" % (W["weights_after"][0], W["weights_after"][1], W["weights_after"][2]), GRNc, 24),
                    small("a small step, because the step size is only %.5f by now" % W["step_size"], GREY_B, 22)).arrange(DOWN, buff=0.35).shift(DOWN * 0.2)
        d_lab = VGroup(*[small(step_lab[i], GREY_B, 20).next_to(dots[i], DOWN, buff=0.12) for i in range(10)])
        self.nar("Let us follow one real event through the finished engine.", [FadeIn(title), FadeIn(dots), FadeIn(d_lab)])
        self.nar("All the numbers on the screen were recorded from a real run.", still())
        self.nar("It is event number fifty thousand two hundred and sixty four, from user nineteen twenty nine, with an amount of fifty six.", show(0, s0))
        self.nar("Its event time lands in the newest of the thirteen cells, the one that starts at five thousand and twenty seconds.", show(1, s1))
        self.nar("First question: have we seen this id before?", show(2, s2))
        self.nar("We check seven bit positions in every cell, and not every one is set, so the event is new.", still())
        self.nar("Second question: how often did this user appear?", show(3, s3))
        self.nar("Three rows of the Count-Min table give zero, two and zero, and the smallest one wins.", still())
        self.nar("The user is quiet, so the count is zero.", still())
        self.nar("Row two was inflated by collisions, and the minimum rule ignored it.", still())
        self.nar("Third question: is the amount unusual?", show(4, s4))
        self.nar("The quantile sketch says the typical amount is about twenty one, and this one is more than twice that.", still())
        self.nar("The three features are a constant, the amount against typical, and the log of one plus the count.", show(5, s5))
        self.nar("We use logarithms so that doubling an amount always adds the same step, whatever the starting size.", still())
        self.nar("The learner multiplies by its weights and gets a score.", show(6, s6))
        self.nar("After the correction for the extra weight on bad events, the probability is about two percent.", still())
        self.nar("That sits between the two thresholds, so the engine does not decide alone.", show(7, s7))
        self.nar("It asks the helper, which says bad.", show(8, s8))
        self.nar("The alert is raised, and this time it is right.", still())
        self.nar("A minute later the true label arrives, and the learner takes one small step towards the right answer.", show(9, s9))
        self.nar("That is the whole life of one event.", still())
        self.nar("The engine did it in about twenty four microseconds, plus the helper's time.", still())

    def sc04_state(self):
        title = ttl("What the engine remembers")
        P = MEAS["memory"]["parts_at_end"]
        C = MEAS["memory"]["one_cell_mb"]
        names = ["13 cells", "waiting\nlabels", "minute\ntotals", "learner,\ndetector"]
        vals = [P["ring_cells_mb"], P["pending_labels_mb"], P["tumbling_and_windows_out_mb"], P["learner_and_detector_mb"]]
        cols = [PUR, GLD, BLUEc, GRNc]
        bars = bars_from(vals, GRNc, 5.5, 3.2, np.array([-6.0, -1.9, 0]), vmax=0.4)
        for i, b in enumerate(bars):
            b.set_fill(cols[i], 0.85)
        labs = VGroup(*[small(n, GREY_B, 20).move_to(np.array([-6.0 + 5.5 / 4 * (i + 0.5), -2.4, 0])) for i, n in enumerate(names)])
        vl = VGroup(*[small("%.3f MB" % v, WHITE, 20).next_to(bars[i], UP, buff=0.05) for i, v in enumerate(vals)])
        cap = small("memory of each part after 300,000 events", GREY_B, 22).move_to(np.array([-3.3, 2.5, 0]))
        cb = VGroup(small("inside one cell", GOLD_E, 24),
                    small("Count-Min table  %.1f KB" % (C["count_min"] * 1000), PUR, 24),
                    small("quantile sketch  %.1f KB" % (C["quantile"] * 1000), PUR, 24),
                    small("Bloom filter  %.1f KB" % (C["bloom"] * 1000), PUR, 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(np.array([3.7, 0.9, 0]))
        wl = VGroup(small("waiting labels = rate x delay", GLD, 24), small("10 events/s x 60 s = about 600", WHITE, 24), small("measured peak: %d" % MEAS["label_delay_stationary"][1]["pending_max"], GRNc, 24),
                    small("cap: %s entries, %.1f MB" % (comma(MEAS["memory"]["pending_cap_entries"]), MEAS["memory"]["pending_cap_mb"]), REDc, 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(np.array([3.7, -1.55, 0]))
        tot = small("whole engine: %.2f MB, flat" % MEAS["memory"]["points"][-1]["engine_mb"], GLD, 28).move_to(np.array([-3.3, 1.9, 0]))
        self.nar("Now let us list what the engine actually remembers.", [FadeIn(title), FadeIn(cap)])
        self.nar("The thirteen cells hold most of it, about a third of a megabyte.", [Create(bars[0]), FadeIn(labs[0]), FadeIn(vl[0])])
        self.nar("Inside one cell, the Count-Min table is the biggest part, then the quantile sketch, and the Bloom filter is tiny.", FadeIn(cb))
        self.nar("The second part is the queue of events waiting for their labels, because the learner needs the features until the answer arrives.", [Create(bars[1]), FadeIn(labs[1]), FadeIn(vl[1])])
        self.nar("This queue is the only part that depends on the world rather than on our settings.", FadeIn(wl))
        self.nar("It holds the event rate times the label delay.", still())
        self.nar("With labels a minute late and ten events a second, that is about six hundred entries, and the measured peak was a little higher.", Indicate(wl[2], color=GRNc))
        self.nar("We also set a hard cap, so even if labels never come, memory stops at about twenty megabytes.", Indicate(wl[3], color=REDc))
        self.nar("The finished minute totals and the learner with its detector are almost nothing.", [Create(bars[2]), Create(bars[3]), FadeIn(labs[2]), FadeIn(labs[3]), FadeIn(vl[2]), FadeIn(vl[3])])
        self.nar("Add it all up and the engine fits in about half a megabyte, however long the stream runs.", FadeIn(tot))
