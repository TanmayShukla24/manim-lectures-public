from v6d import *


class We:
    def sc23_limits(self):
        title = ttl("Honest limits")
        cards = [("One simulator", "every number comes from\na stream we wrote"), ("Few streams", "quality and drift on four\nstreams, the rest on one"),
                 ("Assumed prices", "miss, alarm, call, and a\nhelper that is 95% right"), ("A busy laptop", "plain Python, speed varied\nby a factor of two"),
                 ("One kind of change", "a planned change of the\nbad events only"), ("One machine", "no network, no cluster, no\noutages besides a restart")]
        grid = VGroup()
        for i, (a, b) in enumerate(cards):
            r = RoundedRectangle(corner_radius=0.15, width=4.0, height=1.8, color=REDc, stroke_width=3).set_fill(REDc, 0.08)
            t1 = small(a, WHITE, 26)
            t2 = small(b, GREY_B, 20)
            tt = VGroup(t1, t2).arrange(DOWN, buff=0.15).move_to(r)
            grid.add(VGroup(r, tt))
        grid.arrange_in_grid(rows=2, cols=3, buff=0.3).shift(DOWN * 0.1)
        self.nar("Let us collect the limits, so nobody has to find them.", [FadeIn(title)])
        self.nar("First, everything here comes from one simulator that we wrote.", FadeIn(grid[0]))
        self.nar("Real data will behave differently, and we said how.", still())
        self.nar("Second, quality and drift were repeated on four streams, but all the other tests used a single one.", FadeIn(grid[1]))
        self.nar("Third, the prices and the helper's skill are assumptions.", FadeIn(grid[2]))
        self.nar("Change them, and the winners can change.", still())
        self.nar("Fourth, the speeds were measured on a busy laptop in plain Python.", FadeIn(grid[3]))
        self.nar("They are the right order of magnitude, nothing more.", still())
        self.nar("Fifth, we tested one kind of change, and we planned it.", FadeIn(grid[4]))
        self.nar("The engine has never faced a change nobody expected.", still())
        self.nar("Sixth, it ran on one machine.", FadeIn(grid[5]))
        self.nar("A real deployment has networks, several machines, and failures we did not simulate.", still())
        self.nar("The twin comparison used thirty thousand events, so rare disagreements could hide beyond that.", still())
        self.nar("And a pass in our tests proves that the code does what we meant, not that what we meant is right for your data.", still())

    def sc24_next(self):
        title = ttl("What we did not do, and where to go next")
        notdone = VGroup(small("not done", GOLD_E, 26), small("a real dataset", WHITE, 22), small("a real language model as the helper", WHITE, 22), small("automatic checkpoints and a log", WHITE, 22),
                         small("cells that shrink in a burst", WHITE, 22), small("several machines", WHITE, 22), small("security and privacy review", WHITE, 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(np.array([-4.3, 0.1, 0]))
        steps = [("Check terms", "document", BLUEc), ("Replay data", "database", PUR), ("Shadow mode", "stream", GRNc), ("Real helper", "person", GLD), ("Go live", "gear", REDc)]
        ns = VGroup(*[node(n, k, c, w=2.3, h=1.4, fs=20) for n, k, c in steps])
        pos = [np.array([0.0, 1.75, 0]), np.array([2.7, 1.75, 0]), np.array([5.4, 1.75, 0]), np.array([1.3, -0.3, 0]), np.array([4.0, -0.3, 0])]
        for i in range(5):
            ns[i].move_to(pos[i])
        lk = [link(ns[0], ns[1]), link(ns[1], ns[2]), arrow_c(ns[2].get_bottom(), ns[3].get_top() + RIGHT * 0.3, GREY_B, 3, 0.2), link(ns[3], ns[4])]
        cap = small("a path, not a plan: each step must pass before the next", GREY_B, 20).move_to(np.array([2.8, -1.5, 0]))
        shadow = small("shadow mode: the engine decides beside the old system, but nothing acts on it", GRNc, 20).move_to(np.array([1.5, -2.2, 0]))
        learn = small("and for the learner: more features, and a check against a simple rule on every release", PUR, 20).move_to(np.array([0.9, -2.8, 0]))
        self.nar("This is what we did not do, and it is a long list.", [FadeIn(title), FadeIn(notdone[0])])
        self.nar("We did not use a real dataset, so we do not know how any of this behaves on real events.", FadeIn(notdone[1]))
        self.nar("We did not connect a real language model, so the helper's speed, price and skill are guesses.", FadeIn(notdone[2]))
        self.nar("We did not build automatic checkpoints, a log to replay from, a way to shrink cells in a burst, or a second machine.", [FadeIn(notdone[3]), FadeIn(notdone[4]), FadeIn(notdone[5])])
        self.nar("And we did not review security or privacy, which any engine that reads real transactions must pass first.", FadeIn(notdone[6]))
        self.nar("So where would one go next?", [FadeIn(ns[0])])
        self.nar("First check the terms of a real public dataset, and only then download it.", still())
        self.nar("Then replay it through the engine, with the same twin and the same tests, and read the new numbers before believing any old one.", [Create(lk[0]), FadeIn(ns[1])])
        self.nar("Then run in shadow mode on a live stream.", [Create(lk[1]), FadeIn(ns[2]), FadeIn(shadow)])
        self.nar("The engine decides beside the old system, and nothing acts on its decisions.", still())
        self.nar("Then connect a real helper and measure its time, price and skill.", [Create(lk[2]), FadeIn(ns[3])])
        self.nar("Only after that, go live in a small corner, where a mistake is cheap.", [Create(lk[3]), FadeIn(ns[4]), FadeIn(cap)])
        self.nar("Along the way, keep the habit this series was built on: every part has a twin, and every number has a file behind it.", FadeIn(learn))

    def sc25_series(self):
        P = PRIOR
        title = ttl("The whole series in six numbers")
        cards = [("Video 1", "The exact store", "%.0f MB at\n300,000 events" % P["1"][-1]["mb"], REDc),
                 ("Video 2", "Time and windows", "%.0f%% of neighbours\nout of order" % P["2"]["order"]["out_of_order_pairs_pct"], BLUEc),
                 ("Video 3", "Sketches", "%s bytes count\n5,000 users" % comma(P["3"]["memory_table"][0]["bytes_if_4_byte_counters"]), PUR),
                 ("Video 4", "Learning and drift", "misses %.0f to %.0f\nafter a change" % (P["4"]["recovery_8_seeds_first_40000_events_after_change"]["strategies"]["none"]["missed"], P["4"]["recovery_8_seeds_first_40000_events_after_change"]["strategies"]["boost"]["missed"]), GRNc),
                 ("Video 5", "Deciding and measuring", "cost per correct\n%.2f to %.2f" % (P["5"]["no_helper_cost_per_correct"], P["5"]["main_helper_case"]["cost_per_correct"]), GLD),
                 ("Video 6", "The whole engine", "%.2f MB, %.0f us,\ncost %.2f" % (MEAS["memory"]["points"][-1]["engine_mb"], MEAS["speed"]["latency_us"]["median"], MEAS["quality"]["engine_with_helper_band"]["cost_per_correct"]), GLD)]
        cs = VGroup()
        for a, b, c, col in cards:
            r = RoundedRectangle(corner_radius=0.15, width=4.0, height=2.2, color=col, stroke_width=3).set_fill(col, 0.1)
            t0 = small(a, GOLD_E, 22)
            t1 = small(b, WHITE, 22)
            t2 = small(c, col, 20)
            cs.add(VGroup(r, VGroup(t0, t1, t2).arrange(DOWN, buff=0.15).move_to(r)))
        cs.arrange_in_grid(rows=2, cols=3, buff=0.25).shift(UP * 0.1)
        method = VGroup(small("tests first", GRNc, 24), small("an exact twin", GRNc, 24), small("measured numbers", GRNc, 24), small("honest limits", GRNc, 24)).arrange(RIGHT, buff=0.7).shift(DOWN * 3.35)
        self.nar("Let us end with the whole series in six numbers, one from each video.", [FadeIn(title)])
        self.nar("In video one we built the exact store, and watched it grow to more than a hundred megabytes for three hundred thousand events.", FadeIn(cs[0]))
        self.nar("In video two we learned that events arrive out of order, and that windows with a wait fix most of the damage.", FadeIn(cs[1]))
        self.nar("In video three the sketches counted five thousand users in about five kilobytes, and never counted too low.", FadeIn(cs[2]))
        self.nar("In video four the learner and its drift detector halved the number of missed events after a change.", FadeIn(cs[3]))
        self.nar("In video five the decision layer cut the cost per correct decision by asking the helper only when unsure.", FadeIn(cs[4]))
        self.nar("And today the whole engine held half a megabyte, took twenty four microseconds per event, and cost about two tenths of a unit per correct decision.", FadeIn(cs[5]))
        self.nar("Those numbers came from code that you could rerun, and each part was checked against an exact twin.", FadeIn(method[:2]))
        self.nar("The method matters more than any single number: tests first, a slow and exact reference, measurements instead of guesses.", FadeIn(method[2]))
        self.nar("And a plain list of what we did not show, because that list tells you where the next work begins.", FadeIn(method[3]))
        self.nar("The engine thinks while the events arrive, and now you know what it costs and where it breaks.", still())
        self.nar("Thank you for watching the whole series.", still())

    def sc26_endcard(self):
        t = Text("Thanks for watching", font_size=48, color=GLD).shift(UP * 0.9)
        sub = Text("Thinking while the events arrive", font_size=30, color=GREY_B).next_to(t, DOWN, buff=0.4)
        ln = Line(LEFT * 5, RIGHT * 5, color=GREY_B, stroke_width=3).shift(DOWN * 1.1)
        dots = VGroup(*[Dot(LEFT * 5 + RIGHT * 2.0 * i + DOWN * 1.1, radius=0.14, color=(REDc if i == 5 else BLUEc)) for i in range(6)])
        nums = VGroup(*[small("%d" % (i + 1), WHITE, 22).next_to(dots[i], DOWN, buff=0.2) for i in range(6)])
        self.play(FadeIn(t), run_time=1.5)
        self.play(FadeIn(sub), Create(ln), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.2), FadeIn(nums), run_time=2.0)
        self.wait(4.0)
