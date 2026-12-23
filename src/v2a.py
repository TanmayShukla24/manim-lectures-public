import json
from common import *
from kit.layout import LayoutMixin
from components.primitives import *

MEAS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "engine_code", "measured_v2.json")))


def ttl(s, col=GLD, fs=36):
    return Text(s, font_size=fs, color=col).to_edge(UP, buff=0.5)


def lane(y=0.0, x0=-6.0, x1=6.0):
    return Line(LEFT * -x0 * -1 + UP * y, RIGHT * x1 + UP * y, color=GREY_B, stroke_width=3)


class Wa:
    def sc00_title(self):
        t = Text("Thinking while the events arrive", font_size=44, color=GLD).shift(UP * 0.5)
        sub = Text("Video 2: Time and windows", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
        ln = Line(LEFT * 5, RIGHT * 5, color=GREY_B, stroke_width=3).shift(DOWN * 1.4)
        dots = VGroup(*[Dot(LEFT * 5 + RIGHT * 1.25 * i, radius=0.11, color=BLUEc).shift(DOWN * 1.4) for i in range(9)])
        self.play(FadeIn(t), run_time=1.5)
        self.play(FadeIn(sub), Create(ln), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.2), run_time=1.5)
        self.wait(1.5)

    def sc01_recap(self):
        title = ttl("Where we are")
        names = [("Ingest", "stream", BLUEc), ("Windows", "database", BLUEc), ("Sketches", "chip", PUR), ("Learner", "brain", GRNc), ("Drift", "bell", REDc), ("Decide", "gear", GLD)]
        ns = [node(n, k, c, w=1.9, h=1.6, fs=22) for n, k, c in names]
        row = VGroup(*ns).arrange(RIGHT, buff=0.35).shift(UP * 0.5)
        links = [link(ns[i], ns[i + 1]) for i in range(5)]
        goal = Text("Today: ingest and windows, built and tested against the exact answer", font_size=26, color=GLD).shift(DOWN * 1.8)
        self.nar("In the first video we met the problem and drew the whole engine as six boxes.", [FadeIn(title), LaggedStart(*[FadeIn(n) for n in ns], lag_ratio=0.15)])
        self.nar("We also built a simulator that makes a test stream, and an exact store that answers every question by keeping everything.", LaggedStart(*[Create(l) for l in links], lag_ratio=0.15))
        self.nar("The exact store worked, but its memory grew with every event, so it cannot run forever.", still())
        self.nar("Today we build the first two boxes, ingest and windows.", [Indicate(ns[0], color=BLUEc), Indicate(ns[1], color=BLUEc)])
        self.nar("Ingest is about time, because events do not arrive in the order they happened.", Indicate(ns[0], color=BLUEc))
        self.nar("Windows are about memory, because they let us keep only the recent past.", Indicate(ns[1], color=BLUEc))
        self.nar("Both come with a test that compares our fast version with the exact one.", FadeIn(goal))
        self.nar("And all the numbers you see today were measured by running the code on our simulated stream.", still())
        self.nar("Let us begin with the problem of time.", still())

    def sc02_clocks(self):
        title = ttl("Two clocks on every event")
        ax = Arrow(LEFT * 6, RIGHT * 6, color=GREY_B, buff=0, stroke_width=3).shift(UP * 1.2)
        lab = Text("time", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.1).shift(RIGHT * 5.5)
        xs = [-4.5, -3.0, -1.5, 0.0, 1.5, 3.0]
        ev = VGroup(*[Dot(RIGHT * x + UP * 1.2, radius=0.14, color=BLUEc) for x in xs])
        names = VGroup(*[Text(str(i + 1), font_size=22, color=BLUEc).next_to(ev[i], UP, buff=0.15) for i in range(6)])
        arr_x = [-4.3, -2.9, -0.7, -1.3, 1.7, 3.2]
        arr = VGroup(*[Dot(RIGHT * x + DOWN * 0.3, radius=0.14, color=GRNc) for x in arr_x])
        conn = VGroup(*[DashedLine(ev[i].get_bottom(), arr[i].get_top(), color=GREY_B, stroke_width=2) for i in range(6)])
        l1 = Text("when it happened", font_size=24, color=BLUEc).to_edge(LEFT, buff=0.3).shift(UP * 2.0)
        l2 = Text("when it arrived", font_size=24, color=GRNc).to_edge(LEFT, buff=0.3).shift(DOWN * 0.9)
        m = MEAS["order"]
        stats = VGroup(*[Text(t, font_size=22, color=WHITE) for t in ["measured on 100,000 simulated events:", "median delay %.2f s" % m["delay_median_s"], "99 percent arrive within %.0f s" % m["delay_p99_s"], "slowest %.0f s" % m["delay_max_s"], "%.0f percent of neighbours out of order" % m["out_of_order_pairs_pct"]]]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).shift(DOWN * 2.2)
        self.nar("Every event carries two clocks, and it is easy to mix them up.", [FadeIn(title), Create(ax), FadeIn(lab)])
        self.nar("The first clock is the event time, when the thing really happened.", [LaggedStart(*[FadeIn(d) for d in ev], lag_ratio=0.1), FadeIn(names), FadeIn(l1)])
        self.nar("The second is the arrival time, when our engine first sees it.", [LaggedStart(*[FadeIn(d) for d in arr], lag_ratio=0.1), FadeIn(l2)])
        self.nar("Between the two lies the network, a slow phone, or a retry.", Create(conn))
        self.nar("Most events are only a moment late, but a few are held up for a long time.", Indicate(arr[2], color=REDc, scale_factor=2.0))
        self.nar("Here event three arrives after event four, so the arrival order is not the true order.", [Indicate(arr[2], color=REDc), Indicate(arr[3], color=REDc)])
        self.nar("On our simulated stream we measured how bad it gets.", FadeIn(stats[0]))
        self.nar("Half the events are less than a third of a second late, but one in a hundred takes almost twenty four seconds.", [FadeIn(stats[1]), FadeIn(stats[2])])
        self.nar("The slowest one took thirty seconds, which is what we told the simulator to allow.", FadeIn(stats[3]))
        self.nar("About thirty five percent of neighbouring pairs arrive in the wrong order, even though only five percent are really late.", FadeIn(stats[4]))
        self.nar("That is because events come ten times a second, so even a small delay shuffles neighbours.", still())
        self.nar("An engine that trusts arrival order will quietly make mistakes, and we must design around that.", Indicate(l2, color=GRNc))

    def sc03_order(self):
        title = ttl("Why the order matters")
        bins = VGroup(*[Rectangle(width=2.6, height=1.4, color=GREY_B, stroke_width=3) for _ in range(3)]).arrange(RIGHT, buff=0.2).shift(UP * 0.5)
        labs = VGroup(*[Text(t, font_size=22, color=GREY_B).next_to(bins[i], UP, buff=0.1) for i, t in enumerate(["12:00 to 12:01", "12:01 to 12:02", "12:02 to 12:03"])])
        e1 = Dot(radius=0.16, color=BLUEc).move_to(bins[0].get_center() + LEFT * 0.4)
        e2 = Dot(radius=0.16, color=BLUEc).move_to(bins[1].get_center() + LEFT * 0.4)
        e3 = Dot(radius=0.16, color=REDc).move_to(bins[2].get_center() + LEFT * 0.4)
        late = Dot(radius=0.18, color=REDc).move_to(bins[2].get_center() + RIGHT * 0.5)
        right = Text("this one happened at 12:01, so it belongs here", font_size=24, color=GRNc).shift(DOWN * 1.4)
        wrong = Text("counted by arrival, it lands in the wrong minute", font_size=24, color=REDc).shift(DOWN * 2.1)
        cnt = VGroup(*[Text(c, font_size=28, color=GLD).next_to(bins[i], DOWN, buff=0.15) for i, c in enumerate(["1", "1", "2"])])
        self.nar("Why not just count events in the order they arrive and forget about event time?", FadeIn(title))
        self.nar("Because most useful questions are about a period, such as how many payments happened in the last minute.", [FadeIn(bins), FadeIn(labs)])
        self.nar("A payment made at one minute past twelve belongs in the minute one past twelve.", FadeIn(e2))
        self.nar("An ordinary event arrives on time and lands in the right bin.", FadeIn(e1))
        self.nar("Now a delayed event arrives while the clock is already past two minutes past twelve.", FadeIn(late))
        self.nar("If we count by arrival, it goes into the third bin, which is the wrong minute.", [Indicate(late, color=REDc), FadeIn(wrong)])
        self.nar("The third bin now looks busier than it was, and the second looks quieter.", [FadeIn(e3), FadeIn(cnt)])
        self.nar("For a total or a count over a long period this hardly matters.", still())
        self.nar("But for a question about the last minute, it can create an alert that was never real, or hide one that was.", Indicate(cnt[2], color=REDc))
        self.nar("The fix is to put each event in its bin by event time, wherever and whenever it arrives.", [Transform(late, Dot(radius=0.18, color=GRNc).move_to(bins[1].get_center() + RIGHT * 0.5)), FadeIn(right)])
        self.nar("That is easy to say, and the rest of this video is about doing it with a small, fixed amount of memory.", still())

    def sc04_window(self):
        title = ttl("What is a window?")
        stream = Line(LEFT * 6.2, RIGHT * 6.2, color=GREY_B, stroke_width=3).shift(UP * 0.6)
        dots = VGroup(*[Dot(LEFT * 5.8 + RIGHT * 0.6 * i + UP * 0.6, radius=0.09, color=BLUEc) for i in range(20)])
        win = Rectangle(width=3.6, height=1.0, color=GLD, stroke_width=5).move_to(RIGHT * 3.2 + UP * 0.6)
        past = Text("forgotten", font_size=24, color=GREY_B).shift(LEFT * 2.0 + DOWN * 0.5)
        keep = Text("the window: the part we remember", font_size=24, color=GLD).next_to(win, DOWN, buff=0.4)
        q = Text("how many events in the last minute?", font_size=26, color=WHITE).shift(DOWN * 2.2)
        mem = Text("memory is tied to the window, not to the length of the stream", font_size=24, color=GRNc).shift(DOWN * 3.0)
        self.nar("A window is a rule that says which part of the stream we care about right now.", [FadeIn(title), Create(stream), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.05)])
        self.nar("Everything inside the window counts, and everything outside it has been forgotten.", [Create(win), FadeIn(keep)])
        self.nar("The forgotten past is the whole reason windows exist, because forgetting is what frees the memory.", FadeIn(past))
        self.nar("A typical question is how many events came in the last minute.", FadeIn(q))
        self.nar("To answer it we only need the events of the last minute, not the millions before.", Indicate(win, color=GLD))
        self.nar("So the memory depends on the length of the window, and not on the length of the stream.", FadeIn(mem))
        self.nar("A stream that runs for a year and one that runs for an hour need the same space.", still())
        self.nar("There are three common kinds of window, and each fits a different kind of question.", still())

    def sc05_tumbling(self):
        title = ttl("Tumbling windows")
        ax = Line(LEFT * 6, RIGHT * 6, color=GREY_B, stroke_width=3).shift(DOWN * 0.2)
        edges = [-6, -3, 0, 3, 6]
        ticks = VGroup(*[Line(RIGHT * x + DOWN * 0.1, RIGHT * x + UP * 0.1, color=GREY_B).shift(DOWN * 0.2) for x in edges])
        cols = [BLUEc, GRNc, PUR, GLD]
        boxes = VGroup(*[Rectangle(width=2.9, height=1.2, color=cols[i], stroke_width=4).set_fill(cols[i], 0.12).move_to(RIGHT * (-4.5 + 3 * i) + UP * 0.6) for i in range(4)])
        tot = VGroup(*[Text(t, font_size=26, color=cols[i]).move_to(boxes[i]) for i, t in enumerate(["total 14", "total 9", "total 17", "total 11"])])
        lab = Text("each box is one minute, boxes never overlap", font_size=24, color=GREY_B).shift(DOWN * 1.3)
        use = Text("good for: one report per minute, per hour, per day", font_size=24, color=GLD).shift(DOWN * 2.1)
        cost = Text("each event belongs to exactly one window", font_size=24, color=GRNc).shift(DOWN * 2.8)
        self.nar("The simplest kind is the tumbling window, which cuts time into equal pieces.", [FadeIn(title), Create(ax), FadeIn(ticks)])
        self.nar("Say each piece is one minute, so one box covers twelve to one past twelve, the next covers the following minute, and so on.", LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.2))
        self.nar("The boxes never overlap and leave no gaps.", FadeIn(lab))
        self.nar("When a box is complete, we write down its total and start the next one.", LaggedStart(*[FadeIn(t) for t in tot], lag_ratio=0.25))
        self.nar("Each event belongs to exactly one box, so the work per event is a single addition.", FadeIn(cost))
        self.nar("Tumbling windows are ideal for reports, one number per minute, per hour, or per day.", FadeIn(use))
        self.nar("Their weakness is that the numbers jump at the edges, because an event just before the edge and one just after land in different boxes.", still())
        self.nar("For that reason alerts often use the next kind of window.", still())

    def sc06_sliding(self):
        title = ttl("Sliding windows")
        cells = VGroup(*[Square(0.7, color=GREY_B, stroke_width=2) for _ in range(12)]).arrange(RIGHT, buff=0).shift(UP * 0.6)
        vals = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8]
        nums = VGroup(*[Text(str(v), font_size=24, color=WHITE).move_to(cells[i]) for i, v in enumerate(vals)])
        frame = Rectangle(width=0.7 * 4, height=0.85, color=GLD, stroke_width=6).move_to((cells[0].get_center() + cells[3].get_center()) / 2)
        l1 = Text("always the latest 4", font_size=24, color=GLD).next_to(cells, DOWN, buff=0.7)
        l2 = Text("it slides one step at a time", font_size=24, color=GREY_B).next_to(l1, DOWN, buff=0.25)
        l3 = Text("good for: alerts that must react right away", font_size=24, color=GRNc).shift(DOWN * 2.8)
        self.nar("A sliding window always covers the latest stretch of time, and it moves as time moves.", [FadeIn(title), FadeIn(cells), FadeIn(nums)])
        self.nar("Here it covers the latest four values, shown by the yellow frame.", Create(frame))
        self.nar("When the next value arrives, the frame slides one step to the right.", frame.animate.shift(RIGHT * 0.7))
        self.nar("The oldest value falls out and the newest one comes in.", frame.animate.shift(RIGHT * 0.7))
        self.nar("There is no edge to jump over, so the numbers change smoothly.", frame.animate.shift(RIGHT * 0.7))
        self.nar("That makes sliding windows the natural choice for alerts, which must react to the latest minute and not wait for the minute to end.", FadeIn(l3))
        self.nar("The price is that each event is now part of many windows at once, so it needs more careful bookkeeping.", FadeIn(l1))
        self.nar("Most of this video is about how to keep that bookkeeping small and fast.", FadeIn(l2))

    def sc07_session(self):
        title = ttl("Session windows")
        ax = Line(LEFT * 6, RIGHT * 6, color=GREY_B, stroke_width=3).shift(UP * 0.3)
        g1 = [-5.2, -4.8, -4.3, -3.9]
        g2 = [-0.8, -0.2, 0.3]
        g3 = [3.6, 4.0, 4.5, 4.9, 5.3]
        d1 = VGroup(*[Dot(RIGHT * x + UP * 0.3, radius=0.1, color=BLUEc) for x in g1])
        d2 = VGroup(*[Dot(RIGHT * x + UP * 0.3, radius=0.1, color=GRNc) for x in g2])
        d3 = VGroup(*[Dot(RIGHT * x + UP * 0.3, radius=0.1, color=PUR) for x in g3])
        b1 = SurroundingRectangle(d1, color=BLUEc, buff=0.25)
        b2 = SurroundingRectangle(d2, color=GRNc, buff=0.25)
        b3 = SurroundingRectangle(d3, color=PUR, buff=0.25)
        gap = Text("a quiet gap ends the session", font_size=24, color=REDc).shift(DOWN * 1.0 + LEFT * 2.3)
        use = Text("good for: one visit, one journey, one burst of activity", font_size=24, color=GLD).shift(DOWN * 2.0)
        self.nar("The third kind is the session window, which is not cut by the clock at all.", [FadeIn(title), Create(ax)])
        self.nar("A session is a burst of activity from one source, such as a person using a website.", LaggedStart(*[FadeIn(d) for d in d1], lag_ratio=0.15))
        self.nar("As long as events keep coming close together, they belong to the same session.", Create(b1))
        self.nar("When nothing happens for a chosen gap, the session ends.", FadeIn(gap))
        self.nar("The next event starts a new session, and sessions can have very different lengths.", [LaggedStart(*[FadeIn(d) for d in d2], lag_ratio=0.15), Create(b2)])
        self.nar("This is useful for questions about a visit or a journey, rather than a fixed period.", [LaggedStart(*[FadeIn(d) for d in d3], lag_ratio=0.1), Create(b3), FadeIn(use)])
        self.nar("Session windows need one extra piece of state for every active source.", still())
        self.nar("So in this series we focus on tumbling and sliding windows, which are enough for risk alerts.", still())

    def sc08_exact(self):
        title = ttl("The exact way, and its price")
        keep = Text("keep every event, then add up those inside the window", font_size=26, color=WHITE).shift(UP * 2.2)
        rows = VGroup(*[Text("t=%d   amount %d" % (i, v), font_size=22, color=BLUEc) for i, v in enumerate([12, 7, 31, 5, 18, 22, 9])]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).shift(LEFT * 4.5 + DOWN * 0.2)
        box = SurroundingRectangle(rows[3:], color=GLD, buff=0.1)
        ans = Text("window total = 5 + 18 + 22 + 9 = 54", font_size=26, color=GLD).shift(RIGHT * 2.8 + UP * 0.5)
        cost1 = Text("memory: every event ever seen", font_size=26, color=REDc).shift(RIGHT * 2.8 + DOWN * 0.8)
        cost2 = Text("time: scans a long list for every question", font_size=26, color=REDc).shift(RIGHT * 2.8 + DOWN * 1.5)
        test = Text("still useful: it is the answer key for our tests", font_size=26, color=GRNc).shift(DOWN * 2.8)
        self.nar("Before the clever method, here is the plain method, and why we cannot keep it.", [FadeIn(title), FadeIn(keep)])
        self.nar("Keep every event in a list, with its time and amount.", FadeIn(rows))
        self.nar("To answer a question about a window, find the events whose time falls inside it.", Create(box))
        self.nar("Then add up their amounts, and the answer is exactly right.", FadeIn(ans))
        self.nar("The cost is memory, since the list never shrinks and grows with every event.", FadeIn(cost1))
        self.nar("It is also time, since every question has to scan a long list.", FadeIn(cost2))
        self.nar("We measured this in the last video, where three hundred thousand events took about seventy seven milliseconds for one question.", still())
        self.nar("Still, this is exactly what we need as an answer key, because it cannot be wrong.", FadeIn(test))
