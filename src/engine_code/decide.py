import bisect


def alert_threshold(c_miss, c_alarm):
    return c_alarm / (c_alarm + c_miss)


def expected_costs(p, c_miss, c_alarm, c_call, r):
    ignore = p * c_miss
    alert = (1.0 - p) * c_alarm
    ask = c_call + p * (1.0 - r) * c_miss + (1.0 - p) * (1.0 - r) * c_alarm
    return ignore, alert, ask


def ask_band(c_miss, c_alarm, c_call, r):
    lo = (c_call + (1.0 - r) * c_alarm) / (r * c_miss + (1.0 - r) * c_alarm)
    hi = (r * c_alarm - c_call) / ((1.0 - r) * c_miss + r * c_alarm)
    if hi <= lo:
        return None
    return lo, hi


def choose(p, band, threshold):
    if band is None:
        if p >= threshold:
            return "alert"
        return "ignore"
    lo, hi = band
    if p < lo:
        return "ignore"
    if p < hi:
        return "ask"
    return "alert"


class Sweep:
    def __init__(self, ps, ys, us):
        order = sorted(range(len(ps)), key=lambda i: ps[i])
        self.n = len(ps)
        self.sp = [ps[i] for i in order]
        self.sy = [bool(ys[i]) for i in order]
        self.su = [us[i] for i in order]
        self.bad_cum = [0]
        for y in self.sy:
            self.bad_cum.append(self.bad_cum[-1] + (1 if y else 0))
        self.bad = self.bad_cum[-1]
        self.good = self.n - self.bad
        self.helper_cache = {}

    def prepare(self, r):
        if r in self.helper_cache:
            return self.helper_cache[r]
        wb = [0]
        wg = [0]
        for k in range(self.n):
            wrong = self.su[k] >= r
            wb.append(wb[-1] + (1 if (wrong and self.sy[k]) else 0))
            wg.append(wg[-1] + (1 if (wrong and not self.sy[k]) else 0))
        self.helper_cache[r] = (wb, wg)
        return wb, wg

    def single(self, t, c_miss, c_alarm):
        k = bisect.bisect_left(self.sp, t)
        missed = self.bad_cum[k]
        caught = self.bad - missed
        raised = self.good - (k - missed)
        return {"caught": caught, "raised": raised, "missed": missed, "asked": 0, "cost": c_miss * missed + c_alarm * raised}

    def band(self, lo, hi, c_miss, c_alarm, c_call, r):
        wb, wg = self.prepare(r)
        k1 = bisect.bisect_left(self.sp, lo)
        k2 = max(k1, bisect.bisect_left(self.sp, hi))
        missed = self.bad_cum[k1]
        asked = k2 - k1
        bad_in = self.bad_cum[k2] - self.bad_cum[k1]
        good_in = asked - bad_in
        wrong_bad = wb[k2] - wb[k1]
        wrong_good = wg[k2] - wg[k1]
        caught = (bad_in - wrong_bad) + (self.bad - self.bad_cum[k2])
        missed += wrong_bad
        raised = wrong_good + (self.good - (k2 - self.bad_cum[k2]))
        cost = c_miss * missed + c_alarm * raised + c_call * asked
        return {"caught": caught, "raised": raised, "missed": missed, "asked": asked, "cost": cost}
