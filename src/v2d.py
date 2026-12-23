from common import *
from kit.layout import LayoutMixin
from components.primitives import *
from v2a import ttl, MEAS


class Wd:
    def sc26_pitfalls(self):
        title = ttl("Three traps in real systems")
        a = node("Wrong device clocks", "chip", REDc, w=3.4, h=2.0, fs=24)
        b = node("Idle streams", "stream", GOLD_E, w=3.4, h=2.0, fs=24)
        c = node("Window edges", "database", BLUEc, w=3.4, h=2.0, fs=24)
        row = VGroup(a, b, c).arrange(RIGHT, buff=0.5).shift(UP * 0.5)
        da = Text("events stamped by a\nclock that is minutes off", font_size=20, color=WHITE).next_to(a, DOWN, buff=0.3)
        db = Text("no new events, so the\nwatermark never moves", font_size=20, color=WHITE).next_to(b, DOWN, buff=0.3)
        dc = Text("midnight in which\ntime zone?", font_size=20, color=WHITE).next_to(c, DOWN, buff=0.3)
        self.nar("Our simulator is well behaved, so let us name three traps that real streams add.", [FadeIn(title), FadeIn(row)])
        self.nar("The first is device clocks, because the event time is stamped by the device that made the event.", [Indicate(a, color=REDc), FadeIn(da)])
        self.nar("A phone with a wrong clock sends events from the past or even from the future, and a future one drags the watermark far ahead.", still())
        self.nar("A common defence is to ignore event times too far from the arrival time.", still())
        self.nar("The second trap is an idle stream.", [Indicate(b, color=GOLD_E), FadeIn(db)])
        self.nar("The watermark moves only when new events arrive, so on a quiet night a window may never close.", still())
        self.nar("The usual fix is a timer that moves the watermark forward when nothing arrives for a while.", still())
        self.nar("The third trap is where the window edges sit.", [Indicate(c, color=BLUEc), FadeIn(dc)])
        self.nar("A day that starts at midnight depends on a time zone, so edges must be defined once and written down.", still())
        self.nar("None of these are in our simulator, so we list them as limits, not as things we have solved.", still())

    def sc27_sketchbridge(self):
        title = ttl("What goes inside a bucket?")
        bk = VGroup(*[Rectangle(width=1.5, height=1.1, color=GRNc, stroke_width=3).set_fill(GRNc, 0.1) for _ in range(5)]).arrange(RIGHT, buff=0.15).shift(UP * 0.5)
        sums = VGroup(*[Text("sum", font_size=26, color=GRNc).move_to(b) for b in bk])
        what = Text("so far each bucket holds one number: a sum", font_size=26, color=WHITE).shift(DOWN * 1.2)
        more = VGroup(*[Text(t, font_size=24, color=c) for t, c in [("a count per user", PUR), ("a set of devices seen", PUR), ("a summary of amounts", PUR)]]).arrange(RIGHT, buff=0.8).shift(DOWN * 2.2)
        nxt = Text("those are the sketches of video 3", font_size=28, color=GLD).shift(DOWN * 3.0)
        self.nar("Everything so far used a single number per bucket, a sum.", [FadeIn(title), FadeIn(bk), FadeIn(sums)])
        self.nar("But the questions we want to ask are richer than a sum.", FadeIn(what))
        self.nar("We want to know how often each user appeared, whether we have seen a device before, and how large the biggest amounts are.", LaggedStart(*[FadeIn(m) for m in more], lag_ratio=0.3))
        self.nar("Each of those needs a small structure inside the bucket, in place of one number.", [Transform(sums[0], Text("sketch", font_size=24, color=PUR).move_to(bk[0])), Transform(sums[1], Text("sketch", font_size=24, color=PUR).move_to(bk[1]))])
        self.nar("The ring, the watermark and the closing rule stay exactly the same.", Indicate(bk, color=GRNc))
        self.nar("Only what we store in a slot changes, and that is what the next video builds.", FadeIn(nxt))

    def sc28_recap(self):
        title = ttl("In five lines")
        rows = ["Every event has two clocks, and arrival order is not event order.", "Windows keep only the recent past, so memory stays fixed.", "Buckets in a ring make the order irrelevant and the work constant.", "A watermark decides when a window is closed, and waiting longer trades speed for completeness.", "All of it is tested against the exact answer, and the numbers are measured."]
        t = VGroup(*[Text(r, font_size=22, color=WHITE) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.35).shift(DOWN * 0.1)
        self.nar("Let us put today into five lines.", FadeIn(title))
        self.nar("Every event has two clocks, and the order of arrival is not the order of happening.", FadeIn(t[0]))
        self.nar("Windows keep only the recent past, so the memory stays fixed.", FadeIn(t[1]))
        self.nar("Buckets in a ring make the order irrelevant and keep the work constant.", FadeIn(t[2]))
        self.nar("A watermark decides when a window is closed, and waiting longer trades speed for completeness.", FadeIn(t[3]))
        self.nar("All of it is tested against the exact answer, and every number we showed was measured.", FadeIn(t[4]))

    def sc29_numbers(self):
        title = ttl("The numbers to remember")
        n = [("61", "numbers in the ring for a one minute window with one second buckets"), ("under 2%", "worst error of the sliding total at one second buckets"), ("0%", "events lost once the wait covers the longest delay"), ("1 or 2", "windows open at the same time")]
        rows = VGroup()
        for a, b in n:
            r = VGroup(Text(a, font_size=36, color=GLD), Text(b, font_size=22, color=WHITE)).arrange(RIGHT, buff=0.5)
            rows.add(r)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.45).shift(DOWN * 0.1)
        self.nar("Here are the four numbers worth remembering from this video.", [FadeIn(title)])
        self.nar("Sixty one numbers are enough to keep a one minute sliding total, instead of every event.", FadeIn(rows[0]))
        self.nar("The worst error of that total was under two percent in our test.", FadeIn(rows[1]))
        self.nar("No events were lost once we waited longer than the longest delay in the stream.", FadeIn(rows[2]))
        self.nar("And at most two windows were open at any moment.", FadeIn(rows[3]))
        self.nar("All four come from running the code in the repository, and anyone can run it again.", still())

    def sc30_bridge(self):
        title = ttl("Next: sketches")
        cm = node("Count counts", "chip", PUR, w=3.0, h=1.9, fs=24).shift(LEFT * 4.2 + UP * 0.4)
        bf = node("Remember devices", "database", PUR, w=3.0, h=1.9, fs=24).shift(UP * 0.4)
        qs = node("Percentiles", "gear", PUR, w=3.0, h=1.9, fs=24).shift(RIGHT * 4.2 + UP * 0.4)
        note = Text("each tested against the exact answer, with measured errors", font_size=26, color=GLD).shift(DOWN * 2.0)
        self.nar("In the next video we put real structures inside the buckets.", [FadeIn(title)])
        self.nar("A count min sketch will count how often each user appears.", FadeIn(cm))
        self.nar("A Bloom filter will remember which devices we have seen.", FadeIn(bf))
        self.nar("And a quantile sketch will keep the shape of the amounts, so we can read off percentiles.", FadeIn(qs))
        self.nar("Each will be built from scratch, and tested against the exact answer with measured errors.", FadeIn(note))
        self.nar("See you in video three.", still())

    def sc31_endcard(self):
        t = Text("Next: Sketches", font_size=44, color=GLD).shift(UP * 0.4)
        sub = Text("Video 3 of 6", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
        self.play(FadeIn(t), run_time=1.5)
        self.play(FadeIn(sub), run_time=1.5)
        self.wait(7.0)
