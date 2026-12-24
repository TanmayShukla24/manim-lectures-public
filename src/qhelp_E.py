import contourpy
from jhelp_b import *

XR = 3.35  # centre of the right hand column


def Tn(s, col=WHITE, fs=23, w=6.4):
    """wrapped plain text for the working column"""
    t = words(s, fs, col, w)
    if t.width > w + 0.3:
        t.scale_to_fit_width(w + 0.3)
    return t


def Mq(s, col=WHITE, fs=32, w=6.6):
    m = MathTex(s, font_size=fs, color=col)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def stack(*mobs, x=XR, top=2.75, buff=0.34, bottom=-3.2):
    """place the items one below the other; tighten the gaps (then shrink) so the column stays above the takeaway line"""
    n = len(mobs)
    room = top - bottom
    total = sum(m.height for m in mobs)
    if total + buff * (n - 1) > room:
        buff = max(0.27, (room - total) / max(1, n - 1))
        if total + buff * (n - 1) > room:
            k = (room - buff * (n - 1)) / total
            for m in mobs:
                m.scale(k)
    y = top
    for m in mobs:
        m.move_to(P2(x, y - m.height / 2))
        y -= m.height + buff
    return mobs


def Q(n, title):
    return ttl("Q%d  " % n + title)


def takeaway(s, y=-3.55, col=GLD):
    t = words(s, 22, col, None)
    if t.width > 13.4:
        t.scale_to_fit_width(13.4)
    return t.move_to(P2(0, y))


def heat_lines(fn, levels, xr, yr, cols=(BLUEc, REDc), w=2.5, n=150):
    """level curves coloured from low to high; keeps the last point so closed loops close"""
    cs = [interpolate_color(ManimColor(cols[0]), ManimColor(cols[1]), i / max(1, len(levels) - 1)) for i in range(len(levels))]
    xs, ys = np.linspace(xr[0], xr[1], n), np.linspace(yr[0], yr[1], n)
    Xg, Yg = np.meshgrid(xs, ys)
    gen = contourpy.contour_generator(xs, ys, fn(Xg, Yg))
    g = VGroup()
    for lv, col in zip(levels, cs):
        for line in gen.lines(lv):
            if len(line) < 4:
                continue
            sel = line[::2] if len(line) > 12 else line
            if not np.allclose(sel[-1], line[-1]):
                sel = np.vstack([sel, line[-1]])
            m = VMobject(stroke_width=w, color=col)
            m.set_points_smoothly([np.array([x, y, 0.0]) for x, y in sel])
            g.add(m)
    return g
