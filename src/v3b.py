from v3a import *


class Wb:
    def sc07_cm_never_low(self):
        title = ttl("Why Count-Min never reads too low")
        cfg = MEAS["countmin"]["configs"]
        cell = Rectangle(width=6.0, height=0.9, color=PUR, stroke_width=3).shift(LEFT * 2.0 + UP * 1.5)
        mine = Rectangle(width=1.8, height=0.9, color=GLD, stroke_width=0).set_fill(GLD, 0.7).move_to(cell.get_left() + RIGHT * 0.9)
        others = Rectangle(width=2.6, height=0.9, color=REDc, stroke_width=0).set_fill(REDc, 0.6).next_to(mine, RIGHT, buff=0)
        ml = lab("my count", 22, GLD).next_to(cell, DOWN, buff=0.1).align_to(cell, LEFT)
        ol = lab("everyone else in the cell", 22, REDc).next_to(others, DOWN, buff=0.1)
        e1 = M(r"T_j[h_j(x)]", 38, col=WHITE)
        e2 = M(r"=\;c(x)", 38, col=GLD)
        e3 = M(r"+\;e_j(x)", 38, col=REDc)
        eq = VGroup(e1, e2, e3).arrange(RIGHT, buff=0.15).shift(DOWN * 0.6 + LEFT * 2.2)
        e4 = M(r"e_j(x)\geq 0", 36, col=REDc).shift(DOWN * 1.5 + LEFT * 2.2)
        e5 = M(r"\min_j T_j[h_j(x)]=c(x)+\min_j e_j(x)\;\geq\;c(x)", 36, col=GRNc).shift(DOWN * 2.4 + LEFT * 2.2)
        allmin = min(r["min_overestimate"] for r in cfg)
        tot = len(cfg) * 5 * MEAS["stream"]["distinct_users"]
        res = VGroup(lab("measured: %s estimates" % format(tot, ","), 22, WHITE), lab("smallest gap to the truth: %d" % allmin, 22, GRNc), lab("never below the truth", 22, GRNc)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(RIGHT * 3.4 + UP * 0.2)
        res.shift(RIGHT * 0.0)
        self.nar("We saw that every estimate was at or above the truth, so let us see why that must always be so.", [FadeIn(title)])
        self.nar("Look at the cell that one user x hashes to in one row.", FadeIn(cell))
        self.nar("It holds the count of x itself, in yellow.", [FadeIn(mine), FadeIn(ml)])
        self.nar("It also holds the counts of every other user who shares the cell, in red.", [FadeIn(others), FadeIn(ol)])
        self.nar("So the cell value equals c of x, the true count, plus an extra part e.", [FadeIn(e1), FadeIn(e2), FadeIn(e3)])
        self.nar("The extra part is a sum of counts, and counts are never negative, so e is zero or more.", FadeIn(e4))
        self.nar("Every row gives the true count plus its own extra part, so the smallest row is still the true count plus something that is zero or more.", FadeIn(e5))
        self.nar("That is the whole proof, and it needs only one fact: the sketch adds and never subtracts.", still())
        self.nar("We also tested it, on a stream of thirty thousand events and on every user.", FadeIn(res[0]))
        self.nar("The measured runs agree.", FadeIn(res[1]))
        self.nar("Not one of the estimates was below the truth.", FadeIn(res[2]))

    def sc08_cm_bound1(self):
        title = ttl("How big is the extra part? One row")
        tag = lab("textbook result, derived here", 22, GOLD_E).to_corner(DR, buff=0.5)
        a1 = M(r"E[e_j]", 38, col=REDc)
        a2 = M(r"=\sum_{y\neq x} c(y)\cdot\frac{1}{w}", 38, col=WHITE)
        a3 = M(r"\leq \frac{N}{w}", 38, col=GLD)
        eq = VGroup(a1, a2).arrange(RIGHT, buff=0.15).shift(UP * 1.4)
        a3.next_to(eq, DOWN, buff=0.5)
        n1 = lab("each other user lands in my cell with chance 1 over w", 22, GREY_B).next_to(a2, DOWN, buff=0.15).shift(RIGHT * 0.0)
        n2 = lab("their counts add up to at most N, all events", 22, GREY_B).next_to(a3, RIGHT, buff=0.3)
        m1 = M(r"P(e_j>a)\leq \frac{E[e_j]}{a}", 38, col=PUR).shift(DOWN * 1.4)
        m2 = M(r"a=\varepsilon N,\quad w=\left\lceil e/\varepsilon\right\rceil\;\Rightarrow\;\frac{N}{w}\leq\frac{\varepsilon N}{e}", 34, col=WHITE).shift(DOWN * 2.3)
        m3 = M(r"P(e_j>\varepsilon N)\leq \frac{1}{e}", 38, col=GLD).shift(DOWN * 3.1)
        self.nar("Next question: how big can the extra part e be, in one row?", [FadeIn(title), FadeIn(tag)])
        self.nar("Start with its average, written E of e.", FadeIn(a1))
        self.nar("Each other user y lands in my cell with chance one over w, and brings its count c of y when it does.", [FadeIn(a2), FadeIn(n1)])
        self.nar("The counts of all other users add up to at most N, the total number of events in the sketch.", [FadeIn(a3), FadeIn(n2)])
        self.nar("So on average the extra part is at most N over w, the stream length divided by the width.", Indicate(a3, color=GLD))
        self.nar("An average does not bound a single outcome, but a simple rule of Markov does: the chance of exceeding a is at most the average divided by a.", FadeIn(m1))
        self.nar("Now choose the threshold a to be epsilon times N, and choose the width w as e over epsilon, rounded up.", FadeIn(m2))
        self.nar("Then the average N over w is at most epsilon N over e, so the chance of exceeding epsilon N is at most one over e.", FadeIn(m3))
        self.nar("One over e is about thirty seven percent, which is not a comfortable guarantee on its own.", still())
        self.nar("That is why a sketch has several rows, and the next scene shows how they help.", still())

    def sc09_cm_bound2(self):
        title = ttl("Many rows make the bound strong")
        tag = lab("textbook result, derived here", 22, GOLD_E).to_corner(DR, buff=0.5)
        rows = VGroup(*[VGroup(Rectangle(width=5.4, height=0.5, color=PUR, stroke_width=2), lab("row %d: too high, chance at most 1/e" % (j + 1), 20, WHITE)) for j in range(5)])
        for r in rows:
            r[1].move_to(r[0])
        rows.arrange(DOWN, buff=0.12).shift(LEFT * 3.2 + UP * 0.3)
        bad = [Rectangle(width=5.4, height=0.5, color=REDc, stroke_width=3).set_fill(REDc, 0.3).move_to(r[0]) for r in rows]
        c1 = M(r"P(\hat c>c+\varepsilon N)\leq\left(\frac{1}{e}\right)^{d}=e^{-d}", 36, col=GLD).shift(RIGHT * 3.0 + UP * 1.6)
        c2 = M(r"e^{-d}\leq\delta\;\Rightarrow\;d=\left\lceil\ln\frac{1}{\delta}\right\rceil", 34, col=WHITE).shift(RIGHT * 3.0 + UP * 0.5)
        sz = MEAS["countmin"]["textbook_size_eps0.01_delta0.01"]
        sz2 = MEAS["countmin"]["textbook_size_eps0.001_delta0.01"]
        ex1 = lab("epsilon 0.01, delta 0.01: w = %d, d = %d" % (sz[0], sz[1]), 24, GRNc).shift(RIGHT * 3.0 + DOWN * 0.6)
        ex2 = lab("epsilon 0.001, delta 0.01: w = %s, d = %d" % (format(sz2[0], ","), sz2[1]), 24, GRNc).shift(RIGHT * 3.0 + DOWN * 1.3)
        ex3 = lab("%d times %d = %s counters, for any stream length" % (sz[0], sz[1], format(sz[0] * sz[1], ",")), 24, WHITE).shift(RIGHT * 3.0 + DOWN * 2.1)
        co = lab("the estimate is the smallest row, so it is too high only if every row is", 22, GREY_B).shift(DOWN * 3.0 + LEFT * 2.0)
        self.nar("One row is wrong by more than epsilon N with chance at most one over e.", [FadeIn(title), FadeIn(rows), FadeIn(tag)])
        self.nar("The estimate is the smallest of d rows, so it is badly wrong only when every single row is wrong at once.", FadeIn(co))
        self.nar("The rows use different seeds, so they are independent, and the chances multiply.", LaggedStart(*[FadeIn(b) for b in bad], lag_ratio=0.15))
        self.nar("That gives one over e to the power d, which is e to the minus d.", FadeIn(c1))
        self.nar("We want that to be below a small number delta, so we take d as the natural logarithm of one over delta, rounded up.", FadeIn(c2))
        self.nar("The full promise is this: with chance at least one minus delta, the estimate exceeds the truth by at most epsilon times N.", Indicate(c1, color=GLD))
        self.nar("For an error of one percent of N, and a failure chance of one percent, we need 272 columns and 5 rows.", FadeIn(ex1))
        self.nar("To make the error ten times smaller, we need ten times more columns, but the rows stay the same.", FadeIn(ex2))
        self.nar("Notice what does not appear: the number of users, and the length of the stream, except through N.", FadeIn(ex3))

    def sc10_cm_measured(self):
        title = ttl("Measured: the bound against reality")
        r = [c for c in MEAS["countmin"]["configs"] if c["w"] == 272 and c["d"] == 5][0]
        r1 = [c for c in MEAS["countmin"]["configs"] if c["w"] == 272 and c["d"] == 1][0]
        vals = [r["mean_overestimate"], r["worst_overestimate"], r["bound_eps_N"]]
        base = np.array([-5.0, -2.4, 0.0])
        bs = bars(vals, col=PUR, width=1.3, gap=0.8, maxh=3.3, base=base)
        bs[2].set_fill(GLD, 0.85)
        bs[1].set_fill(REDc, 0.85)
        nm = ["mean", "worst", "the bound"]
        bl = VGroup(*[lab(t, 22, GREY_B).next_to(bs[i], DOWN, buff=0.12) for i, t in enumerate(nm)])
        vl = VGroup(*[lab("%s" % format(v, ",.0f"), 22, WHITE).next_to(bs[i], UP, buff=0.08) for i, v in enumerate(vals)])
        hd = lab("overestimate, in events, table 272 by 5", 22, GREY_B).move_to(np.array([-2.7, 2.7, 0]))
        info = VGroup(
            lab("5,000 users, 5 seeds, %s events" % format(MEAS["stream"]["events"], ","), 22, WHITE),
            lab("estimates above the bound: %d percent" % (100 * r["violation_rate"]), 22, GRNc),
            lab("textbook promise: at most %.1f percent" % (100 * r["delta_theory"]), 22, GOLD_E),
            lab("one row only: above it %.2f percent" % (100 * r1["violation_rate"]), 22, WHITE),
            lab("textbook, one row: at most %.0f percent" % (100 * r1["delta_theory"]), 22, GOLD_E),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).shift(RIGHT * 3.0 + UP * 0.3)
        wr = lab("the bound is safe, but loose", 26, GLD).shift(DOWN * 3.0 + RIGHT * 3.0)
        self.nar("We built the sketch with the textbook sizes, two hundred seventy two columns and five rows, and ran our hundred thousand events through it.", [FadeIn(title), FadeIn(hd)])
        self.nar("Then we compared every user's estimate with the exact count from the exact twin.", FadeIn(info[0]))
        self.nar("The average overestimate was 238 events, and the worst one was 537.", [FadeIn(bs[0]), FadeIn(bl[0]), FadeIn(vl[0]), FadeIn(bs[1]), FadeIn(bl[1]), FadeIn(vl[1])])
        self.nar("The guarantee allowed an overestimate of epsilon N, which is about one thousand events.", [FadeIn(bs[2]), FadeIn(bl[2]), FadeIn(vl[2])])
        self.nar("So no estimate broke the bound, and the textbook said fewer than one in a hundred could.", FadeIn(info[1]))
        self.nar("The textbook promise for failures is shown in gold.", FadeIn(info[2]))
        self.nar("We also tried a single row of the same width, where the textbook allows more than a third of estimates to break the bound.", FadeIn(info[3]))
        self.nar("Only about half a percent actually did, because the Markov step in the proof is generous.", FadeIn(info[4]))
        self.nar("So the guarantee holds with a lot of room, and the real error is much smaller than the promise.", FadeIn(wr))

    def sc11_cm_choose(self):
        title = ttl("Choosing the width and the rows")
        cf = MEAS["countmin"]["configs"]
        wsel = [c for c in cf if c["d"] == 5]
        dsel = [c for c in cf if c["w"] == 272]
        b1 = bars([c["mean_overestimate"] for c in wsel], col=PUR, width=0.8, gap=0.45, maxh=2.6, base=np.array([-5.8, -1.6, 0.0]))
        l1 = VGroup(*[lab("w %s" % format(c["w"], ","), 20, GREY_B).next_to(b1[i], DOWN, buff=0.1) for i, c in enumerate(wsel)])
        v1 = VGroup(*[lab("%.0f" % c["mean_overestimate"], 20, WHITE).next_to(b1[i], UP, buff=0.06) for i, c in enumerate(wsel)])
        h1 = lab("5 rows: mean overestimate by width", 22, GREY_B).move_to(np.array([-3.9, 2.0, 0]))
        b2 = bars([c["mean_overestimate"] for c in dsel], col=BLUEc, width=0.8, gap=0.45, maxh=2.6, base=np.array([1.2, -1.6, 0.0]))
        l2 = VGroup(*[lab("d %d" % c["d"], 20, GREY_B).next_to(b2[i], DOWN, buff=0.1) for i, c in enumerate(dsel)])
        v2 = VGroup(*[lab("%.0f" % c["mean_overestimate"], 20, WHITE).next_to(b2[i], UP, buff=0.06) for i, c in enumerate(dsel)])
        h2 = lab("272 columns: mean overestimate by rows", 22, GREY_B).move_to(np.array([3.6, 2.0, 0]))
        cn = lab("counters: 1,360   2,500   5,000   13,595", 20, GREY_B).shift(LEFT * 3.5 + DOWN * 2.6)
        tp = [c for c in cf if c["w"] == 272 and c["d"] == 5][0]
        st = MEAS["stream"]
        w1 = lab("typical user: %d events. busiest user: %s." % (st["median_user_count"], format(st["top_user_count"], ",")), 22, GLD).shift(DOWN * 3.1 + RIGHT * 2.5)
        self.nar("The two knobs do different jobs, so we measured each one separately.", FadeIn(title))
        self.nar("First the width, with five rows fixed.", [FadeIn(h1), FadeIn(b1), FadeIn(l1)])
        self.nar("Mean overestimate falls from 238 at two hundred seventy two columns to about 6 at two thousand seven hundred nineteen.", [FadeIn(v1), FadeIn(cn)])
        self.nar("Ten times the width cut the error by thirty eight times, which is faster than the formula's ten, because the formula is generous.", still())
        self.nar("Now the rows, with two hundred seventy two columns fixed.", [FadeIn(h2), FadeIn(b2), FadeIn(l2)])
        self.nar("One row gives 366, two rows 296, five rows 238, and eight rows 216.", FadeIn(v2))
        self.nar("Extra rows help, but less and less, because they only trim the unlucky collisions.", still())
        self.nar("Now a warning that comes from our own measurement.", FadeIn(w1))
        self.nar("At the textbook size the average overestimate is 238 events, but a typical user only appears fifteen times.", Indicate(v1[0], color=REDc))
        self.nar("For rare users the count is drowned by the error, which the measurement confirms: rare users were off by 240 on average.", still())
        self.nar("Count-Min is the right tool for finding the heavy users, not for counting the quiet ones.", still())

    def sc12_cm_heavy(self):
        title = ttl("Finding the heaviest users")
        cm = MEAS["countmin"]
        tc = cm["true_top10_counts"]
        bs = bars(tc, col=BLUEc, width=0.45, gap=0.2, maxh=2.4, base=np.array([-6.0, -0.5, 0.0]))
        hd = lab("true top ten users, events each", 22, GREY_B).move_to(np.array([-3.5, 2.5, 0]))
        cand = VGroup(*[Text("", font_size=20) for _ in range(1)])
        hh = cm["heavy_hitters"]
        rows = VGroup(*[VGroup(lab("%d by %d: found %d of 10" % (r["w"], r["d"], r["top10_found"]), 24, WHITE if r["top10_found"] < 10 else GRNc), lab("count error %.0f" % r["mean_count_error_top10"], 22, GREY_B)).arrange(RIGHT, buff=0.5) for r in hh]).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(RIGHT * 3.0 + UP * 0.8)
        big = cm["large_key_space"]
        kl = VGroup(lab("ids up to a million, 100,000 events:", 22, GREY_B), lab("%s users, 1,360 counters" % format(big["distinct_users_seen"], ","), 22, WHITE), lab("true count %.2f, overestimate %.0f" % (big["mean_true_count"], big["mean_overestimate"]), 22, REDc)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).shift(DOWN * 2.5 + RIGHT * 3.0)
        lst = VGroup(*[card("user ?", PUR, w=1.2, h=0.5, fs=20) for _ in range(5)]).arrange(RIGHT, buff=0.1).shift(LEFT * 3.6 + DOWN * 1.9)
        ll = lab("candidate list: the ten largest estimates so far", 20, PUR).next_to(lst, UP, buff=0.12)
        self.nar("The sketch cannot list its keys, because it never stored them, so finding the heaviest users needs one extra trick.", [FadeIn(title)])
        self.nar("Keep a short list of candidates, ten of them, next to the sketch.", [FadeIn(lst), FadeIn(ll)])
        self.nar("For each event, update the sketch, read the new estimate for that user, and keep the user if the estimate beats the smallest on the list.", still())
        self.nar("Our exact twin counted everyone, and its top ten users look like this, from fifteen hundred down to two hundred twenty one.", [FadeIn(hd), FadeIn(bs)])
        self.nar("With a table of fifty by three, the list found 1 of the real top ten, and counts were off by 1685.", FadeIn(rows[0]))
        self.nar("With the textbook size, two hundred seventy two by five, it found all ten, though only three sat in exactly the right rank.", FadeIn(rows[1]))
        self.nar("With a thousand by five it found nine, because the tenth user has 221 events and the eleventh has 215, and the count error dropped to 34.", FadeIn(rows[2]))
        self.nar("Now the case we promised, where the list of users is huge.", FadeIn(kl[0]))
        self.nar("Ids up to a million gave us over ninety thousand users in only a hundred thousand events.", FadeIn(kl[1]))
        self.nar("The sketch needs the same thirteen hundred sixty counters, and the exact dictionary needs ninety thousand entries.", still())
        self.nar("But the average user appears once, so the overestimate of three hundred forty two says nothing about a single quiet user.", FadeIn(kl[2]))
        self.nar("That is the honest summary: the sketch saves memory by giving up the rare keys.", still())
