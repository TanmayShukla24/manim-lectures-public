import json
import math
import random

from events import make_events
from scorer import OnlineScorer
from replay import replay
from calib import prior_correct, reliability, EDGES, gap
from decide import alert_threshold, ask_band, Sweep
from metrics import counts, precision, recall, do_nothing_share

N = 200000
WARM = 40000
W_POS = 10.0
LR = 0.02
C_MISS = 100.0
C_ALARM = 5.0
C_CALL = 1.0
R_HELP = 0.95
BLOCK = 20000
DRIFT_AT = 100000
BIG_USERS = 500
C_MISS_BIG = 500.0

out = {}
out["config"] = {"events": N, "warm_up_events": WARM, "class_weight": W_POS, "learning_rate": LR, "c_miss": C_MISS, "c_alarm": C_ALARM, "c_call": C_CALL, "helper_accuracy": R_HELP}


def make():
    return OnlineScorer(W_POS, LR)


def helper_u(i):
    return random.Random(1000003 * i + 17).random()


def corrected(rows):
    return [prior_correct(r["p"], W_POS) for r in rows]


def sweep_of(rows, ps):
    return Sweep(ps, [r["bad"] for r in rows], [helper_u(r["id"]) for r in rows])


def best_single(sw, c_miss, c_alarm, lo=0.0005, hi=0.9, step=0.0005):
    best = None
    k = 0
    while True:
        t = lo + k * step
        if t > hi:
            break
        c = sw.single(t, c_miss, c_alarm)["cost"]
        if best is None or c < best[0]:
            best = (c, t)
        k += 1
    return best


ev = make_events(N)
rows, _ = replay(ev, make, 0.0)
ev_rows = rows[WARM:]
ys = [r["bad"] for r in ev_rows]
ps = corrected(ev_rows)
raw = [r["p"] for r in ev_rows]
n = len(ys)
m = sum(1 for y in ys if y)
sw = sweep_of(ev_rows, ps)
swr = sweep_of(ev_rows, raw)
t_star = alert_threshold(C_MISS, C_ALARM)

out["stream"] = {"scored_events": n, "bad_events": m, "bad_pct": round(100.0 * m / n, 3), "do_nothing_correct_pct": round(100.0 * do_nothing_share(ys), 3), "do_nothing_cost": C_MISS * m}
sc = make()
for e in ev:
    shown = {"id": e["id"], "event_time": e["event_time"], "arrival_time": e["arrival_time"], "user": e["user"], "amount": e["amount"]}
    p, x = sc.score(shown)
    sc.learn(x, e["bad"])
out["scorer"] = {"final_weights_bias_logamount_userrate": [round(x, 3) for x in sc.w]}

good_p = []
bad_p = []
for p, y in zip(ps, ys):
    (bad_p if y else good_p).append(math.log10(max(p, 1e-12)))
edges = [-5.0 + 0.25 * k for k in range(21)]
hist_g = [0] * 20
hist_b = [0] * 20
for v, h in [(good_p, hist_g), (bad_p, hist_b)]:
    for x in v:
        k = int((max(min(x, -1e-9), -4.9999) + 5.0) / 0.25)
        h[k] += 1
out["histogram_log10_p"] = {"edges": edges, "good": hist_g, "bad": hist_b}

c = sw.single(t_star, C_MISS, C_ALARM)
cnt = {"caught": c["caught"], "raised": c["raised"], "missed": c["missed"]}
decisions = [p >= t_star for p in ps]
check = counts(decisions, ys)
assert check["caught"] == c["caught"] and check["raised"] == c["raised"] and check["missed"] == c["missed"]
out["three_counts_at_formula_threshold"] = {"threshold": round(t_star, 5), "caught": c["caught"], "raised": c["raised"], "missed": c["missed"], "quiet": check["quiet"], "precision_pct": round(100 * precision(check), 2), "recall_pct": round(100 * recall(check), 2), "cost": c["cost"], "cost_of_misses": C_MISS * c["missed"], "cost_of_alarms": C_ALARM * c["raised"]}

pr = []
for t in [0.005, 0.01, 0.02, t_star, 0.1, 0.2, 0.4, 0.7, 0.9]:
    d = [p >= t for p in ps]
    k = counts(d, ys)
    pr.append({"threshold": round(t, 4), "caught": k["caught"], "raised": k["raised"], "missed": k["missed"], "precision_pct": round(100 * precision(k), 2), "recall_pct": round(100 * recall(k), 2), "cost": sw.single(t, C_MISS, C_ALARM)["cost"]})
out["precision_recall_trade"] = pr

curve = []
for j in range(61):
    t = 10 ** (-3.5 + 3.4 * j / 60.0)
    curve.append({"threshold": round(t, 6), "cost": sw.single(t, C_MISS, C_ALARM)["cost"]})
out["cost_curve"] = curve

bc, bt = best_single(sw, C_MISS, C_ALARM)
fc = c["cost"]
near = []
t = 0.0005
while t < 0.9:
    if sw.single(t, C_MISS, C_ALARM)["cost"] <= 1.01 * bc:
        near.append(t)
    t += 0.0005
out["formula_vs_grid"] = {"formula_threshold": round(t_star, 5), "formula_cost": fc, "grid_best_threshold": round(bt, 5), "grid_best_cost": bc, "formula_extra_cost_pct": round(100.0 * (fc - bc) / bc, 2), "thresholds_within_1pct_of_best": [round(min(near), 4), round(max(near), 4)]}

h = len(ev_rows) // 2
swA = sweep_of(ev_rows[:h], ps[:h])
swB = sweep_of(ev_rows[h:], ps[h:])
ca, ta = best_single(swA, C_MISS, C_ALARM)
cb, tb = best_single(swB, C_MISS, C_ALARM)
out["tuned_on_first_half"] = {"threshold_tuned_on_first_half": round(ta, 5), "threshold_best_on_second_half": round(tb, 5), "second_half_cost_with_tuned": swB.single(ta, C_MISS, C_ALARM)["cost"], "second_half_cost_with_formula": swB.single(t_star, C_MISS, C_ALARM)["cost"], "second_half_cost_best_possible": cb}

rel_raw = reliability(raw, ys, EDGES)
rel_fix = reliability(ps, ys, EDGES)
out["reliability_raw"] = rel_raw
out["reliability_corrected"] = rel_fix
rc, rt = best_single(swr, C_MISS, C_ALARM, 0.0005, 0.99, 0.0005)
out["miscalibration"] = {"mean_raw_p": round(sum(raw) / n, 5), "mean_corrected_p": round(sum(ps) / n, 5), "true_rate": round(m / n, 5), "gap_raw": round(gap(rel_raw), 5), "gap_corrected": round(gap(rel_fix), 5), "formula_on_raw_cost": swr.single(t_star, C_MISS, C_ALARM)["cost"], "formula_on_corrected_cost": fc, "best_threshold_on_raw": round(rt, 5), "best_cost_on_raw": rc, "expected_raw_threshold_from_odds": round(1.0 / (1.0 + (1.0 / t_star - 1.0) / W_POS), 5), "raised_with_formula_on_raw": swr.single(t_star, C_MISS, C_ALARM)["raised"]}

nothelp = fc
tab = []
for r in [0.8, 0.9, 0.95, 0.99]:
    for cc in [0.2, 0.5, 1.0, 2.0, 5.0]:
        band = ask_band(C_MISS, C_ALARM, cc, r)
        allq = sw.band(0.0, 2.0, C_MISS, C_ALARM, cc, r)
        row = {"r": r, "c_call": cc, "ask_everything_cost": allq["cost"], "ask_everything_cost_per_correct": round(allq["cost"] / (n - allq["missed"] - allq["raised"]), 4)}
        if band is None:
            row["band"] = None
            row["cost_with_band"] = nothelp
            row["share_asked_pct"] = 0.0
        else:
            b = sw.band(band[0], band[1], C_MISS, C_ALARM, cc, r)
            row["band"] = [round(band[0], 5), round(band[1], 5)]
            row["cost_with_band"] = b["cost"]
            row["share_asked_pct"] = round(100.0 * b["asked"] / n, 2)
            row["caught"] = b["caught"]
            row["raised"] = b["raised"]
            row["missed"] = b["missed"]
            row["cost_per_correct"] = round(b["cost"] / (n - b["missed"] - b["raised"]), 4)
            bestb = None
            grid = [10 ** (-3.5 + 3.5 * j / 70.0) for j in range(71)]
            for lo in grid:
                for hi in grid:
                    if hi < lo:
                        continue
                    cst = sw.band(lo, hi, C_MISS, C_ALARM, cc, r)["cost"]
                    if bestb is None or cst < bestb[0]:
                        bestb = (cst, lo, hi)
            row["grid_best_band"] = [round(bestb[1], 5), round(bestb[2], 5)]
            row["grid_best_band_cost"] = bestb[0]
        row["saving_pct"] = round(100.0 * (nothelp - row["cost_with_band"]) / nothelp, 2)
        tab.append(row)
out["helper_table"] = tab
out["no_helper_cost"] = nothelp
out["no_helper_cost_per_correct"] = round(nothelp / (n - c["missed"] - c["raised"]), 4)
out["no_helper_correct_decisions"] = n - c["missed"] - c["raised"]

main = None
for row in tab:
    if row["r"] == R_HELP and row["c_call"] == C_CALL:
        main = row
out["main_helper_case"] = main
bm = ask_band(C_MISS, C_ALARM, C_CALL, R_HELP)
b = sw.band(bm[0], bm[1], C_MISS, C_ALARM, C_CALL, R_HELP)
out["main_helper_counts"] = b
out["miscalibration"]["band_on_raw_cost"] = swr.band(bm[0], bm[1], C_MISS, C_ALARM, C_CALL, R_HELP)["cost"]
out["miscalibration"]["band_on_raw_share_asked_pct"] = round(100.0 * swr.band(bm[0], bm[1], C_MISS, C_ALARM, C_CALL, R_HELP)["asked"] / n, 2)
out["main_helper_cost_parts"] = {"misses": C_MISS * b["missed"], "alarms": C_ALARM * b["raised"], "calls": C_CALL * b["asked"]}

trace = []
caught = 0
raised = 0
missed = 0
step = n // 16
for i in range(n):
    if ps[i] >= t_star:
        if ys[i]:
            caught += 1
        else:
            raised += 1
    elif ys[i]:
        missed += 1
    if (i + 1) % step == 0:
        trace.append({"events": i + 1, "caught": caught, "raised": raised, "missed": missed})
out["running_counts"] = trace
out["first_events"] = [{"p_pct": round(100 * ps[i], 3), "bad": ys[i], "alert": ps[i] >= t_star} for i in range(12)]

segs = []
seg_cost_global = 0.0
big = [r["user"] < BIG_USERS for r in ev_rows]
rows_big = [r for r, g in zip(ev_rows, big) if g]
rows_small = [r for r, g in zip(ev_rows, big) if not g]
ps_big = [p for p, g in zip(ps, big) if g]
ps_small = [p for p, g in zip(ps, big) if not g]
sb = sweep_of(rows_big, ps_big)
ss = sweep_of(rows_small, ps_small)
tb_ = alert_threshold(C_MISS_BIG, C_ALARM)
ts_ = alert_threshold(C_MISS, C_ALARM)
best_g = None
for k in range(1, 900):
    t = k * 0.0005
    cst = sb.single(t, C_MISS_BIG, C_ALARM)["cost"] + ss.single(t, C_MISS, C_ALARM)["cost"]
    if best_g is None or cst < best_g[0]:
        best_g = (cst, t)
out["segments"] = {"big_account_rule": "user id below 500", "big_events": len(rows_big), "big_bad": sb.bad, "small_events": len(rows_small), "small_bad": ss.bad,
                   "threshold_big": round(tb_, 5), "threshold_small": round(ts_, 5),
                   "cost_one_threshold_formula_of_small": sb.single(ts_, C_MISS_BIG, C_ALARM)["cost"] + ss.single(ts_, C_MISS, C_ALARM)["cost"],
                   "cost_one_threshold_best_global": best_g[0], "best_global_threshold": round(best_g[1], 5),
                   "cost_per_segment_thresholds": sb.single(tb_, C_MISS_BIG, C_ALARM)["cost"] + ss.single(ts_, C_MISS, C_ALARM)["cost"]}

def block_costs(rws, start, step_):
    res = []
    pss = corrected(rws)
    for a in range(start, len(rws), step_):
        sub = rws[a:a + step_]
        sw_ = sweep_of(sub, pss[a:a + step_])
        res.append(sw_.single(t_star, C_MISS, C_ALARM)["cost"])
    return res

delays = [0.0, 60.0, 600.0, 3600.0, 7200.0]
dtab = []
for D in delays:
    rws, _ = replay(ev, make, D)
    bc_ = block_costs(rws, 0, BLOCK)
    ev_part = rws[WARM:]
    sw_ = sweep_of(ev_part, corrected(ev_part))
    dtab.append({"delay_s": D, "block_costs_per_20000": bc_, "eval_cost_formula": sw_.single(t_star, C_MISS, C_ALARM)["cost"], "eval_missed": sw_.single(t_star, C_MISS, C_ALARM)["missed"], "eval_raised": sw_.single(t_star, C_MISS, C_ALARM)["raised"]})
out["delay_stationary"] = dtab

ev_d = []
for e in ev:
    e2 = dict(e)
    if e2["id"] >= DRIFT_AT and e2["bad"]:
        e2["amount"] = e2["amount"] * 0.5
    ev_d.append(e2)
band_main = ask_band(C_MISS, C_ALARM, C_CALL, R_HELP)
drift = []
for D in [0.0, 600.0, 3600.0]:
    rws, _ = replay(ev_d, make, D)
    pss = corrected(rws)
    blocks = []
    for a in range(WARM, N, 10000):
        sub = rws[a:a + 10000]
        sp = pss[a:a + 10000]
        sw_ = sweep_of(sub, sp)
        s1 = sw_.single(t_star, C_MISS, C_ALARM)
        bb = sw_.band(band_main[0], band_main[1], C_MISS, C_ALARM, C_CALL, R_HELP)
        rl = reliability(sp, [r["bad"] for r in sub], EDGES)
        blocks.append({"from_event": a, "bad": sw_.bad, "cost_formula": s1["cost"], "missed": s1["missed"], "raised": s1["raised"], "share_asked_pct": round(100.0 * bb["asked"] / len(sub), 2), "mean_p_pct": round(100.0 * sum(sp) / len(sp), 3), "true_rate_pct": round(100.0 * sw_.bad / len(sub), 3), "calibration_gap": round(gap(rl), 5)})
    drift.append({"delay_s": D, "blocks": blocks})
out["drift_stream"] = {"description": "same stream, but from event 100000 on every bad amount is halved (bad multiplier 6 to 3)", "drift_at_event": DRIFT_AT, "runs": drift}

rws0, _ = replay(ev_d, make, 0.0)
p0 = corrected(rws0)
pre = sweep_of(rws0[WARM:DRIFT_AT], p0[WARM:DRIFT_AT])
post = sweep_of(rws0[DRIFT_AT:], p0[DRIFT_AT:])
c_pre, t_pre = best_single(pre, C_MISS, C_ALARM)
c_post, t_post = best_single(post, C_MISS, C_ALARM)
out["drift_threshold_tuned_before"] = {"threshold_tuned_before_drift": round(t_pre, 5), "best_threshold_after_drift": round(t_post, 5), "cost_after_with_old_threshold": post.single(t_pre, C_MISS, C_ALARM)["cost"], "cost_after_with_formula": post.single(t_star, C_MISS, C_ALARM)["cost"], "cost_after_best_possible": c_post}

def best_band(sw_, cc, r):
    bestb = None
    grid = [10 ** (-3.5 + 3.5 * j / 70.0) for j in range(71)]
    for lo in grid:
        for hi in grid:
            if hi < lo:
                continue
            cst = sw_.band(lo, hi, C_MISS, C_ALARM, cc, r)["cost"]
            if bestb is None or cst < bestb[0]:
                bestb = (cst, lo, hi)
    return bestb


ba = best_band(swA, C_CALL, R_HELP)
bb_ = best_band(swB, C_CALL, R_HELP)
bf = ask_band(C_MISS, C_ALARM, C_CALL, R_HELP)
out["band_tuned_on_first_half"] = {"band_tuned_on_first_half": [round(ba[1], 5), round(ba[2], 5)], "second_half_cost_with_tuned_band": swB.band(ba[1], ba[2], C_MISS, C_ALARM, C_CALL, R_HELP)["cost"], "second_half_cost_with_formula_band": swB.band(bf[0], bf[1], C_MISS, C_ALARM, C_CALL, R_HELP)["cost"], "second_half_cost_best_possible_band": bb_[0]}

seeds = []
for sd in [1, 2, 3, 4, 5]:
    evs = make_events(N, seed=sd)
    rws, _ = replay(evs, make, 0.0)
    part = rws[WARM:]
    pp = corrected(part)
    sws = sweep_of(part, pp)
    f_ = sws.single(t_star, C_MISS, C_ALARM)["cost"]
    g_, gt_ = best_single(sws, C_MISS, C_ALARM)
    bnd = ask_band(C_MISS, C_ALARM, C_CALL, R_HELP)
    hb = sws.band(bnd[0], bnd[1], C_MISS, C_ALARM, C_CALL, R_HELP)
    seeds.append({"seed": sd, "bad": sws.bad, "formula_cost": f_, "grid_best_cost": g_, "grid_best_threshold": round(gt_, 4), "formula_extra_pct": round(100.0 * (f_ - g_) / g_, 2), "helper_cost": hb["cost"], "helper_saving_pct": round(100.0 * (f_ - hb["cost"]) / f_, 1), "helper_share_pct": round(100.0 * hb["asked"] / len(part), 2)})
out["five_other_seeds"] = seeds

json.dump(out, open("measured_v5.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ["stream", "three_counts_at_formula_threshold", "formula_vs_grid", "tuned_on_first_half", "miscalibration", "main_helper_case", "segments", "drift_threshold_tuned_before", "scorer", "band_tuned_on_first_half"]}, indent=1))
