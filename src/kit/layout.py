import os
from manim import *

FRAME_W = config.frame_width
FRAME_H = config.frame_height
MIN_FONT = 20


def leaves(mobs):
    out = []
    for m in mobs:
        subs = [s for s in m.submobjects if not isinstance(s, (VMobject,)) or s.submobjects]
        if isinstance(m, (Text, Tex, MathTex, MarkupText, Paragraph)):
            out.append(m)
        elif m.submobjects:
            out.extend(leaves(m.submobjects))
        else:
            out.append(m)
    return out


def box(m):
    return (m.get_left()[0], m.get_right()[0], m.get_bottom()[1], m.get_top()[1])


def overlap_area(a, b):
    w = min(a[1], b[1]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[2], b[2])
    if w <= 0 or h <= 0:
        return 0.0
    return w * h


def is_text(m):
    return isinstance(m, (Text, Tex, MathTex, MarkupText, Paragraph))


def audit(mobs, margin=0.1, label=""):
    notes = []
    items = leaves(mobs)
    for m in items:
        if m.width == 0 or m.height == 0:
            continue
        l, r, b, t = box(m)
        if l < -FRAME_W / 2 - 1e-3 or r > FRAME_W / 2 + 1e-3 or b < -FRAME_H / 2 - 1e-3 or t > FRAME_H / 2 + 1e-3:
            notes.append(("OFFSCREEN", describe(m), (round(l, 2), round(r, 2), round(b, 2), round(t, 2))))
        elif l < -FRAME_W / 2 + margin or r > FRAME_W / 2 - margin or b < -FRAME_H / 2 + margin or t > FRAME_H / 2 - margin:
            notes.append(("NEAR EDGE", describe(m), None))
        if isinstance(m, Text) and hasattr(m, "font_size") and m.font_size < MIN_FONT - 0.5:
            notes.append(("SMALL FONT", describe(m), m.font_size))
    texts = [m for m in items if is_text(m) and m.width > 0]
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            a, b = box(texts[i]), box(texts[j])
            ov = overlap_area(a, b)
            if ov > 0:
                small = min(texts[i].width * texts[i].height, texts[j].width * texts[j].height)
                if small > 0 and ov / small > 0.15:
                    notes.append(("TEXT OVERLAP", describe(texts[i]) + " <> " + describe(texts[j]), round(ov / small, 2)))
    return notes


def describe(m):
    try:
        if isinstance(m, Text):
            return "Text:" + m.text[:30]
        if isinstance(m, (Tex, MathTex)):
            return type(m).__name__ + ":" + m.get_tex_string()[:30]
    except Exception:
        pass
    return type(m).__name__


class LayoutMixin:
    def play(self, *args, **kw):
        super().play(*args, **kw)
        if os.environ.get("LAYOUT"):
            self._layout_beat()

    def _layout_beat(self):
        n = getattr(self, "_beat_no", 0) + 1
        self._beat_no = n
        seen = getattr(self, "_seen_notes", set())
        self._seen_notes = seen
        for kind, what, extra in audit(self.mobjects):
            key = (kind, what)
            if key in seen:
                continue
            seen.add(key)
            print("LAYOUT beat %d %s %s %s" % (n, kind, what, "" if extra is None else extra), flush=True)
