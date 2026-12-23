from v6c import *


def pair_bars(a, b, x0, base, w, hmax, vmax, ca, cb):
    n = len(a)
    bw = w / n
    ga = VGroup()
    gb = VGroup()
    for i in range(n):
        ha = max(hmax * a[i] / vmax, 0.02)
        hb = max(hmax * b[i] / vmax, 0.02)
        ra = Rectangle(width=bw * 0.4, height=ha, color=ca, stroke_width=0).set_fill(ca, 0.85).move_to(np.array([x0 + bw * (i + 0.3), base + ha / 2, 0]))
        rb = Rectangle(width=bw * 0.4, height=hb, color=cb, stroke_width=0).set_fill(cb, 0.85).move_to(np.array([x0 + bw * (i + 0.7), base + hb / 2, 0]))
        ga.add(ra)
        gb.add(rb)
    return ga, gb


class Wd:
    def sc16_drift(self):
        D = MEAS["drift"]
        s7 = D["seeds"][0]
        bw_ = [b["cost"] for b in s7["without_detector"]["blocks"]]
        bd_ = [b["cost"] for b in s7["with_detector"]["blocks"]]
        title = ttl("A drift scenario, end to end")
        x0, base, W, H = -6.0, -1.3, 8.2, 2.9
        ga, gb = pair_bars(bw_, bd_, x0, base, W, H, 11000.0, REDc, GRNc)
        axl = Line(np.array([x0, base, 0]), np.array([x0 + W, base, 0]), color=GREY_B, stroke_width=3)
        labs = VGroup(*[small("%dk" % (b["from"] // 1000), GREY_B, 20).move_to(np.array([x0 + W / 10 * (i + 0.5), base - 0.25, 0])) for i, b in enumerate(s7["with_detector"]["blocks"])])
        xcap = small("events, in blocks of 10,000", GREY_B, 20).move_to(np.array([x0 + W / 2, base - 0.65, 0]))
        ycap = small("cost per block (assumed prices)", GREY_B, 20).move_to(np.array([x0 + 1.8, 1.95, 0]))
        cx = x0 + W / 10 * 2.0
        chl = DashedLine(np.array([cx, base, 0]), np.array([cx, base + H + 0.1, 0]), color=GLD, stroke_width=3)
        chl_t = small("the world changes", GLD, 20).move_to(np.array([cx + 1.2, 2.45, 0]))
        al_x = x0 + W / 10 * (2.0 + 0.19)
        alarm_ev = [a_ for a_ in s7["with_detector"]["alarms"] if a_ >= s7["change_index"]][0]
        tri = Triangle(color=GRNc, stroke_width=3).set_fill(GRNc, 1).scale(0.14).move_to(np.array([al_x, base + 0.02, 0]))
        leg = VGroup(VGroup(Square(0.22, color=REDc, stroke_width=0).set_fill(REDc, 0.9), small("no detector", REDc, 20)).arrange(RIGHT, buff=0.12),
                     VGroup(Square(0.22, color=GRNc, stroke_width=0).set_fill(GRNc, 0.9), small("with detector", GRNc, 20)).arrange(RIGHT, buff=0.12),
                     VGroup(Triangle(color=GRNc, stroke_width=3).set_fill(GRNc, 1).scale(0.12), small("alarm at event %s" % comma(alarm_ev), GRNc, 20)).arrange(RIGHT, buff=0.12)).arrange(RIGHT, buff=0.45).move_to(np.array([x0 + W / 2, base - 1.15, 0]))
        sums = D["sum_over_seeds"]
        sa, sb = sums["without_detector"], sums["with_detector"]
        red = 100.0 * (1 - sb["cost_first_20000_after"] / sa["cost_first_20000_after"])
        panel = VGroup(small("four streams, 20,000 events", GREY_B, 20), small("after the change:", GREY_B, 20),
                       small("no detector: cost %s" % comma(sa["cost_first_20000_after"]), REDc, 20), small("missed %d bad events" % sa["missed_first_20000_after"], REDc, 20),
                       small("detector: cost %s" % comma(sb["cost_first_20000_after"]), GRNc, 20), small("missed %d bad events" % sb["missed_first_20000_after"], GRNc, 20),
                       small("%.0f%% less cost" % red, GLD, 28)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(np.array([4.3, -0.55, 0]))
        new = VGroup(small("new bad events:", GOLD_E, 20), small("normal amounts,", WHITE, 20), small("30 events in a burst", WHITE, 20), small("from a single user", WHITE, 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(np.array([4.3, 1.9, 0]))
        self.nar("Now the scenario the engine was built for: the bad events change their behaviour.", [FadeIn(title), Create(axl), FadeIn(labs), FadeIn(xcap)])
        self.nar("Until event one hundred thousand the bad events are big amounts, which the learner has learned to catch.", [FadeIn(ga[0]), FadeIn(gb[0]), FadeIn(ga[1]), FadeIn(gb[1]), FadeIn(ycap), FadeIn(leg[:2])])
        self.nar("Then they change.", [Create(chl), FadeIn(chl_t), FadeIn(new)])
        self.nar("New bad events come in bursts of thirty from a single user, and their amounts look completely normal.", still())
        self.nar("The amount feature is now useless, and only the count feature can tell the new bad events from normal ones.", still())
        self.nar("First, the engine without the detector.", [FadeIn(ga[2]), FadeIn(ga[3])])
        self.nar("The red bars show how the cost jumps in the block where the change happens.", still())
        self.nar("It recovers on its own, slowly, because the labels keep teaching the learner.", [FadeIn(ga[4:])])
        self.nar("But it pays for many blocks.", still())
        self.nar("The detector watches only the bad events whose labels have arrived, and tracks how many of them the engine had ignored.", still())
        self.nar("When that share climbs higher than chance can explain, it raises the alarm.", still())
        self.nar("Now the engine with the detector, in green.", [FadeIn(gb[2:]), FadeIn(tri), FadeIn(leg[2])])
        self.nar("It sees the misses rise and restarts the learner's step size.", still())
        self.nar("The alarm came about nineteen hundred events after the change, and the green bar is less than half the red one.", Indicate(gb[2], color=GRNc))
        self.nar("One stream could be luck, so we ran four streams with different seeds.", FadeIn(panel[0:2]))
        self.nar("Without the detector, the first twenty thousand events after the change cost forty eight thousand units and missed three hundred eighty bad events.", FadeIn(panel[2:4]))
        self.nar("With the detector, the cost is twenty thousand five hundred, and the misses are one hundred seventy.", FadeIn(panel[4:6]))
        self.nar("That is a cost reduction of more than half.", FadeIn(panel[6]))
        self.nar("It is a simulated change that we planned, so a real change could be harder or easier to catch.", still())

    def sc17_delay(self):
        D = MEAS["drift"]
        title = ttl("Why the alarm waits: labels are late")
        gaps = [r["detection_delay_after_first_bad_event"] for r in D["seeds"]]
        seeds = [r["seed"] for r in D["seeds"]]
        bars = bars_from(gaps, GLD, 5.0, 2.4, np.array([-6.5, -1.6, 0]), vmax=700.0)
        gl = VGroup(*[small("%d" % g, WHITE, 20).next_to(bars[i], UP, buff=0.04) for i, g in enumerate(gaps)])
        sl = VGroup(*[small("%d" % s_, GREY_B, 20).move_to(np.array([-6.5 + 5.0 / 4 * (i + 0.5), -1.9, 0])) for i, s_ in enumerate(seeds)])
        cap1 = small("events from first new bad event to alarm", GREY_B, 20).move_to(np.array([-4.0, 1.35, 0])).align_to(np.array([-6.5, 0, 0]), LEFT)
        sixty = small("60 s delay x 10 events/s = 600 events", GRNc, 22).move_to(np.array([-3.4, 2.1, 0]))
        sw = D["label_delay_sweep_seed7"]
        recs = [x["after_first_20000"]["recall_pct"] for x in sw]
        costs = [x["after_first_20000"]["cost"] for x in sw]
        rb = bars_from(recs, GRNc, 4.8, 2.4, np.array([1.8, -1.6, 0]), vmax=100.0)
        rl = VGroup(*[small("%.0f%%" % r_, WHITE, 20).next_to(rb[i], UP, buff=0.04) for i, r_ in enumerate(recs)])
        dl = VGroup(*[small("0 s" if x["label_delay_s"] == 0 else "%d s" % x["label_delay_s"], GREY_B, 20).move_to(np.array([1.8 + 4.8 / 4 * (i + 0.5), -1.9, 0])) for i, x in enumerate(sw)])
        cap2 = small("recall after the change", GREY_B, 20).move_to(np.array([4.2, 1.35, 0])).align_to(np.array([1.8, 0, 0]), LEFT)
        cl = VGroup(*[small(comma(c), GOLD_E, 20).move_to(np.array([1.8 + 4.8 / 4 * (i + 0.5), -2.4, 0])) for i, c in enumerate(costs)])
        ccap = small("cost in those 20,000 events", GOLD_E, 20).move_to(np.array([4.2, -2.85, 0]))
        fa = D["seeds"]
        nfa = sum(r["false_alarms_before_change"] for r in fa)
        fal = small("false alarms before the change: %d in four streams" % nfa, REDc, 22).move_to(np.array([-3.0, -3.1, 0]))
        self.nar("The detector cannot react faster than the labels allow, and here is why.", [FadeIn(title)])
        self.nar("A miss is only known as a miss when the true label arrives.", still())
        self.nar("Before that, the engine has no idea it was wrong.", still())
        self.nar("So the alarm can come no earlier than the label delay after the first new bad event.", FadeIn(sixty))
        self.nar("In our four streams, the alarm came between six hundred and six hundred sixty events after the first new bad event.", [Create(bars), FadeIn(gl), FadeIn(sl), FadeIn(cap1)])
        self.nar("Sixty seconds of label delay at ten events a second is six hundred events.", Indicate(sixty, color=GRNc))
        self.nar("The alarm came almost exactly that late.", still())
        self.nar("We tried different delays on the first stream.", still())
        self.nar("With labels instantly available the alarm came only twelve events after the first new bad event.", still())
        self.nar("With a delay of one minute, recall in the next twenty thousand events was seventy nine percent.", [Create(rb), FadeIn(rl), FadeIn(dl), FadeIn(cap2)])
        self.nar("With ten minutes it fell to forty, and with an hour of delay it was six percent, which means the engine is blind.", Indicate(rb[3], color=REDc))
        self.nar("The costs in these twenty thousand events grow in the same order, from three thousand to twenty one thousand.", FadeIn(cl))
        self.nar("The lesson is that a drift detector is limited by how fast the truth comes back.", FadeIn(ccap))
        self.nar("Fast labels are worth more than a clever detector.", still())
        self.nar("And the detector raises false alarms as well.", FadeIn(fal))
        self.nar("Before the change, there were five of them in four long streams.", still())
        self.nar("A false alarm only restarts the learning speed, so it cost almost nothing in the stationary test.", still())

    def sc18_late(self):
        F = MEAS["failures"]
        T = F["tumbling_lateness"]
        V = F["very_late"]
        title = ttl("Failure 1: late events")
        rows = [["wait before closing a minute", "events dropped", "minute totals wrong"]]
        for t in T:
            rows.append(["%d seconds" % t["lateness_s"], "%.2f%%" % t["events_dropped_pct"], "%.1f%%" % t["windows_wrong_pct"]])
        cc = [None] + [[None, (GRNc if t["events_dropped_pct"] == 0 else REDc), (GRNc if t["windows_wrong_pct"] < 5 else REDc)] for t in T]
        tab = grid_table(rows, [4.4, 2.6, 3.2], 0.5, 22, GLD, cc, 0.0, 1.5)
        v2 = PRIOR["2"]["tumbling"][0]["events_dropped_pct"]
        same = small("video 2 measured %.3f%% dropped at zero wait" % v2, GREY_B, 22).shift(DOWN * 0.8)
        vl = VGroup(small("then we delayed 2% of events by 120 to 200 seconds", WHITE, 24),
                    small("%.2f%% did not fit into any cell, and were left out of the windows" % V["too_old_pct"], GLD, 22),
                    small("%.2f%% of the money is missing from the minute totals" % V["minute_totals"]["amount_missing_from_totals_pct"], GLD, 22),
                    small("decisions: precision %.1f%%, recall %.1f%%, as before" % (V["result"]["precision_pct"], V["result"]["recall_pct"]), GRNc, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(DOWN * 2.0)
        self.nar("The first failure is the oldest one: events that arrive late, which we met in video two.", [FadeIn(title)])
        self.nar("A minute total is closed after a wait.", [FadeIn(tab[:3])])
        self.nar("If a late event arrives after that, it is dropped from the total.", still())
        self.nar("With no wait, one event in about seventy five is dropped, and nearly every minute total is wrong.", FadeIn(tab[3:6]))
        self.nar("With a wait of five seconds it is still ninety nine percent of the totals that are wrong.", FadeIn(tab[6:9]))
        self.nar("Only a wait longer than the longest delay, thirty one seconds here, makes the totals right.", FadeIn(tab[9:12]))
        self.nar("The few totals still off at that wait come from the Bloom filter, which once took a new event for a repeat.", still())
        self.nar("The first row reproduces video two's number exactly, which is a good sign that the integration kept the old behaviour.", FadeIn(same))
        self.nar("Now a harder case: two percent of events delayed by more than two minutes.", FadeIn(vl[0]))
        self.nar("Those events do not fit into any of the thirteen cells, so the engine counts them and leaves them out of the windows.", FadeIn(vl[1]))
        self.nar("About two percent of the amount is missing from the totals, which would matter for money reports.", FadeIn(vl[2]))
        self.nar("The decisions hardly changed, because scoring uses the window that exists now.", FadeIn(vl[3]))
        self.nar("Late events spoil the reports more than the alerts.", still())

    def sc19_burst(self):
        F = MEAS["failures"]
        B = F["burst"]
        A = F["baseline_absent_probe"]
        title = ttl("Failure 2: a burst of events")
        calm = VGroup(*[Dot(np.array([-5.6 + 1.2 * i, 1.6, 0]), radius=0.1, color=BLUEc) for i in range(9)])
        rush = VGroup(*[Dot(np.array([-5.6 + 0.12 * i, 0.8, 0]), radius=0.06, color=BLUEc) for i in range(90)])
        c1 = small("normal: 10 events per second", GREY_B, 20).move_to(np.array([-3.4, 2.15, 0]))
        c2 = small("burst: %d per second for one minute (illustration of density)" % round(B["rate_in_burst_events_per_s"]), REDc, 20).move_to(np.array([-1.9, 0.25, 0]))
        lat = VGroup(small("time per event: median %.0f us in the burst, %.0f us overall" % (B["latency_median_us_burst"], B["latency_median_us_all"]), GRNc, 22),
                     small("memory: %.2f MB, as before" % B["engine_mb_end"], GRNc, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(np.array([-2.7, -0.55, 0]))
        pr = B["absent_probe_end_of_burst"]
        sk = VGroup(small("sketches at the end of the burst", GOLD_E, 22),
                    small("unseen users given a count above zero: %.0f%%  (before: %.0f%%)" % (pr["count_overestimated_pct"], A["count_overestimated_pct"]), REDc, 22),
                    small("unseen ids taken as repeats: %.0f%%  (before: %.0f%%)" % (pr["bloom_false_positive_pct"], A["bloom_false_positive_pct"]), REDc, 22),
                    small("real events thrown away as repeats: %s of %s" % (comma(B["legit_events_dropped_in_burst"]), comma(B["events_in_burst"])), REDc, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(np.array([-1.0, -2.15, 0]))
        q0, q1, q2 = B["before_burst_20000"], B["burst_segment_result"], B["after_burst_5000"]
        res = VGroup(small("precision / recall", GREY_B, 20), small("before: %.0f / %.0f" % (q0["precision_pct"], q0["recall_pct"]), GRNc, 22), small("during: %.0f / %.0f" % (q1["precision_pct"], q1["recall_pct"]), REDc, 22),
                     small("after: %.0f / %.0f" % (q2["precision_pct"], q2["recall_pct"]), GRNc, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(np.array([4.9, -1.3, 0]))
        self.nar("The second failure is a burst.", [FadeIn(title), FadeIn(calm), FadeIn(c1)])
        self.nar("Suddenly ten times as many events arrive each second.", still())
        self.nar("We squeezed a stretch of the stream, so a hundred events arrive each second for a whole minute.", [FadeIn(rush), FadeIn(c2)])
        self.nar("Speed is not the problem.", FadeIn(lat))
        self.nar("The time per event stayed the same, and memory stayed the same.", still())
        self.nar("The engine could process thousands of events per second, so a hundred is easy.", still())
        self.nar("The problem is inside the sketches.", FadeIn(sk[0]))
        self.nar("They were sized for a minute of about six hundred events, and now a minute holds six thousand.", still())
        self.nar("The tables fill up.", FadeIn(sk[1]))
        self.nar("By the end of the burst, nine out of ten users that never appeared were given a count above zero.", still())
        self.nar("The Bloom filter filled too, and half of the new ids looked like repeats.", FadeIn(sk[2]))
        self.nar("So the engine threw away nearly two in five real events of the burst as supposed repeats.", FadeIn(sk[3]))
        self.nar("Precision and recall in the burst fell from about sixty seven and eighty eight to fifty two and forty seven.", FadeIn(res[:3]))
        self.nar("When the burst ended and the cells cleared, quality came back.", FadeIn(res[3]))
        self.nar("The cure is to size the sketches for the highest rate we expect, or to make cells shorter when the rate rises.", still())
        self.nar("We did not build that.", still())

    def sc20_collisions(self):
        F = MEAS["failures"]
        C = F["count_min_width_sweep"]
        Bs = F["bloom_size_sweep"]
        title = ttl("Failure 3: hash collisions")
        w = [c["cm_w"] for c in C]
        rec = [c["after_change_20000_to_60000"]["recall_pct"] for c in C]
        mem = [c["engine_mb"] for c in C]
        ov = [c["absent_probe"]["count_overestimated_pct"] for c in C]
        bars = bars_from(rec, GRNc, 5.0, 2.0, np.array([-6.0, -1.7, 0]), vmax=100.0)
        rl = VGroup(*[small("%.0f%%" % r_, WHITE, 20).next_to(bars[i], UP, buff=0.04) for i, r_ in enumerate(rec)])
        wl = VGroup(*[small("%s" % comma(x), GREY_B, 20).move_to(np.array([-6.0 + 5.0 / 5 * (i + 0.5), -1.95, 0])) for i, x in enumerate(w)])
        ml = VGroup(*[small("%.2f" % m_, GOLD_E, 20).move_to(np.array([-6.0 + 5.0 / 5 * (i + 0.5), -2.35, 0])) for i, m_ in enumerate(mem)])
        ol = VGroup(*[small("%.0f%%" % o_, REDc, 20).move_to(np.array([-6.0 + 5.0 / 5 * (i + 0.5), -2.75, 0])) for i, o_ in enumerate(ov)])
        cap1 = small("recall after the change", GREY_B, 20).move_to(np.array([-4.6, 0.85, 0]))
        keyl = VGroup(small("row 1: columns", GREY_B, 20), small("row 2: engine memory, MB", GOLD_E, 20), small("row 3: unseen users counted above zero", REDc, 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to(np.array([-3.5, 1.85, 0])).align_to(np.array([-6.2, 0, 0]), LEFT)
        bits = [b["bloom_bits_per_cell"] for b in Bs]
        drop = [b["legit_dropped_pct"] for b in Bs]
        caught = [b["duplicates_caught_pct"] for b in Bs]
        tb = [["bits", "events lost", "repeats caught"]]
        for i in range(5):
            tb.append(["%s" % comma(bits[i]), "%.2f%%" % drop[i], "%.1f%%" % caught[i]])
        cc = [None] + [[None, (REDc if drop[i] > 1.0 else (GLD if drop[i] > 0.05 else GRNc)), (GRNc if caught[i] > 99.9 else GLD)] for i in range(5)]
        tab = grid_table(tb, [1.1, 1.7, 1.9], 0.42, 20, GLD, cc, 3.85, 1.5)
        cap2 = small("Bloom bits per cell, 1% repeats", GREY_B, 20).move_to(np.array([3.85, 2.1, 0]))
        self.nar("The third failure is a collision, the price of using small tables.", [FadeIn(title)])
        self.nar("We measure it by shrinking them.", still())
        self.nar("First the Count-Min table, on the drift stream where the count feature matters most.", [FadeIn(cap1), FadeIn(keyl)])
        self.nar("With sixteen columns, nothing is left of the signal.", [Create(bars[0]), FadeIn(rl[0]), FadeIn(wl[0]), FadeIn(ml[0]), FadeIn(ol[0])])
        self.nar("Recall after the change is five percent.", still())
        self.nar("With sixty four columns it is nineteen, and with two hundred fifty six it is seventy three.", [Create(bars[1]), Create(bars[2]), FadeIn(rl[1]), FadeIn(rl[2]), FadeIn(wl[1]), FadeIn(wl[2]), FadeIn(ml[1]), FadeIn(ml[2]), FadeIn(ol[1]), FadeIn(ol[2])])
        self.nar("At our default of a thousand and twenty four columns it is eighty six, and four times more columns add one more point.", [Create(bars[3]), Create(bars[4]), FadeIn(rl[3]), FadeIn(rl[4]), FadeIn(wl[3]), FadeIn(wl[4]), FadeIn(ml[3]), FadeIn(ml[4]), FadeIn(ol[3]), FadeIn(ol[4])])
        self.nar("The warning light is the bottom row: when too many unseen users get a count above zero, recall is already collapsing.", Indicate(ol, color=REDc))
        self.nar("Now the Bloom filter.", [FadeIn(cap2), FadeIn(tab[:3])])
        self.nar("Too small a filter is worse than none, because it throws away real events.", still())
        self.nar("With sixty four bits per cell, ninety two percent of all real events were lost as supposed repeats.", FadeIn(tab[3:6]))
        self.nar("At five hundred twelve bits, seven percent.", FadeIn(tab[6:12]))
        self.nar("At a thousand and twenty four bits, a quarter of one percent.", still())
        self.nar("At our default, two thousand and forty eight, one event in a hundred thousand was lost, and every repeat was caught.", FadeIn(tab[12:15]))
        self.nar("The twin comparison and the absent key probe would catch a bad choice of sizes before it reaches users.", still())

    def sc21_restart(self):
        R = MEAS["restart"]["modes"]
        title = ttl("Failure 4: the engine restarts")
        names = ["no\ncrash", "cold\nrestart", "check-\npoint", "checkpoint\n+ replay"]
        keys = ["no_crash", "cold_restart", "checkpoint", "checkpoint_plus_replay"]
        c5 = [R[k]["first_5000_after_crash"]["cost"] for k in keys]
        c20 = [R[k]["first_20000_after_crash"]["cost"] for k in keys]
        cols = [GREY_B, REDc, GRNc, BLUEc]
        b5 = bars_from(c5, GRNc, 5.6, 2.0, np.array([-6.9, -1.4, 0]), vmax=2400.0)
        b20 = bars_from(c20, GRNc, 5.6, 2.0, np.array([0.6, -1.4, 0]), vmax=6000.0)
        for i in range(4):
            b5[i].set_fill(cols[i], 0.85)
            b20[i].set_fill(cols[i], 0.85)
        v5 = VGroup(*[small(comma(v), WHITE, 20).next_to(b5[i], UP, buff=0.04) for i, v in enumerate(c5)])
        v20 = VGroup(*[small(comma(v), WHITE, 20).next_to(b20[i], UP, buff=0.04) for i, v in enumerate(c20)])
        l5 = VGroup(*[small(n_, GREY_B, 20).move_to(np.array([-6.9 + 5.6 / 4 * (i + 0.5), -1.95, 0])) for i, n_ in enumerate(names)])
        l20 = VGroup(*[small(n_, GREY_B, 20).move_to(np.array([0.6 + 5.6 / 4 * (i + 0.5), -1.95, 0])) for i, n_ in enumerate(names)])
        cap5 = small("cost, first 5,000 events after the crash", GREY_B, 20).move_to(np.array([-4.1, 1.0, 0]))
        cap20 = small("cost, first 20,000 events", GREY_B, 20).move_to(np.array([3.4, 1.0, 0]))
        cold = R["cold_restart"]["first_5000_after_crash"]
        nc = R["no_crash"]["first_5000_after_crash"]
        why = VGroup(small("cold restart: the helper was asked %s times, against %s" % (comma(cold["asked"]), comma(nc["asked"])), REDc, 22),
                     small("precision %.0f%%, recall %.0f%%, because the engine knows nothing" % (cold["precision_pct"], cold["recall_pct"]), REDc, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(np.array([-1.5, -3.1, 0]))
        ck = R["checkpoint"]
        snap = VGroup(small("checkpoint size %.0f KB" % ck["snapshot_kb"], GRNc, 24), small("time to restore %.1f ms" % ck["restore_ms"], GRNc, 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(np.array([4.6, 2.3, 0]))
        crash = MEAS["restart"]["crash_at_event"]
        ckp = MEAS["restart"]["checkpoint_at_event"]
        self.nar("The fourth failure is the plainest of all: the process dies and starts again.", [FadeIn(title)])
        self.nar("The engine holds its memory in a few lists and counters, so by default a restart means an empty engine.", still())
        self.nar("We crashed the engine at event seventy thousand, and tried four ways to continue.", [FadeIn(cap5)])
        self.nar("The grey bar is the engine that never crashed.", [Create(b5[0]), FadeIn(v5[0]), FadeIn(l5[0])])
        self.nar("It is our reference.", still())
        self.nar("The red bar is a cold restart.", [Create(b5[1]), FadeIn(v5[1]), FadeIn(l5[1])])
        self.nar("The windows are empty, the learner has forgotten everything, and so the cost in the next five thousand events is more than double.", still())
        self.nar("It stays safe because the decision layer asks the helper whenever the learner is unsure, and an ignorant learner is unsure about everything.", FadeIn(why))
        self.nar("The green bar is a restart from a checkpoint, a saved copy of the engine taken ten thousand events earlier.", [Create(b5[2]), FadeIn(v5[2]), FadeIn(l5[2])])
        self.nar("The copy is small, and loading it takes a couple of milliseconds.", FadeIn(snap))
        self.nar("The blue bar adds a replay of the ten thousand events since the checkpoint, from a log.", [Create(b5[3]), FadeIn(v5[3]), FadeIn(l5[3])])
        self.nar("It is the closest to no crash at all.", still())
        self.nar("Over the first twenty thousand events the cold restart still costs about forty percent more, and the other two are close to the reference.", [FadeIn(cap20), Create(b20), FadeIn(v20), FadeIn(l20)])
        self.nar("This engine has no automatic checkpointing, and no log to replay from.", still())
        self.nar("We built the pieces and tested them, but not the machinery around them.", still())

    def sc22_summary(self):
        F = MEAS["failures"]
        title = ttl("Failure modes at a glance")
        B = F["burst"]
        R = MEAS["restart"]["modes"]
        rows = [["failure", "what we saw", "what helps"],
                ["late events", "%.1f%% of the amount missing" % F["very_late"]["minute_totals"]["amount_missing_from_totals_pct"], "longer wait, report with a delay"],
                ["burst", "%.0f%% of real events dropped" % (100.0 * B["legit_events_dropped_in_burst"] / B["events_in_burst"]), "size for the peak rate"],
                ["collisions", "recall %.0f%% with tiny tables" % F["count_min_width_sweep"][0]["after_change_20000_to_60000"]["recall_pct"], "size tables, probe unseen keys"],
                ["slow labels", "recall %.0f%% after an hour delay" % MEAS["drift"]["label_delay_sweep_seed7"][3]["after_first_20000"]["recall_pct"], "faster labels, the helper band"],
                ["restart", "cost x%.1f for 5,000 events" % (R["cold_restart"]["first_5000_after_crash"]["cost"] / R["no_crash"]["first_5000_after_crash"]["cost"]), "checkpoint and replay"]]
        cc = [None] + [[WHITE, REDc, GRNc] for _ in range(5)]
        tab = grid_table(rows, [2.6, 5.0, 4.4], 0.62, 22, GLD, cc, 0.0, 1.6)
        self.nar("Here are the five failure modes together, with what we saw and what helps.", [FadeIn(title), FadeIn(tab[:3])])
        self.nar("Late events and bursts hurt the totals and the sketches, and the fix is a matter of sizing and waiting.", [FadeIn(tab[3:9])])
        self.nar("Collisions and slow labels hurt the learner, and the fix is to measure them with probes and to speed up the labels.", [FadeIn(tab[9:15])])
        self.nar("A restart is cheap if we saved a copy, and expensive if we did not.", [FadeIn(tab[15:18])])
        self.nar("None of these was a surprise, but each one has a number now.", still())
