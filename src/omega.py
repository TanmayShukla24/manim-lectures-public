"""Omega: the narrator character (a living capital omega). Original design for Tanmay's videos.

    from omega import Omega, bubble
    om = Omega("neutral").scale(0.8).to_corner(DR)
    self.play(om.to_pose("curious"))          # same size and place, new expression
    b = bubble("...kind of", om, side=LEFT)   # speech bubble with a tail to Omega
Poses: neutral, curious, thinking, surprised, happy, doubtful. look=(x, y) aims the pupils (-1..1).
Every pose has the same parts, so Transform between poses is clean. In a ThreeDScene, call
self.camera.add_fixed_in_frame_mobjects(om) before adding it.
Keep Omega and bubbles off the content being explained (see KIT.md); mark unlabelled key objects with
obj.important = True so the layout checker is strict about them.
"""
from manim import *
import numpy as np

BODY, SHADE = "#9B7EDE", "#6F56AD"
#        left arm hand, right arm hand, mouth (curve, openness), brows (left, right height), look, eye size
POSES = {
    "neutral":   ((-1.45, -0.35), (1.45, -0.35), (0.04, 0.0), (0.0, 0.0), (0.0, 0.0), 1.0),
    "curious":   ((-1.45, -0.35), (1.30, 0.75), (0.02, 0.03), (0.0, 0.14), (-0.7, 0.4), 1.08),
    "thinking":  ((-1.45, -0.35), (1.00, 0.95), (-0.03, 0.0), (-0.03, 0.10), (-0.4, 0.9), 0.95),
    "surprised": ((-1.55, 0.55), (1.55, 0.55), (0.0, 0.13), (0.15, 0.15), (0.0, 0.0), 1.22),
    "happy":     ((-1.50, 0.35), (1.50, 0.35), (0.08, 0.03), (0.06, 0.06), (0.0, 0.1), 1.0),
    "doubtful":  ((-1.30, -0.80), (1.45, 0.20), (-0.08, 0.0), (-0.10, 0.10), (-0.9, 0.0), 0.92),
}


def _p(x, y):
    return np.array([x, y, 0.0])


def _body():
    """Outline of a capital omega: a thick open ring standing on two feet."""
    a0, a1 = -62 * DEGREES, 242 * DEGREES
    t = np.linspace(a0, a1, 60)
    outer = [_p(1.05 * np.cos(u), 1.05 * np.sin(u)) for u in t]
    inner = [_p(0.60 * np.cos(u), 0.58 * np.sin(u)) for u in t]
    right_foot = [_p(1.15, -1.22), _p(1.15, -1.55), _p(0.16, -1.55), _p(0.16, -1.15)]
    left_foot = [_p(-0.16, -1.15), _p(-0.16, -1.55), _p(-1.15, -1.55), _p(-1.15, -1.22)]
    pts = outer[::-1] + right_foot + inner + left_foot
    m = VMobject().set_points_as_corners(pts + [pts[0]])
    return m.set_fill(BODY, 1).set_stroke(SHADE, 3)


def _arm(side, hand):
    s = _p(0.96 * side, -0.02)
    h = _p(*hand)
    mid = (s + h) / 2 + _p(0.28 * side, -0.22)
    arm = CubicBezier(s, mid, mid, h).set_stroke(BODY, 15).set_fill(opacity=0)
    return VGroup(arm, Dot(h, radius=0.12, color=BODY))


class Omega(VGroup):
    def __init__(self, pose="neutral", look=None, **kw):
        super().__init__(**kw)
        self.is_narrator = True   # the layout checker reports anything Omega or a bubble hides
        lh, rh, (curve, opened), (bl, br), lk, size = POSES[pose]
        lk = np.array(look if look is not None else lk, dtype=float)
        eyes, brows = VGroup(), VGroup()
        for side, lift in ((-1, bl), (1, br)):
            c = _p(0.34 * side, 1.03)
            white = Circle(radius=0.27 * size).move_to(c).set_fill(WHITE, 1).set_stroke(SHADE, 2)
            d = _p(*lk) * 0.11
            pupil = Dot(c + d, radius=0.12, color=BLACK)
            glint = Dot(c + d + _p(0.04, 0.045), radius=0.035, color=WHITE)
            eyes.add(VGroup(white, pupil, glint))
            y = 1.03 + 0.38 * size + lift
            brows.add(Line(c * [1, 0, 0] + _p(-0.18, y - 0.02 * side), c * [1, 0, 0] + _p(0.18, y + 0.02 * side))
                      .set_stroke(SHADE, 7))
        w, y = 0.20, 0.69
        top = CubicBezier(_p(-w, y), _p(-w / 2, y - curve + opened), _p(w / 2, y - curve + opened), _p(w, y))
        bot = CubicBezier(_p(w, y), _p(w / 2, y - curve - opened), _p(-w / 2, y - curve - opened), _p(-w, y))
        mouth = VMobject().append_points(top.points).append_points(bot.points)
        mouth.set_stroke(BLACK, 5).set_fill(BLACK, 1 if opened > 0.05 else 0)
        self.body = _body()
        self.add(_arm(-1, lh), _arm(1, rh), self.body, eyes, brows, mouth)

    def to_pose(self, pose, look=None, run_time=1.0):
        new = Omega(pose, look)
        new.scale(self.body.height / new.body.height)
        new.shift(self.body.get_center() - new.body.get_center())
        return Transform(self, new, run_time=run_time)


def bubble(text, who, side=LEFT, font_size=28):
    """Speech bubble above `who`, leaning towards `side` (LEFT or RIGHT)."""
    t = Text(text, font_size=font_size, color=WHITE)
    e = Ellipse(width=t.width + 1.0, height=t.height + 0.75).set_stroke(WHITE, 3).set_fill("#0d1117", 0.92)
    g = VGroup(e, t)
    g.next_to(who, UP, buff=0.45).shift(side * (g.width * 0.38))
    limit = config.frame_width / 2 - 0.15   # never let the bubble leave the frame
    g.shift(LEFT * max(0, g.get_right()[0] - limit) + RIGHT * max(0, -limit - g.get_left()[0]))
    end = who.get_top() + side * 0.35 + UP * 0.05
    base = e.get_bottom() - side * (e.width * 0.18) + UP * 0.08
    tail = VMobject().set_points_as_corners([base + LEFT * 0.17, end, base + RIGHT * 0.17])
    tail.set_stroke(WHITE, 3).set_fill("#0d1117", 0.92)
    out = VGroup(e, tail, t)
    out.is_narrator = True
    return out
