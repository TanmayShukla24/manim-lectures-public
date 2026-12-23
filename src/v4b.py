from common import *
from kit.layout import LayoutMixin
from components.primitives import *
from v4a import ttl, MEAS, vbar, pct, rows_table
import math


def axes(xr, yr, xl=7.0, yl=3.0, shift=ORIGIN):
    return Axes(x_range=xr, y_range=yr, x_length=xl, y_length=yl, axis_config={"color": GREY_B, "include_ticks": False, "include_numbers": False}).shift(shift)


class Wb:
    def sc07_score(self):
        title = ttl("From features to a score")
        W = MEAS["model"]["weights_online"]["final"]
        x = [0.95, 2.9, 0.1]
        names = ["log amount", "relative", "user rate"]
        cols = [BLUEc, PUR, GRNc]
        fx = VGroup(*[VGroup(Text(names[i], font_size=22, color=cols[i]), Text("%.2f" % x[i], font_size=28, color=WHITE)).arrange(DOWN, buff=0.1) for i in range(3)]).arrange(RIGHT, buff=1.0).shift(UP * 1.5 + LEFT * 2.0)
        ws = VGroup(*[Text("w = %.2f" % W[i], font_size=24, color=cols[i]) for i in range(3)])
        for i in range(3):
            ws[i].next_to(fx[i], DOWN, buff=0.35)
        prods = [x[i] * W[i] for i in range(3)]
        base = DOWN * 1.2
        bs = VGroup(*[vbar(prods[i], 10.0, cols[i], w=0.6, h=1.6, base=RIGHT * (-5.0 + 1.2 * i) + base) for i in range(3)])
        bb = vbar(W[3], 10.0, GREY_B, w=0.6, h=1.6, base=RIGHT * (-5.0 + 3.6) + base)
        zero = Line(RIGHT * -5.6 + base, RIGHT * -0.4 + base, color=GREY_B, stroke_width=2)
        total = sum(prods) + W[3]
        zt = Text("score z = %.2f" % total, font_size=30, color=GLD).move_to(RIGHT * 3.4 + DOWN * 0.9)
        e = VGroup(M(r"z", 40, col=GLD), M(r"=\,w_1 x_1", 40, col=BLUEc), M(r"+\,w_2 x_2", 40, col=PUR), M(r"+\,w_3 x_3", 40, col=GRNc), M(r"+\,b", 40, col=GREY_B)).arrange(RIGHT, buff=0.18).shift(DOWN * 2.6)
        ill = Text("one example event, weights measured", font_size=22, color=GOLD_E).to_corner(DR, buff=0.5)
        self.nar("Now we have three numbers for every event, and the model must turn them into one score.", [FadeIn(title), FadeIn(fx)])
        self.nar("It keeps one weight per feature, which says how much that feature matters and in which direction.", [LaggedStart(*[FadeIn(w) for w in ws], lag_ratio=0.2), FadeIn(ill)])
        self.nar("Each feature is multiplied by its weight, and the three products are drawn here as bars.", [Create(zero), LaggedStart(*[GrowFromEdge(b, DOWN if b.get_center()[1] > base[1] else UP) for b in bs], lag_ratio=0.2), FadeIn(e[1:4])])
        self.nar("A negative weight pushes the score down, and a positive one pushes it up.", Indicate(bs[0], color=BLUEc))
        self.nar("The model also has a bias, a number added to every score, which sets where the score starts.", [GrowFromEdge(bb, UP), FadeIn(e[4])])
        self.nar("Adding the three products and the bias gives the score z.", [FadeIn(e[0]), FadeIn(zt)])
        self.nar("But a score on any scale is hard to read, so next we turn it into something like a probability.", still())

    def sc08_sigmoid(self):
        title = ttl("From a score to a probability")
        ax = axes([-6, 6, 2], [0, 1.1, 0.5], 8.5, 3.0, DOWN * 0.2 + LEFT * 0.5)
        curve = ax.plot(lambda z: 1 / (1 + math.exp(-z)), x_range=[-6, 6], color=BLUEc, stroke_width=5)
        xl = Text("score z", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.1).shift(RIGHT * 3.5)
        yl = Text("probability p", font_size=22, color=GREY_B).next_to(ax, UP, buff=0.05).shift(LEFT * 3.0)
        p0 = Dot(ax.c2p(0, 0.5), radius=0.1, color=GLD)
        l0 = Text("z = 0 gives p = 0.5", font_size=22, color=GLD).next_to(p0, DOWN, buff=0.35).shift(RIGHT * 1.2)
        Wf = MEAS["model"]["weights_online"]["final"]
        zz = 0.95 * Wf[0] + 2.9 * Wf[1] + 0.1 * Wf[2] + Wf[3]
        p1 = Dot(ax.c2p(zz, 1 / (1 + math.exp(-zz))), radius=0.1, color=REDc)
        l1 = Text("z = %.2f gives p = %.3f" % (zz, 1 / (1 + math.exp(-zz))), font_size=22, color=REDc).next_to(p1, LEFT, buff=0.2).shift(DOWN * 0.7)
        p2 = Dot(ax.c2p(-4, 1 / (1 + math.exp(4))), radius=0.1, color=GRNc)
        l2 = Text("z = -4 gives p = 0.018", font_size=22, color=GRNc).next_to(p2, UP, buff=0.3)
        e1 = M(r"p", 38, col=GLD)
        e2 = M(r"=\frac{1}{1+e^{-z}}", 38, col=WHITE)
        eq = VGroup(e1, e2).arrange(RIGHT, buff=0.15).shift(DOWN * 2.6)
        self.nar("The logistic function, also called the sigmoid, turns any score into a number between zero and one.", [FadeIn(title), Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("Here it is drawn from minus six to plus six.", cont(Create(curve), 3.0))
        self.nar("A score of zero means the model is undecided, and the probability is one half.", [FadeIn(p0), FadeIn(l0)])
        self.nar("A large positive score pushes the probability toward one, and the curve flattens out so that it never passes it.", [FadeIn(p1), FadeIn(l1)])
        self.nar("A large negative score pushes it toward zero.", [FadeIn(p2), FadeIn(l2)])
        self.nar("Written as a formula, we first make e to the minus z, which is large when z is very negative.", FadeIn(e2))
        self.nar("Then we add one and take the reciprocal, which squeezes everything into the range from zero to one.", FadeIn(e1))
        self.nar("A test checks that the probability for z and for minus z always add up to exactly one.", still())

    def sc09_loss(self):
        title = ttl("How wrong is a probability?")
        ax = axes([0, 1, 0.25], [0, 4.2, 1], 6.0, 3.0, DOWN * 0.1 + LEFT * 2.4)
        c1 = ax.plot(lambda p: -math.log(max(p, 0.02)), x_range=[0.02, 1.0], color=REDc, stroke_width=5)
        c0 = ax.plot(lambda p: -math.log(max(1 - p, 0.02)), x_range=[0.0, 0.98], color=BLUEc, stroke_width=5)
        xl = Text("probability p given by the model", font_size=22, color=GREY_B).next_to(ax, DOWN, buff=0.1)
        yl = Text("loss", font_size=22, color=GREY_B).next_to(ax, UP, buff=0.05).shift(LEFT * 2.5)
        k1 = Text("the event was bad (y = 1)", font_size=22, color=REDc).move_to(RIGHT * 4.0 + UP * 1.5)
        k0 = Text("the event was ordinary (y = 0)", font_size=22, color=BLUEc).move_to(RIGHT * 4.0 + UP * 0.2)
        f1 = M(r"-\ln p", 34, col=REDc).next_to(k1, DOWN, buff=0.15).shift(LEFT * 1.5)
        f0 = M(r"-\ln(1-p)", 34, col=BLUEc).next_to(k0, DOWN, buff=0.15).shift(LEFT * 1.1)
        L = VGroup(M(r"L", 38, col=GLD), M(r"=-\,y\ln p", 38, col=REDc), M(r"-\,(1-y)\ln(1-p)", 38, col=BLUEc)).arrange(RIGHT, buff=0.15).shift(DOWN * 2.6)
        self.nar("To learn, the model needs a number that says how wrong a probability was, and we call it the loss.", [FadeIn(title), Create(ax), FadeIn(xl), FadeIn(yl)])
        self.nar("Suppose the event really was bad, so the label y is one.", FadeIn(k1))
        self.nar("If the model said a probability near one, the loss is near zero, which is right.", cont(Create(c1), 2.5))
        self.nar("If the model said a probability near zero, the loss grows without bound, which punishes a confident mistake hard.", [FadeIn(f1)])
        self.nar("Now suppose the event was ordinary, so y is zero.", FadeIn(k0))
        self.nar("The picture mirrors itself, because now it is a high probability that is wrong.", [cont(Create(c0), 2.5), FadeIn(f0)])
        self.nar("One formula covers both cases, because y is either zero or one.", FadeIn(L[0]))
        self.nar("When y is one, the second term vanishes and only the red term is left.", [FadeIn(L[1]), Indicate(c1, color=REDc)])
        self.nar("When y is zero, the first term vanishes and only the blue term is left.", [FadeIn(L[2]), Indicate(c0, color=BLUEc)])

    def sc10_gradient(self):
        title = ttl("Which way to move a weight")
        l1 = VGroup(M(r"\frac{\partial L}{\partial w_j}", 36, col=GLD), M(r"=\frac{\partial L}{\partial p}", 36, col=REDc), M(r"\cdot\frac{\partial p}{\partial z}", 36, col=BLUEc), M(r"\cdot\frac{\partial z}{\partial w_j}", 36, col=GRNc)).arrange(RIGHT, buff=0.2).shift(UP * 1.5)
        a = M(r"\frac{\partial L}{\partial p} = -\frac{y}{p} + \frac{1-y}{1-p}", 32, col=REDc)
        b = M(r"\frac{\partial p}{\partial z} = p\,(1-p)", 32, col=BLUEc)
        c = M(r"\frac{\partial z}{\partial w_j} = x_j", 32, col=GRNc)
        col = VGroup(a, b, c).arrange(DOWN, aligned_edge=LEFT, buff=0.3).shift(DOWN * 0.3 + LEFT * 3.0)
        res = M(r"\frac{\partial L}{\partial w_j} = (p - y)\,x_j", 42, col=GLD).shift(DOWN * 0.6 + RIGHT * 3.2)
        box = SurroundingRectangle(res, color=GLD, buff=0.2)
        chk = Text("checked in a test against a numerical derivative", font_size=22, color=GRNc).shift(DOWN * 2.5 + RIGHT * 3.0)
        self.nar("We need to know how the loss changes when one weight changes a little, which is called a derivative.", [FadeIn(title), FadeIn(l1[0])])
        self.nar("The chain rule lets us follow the change in three steps. We go from the weight to the score, then to the probability, and then to the loss.", [FadeIn(l1[1])], [FadeIn(l1[2]), FadeIn(l1[3])])
        self.nar("The last step is the easiest, because the score changes by the feature value x when the weight changes by one.", FadeIn(c))
        self.nar("The sigmoid step has a neat form, the probability times one minus the probability.", FadeIn(b))
        self.nar("The loss step is the derivative of the two logarithms we just drew.", FadeIn(a))
        self.nar("What remains is wonderfully simple, the error p minus y, times the feature.", [FadeIn(res), Create(box)])
        self.nar("If the event was bad and the model said a low probability, the error is close to minus one, and the feature pulls the weight upward.", still())
        self.nar("We do not simply trust this algebra, a test compares it with a numerical derivative on twenty random events, and they agree.", FadeIn(chk))

    def sc11_update(self):
        title = ttl("The update, one event at a time")
        u = VGroup(M(r"w_j", 40, col=BLUEc), M(r"\leftarrow w_j", 40, col=BLUEc), M(r"-\,\eta", 40, col=GLD), M(r"(p-y)", 40, col=REDc), M(r"x_j", 40, col=GRNc)).arrange(RIGHT, buff=0.18).shift(UP * 1.7)
        n = [Text("new weight", font_size=22, color=BLUEc), Text("step size", font_size=22, color=GLD), Text("error", font_size=22, color=REDc), Text("feature", font_size=22, color=GRNc)]
        n[0].next_to(u[1], DOWN, buff=0.2).shift(LEFT * 0.6)
        n[1].next_to(u[2], DOWN, buff=0.2).shift(RIGHT * 0.3)
        n[2].next_to(u[3], DOWN, buff=0.2).shift(RIGHT * 0.5)
        n[3].next_to(u[4], DOWN, buff=0.2).shift(RIGHT * 0.9)
        x = [0.95, 2.9, 0.1]
        eta = 0.01
        cw = MEAS["stream"]["w_pos"]
        d = [eta * cw * 0.5 * v for v in x]
        base = DOWN * 1.5 + LEFT * 1.5
        before = VGroup(*[vbar(0.0, 1, c, w=0.6, h=1.6, base=base + RIGHT * 1.3 * i) for i, c in enumerate([BLUEc, PUR, GRNc])])
        after = VGroup(*[vbar(d[i], 1.0, c, w=0.6, h=1.6, base=base + RIGHT * 1.3 * i) for i, c in enumerate([BLUEc, PUR, GRNc])])
        line = Line(base + LEFT * 0.6, base + RIGHT * 3.8, color=GREY_B, stroke_width=2)
        ex = Text("worked example: first bad event, weights start at zero, p = 0.5, class weight 50", font_size=22, color=GOLD_E).shift(UP * 0.4)
        dl = VGroup(*[Text("+%.2f" % d[i], font_size=22, color=WHITE).next_to(after[i], UP, buff=0.1) for i in range(3)])
        who = Text("weights", font_size=22, color=GREY_B).next_to(line, LEFT, buff=0.2)
        self.nar("Now we can write the learning rule, and it is one line.", [FadeIn(title), FadeIn(u[0]), FadeIn(u[1])])
        self.nar("Each weight moves against the derivative, by a small step.", [FadeIn(u[2]), FadeIn(n[1])])
        self.nar("The size of the step is the learning rate eta, which we set to one hundredth.", Indicate(u[2], color=GLD))
        self.nar("The direction comes from the error, p minus y, which we just derived.", [FadeIn(u[3]), FadeIn(n[2])])
        self.nar("And it is scaled by the feature, so that features which were large in this event move their weights more.", [FadeIn(u[4]), FadeIn(n[3]), FadeIn(n[0])])
        self.nar("Here is a worked example with the real settings of our learner, including a class weight we explain shortly.", [FadeIn(ex), Create(line), FadeIn(before), FadeIn(who)])
        self.nar("The first bad event arrives while all weights are still zero, so the model says one half, and the error is minus one half.", still())
        self.nar("The three weights all move up, and the relative feature moves most, because this event had a large value there.", [Transform(before, after), FadeIn(dl)])

    def sc12_one_event(self):
        title = ttl("Why one event at a time is enough")
        snaps = MEAS["model"]["weights_online"]
        keys = ["1000", "5000", "20000", "100000", "final"]
        names = ["amount", "relative", "user rate", "bias"]
        cols = [BLUEc, PUR, GRNc, GREY_B]
        base = DOWN * 0.4
        cur = [vbar(snaps["1000"][i], 5.0, cols[i], w=0.7, h=1.6, base=RIGHT * (-4.6 + 1.6 * i) + base) for i in range(4)]
        cg = VGroup(*cur)
        zero = Line(RIGHT * -5.4 + base, RIGHT * 0.2 + base, color=GREY_B, stroke_width=2)
        nl = VGroup(*[Text(names[i], font_size=20, color=cols[i]).move_to(RIGHT * (-4.6 + 1.6 * i) + DOWN * 2.6) for i in range(4)])
        cnt = Text("after 1,000 events", font_size=26, color=GLD).move_to(RIGHT * 3.9 + UP * 1.6)
        bt = MEAS["model"]["weights_batch"]
        tick = VGroup(*[Line(RIGHT * (-4.6 + 1.6 * i - 0.5) + base + UP * 1.6 * bt[i] / 5.0, RIGHT * (-4.6 + 1.6 * i + 0.5) + base + UP * 1.6 * bt[i] / 5.0, color=WHITE, stroke_width=4) for i in range(4)])
        tk = Text("white tick: the batch model", font_size=22, color=WHITE).move_to(RIGHT * 3.9 + UP * 0.5)
        fin = MEAS["model"]["weights_online"]["final"]
        r1 = Text("online, at the end: %.2f %.2f %.2f %.2f" % tuple(fin), font_size=22, color=GLD).move_to(RIGHT * 3.9 + DOWN * 0.7)
        r2 = Text("batch: %.2f %.2f %.2f %.2f" % tuple(bt), font_size=22, color=WHITE).move_to(RIGHT * 3.9 + DOWN * 1.3)
        corr = MEAS["model"]["corr_logamount_vs_zscore"]
        r3 = Text("features 1 and 2: correlation %.3f" % corr, font_size=22, color=GREY_B).move_to(RIGHT * 3.9 + DOWN * 2.0)
        self.nar("One event is a very noisy teacher, so why should one nudge at a time lead anywhere good?", [FadeIn(title), Create(zero), FadeIn(cg), FadeIn(nl)])
        self.nar("Each nudge points in a slightly random direction, but on average it points the same way as the gradient over all the data.", still())
        self.nar("That is a textbook result about stochastic gradient descent, and we do not prove it here.", still())
        self.nar("Instead we watch it happen, with the real weights measured at five moments of the stream.", FadeIn(cnt))
        self.nar("The white ticks mark the weights of a batch model, trained on all the data at once with plain gradient descent.", [FadeIn(tick), FadeIn(tk)])
        self.nar("As more events arrive, the bars wander toward the ticks and then jiggle around them.", [Transform(cg, VGroup(*[vbar(snaps["5000"][i], 5.0, cols[i], w=0.7, h=1.6, base=RIGHT * (-4.6 + 1.6 * i) + base) for i in range(4)])), Transform(cnt, Text("after 5,000 events", font_size=26, color=GLD).move_to(cnt))])
        self.nar("After twenty thousand events and then a hundred thousand, the bars sit close to the ticks.", [Transform(cg, VGroup(*[vbar(snaps["20000"][i], 5.0, cols[i], w=0.7, h=1.6, base=RIGHT * (-4.6 + 1.6 * i) + base) for i in range(4)])), Transform(cnt, Text("after 20,000 events", font_size=26, color=GLD).move_to(cnt))])
        self.nar("At the end, the online weights and the batch weights are similar but not equal.", [Transform(cg, VGroup(*[vbar(fin[i], 5.0, cols[i], w=0.7, h=1.6, base=RIGHT * (-4.6 + 1.6 * i) + base) for i in range(4)])), Transform(cnt, Text("after 200,000 events", font_size=26, color=GLD).move_to(cnt)), FadeOut(tk), FadeIn(r1), FadeIn(r2)])
        self.nar("One reason is that the first two features say almost the same thing, so many different weight pairs make almost the same score.", FadeIn(r3))

    def sc13_imbalance(self):
        title = ttl("Rare bad events and class weights")
        dots = VGroup(*[Dot(radius=0.12, color=(REDc if i == 37 else BLUEc)) for i in range(100)]).arrange_in_grid(5, 20, buff=0.18).shift(UP * 1.9)
        c0 = M(r"c_0 = \frac{1}{2(1-\pi)}", 34, col=BLUEc)
        c1 = M(r"c_1 = \frac{1}{2\pi}", 34, col=REDc)
        cg = VGroup(c1, c0).arrange(RIGHT, buff=1.0).shift(UP * 0.1)
        n0 = Text("%.3f" % MEAS["stream"]["w_neg"], font_size=26, color=BLUEc).next_to(c0, DOWN, buff=0.2)
        n1 = Text("%d" % MEAS["stream"]["w_pos"], font_size=26, color=REDc).next_to(c1, DOWN, buff=0.2)
        up = M(r"w_j \leftarrow w_j - \eta\,c_y\,(p-y)\,x_j", 34, col=GLD).shift(DOWN * 1.1)
        T = MEAS["model"]["table"]
        a = T["online_unweighted_thr0.5"]
        b = T["online_weighted_thr0.5"]
        ta = Text("no weights: caught %d, wrongly raised %d, missed %d" % (a["caught"], a["wrongly_raised"], a["missed"]), font_size=22, color=BLUEc).shift(DOWN * 1.9)
        tb = Text("with weights: caught %d, wrongly raised %s, missed %d" % (b["caught"], format(b["wrongly_raised"], ","), b["missed"]), font_size=22, color=REDc).shift(DOWN * 2.4)
        tg = Text("measured, second half of the stream, threshold 0.5", font_size=22, color=GOLD_E).shift(DOWN * 2.9)
        self.nar("In our stream only one event in a hundred is bad, and that causes a quiet problem for the learner.", [FadeIn(title), FadeIn(dots)])
        self.nar("Ninety nine of every hundred updates come from ordinary events, so the model is mostly told to say that everything is fine.", Indicate(dots, color=BLUEc, scale_factor=1.03))
        self.nar("The few bad events, which matter most, are drowned out.", Indicate(dots[37], color=REDc, scale_factor=3.0))
        self.nar("A common fix is a class weight, a multiplier on the update that depends on the label.", FadeIn(up))
        self.nar("We give each class half of the total influence, so a bad event counts as one over two pi, where pi is the share of bad events.", [FadeIn(c1), FadeIn(n1)])
        self.nar("And an ordinary event counts for a little under one half.", [FadeIn(c0), FadeIn(n0)])
        self.nar("We measured the effect with the threshold fixed at one half.", FadeIn(tg))
        self.nar("Without weights the model is careful, with few false alarms but over half of the bad events missed.", FadeIn(ta))
        self.nar("With weights it catches nearly all bad events, but it also raises thousands of alerts on ordinary ones.", FadeIn(tb))
        self.nar("So the weight does not make the model better, it moves the operating point, and choosing the right point is the work of the next video.", still())

    def sc14_hist(self):
        title = ttl("What the scores look like")
        H = MEAS["model"]["score_hist_logodds"]
        sn = sum(H["normal"])
        sb = sum(H["bad"])
        base = DOWN * 1.2 + LEFT * 5.2
        bw = 0.2
        n = len(H["normal"])
        top = 0.2
        bn = VGroup(*[vbar(H["normal"][i] / sn, top, BLUEc, w=bw, h=2.8, base=base + RIGHT * (0.5 * i)) for i in range(n)])
        bb = VGroup(*[vbar(H["bad"][i] / sb, top, REDc, w=bw, h=2.8, base=base + RIGHT * (0.5 * i + 0.22)) for i in range(n)])
        axis = Line(base + LEFT * 0.3, base + RIGHT * 10.1, color=GREY_B, stroke_width=3)
        thr = DashedLine(base + RIGHT * (0.5 * 10 - 0.12) + DOWN * 0.1, base + RIGHT * (0.5 * 10 - 0.12) + UP * 3.2, color=GLD, stroke_width=4)
        tl = Text("threshold: p = 0.5", font_size=22, color=GLD).next_to(thr, UP, buff=0.1)
        xl = Text("score z, from -10 to +10", font_size=22, color=GREY_B).next_to(axis, DOWN, buff=0.15)
        k1 = Text("ordinary events", font_size=24, color=BLUEc).move_to(LEFT * 3.7 + UP * 1.9)
        k2 = Text("bad events", font_size=24, color=REDc).move_to(RIGHT * 4.5 + UP * 1.0)
        fa = sum(H["normal"][10:])
        mi = sum(H["bad"][:10])
        t1 = Text("to the right of the line: %s ordinary events raise an alert" % format(fa, ","), font_size=22, color=BLUEc).move_to(DOWN * 2.6)
        t2 = Text("to the left: %d bad events missed" % mi, font_size=22, color=REDc).move_to(DOWN * 3.1)
        tg = Text("measured, 100,000 events", font_size=22, color=GOLD_E).to_corner(UR, buff=0.5).shift(DOWN * 0.8)
        self.nar("It helps to see the scores themselves, so here are two histograms from the second half of the stream.", [FadeIn(title), Create(axis), FadeIn(xl), FadeIn(tg)])
        self.nar("Each bar counts the share of events whose score fell in that range, and blue is ordinary and red is bad.", [FadeIn(bn), FadeIn(k1)])
        self.nar("Bad events are a tiny group, but their scores sit much higher, so they form a separate hill.", [FadeIn(bb), FadeIn(k2)])
        self.nar("The dashed line is a probability of one half, a score of zero, which is our fixed threshold.", [Create(thr), FadeIn(tl)])
        self.nar("Every ordinary event to its right becomes a wrongly raised alert, and there are thousands of them, because the ordinary hill is so big.", FadeIn(t1))
        self.nar("Every bad event to its left is a miss, and there are only sixty one.", FadeIn(t2))
        self.nar("Moving the line to the right trades false alarms for misses, which is the choice we leave for the next video.", still())
