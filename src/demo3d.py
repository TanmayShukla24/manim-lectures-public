import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *


class Demo3D(ThreeDScene, Lec):
    def construct(self):
        self.setup_lec()
        self.run_scenes("sc")

    # ---- helpers (names must not start with "sc") ----
    def cam(self, phi, theta, zoom=1.0):
        # one animation per camera angle. (tracker.animate cannot be used here: nar builds every step before playing,
        # and all .animate calls on one tracker share a single target, so every move would take the last angle)
        c = self.camera
        def to(tr, end):
            mem = {}
            def f(m, alpha):
                mem.setdefault("s", m.get_value())
                m.set_value(mem["s"] + (end - mem["s"]) * alpha)
            return UpdateFromAlphaFunc(tr, f)
        return [to(c.phi_tracker, phi * DEGREES), to(c.theta_tracker, theta * DEGREES), to(c.zoom_tracker, zoom)]

    def fix(self, m):
        self.camera.add_fixed_in_frame_mobjects(m)
        return m

    def view(self, phi, theta, zoom=1.0):
        self.set_camera_orientation(phi=phi * DEGREES, theta=theta * DEGREES, zoom=zoom)

    def title(self, txt):
        h = self.fix(self.head(txt))
        self.add(h)
        return h

    def dot(self, p, col, r=0.07):
        return Dot3D(p, radius=r, color=col, resolution=(6, 6))

    def axes3(self, h=2.2):
        return ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], z_range=[-h, h, 1], x_length=6, y_length=6,
                          z_length=2 * h, axis_config={"stroke_color": GREY_D, "include_tip": False})

    # ------------------------------------------------------------ title card
    def sc00_title(self):
        self.view(0, -90)
        a = self.fix(Text("Seeing it in 3D", font_size=54, color=GLD).shift(UP * 0.4))
        b = self.fix(Text("projection, descent, lifting", font_size=28, color=GREY_B).shift(DOWN * 0.5))
        self.play(FadeIn(a), FadeIn(b), run_time=1.5)
        self.wait(3)

    # ------------------------------------------------------------ PCA
    def sc01_pca(self):
        self.view(75, -60)
        self.title("PCA: finding the flat sheet inside the data")
        R = np.random.RandomState(4)
        u1 = np.array([1.0, 0.25, 0.45]); u1 /= np.linalg.norm(u1)
        u2 = np.array([-0.3, 1.0, 0.55]); u2 -= u1 * (u1 @ u2); u2 /= np.linalg.norm(u2)
        n = np.cross(u1, u2)
        P = np.outer(R.normal(size=70) * 1.25, u1) + np.outer(R.normal(size=70) * 0.85, u2) + np.outer(R.normal(size=70) * 0.16, n)
        P -= P.mean(0)
        v = np.linalg.svd(P)[2]
        e1, e2, n = v[0], v[1], v[2]
        if n[2] < 0:
            n = -n
        Q = P - np.outer(P @ n, n)
        ax = self.axes3()
        dots = VGroup(*[self.dot(p, BLUEc) for p in P])
        proj = VGroup(*[self.dot(q, GLD) for q in Q])
        legs = VGroup(*[Line(p, q, color=REDc, stroke_width=2) for p, q in zip(P, Q)])
        plane = Surface(lambda a, b: a * e1 + b * e2, u_range=[-2.8, 2.8], v_range=[-1.8, 1.8], resolution=(10, 7),
                        fill_opacity=0.25, stroke_width=0.5, stroke_color=GRNc, checkerboard_colors=False, fill_color=GRNc)
        th = np.degrees(np.arctan2(n[1], n[0])); ph = np.degrees(np.arccos(n[2]))
        d = np.cross(n, OUT); d /= np.linalg.norm(d)      # lies inside the sheet: looking along it shows it edge on
        eth = np.degrees(np.arctan2(d[1], d[0]))
        self.set_camera_orientation(zoom=0.95)
        self.nar("This is a cloud of data with three features. "
                 "Turn it around, and something shows: the points hug a flat sheet. "
                 "Principal component analysis finds that sheet, the plane that keeps as much spread as possible. "
                 "Each point then drops straight onto it. "
                 "Look at the sheet face on, and three features have become two.",
                 [Create(ax), FadeIn(dots)],
                 [cont(a, 4.0) for a in self.cam(90, eth, 0.95)],
                 FadeIn(plane),
                 [cont(Transform(dots, proj), 2.5), FadeIn(legs)],
                 [cont(a, 3.5) for a in self.cam(ph, th, 0.95)] + [FadeOut(legs), FadeOut(ax)])

    # ------------------------------------------------------------ gradient descent
    def sc02_descent(self):
        self.view(68, -55, 0.85)
        self.title("Gradient descent on a loss surface")
        f = lambda x, y: 0.12 * x * x + 0.55 * y * y
        P3 = lambda x, y, lift=0.0: np.array([x, y, f(x, y) - 2.1 + lift])
        surf = Surface(lambda x, y: P3(x, y), u_range=[-3, 3], v_range=[-2.2, 2.2], resolution=(24, 18),
                       fill_opacity=0.35, stroke_width=0.6, stroke_color=BLUEc, checkerboard_colors=False, fill_color=BLUEc)
        rings = VGroup(*[ParametricFunction(
            lambda t, L=L: P3(np.sqrt(L / 0.12) * np.cos(t), np.sqrt(L / 0.55) * np.sin(t), 0.02),
            t_range=[0, TAU, TAU / 80], color=WHITE, stroke_width=2.5) for L in (0.08, 0.3, 0.65, 1.05)])
        pts = [np.array([-2.8, 1.75])]
        for _ in range(11):
            p = pts[-1]
            pts.append(p - 1.6 * np.array([0.24 * p[0], 1.1 * p[1]]))
        fine = []
        for a, b in zip(pts[:-1], pts[1:]):
            fine += [P3(*(a + (b - a) * t), lift=0.08) for t in np.linspace(0, 1, 12)]
        first = VMobject(color=GLD, stroke_width=6).set_points_as_corners(fine[:12])
        rest = VMobject(color=GLD, stroke_width=5).set_points_as_corners(fine[11:])
        ball = self.dot(fine[0], REDc, 0.13)
        goal = self.dot(P3(0, 0, 0.05), GRNc, 0.11)
        eq = self.fix(MathTex(r"w \leftarrow w - \eta\,\nabla L(w)", font_size=40, color=WHITE).to_corner(DL, buff=0.5))
        self.nar("Here is the loss of a model with two weights, drawn as a surface. "
                 "Height is the error, and we want the lowest point. "
                 "Gradient descent takes a step downhill, along the steepest direction. "
                 "In a narrow valley it zigzags from wall to wall, while creeping along the floor. "
                 "Seen from straight above, the surface becomes a contour map, and the zigzag is obvious.",
                 cont(Create(surf), 2.5),
                 [FadeIn(ball), FadeIn(goal)],
                 [Create(first), MoveAlongPath(ball, first), FadeIn(eq)],
                 [cont(Create(rest, rate_func=linear), 5.0), cont(MoveAlongPath(ball, rest, rate_func=linear), 5.0)],
                 [cont(a, 3.5) for a in self.cam(0, -90, 0.95)] + [FadeIn(rings)])

    # ------------------------------------------------------------ kernel lift
    def sc03_kernel(self):
        self.view(0, -90)
        self.title("The kernel idea: lift the data")
        R = np.random.RandomState(2)
        def ring(n, lo, hi):
            r = np.sqrt(R.uniform(lo * lo, hi * hi, n)); t = R.uniform(0, TAU, n)
            return np.c_[r * np.cos(t), r * np.sin(t)]
        A, B = ring(28, 0, 0.95), ring(42, 1.75, 2.4)
        k = 0.45
        flat = lambda X, c: VGroup(*[self.dot(np.array([x, y, -1.4]), c, 0.08) for x, y in X])
        up = lambda X, c: VGroup(*[self.dot(np.array([x, y, k * (x * x + y * y) - 1.4]), c, 0.08) for x, y in X])
        inner, outer = flat(A, BLUEc), flat(B, REDc)
        cut = k * 1.35 ** 2 - 1.4
        page = Square(side_length=5.6, color=GREY_D, stroke_width=1.5).shift(IN * 1.4)
        line = Line(LEFT * 3, RIGHT * 3, color=WHITE, stroke_width=4).shift(IN * 1.35 + UP * 0.4)
        plane = Surface(lambda x, y: np.array([x, y, cut]), u_range=[-2.5, 2.5], v_range=[-2.5, 2.5], resolution=(10, 10),
                        fill_opacity=0.35, stroke_width=0.5, stroke_color=GRNc, checkerboard_colors=False, fill_color=GRNc)
        circ = Circle(radius=1.35, color=GLD, stroke_width=6).shift(IN * 1.4)
        eq = self.fix(MathTex(r"z = x^2 + y^2", font_size=44, color=GLD).to_corner(DL, buff=0.5))
        self.nar("Here are two classes on a flat page: blue in the middle, red all around. "
                 "No straight line can separate them. "
                 "So tilt the view, and give every point a third coordinate, its squared distance from the center. "
                 "Blue points barely rise, while red points climb high. "
                 "Now a flat plane slides between the two classes. "
                 "Back on the page, the cut made by that plane is a circle. "
                 "A kernel does this lifting without ever computing the new coordinates.",
                 [FadeIn(page), FadeIn(inner), FadeIn(outer)],
                 [Create(line), cont(Rotate(line, PI, about_point=IN * 1.35), 3.0)],
                 [FadeOut(line), FadeIn(eq)] + [cont(a, 3.0) for a in self.cam(72, -60)],
                 [cont(Transform(inner, up(A, BLUEc)), 3.0), cont(Transform(outer, up(B, REDc)), 3.0)],
                 [FadeIn(plane, shift=OUT * 1.5)],
                 [Create(circ)] + [cont(a, 2.0) for a in self.cam(58, -40)],
                 [cont(a, 3.0) for a in self.cam(0, -90)] + [FadeOut(plane)])

    # ------------------------------------------------------------ end card
    def sc04_end(self):
        self.view(0, -90)
        a = self.fix(Text("3D when the third direction carries the idea", font_size=34, color=GLD).shift(UP * 0.5))
        b = self.fix(Text("projection  |  descent  |  lifting", font_size=26, color=GREY_B).shift(DOWN * 0.4))
        self.play(FadeIn(a), FadeIn(b), run_time=1.5)
        self.wait(6.5)
