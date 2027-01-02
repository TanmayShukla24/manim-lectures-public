import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from omega import Omega, bubble


class Demo3Dv2(ThreeDScene, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")

    # ---- helpers (names must not start with "sc") ----
    def cam(self, phi, theta, zoom=1.0):
        c = self.camera
        def to(tr, end):
            mem = {}
            def f(m, alpha):
                mem.setdefault("s", m.get_value())
                m.set_value(mem["s"] + (end - mem["s"]) * alpha)
            return UpdateFromAlphaFunc(tr, f)
        return [to(c.phi_tracker, phi * DEGREES), to(c.theta_tracker, theta * DEGREES), to(c.zoom_tracker, zoom)]

    def go(self, secs, phi, theta, zoom=1.0):
        return [cont(a, secs) for a in self.cam(phi, theta, zoom)]

    def view(self, phi, theta, zoom=1.0, center=0.0):
        self.set_camera_orientation(phi=phi * DEGREES, theta=theta * DEGREES, zoom=zoom,
                                    frame_center=np.array([center, 0.0, 0.0]))

    def fix(self, m):
        self.camera.add_fixed_in_frame_mobjects(m)
        return m

    def face(self, m):
        self.camera.add_fixed_orientation_mobjects(m)
        return m

    def title(self, txt):
        h = self.fix(self.head(txt))
        self.add(h)

    def omega(self, side=RIGHT, pose="neutral"):
        return self.fix(Omega(pose).scale(0.6).to_corner(DOWN + side, buff=0.35))

    def say_om(self, txt, om, side=LEFT):
        return self.fix(bubble(txt, om, side=side, font_size=22))

    def hush(self, secs):
        # a silent audio track, so that silent scenes can be joined with narrated ones
        p = os.path.join(D, "audio", "silence_%d.wav" % int(secs))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if not os.path.exists(p):
            sf.write(p, np.zeros(int(24000 * secs), dtype=np.float32), 24000)
        self.add_sound(p)

    # ------------------------------------------------------------ title card
    def sc00_title(self):
        self.view(0, -90)
        self.hush(5)
        a = self.fix(Text("Seeing machine learning in 3D", font_size=46, color=GLD).shift(UP * 1.1))
        om = self.fix(Omega("happy").scale(0.9).shift(DOWN * 1.2))
        self.play(FadeIn(a), FadeIn(om), run_time=1.5)
        self.wait(1)
        self.play(om.to_pose("curious"))
        self.wait(1.5)

    # ------------------------------------------------------------ word embeddings
    def sc01_embed(self):
        self.view(70, -75, 0.95)
        self.title("Words as arrows (illustrative directions)")
        floor = VGroup()
        for v in np.arange(-4, 4.1, 1.0):
            floor.add(Line([v, -3, -1.6], [v, 3, -1.6], color=GREY_D, stroke_width=1),
                      Line([-4, v * 0.75, -1.6], [4, v * 0.75, -1.6], color=GREY_D, stroke_width=1))
        o = np.array([0, 0, -1.6])
        P = {"man": np.array([2.6, -0.6, 0.2]), "woman": np.array([2.0, 1.4, -0.5]),
             "king": np.array([-1.7, -0.8, 1.4]), "queen": np.array([-2.3, 1.2, 0.7])}
        col = {"man": BLUEc, "woman": REDc, "king": "#3A8FD0", "queen": "#E8864A"}
        ar = {k: Arrow3D(o, p, color=col[k], thickness=0.025, height=0.28, base_radius=0.09, resolution=8) for k, p in P.items()}
        off = {"man": 0.4, "woman": -0.45, "king": 0.45, "queen": -0.45}
        lab = {k: self.face(Text(k, font_size=30, color=col[k]).move_to(P[k] + np.array([0, 0, off[k]]))) for k in P}
        gap1 = Arrow3D(P["man"], P["woman"], color=GLD, thickness=0.035, height=0.25, base_radius=0.1, resolution=8)
        gap2 = gap1.copy().shift(P["king"] - P["man"])
        eq = self.fix(MathTex(r"E(\text{king}) + E(\text{woman}) - E(\text{man}) \approx E(\text{queen})",
                              font_size=34).to_edge(UP, buff=1.0))
        om = self.omega()
        b1 = self.say_om("Can a direction mean something?", om)
        b2 = self.say_om("...kind of.", om)
        self.nar("A language model stores every word as an arrow in a space with thousands of directions. "
                 "Here we keep just three of them. "
                 "Look at the step that takes man to woman. "
                 "Pick up that same step and attach it to king. "
                 "It lands close to queen. "
                 "So can a direction really carry a meaning? "
                 "Kind of: real embeddings are noisier, and the match is only approximate.",
                 [Create(floor), FadeIn(ar["man"], ar["king"], ar["woman"]), FadeIn(lab["man"], lab["king"], lab["woman"])],
                 self.go(4.0, 68, -45, 0.95),
                 [Create(gap1), FadeIn(om)],
                 [cont(TransformFromCopy(gap1, gap2), 2.5)] + self.go(3.0, 75, -105, 0.95),
                 [FadeIn(ar["queen"]), FadeIn(lab["queen"]), FadeIn(eq)],
                 [om.to_pose("curious"), FadeIn(b1)],
                 [om.to_pose("doubtful"), ReplacementTransform(b1, b2)] + self.go(4.0, 65, -110, 0.95))

    # ------------------------------------------------------------ transformer stack
    def sc02_stack(self):
        self.view(82, -103, 0.9, center=0.9)
        self.title("Inside a transformer: a stack of layers")
        words = ["The", "cat", "sat", "on", "the", "warm"]
        R = np.random.RandomState(7)
        xs = [-4.2 + 1.25 * i for i in range(len(words))]
        up = lambda m: m.rotate(PI / 2, axis=RIGHT)
        def slab(y):
            return Prism([7.9, 0.35, 3.4], fill_color="#2b303b", fill_opacity=0.9, stroke_width=1,
                         stroke_color=GREY_D).move_to([-1.05, y, -0.5])
        slabs = [slab(1.6 * i) for i in range(5)]
        toks = VGroup(*[up(Text(w, font_size=28)).move_to([x, -0.25, 1.75]) for w, x in zip(words, xs)])
        def column(x, y):
            g = VGroup(*[up(Text("%.1f" % v, font_size=22)).move_to([x, y - 0.22, 0.7 - 0.48 * j])
                         for j, v in enumerate(R.uniform(0, 9.9, 6))])
            return g
        cols = VGroup(*[column(x, 0) for x in xs])
        glow = up(Rectangle(width=1.05, height=3.1, color=YELLOW, stroke_width=5)).move_to([xs[-1], -0.24, -0.5])
        probs = [("day", 31), ("mat", 22), ("rug", 14), ("sofa", 9), ("roof", 5)]
        bars = VGroup()
        for i, (w, p) in enumerate(probs):
            y = 1.3 - 0.55 * i
            bar = Rectangle(width=p / 22, height=0.32, stroke_width=0).set_fill(interpolate_color(ManimColor(BLUEc), ManimColor(GLD), i / 4), 1)
            bar.move_to([4.6, y, 0], aligned_edge=LEFT)
            bars.add(VGroup(Text(w, font_size=24).next_to(bar, LEFT, buff=0.2), bar,
                            Text("%d%%" % p, font_size=22).next_to(bar, RIGHT, buff=0.15)))
        self.fix(bars)
        note = self.fix(Text("numbers are illustrative", font_size=20, color=GREY_B).to_edge(DOWN, buff=0.25))
        om = self.omega()
        b1 = self.say_om("Why only the last column?", om)
        b2 = self.say_om("It has seen all the others.", om)
        self.nar("The sentence enters as a row of tokens. "
                 "Each token becomes a column of numbers. "
                 "These columns then pass through layer after layer, stacked deep. "
                 "Let us fly around the side to see that depth. "
                 "Back at the front, the model reads just one column, the last one. "
                 "Why only that one? "
                 "Because attention has already let it gather what it needs from the earlier words. "
                 "That column turns into a probability for every possible next word.",
                 FadeIn(toks),
                 [FadeIn(slabs[0]), LaggedStart(*[FadeIn(c) for c in cols], lag_ratio=0.15), FadeIn(note)],
                 [cont(LaggedStart(*[FadeIn(s, shift=IN * 0.4) for s in slabs[1:]], lag_ratio=0.35), 3.0)],
                 self.go(4.5, 72, -148, 0.68),
                 self.go(3.5, 84, -92, 0.9) + [Create(glow), FadeIn(om)],
                 [om.to_pose("curious"), FadeIn(b1)],
                 [om.to_pose("happy"), ReplacementTransform(b1, b2)],
                 [FadeOut(om), FadeOut(b2), cont(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.3) for b in bars], lag_ratio=0.2), 2.5)]
                 + self.go(2.5, 84, -92, 0.78))

    # ------------------------------------------------------------ convolution
    def sc03_conv(self):
        self.view(75, -55, 0.9)
        self.title("Convolution: one small window, reused everywhere")
        N = 8
        img = np.zeros((N, N))
        img[1, 1:7] = 1
        for i in range(2, 7):
            img[i, 7 - i] = 1
        K = np.array([[1, 1, 1], [0, 0, 0], [-1, -1, -1]])
        out = np.array([[(img[r:r + 3, c:c + 3] * K).sum() for c in range(N - 2)] for r in range(N - 2)])
        s = 0.5
        def tile(r, c, n, y, colr, op=0.95):
            q = Square(side_length=s * 0.92, stroke_width=1, stroke_color=GREY_B).set_fill(colr, op)
            q.rotate(PI / 2, axis=RIGHT)
            return q.move_to([(c - (n - 1) / 2) * s, y, ((n - 1) / 2 - r) * s - 0.6])
        pic = VGroup(*[tile(r, c, N, -2.0, WHITE if img[r, c] else "#1c2330") for r in range(N) for c in range(N)])
        def shade(v):
            return interpolate_color(ManimColor("#1c2330"), ManimColor(GLD if v >= 0 else BLUEc), min(abs(v) / 3, 1))
        maps = [VGroup(*[tile(r, c, N - 2, 1.2, shade(out[r, c])) for c in range(N - 2)]) for r in range(N - 2)]
        def window(r, c):
            return VGroup(*[tile(r + i, c + j, N, -2.08, YELLOW, 0.25) for i in range(3) for j in range(3)])
        def rays(r, c):
            corners = [tile(r + i, c + j, N, -2.08, WHITE).get_center() for i, j in ((0, 0), (0, 2), (2, 2), (2, 0))]
            tip = tile(r, c, N - 2, 1.2, WHITE).get_center()
            return VGroup(*[Line(p, tip, color=YELLOW, stroke_width=2) for p in corners])
        win, ray = window(0, 0), rays(0, 0)
        def sweep(rows, secs):
            cells = [(r, c) for r in rows for c in range(N - 2)]
            steps = []
            for r, c in cells:
                steps.append(AnimationGroup(Transform(win, window(r, c)), Transform(ray, rays(r, c)), FadeIn(maps[r][c]),
                                            run_time=secs / len(cells)))
            return cont(Succession(*steps), secs)
        extra = []
        for k, (dy, colr) in enumerate(((2.3, REDc), (3.4, GRNc))):
            extra.append(VGroup(*[tile(r, c, N - 2, dy, colr, 0.15 + 0.65 * ((r * (3 + k) + c * (5 - k)) % 7) / 6)
                                  for r in range(N - 2) for c in range(N - 2)]))
        om = self.omega()
        b1 = self.say_om("It is the same nine weights!", om)
        self.nar("Here is a tiny picture, eight pixels on a side, showing the digit seven. "
                 "Hold a three by three window against it. "
                 "The window multiplies the pixels beneath by its weights and sends one number backward. "
                 "Slide it across, and a second picture builds up behind the first. "
                 "Gold cells mark where this filter found a flat edge, bright above and dark below. "
                 "Notice that the weights never changed while it moved. "
                 "A real layer runs many filters, so it produces a whole stack of these maps.",
                 FadeIn(pic),
                 [FadeIn(win)],
                 [Create(ray), FadeIn(maps[0][0])],
                 [sweep(range(0, 3), 5.0)] + self.go(5.0, 72, -35, 0.9),
                 [sweep(range(3, 6), 5.0)] + self.go(5.0, 74, -25, 0.9),
                 [FadeIn(om), FadeIn(b1), FadeOut(ray), FadeOut(win)],
                 [FadeOut(om), FadeOut(b1), cont(LaggedStart(*[FadeIn(m, shift=IN * 0.5) for m in extra], lag_ratio=0.4), 2.5)]
                 + self.go(3.0, 68, -15, 0.85))

    # ------------------------------------------------------------ attention city
    def sc04_attn(self):
        self.view(52, -75, 0.9)
        self.title("Attention as a city of bars (illustrative scores)")
        words = ["the", "dog", "chased", "its", "tail"]
        n = len(words)
        S = np.array([[3, 1, 0, 0, 1], [2, 3, 1, 0, 0], [0, 3, 2, 0, 2], [1, 4, 1, 2, 1], [0, 1, 2, 3, 2]], dtype=float)
        W = np.exp(S) / np.exp(S).sum(1, keepdims=True)
        pos = lambda r, c: np.array([(c - 2) * 1.0, (2 - r) * 1.0, -1.6])
        def bar(r, c, h, colr):
            return Prism([0.6, 0.6, h], fill_color=colr, fill_opacity=0.9, stroke_width=0.6,
                         stroke_color=WHITE).move_to(pos(r, c) + np.array([0, 0, h / 2]))
        raw = [[bar(r, c, 0.12 + 0.45 * S[r, c], BLUEc) for c in range(n)] for r in range(n)]
        soft = [[bar(r, c, 0.05 + 2.4 * W[r, c], BLUEc) for c in range(n)] for r in range(n)]
        rl = VGroup(*[self.face(Text(w, font_size=26).move_to(pos(r, -1.35))) for r, w in enumerate(words)])
        cl = VGroup(*[self.face(Text(w, font_size=26, color=GREY_B).move_to(pos(n - 0.1, c))) for c, w in enumerate(words)])
        flat = [Transform(raw[r][c], soft[r][c]) for r in range(n) for c in range(n)]
        dim = [raw[r][c].animate.set_fill(opacity=0.12).set_stroke(opacity=0.15) for r in range(n) for c in range(n) if r != 3]
        lit = [raw[3][c].animate.set_fill(GLD, 0.95) for c in range(n)]
        om = self.omega()
        b1 = self.say_om('Who is "its" looking at?', om)
        b2 = self.say_om("Mostly the dog.", om)
        self.nar("Attention compares every word with every other word. "
                 "Each comparison gives a score, drawn here as the height of a bar. "
                 "A softmax then rescales every row, so that its bars add up to one. "
                 "Large scores grow to dominate, and small ones nearly vanish. "
                 "Now keep only one row, the one for the word its. "
                 "Which word is it looking at? "
                 "Mostly at dog, so that is where it takes its information from.",
                 FadeIn(rl, cl),
                 [cont(LaggedStart(*[GrowFromPoint(raw[r][c], pos(r, c)) for r in range(n) for c in range(n)], lag_ratio=0.04), 3.0)],
                 [cont(a, 2.5) for a in flat],
                 self.go(4.0, 62, -68, 0.9),
                 dim + lit,
                 [FadeIn(om), FadeIn(b1), om.to_pose("thinking")],
                 [om.to_pose("happy"), ReplacementTransform(b1, b2)] + self.go(4.0, 70, -72, 0.9))

    # ------------------------------------------------------------ folding space
    def sc05_fold(self):
        self.view(0, -90, 0.95)
        self.title("A ReLU layer folds space")
        R = np.random.RandomState(11)
        X = np.c_[R.uniform(-3, 3, 110), R.uniform(-1.8, 1.8, 110)]
        X = X[np.abs(np.abs(X[:, 0]) - 1.4) > 0.22]
        z0 = -1.5
        flat = lambda x, y: np.array([x, y, z0])
        fold = lambda x, y: np.array([x * 0.45, y, z0 + 0.9 * abs(x)])
        def sheet(f):
            return Surface(lambda x, y: f(x, y), u_range=[-3.2, 3.2], v_range=[-2, 2], resolution=(16, 8), fill_opacity=0.22,
                           stroke_width=0.8, stroke_color=GREY_B, checkerboard_colors=False, fill_color=PUR)
        def pts(f):
            return VGroup(*[Dot3D(f(x, y) + np.array([0, 0, 0.06]), radius=0.08, resolution=(6, 6),
                                  color=BLUEc if abs(x) < 1.4 else REDc) for x, y in X])
        sh, d = sheet(flat), pts(flat)
        cut = Surface(lambda x, y: np.array([x, y, z0 + 0.9 * 1.4]), u_range=[-2.2, 2.2], v_range=[-2.3, 2.3],
                      resolution=(6, 6), fill_opacity=0.3, stroke_width=0.5, stroke_color=GRNc,
                      checkerboard_colors=False, fill_color=GRNc)
        eq = self.fix(MathTex(r"h = |x| = \mathrm{ReLU}(x) + \mathrm{ReLU}(-x)", font_size=34, color=GLD).to_corner(DL, buff=0.5))
        om = self.omega()
        b1 = self.say_om("So the network bent the paper?", om)
        b2 = self.say_om("Then one straight cut works!", om)
        self.nar("Blue points sit in the middle strip, with red points on both sides. "
                 "One straight line cannot keep blue apart from red. "
                 "Picture the page as a sheet of paper. "
                 "Two ReLU units together can take the size of x, which folds the sheet down the middle. "
                 "Both red sides now point upward. "
                 "So the network has bent the paper. "
                 "One flat cut separates the classes, and that is what depth buys: fold first, then cut.",
                 [FadeIn(sh), FadeIn(d)],
                 [FadeIn(om), om.to_pose("thinking")],
                 self.go(3.5, 70, -65, 0.95),
                 [cont(Transform(sh, sheet(fold)), 3.5), cont(Transform(d, pts(fold)), 3.5), FadeIn(eq)],
                 self.go(4.0, 82, -88, 0.95),
                 [om.to_pose("surprised"), FadeIn(b1)],
                 [FadeIn(cut, shift=OUT), om.to_pose("happy"), ReplacementTransform(b1, b2)] + self.go(4.0, 72, -55, 0.95))

    # ------------------------------------------------------------ end card
    def sc06_end(self):
        self.view(0, -90)
        self.hush(9)
        a = self.fix(Text("Arrows, stacks, windows, cities and folds", font_size=34, color=GLD).shift(UP * 1.2))
        om = self.fix(Omega("happy").scale(0.9).shift(DOWN * 0.9))
        self.play(FadeIn(a), FadeIn(om), run_time=1.5)
        self.wait(2)
        self.play(om.to_pose("neutral"))
        self.wait(4.5)
