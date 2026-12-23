from v3a import *
from v3c import bitrow


class We:
    def sc27_ring_idea(self):
        title = ttl("A sketch in every bucket")
        n = 10
        slots = VGroup(*[Rectangle(width=1.05, height=1.2, color=GRNc, stroke_width=3).set_fill(GRNc, 0.08) for _ in range(n)]).arrange(RIGHT, buff=0.12).shift(UP * 0.4)
        icons = VGroup(*[icon("chip", PUR, 0.5).move_to(s_.get_center() + UP * 0.1) for s_ in slots])
        keys = ["k=%d" % (40 + i) for i in range(n)]
        kt = VGroup(*[lab(k, 20, GREY_B).next_to(slots[i], DOWN, buff=0.08) for i, k in enumerate(keys)])
        ill = lab("illustration: 10 of the 61 slots", 20, GOLD_E).shift(DOWN * 1.0 + RIGHT * 3.8)
        ev = Dot(radius=0.14, color=BLUEc).move_to(slots[4].get_center() + UP * 2.0)
        et = lab("event at time 44.7 s", 22, BLUEc).next_to(ev, RIGHT, buff=0.15)
        fl = ev.animate.move_to(slots[4].get_center())
        hi = SurroundingRectangle(slots[4], color=GLD, buff=0.05)
        rule = lab("slot = bucket number mod 61, as in video 2", 22, GLD).shift(DOWN * 1.7)
        same = lab("every slot holds the same kind of sketch, same size, same seeds", 22, WHITE).shift(DOWN * 2.4)
        rs = lab("a reused slot starts again with a fresh empty sketch", 22, REDc).shift(DOWN * 3.0)
        self.nar("Video two left us a ring of slots, one per second, and each slot held a sum.", [FadeIn(title), FadeIn(slots), FadeIn(kt)])
        self.nar("Now each slot holds a small sketch instead, drawn here as a chip.", [FadeIn(icons), FadeIn(ill)])
        self.nar("An event arrives with its event time, and we find its bucket exactly as before.", [FadeIn(ev), FadeIn(et)])
        self.nar("The bucket number picks the slot, by the remainder after dividing by the number of slots.", [FadeIn(rule), Create(hi)])
        self.nar("The event then updates the sketch in that slot, and not a sum.", fl)
        self.nar("For a Count-Min slot that means adding the user id, for a Bloom slot adding the device, and for a quantile slot adding the amount.", still())
        self.nar("All slots hold sketches of the same shape and the same seeds, which is what makes them mergeable.", FadeIn(same))
        self.nar("When time moves on and a slot is reused, the old sketch is thrown away and a fresh empty one takes its place.", FadeIn(rs))

    def sc28_ring_query(self):
        title = ttl("Answering a question about the last minute")
        n = 12
        slots = VGroup(*[Rectangle(width=0.85, height=1.0, color=GRNc, stroke_width=3).set_fill(GRNc, 0.08) for _ in range(n)]).arrange(RIGHT, buff=0.1).shift(UP * 1.5)
        icons = VGroup(*[icon("chip", PUR, 0.4).move_to(s_.get_center()) for s_ in slots])
        win = Rectangle(width=0.95 * 10, height=1.4, color=GLD, stroke_width=5).move_to((slots[1].get_center() + slots[10].get_center()) / 2 + UP * 0.0)
        wl = lab("the latest 60 slots (10 drawn here)", 22, GLD).next_to(win, UP, buff=0.1)
        ill = lab("illustration: 12 of 61 slots", 20, GOLD_E).shift(DOWN * 0.1 + LEFT * 4.8)
        big = node("merged sketch", "chip", PUR, w=2.8, h=1.6, fs=22).shift(LEFT * 2.0 + DOWN * 1.4)
        ars = VGroup(*[arrow_c(slots[i].get_bottom(), big.get_top() + RIGHT * (i - 5.5) * 0.2, PUR, 2, 0.15) for i in range(1, 11)])
        q = VGroup(lab("Count-Min: events of user 113?", 22, WHITE), lab("Bloom: was this device seen?", 22, WHITE), lab("DDSketch: p99 amount?", 22, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(RIGHT * 3.2 + DOWN * 1.3)
        cost = lab("work per question: merge about 60 small sketches, whatever the number of events", 22, GREEN if False else GRNc).shift(DOWN * 3.2)
        old = lab("the oldest slot is outside the window, so it is left out", 22, REDc).shift(DOWN * 0.1 + RIGHT * 2.8)
        self.nar("To answer a question about the last minute, we merge the sketches of the latest sixty slots.", [FadeIn(title), FadeIn(slots), FadeIn(icons), FadeIn(ill)])
        self.nar("The window frame picks them out, exactly as it picked sums in video two.", [Create(win), FadeIn(wl)])
        self.nar("Merging is the adding or the OR we saw a moment ago, so the sketches pour into one merged sketch.", [FadeIn(big), LaggedStart(*[Create(a) for a in ars], lag_ratio=0.1)])
        self.nar("The merged sketch is the same as if we had built one sketch from the events of that minute.", Indicate(big, color=PUR))
        self.nar("We tested this exactly, on all three sketch types.", still())
        self.nar("The merged table, bits and counts equal those of a sketch built by scanning the event list.", still())
        self.nar("Now any of the three questions can be put to the merged sketch.", FadeIn(q[0]))
        self.nar("How many events did one user send in the last minute, or was this device seen in the last minute?", FadeIn(q[1]))
        self.nar("Or what is the p99 amount in the last minute?", FadeIn(q[2]))
        self.nar("A slot older than the window may still sit in the ring, and the query skips it by its bucket number.", FadeIn(old))
        self.nar("The cost of a question is the cost of merging sixty small sketches, and it does not grow with the number of events.", FadeIn(cost))

    def sc29_ring_measured(self):
        title = ttl("Measured: a ring of sketches")
        wr = MEAS["window_ring"]
        c = wr["countmin"]
        bb = wr["bloom_big"]
        bs_ = wr["bloom_small"]
        dd = wr["ddsketch"]["worst_rel_error_pct"]
        top = lab("%d queries, one minute window, %s slots, about %.0f events and %.0f users in the window" % (wr["queries"], wr["slots"], wr["mean_events_in_window"], wr["mean_distinct_users_in_window"]), 22, GREY_B).shift(UP * 2.6)
        r1 = VGroup(lab("Count-Min, 128 by 4 in each slot", 24, PUR), lab("never low (%d underestimates)" % c["underestimates"], 22, GRNc), lab("mean overestimate %.2f, worst %d, promise %.1f" % (c["mean_overestimate"], c["worst_overestimate"], c["eps_times_window_events"]), 22, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).shift(UP * 1.4 + LEFT * 2.5)
        r2 = VGroup(lab("Bloom, 8,192 bits in each slot", 24, PUR), lab("wrong yes: %.2f%%, formula %.2f%%" % (bb["false_positive_pct"], bb["theory_fp_pct"]), 22, WHITE), lab("missed users: %d" % bb["false_negatives"], 22, GRNc)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).shift(DOWN * 0.1 + LEFT * 2.5)
        r3 = VGroup(lab("Bloom, only 512 bits in each slot", 24, REDc), lab("wrong yes: %.1f%%, formula %.1f%%" % (bs_["false_positive_pct"], bs_["theory_fp_pct"]), 22, REDc)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).shift(DOWN * 1.4 + LEFT * 2.5)
        r4 = VGroup(lab("DDSketch, alpha 2% in each slot", 24, PUR), lab("worst error p50, p90, p99: %.2f, %.2f, %.2f percent" % (dd["0.5"], dd["0.9"], dd["0.99"]), 22, GRNc)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).shift(DOWN * 2.6 + LEFT * 2.5)
        mem = VGroup(lab("memory of the ring of Count-Min:", 22, GREY_B), lab("%s counters" % format(c["counters_in_ring"], ","), 24, WHITE), lab("the exact window list:", 22, GREY_B), lab("about %d events here" % wr["exact_events_per_minute_at_10_per_s"], 24, WHITE), lab("at 1,000 events a second: 60,000", 22, GOLD_E)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).shift(RIGHT * 3.7 + UP * 0.2)
        ar = lab("arithmetic", 20, GOLD_E).next_to(mem[4], DOWN, buff=0.1)
        self.nar("We put a ring of sketches on our stream and asked questions of the last minute, every five thousand events.", [FadeIn(title), FadeIn(top)])
        self.nar("For Count-Min, with a small table of 128 by 4 in every slot, no estimate was ever below the truth.", FadeIn(r1[0:2]))
        self.nar("The average overestimate was 2.27 events, and the worst was 8, against a promise of about 12.", FadeIn(r1[2]))
        self.nar("This is far better than the whole stream, because the promise grows with N, and a minute holds only about six hundred events.", still())
        self.nar("For the Bloom filter, 8,192 bits per slot gave 0.11 percent wrong yes answers, matching the formula, and no missed users.", FadeIn(r2))
        self.nar("Here is a trap we fell into on purpose: a filter with only 512 bits per slot.", FadeIn(r3[0]))
        self.nar("Each small filter looks fine on its own, but merging sixty of them fills almost every bit, and 93 percent of the answers were wrong.", FadeIn(r3[1]))
        self.nar("The lesson is that every slot must be sized for the whole window, and not for its own second.", still())
        self.nar("For the quantile sketch, the worst error over all queries stayed under two percent, at the median, the p90 and the p99.", FadeIn(r4))
        self.nar("Now the honest part about memory.", FadeIn(mem[0:2]))
        self.nar("In this small simulation the exact window is tiny, about six hundred events, so the ring of Count-Min counters is actually larger.", FadeIn(mem[2:4]))
        self.nar("At a thousand events a second the exact list would be sixty thousand events, and the ring would not change at all.", [FadeIn(mem[4]), FadeIn(ar)])
        self.nar("That is the point of the ring: its size is fixed, so it is the exact method that must grow.", still())

    def sc30_table(self):
        title = ttl("The three sketches side by side")
        mt = MEAS["memory_table"]
        cm = [c for c in MEAS["countmin"]["configs"] if c["w"] == 272 and c["d"] == 5][0]
        bf = [r for r in MEAS["bloom"]["best_k_by_ratio"] if r["bits_per_item"] == 10][0]
        dd = MEAS["ddsketch"]["rows"][0]
        xs = [-5.0, -1.2, 2.5]
        hdr = VGroup(*[lab(t, 24, GLD).move_to(np.array([xs[i], 2.3, 0])) for i, t in enumerate(["", "", ""])])
        cols = [("Count-Min", PUR), ("Bloom filter", PUR), ("DDSketch", PUR)]
        heads = VGroup(*[lab(t, 26, c).move_to(np.array([x, 2.3, 0])) for (t, c), x in zip(cols, [-2.6, 0.9, 4.4])])
        rl = ["question", "memory", "exact twin", "error measured", "promise"]
        cells = [
            ["how often was this key seen", "has this key been seen", "how large is a large value"],
            ["%s counters (272 by 5)" % format(cm["counters"], ","), "%s bits (10 per key)" % format(10 * MEAS["stream"]["distinct_users"], ","), "%d buckets (alpha 1%%)" % dd["buckets_used"]],
            ["dict of %s users" % format(MEAS["stream"]["distinct_users"], ","), "set of %s users" % format(MEAS["stream"]["distinct_users"], ","), "sorted list of 100,000"],
            ["over by %.0f, worst %d" % (cm["mean_overestimate"], cm["worst_overestimate"]), "%.2f%% wrong yes, 0 missed" % bf["measured_fp_pct"], "under %.1f%% relative" % dd["worst_rel_error_over_999_quantiles_pct"]],
            ["within %.0f, 99%% sure" % cm["bound_eps_N"], "formula %.2f%%, never misses" % bf["theory_fp_pct"], "within 1% of the true value"],
        ]
        g = VGroup()
        for i, rn in enumerate(rl):
            y = 1.5 - 0.85 * i
            g.add(lab(rn, 22, GREY_B).move_to(np.array([-6.0 + 0.0, y, 0])).align_to(np.array([-6.4, y, 0]), LEFT))
            for j in range(3):
                t = lab(cells[i][j], 20, WHITE).move_to(np.array([[-2.6, 0.9, 4.4][j], y, 0]))
                if t.width > 3.4:
                    t.scale_to_fit_width(3.4)
                g.add(t)
        rows_g = [VGroup(*g[i * 4:(i + 1) * 4]) for i in range(5)]
        self.nar("Here are the three sketches in one table, with every number measured on our simulated stream.", [FadeIn(title), FadeIn(heads)])
        self.nar("Each answers one kind of question.", FadeIn(rows_g[0]))
        self.nar("Each takes a fixed amount of memory, which does not grow with the stream.", FadeIn(rows_g[1]))
        self.nar("Each has an exact twin that we used as the answer key, and each twin grows with the data.", FadeIn(rows_g[2]))
        self.nar("The error we measured is different in kind for each sketch.", FadeIn(rows_g[3]))
        self.nar("Count-Min is wrong by a count, and always on the high side.", still())
        self.nar("The Bloom filter is wrong only by saying yes too often, and never by missing a key.", still())
        self.nar("The quantile sketch is wrong by a fraction of the value, in both directions.", still())
        self.nar("The last row is what each promised, and each held in our tests.", FadeIn(rows_g[4]))
        self.nar("The Count-Min promise is loose and holds with room to spare, while the other two were met almost exactly.", still())

    def sc31_pitfalls1(self):
        title = ttl("Pitfalls: attackers and overflow")
        adv = MEAS["countmin"]["adversary_known_hash"]
        a1, a2, a3 = adv
        tgt = card("user 1,000,007: never seen, true count 0", BLUEc, w=6.5, h=0.8, fs=22).shift(LEFT * 2.8 + UP * 2.0)
        res = VGroup(
            lab("attacker knows the hash and 1 row: %s tries found 20 colliding keys" % format(a1["tries_needed"], ","), 22, WHITE),
            lab("after 50 events each, the target's estimate is %s" % format(a1["target_estimate_after_attack"], ","), 22, REDc),
            lab("2 rows: %s tries found 20 keys, estimate also %s" % (format(a2["tries_needed"], ","), format(a2["target_estimate_after_attack"], ",")), 22, WHITE),
            lab("5 rows: about %s tries for each key" % format(a3["expected_tries_per_key"], ","), 22, GRNc),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).shift(DOWN * 0.1 + LEFT * 1.0)
        fix = lab("defence: a secret random seed, and several rows", 24, GRNc).shift(DOWN * 2.1)
        ov = VGroup(lab("counters can overflow in fixed width memory", 24, REDc), lab("a 32 bit counter ends at 4,294,967,295", 22, WHITE), lab("a cell hit 1,000 times a second is full in about 50 days", 22, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(DOWN * 3.0 + LEFT * 2.5)
        tag = lab("arithmetic", 20, GOLD_E).next_to(ov, RIGHT, buff=0.3)
        self.nar("Now the pitfalls, starting with one that matters when the data comes from outsiders.", [FadeIn(title)])
        self.nar("If an attacker knows our hash and our seeds, they can pick keys that collide with a target user.", FadeIn(tgt))
        self.nar("Against a table with one row, we found twenty such keys after a few thousand tries, and fed each of them fifty events.", FadeIn(res[0]))
        self.nar("The target user, who never appeared, then looked like a heavy user with a thousand events.", FadeIn(res[1]))
        self.nar("Even with two rows the attack worked, after about a million tries, which a computer does in seconds.", FadeIn(res[2]))
        self.nar("With five rows, each colliding key needs about one and a half trillion tries, so the attack becomes impractical.", FadeIn(res[3]))
        self.nar("That is why we use several rows, and why the seed must be a secret that only the engine knows.", FadeIn(fix))
        self.nar("The second pitfall is overflow.", FadeIn(ov[0]))
        self.nar("Python integers never overflow, but a real engine keeps counters in fixed width memory.", FadeIn(ov[1]))
        self.nar("A busy cell would fill a thirty two bit counter in about fifty days, and a sixteen bit counter far sooner.", [FadeIn(ov[2]), FadeIn(tag)])

    def sc32_pitfalls2(self):
        title = ttl("Pitfalls: deleting, sizing, and limits")
        dl = MEAS["bloom"]["delete_by_clearing"]
        sq, idx = bitrow(24)
        grp = VGroup(sq, idx).scale(0.8).shift(LEFT * 3.0 + UP * 1.4)
        for p in [2, 4, 5, 9, 10, 13, 17, 18, 20]:
            sq[p].set_fill(PUR, 0.55)
        dels = VGroup(*[SurroundingRectangle(sq[p], color=REDc, buff=0.0) for p in [2, 10, 20]])
        dtx = VGroup(lab("remove user 7: clear bits 2, 20 and 10", 22, REDc), lab("but bit 2 also belongs to users 163 and 212", 22, WHITE), lab("measured: %s items, clear one, %d others now missed" % (format(dl["items"], ","), dl["other_items_now_lost"]), 22, GRNc if False else REDc)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(RIGHT * 3.0 + UP * 1.4)
        cb = lab("fix: a counting Bloom filter keeps counters, not bits, and can subtract (textbook)", 22, GLD).shift(DOWN * 0.3)
        sz = lab("sizing: merging needs equal shapes and seeds, and a filter sized for its own slot saturates (measured: %.0f%% wrong)" % MEAS["window_ring"]["bloom_small"]["false_positive_pct"], 20, WHITE).shift(DOWN * 1.1)
        po = lab("quantile sketch: positive values only (zero or negative is refused in the tests)", 22, WHITE).shift(DOWN * 1.9)
        ab = lab("Count-Min: the error is absolute, so quiet keys are lost in it", 22, WHITE).shift(DOWN * 2.6)
        ex = lab("none of the three is exact, and a decision should never need exactness", 22, GLD).shift(DOWN * 3.3)
        self.nar("The next pitfall is that a plain Bloom filter cannot forget a key.", [FadeIn(title), FadeIn(grp)])
        self.nar("To remove user 7, it seems enough to clear its three bits.", Create(dels))
        self.nar("But bit 2 was also set by users 163 and 212, so clearing it breaks them too.", FadeIn(dtx[0:2]))
        self.nar("We measured it: after clearing one of a thousand keys, six others were no longer found, which breaks the no-miss promise.", FadeIn(dtx[2]))
        self.nar("The textbook fix is a counting filter, where each cell holds a counter that goes up on add and down on remove.", FadeIn(cb))
        self.nar("Sizing is the next trap, as the ring measurement showed, because every slot must be sized for the window.", FadeIn(sz))
        self.nar("The quantile sketch takes positive values only, and our code refuses zero and negative values.", FadeIn(po))
        self.nar("And Count-Min has an absolute error, so it is a tool for the heavy users, as we measured.", FadeIn(ab))
        self.nar("Last, none of the three is exact, so downstream decisions must be able to live with a known small error.", FadeIn(ex))

    def sc33_tests(self):
        title = ttl("The tests, written first")
        groups = [("hash", 3, "repeatable, seeds differ, even spread, half the bits flip"), ("Count-Min", 7, "never low, exact without collisions, bound holds, merge equal, merge refused"), ("Bloom", 6, "no misses, empty says no, rate matches formula, best k, merge, delete breaks"), ("DDSketch", 4, "within alpha, merge, few buckets, refuses zero"), ("ring of sketches", 4, "Count-Min, Bloom, DDSketch equal a scan; fixed 61 slots")]
        rows = VGroup()
        for g, n, d in groups:
            r = VGroup(lab("%s  (%d)" % (g, n), 24, GLD), lab(d, 20, WHITE)).arrange(RIGHT, buff=0.4)
            rows.add(r)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(DOWN * 0.1 + LEFT * 0.5)
        for r in rows:
            r[1].scale(1.0)
        tot = lab("24 tests, all passed", 30, GRNc).shift(DOWN * 2.9)
        tw = lab("every sketch is checked against an exact twin written separately", 24, GREY_B).shift(DOWN * 3.5)
        self.nar("Every sketch in this video was written after its tests.", [FadeIn(title)])
        self.nar("The hash has three tests: it is repeatable, different seeds differ, and the scatter is even and flips half the bits.", FadeIn(rows[0]))
        self.nar("Count-Min has seven, including never reading low, exactness when no collisions are possible, and the error bound.", FadeIn(rows[1]))
        self.nar("The Bloom filter has six, including no missed keys, the false positive rate against the formula, and the failed delete.", FadeIn(rows[2]))
        self.nar("The quantile sketch has four, and the main one checks the relative error at ninety nine quantiles for three values of alpha.", FadeIn(rows[3]))
        self.nar("The ring of sketches has four, and each compares a merged window sketch with a sketch built by scanning the event list.", FadeIn(rows[4]))
        self.nar("In total, twenty four tests, and all of them passed.", FadeIn(tot))
        self.nar("The exact twins share no code with the sketches, so a mistake would have to be made twice in the same way.", FadeIn(tw))

    def sc34_recap(self):
        title = ttl("In six lines")
        rows = ["A hash scatters keys, and collisions are certain, so every sketch is approximate.", "Count-Min counts keys in a fixed table, never reads low, and its error is an absolute amount.", "A Bloom filter says no with certainty and yes with a small, computable error.", "A DDSketch gives percentiles within a chosen relative error, using log spaced buckets.", "Sketches merge, so a ring of them answers questions about the last minute.", "Each is tested against an exact twin, and its error is measured."]
        t = VGroup(*[lab(r, 22, WHITE) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.1)
        self.nar("Let us put today into six lines.", FadeIn(title))
        self.nar("A hash scatters keys into cells, and collisions are certain, so every sketch is approximate.", FadeIn(t[0]))
        self.nar("Count-Min counts keys in a fixed table, never reads low, and its error is an absolute amount.", FadeIn(t[1]))
        self.nar("A Bloom filter says no with certainty, and yes with a small error that a formula predicts.", FadeIn(t[2]))
        self.nar("A DDSketch gives percentiles within a chosen relative error, by using log spaced buckets.", FadeIn(t[3]))
        self.nar("Sketches merge, so a ring of them answers questions about the last minute.", FadeIn(t[4]))
        self.nar("And each is tested against an exact twin, with its error measured on the stream.", FadeIn(t[5]))

    def sc35_bridge(self):
        title = ttl("What the learner will see")
        ring = VGroup(*[Rectangle(width=0.8, height=0.9, color=GRNc, stroke_width=3).set_fill(GRNc, 0.1) for _ in range(6)]).arrange(RIGHT, buff=0.1).shift(LEFT * 4.2 + UP * 1.0)
        ic = VGroup(*[icon("chip", PUR, 0.4).move_to(b) for b in ring])
        brain = node("Learner", "brain", GRNc, w=2.4, h=1.7, fs=22).shift(RIGHT * 3.4 + UP * 1.0)
        f = VGroup(card("how often has this user appeared", PUR, w=5.0, h=0.7, fs=22), card("is this device new", PUR, w=5.0, h=0.7, fs=22), card("is this amount unusually large", PUR, w=5.0, h=0.7, fs=22)).arrange(DOWN, buff=0.15).shift(DOWN * 1.9 + LEFT * 3.0)
        cm = lab("Count-Min", 20, PUR).next_to(f[0], RIGHT, buff=0.2)
        bl = lab("Bloom", 20, PUR).next_to(f[1], RIGHT, buff=0.2)
        dd = lab("DDSketch", 20, PUR).next_to(f[2], RIGHT, buff=0.2)
        aw = arrow_c(ring.get_right() + RIGHT * 0.2, brain.get_left(), GREY_B, 3, 0.2)
        nx = lab("a learner that updates after every event, and notices when the world changes", 24, GLD).shift(DOWN * 3.3)
        self.nar("These three sketches are not the end, they are the senses of the engine.", [FadeIn(title), FadeIn(ring), FadeIn(ic)])
        self.nar("Every event now arrives with three clues, taken from the merged sketches of the window.", [FadeIn(brain), Create(aw)])
        self.nar("How often has this user appeared lately, which is a Count-Min question.", [FadeIn(f[0]), FadeIn(cm)])
        self.nar("Is this device new, which is a Bloom filter question.", [FadeIn(f[1]), FadeIn(bl)])
        self.nar("Is this amount unusually large, which is a DDSketch question.", [FadeIn(f[2]), FadeIn(dd)])
        self.nar("These clues are called features, and they are small numbers that describe an event.", still())
        self.nar("Next we build a learner that takes such features and turns them into a risk score.", FadeIn(nx))
        self.nar("It learns from the stream one event at a time, with no stored dataset, and it must also cope with a world that changes.", still())

    def sc36_endcard(self):
        t = Text("Next: Learning on the stream", font_size=44, color=GLD).shift(UP * 0.4)
        sub = Text("Video 4 of 6", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
        self.play(FadeIn(t), run_time=1.5)
        self.play(FadeIn(sub), run_time=1.5)
        self.wait(7.0)
