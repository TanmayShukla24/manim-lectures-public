import json
import math
import os
import platform
import sys
import time
import tracemalloc

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)

from events import make_events
from exact import ExactStore
from e6_events4 import make_events4
from e6_engine import Engine, DEFAULTS, STAGES
from e6_twin import ExactEngine
from e6_harness import (Runner, run_stream, helper_for, score_rows, score_variant, probe_absent,
                        engine_size, deep_size, shown)
from e6_streams import add_duplicates, add_very_late, add_burst

OUT = os.path.join(here, "measured_v6.json")
SEED = 7
USERS = 50000
N_MAIN = 200000
WARM = 40000
DELAY = 60.0
ASSUMED_USD_PER_CORE_HOUR = 0.04
ASSUMED_USD_PER_HELPER_CALL = 0.002


def load():
    if os.path.exists(OUT):
        return json.load(open(OUT))
    return {}


def save(d):
    json.dump(d, open(OUT, "w"), indent=1)


def r4(x):
    return round(x, 4)


def pct(x):
    return round(100.0 * x, 2)


def quant(xs, q):
    s = sorted(xs)
    return s[int(q * (len(s) - 1))]


def stream(n=N_MAIN, seed=SEED, **kw):
    return make_events4(n, seed=seed, users=USERS, **kw)


def pr(s):
    return {"caught": s["caught"], "raised": s["raised"], "missed": s["missed"], "asked": s["asked"],
            "precision_pct": pct(s["precision"]), "recall_pct": pct(s["recall"]), "cost": s["cost"],
            "cost_per_correct": r4(s["cost_per_correct"]), "n": s["n"]}


def sec_env(d):
    d["environment"] = {"python": platform.python_version(), "platform": platform.platform(), "cpu_count": os.cpu_count(),
                        "note": "measured on a development laptop while other jobs were running, so speeds are indicative"}
    d["assumptions"] = {"cost_units": "one unit is the price of one helper call (language model)", "c_miss": DEFAULTS["c_miss"],
                        "c_alarm": DEFAULTS["c_alarm"], "c_call": DEFAULTS["c_call"], "helper_right_prob": DEFAULTS["r"],
                        "label_delay_s": DELAY, "usd_per_core_hour": ASSUMED_USD_PER_CORE_HOUR,
                        "usd_per_helper_call": ASSUMED_USD_PER_HELPER_CALL}
    d["stream"] = {"events_main": N_MAIN, "seed": SEED, "users": USERS, "warm_up": WARM, "late_rate": 0.05, "max_delay_s": 30.0,
                   "bad_rate": 0.01}


def sec_twin(d):
    n = 30000
    ev = make_events4(n, seed=SEED, users=3000)
    cfgs = {"big": {"cm_w": 8192, "bloom_m": 16384, "windows_kept": 10 ** 6}, "default": {"windows_kept": 10 ** 6},
            "small": {"cm_w": 64, "bloom_m": 256, "windows_kept": 10 ** 6}}
    ev = add_duplicates(ev, 0.01, seed=3)
    h = helper_for(SEED)
    tw = ExactEngine({"windows_kept": 10 ** 6}, h)
    meds_t = []
    t0 = time.time()
    rows_t = Runner(tw, DELAY).run(ev, probe=lambda i, e: meds_t.append(e.med_log) if (i + 1) % 500 == 0 else None)
    twin_s = time.time() - t0
    tw.finish()
    out = {"events": len(ev), "duplicates_injected_pct": 1.0, "twin_seconds": round(twin_s, 1), "twin_events_per_s": round(len(ev) / twin_s)}
    for name, cfg in cfgs.items():
        eng = Engine(cfg, helper_for(SEED))
        meds = []
        t0 = time.time()
        rows = Runner(eng, DELAY).run(ev, probe=lambda i, e: meds.append(e.log_med) if (i + 1) % 500 == 0 else None)
        eng_s = time.time() - t0
        eng.finish()
        ta = dict(eng.window_totals())
        tb = dict(tw.window_totals())
        win_same = set(ta) == set(tb)
        win_maxdiff = 0.0
        for k in tb:
            if k in ta:
                win_maxdiff = max(win_maxdiff, abs(ta[k] - tb[k]))
        count_same = under = over = maxover = 0
        sumover = 0.0
        dec_same = fin_same = 0
        maxdp = 0.0
        sumdp = 0.0
        m = 0
        dup_same = 0
        for a, b in zip(rows, rows_t):
            if (a["action"] == "duplicate") == (b["action"] == "duplicate"):
                dup_same += 1
            if a["x"] is None or b["x"] is None:
                continue
            m += 1
            ca = math.expm1(a["x"][2])
            cb = math.expm1(b["x"][2])
            if abs(ca - cb) < 1e-9:
                count_same += 1
            elif ca < cb:
                under += 1
            else:
                over += 1
                maxover = max(maxover, ca - cb)
                sumover += ca - cb
            dp = abs(a["p"] - b["p"])
            maxdp = max(maxdp, dp)
            sumdp += dp
            if a["action"] == b["action"]:
                dec_same += 1
            if a["final"] == b["final"]:
                fin_same += 1
        med_rel = max(abs(math.exp(x) - math.exp(y)) / math.exp(y) for x, y in zip(meds, meds_t))
        wa = eng.model.w + [eng.model.b]
        wb = tw.weights()
        sa = score_rows(rows, 0, len(rows), DEFAULTS)
        sb = score_rows(rows_t, 0, len(rows_t), DEFAULTS)
        out[name] = {"cm_w": eng.cfg["cm_w"], "bloom_m": eng.cfg["bloom_m"], "engine_seconds": round(eng_s, 1),
                     "window_totals_same_set": win_same, "window_totals": len(tb), "window_totals_max_abs_diff": win_maxdiff,
                     "duplicate_decisions_same_pct": pct(dup_same / len(rows)),
                     "events_compared": m, "count_equal_pct": pct(count_same / m), "count_under_events": under, "count_over_events": over,
                     "count_over_max": round(maxover, 1), "count_over_mean_when_over": round(sumover / over, 2) if over else 0.0,
                     "median_feature_max_rel_diff_pct": pct(med_rel), "p_max_abs_diff": r4(maxdp), "p_mean_abs_diff": round(sumdp / m, 6),
                     "action_same_pct": pct(dec_same / m), "final_same_pct": pct(fin_same / m),
                     "weights_max_abs_diff": r4(max(abs(u - v) for u, v in zip(wa, wb))),
                     "stats_equal_too_old": eng.stats()["too_old"] == tw.stats()["too_old"],
                     "engine": pr(sa), "twin": pr(sb), "dups_engine": eng.stats()["duplicates"], "dups_twin": tw.stats()["duplicates"]}
        print("twin", name, out[name]["count_equal_pct"], out[name]["action_same_pct"], flush=True)
    d["twin"] = out


def run_main(drift, timing=False, profile=False, n=N_MAIN, delay=DELAY, cfg=None):
    ev = stream(n)
    h = helper_for(SEED)
    c = dict(cfg or {})
    c["drift"] = drift
    eng = Engine(c, h)
    if profile:
        eng.profile(True)
    rn = Runner(eng, delay, timing=timing)
    rn.run(ev)
    return ev, eng, rn, h


def sec_quality(d):
    out = {}
    ev, eng, rn, h = run_main(False)
    rows = rn.rows
    n = len(rows)
    out["bad_events_scored_pct"] = pct(sum(1 for r in rows[WARM:] if r["bad"]) / (n - WARM))
    out["do_nothing"] = pr(score_variant(rows, WARM, n, DEFAULTS, "none", h))
    out["do_nothing_looks_right_pct"] = pct(1.0 - sum(1 for r in rows[WARM:] if r["bad"]) / (n - WARM))
    amts = sorted(e["amount"] for e in ev[:WARM])
    thr_amt = amts[int(0.99 * (len(amts) - 1))]
    caught = raised = missed = 0
    for i in range(WARM, n):
        e = ev[i]
        flag = e["amount"] >= thr_amt
        if flag and e["bad"]:
            caught += 1
        elif flag:
            raised += 1
        elif e["bad"]:
            missed += 1
    cost = DEFAULTS["c_miss"] * missed + DEFAULTS["c_alarm"] * raised
    out["amount_rule"] = {"threshold_amount": round(thr_amt, 2), "caught": caught, "raised": raised, "missed": missed,
                          "precision_pct": pct(caught / (caught + raised)), "recall_pct": pct(caught / (caught + missed)),
                          "cost": cost, "cost_per_correct": r4(cost / (n - WARM - raised - missed))}
    out["engine_threshold_only"] = pr(score_variant(rows, WARM, n, DEFAULTS, "threshold"))
    out["engine_with_helper_band"] = pr(score_variant(rows, WARM, n, DEFAULTS, "band", h))
    out["helper_on_every_event"] = pr(score_variant(rows, WARM, n, DEFAULTS, "helper_all", h))
    out["share_asked_pct"] = pct(out["engine_with_helper_band"]["asked"] / out["engine_with_helper_band"]["n"])
    out["band"] = [r4(eng.band[0]), r4(eng.band[1])]
    out["alert_threshold"] = r4(eng.threshold)
    sens = []
    for cm_, cc in [(20.0, 1.0), (100.0, 1.0), (500.0, 1.0), (100.0, 0.2), (100.0, 5.0)]:
        cfg = dict(DEFAULTS)
        cfg["c_miss"] = cm_
        cfg["c_call"] = cc
        eng_s = score_variant(rows, WARM, n, cfg, "band", h)
        all_s = score_variant(rows, WARM, n, cfg, "helper_all", h)
        thr_s = score_variant(rows, WARM, n, cfg, "threshold")
        sens.append({"c_miss": cm_, "c_call": cc, "engine_cost": eng_s["cost"], "engine_cost_per_correct": r4(eng_s["cost_per_correct"]),
                     "helper_every_event_cost": all_s["cost"], "no_helper_cost": thr_s["cost"],
                     "share_asked_pct": pct(eng_s["asked"] / eng_s["n"])})
    out["sensitivity"] = sens
    rel = []
    ps = [r["p"] for r in rows[WARM:]]
    ys = [r["bad"] for r in rows[WARM:]]
    from e6_calib import reliability, EDGES, gap
    b = reliability(ps, ys, EDGES)
    out["calibration_gap"] = r4(gap(b))
    out["reliability"] = [{"lo": x["lo"], "hi": x["hi"], "n": x["n"], "mean_p": r4(x["mean_p"]), "rate": r4(x["rate"])} for x in b]
    ev2, eng2, rn2, h2 = run_main(True)
    rows2 = rn2.rows
    out["engine_with_drift_detector"] = pr(score_variant(rows2, WARM, n, DEFAULTS, "band", h2))
    out["drift_detector_false_alarms_stationary"] = [a for a in eng2.alarms]
    out["drift_detector_false_alarms_per_100k_events"] = round(len(eng2.alarms) / (n / 100000.0), 2)
    out["engine_stats"] = eng.stats()
    d["quality"] = out
    print("quality done", flush=True)
    sc = score_variant(rows, WARM, n, DEFAULTS, "band", h)
    d["_main_cost_per_correct"] = sc["cost_per_correct"]


def sec_speed(d):
    out = {}
    ev, eng, rn, h = run_main(False, timing=True, n=200000)
    lat = [x / 1000.0 for x in rn.lat]
    lat2 = lat[20000:]
    out["events"] = len(lat)
    out["latency_us"] = {"median": round(quant(lat2, 0.5), 1), "p90": round(quant(lat2, 0.9), 1), "p99": round(quant(lat2, 0.99), 1),
                         "p999": round(quant(lat2, 0.999), 1), "max": round(max(lat2), 1)}
    edges = [0, 25, 50, 75, 100, 150, 200, 300, 500, 1000, 2000, 5000, 10 ** 9]
    hist = []
    for k in range(len(edges) - 1):
        c = sum(1 for x in lat2 if edges[k] <= x < edges[k + 1])
        hist.append({"from_us": edges[k], "to_us": edges[k + 1] if edges[k + 1] < 10 ** 9 else None, "pct": round(100.0 * c / len(lat2), 3)})
    out["histogram"] = hist
    ts = []
    ev = stream(100000)
    for rep in range(5):
        e2 = Engine({}, helper_for(SEED))
        r2 = Runner(e2, DELAY, keep_rows=False, track_seen=False)
        t0 = time.perf_counter()
        r2.run(ev)
        ts.append(len(ev) / (time.perf_counter() - t0))
    out["throughput_events_per_s_runs"] = [round(x) for x in ts]
    out["throughput_events_per_s_median"] = round(sorted(ts)[2])
    out["speed_history_medians"] = d.get("speed", {}).get("speed_history_medians", []) + [round(sorted(ts)[2])]
    out["throughput_events_per_s_min"] = round(min(ts))
    out["throughput_events_per_s_max"] = round(max(ts))
    out["stream_rate_events_per_s"] = 10.0
    out["headroom_x"] = round(sorted(ts)[2] / 10.0)
    e3 = Engine({}, helper_for(SEED))
    e3.profile(True)
    r3 = Runner(e3, DELAY, keep_rows=False, track_seen=False)
    ev3 = stream(60000)
    t0 = time.perf_counter()
    r3.run(ev3)
    tot = time.perf_counter() - t0
    st = e3.timers
    out["stage_share_pct"] = {k: round(100.0 * v / sum(st.values()), 1) for k, v in st.items()}
    out["stage_us_per_event"] = {k: round(1e6 * v / len(ev3), 2) for k, v in st.items()}
    out["profile_events"] = len(ev3)
    out["profile_note"] = "stage timers add overhead, so only the shares are used"
    ucost = 1e6 * out["latency_us"]["median"] / 1e6
    mean_s = 1.0 / sorted(ts)[2]
    usd = mean_s * ASSUMED_USD_PER_CORE_HOUR / 3600.0
    out["compute_cost"] = {"seconds_per_event": mean_s, "usd_per_event_assumed": usd, "units_per_event_assumed": usd / ASSUMED_USD_PER_HELPER_CALL,
                           "label": "ASSUMPTION: core-hour and helper call prices are made-up round numbers"}
    d["speed"] = out
    print("speed", out["latency_us"], out["throughput_events_per_s_median"], flush=True)


def sec_memory(d):
    out = {"points": []}
    n = 300000
    ev = make_events(n)
    ev4 = make_events4(n, seed=SEED, users=USERS)
    eng = Engine({}, None)
    rn = Runner(eng, DELAY, keep_rows=False, track_seen=False)
    store = ExactStore()
    marks = list(range(20000, n + 1, 20000))
    ptr = 0
    for m in marks:
        rn.run(ev4[ptr:m])
        for e in ev[ptr:m]:
            store.add(e)
        ptr = m
        out["points"].append({"events": m, "engine_mb": round(engine_size(eng) / 1e6, 3), "exact_store_mb": round(deep_size(store) / 1e6, 2)})
        print("mem", out["points"][-1], flush=True)
    pend = deep_size(eng.pending) / 1e6
    out["engine_pending_mb_at_end"] = round(pend, 3)
    out["engine_pending_entries_at_end"] = len(eng.pending)
    parts = {}
    parts["ring_cells_mb"] = round(deep_size(eng.ring) / 1e6, 3)
    parts["pending_labels_mb"] = round(pend, 3)
    parts["learner_and_detector_mb"] = round((deep_size(eng.model) + deep_size(eng.det)) / 1e6, 4)
    parts["tumbling_and_windows_out_mb"] = round((deep_size(eng.tumble) + deep_size(eng.out_windows)) / 1e6, 4)
    out["parts_at_end"] = parts
    cell = eng.ring.slots[0]
    out["one_cell_mb"] = {"count_min": round(deep_size(cell.cm) / 1e6, 4), "bloom": round(deep_size(cell.bloom) / 1e6, 4), "quantile": round(deep_size(cell.dd) / 1e6, 4)}
    out["cells"] = eng.ring.n
    out["pending_cap_entries"] = DEFAULTS["max_pending"]
    out["pending_bytes_per_entry"] = round(pend * 1e6 / len(eng.pending))
    out["pending_cap_mb"] = round(DEFAULTS["max_pending"] * pend / len(eng.pending), 1)
    first = out["points"][1]["engine_mb"]
    last = out["points"][-1]["engine_mb"]
    out["engine_growth_from_40k_to_300k_pct"] = round(100.0 * (last - first) / first, 2)
    out["exact_ratio_at_300k"] = round(out["points"][-1]["exact_store_mb"] / last, 1)
    del ev4
    ev4 = make_events4(100000, seed=SEED, users=USERS)
    tracemalloc.start()
    e2 = Engine({}, None)
    Runner(e2, DELAY, keep_rows=False, track_seen=False).run(ev4)
    cur, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    out["tracemalloc_check_100k"] = {"engine_traced_mb": round(cur / 1e6, 3), "deep_size_mb": round(engine_size(e2) / 1e6, 3),
                                     "note": "traced memory also holds the harness label queue"}
    d["memory"] = out


def block_scores(rows, start, stop, step):
    out = []
    for st in range(start, stop, step):
        s = score_rows(rows, st, min(st + step, stop), DEFAULTS)
        out.append({"from": st, "caught": s["caught"], "raised": s["raised"], "missed": s["missed"], "cost": s["cost"],
                    "precision_pct": pct(s["precision"]), "recall_pct": pct(s["recall"])})
    return out


def sec_drift(d):
    out = {"seeds": []}
    change_at = 100000
    for seed in [7, 11, 12, 13]:
        ev = make_events4(200000, seed=seed, users=USERS, change_at=change_at)
        ch = None
        for i in range(len(ev)):
            if ev[i]["id"] >= change_at:
                ch = i
                break
        first_bad = None
        for i in range(ch, len(ev)):
            if ev[i]["bad"]:
                first_bad = i
                break
        rec = {"seed": seed, "events": len(ev), "change_index": ch, "first_bad_after_change": first_bad}
        for name, drift in (("without_detector", False), ("with_detector", True)):
            h = helper_for(seed)
            eng = Engine({"drift": drift}, h)
            rn = Runner(eng, DELAY)
            rn.run(ev)
            rows = rn.rows
            after = score_rows(rows, ch, ch + 20000, DEFAULTS)
            before = score_rows(rows, ch - 20000, ch, DEFAULTS)
            rec[name] = {"before_20000": pr(before), "after_first_20000": pr(after), "alarms": eng.alarms,
                         "blocks": block_scores(rows, 80000, 180000, 10000) if seed == 7 else None}
        al = rec["with_detector"]["alarms"]
        after_alarms = [a for a in al if a >= ch]
        rec["detection_delay_events_after_change"] = (after_alarms[0] - ch) if after_alarms else None
        rec["detection_delay_after_first_bad_event"] = (after_alarms[0] - first_bad) if after_alarms else None
        rec["false_alarms_before_change"] = len([a for a in al if a < ch])
        out["seeds"].append(rec)
        print("drift seed", seed, rec["without_detector"]["after_first_20000"]["cost"], rec["with_detector"]["after_first_20000"]["cost"], flush=True)
    sums = {}
    for name in ("without_detector", "with_detector"):
        sums[name] = {"cost_first_20000_after": sum(r[name]["after_first_20000"]["cost"] for r in out["seeds"]),
                      "missed_first_20000_after": sum(r[name]["after_first_20000"]["missed"] for r in out["seeds"]),
                      "caught_first_20000_after": sum(r[name]["after_first_20000"]["caught"] for r in out["seeds"]),
                      "raised_first_20000_after": sum(r[name]["after_first_20000"]["raised"] for r in out["seeds"])}
    out["sum_over_seeds"] = sums
    ds = []
    ev = make_events4(200000, seed=7, users=USERS, change_at=change_at)
    ch = 99993
    for D in [0.0, 60.0, 600.0, 3600.0]:
        h = helper_for(7)
        eng = Engine({"drift": True}, h)
        rn = Runner(eng, D)
        rn.run(ev)
        s = score_rows(rn.rows, ch, ch + 20000, DEFAULTS)
        al = [a for a in eng.alarms if a >= ch]
        ds.append({"label_delay_s": D, "after_first_20000": pr(s), "first_alarm_after_change": (al[0] - ch) if al else None,
                   "pending_max": eng.pending_max, "alarms_total": len(eng.alarms)})
        print("delay", D, ds[-1]["first_alarm_after_change"], flush=True)
    out["label_delay_sweep_seed7"] = ds
    d["drift"] = out


def sec_failures(d):
    out = {}
    base = stream(100000)
    h = helper_for(SEED)
    eng = Engine({}, h)
    rn = Runner(eng, DELAY)
    rn.run(base)
    nrm = score_rows(rn.rows, 40000, 100000, DEFAULTS)
    out["baseline_100k"] = pr(nrm)
    out["baseline_absent_probe"] = probe_absent(eng)
    ev = add_very_late(base, 0.02, 120.0, 200.0, seed=5)
    h = helper_for(SEED)
    eng = Engine({}, h)
    rn = Runner(eng, DELAY)
    rn.run(ev)
    s = score_rows(rn.rows, 40000, len(rn.rows), DEFAULTS)
    st = eng.stats()
    en = Engine({"windows_kept": 10 ** 6}, None)
    Runner(en, None, keep_rows=False, track_seen=False).run(ev)
    en.finish()
    em = {}
    for e in ev:
        m = int(e["event_time"] // 60.0)
        em[m] = em.get(m, 0.0) + e["amount"]
    tt = dict(en.window_totals())
    wrong_v = 0
    worst_v = 0.0
    miss_amt = 0.0
    all_amt = 0.0
    for m in em:
        rel = abs(tt.get(m, 0.0) - em[m]) / em[m]
        if rel > 0.01:
            wrong_v += 1
        worst_v = max(worst_v, rel)
        miss_amt += em[m] - tt.get(m, 0.0)
        all_amt += em[m]
    late_win = {"minute_totals_off_by_over_1pct": round(100.0 * wrong_v / len(em), 1), "worst_minute_error_pct": pct(worst_v),
                "amount_missing_from_totals_pct": pct(miss_amt / all_amt)}
    h = helper_for(SEED)
    out["very_late"] = {"minute_totals": late_win, "share_pct": 2.0, "delay_s": [120, 200], "too_old_events": st["too_old"], "too_old_pct": pct(st["too_old"] / len(ev)),
                        "late_after_watermark_pct": pct(st["late_after_watermark"] / len(ev)), "tumble_late_events": st["tumble_late"], "result": pr(s)}
    tum = []
    exact_min = {}
    for e in base:
        m = int(e["event_time"] // 60.0)
        exact_min[m] = exact_min.get(m, 0.0) + e["amount"]
    for L in [0.0, 5.0, 31.0]:
        en = Engine({"tumble_lateness": L, "windows_kept": 10 ** 6}, None)
        Runner(en, None, keep_rows=False, track_seen=False).run(base)
        en.finish()
        tot = dict(en.window_totals())
        wrong = 0
        worst = 0.0
        for m in exact_min:
            got = tot.get(m, 0.0)
            rel = abs(got - exact_min[m]) / exact_min[m]
            if rel > 1e-9:
                wrong += 1
            worst = max(worst, rel)
        tum.append({"lateness_s": L, "events_dropped_pct": pct(en.tumble_late / len(base)), "windows_wrong_pct": round(100.0 * wrong / len(exact_min), 1),
                    "worst_window_error_pct": pct(worst)})
    out["tumbling_lateness"] = tum
    t_lo = base[60000]["event_time"]
    t_hi = t_lo + 600.0
    ev = add_burst(base, t_lo, t_hi, 10.0)
    n_burst = sum(1 for e in ev if t_lo <= e["event_time"] < t_lo + 60.0)
    h = helper_for(SEED)
    eng = Engine({}, h)
    rn = Runner(eng, DELAY, timing=True)
    mid = []
    def probe(i, e):
        if i == 60000 + n_burst - 200:
            mid.append(probe_absent(e))
            mid.append(e.stats()["pending_max"])
    rn.run(ev, probe=probe)
    s = score_rows(rn.rows, 40000, 60000, DEFAULTS)
    lat_all = [x / 1000.0 for x in rn.lat[20000:]]
    lat_burst = [x / 1000.0 for x in rn.lat[60000:60000 + n_burst]]
    sb = score_rows(rn.rows, 60000, 60000 + n_burst, DEFAULTS)
    dropped_b = sum(1 for r in rn.rows[60000:60000 + n_burst] if r["action"] == "duplicate" and r["first"])
    sb2 = score_rows(rn.rows, 60000 + n_burst + 1000, 60000 + n_burst + 6000, DEFAULTS)
    out["burst"] = {"burst_segment_result": pr(sb), "legit_events_dropped_in_burst": dropped_b, "after_burst_5000": pr(sb2), "factor": 10, "burst_event_seconds": 60, "events_in_burst": n_burst, "rate_in_burst_events_per_s": round(n_burst / 60.0, 1),
                    "latency_median_us_burst": round(quant(lat_burst, 0.5), 1), "latency_median_us_all": round(quant(lat_all, 0.5), 1),
                    "latency_p99_us_burst": round(quant(lat_burst, 0.99), 1), "latency_p99_us_all": round(quant(lat_all, 0.99), 1),
                    "absent_probe_end_of_burst": mid[0], "pending_max_at_that_point": mid[1], "before_burst_20000": pr(s),
                    "engine_mb_end": round(engine_size(eng) / 1e6, 3)}
    print("burst", out["burst"]["rate_in_burst_events_per_s"], flush=True)
    ev = add_duplicates(stream(100000), 0.01, seed=3)
    n_dups = len(ev) - 100000

    def one(w, m):
        h = helper_for(SEED)
        eng = Engine({"cm_w": w, "bloom_m": m}, h)
        rn = Runner(eng, DELAY)
        rn.run(ev)
        s = score_rows(rn.rows, 40000, len(rn.rows), DEFAULTS)
        caught_d = 0
        legit_dropped = 0
        for r in rn.rows:
            if r["action"] == "duplicate":
                if r["first"]:
                    legit_dropped += 1
                else:
                    caught_d += 1
        pa = probe_absent(eng)
        return {"cm_w": w, "bloom_bits_per_cell": m, "engine_mb": round(engine_size(eng) / 1e6, 3), "absent_probe": pa,
                "duplicates_injected": n_dups, "duplicates_caught_pct": pct(caught_d / n_dups), "legit_events_dropped": legit_dropped,
                "legit_dropped_pct": round(100.0 * legit_dropped / 100000, 3), "result": pr(s)}

    sweep = []
    evd = make_events4(200000, seed=SEED, users=USERS, change_at=100000)
    for w in [16, 64, 256, 1024, 4096]:
        h = helper_for(SEED)
        eng = Engine({"cm_w": w, "drift": False}, h)
        rn = Runner(eng, DELAY)
        rn.run(evd)
        s1 = score_rows(rn.rows, 120000, 160000, DEFAULTS)
        s0 = score_rows(rn.rows, 60000, 100000, DEFAULTS)
        sweep.append({"cm_w": w, "engine_mb": round(engine_size(eng) / 1e6, 3), "absent_probe": probe_absent(eng),
                      "before_change_40000": pr(s0), "after_change_20000_to_60000": pr(s1)})
        print("cm sweep", w, sweep[-1]["after_change_20000_to_60000"]["recall_pct"], flush=True)
    out["count_min_width_sweep"] = sweep
    sweep = []
    for m in [64, 256, 512, 1024, 2048]:
        sweep.append(one(1024, m))
        print("bloom sweep", m, sweep[-1]["legit_dropped_pct"], flush=True)
    out["bloom_size_sweep"] = sweep
    d["failures"] = out


def sec_restart(d):
    out = {}
    ev = stream(100000)
    crash = 70000
    ckpt = 60000
    horizon = 20000
    results = {}
    for mode in ("no_crash", "cold_restart", "checkpoint", "checkpoint_plus_replay"):
        h = helper_for(SEED)
        eng = Engine({}, h)
        rn = Runner(eng, DELAY)
        rn.run(ev[:ckpt])
        blob = eng.snapshot()
        rn.run(ev[ckpt:crash])
        info = {}
        if mode == "cold_restart":
            rn.engine = Engine({}, h)
        elif mode in ("checkpoint", "checkpoint_plus_replay"):
            t0 = time.perf_counter()
            e2 = Engine.restore(blob, h)
            info["restore_ms"] = round(1000.0 * (time.perf_counter() - t0), 2)
            info["snapshot_kb"] = round(len(blob) / 1024.0, 1)
            if mode == "checkpoint_plus_replay":
                sub = Runner(e2, DELAY)
                sub.run(ev[ckpt:crash])
            rn.engine = e2
        rn.run(ev[crash:])
        rows = rn.rows
        info["first_5000_after_crash"] = pr(score_rows(rows, crash, crash + 5000, DEFAULTS))
        info["first_20000_after_crash"] = pr(score_rows(rows, crash, crash + horizon, DEFAULTS))
        info["next_5000"] = pr(score_rows(rows, crash + horizon, crash + horizon + 5000, DEFAULTS))
        results[mode] = info
        print("restart", mode, info["first_5000_after_crash"]["cost"], flush=True)
    out["crash_at_event"] = crash
    out["checkpoint_at_event"] = ckpt
    out["modes"] = results
    d["restart"] = out


def sec_delay(d):
    out = []
    ev = stream(100000)
    for D in [0.0, 60.0, 600.0, 3600.0]:
        h = helper_for(SEED)
        eng = Engine({}, h)
        rn = Runner(eng, D)
        rn.run(ev)
        s = score_rows(rn.rows, 40000, len(rn.rows), DEFAULTS)
        out.append({"label_delay_s": D, "result": pr(s), "pending_max": eng.pending_max, "engine_mb": round(engine_size(eng) / 1e6, 3),
                    "labels_used": eng.labels_used})
        print("delay stationary", D, flush=True)
    d["label_delay_stationary"] = out


def sec_walk(d):
    from e6_seedhash import slot as hslot
    ev = stream(70000)
    h0 = helper_for(SEED)
    e0 = Engine({}, h0)
    r0 = Runner(e0, DELAY)
    r0.run(ev)
    pick = None
    for i in range(50000, len(ev)):
        r = r0.rows[i]
        if r["bad"] and r["action"] == "ask" and r["final"]:
            pick = i
            break
    h = helper_for(SEED)
    eng = Engine({}, h)
    rn = Runner(eng, DELAY)
    rn.run(ev[:pick])
    e = ev[pick]
    c = eng.cfg
    out = {"index": pick, "id": e["id"], "event_time": round(e["event_time"], 2), "arrival_time": round(e["arrival_time"], 2),
           "delay_s": round(e["arrival_time"] - e["event_time"], 3), "user": e["user"], "amount": round(e["amount"], 2), "bad": e["bad"]}
    out["bucket_key"] = int(e["event_time"] // c["bucket"])
    out["bucket_start_s"] = out["bucket_key"] * c["bucket"]
    kmin, kmax = eng.ring.key_range()
    out["window_keys"] = [kmin, kmax]
    out["cells_in_ring"] = eng.ring.n
    pos = eng.ring.slots[0].bloom.positions(e["id"])
    out["bloom_positions"] = pos
    valid = eng.valid_cells()
    hits = []
    for cl in valid:
        hit = sum(1 for p in pos if (cl.bloom.bits[p >> 3] >> (p & 7)) & 1)
        hits.append(hit)
    out["bloom_bits_set_per_cell_max"] = max(hits)
    out["bloom_k"] = c["bloom_k"]
    cs = [hslot(e["user"], c["cm_seed"] * 1000 + j, c["cm_w"]) for j in range(c["cm_d"])]
    rows_sum = []
    for j in range(c["cm_d"]):
        sm = 0
        for cl in valid:
            sm += cl.cm.table[j][cs[j]]
        rows_sum.append(sm)
    out["count_columns"] = cs
    out["count_row_sums"] = rows_sum
    out["count"] = min(rows_sum)
    out["median_amount"] = round(math.exp(eng.log_med), 2)
    x = [1.0, math.log(e["amount"]) - eng.log_med, math.log1p(min(rows_sum))]
    out["features"] = [round(v, 3) for v in x]
    out["weights_before"] = [round(v, 3) for v in eng.model.w] + [round(eng.model.b, 3)]
    out["step_size"] = round(eng.model.step(), 5)
    before = eng.model.w + [eng.model.b]
    out["z"] = round(eng.model.score(x), 3)
    out["p_raw"] = round(eng.model.prob(x), 4)
    h.truth[e["id"]] = e["bad"]
    res = eng.process(shown(e))
    out["p_calibrated"] = round(res[2], 4)
    out["band"] = [r4(eng.band[0]), r4(eng.band[1])]
    out["action"] = res[0]
    out["helper_says_bad"] = res[1]
    out["helper_right_prob"] = c["r"]
    out["label_arrives_after_s"] = DELAY
    eng.label(e["id"], e["bad"])
    after = eng.model.w + [eng.model.b]
    out["weights_after"] = [round(v, 3) for v in after[:3]] + [round(after[3], 3)]
    out["weights_change"] = [round(a - b, 4) for a, b in zip(after, before)]
    out["class_weight_for_bad"] = c["w_pos"]
    d["walk"] = out
    print("walk", out, flush=True)


def sec_hash(d):
    from e6_bloom import Bloom
    from e6_seedhash import slot as hslot
    b = Bloom(2048, 7, 13)
    n = 100000
    t0 = time.perf_counter()
    for i in range(n):
        b.positions(i)
    pos_us = (time.perf_counter() - t0) / n * 1e6
    t0 = time.perf_counter()
    for i in range(n):
        [hslot(i, 13000 + j, 1024) for j in range(3)]
    cm_us = (time.perf_counter() - t0) / n * 1e6
    d["hash_cost_us"] = {"seven_bloom_positions": round(pos_us, 2), "three_count_min_columns": round(cm_us, 2), "one_hash": round(pos_us / 7.0, 2)}


def sec_seeds(d):
    out = []
    for seed in [7, 11, 12, 13]:
        ev = make_events4(N_MAIN, seed=seed, users=USERS)
        h = helper_for(seed)
        eng = Engine({}, h)
        rn = Runner(eng, DELAY)
        rn.run(ev)
        s = score_rows(rn.rows, WARM, len(rn.rows), DEFAULTS)
        t = score_variant(rn.rows, WARM, len(rn.rows), DEFAULTS, "threshold")
        a = score_variant(rn.rows, WARM, len(rn.rows), DEFAULTS, "helper_all", h)
        n_ = score_variant(rn.rows, WARM, len(rn.rows), DEFAULTS, "none", h)
        out.append({"seed": seed, "engine_with_helper": pr(s), "engine_alone": pr(t), "helper_on_every_event": pr(a), "do_nothing": pr(n_)})
        print("seed", seed, out[-1]["engine_with_helper"]["precision_pct"], out[-1]["engine_with_helper"]["recall_pct"], flush=True)
    d["seeds_stationary"] = out


SECTIONS = {"env": sec_env, "twin": sec_twin, "quality": sec_quality, "speed": sec_speed, "memory": sec_memory, "drift": sec_drift,
            "failures": sec_failures, "restart": sec_restart, "delay": sec_delay, "walk": sec_walk, "hash": sec_hash, "seeds": sec_seeds}

if __name__ == "__main__":
    names = sys.argv[1:] or list(SECTIONS)
    d = load()
    for n in names:
        t0 = time.time()
        SECTIONS[n](d)
        d.setdefault("seconds", {})[n] = round(time.time() - t0, 1)
        save(d)
        print("saved", n, round(time.time() - t0, 1), flush=True)
