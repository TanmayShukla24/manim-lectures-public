import json
import math
import os
import random
import time

import numpy as np

from events4 import make_events4
from features import ExactRates
from exact4 import rate_from_scratch, irls_fit
from learner import OnlineLogReg, SettledLogReg, run_prequential, confusion, batch_gd, batch_probs
from drift import PageHinkley, TwoWindow, run_detector
from pipeline import build, prf, run_adaptive, miss_stream, change_index, new_settled, W_POS, W_NEG, USERS

HERE = os.path.dirname(os.path.abspath(__file__))
out = {}
T0 = time.time()
N = 200000
HALF = 100000


def r(v, k=4):
    return round(float(v), k)


def counts_row(c):
    pr, rc = prf(c)
    return {"caught": c["caught"], "wrongly_raised": c["wrongly_raised"], "missed": c["missed"], "precision": r(pr), "recall": r(rc)}


def logit(p):
    p = min(max(p, 1e-9), 1 - 1e-9)
    return math.log(p / (1 - p))


def const_model():
    return OnlineLogReg(3, 0.01, W_POS, W_NEG)


S = build(N, seed=7)
X, y, t = S["X"], S["y"], S["t"]
Xn = np.array(X)
yn = np.array(y, dtype=float)
out["stream"] = {"events": N, "users_param": USERS, "bad_total": int(sum(y)), "bad_pct": r(100 * sum(y) / N, 3), "bad_second_half": int(sum(y[HALF:])), "seed": 7, "tau_s": 30.0, "ew_alpha": 0.002, "table_bits": 14, "w_pos": r(W_POS, 2), "w_neg": r(W_NEG, 4), "eta": 0.01}

# 1 features
users_seen = len(set(e["user"] for e in S["events"]))
rng = random.Random(3)
small = S["events"][:20000]
ex = ExactRates(30.0)
hist = {}
sample = set(rng.sample(range(len(small)), 400))
worst = 0.0
for i in range(len(small)):
    e = small[i]
    v = ex.read_then_add(e["user"], e["arrival_time"])
    if i in sample:
        w = rate_from_scratch(hist.get(e["user"], []), e["arrival_time"], 30.0)
        worst = max(worst, abs(v - w))
    hist.setdefault(e["user"], []).append(e["arrival_time"])
feat = {"exact_dict_vs_scratch_max_abs_diff": worst, "distinct_users_seen": users_seen, "table_slots": 2 ** 14, "numbers_in_full_history_exact": N}
SE = build(N, seed=7, exact=True)
XE = np.array(SE["X"])
feat["stats_features_max_abs_diff_hashed_vs_exact"] = float(np.max(np.abs(Xn[:, :2] - XE[:, :2])))
sweep = []
for bits in (10, 12, 14, 16, 18):
    Sb = build(N, seed=7, bits=bits)
    Xb = np.array(Sb["X"])
    d = np.abs(Xb[:, 2] - XE[:, 2])
    exr = np.expm1(XE[:, 2])
    hr = np.expm1(Xb[:, 2])
    sweep.append({"bits": bits, "slots": 2 ** bits, "mean_abs_diff_log1p_rate": r(d.mean(), 5), "p99_abs_diff": r(np.quantile(d, 0.99), 4), "pct_events_diff_over_0_1": r(100 * (d > 0.1).mean(), 3), "pct_events_exact_rate_zero_but_hashed_positive": r(100 * ((exr < 1e-12) & (hr > 1e-9)).mean(), 3)})
feat["table_size_sweep"] = sweep
yb = yn == 1
feat["feature_means"] = {"bad": [r(Xn[yb, k].mean(), 3) for k in range(3)], "normal": [r(Xn[~yb, k].mean(), 3) for k in range(3)]}
la = np.array([math.log(a) for a in S["amount"]])
edges = np.linspace(1.0, 6.5, 12)
hn, _ = np.histogram(la[~yb], bins=edges)
hb, _ = np.histogram(la[yb], bins=edges)
feat["log_amount_hist"] = {"edges": [r(v, 2) for v in edges], "normal": [int(v) for v in hn], "bad": [int(v) for v in hb]}
pe = run_prequential(XE.tolist(), y, t, const_model(), 0.0)
feat["model_with_exact_features_second_half"] = counts_row(confusion(pe, y, 0.5, HALF, N))
pa = run_prequential(Xn.tolist(), y, t, const_model(), 0.0)
feat["decisions_that_differ_second_half_hashed_vs_exact_features"] = int(sum(1 for i in range(HALF, N) if (pa[i] >= 0.5) != (pe[i] >= 0.5)))
feat["max_abs_prob_diff_hashed_vs_exact_features"] = float(max(abs(pa[i] - pe[i]) for i in range(N)))
out["features"] = feat

# 2 model
m = const_model()
snaps = {}
marks = [0, 1000, 5000, 20000, 100000, 199999]


def hook_w(i, p):
    if i in marks:
        snaps[i] = [r(v, 3) for v in m.w] + [r(m.b, 3)]


p_on = run_prequential(X, y, t, m, 0.0, hook_w)
snaps["final"] = [r(v, 3) for v in m.w] + [r(m.b, 3)]
rows = {}
rows["do_nothing"] = counts_row(confusion([0.0] * N, y, 0.5, HALF, N))
amt = np.array(S["amount"])
thr_amt = float(np.quantile(amt[:20000], 0.99))
fl = amt[HALF:] > thr_amt
yy = yn[HALF:]
c = {"caught": int((fl & (yy == 1)).sum()), "wrongly_raised": int((fl & (yy == 0)).sum()), "missed": int((~fl & (yy == 1)).sum()), "tn": 0}
rows["amount_rule"] = counts_row(c)
rows["amount_rule"]["threshold_amount"] = r(thr_amt, 2)
m_u = OnlineLogReg(3, 0.01)
p_un = run_prequential(X, y, t, m_u, 0.0)
rows["online_unweighted_thr0.5"] = counts_row(confusion(p_un, y, 0.5, HALF, N))
rows["online_weighted_thr0.5"] = counts_row(confusion(p_on, y, 0.5, HALF, N))
wts = np.where(yn[:HALF] == 1, W_POS, W_NEG)
wb, bb = batch_gd(Xn[:HALF], yn[:HALF], wts, 3000, 1.0)
pbat = list(batch_probs(Xn, wb, bb))
rows["batch_weighted_first_half_thr0.5"] = counts_row(confusion(pbat, y, 0.5, HALF, N))
wu, bu = batch_gd(Xn[:HALF], yn[:HALF], np.ones(HALF), 3000, 1.0)
pbu = list(batch_probs(Xn, wu, bu))
rows["batch_unweighted_first_half_thr0.5"] = counts_row(confusion(pbu, y, 0.5, HALF, N))
wts_all = np.where(yn == 1, W_POS, W_NEG)
wa, ba = batch_gd(Xn, yn, wts_all, 3000, 1.0)
pall = list(batch_probs(Xn, wa, ba))
rows["batch_weighted_all_data_in_sample_thr0.5"] = counts_row(confusion(pall, y, 0.5, HALF, N))
wi, bi = irls_fit(Xn[:HALF], yn[:HALF], wts)
pg = batch_probs(Xn, wb, bb)
pi = batch_probs(Xn, wi, bi)
irls_diff = float(np.max(np.abs(pg - pi)))
def wloss(p, w_):
    pc = np.clip(p, 1e-12, 1 - 1e-12)
    return float(np.sum(w_ * -(yn[:HALF] * np.log(pc[:HALF]) + (1 - yn[:HALF]) * np.log(1 - pc[:HALF]))) / w_.sum())
loss_gd = wloss(pg, wts)
loss_irls = wloss(pi, wts)
cos_note = float(np.corrcoef(Xn[:HALF, 0], Xn[:HALF, 1])[0, 1])
sweep = []
for thr in (0.5, 0.8, 0.9, 0.95, 0.98, 0.99):
    sweep.append({"thr": thr, "online": counts_row(confusion(p_on, y, thr, HALF, N)), "batch": counts_row(confusion(pbat, y, thr, HALF, N))})
rule_rec = rows["amount_rule"]["recall"]
best = None
bestb = None
for k in range(1, 400):
    thr = 1.0 - 10 ** (-k / 100.0 * 3.5)
    cc = confusion(p_on, y, thr, HALF, N)
    pr, rc = prf(cc)
    if rc >= rule_rec - 0.005:
        best = {"thr": r(thr, 5), "counts": counts_row(cc)}
    cb = confusion(pbat, y, thr, HALF, N)
    pr, rc = prf(cb)
    if rc >= rule_rec - 0.005:
        bestb = {"thr": r(thr, 5), "counts": counts_row(cb)}
out["model"] = {"table": rows, "threshold_sweep": sweep, "online_at_amount_rule_recall": best, "batch_at_amount_rule_recall": bestb, "gd_vs_irls_max_abs_prob_diff": irls_diff, "weighted_loss_gd": loss_gd, "weighted_loss_irls": loss_irls, "corr_logamount_vs_zscore": cos_note, "weights_irls": [r(v, 3) for v in wi] + [r(bi, 3)], "weights_online": {str(k): v for k, v in snaps.items()}, "weights_batch": [r(v, 3) for v in wb] + [r(bb, 3)], "sklearn": "not installed, not used"}
hb_ = [0] * 20
hn_ = [0] * 20
for i in range(HALF, N):
    z = logit(p_on[i])
    k = int(min(max((z + 10.0) / 1.0, 0), 19))
    if y[i] == 1:
        hb_[k] += 1
    else:
        hn_[k] += 1
out["model"]["score_hist_logodds"] = {"lo": -10, "width": 1, "normal": hn_, "bad": hb_}
curve = []
for a in range(0, N, 10000):
    cc = confusion(p_on, y, 0.5, a, a + 10000)
    pr, rc = prf(cc)
    curve.append({"start": a, "precision": r(pr), "recall": r(rc)})
out["model"]["learning_curve"] = curve
print("model done", time.time() - T0, flush=True)

# 3 delayed labels
rowsd = []
for D in (0.0, 60.0, 600.0):
    mm = const_model()
    pp = run_prequential(X, y, t, mm, D)
    head = 0
    qmax = 0
    for i in range(N):
        while head < i and t[head] + D <= t[i]:
            head += 1
        if i - head > qmax:
            qmax = i - head
    rowsd.append({"D_s": D, "queue_max_events": qmax, "cold_start_0_20000": counts_row(confusion(pp, y, 0.5, 0, 20000)), "steady_100000_200000": counts_row(confusion(pp, y, 0.5, HALF, N)), "weights_final": [r(v, 3) for v in mm.w] + [r(mm.b, 3)]})
out["delay_stationary"] = rowsd
dd = []
for D in (0.0, 60.0, 600.0):
    cc10 = {"caught": 0, "wrongly_raised": 0, "missed": 0}
    cc30 = {"caught": 0, "wrongly_raised": 0, "missed": 0}
    for seed in range(1, 7):
        Sd = build(120000, seed=seed, change_at=60000)
        ch = change_index(Sd["events"], 60000)
        mm = const_model()
        pp = run_prequential(Sd["X"], Sd["y"], Sd["t"], mm, D)
        a = confusion(pp, Sd["y"], 0.5, ch, ch + 10000)
        b = confusion(pp, Sd["y"], 0.5, ch, ch + 30000)
        for k in cc10:
            cc10[k] += a[k]
            cc30[k] += b[k]
    dd.append({"D_s": D, "first_10000_after_change": counts_row(cc10), "first_30000_after_change": counts_row(cc30)})
out["delay_after_drift_constant_step_6_seeds_summed"] = dd
print("delay done", time.time() - T0, flush=True)

# 4 drift staleness
S7 = build(N, seed=7, change_at=100000)
ch7 = change_index(S7["events"], 100000)
y7 = S7["y"]
pset = run_prequential(S7["X"], y7, S7["t"], new_settled(), 0.0)
pcon = run_prequential(S7["X"], y7, S7["t"], const_model(), 0.0)
cs = []
for a in range(0, len(y7) - 5000, 5000):
    c1 = confusion(pset, y7, 0.5, a, a + 5000)
    c2 = confusion(pcon, y7, 0.5, a, a + 5000)
    cs.append({"start": a, "bad": c1["caught"] + c1["missed"], "settled_missed": c1["missed"], "settled_raised": c1["wrongly_raised"], "constant_missed": c2["missed"], "constant_raised": c2["wrongly_raised"]})
out["drift_curve_seed7"] = {"change_position": ch7, "windows_of": 5000, "rows": cs}
pre = {"settled": [0, 0], "constant": [0, 0]}
post = {"settled": [0, 0], "constant": [0, 0]}
post2 = {"settled": [0, 0], "constant": [0, 0]}
for seed in range(1, 9):
    Sd = build(120000, seed=seed, change_at=60000)
    ch = change_index(Sd["events"], 60000)
    yd = Sd["y"]
    for name, mk in (("settled", new_settled), ("constant", const_model)):
        pp = run_prequential(Sd["X"], yd, Sd["t"], mk(), 0.0)
        a = confusion(pp, yd, 0.5, ch - 30000, ch)
        b = confusion(pp, yd, 0.5, ch, ch + 10000)
        c2 = confusion(pp, yd, 0.5, ch + 10000, ch + 30000)
        pre[name][0] += a["missed"]
        pre[name][1] += a["missed"] + a["caught"]
        post[name][0] += b["missed"]
        post[name][1] += b["missed"] + b["caught"]
        post2[name][0] += c2["missed"]
        post2[name][1] += c2["missed"] + c2["caught"]
out["drift_miss_share_8_seeds"] = {k: {"before_change_30000": r(pre[k][0] / pre[k][1]), "first_10000_after": r(post[k][0] / post[k][1]), "next_20000_after": r(post2[k][0] / post2[k][1])} for k in pre}
print("drift done", time.time() - T0, flush=True)

# 5 detectors
S0 = build(600000, seed=99)
p0 = run_prequential(S0["X"], S0["y"], S0["t"], new_settled(), 0.0)
pos0, xs0 = miss_stream(S0["y"], p0)
xs0w = [xs0[k] for k in range(len(pos0)) if pos0[k] >= 30000]
n_ev0 = len(S0["y"]) - 30000
configs = []
for lam in (1.0, 2.0, 4.0, 8.0):
    configs.append(("PH", {"delta": 0.05, "lambda": lam}, lambda lam=lam: PageHinkley(0.05, lam)))
for nn, dl in ((50, 0.5), (50, 0.1), (50, 0.01), (100, 0.1), (100, 0.01)):
    configs.append(("TW", {"n_each": nn, "delta": dl, "epsilon": r(TwoWindow(nn, nn, dl).eps, 4)}, lambda nn=nn, dl=dl: TwoWindow(nn, nn, dl)))
det = []
for name, par, mk in configs:
    al = run_detector(xs0w, mk())
    det.append({"detector": name, "params": par, "false_alarms": len(al), "false_alarms_per_100k_events": r(100000 * len(al) / n_ev0, 3)})
out["detectors_no_drift"] = {"stream_events": 600000, "events_after_warmup": n_ev0, "bad_events_after_warmup": len(xs0w), "miss_share": r(np.mean(xs0w)), "rows": det}
delays = {i: [] for i in range(len(configs))}
first_bad = []
early = {i: 0 for i in range(len(configs))}
miss_pre = []
miss_post = []
for seed in range(1, 9):
    Sd = build(120000, seed=seed, change_at=60000)
    ch = change_index(Sd["events"], 60000)
    pd_ = run_prequential(Sd["X"], Sd["y"], Sd["t"], new_settled(), 0.0)
    pos, xs = miss_stream(Sd["y"], pd_)
    first_bad_after = [pos[k] for k in range(len(pos)) if pos[k] >= ch][0] - ch
    first_bad.append(first_bad_after)
    for ci, (name, par, mk) in enumerate(configs):
        dt = mk()
        found = None
        for k in range(len(pos)):
            if pos[k] < 30000:
                continue
            if dt.update(xs[k]):
                if pos[k] >= ch:
                    found = pos[k] - ch
                    break
                early[ci] += 1
                dt.reset()
        delays[ci].append(found)
rows_d = []
for ci, (name, par, mk) in enumerate(configs):
    got = [v for v in delays[ci] if v is not None]
    rows_d.append({"detector": name, "params": par, "found": len(got), "of": 8, "delay_events_median": (float(np.median(got)) if got else None), "delay_events_min": (min(got) if got else None), "delay_events_max": (max(got) if got else None), "false_alarms_before_change_8_streams": early[ci], "delays": delays[ci]})
out["detectors_drift_8_seeds"] = rows_d
out["first_bad_event_after_change_events_8_seeds"] = first_bad
pos7, xs7 = miss_stream(y7, pset)
ph = PageHinkley(0.05, 1e9)
trace = []
for k in range(len(pos7)):
    if pos7[k] < 30000:
        continue
    ph.update(xs7[k])
    trace.append([pos7[k], r(ph.m - ph.low, 3)])
tw = TwoWindow(100, 100, 0.01)
tr2 = []
for k in range(len(pos7)):
    if pos7[k] < 30000:
        continue
    tw.update(xs7[k])
    if tw.count >= tw.size:
        tr2.append([pos7[k], r(abs(tw.sum_rec / tw.n1 - tw.sum_ref / tw.n0), 3)])
out["detector_traces_seed7"] = {"change_position": ch7, "ph_stat": trace, "tw_diff": tr2, "tw_epsilon": r(tw.eps, 4)}
errs = {"alarms_after_change": 0, "streams": 0}
epre = []
epost = []
for seed in range(1, 5):
    Sd = build(120000, seed=seed, change_at=60000)
    ch = change_index(Sd["events"], 60000)
    pd_ = run_prequential(Sd["X"], Sd["y"], Sd["t"], new_settled(), 0.0)
    e_all = [1.0 if (pd_[i] >= 0.5) != (Sd["y"][i] == 1) else 0.0 for i in range(len(pd_))]
    epre.append(np.mean(e_all[30000:ch]))
    epost.append(np.mean(e_all[ch:ch + 20000]))
    dt = TwoWindow(5000, 5000, 0.01)
    hit = 0
    for i in range(30000, len(e_all)):
        if dt.update(e_all[i]) and i >= ch:
            hit = 1
            break
    errs["alarms_after_change"] += hit
    errs["streams"] += 1
errs["epsilon"] = r(TwoWindow(5000, 5000, 0.01).eps, 4)
errs["mean_error_rate_before"] = r(np.mean(epre))
errs["mean_error_rate_first_20000_after"] = r(np.mean(epost))
out["two_window_on_all_event_error_stream"] = errs
print("detectors done", time.time() - T0, flush=True)

# 6 recovery
strategies = ("none", "boost", "reset", "oracle")
agg = {s: {"missed": [], "caught": [], "wrongly_raised": [], "missed_first10000": [], "missed_next20000": []} for s in strategies}
alarm_delay = []
for seed in range(1, 9):
    Sd = build(120000, seed=seed, change_at=60000)
    ch = change_index(Sd["events"], 60000)
    yd = Sd["y"]
    for s in strategies:
        pp, al = run_adaptive(Sd, s, ch, lam=4.0)
        c40 = confusion(pp, yd, 0.5, ch, ch + 40000)
        a10 = confusion(pp, yd, 0.5, ch, ch + 10000)
        a20 = confusion(pp, yd, 0.5, ch + 10000, ch + 30000)
        agg[s]["missed"].append(c40["missed"])
        agg[s]["caught"].append(c40["caught"])
        agg[s]["wrongly_raised"].append(c40["wrongly_raised"])
        agg[s]["missed_first10000"].append(a10["missed"])
        agg[s]["missed_next20000"].append(a20["missed"])
        if s == "boost":
            first = [a - ch for a in al if a >= ch]
            alarm_delay.append(first[0] if first else None)
rec = {}
for s in strategies:
    rec[s] = {k: r(np.mean(v), 2) for k, v in agg[s].items()}
    rec[s]["missed_per_seed"] = agg[s]["missed"]
out["recovery_8_seeds_first_40000_events_after_change"] = {"strategies": rec, "boost_alarm_delay_events": alarm_delay, "detector": "Page-Hinkley delta 0.05 lambda 4"}
curves = {}
for s in ("none", "boost"):
    pp, al = run_adaptive(S7, s, ch7, lam=4.0)
    rows7 = []
    for a in range(0, len(y7) - 5000, 5000):
        cc = confusion(pp, y7, 0.5, a, a + 5000)
        rows7.append({"start": a, "bad": cc["caught"] + cc["missed"], "missed": cc["missed"], "raised": cc["wrongly_raised"]})
    curves[s] = {"rows": rows7, "alarms": al}
out["recovery_curve_seed7"] = curves
ch_f = ch7
Xn7 = np.array(S7["X"])
yn7 = np.array(y7, dtype=float)
a7 = np.array(S7["amount"])
pre_n = ch_f
thr7 = float(np.quantile(a7[:20000], 0.99))
fl7 = a7[ch_f:ch_f + 60000] > thr7
yy7 = yn7[ch_f:ch_f + 60000]
rule_c = {"caught": int((fl7 & (yy7 == 1)).sum()), "wrongly_raised": int((fl7 & (yy7 == 0)).sum()), "missed": int((~fl7 & (yy7 == 1)).sum()), "tn": 0}
wts7 = np.where(yn7[:ch_f] == 1, W_POS, W_NEG)
wf, bf = batch_gd(Xn7[:ch_f], yn7[:ch_f], wts7, 3000, 1.0)
pf = list(batch_probs(Xn7, wf, bf))
res7 = {"amount_rule_fixed": counts_row(rule_c), "batch_frozen_at_change": counts_row(confusion(pf, y7, 0.5, ch_f, ch_f + 60000)), "online_constant_step": counts_row(confusion(pcon, y7, 0.5, ch_f, ch_f + 60000)), "online_settled_step": counts_row(confusion(pset, y7, 0.5, ch_f, ch_f + 60000))}
res7["batch_frozen_before_change_last_60000"] = counts_row(confusion(pf, y7, 0.5, ch_f - 60000, ch_f))
res7["amount_rule_before_change_last_60000"] = None
fl6 = a7[ch_f - 60000:ch_f] > thr7
yy6 = yn7[ch_f - 60000:ch_f]
res7["amount_rule_before_change_last_60000"] = counts_row({"caught": int((fl6 & (yy6 == 1)).sum()), "wrongly_raised": int((fl6 & (yy6 == 0)).sum()), "missed": int((~fl6 & (yy6 == 1)).sum()), "tn": 0})
out["after_change_first_60000_events_seed7"] = res7
out["runtime_seconds"] = r(time.time() - T0, 1)
json.dump(out, open(os.path.join(HERE, "measured_v4.json"), "w"), indent=1)
print("done", out["runtime_seconds"])
