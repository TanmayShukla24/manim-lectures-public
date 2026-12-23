import json
import math
from common import *
from kit.layout import LayoutMixin
from components.primitives import *

MEAS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine_code", "measured_v3.json")))
EX = MEAS["examples"]


def ttl(s, col=GLD, fs=36):
    return Text(s, font_size=fs, color=col).to_edge(UP, buff=0.5)


def tbl(rows, cols, cw, ch, vals, col=PUR, fs=22):
    cells = VGroup()
    txts = VGroup()
    for r in range(rows):
        for c in range(cols):
            rect = Rectangle(width=cw, height=ch, color=col, stroke_width=2).move_to(RIGHT * c * cw + DOWN * r * ch)
            cells.add(rect)
            txts.add(Text(str(vals[r][c]), font_size=fs, color=WHITE).move_to(rect))
    whole = VGroup(cells, txts)
    whole.move_to(ORIGIN)
    return cells, txts, whole


def newtxt(old, v, fs=22, col=WHITE):
    return Text(str(v), font_size=fs, color=col).move_to(old)


def lab(s, fs=24, col=WHITE):
    return Text(s, font_size=fs, color=col)


class Wa:
    def sc00_title(self):
        t = Text("Thinking while the events arrive", font_size=44, color=GLD).shift(UP * 0.5)
        sub = Text("Video 3: Sketches", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
        g = VGroup(*[Square(0.5, color=PUR, stroke_width=3).set_fill(PUR, 0.15 + 0.1 * (i % 3)) for i in range(8)]).arrange(RIGHT, buff=0.1).shift(DOWN * 1.4)
        self.play(FadeIn(t), run_time=1.5)
        self.play(FadeIn(sub), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.2), run_time=1.5)
        self.wait(1.5)

    def sc01_recap(self):
        title = ttl("Where we are")
        bk = VGroup(*[Rectangle(width=1.5, height=1.0, color=GRNc, stroke_width=3).set_fill(GRNc, 0.1) for _ in range(6)]).arrange(RIGHT, buff=0.12).shift(UP * 1.2)
        sums = VGroup(*[Text("sum", font_size=24, color=GRNc).move_to(b) for b in bk])
        sk = VGroup(*[Text("sketch", font_size=24, color=PUR).move_to(b) for b in bk])
        qs = VGroup(*[card(t, PUR, w=3.9, h=0.9, fs=22) for t in ["how often did this user appear?", "have we seen this device?", "is this amount unusually large?"]]).arrange(RIGHT, buff=0.2).shift(DOWN * 0.7)
        st = MEAS["stream"]
        facts = lab("our test stream: %s events, %s users, busiest user %s events, typical user %s" % (format(st["events"], ","), format(st["distinct_users"], ","), format(st["top_user_count"], ","), st["median_user_count"]), 22, GREY_B).shift(DOWN * 2.2)
        rule = lab("rule of the series: every part has an exact twin and a test", 24, GLD).shift(DOWN * 3.0)
        self.nar("In the last video we built a ring of buckets, and each bucket held one number, a sum.", [FadeIn(title), FadeIn(bk), FadeIn(sums)])
        self.nar("Today we change what lives inside each bucket.", [Transform(sums[i], sk[i]) for i in range(6)])
        self.nar("A sum cannot tell us how often one user appeared, or whether a device is new.", FadeIn(qs[0]))
        self.nar("It also cannot tell us whether an amount is unusually large.", FadeIn(qs[1]))
        self.nar("Each of those questions can be answered exactly, but only by remembering every user, every device and every amount.", FadeIn(qs[2]))
        self.nar("A sketch answers them from a small fixed amount of memory, and pays with a small, known error.", still())
        self.nar("Each one gets an exact twin, written separately, and tests that were written before the code.", FadeIn(rule))
        self.nar("We run them on the simulated stream from video one, so every number you see is measured.", FadeIn(facts))
        self.nar("The busiest user appears almost fifteen hundred times, and a typical user only fifteen times, so users are very uneven.", still())

    def sc02_hash(self):
        title = ttl("A hash: a key becomes a cell")
        key = card("user 113", BLUEc, w=2.2, h=0.9, fs=24).shift(LEFT * 5.0 + UP * 1.2)
        gear = node("mix", "gear", GLD, w=1.8, h=1.5, fs=22).shift(LEFT * 2.2 + UP * 1.2)
        big = card("64 bit number", PUR, w=2.8, h=0.9, fs=22).shift(RIGHT * 0.9 + UP * 1.2)
        md = card("remainder by 8", GRNc, w=2.6, h=0.9, fs=22).shift(RIGHT * 4.6 + UP * 1.2)
        l1 = arrow_c(key.get_right(), gear.get_left(), GREY_B, 3, 0.2)
        l2 = arrow_c(gear.get_right(), big.get_left(), GREY_B, 3, 0.2)
        l3 = arrow_c(big.get_right(), md.get_left(), GREY_B, 3, 0.2)
        cl = EX["countmin"]["cells"]["113"]
        row = VGroup(*[Square(0.6, color=PUR, stroke_width=2) for _ in range(8)]).arrange(RIGHT, buff=0).shift(DOWN * 0.5 + RIGHT * 4.0)
        idx = VGroup(*[Text(str(i), font_size=20, color=GREY_B).next_to(row[i], DOWN, buff=0.08) for i in range(8)])
        hit = row[cl[0]].copy().set_fill(GLD, 0.6).set_color(GLD)
        seedt = lab("seed 1000", 24, GLD).next_to(gear, DOWN, buff=0.2)
        rws = VGroup(*[lab("seed %d: cell %d" % (1000 + j, cl[j]), 24, PUR) for j in range(3)]).arrange(DOWN, aligned_edge=LEFT, buff=0.18).shift(DOWN * 2.3 + LEFT * 4.2)
        h = MEAS["hash"]
        t1 = lab("same key, same seed: always the same cell (tested)", 22, GRNc).shift(DOWN * 1.2 + LEFT * 3.0)
        t2 = lab("fair scatter test, 64 cells: score %.1f, a fair value is about %d" % (h["chi_square_64_cells"], h["chi_square_expected_about"]), 22, WHITE).shift(DOWN * 2.1 + RIGHT * 1.5)
        t3 = lab("flip one input bit: %.1f of 64 output bits change" % h["avalanche_mean_bits_flipped_of_64"], 22, WHITE).shift(DOWN * 2.8 + RIGHT * 1.5)
        self.nar("We start with the tool all three sketches share, the hash function.", [FadeIn(title), FadeIn(key)])
        self.nar("A hash is a rule that turns any key into a number, and the same key always gives the same number.", [FadeIn(gear), Create(l1)])
        self.nar("Inside, it scrambles the bits of the key with a few multiplications and shifts, so that neighbouring keys land far apart.", [FadeIn(big), Create(l2)])
        self.nar("So we take the remainder after dividing by the table width, here eight.", [FadeIn(md), Create(l3)])
        self.nar("That remainder is the cell, and for user 113 with this seed it is cell 5.", [FadeIn(row), FadeIn(idx), FadeIn(hit)])
        self.nar("We wrote this hash ourselves, because Python's own hash of a whole number is just the number, which scatters nothing.", still())
        self.nar("Our hash also takes a seed, a second number that picks which version of the scatter we get.", FadeIn(seedt))
        self.nar("Three different seeds give three unrelated cells for the same user, and that is how one sketch gets several independent rows.", FadeIn(rws))
        self.nar("We tested that the same key and seed always give the same cell, so every run of the video is repeatable.", FadeIn(t1))
        self.nar("We also measured the scatter on a hundred thousand keys, using a score that is near the number of cells minus one when the scatter is fair.", FadeIn(t2))
        self.nar("And flipping one bit of the key changes about half the output bits, which is the sign of a good mixer.", FadeIn(t3))

    def sc03_collisions(self):
        title = ttl("Collisions are the price")
        cells = VGroup(*[Square(0.8, color=PUR, stroke_width=2) for _ in range(8)]).arrange(RIGHT, buff=0.1).shift(UP * 0.4 + LEFT * 3.0)
        ds = [(0, BLUEc), (3, GRNc), (3, REDc), (6, GLD), (6, BLUEc), (6, GRNc)]
        dots = VGroup(*[Dot(radius=0.14, color=c).move_to(cells[i].get_center() + UP * 1.6 + LEFT * 0.0 + RIGHT * 0.04 * k) for k, (i, c) in enumerate(ds)])
        land = []
        stack = {}
        for k, (i, c) in enumerate(ds):
            j = stack.get(i, 0)
            stack[i] = j + 1
            land.append(dots[k].animate.move_to(cells[i].get_center() + UP * (0.15 - 0.22 * j) + RIGHT * (0.0)))
        ill = lab("illustration: 6 users, 8 cells", 22, GOLD_E).shift(DOWN * 0.8 + LEFT * 3.0)
        add = lab("a shared cell holds the sum of its users", 24, WHITE).shift(DOWN * 1.6 + LEFT * 3.0)
        high = lab("so reading it gives too much, never too little", 24, REDc).shift(DOWN * 2.3 + LEFT * 3.0)
        rows = MEAS["hash"]["collisions"][2:]
        base = np.array([1.9, -1.2, 0.0])
        bs = bars([r["users_sharing_a_cell_pct"] for r in rows], col=PUR, width=0.9, gap=0.8, maxh=3.0, base=base)
        bl = VGroup(*[lab("%s cells" % format(r["cells"], ","), 20, GREY_B).next_to(bs[i], DOWN, buff=0.12) for i, r in enumerate(rows)])
        vl = VGroup(*[lab("%.1f%%" % r["users_sharing_a_cell_pct"], 22, WHITE).next_to(bs[i], UP, buff=0.08) for i, r in enumerate(rows)])
        hd = lab("measured: users who share a cell, 5,000 users", 22, GREY_B).move_to(np.array([3.4, 2.7, 0]))
        th = lab("theory predicts %.1f, %.1f and %.1f" % (rows[0]["theory_pct"], rows[1]["theory_pct"], rows[2]["theory_pct"]), 22, GLD).move_to(np.array([3.4, -2.9, 0]))
        e1 = M(r"1-\left(1-\frac{1}{w}\right)^{n-1}", 34, col=GLD).shift(LEFT * 3.0 + DOWN * 3.0)
        self.nar("Two different keys can land in the same cell, and we call that a collision.", [FadeIn(title), FadeIn(cells), FadeIn(dots)])
        self.nar("Here six users fall into eight cells, and two cells end up shared.", LaggedStart(*land, lag_ratio=0.15))
        self.nar("This picture is an illustration, to show the idea with small numbers.", FadeIn(ill))
        self.nar("A shared cell holds the counts of all its users added together.", FadeIn(add))
        self.nar("So reading that cell gives a number that is too high for each of them, and never too low.", FadeIn(high))
        self.nar("How common are collisions on our real users?", FadeIn(hd))
        self.nar("We hashed all five thousand into tables of three widths.", still())
        self.nar("With a thousand cells, ninety nine point four percent of users shared a cell with someone.", [FadeIn(bs[0]), FadeIn(bl[0]), FadeIn(vl[0])])
        self.nar("With five thousand cells, one cell per user on average, sixty two percent still shared.", [FadeIn(bs[1]), FadeIn(bl[1]), FadeIn(vl[1])])
        self.nar("Only with twenty thousand cells did the share fall to twenty two percent.", [FadeIn(bs[2]), FadeIn(bl[2]), FadeIn(vl[2])])
        self.nar("The reason is simple: a given user is alone only if every one of the other n minus one users misses its cell.", FadeIn(e1))
        self.nar("Each other user misses with chance one minus one over w, so the formula predicts the three bars.", FadeIn(th))
        self.nar("Collisions are the rule, and the rest of the video is about keeping their cost small and known.", still())

    def sc04_cm_idea(self):
        title = ttl("Count-Min: how often did this key appear?")
        st = MEAS["stream"]
        big = MEAS["countmin"]["large_key_space"]
        exl = VGroup(*[lab("user %d: %d" % (u, c), 22, BLUEc) for u, c in [(113, 1), (7, 2), (4490, 1), (163, 1), (212, 1)]]).arrange(DOWN, aligned_edge=LEFT, buff=0.1).shift(LEFT * 4.8 + UP * 0.6)
        dots = lab("...", 24, GREY_B).next_to(exl, DOWN, buff=0.1)
        exh = lab("exact: a dictionary, one counter per user", 22, REDc).shift(LEFT * 3.4 + UP * 2.3)
        g1 = lab("%s users: %s entries" % (format(st["distinct_users"], ","), format(st["distinct_users"], ",")), 22, GREY_B).shift(LEFT * 3.5 + DOWN * 1.3)
        g2 = lab("ids up to a million: %s entries" % format(big["distinct_users_seen"], ","), 22, REDc).shift(LEFT * 3.2 + DOWN * 2.0)
        cl, tx, gr = tbl(3, 8, 0.62, 0.5, [[0] * 8 for _ in range(3)])
        gr.shift(RIGHT * 3.7 + UP * 0.6)
        wl = lab("w columns", 22, PUR).next_to(gr, UP, buff=0.15)
        dl = lab("d rows", 22, PUR).next_to(gr, DOWN, buff=0.15)
        sh = lab("sketch: a fixed table of counters", 22, PUR).shift(RIGHT * 3.4 + UP * 2.3)
        hs = VGroup(*[lab("hash %d" % (j + 1), 20, GREY_B).next_to(cl[j * 8], LEFT, buff=0.1) for j in range(3)])
        nokeys = lab("no keys are stored, only counters", 22, GRNc).shift(RIGHT * 3.4 + DOWN * 1.5)
        demo = lab("a tiny table, 3 rows by 8 columns, to see how it works", 24, GLD).shift(DOWN * 3.1)
        self.nar("The first sketch is called Count-Min, and it answers one question: how often did this key appear?", FadeIn(title))
        self.nar("The exact way is a dictionary with one counter for each user.", [FadeIn(exh), FadeIn(exl), FadeIn(dots)])
        self.nar("For our five thousand users that is five thousand entries, which is easy.", FadeIn(g1))
        self.nar("But if user ids can be any number up to a million, even our hundred thousand events touched over ninety thousand different users.", FadeIn(g2))
        self.nar("Count-Min instead keeps a table of counters, with d rows and w columns, and the table never changes size.", [FadeIn(sh), FadeIn(gr), FadeIn(wl), FadeIn(dl)])
        self.nar("Each row has its own hash function with its own seed.", FadeIn(hs))
        self.nar("A key is never stored, only its footprint in the counters.", FadeIn(nokeys))
        self.nar("We will use a tiny table to see how it works, and then measure the real sizes.", FadeIn(demo))

    def sc05_cm_update(self):
        title = ttl("Adding an event")
        e = EX["countmin"]
        us = e["events_users"]
        vals = [[0] * 8 for _ in range(3)]
        cl, tx, gr = tbl(3, 8, 0.8, 0.6, vals)
        gr.shift(RIGHT * 1.6 + DOWN * 0.3)
        hs5 = VGroup(*[lab("row %d" % (j + 1), 20, GREY_B).next_to(cl[j * 8], LEFT, buff=0.15) for j in range(3)])
        strip = VGroup(*[Text(str(u), font_size=22, color=BLUEc) for u in us]).arrange(RIGHT, buff=0.35).to_edge(LEFT, buff=0.4).shift(UP * 2.3)
        slab = lab("events, in arrival order", 20, GREY_B).next_to(strip, UP, buff=0.1)
        cur = [[0] * 8 for _ in range(3)]
        ids = {}
        ptr = {"n": 0}

        def step(ev_i):
            u = us[ev_i]
            cs = e["cells"][str(u)]
            src = strip[ev_i].get_center()
            ps = [Dot(src, radius=0.1, color=GLD) for _ in range(3)]
            mv = []
            for j in range(3):
                mv.append(ps[j].animate.move_to(cl[j * 8 + cs[j]].get_center()))
            return ps, mv, cs

        mark = SurroundingRectangle(strip[0], color=GLD, buff=0.08)
        self.nar("To add an event, we hash its key once for every row and add one to the cell each row points at.", [FadeIn(title), FadeIn(gr), FadeIn(strip), FadeIn(slab), FadeIn(hs5)])
        def bump(ev_i):
            u = us[ev_i]
            cs = e["cells"][str(u)]
            out = []
            for j in range(3):
                cur[j][cs[j]] += 1
                out.append(Transform(tx[j * 8 + cs[j]], newtxt(tx[j * 8 + cs[j]], cur[j][cs[j]])))
            return out

        ps, mv, cs = step(0)
        self.nar("The first event is user 113, and its three rows point at cells 5, 1 and 1.", [Create(mark), FadeIn(VGroup(*ps))])
        self.nar("Three small packets carry the event to those three cells, one in each row.", mv)
        self.nar("Each of the three cells goes up by one, and the packets are used up.", bump(0) + [FadeOut(VGroup(*ps))])
        ps, mv, cs = step(1)
        self.nar("The second event is user 7, whose cells are 2, 4 and 2.", [mark.animate.move_to(strip[1]), FadeIn(VGroup(*ps))])
        self.nar("Its packets travel the same way, one to each row.", mv)
        self.nar("Different keys touch different cells, so the counts stay apart for now.", bump(1) + [FadeOut(VGroup(*ps))])
        self.nar("The third event is user 4490 and the fourth is user 163, and each adds one to its own three cells.", [mark.animate.move_to(strip[3])] + bump(2) + bump(3))
        self.nar("Every event costs the same, d hashes and d additions, whatever the number of users.", still())
        final = EX["countmin"]["table"]
        ups = []
        for j in range(3):
            for c in range(8):
                ups.append(Transform(tx[j * 8 + c], newtxt(tx[j * 8 + c], final[j][c])))
        shared = SurroundingRectangle(cl[2], color=REDc, buff=0.0)
        sp = MEAS["speed_this_machine_us_per_event"]
        t1 = lab("cell 2 of row one holds 4: users 7, 7, 163 and 212", 22, REDc).shift(DOWN * 2.6)
        t2 = lab("in the real code: %.1f microseconds per event, 272 by 5 table, this machine" % sp["countmin_272x5"], 22, GREY_B).shift(DOWN * 3.2)
        self.nar("After all ten events, the table looks like this.", [FadeOut(mark), *ups])
        self.nar("User seven came twice, and its three cells show it.", [Indicate(tx[2], color=GLD), Indicate(tx[8 + 4], color=GLD), Indicate(tx[16 + 2], color=GLD)])
        self.nar("Look at cell two of the first row, which holds four.", Create(shared))
        self.nar("It is the sum of user seven twice, plus users one sixty three and two twelve, who also hash there.", FadeIn(t1))
        self.nar("In our real code, one event on a table of two hundred seventy two by five takes about eleven microseconds on this machine.", FadeIn(t2))

    def sc06_cm_query(self):
        title = ttl("Reading a count: the smallest cell wins")
        e = EX["countmin"]
        t = e["table"]
        cl, tx, gr = tbl(3, 8, 0.8, 0.6, t)
        gr.shift(LEFT * 3.0 + UP * 0.3)

        def pick(u, col):
            cs = e["cells"][str(u)]
            return VGroup(*[SurroundingRectangle(cl[j * 8 + cs[j]], color=col, buff=0.0) for j in range(3)]), [t[j][cs[j]] for j in range(3)]

        b1, v1 = pick(113, GLD)
        b2, v2 = pick(7, REDc)
        b3, v3 = pick(212, BLUEc)
        q1 = lab("user 113: cells hold %d, %d, %d" % tuple(v1), 24, GLD).shift(RIGHT * 3.4 + UP * 1.7)
        a1 = lab("smallest = %d   true count = %d" % (e["estimate"]["113"], e["true"]["113"]), 24, GRNc).shift(RIGHT * 3.4 + UP * 1.1)
        q2 = lab("user 7: cells hold %d, %d, %d" % tuple(v2), 24, REDc).shift(RIGHT * 3.4 + UP * 0.2)
        a2 = lab("smallest = %d   true count = %d" % (e["estimate"]["7"], e["true"]["7"]), 24, REDc).shift(RIGHT * 3.4 + DOWN * 0.4)
        q3 = lab("user 212: cells hold %d, %d, %d" % tuple(v3), 24, BLUEc).shift(RIGHT * 3.4 + DOWN * 1.3)
        a3 = lab("smallest = %d   true count = %d" % (e["estimate"]["212"], e["true"]["212"]), 24, BLUEc).shift(RIGHT * 3.4 + DOWN * 1.9)
        eq = M(r"\hat{c}(x)=\min_{j}\ T_j\left[h_j(x)\right]", 34, col=GLD).shift(DOWN * 3.0)
        self.nar("To read a count, we hash the key again with the same seeds, and look at the same d cells.", [FadeIn(title), FadeIn(gr)])
        self.nar("Take user 113 first, whose cells are highlighted in yellow.", Create(b1))
        self.nar("They hold 2, 1 and 2, and each of them includes the count of user 113 itself.", FadeIn(q1))
        self.nar("Whatever else is in a cell comes from other users who share it, and different rows have different neighbours.", still())
        self.nar("The estimate is the smallest of the three, written like this.", FadeIn(eq))
        self.nar("For user 113 the smallest is 1, and the true count is 1, so one row happened to be clean.", FadeIn(a1))
        self.nar("User seven is not so lucky, because all three of its cells were shared.", [Create(b2), FadeIn(q2)])
        self.nar("The smallest is 4, but user seven really came twice, so this estimate is too high by two.", FadeIn(a2))
        self.nar("User 212 gets 2 where the truth is 1.", [Create(b3), FadeIn(q3), FadeIn(a3)])
        self.nar("Look at the pattern, though: not one of the estimates is below the truth.", still())
