import heapq
import random
import sys
import time
from collections import deque

SEEN = ("id", "event_time", "arrival_time", "user", "amount")


def shown(e):
    out = {}
    for k in SEEN:
        out[k] = e[k]
    return out


class Helper:
    def __init__(self, seed, r=0.95):
        self.seed = seed
        self.r = r
        self.truth = {}
        self.calls = 0

    def __call__(self, eid):
        self.calls += 1
        u = random.Random(1000003 * eid + 17 + 7919 * self.seed).random()
        t = self.truth[eid]
        if u < self.r:
            return t
        return not t


def helper_for(seed, r=0.95):
    return Helper(seed, r)


class Runner:
    def __init__(self, engine, delay, timing=False, keep_rows=True, track_seen=True):
        self.keep_rows = keep_rows
        self.track_seen = track_seen
        self.engine = engine
        self.delay = delay
        self.heap = []
        self.seen_ids = set()
        self.rows = []
        self.lat = [] if timing else None
        self.timing = timing
        self.idx = 0

    def run(self, events, probe=None, start_index=0):
        rows = self.rows
        for e in events:
            now = e["arrival_time"]
            eng = self.engine
            while self.heap and self.heap[0][0] <= now:
                rel, o, eid, y = heapq.heappop(self.heap)
                eng.label(eid, y)
            h = eng.helper
            if h is not None and hasattr(h, "truth"):
                h.truth[e["id"]] = e["bad"]
            first = True
            if self.track_seen:
                first = e["id"] not in self.seen_ids
                self.seen_ids.add(e["id"])
            s = shown(e)
            if self.timing:
                t0 = time.perf_counter_ns()
                out = eng.process(s)
                self.lat.append(time.perf_counter_ns() - t0)
            else:
                out = eng.process(s)
            if out[0] != "duplicate" and self.delay is not None:
                heapq.heappush(self.heap, (now + self.delay, self.idx, e["id"], e["bad"]))
            if self.keep_rows:
                rows.append({"id": e["id"], "action": out[0], "final": out[1], "p": out[2], "x": out[3], "bad": e["bad"], "user": e["user"], "first": first})
            if probe is not None:
                probe(self.idx, eng)
            self.idx += 1
        return rows


def run_stream(engine, events, delay, probe=None, resume=False, timing=False):
    r = Runner(engine, delay, timing)
    return r.run(events, probe)


def score_rows(rows, start, stop, cfg):
    caught = raised = missed = asked = n = 0
    for i in range(start, stop):
        r = rows[i]
        if not r["first"]:
            continue
        n += 1
        if r["action"] == "ask":
            asked += 1
        if r["final"] and r["bad"]:
            caught += 1
        elif r["final"]:
            raised += 1
        elif r["bad"]:
            missed += 1
    cost = cfg["c_miss"] * missed + cfg["c_alarm"] * raised + cfg["c_call"] * asked
    correct = n - raised - missed
    prec = caught / (caught + raised) if caught + raised else 0.0
    rec = caught / (caught + missed) if caught + missed else 0.0
    return {"n": n, "caught": caught, "raised": raised, "missed": missed, "asked": asked, "correct": correct,
            "cost": cost, "precision": prec, "recall": rec, "cost_per_correct": cost / correct if correct else 0.0}


def deep_size(obj, seen=None):
    if seen is None:
        seen = set()
    i = id(obj)
    if i in seen:
        return 0
    seen.add(i)
    size = sys.getsizeof(obj)
    if isinstance(obj, dict):
        for k, v in obj.items():
            size += deep_size(k, seen) + deep_size(v, seen)
    elif isinstance(obj, (list, tuple, set, frozenset, deque)):
        for v in obj:
            size += deep_size(v, seen)
    elif hasattr(obj, "__dict__"):
        size += deep_size(obj.__dict__, seen)
    return size


def engine_size(engine):
    state = dict(engine.__dict__)
    state["helper"] = None
    return deep_size(state)


def probe_absent(engine, n=3000, seed=1):
    c = engine.cfg
    cells = engine.valid_cells()
    from e6_seedhash import slot
    over = 0
    total_est = 0
    fp = 0
    base = c["cm_seed"] * 1000
    for i in range(n):
        key = 10 ** 9 + 7919 * i + seed
        best = None
        for j in range(c["cm_d"]):
            cj = slot(key, base + j, c["cm_w"])
            s = 0
            for cl in cells:
                s += cl.cm.table[j][cj]
            if best is None or s < best:
                best = s
        if best > 0:
            over += 1
        total_est += best
        eid = 10 ** 10 + 104729 * i + seed
        pos = cells[0].bloom.positions(eid)
        for cl in cells:
            hit = True
            for p in pos:
                if not (cl.bloom.bits[p >> 3] >> (p & 7)) & 1:
                    hit = False
                    break
            if hit:
                fp += 1
                break
    return {"absent_keys": n, "count_overestimated_pct": 100.0 * over / n, "mean_estimate_for_absent": total_est / n, "bloom_false_positive_pct": 100.0 * fp / n}


def score_variant(rows, start, stop, cfg, mode, helper=None):
    from e6_decide import alert_threshold, ask_band
    thr = alert_threshold(cfg["c_miss"], cfg["c_alarm"])
    band = ask_band(cfg["c_miss"], cfg["c_alarm"], cfg["c_call"], cfg["r"])
    caught = raised = missed = asked = n = 0
    for i in range(start, stop):
        r = rows[i]
        if not r["first"]:
            continue
        n += 1
        flag = False
        if mode == "band":
            p = r["p"]
            if r["action"] == "duplicate":
                flag = False
            elif band is None:
                flag = p >= thr
            elif p < band[0]:
                flag = False
            elif p < band[1]:
                asked += 1
                flag = bool(helper(r["id"]))
            else:
                flag = True
        elif mode == "threshold":
            flag = r["p"] >= thr and r["action"] != "duplicate"
        elif mode == "helper_all":
            asked += 1
            flag = bool(helper(r["id"]))
        if flag and r["bad"]:
            caught += 1
        elif flag:
            raised += 1
        elif r["bad"]:
            missed += 1
    cost = cfg["c_miss"] * missed + cfg["c_alarm"] * raised + cfg["c_call"] * asked
    correct = n - raised - missed
    prec = caught / (caught + raised) if caught + raised else 0.0
    rec = caught / (caught + missed) if caught + missed else 0.0
    return {"n": n, "caught": caught, "raised": raised, "missed": missed, "asked": asked, "correct": correct,
            "cost": cost, "precision": prec, "recall": rec, "cost_per_correct": cost / correct if correct else 0.0}
