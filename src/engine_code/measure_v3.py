import json
import math
import sys
import time

from events import make_events
from seedhash import hash64, slot
from countmin import CountMin, size_for
from bloom import Bloom, best_k, theory_fp
from ddsketch import DDSketch
from sketchring import SketchRing
from exact_twins import exact_counts, exact_set, exact_quantile_sorted, exact_window_events

out = {}
N = 100000
ev = make_events(N)
ex = exact_counts(ev)
users = sorted(ex)
D = len(users)
out["stream"] = {"events": N, "distinct_users": D, "top_user_count": max(ex.values()), "median_user_count": sorted(ex.values())[D // 2],
                 "users_seen_once": sum(1 for u in ex if ex[u] == 1), "event_seconds": round(ev[-1]["event_time"], 1)}

h = {}
h["repeatable"] = hash64(123456, 7) == hash64(123456, 7)
h["seed_changes_value"] = hash64(123456, 7) != hash64(123456, 8)
cells = [0] * 64
for u in range(100000):
    cells[slot(u, 3, 64)] += 1
expect = 100000 / 64
chi = 0.0
for c in cells:
    chi += (c - expect) ** 2 / expect
h["chi_square_64_cells"] = round(chi, 1)
h["chi_square_expected_about"] = 63
tot = 0
for u in range(5000):
    tot += bin(hash64(u, 5) ^ hash64(u ^ 1, 5)).count("1")
h["avalanche_mean_bits_flipped_of_64"] = round(tot / 5000, 2)
rows = []
for w in [64, 272, 1000, 5000, 20000]:
    seen = {}
    for u in users:
        c = slot(u, 17, w)
        seen[c] = seen.get(c, 0) + 1
    shared = 0
    for u in users:
        if seen[slot(u, 17, w)] > 1:
            shared += 1
    theory = 1.0 - (1.0 - 1.0 / w) ** (D - 1)
    rows.append({"cells": w, "users_sharing_a_cell_pct": round(100 * shared / D, 1), "theory_pct": round(100 * theory, 1)})
h["collisions"] = rows
out["hash"] = h

cfgs = [(50, 1), (50, 3), (100, 3), (272, 1), (272, 2), (272, 5), (272, 8), (500, 5), (1000, 5), (2719, 5)]
seeds = [1, 2, 3, 4, 5]
top = sorted(users, key=lambda u: -ex[u])
top10 = top[:10]
rows = []
for (w, d) in cfgs:
    eps = math.e / w
    bound = eps * N
    over_sum = 0.0
    over_n = 0
    worst = 0
    viol = 0
    minover = 10 ** 9
    seed_means = []
    heavy_rel = []
    rare_over = []
    for s in seeds:
        cm = CountMin(w, d, s)
        for e in ev:
            cm.add(e["user"])
        sm = 0.0
        for u in users:
            o = cm.estimate(u) - ex[u]
            minover = min(minover, o)
            over_sum += o
            sm += o
            over_n += 1
            worst = max(worst, o)
            if o > bound:
                viol += 1
            if ex[u] <= 5:
                rare_over.append(o)
        seed_means.append(sm / D)
        for u in top10:
            heavy_rel.append((cm.estimate(u) - ex[u]) / ex[u])
    rows.append({"w": w, "d": d, "counters": w * d, "eps": round(eps, 4), "bound_eps_N": round(bound, 1), "delta_theory": round(math.exp(-d), 4),
                 "mean_overestimate": round(over_sum / over_n, 1), "seed_mean_min": round(min(seed_means), 1), "seed_mean_max": round(max(seed_means), 1),
                 "worst_overestimate": worst, "violation_rate": round(viol / over_n, 5), "min_overestimate": minover,
                 "top10_mean_rel_error_pct": round(100 * sum(heavy_rel) / len(heavy_rel), 2),
                 "rare_users_mean_overestimate": round(sum(rare_over) / len(rare_over), 1)})
    print("cm", w, d, flush=True)
cmo = {"configs": rows, "textbook_size_eps0.01_delta0.01": list(size_for(0.01, 0.01)), "textbook_size_eps0.001_delta0.01": list(size_for(0.001, 0.01))}

hh = []
for (w, d) in [(50, 3), (272, 5), (1000, 5)]:
    cm = CountMin(w, d, 1)
    cand = {}
    for e in ev:
        u = e["user"]
        cm.add(u)
        est = cm.estimate(u)
        if u in cand:
            cand[u] = est
        elif len(cand) < 10:
            cand[u] = est
        else:
            low = None
            for c in cand:
                if low is None or cand[c] < cand[low]:
                    low = c
            if est > cand[low]:
                del cand[low]
                cand[u] = est
    ranked = sorted(cand, key=lambda c: -cand[c])
    found = len(set(ranked) & set(top10))
    same_order = 0
    for i in range(10):
        if ranked[i] == top10[i]:
            same_order += 1
    errs = [cm.estimate(u) - ex[u] for u in top10]
    hh.append({"w": w, "d": d, "top10_found": found, "same_rank_positions": same_order, "mean_count_error_top10": round(sum(errs) / 10, 1)})
cmo["heavy_hitters"] = hh
cmo["true_top10_counts"] = [ex[u] for u in top10]
cmo["true_top14_counts"] = sorted(ex.values(), reverse=True)[:14]

ev2 = make_events(N, seed=7, users=1000000)
ex2 = exact_counts(ev2)
d2 = list(ex2)
cm = CountMin(272, 5, 1)
for e in ev2:
    cm.add(e["user"])
o2 = 0.0
w2 = 0
for u in d2:
    o = cm.estimate(u) - ex2[u]
    o2 += o
    w2 = max(w2, o)
cmo["large_key_space"] = {"users_range": 1000000, "distinct_users_seen": len(d2), "exact_dict_entries": len(d2), "sketch_counters": 272 * 5,
                          "mean_overestimate": round(o2 / len(d2), 1), "worst_overestimate": w2, "bound_eps_N": round(math.e / 272 * N, 1),
                          "mean_true_count": round(N / len(d2), 2)}
dd = {}
for u in range(5):
    dd[u] = 1
cmo["exact_dict_bytes_python"] = sys.getsizeof(ex)

target = 10 ** 6 + 7
adv = []
for d in [1, 2]:
    cm = CountMin(272, d, 1)
    keys = []
    cand = 0
    tries = 0
    want = 20
    tcells = []
    for j in range(d):
        tcells.append(slot(target, 1 * 1000 + j, 272))
    while len(keys) < want:
        cand += 1
        k = target + cand
        tries += 1
        ok = True
        for j in range(d):
            if slot(k, 1 * 1000 + j, 272) != tcells[j]:
                ok = False
                break
        if ok:
            keys.append(k)
    for k in keys:
        cm.add(k, 50)
    adv.append({"rows": d, "attack_keys": want, "tries_needed": tries, "target_true_count": 0, "target_estimate_after_attack": cm.estimate(target)})
adv.append({"rows": 5, "expected_tries_per_key": 272 ** 5, "note": "arithmetic only"})
cmo["adversary_known_hash"] = adv
out["countmin"] = cmo

seen_set = exact_set(ev)
unseen = list(range(10 ** 7, 10 ** 7 + 100000))
rows = []
for k in range(1, 13):
    m = 8 * D
    bf = Bloom(m, k, 3)
    for u in users:
        bf.add(u)
    hits = 0
    for u in unseen:
        if bf.contains(u):
            hits += 1
    rows.append({"bits_per_item": 8, "m": m, "k": k, "measured_fp_pct": round(100 * hits / len(unseen), 3), "theory_fp_pct": round(100 * theory_fp(m, k, D), 3)})
bl = {"n": D, "k_sweep_at_8_bits_per_item": rows}
rows = []
for r in [2, 4, 6, 8, 10, 12, 16]:
    m = r * D
    k = best_k(m, D)
    bf = Bloom(m, k, 3)
    for u in users:
        bf.add(u)
    hits = 0
    for u in unseen:
        if bf.contains(u):
            hits += 1
    miss = 0
    for u in users:
        if not bf.contains(u):
            miss += 1
    rows.append({"bits_per_item": r, "m": m, "best_k": k, "measured_fp_pct": round(100 * hits / len(unseen), 3), "theory_fp_pct": round(100 * theory_fp(m, k, D), 3),
                 "false_negatives": miss, "bytes": m // 8, "fraction_bits_set": round(bf.ones() / m, 3), "halved_rule_pct": round(100 * 0.6185 ** r, 3)})
    print("bloom", r, flush=True)
bl["best_k_by_ratio"] = rows
m = 10 * D
k = best_k(m, D)
bf = Bloom(m, k, 3)
seen = set()
new_users = 0
wrong_seen = 0
repeat_missed = 0
repeats = 0
for e in ev:
    u = e["user"]
    flag = bf.contains(u)
    if u in seen:
        repeats += 1
        if not flag:
            repeat_missed += 1
    else:
        new_users += 1
        if flag:
            wrong_seen += 1
    seen.add(u)
    bf.add(u)
bl["stream_seen_before"] = {"bits_per_item": 10, "k": k, "events": N, "first_time_users": new_users, "first_timers_wrongly_called_seen": wrong_seen,
                            "wrongly_seen_pct": round(100 * wrong_seen / new_users, 2), "repeat_events": repeats, "repeats_missed": repeat_missed,
                            "filter_bytes": m // 8, "python_set_bytes": sys.getsizeof(seen), "minimum_bytes_32bit_ids": 4 * D}
bf = Bloom(8000, 6, 4)
for u in range(1000):
    bf.add(u)
for p in bf.positions(0):
    bf.clear_bit(p)
lost = 0
for u in range(1, 1000):
    if not bf.contains(u):
        lost += 1
bl["delete_by_clearing"] = {"items": 1000, "m": 8000, "k": 6, "deleted_one_item": 0, "other_items_now_lost": lost}
out["bloom"] = bl

srt = sorted(e["amount"] for e in ev)
amt = [e["amount"] for e in ev]
rows = []
for alpha in [0.01, 0.02, 0.05]:
    sk = DDSketch(alpha)
    for x in amt:
        sk.add(x)
    qs = {}
    for q in [0.5, 0.9, 0.99, 0.999]:
        t = exact_quantile_sorted(srt, q)
        g = sk.quantile(q)
        qs[str(q)] = {"exact": round(t, 3), "sketch": round(g, 3), "rel_error_pct": round(100 * abs(g - t) / t, 3)}
    worst = 0.0
    for i in range(1, 1000):
        q = i / 1000.0
        t = exact_quantile_sorted(srt, q)
        g = sk.quantile(q)
        worst = max(worst, abs(g - t) / t)
    theory_b = int(math.ceil(math.log(srt[-1] / srt[0]) / sk.lg)) + 1
    rows.append({"alpha_pct": 100 * alpha, "gamma": round(sk.gamma, 5), "buckets_used": len(sk.counts), "buckets_range_bound": theory_b, "values_in_exact_list": N,
                 "quantiles": qs, "worst_rel_error_over_999_quantiles_pct": round(100 * worst, 3)})
out["ddsketch"] = {"rows": rows, "min_amount": round(srt[0], 3), "max_amount": round(srt[-1], 3)}
sk = DDSketch(0.01)
for x in amt:
    sk.add(x)
thr = sk.quantile(0.99)
flagged = 0
flagged_bad = 0
bad_total = 0
for e in ev:
    if e["bad"]:
        bad_total += 1
    if e["amount"] > thr:
        flagged += 1
        if e["bad"]:
            flagged_bad += 1
out["ddsketch"]["above_p99"] = {"threshold": round(thr, 2), "flagged": flagged, "flagged_that_are_bad": flagged_bad, "bad_total": bad_total,
                                "precision_pct": round(100 * flagged_bad / flagged, 1), "recall_pct": round(100 * flagged_bad / bad_total, 1)}


sk5 = DDSketch(0.05)
for x in amt:
    sk5.add(x)
idxs = sorted(sk5.counts)
out["ddsketch"]["hist_alpha5"] = {"indices": idxs, "counts": [sk5.counts[i] for i in idxs]}

t0 = time.perf_counter()
cm = CountMin(272, 5, 1)
for e in ev:
    cm.add(e["user"])
t1 = time.perf_counter()
bf = Bloom(10 * D, 7, 1)
for e in ev:
    bf.add(e["user"])
t2 = time.perf_counter()
sk = DDSketch(0.01)
for e in ev:
    sk.add(e["amount"])
t3 = time.perf_counter()
out["speed_this_machine_us_per_event"] = {"countmin_272x5": round(1e6 * (t1 - t0) / N, 2), "bloom_10bits_k7": round(1e6 * (t2 - t1) / N, 2), "ddsketch_1pct": round(1e6 * (t3 - t2) / N, 2)}

halfA = CountMin(272, 5, 9)
halfB = CountMin(272, 5, 9)
whole = CountMin(272, 5, 9)
bA = Bloom(10 * D, 7, 9)
bB = Bloom(10 * D, 7, 9)
bW = Bloom(10 * D, 7, 9)
dA = DDSketch(0.01)
dB = DDSketch(0.01)
dW = DDSketch(0.01)
for i, e in enumerate(ev):
    whole.add(e["user"])
    bW.add(e["user"])
    dW.add(e["amount"])
    if i < N // 2:
        halfA.add(e["user"])
        bA.add(e["user"])
        dA.add(e["amount"])
    else:
        halfB.add(e["user"])
        bB.add(e["user"])
        dB.add(e["amount"])
halfA.merge(halfB)
bA.merge(bB)
dA.merge(dB)
out["merge"] = {"countmin_tables_equal": halfA.table == whole.table, "bloom_bits_equal": bA.bits == bW.bits, "ddsketch_counts_equal": dA.counts == dW.counts,
                "ddsketch_quantiles_equal": all(dA.quantile(q) == dW.quantile(q) for q in [0.5, 0.9, 0.99])}

W = 60.0
ring_cm = SketchRing(W, 1.0, lambda: CountMin(128, 4, 6))
ring_bf = SketchRing(W, 1.0, lambda: Bloom(8192, 6, 8))
ring_bs = SketchRing(W, 1.0, lambda: Bloom(512, 4, 8))
ring_dd = SketchRing(W, 1.0, lambda: DDSketch(0.02))
qn = 0
over_sum = 0.0
over_cnt = 0
over_worst = 0
under = 0
fp_hits = 0
fp_probes = 0
fp_hits_small = 0
fn = 0
n_win = []
dist_win = []
dd_worst = {"0.5": 0.0, "0.9": 0.0, "0.99": 0.0}
for i, e in enumerate(ev):
    for ring, val in [(ring_cm, e["user"]), (ring_bf, e["user"]), (ring_bs, e["user"])]:
        sk = ring.slot_for(e["event_time"])
        if sk is not None:
            sk.add(val)
    sk = ring_dd.slot_for(e["event_time"])
    if sk is not None:
        sk.add(e["amount"])
    if i % 5000 == 4999 and i > 5000:
        kmin, kmax = ring_cm.key_range()
        inw = exact_window_events(ev[: i + 1], 1.0, kmin, kmax)
        wc = exact_counts(inw)
        n_win.append(len(inw))
        dist_win.append(len(wc))
        mc = ring_cm.query()
        for u in wc:
            o = mc.estimate(u) - wc[u]
            if o < 0:
                under += 1
            over_sum += o
            over_cnt += 1
            over_worst = max(over_worst, o)
        mb = ring_bf.query()
        ms = ring_bs.query()
        for u in users:
            if u not in wc:
                fp_probes += 1
                if mb.contains(u):
                    fp_hits += 1
                if ms.contains(u):
                    fp_hits_small += 1
        for u in wc:
            if not mb.contains(u):
                fn += 1
        md = ring_dd.query()
        vals = sorted(x["amount"] for x in inw)
        for q in [0.5, 0.9, 0.99]:
            t = exact_quantile_sorted(vals, q)
            g = md.quantile(q)
            dd_worst[str(q)] = max(dd_worst[str(q)], abs(g - t) / t)
        qn += 1
mean_win = sum(n_win) / len(n_win)
mean_dist = sum(dist_win) / len(dist_win)
out["window_ring"] = {"window_s": 60, "bucket_s": 1, "slots": ring_cm.n, "queries": qn, "mean_events_in_window": round(mean_win, 1), "mean_distinct_users_in_window": round(mean_dist, 1),
                      "too_old_events": ring_cm.too_old,
                      "countmin": {"w": 128, "d": 4, "counters_in_ring": ring_cm.n * 128 * 4, "eps_times_window_events": round(math.e / 128 * mean_win, 1), "underestimates": under,
                                   "mean_overestimate": round(over_sum / over_cnt, 2), "worst_overestimate": over_worst},
                      "bloom_big": {"m_per_bucket": 8192, "k": 6, "bits_in_ring": ring_bf.n * 8192, "false_positive_pct": round(100 * fp_hits / fp_probes, 2),
                                    "theory_fp_pct": round(100 * theory_fp(8192, 6, mean_dist), 2), "false_negatives": fn},
                      "bloom_small": {"m_per_bucket": 512, "k": 4, "false_positive_pct": round(100 * fp_hits_small / fp_probes, 2), "theory_fp_pct": round(100 * theory_fp(512, 4, mean_dist), 2)},
                      "ddsketch": {"alpha_pct": 2, "worst_rel_error_pct": {k: round(100 * v, 3) for k, v in dd_worst.items()}},
                      "exact_events_per_minute_at_10_per_s": 600, "exact_events_per_minute_at_1000_per_s_arithmetic": 60000}

mem = []
mem.append({"sketch": "Count-Min 272x5", "memory": "1,360 counters", "bytes_if_4_byte_counters": 1360 * 4, "exact_twin": "dict of %d users" % D, "exact_entries": D,
            "error": "mean overestimate %.1f of a bound %.0f" % ([r for r in cmo["configs"] if r["w"] == 272 and r["d"] == 5][0]["mean_overestimate"], math.e / 272 * N)})
mem.append({"sketch": "Bloom 10 bits per user", "memory": "%d bits" % (10 * D), "bytes": 10 * D // 8, "exact_twin": "set of %d users" % D,
            "error": "false positives %.2f pct, never a false negative" % [r for r in bl["best_k_by_ratio"] if r["bits_per_item"] == 10][0]["measured_fp_pct"]})
r1 = out["ddsketch"]["rows"][0]
mem.append({"sketch": "DDSketch 1 pct", "memory": "%d buckets" % r1["buckets_used"], "bytes_if_8_bytes_per_bucket": 8 * r1["buckets_used"], "exact_twin": "sorted list of %d amounts" % N, "error": "relative error at most 1 pct"})
out["memory_table"] = mem

ex_out = {}
first = [e["user"] for e in ev[:10]]
cmx = CountMin(8, 3, 1)
for u in first:
    cmx.add(u)
cells = {}
est = {}
tru = {}
for u in sorted(set(first)):
    cells[str(u)] = [slot(u, 1000 + j, 8) for j in range(3)]
    est[str(u)] = cmx.estimate(u)
    tru[str(u)] = first.count(u)
ex_out["countmin"] = {"w": 8, "d": 3, "events_users": first, "table": cmx.table, "cells": cells, "estimate": est, "true": tru}
bfx = Bloom(24, 3, 1)
inset = [7, 113, 163, 212]
for u in inset:
    bfx.add(u)
cellsb = {}
for u in inset:
    cellsb[str(u)] = bfx.positions(u)
fp_user = None
tn_user = None
for u in range(1000, 5000):
    if bfx.contains(u) and fp_user is None:
        fp_user = u
    if not bfx.contains(u) and tn_user is None:
        tn_user = u
    if fp_user is not None and tn_user is not None:
        break
bitsx = []
for p in range(24):
    bitsx.append((bfx.bits[p // 8] >> (p % 8)) & 1)
ex_out["bloom"] = {"m": 24, "k": 3, "added": inset, "positions": cellsb, "bits": bitsx, "false_positive_user": fp_user, "fp_positions": bfx.positions(fp_user),
                   "true_negative_user": tn_user, "tn_positions": bfx.positions(tn_user)}
ddx = DDSketch(0.1)
amts = [round(e["amount"], 1) for e in ev[:10]]
rows_dd = []
for a in amts:
    ddx.add(a)
    rows_dd.append({"amount": a, "index": ddx.index(a), "representative": round(ddx.value(ddx.index(a)), 2)})
srt10 = sorted(amts)
ex_out["ddsketch"] = {"alpha": 0.1, "gamma": round(ddx.gamma, 4), "values": rows_dd, "sorted": srt10, "p50_exact": srt10[int(0.5 * 9)], "p50_sketch": round(ddx.quantile(0.5), 2),
                      "p90_exact": srt10[int(0.9 * 9)], "p90_sketch": round(ddx.quantile(0.9), 2), "counts": {str(k): v for k, v in sorted(ddx.counts.items())}}
out["examples"] = ex_out

json.dump(out, open("measured_v3.json", "w"), indent=1)
print("done")
