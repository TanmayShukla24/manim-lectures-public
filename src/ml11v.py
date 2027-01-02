"""ML11 remade to the video-kit rules of 2 Jan 2027. Entry point: class ML11V."""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from kit.layout import LayoutMixin
from components.three_d import ThreeD
from components.omega import Omega, bubble

N = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ml11_narration.json"), encoding="utf8"))
F = FadeIn

if os.environ.get("LAYOUT"):
    # the render server draws Text in DejaVu Serif, which is wider than the local default: preview with it
    import manimpango
    manimpango.register_font(os.path.join(os.path.dirname(os.path.abspath(__file__)), "DejaVuSerif.ttf"))
    Text.set_default(font="DejaVu Serif")


from ml11h import *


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

    def tv(self, tr, end, secs=2.0):
        """Move a ValueTracker inside a nar step (never use .animate there)."""
        mem = {}

        def f(m, a):
            mem.setdefault("s", m.get_value())
            m.set_value(mem["s"] + (end - mem["s"]) * a)
        return cont(UpdateFromAlphaFunc(tr, f), secs)
