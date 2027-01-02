"""Omega for videos 3.0 to 3.3. Use after `from a3h import *`: class D30(Om).
ask(...) and hush() are narration steps; Omega sits in the bottom right corner unless told otherwise."""
from a3h import *
from omega import Omega
from dsa_up_l import side_bubble


class Om(DS):
    _om = None

    def ask(self, text, pose="curious", x=6.35, y=-3.2, side=-1):
        def f():
            om = Omega(pose).scale(0.40).move_to(P2(x, y))
            b = side_bubble(text, om, fs=22, side=side)
            self._om = (om, b)
            return [FadeIn(om), FadeIn(b)]
        return f

    def hush(self):
        def f():
            if self._om is None:
                return [Wait(0.1)]
            om, b = self._om
            self._om = None
            return [FadeOut(om), FadeOut(b)]
        return f
