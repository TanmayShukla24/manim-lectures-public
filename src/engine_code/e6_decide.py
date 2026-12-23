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
