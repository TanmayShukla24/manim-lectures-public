import math
import pickle
import time
from collections import deque

from e6_seedhash import slot
from e6_countmin import CountMin
from e6_bloom import Bloom
from e6_ddsketch import DDSketch
from e6_sketchring import SketchRing
from e6_windows import TumblingWindows
from e6_learner import SettledLogReg
from e6_drift import PageHinkley
from e6_decide import alert_threshold, ask_band, choose
from e6_calib import prior_correct

DEFAULTS = {
    "width": 60.0, "bucket": 5.0,
    "cm_w": 1024, "cm_d": 3, "cm_seed": 11,
    "bloom_m": 2048, "bloom_k": 7, "bloom_seed": 13,
    "dd_alpha": 0.01, "refresh": 500,
    "tumble_width": 60.0, "tumble_lateness": 31.0, "windows_kept": 200,
    "w_pos": 10.0, "eta": 0.02, "decay_T": 5000.0, "floor": 0.0005,
    "c_miss": 100.0, "c_alarm": 5.0, "c_call": 1.0, "r": 0.95,
    "max_pending": 60000,
    "drift": False, "ph_delta": 0.05, "ph_lambda": 4.0, "drift_warm_pos": 50,
}

STAGES = ("ring", "dedupe", "count", "tumble", "features", "model", "decide", "refresh")


class Cell:
    def __init__(self, cfg):
        self.cm = CountMin(cfg["cm_w"], cfg["cm_d"], cfg["cm_seed"])
        self.bloom = Bloom(cfg["bloom_m"], cfg["bloom_k"], cfg["bloom_seed"])
        self.dd = DDSketch(cfg["dd_alpha"])


class MakeCell:
    def __init__(self, cfg):
        self.cfg = cfg

    def __call__(self):
        return Cell(self.cfg)


def merge_config(cfg):
    out = dict(DEFAULTS)
    if cfg:
        out.update(cfg)
    return out


class Engine:
    def __init__(self, cfg=None, helper=None):
        c = merge_config(cfg)
        self.cfg = c
        self.helper = helper
        self.ring = SketchRing(c["width"], c["bucket"], MakeCell(c))
        self.tumble = TumblingWindows(c["tumble_width"], c["tumble_lateness"])
        self.last_emitted = -10 ** 9
        self.out_windows = deque(maxlen=c["windows_kept"])
        self.windows_total = 0
        self.tumble_late = 0
        self.model = SettledLogReg(3, c["eta"], c["w_pos"], 1.0, c["decay_T"], c["floor"])
        self.det = PageHinkley(c["ph_delta"], c["ph_lambda"])
        self.threshold = alert_threshold(c["c_miss"], c["c_alarm"])
        self.band = ask_band(c["c_miss"], c["c_alarm"], c["c_call"], c["r"])
        self.log_med = 3.0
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
        self.timers = None

    def profile(self, on=True):
        self.timers = {s: 0.0 for s in STAGES} if on else None

    def choose(self, p):
        return choose(p, self.band, self.threshold)

    def valid_cells(self):
        kmin, kmax = self.ring.key_range()
        out = []
        for s in range(self.ring.n):
            k = self.ring.key[s]
            if k is not None and kmin <= k <= kmax:
                out.append(self.ring.slots[s])
        return out

    def process(self, e):
        c = self.cfg
        tm = self.timers
        if tm is not None:
            t0 = time.perf_counter()
        self.n_seen += 1
        t = e["event_time"]
        amount = e["amount"]
        user = e["user"]
        eid = e["id"]
        cell = self.ring.slot_for(t)
        if t < self.ring.max_t - c["tumble_lateness"]:
            self.late_wm += 1
        valid = self.valid_cells()
        if tm is not None:
            t1 = time.perf_counter()
            tm["ring"] += t1 - t0
            t0 = t1
        pos = valid[0].bloom.positions(eid) if valid else []
        dup = False
        for cl in valid:
            hit = True
            for p in pos:
                if not (cl.bloom.bits[p >> 3] >> (p & 7)) & 1:
                    hit = False
                    break
            if hit:
                dup = True
                break
        if dup:
            self.dups += 1
            if tm is not None:
                tm["dedupe"] += time.perf_counter() - t0
            return ("duplicate", False, 0.0, None)
        if cell is not None:
            for p in pos:
                cell.bloom.bits[p >> 3] |= 1 << (p & 7)
        if tm is not None:
            t1 = time.perf_counter()
            tm["dedupe"] += t1 - t0
            t0 = t1
        d = c["cm_d"]
        w = c["cm_w"]
        base = c["cm_seed"] * 1000
        cs = [slot(user, base + j, w) for j in range(d)]
        count = None
        for j in range(d):
            s = 0
            for cl in valid:
                s += cl.cm.table[j][cs[j]]
            if count is None or s < count:
                count = s
        if cell is not None:
            for j in range(d):
                cell.cm.table[j][cs[j]] += 1
            cell.cm.total += 1
            cell.dd.add(amount)
        if tm is not None:
            t1 = time.perf_counter()
            tm["count"] += t1 - t0
            t0 = t1
        j = int(t // c["tumble_width"])
        if j <= self.last_emitted:
            self.tumble_late += 1
        else:
            self.tumble.add(t, amount)
            if self.tumble.emitted:
                for k in sorted(self.tumble.emitted):
                    self.out_windows.append((k, self.tumble.emitted[k]))
                    self.windows_total += 1
                    if k > self.last_emitted:
                        self.last_emitted = k
                self.tumble.emitted = {}
        if tm is not None:
            t1 = time.perf_counter()
            tm["tumble"] += t1 - t0
            t0 = t1
        x = [1.0, math.log(amount) - self.log_med, math.log1p(count)]
        if tm is not None:
            t1 = time.perf_counter()
            tm["features"] += t1 - t0
            t0 = t1
        raw = self.model.prob(x)
        if tm is not None:
            t1 = time.perf_counter()
            tm["model"] += t1 - t0
            t0 = t1
        pc = prior_correct(raw, c["w_pos"])
        action = choose(pc, self.band, self.threshold)
        final = False
        if action == "alert":
            final = True
        elif action == "ask":
            self.asked += 1
            if self.helper is not None:
                final = bool(self.helper(eid))
        self.pending[eid] = (x, action == "ignore", pc)
        if len(self.pending) > c["max_pending"]:
            del self.pending[next(iter(self.pending))]
            self.evicted += 1
        if len(self.pending) > self.pending_max:
            self.pending_max = len(self.pending)
        if tm is not None:
            t1 = time.perf_counter()
            tm["decide"] += t1 - t0
            t0 = t1
        if self.n_seen % c["refresh"] == 0:
            self.refresh_median()
        if tm is not None:
            tm["refresh"] += time.perf_counter() - t0
        return (action, final, pc, x)

    def refresh_median(self):
        merged = DDSketch(self.cfg["dd_alpha"])
        for cl in self.valid_cells():
            merged.merge(cl.dd)
        if merged.n > 0:
            self.log_med = math.log(merged.quantile(0.5))

    def label(self, eid, y):
        entry = self.pending.pop(eid, None)
        if entry is None:
            self.labels_unmatched += 1
            return
        x, ignored, pc = entry
        self.labels_used += 1
        self.model.update(x, 1 if y else 0)
        if self.cfg["drift"] and y:
            self.pos_labels += 1
            if self.pos_labels > self.cfg["drift_warm_pos"]:
                if self.det.update(1.0 if ignored else 0.0):
                    self.alarms.append(self.n_seen)
                    self.det.reset()
                    self.model.restart(False)

    def finish(self):
        for k in sorted(self.tumble.open):
            self.out_windows.append((k, self.tumble.open[k]))
            self.windows_total += 1
        self.tumble.open = {}

    def window_totals(self):
        return sorted(self.out_windows)

    def stats(self):
        return {"n_seen": self.n_seen, "duplicates": self.dups, "too_old": self.ring.too_old,
                "late_after_watermark": self.late_wm, "tumble_late": self.tumble_late,
                "asked": self.asked, "labels_used": self.labels_used, "labels_unmatched": self.labels_unmatched,
                "pending_max": self.pending_max, "evicted": self.evicted,
                "drift_alarms": len(self.alarms), "alarm_positions": list(self.alarms),
                "windows_emitted": self.windows_total}

    def snapshot(self):
        state = dict(self.__dict__)
        state["helper"] = None
        state["timers"] = None
        return pickle.dumps(state, protocol=pickle.HIGHEST_PROTOCOL)

    @classmethod
    def restore(cls, blob, helper=None):
        obj = cls.__new__(cls)
        obj.__dict__.update(pickle.loads(blob))
        obj.helper = helper
        return obj
