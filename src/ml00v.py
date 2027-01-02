"""ML00 remade to the video-kit rules of 2 Jan 2027. Entry point: class ML00V."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from kit.layout import LayoutMixin
from components.three_d import ThreeD
from components.omega import Omega, bubble

N = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ml00_narration.json"), encoding="utf8"))
F = FadeIn


def fitw(m, w):
    m.scale_to_fit_width(min(m.width, w))
    return m


def ell(c0, A, level, sc, col, w=3):
    ev, Q = np.linalg.eigh(A)
    pts = []
    for t in np.linspace(0, TAU, 120):
        v = np.sqrt(level) * (Q @ np.array([np.cos(t) / np.sqrt(ev[0]), np.sin(t) / np.sqrt(ev[1])]))
        pts.append(c0 + sc * np.array([v[0], v[1], 0]))
    m = VMobject(color=col, stroke_width=w)
    m.set_points_smoothly(pts + [pts[0]])
    return m


class Base(LayoutMixin, ThreeD, ThreeDScene, Lec):
    def say_n(self, key, *steps):
        """nar with the stored narration; one step per sentence."""
        n = len([p for p in re.split(r"(?<=[.?!])\s+", N[key].strip()) if p])
        if n != len(steps) and os.environ.get("LAYOUT"):
            print("LAYOUT PACING %s has %d sentences and %d steps" % (key, n, len(steps)), flush=True)
        self.nar(N[key], *steps)

    def H(self, txt):
        h = self.fix(self.head(txt))
        self.add(h)
        return h

    def om(self, pose="neutral", corner=DR, size=0.55):
        return self.fix(Omega(pose).scale(size).to_corner(corner, buff=0.3))

    def say_om(self, text, om, side=LEFT):
        return self.fix(bubble(text, om, side=side, font_size=22))

    def clear(self, rt=0.8):
        super().clear(rt)
        self.view(0, -90)
