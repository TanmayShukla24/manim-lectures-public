from v6b import *
import math


def logx(v, lo=1.0, hi=5.0, x0=-5.5, x1=5.5):
    return x0 + (math.log10(v) - lo) / (hi - lo) * (x1 - x0)


class Wc:
    def sc10_bench_setup(self):
        S = MEAS["stream"]
        title = ttl("How we measure")
        cards = [("Speed", "clock", BLUEc, "time one\nevent takes"), ("Memory", "database", PUR, "bytes the\nengine holds"), ("Quality", "bell", REDc, "precision\nand recall"),
                 ("Cost", "gear", GLD, "cost per correct\ndecision"), ("Failures", "stream", GRNc, "late, bursts,\ncollisions, restart")]
        nodes = VGroup()
        for lab, ic, col, sub in cards:
            ic2 = "gear" if ic == "clock" else ic
            n = node(lab, ic2, col, w=2.3, h=1.5, fs=22)
            t = small(sub, GREY_B, 20)
            nodes.add(VGroup(n, t.next_to(n, DOWN, buff=0.12)))
        nodes.arrange(RIGHT, buff=0.25).shift(UP * 0.9)
        facts = VGroup(small("the test stream: %s events, 10 per second, %d%% bad, %d%% late by up to 30 s, %s users" % (comma(S["events_main"]), 1, 5, comma(S["users"])), WHITE, 22),
                       small("the first %s events are warm up, and only the other %s are scored" % (comma(S["warm_up"]), comma(S["events_main"] - S["warm_up"])), WHITE, 22),
                       small("labels arrive 60 s late (ASSUMPTION), the helper is right 95% of the time (ASSUMPTION)", PUR, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).shift(DOWN * 1.3)
        mach = small("run on a development laptop with other jobs running: speeds are indicative", REDc, 22).shift(DOWN * 2.7)
        self.nar("Now the benchmarks.", [FadeIn(title), LaggedStart(*[FadeIn(n[0]) for n in nodes], lag_ratio=0.15)])
        self.nar("We measure five things.", still())
        self.nar("Speed is how long the engine takes for one event.", [FadeIn(nodes[0][1]), Indicate(nodes[0][0], color=BLUEc)])
        self.nar("We time every single call, so we can report the median and the slow tail.", still())
        self.nar("Memory is the size of everything the engine holds, counted object by object, and checked once with Python's own allocation tracer.", [FadeIn(nodes[1][1]), Indicate(nodes[1][0], color=PUR)])
        self.nar("Quality is precision and recall of the final decisions.", [FadeIn(nodes[2][1]), Indicate(nodes[2][0], color=REDc)])
        self.nar("Precision asks how many alerts were real.", still())
        self.nar("Recall asks how many bad events we caught.", still())
        self.nar("A decision is correct when we alert on a bad event, or stay quiet on a normal one.", still())
        self.nar("Cost is the price of all our mistakes and helper calls, divided by the number of correct decisions.", [FadeIn(nodes[3][1]), Indicate(nodes[3][0], color=GLD)])
        self.nar("And failures: late events, bursts, hash collisions, slow labels and a restart.", [FadeIn(nodes[4][1]), Indicate(nodes[4][0], color=GRNc)])
        self.nar("All of it runs on one simulated stream of two hundred thousand events, and only the last one hundred sixty thousand are scored.", FadeIn(facts[:2]))
        self.nar("The label delay and the helper's skill are assumptions, and the screen says so wherever they matter.", FadeIn(facts[2]))
        self.nar("One more caution: the laptop was busy with other jobs, so treat the speeds as the right order of magnitude, not as exact.", FadeIn(mach))

    def sc11_latency(self):
        L = MEAS["speed"]["latency_us"]
        H = MEAS["speed"]["histogram"]
        title = ttl("Latency: time for one event")
        axis = Line(LEFT * 5.5, RIGHT * 5.5, color=GREY_B, stroke_width=4).shift(DOWN * 0.8)
        ticks_v = [10, 100, 1000, 10000, 100000]
        tl = VGroup(*[VGroup(Line(UP * 0.1, DOWN * 0.1, color=GREY_B, stroke_width=3).move_to(np.array([logx(v), -0.8, 0])),
                             small(("%s" % comma(v)), GREY_B, 20).move_to(np.array([logx(v), -1.2, 0]))) for v in ticks_v])
        unit = small("microseconds, one thousandth of a millisecond (log scale)", GREY_B, 20).shift(DOWN * 1.7)
        pts = [("median", L["median"], GRNc, 2.3), ("90th", L["p90"], BLUEc, 1.6), ("99th", L["p99"], GLD, 0.9), ("99.9th", L["p999"], GLD, 1.5), ("slowest", L["max"], REDc, 0.9)]
        marks = VGroup()
        for lab, v, col, yy in pts:
            ln = Line(np.array([logx(v), -0.8, 0]), np.array([logx(v), yy - 0.3 - 0.8 + 0.8, 0]), color=col, stroke_width=4)
            dtt = Dot(np.array([logx(v), -0.8, 0]), radius=0.1, color=col)
            tx = small("%s %s" % (lab, comma(v)), col, 20).move_to(np.array([logx(v), yy, 0]))
            tx.shift(RIGHT * (tx.width / 2 + 0.1 - 0.0))
            marks.add(VGroup(ln, dtt, tx))
        gap = VGroup(Line(np.array([logx(100000), -0.8, 0]), np.array([logx(100000), 0.9, 0]), color=BLUEc, stroke_width=4), Dot(np.array([logx(100000), -0.8, 0]), radius=0.1, color=BLUEc),
                     small("100,000: next event", BLUEc, 20).move_to(np.array([logx(100000) - 0.9, 1.3, 0])))
        h0 = small("%.0f%% of events took under 25 microseconds" % H[0]["pct"], WHITE, 24).shift(DOWN * 2.45)
        slowest = small("we did not trace what made the slowest events slow (suspects: cleanup, the median refresh)", GREY_B, 20).shift(DOWN * 3.0)
        self.nar("We timed the call that handles one event, two hundred thousand times, and we skip the first twenty thousand as warm up.", [FadeIn(title), Create(axis), FadeIn(tl), FadeIn(unit)])
        self.nar("On this axis each tick is ten times bigger than the last, so a very small and a very large time can share one picture.", still())
        self.nar("We report percentiles, because an average can hide a slow tail, and the slow tail is what users notice.", still())
        self.nar("The median event took about twenty four microseconds.", FadeIn(marks[0]))
        self.nar("Nine in ten took under thirty five.", FadeIn(marks[1]))
        self.nar("The ninety ninth percentile is the time that only one event in a hundred exceeds.", FadeIn(marks[2]))
        self.nar("It was about fifty four.", still())
        self.nar("One in a thousand took about two hundred, and the slowest of all took almost two thousand, which is two milliseconds.", [FadeIn(marks[3]), FadeIn(marks[4])])
        self.nar("Now compare with the stream.", FadeIn(gap))
        self.nar("Events arrive about every hundred thousand microseconds.", still())
        self.nar("So even the slowest event is fifty times shorter than the gap to the next one.", Indicate(marks[4], color=REDc))
        self.nar("Most events are fast.", FadeIn(h0))
        self.nar("Python is not the fastest language, and these are the times of plain Python on a busy laptop.", FadeIn(slowest))
        self.nar("Remember what this does not include: the network, and the time the helper takes when we ask it.", still())

    def sc12_stages(self):
        Sp = MEAS["speed"]
        title = ttl("Where the time goes, and how many events per second")
        order = ["dedupe", "count", "ring", "decide", "tumble", "model", "refresh", "features"]
        names = {"dedupe": "repeat check", "count": "user count", "ring": "find the cell", "decide": "decision", "tumble": "minute totals", "model": "learner score", "refresh": "median refresh", "features": "features"}
        sh = Sp["stage_share_pct"]
        rows = VGroup()
        bars = VGroup()
        for i, k in enumerate(order):
            y = 1.9 - 0.45 * i
            lab = small(names[k], WHITE, 20).move_to(np.array([-5.0, y, 0])).align_to(np.array([-6.2, 0, 0]), LEFT)
            w = 4.0 * sh[k] / 40.0
            b = Rectangle(width=max(w, 0.03), height=0.28, color=BLUEc, stroke_width=0).set_fill(BLUEc, 0.85)
            b.move_to(np.array([-3.4 + b.width / 2, y, 0]))
            v = small("%.1f%%" % sh[k], GREY_B, 20).next_to(b, RIGHT, buff=0.1)
            rows.add(lab)
            bars.add(VGroup(b, v))
        rh = Sp["throughput_events_per_s_runs"]
        tb = bars_from(rh, GRNc, 3.2, 2.0, np.array([2.8, -0.4, 0]), vmax=max(rh) * 1.1)
        tl = VGroup(*[small("%dk" % round(v / 1000.0), WHITE, 20).next_to(tb[i], UP, buff=0.04) for i, v in enumerate(rh)])
        tcap = small("events per second, five repeats", GREY_B, 20).move_to(np.array([4.4, -0.75, 0]))
        hist = Sp["speed_history_medians"]
        hl = small("three sessions: %s" % " ".join("%dk" % round(v / 1000.0) for v in hist), GOLD_E, 20).move_to(np.array([3.9, -1.3, 0]))
        head = VGroup(small("a stream of 10 events per second needs", GREY_B, 20), small("only 1 in %s of this" % comma(Sp["headroom_x"]), GLD, 26)).arrange(DOWN, buff=0.12).move_to(np.array([3.7, 2.4, 0]))
        cap2 = small("share of the time, one event", GREY_B, 20).move_to(np.array([-3.9, -1.9, 0]))
        hc = MEAS["hash_cost_us"]
        hashnote = small("one hash: %.1f us, seven hashes: %.0f us" % (hc["one_hash"], hc["seven_bloom_positions"]), GOLD_E, 20).move_to(np.array([-3.4, -2.9, 0]))
        stat = small("timers add overhead, so only shares are shown", GREY_B, 20).move_to(np.array([-3.9, -2.4, 0])).align_to(np.array([-6.2, 0, 0]), LEFT)
        self.nar("Next, where does the time go?", [FadeIn(title), FadeIn(rows), FadeIn(cap2)])
        self.nar("We switched on a timer around each stage and ran sixty thousand events.", still())
        self.nar("The repeat check is the biggest part at forty percent.", [FadeIn(bars[0])])
        self.nar("It needs seven hash positions, and most of its time goes into computing those hashes.", still())
        self.nar("The user count is next.", FadeIn(bars[1]))
        self.nar("It needs three hashes, and then adds up three rows over thirteen cells.", still())
        self.nar("One hash costs about one and a half microseconds in our code, so seven of them already take about ten.", FadeIn(hashnote))
        self.nar("Finding the cell, deciding, and the minute totals take about a quarter between them.", [FadeIn(bars[2]), FadeIn(bars[3]), FadeIn(bars[4])])
        self.nar("The learner is cheap.", [FadeIn(bars[5]), FadeIn(bars[6]), FadeIn(bars[7]), FadeIn(stat)])
        self.nar("A three number score costs very little time.", still())
        self.nar("That points to where we would speed things up: cheaper hashes, or fewer of them.", Indicate(bars[0], color=GLD))
        self.nar("Now throughput, which is how many events the engine can finish per second.", [FadeIn(tb), FadeIn(tl), FadeIn(tcap)])
        self.nar("In five repeats it handled between twenty six and thirty three thousand events a second.", Indicate(tb, color=GRNc))
        self.nar("Our stream brings ten a second, so we use about one three thousandth of what the engine can do.", FadeIn(head))
        self.nar("The speed varies from one session to the next, by almost a factor of two, because the laptop was shared.", FadeIn(hl))
        self.nar("Here are the three sessions.", still())

    def sc13_memory(self):
        M_ = MEAS["memory"]
        pts = M_["points"]
        title = ttl("Memory over time")
        ax = axes([0, 300, 50], [0, 130, 20], 5.2, 3.3, LEFT * 3.0 + DOWN * 0.3)
        ex = [p["exact_store_mb"] for p in pts]
        en = [p["engine_mb"] for p in pts]
        xs = [p["events"] / 1000.0 for p in pts]
        l_ex = VMobject()
        l_ex.set_points_as_corners([ax.c2p(0, 0)] + [ax.c2p(x, y) for x, y in zip(xs, ex)])
        l_ex.set_stroke(REDc, 5)
        l_en = VMobject()
        l_en.set_points_as_corners([ax.c2p(0, 0)] + [ax.c2p(x, y) for x, y in zip(xs, en)])
        l_en.set_stroke(GRNc, 6)
        xl = small("events seen, thousands", GREY_B, 20).next_to(ax, DOWN, buff=0.2)
        yl = small("MB", GREY_B, 20).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        e_lab = small("exact store: %.0f MB" % ex[-1], REDc, 22).move_to(ax.c2p(110, 105))
        n_lab = small("engine: %.2f MB" % en[-1], GRNc, 22).move_to(ax.c2p(215, 22))
        ax2 = axes([0, 300, 50], [0, 1.0, 0.25], 4.2, 2.3, RIGHT * 3.4 + DOWN * 0.1)
        l2 = VMobject()
        l2.set_points_as_corners([ax2.c2p(0, 0)] + [ax2.c2p(x, y) for x, y in zip(xs, en)])
        l2.set_stroke(GRNc, 6)
        z_lab = small("zoom on the engine alone, 0 to 1 MB", GREY_B, 20).next_to(ax2, UP, buff=0.2)
        ratio = small("exact store: %d times bigger at 300,000 events" % round(M_["exact_ratio_at_300k"]), GLD, 22).move_to(np.array([-3.0, -3.45, 0]))
        flat = small("from 40,000 to 300,000 events it changed by %.0f%%" % abs(M_["engine_growth_from_40k_to_300k_pct"]), GRNc, 20).move_to(np.array([3.4, -1.65, 0]))
        wd = MEAS["label_delay_stationary"]
        pbars = bars_from([w["engine_mb"] for w in wd], GLD, 3.8, 0.6, np.array([1.6, -3.3, 0]), vmax=12.0)
        pl = VGroup(*[small("%s" % ("0 s" if w["label_delay_s"] == 0 else ("%d s" % w["label_delay_s"])), GREY_B, 20).move_to(np.array([1.6 + 3.8 / 4 * (i + 0.5), -3.5, 0])) for i, w in enumerate(wd)])
        pv = VGroup(*[small("%.1f" % w["engine_mb"], WHITE, 20).next_to(pbars[i], UP, buff=0.03) for i, w in enumerate(wd)])
        pcap = small("engine MB by label delay", GREY_B, 20).move_to(np.array([3.5, -2.1, 0]))
        self.nar("Memory is where the exact store from video one failed, so we repeat that test with the whole engine.", [FadeIn(title), Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("We feed three hundred thousand events to both, and measure their size every twenty thousand events.", still())
        self.nar("The exact store keeps every event, so its line climbs straight upward, to one hundred twenty one megabytes.", [cont(Create(l_ex), 3.5), FadeIn(e_lab)])
        self.nar("The engine line lies flat on the floor of this picture.", [Create(l_en), FadeIn(n_lab)])
        self.nar("To see it, we zoom in.", [FadeIn(ax2), FadeIn(z_lab), Create(l2)])
        self.nar("The engine holds about half a megabyte from the first minute to the last.", still())
        self.nar("It wobbles by a few percent because the queue of waiting labels goes up and down.", FadeIn(flat))
        self.nar("The labels also decide how much memory the engine needs, and we will see in a moment that quality does not depend on it.", still())
        self.nar("The exact store is more than two hundred times bigger at the end, and still growing.", FadeIn(ratio))
        self.nar("One check: Python's allocation tracer gives a similar size, a little smaller than our count.", still())
        self.nar("One part is not fixed by us alone.", [FadeIn(pbars), FadeIn(pl), FadeIn(pv), FadeIn(pcap)])
        self.nar("Memory grows with the label delay, as these bars show for delays of zero, one minute, ten minutes and an hour.", still())
        self.nar("Even then it is bounded, by the cap on waiting labels, and it is a size we can plan for.", Indicate(pbars[3], color=GLD))
        self.nar("In the stationary stream the cost per correct decision barely moved with the delay: about 0.21 for every delay we tried.", still())

    def sc14_quality(self):
        Q = MEAS["quality"]
        title = ttl("Precision and recall")
        systems = [("do nothing", Q["do_nothing"]), ("amount rule", Q["amount_rule"]), ("engine alone", Q["engine_threshold_only"]), ("engine and\nhelper", Q["engine_with_helper_band"]), ("helper on\nevery event", Q["helper_on_every_event"])]
        ax_y = -1.6
        grp = VGroup()
        labs = VGroup()
        vals = VGroup()
        for i, (nm, r) in enumerate(systems):
            x = -5.0 + 2.5 * i
            hp = 3.3 * r["precision_pct"] / 100.0
            hr = 3.3 * r["recall_pct"] / 100.0
            bp = Rectangle(width=0.7, height=max(hp, 0.02), color=BLUEc, stroke_width=0).set_fill(BLUEc, 0.85).move_to(np.array([x - 0.4, ax_y + max(hp, 0.02) / 2, 0]))
            br = Rectangle(width=0.7, height=max(hr, 0.02), color=GRNc, stroke_width=0).set_fill(GRNc, 0.85).move_to(np.array([x + 0.4, ax_y + max(hr, 0.02) / 2, 0]))
            grp.add(VGroup(bp, br))
            labs.add(small(nm, WHITE, 20).move_to(np.array([x, ax_y - 0.4, 0])))
            vals.add(VGroup(small("%.0f" % r["precision_pct"], BLUEc, 20).next_to(bp, UP, buff=0.04), small("%.0f" % r["recall_pct"], GRNc, 20).next_to(br, UP, buff=0.04)))
        key = VGroup(small("precision", BLUEc, 22), small("recall", GRNc, 22)).arrange(RIGHT, buff=0.5).shift(UP * 2.4 + RIGHT * 3.6)
        sd = MEAS["seeds_stationary"]
        pp = [x["engine_with_helper"]["precision_pct"] for x in sd]
        rr = [x["engine_with_helper"]["recall_pct"] for x in sd]
        cpc = [x["engine_with_helper"]["cost_per_correct"] for x in sd]
        seedt = VGroup(small("four different streams, engine and helper", GOLD_E, 22), small("precision %.1f to %.1f" % (min(pp), max(pp)), BLUEc, 22), small("recall %.1f to %.1f" % (min(rr), max(rr)), GRNc, 22),
                       small("cost per correct %.2f to %.2f" % (min(cpc), max(cpc)), GLD, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(np.array([-3.4, 2.15, 0]))
        dn = small("do nothing is %.2f%% right, and catches no bad event at all" % Q["do_nothing_looks_right_pct"], GLD, 24).shift(DOWN * 2.9)
        self.nar("Now the quality of the decisions, on the hundred sixty thousand scored events.", [FadeIn(title), FadeIn(key), FadeIn(labs)])
        self.nar("Doing nothing is the first system.", [FadeIn(grp[0]), FadeIn(vals[0]), FadeIn(dn)])
        self.nar("About one percent of events are bad, so it looks ninety nine percent right.", still())
        self.nar("But it caught none, so precision and recall are both zero.", still())
        self.nar("That is why we never judge by how often a system is right.", still())
        self.nar("A fixed rule on the amount alone, set from the first events, has precision of about sixty five percent and recall of about sixty two.", [FadeIn(grp[1]), FadeIn(vals[1])])
        self.nar("The engine with its learner and no helper finds more of the bad events, eighty two percent, but only twenty eight percent of its alerts are real.", [FadeIn(grp[2]), FadeIn(vals[2])])
        self.nar("With the helper in the loop, precision rises to sixty eight percent, and recall reaches ninety one.", [FadeIn(grp[3]), FadeIn(vals[3])])
        self.nar("Helper asked about every event is the strongest at recall, ninety five percent, but its precision is only seventeen.", [FadeIn(grp[4]), FadeIn(vals[4])])
        self.nar("Why so low?", still())
        self.nar("Because the helper is wrong five times in a hundred, and about a hundred and fifty eight thousand events are normal.", still())
        self.nar("Those few wrong answers on normal events outnumber the real bad events by far.", Indicate(grp[4], color=REDc))
        self.nar("The engine asks the helper only about seven percent of the events, and those are the ones where its own score is unsure.", still())
        self.nar("One stream could be a lucky one, so we repeated the whole test on three more streams with different seeds.", FadeIn(seedt[0]))
        self.nar("Precision stayed between sixty seven and sixty eight percent, and recall between ninety and ninety two.", FadeIn(seedt[1:3]))
        self.nar("The cost per correct decision stayed between seventeen and nineteen hundredths, so the result is not a fluke of one stream.", FadeIn(seedt[3]))

    def sc15_cost(self):
        Q = MEAS["quality"]
        title = ttl("Cost per correct decision")
        e1 = MathTex(r"C", "=", r"c_{\mathrm{miss}}", r"\cdot", r"\mathrm{missed}", "+", r"c_{\mathrm{alarm}}", r"\cdot", r"\mathrm{wrong\ alerts}", "+", r"c_{\mathrm{call}}", r"\cdot", r"\mathrm{helper\ calls}", font_size=32, color=WHITE).shift(UP * 2.2)
        e1.set_color_by_tex(r"c_{\mathrm{miss}}", REDc)
        e1.set_color_by_tex(r"c_{\mathrm{alarm}}", GLD)
        e1.set_color_by_tex(r"c_{\mathrm{call}}", PUR)
        e2 = MathTex(r"\mathrm{cost\ per\ correct}", "=", r"C", r"\,/\,", r"\mathrm{correct\ decisions}", font_size=32, color=WHITE).next_to(e1, DOWN, buff=0.35)
        ass = small("%s: c_miss = 100, c_alarm = 5, c_call = 1" % ASSUME, GOLD_E, 20).next_to(e2, DOWN, buff=0.25)
        names = ["do nothing", "amount rule", "engine alone", "engine and helper", "helper on every event"]
        vals = [Q["do_nothing"]["cost_per_correct"], Q["amount_rule"]["cost_per_correct"], Q["engine_threshold_only"]["cost_per_correct"], Q["engine_with_helper_band"]["cost_per_correct"], Q["helper_on_every_event"]["cost_per_correct"]]
        cols = [GREY_B, GREY_B, BLUEc, GRNc, REDc]
        rowsv = VGroup()
        for i, (nm, v, c) in enumerate(zip(names, vals, cols)):
            y = -0.1 - 0.48 * i
            lab = small(nm, WHITE, 20).move_to(np.array([-4.2, y, 0]))
            lab.align_to(np.array([-6.2, 0, 0]), LEFT)
            b = Rectangle(width=max(2.4 * v / 1.4, 0.03), height=0.3, color=c, stroke_width=0).set_fill(c, 0.85)
            b.move_to(np.array([-3.4 + b.width / 2, y, 0]))
            t = small("%.3f" % v, WHITE, 20).next_to(b, RIGHT, buff=0.1)
            rowsv.add(VGroup(lab, b, t))
        sens = MEAS["quality"]["sensitivity"]
        rows = [["c_miss", "c_call", "engine", "helper on all", "no helper"]]
        for s in sens:
            rows.append(["%d" % s["c_miss"], "%.1f" % s["c_call"], comma(s["engine_cost"]), comma(s["helper_every_event_cost"]), comma(s["no_helper_cost"])])
        cc = [None] + [[None, None, GRNc, GREY_B, GREY_B] for _ in sens]
        tab = grid_table(rows, [0.9, 0.9, 1.2, 2.0, 1.4], 0.4, 20, GLD, cc, 3.6, 0.9)
        tcap = small("total cost at five price settings (assumptions)", GREY_B, 20).move_to(np.array([3.6, 1.4, 0]))
        comp = MEAS["speed"]["compute_cost"]
        cl = small("computing one event: about %.0e units, if a core costs 4 cents an hour (ASSUMPTION)" % comp["units_per_event_assumed"], GREY_B, 20).shift(DOWN * 3.0)
        self.nar("We now put one number on each system: the cost per correct decision.", [FadeIn(title)])
        self.nar("Start with the total cost.", [FadeIn(e1[0:5])])
        self.nar("Every missed bad event costs c miss.", still())
        self.nar("Every wrong alert costs c alarm.", FadeIn(e1[5:9]))
        self.nar("And every call to the helper costs c call.", FadeIn(e1[9:13]))
        self.nar("These prices are not measured.", FadeIn(ass))
        self.nar("We made them up: a miss is a hundred, a wrong alert is five, and a helper call is one.", still())
        self.nar("Divide the total by the number of correct decisions, and we can compare systems that make different kinds of mistakes.", FadeIn(e2))
        self.nar("Doing nothing costs a little over one unit per correct decision, because all those misses are expensive.", FadeIn(rowsv[0]))
        self.nar("The amount rule costs about forty two hundredths, and the engine alone costs about thirty.", [FadeIn(rowsv[1]), FadeIn(rowsv[2])])
        self.nar("With the helper used only in the uncertain band, the cost is about nineteen hundredths, the lowest of all.", FadeIn(rowsv[3]))
        self.nar("Asking the helper about everything is the most expensive, more than one unit, because it pays for a hundred and sixty thousand calls.", FadeIn(rowsv[4]))
        self.nar("These ranks depend on the prices, so we repeat the test with other prices.", [FadeOut(e1), FadeOut(e2), FadeOut(ass), FadeIn(tab), FadeIn(tcap)])
        self.nar("When a miss costs five hundred, the engine's advantage over no helper grows.", Indicate(tab, color=GLD))
        self.nar("When a call costs five, asking is not worth it, and the band disappears.", still())
        self.nar("Compare all this with the cost of the computing itself, which under a made up price is about two ten millionths of a unit per event.", FadeIn(cl))
        self.nar("So in this simulation, the mistakes and the helper calls are the cost, and the engine's own computing is almost free.", still())

    def sc14b_calibration(self):
        Q = MEAS["quality"]
        R = [r for r in Q["reliability"] if r["n"] > 0]
        title = ttl("Does a probability mean what it says?")
        ax = axes([0, 4, 1], [0, 4, 1], 4.2, 4.2, LEFT * 3.2 + DOWN * 0.3)
        diag = DashedLine(ax.c2p(0, 0), ax.c2p(4, 4), color=GREY_B, stroke_width=3)
        pts = VGroup(*[Dot(ax.c2p(4 + math.log10(max(r["mean_p"], 1e-4)), 4 + math.log10(max(r["rate"], 1e-4))), radius=0.1, color=GLD) for r in R])
        xl = small("what the engine says (log scale)", GREY_B, 20).next_to(ax, DOWN, buff=0.2)
        yl = small("how often it was bad", GREY_B, 20).next_to(ax, UP, buff=0.12)
        tag_diag = small("on the dashed line = honest", GREY_B, 20).move_to(ax.c2p(2.8, 0.5))
        rows = [("says 1.4%", R[3]), ("says 14%", R[6]), ("says 28%", R[7]), ("says 53%", R[8]), ("says 88%", R[9])]
        txt = VGroup(*[small("%s: bad %.1f%% of the time" % (a, 100 * b["rate"]), WHITE, 22) for a, b in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(np.array([3.4, 1.0, 0]))
        gp = small("average gap: %.1f percentage points" % (100 * Q["calibration_gap"]), GRNc, 24).move_to(np.array([3.4, -1.3, 0]))
        why = small("thresholds assume the number is honest", GLD, 22).move_to(np.array([3.4, -2.1, 0]))
        self.nar("One more check on the learner.", [FadeIn(title), Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("When it says a probability, does that mean what it says?", still())
        self.nar("We group the scored events by what the engine said, and count how often those events were really bad.", [Create(diag), FadeIn(tag_diag)])
        self.nar("If the engine were perfectly honest, every group would sit on the dashed line.", Indicate(diag, color=GREY_B))
        self.nar("Here are the ten groups.", [LaggedStart(*[FadeIn(p_) for p_ in pts], lag_ratio=0.15)])
        self.nar("For small probabilities the points hug the line, which is where most events live.", FadeIn(txt[0]))
        self.nar("For larger ones the engine is a little shy.", FadeIn(txt[1]))
        self.nar("When it says fourteen percent, about sixteen percent were bad.", still())
        self.nar("When it says twenty eight, thirty seven were bad, and when it says fifty three, sixty nine were.", FadeIn(txt[2:4]))
        self.nar("So the high probabilities understate the danger, and the engine is cautious in the wrong direction.", FadeIn(txt[4]))
        self.nar("Averaged over all events, the gap is small, under two tenths of a percentage point.", FadeIn(gp))
        self.nar("This matters because the thresholds come from prices and assume the numbers are honest.", FadeIn(why))
        self.nar("A shy engine would need its numbers corrected.", still())
