from common import *
from kit.layout import LayoutMixin
from components.primitives import *
from v1a import ttl


class Vd:
    def sc25_roadmap(self):
        title = ttl("The road ahead")
        rows = [("Video 2", "Time and windows", BLUEc), ("Video 3", "Sketches", PUR), ("Video 4", "Learning on the stream", GRNc), ("Video 5", "Deciding and measuring", GLD), ("Video 6", "The whole engine", REDc)]
        boxes = VGroup()
        for a, b, c in rows:
            r = RoundedRectangle(corner_radius=0.12, width=9.8, height=0.75, color=c, stroke_width=3).set_fill(c, 0.1)
            t1 = Text(a, font_size=26, color=c).move_to(r.get_left() + RIGHT * 1.1)
            t2 = Text(b, font_size=26, color=WHITE).move_to(r.get_center() + RIGHT * 0.9)
            boxes.add(VGroup(r, t1, t2))
        boxes.arrange(DOWN, buff=0.22).shift(DOWN * 0.3)
        self.nar("Here is the road ahead, with five more videos after this one.", [FadeIn(title), FadeIn(boxes[0])])
        self.nar("Video 2 is about time, how to handle events that arrive out of order, and how windows bound the memory.", Indicate(boxes[0], color=BLUEc))
        self.nar("Video 3 builds the three sketches for counting, remembering and percentiles, and measures their errors.", FadeIn(boxes[1]))
        self.nar("Video 4 builds the learner and the drift detector, and shows how they cope with rare events.", FadeIn(boxes[2]))
        self.nar("Video 5 builds the decision layer and the replay test, and works out the cost of each mistake.", FadeIn(boxes[3]))
        self.nar("Video 6 joins everything into one engine, runs it on a real dataset, and reports the benchmark.", FadeIn(boxes[4]))
        self.nar("Each video ends with a piece of working code, tested against its exact version.", Indicate(boxes, color=GLD))
        self.nar("You can watch them in order, and each one starts with a short recap of the last.", Indicate(title, color=GLD))

    def sc26_limits(self):
        title = ttl("What this will not do")
        items = ["It will not sit inside a payment approval that needs a decision in milliseconds.", "It will not replace people who review the hard cases.", "It will not be perfect, and some bad events will always get through.", "Scores on a simulator are easier than on real data, and we will say so."]
        rows = VGroup(*[Text(t, font_size=24, color=WHITE) for t in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).shift(DOWN * 0.2)
        self.nar("A good plan says plainly what it will not do.", FadeIn(title))
        self.nar("It is not built for decisions that must happen in milliseconds, inside a payment approval.", FadeIn(rows[0]))
        self.nar("It does not replace people, because the hard cases still need a human to look.", FadeIn(rows[1]))
        self.nar("It will miss some bad events, and we will measure how many, never claim zero.", FadeIn(rows[2]))
        self.nar("And scores on a simulator are easier than scores on real data, so the real data results are the ones to trust.", FadeIn(rows[3]))
        self.nar("We keep this list short and honest, and we will add to it if the tests show more limits.", Indicate(rows, color=GREY_B))

    def sc27_recap(self):
        title = ttl("In four lines")
        rows = ["Events never stop, and bad ones are rare, fast and shifting.", "An engine with fixed memory can watch them as they happen.", "Every part is tested against an exact version on a stream with known answers.", "We judge it by caught, wrongly raised and missed, not by one big percentage."]
        t = VGroup(*[Text(r, font_size=24, color=WHITE) for r in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).shift(DOWN * 0.1)
        nxt = Text("Next: time and windows", font_size=32, color=GLD).shift(DOWN * 2.6)
        self.nar("Let us put the whole video into four lines.", FadeIn(title))
        self.nar("Events never stop, and the bad ones are rare, fast and shifting.", FadeIn(t[0]))
        self.nar("An engine with fixed memory and steady work can watch them while they happen.", FadeIn(t[1]))
        self.nar("Every part of it is tested against an exact version, on a stream where the answers are known.", FadeIn(t[2]))
        self.nar("And we judge it by what it caught, wrongly raised and missed, not by one big percentage.", FadeIn(t[3]))
        self.nar("In the next video we take the first real step, which is time.", FadeIn(nxt))
        self.nar("We will see why the order events arrive in is not the order they happened in, and how windows fix that.", Indicate(nxt, color=GLD))

    def sc28_endcard(self):
        t = Text("Next: Time and windows", font_size=44, color=GLD).shift(UP * 0.4)
        sub = Text("Video 2 of 6", font_size=28, color=GREY_B).next_to(t, DOWN, buff=0.4)
        self.play(FadeIn(t), run_time=1.5)
        self.play(FadeIn(sub), run_time=1.5)
        self.wait(7.0)
