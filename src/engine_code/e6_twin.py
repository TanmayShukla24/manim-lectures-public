import math

from e6_engine import merge_config


class ExactEngine:
    def __init__(self, cfg=None, helper=None):
        c = merge_config(cfg)
        self.cfg = c
        self.helper = helper
        self.nb = int(math.ceil(c["width"] / c["bucket"])) + 1
        self.span = int(math.ceil(c["width"] / c["bucket"]))
        self.max_t = float("-inf")
        self.store = []
        self.too_old = 0
        self.minutes = {}
        self.med_log = 3.0
        self.w = [0.0, 0.0, 0.0]
        self.b = 0.0
        self.k = 0
        self.pending = {}
        self.pending_max = 0
        self.evicted = 0
        self.n_seen = 0
        self.dups = 0
        self.late_wm = 0
        self.asked = 0
        self.labels_used = 0
        self.labels_unmatched = 0
        self.pos_labels = 0
        self.alarms = []
        self.ph_reset()
        self.threshold = c["c_alarm"] / (c["c_alarm"] + c["c_miss"])
        r = c["r"]
        self.lo = (c["c_call"] + (1.0 - r) * c["c_alarm"]) / (r * c["c_miss"] + (1.0 - r) * c["c_alarm"])
        self.hi = (r * c["c_alarm"] - c["c_call"]) / ((1.0 - r) * c["c_miss"] + r * c["c_alarm"])

    def ph_reset(self):
        self.ph_n = 0
        self.ph_mean = 0.0
        self.ph_m = 0.0
        self.ph_low = 0.0

    def ph_update(self, x):
        self.ph_n += 1
        self.ph_mean += (x - self.ph_mean) / self.ph_n
        self.ph_m += x - self.ph_mean - self.cfg["ph_delta"]
        if self.ph_m < self.ph_low:
            self.ph_low = self.ph_m
        return self.ph_m - self.ph_low > self.cfg["ph_lambda"]

    def weights(self):
        return self.w + [self.b]

    def key_of(self, t):
        return int(t // self.cfg["bucket"])

    def window_keys(self):
        kmax = int(self.max_t // self.cfg["bucket"])
        return kmax - self.span + 1, kmax

    def in_window(self):
        kmin, kmax = self.window_keys()
        out = []
        for rec in self.store:
            if kmin <= rec[0] <= kmax:
                out.append(rec)
        return out

    def prob(self, x):
        z = self.b
        for i in range(3):
            z += self.w[i] * x[i]
        if z > 35.0:
            z = 35.0
        if z < -35.0:
            z = -35.0
        return 1.0 / (1.0 + math.exp(-z))

    def choose(self, p):
        if p < self.lo:
            return "ignore"
        if p < self.hi:
            return "ask"
        return "alert"

    def process(self, e):
        c = self.cfg
        self.n_seen += 1
        t = e["event_time"]
        if t > self.max_t:
            self.max_t = t
        k = self.key_of(t)
        kmax = self.key_of(self.max_t)
        accepted = not (k <= kmax - self.nb)
        if not accepted:
            self.too_old += 1
        if t < self.max_t - c["tumble_lateness"]:
            self.late_wm += 1
        window = self.in_window()
        for rec in window:
            if rec[1] == e["id"]:
                self.dups += 1
                return ("duplicate", False, 0.0, None)
        count = 0
        for rec in window:
            if rec[2] == e["user"]:
                count += 1
        if accepted:
            self.store.append((k, e["id"], e["user"], e["amount"]))
        kmin, kmax = self.window_keys()
        keep = []
        for rec in self.store:
            if rec[0] > kmax - self.nb:
                keep.append(rec)
        self.store = keep
        m = int(t // c["tumble_width"])
        self.minutes[m] = self.minutes.get(m, 0.0) + e["amount"]
        x = [1.0, math.log(e["amount"]) - self.med_log, math.log1p(count)]
        raw = self.prob(x)
        w = c["w_pos"]
        pc = raw / (raw + w * (1.0 - raw))
        action = self.choose(pc)
        final = False
        if action == "alert":
            final = True
        elif action == "ask":
            self.asked += 1
            if self.helper is not None:
                final = bool(self.helper(e["id"]))
        self.pending[e["id"]] = (x, action == "ignore", pc)
        if len(self.pending) > c["max_pending"]:
            oldest = None
            for key in self.pending:
                oldest = key
                break
            del self.pending[oldest]
            self.evicted += 1
        if len(self.pending) > self.pending_max:
            self.pending_max = len(self.pending)
        if self.n_seen % c["refresh"] == 0:
            vals = sorted(rec[3] for rec in self.in_window())
            if vals:
                self.med_log = math.log(vals[int(0.5 * (len(vals) - 1))])
        return (action, final, pc, x)

    def label(self, eid, y):
        entry = self.pending.pop(eid, None)
        if entry is None:
            self.labels_unmatched += 1
            return
        x, ignored, pc = entry
        self.labels_used += 1
        target = 1 if y else 0
        p = self.prob(x)
        wt = self.cfg["w_pos"] if target == 1 else 1.0
        self.k += 1
        step = self.cfg["eta"] / (1.0 + self.k / self.cfg["decay_T"])
        if step < self.cfg["floor"]:
            step = self.cfg["floor"]
        g = (p - target) * wt
        for i in range(3):
            self.w[i] -= step * g * x[i]
        self.b -= step * g
        if self.cfg["drift"] and y:
            self.pos_labels += 1
            if self.pos_labels > self.cfg["drift_warm_pos"]:
                if self.ph_update(1.0 if ignored else 0.0):
                    self.alarms.append(self.n_seen)
                    self.ph_reset()
                    self.k = 0

    def finish(self):
        pass

    def window_totals(self):
        return sorted(self.minutes.items())

    def stats(self):
        return {"n_seen": self.n_seen, "duplicates": self.dups, "too_old": self.too_old,
                "late_after_watermark": self.late_wm, "tumble_late": 0,
                "asked": self.asked, "labels_used": self.labels_used, "labels_unmatched": self.labels_unmatched,
                "pending_max": self.pending_max, "evicted": self.evicted,
                "drift_alarms": len(self.alarms), "alarm_positions": list(self.alarms),
                "windows_emitted": len(self.minutes)}
