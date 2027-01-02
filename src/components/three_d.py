"""Helpers for 3D scenes. Use as:  class MyVideo(LayoutMixin, ThreeD, ThreeDScene, Lec)  (see templates/scene_template_3d.py).
Method names do not start with "sc", so run_scenes ignores them."""
import os
from manim import *
import numpy as np
import soundfile as sf
from common import D, cont


class ThreeD:
    def view(self, phi, theta, zoom=1.0, center=ORIGIN):
        """Set the camera at once (start of a scene). center shifts the view: content moves the opposite way."""
        self.set_camera_orientation(phi=phi * DEGREES, theta=theta * DEGREES, zoom=zoom,
                                    frame_center=np.array(center, dtype=float))

    def go(self, secs, phi, theta, zoom=1.0):
        """A list of animations that moves the camera; use as a nar step, or add to one with +.
        Do not use camera trackers' .animate inside nar: all steps are built before any plays, the
        .animate calls share one target, and every move ends up at the last angle (or does nothing)."""
        c = self.camera

        def to(tr, end):
            mem = {}

            def f(m, alpha):
                mem.setdefault("s", m.get_value())
                m.set_value(mem["s"] + (end - mem["s"]) * alpha)
            return cont(UpdateFromAlphaFunc(tr, f), secs)
        return [to(c.phi_tracker, phi * DEGREES), to(c.theta_tracker, theta * DEGREES), to(c.zoom_tracker, zoom)]

    def fix(self, m):
        """Keep m flat on the screen (titles, equations, narrator, legends). Does not add it."""
        self.camera.add_fixed_in_frame_mobjects(m)
        self.remove(m)
        return m

    def face(self, m):
        """A label that sits in 3D space but always faces the viewer. Position it first."""
        self.camera.add_fixed_orientation_mobjects(m)
        self.remove(m)
        return m

    def hush(self, secs):
        """Silent audio for a scene with no narration (title, end card). Without it a render chunk made only
        of silent scenes has no audio stream and the final merge fails."""
        p = os.path.join(D, "audio", "silence_%d.wav" % int(secs))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if not os.path.exists(p):
            sf.write(p, np.zeros(int(24000 * secs), dtype=np.float32), 24000)
        self.add_sound(p)
