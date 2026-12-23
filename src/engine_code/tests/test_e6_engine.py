import math
import pickle
from e6_events4 import make_events4
from e6_engine import Engine, DEFAULTS
from e6_twin import ExactEngine
from e6_harness import run_stream, shown, helper_for, engine_size
from e6_streams import add_duplicates, add_very_late, add_burst


def small_cfg(**kw):
    cfg = dict(cm_w=4096, cm_d=3, bloom_m=8192, bloom_k=7, windows_kept=100000)
    cfg.update(kw)
    return cfg


def stream(n=6000, seed=3, **kw):
    return make_events4(n, seed=seed, users=3000, **kw)


def test_engine_never_sees_truth():
    ev = stream(500)
    for e in ev:
        s = shown(e)
        assert set(s.keys()) == {"id", "event_time", "arrival_time", "user", "amount"}


def test_count_feature_never_below_exact_and_equal_when_table_large():
    ev = stream(6000)
    a = Engine(small_cfg(), helper_for(1))
    b = ExactEngine(small_cfg(), helper_for(1))
    ra, rb = run_stream(a, ev, 0.0), run_stream(b, ev, 0.0)
    below = 0
    same = 0
    for x, y in zip(ra, rb):
        if x["x"] is None:
            continue
        if x["x"][2] < y["x"][2] - 1e-12:
            below += 1
        if abs(x["x"][2] - y["x"][2]) < 1e-12:
            same += 1
    assert below == 0
    assert same > 0.97 * len(ra)


def test_tumbling_totals_match_exact_with_long_lateness():
    ev = stream(6000)
    a = Engine(small_cfg(), helper_for(1))
    b = ExactEngine(small_cfg(), helper_for(1))
    run_stream(a, ev, 0.0)
    run_stream(b, ev, 0.0)
    a.finish()
    b.finish()
    ta = dict(a.window_totals())
    tb = dict(b.window_totals())
    assert set(ta) == set(tb)
    for k in ta:
        assert abs(ta[k] - tb[k]) < 1e-9


def test_dedupe_catches_every_duplicate_within_the_window():
    ev = add_duplicates(stream(4000), 0.02, seed=5)
    a = Engine(small_cfg(), helper_for(1))
    rows = run_stream(a, ev, 0.0)
    seen = set()
    missed = 0
    for r in rows:
        if r["id"] in seen and r["action"] != "duplicate":
            missed += 1
        seen.add(r["id"])
    assert missed == 0


def test_dedupe_false_positive_rate_small_with_big_filter():
    ev = stream(6000)
    a = Engine(small_cfg(), helper_for(1))
    rows = run_stream(a, ev, 0.0)
    dropped = sum(1 for r in rows if r["action"] == "duplicate")
    assert dropped == 0


def test_very_late_events_are_counted_and_not_in_windows():
    ev = add_very_late(stream(6000), 0.05, 120.0, 200.0, seed=4)
    a = Engine(small_cfg(), helper_for(1))
    b = ExactEngine(small_cfg(), helper_for(1))
    run_stream(a, ev, 0.0)
    run_stream(b, ev, 0.0)
    assert a.stats()["too_old"] > 0
    assert a.stats()["too_old"] == b.stats()["too_old"]


def test_memory_stays_flat_after_the_window_fills():
    ev = stream(24000)
    a = Engine(small_cfg(windows_kept=50), helper_for(1))
    sizes = []
    h = run_stream(a, ev, 60.0, probe=lambda i, eng: sizes.append(engine_size(eng)) if i in (6000, 12000, 18000, 23999) else None)
    assert sizes[-1] < 1.15 * sizes[1]


def test_learner_matches_twin_when_features_match():
    ev = stream(6000)
    a = Engine(small_cfg(), helper_for(1))
    b = ExactEngine(small_cfg(), helper_for(1))
    run_stream(a, ev, 30.0)
    run_stream(b, ev, 30.0)
    wa = a.model.w + [a.model.b]
    wb = b.weights()
    for u, v in zip(wa, wb):
        assert abs(u - v) < 0.05


def test_labels_update_only_when_delivered():
    ev = stream(3000)
    a = Engine(small_cfg(), helper_for(1))
    run_stream(a, ev, 1e9)
    assert a.stats()["labels_used"] == 0
    assert a.model.w == [0.0, 0.0, 0.0]


def test_decision_follows_formula():
    from e6_decide import alert_threshold, ask_band
    a = Engine(small_cfg(), helper_for(1))
    lo, hi = a.band
    assert abs(lo - ask_band(100.0, 5.0, 1.0, 0.95)[0]) < 1e-12
    assert abs(a.threshold - alert_threshold(100.0, 5.0)) < 1e-12
    assert a.choose(lo * 0.5) == "ignore"
    assert a.choose((lo + hi) / 2) == "ask"
    assert a.choose(min(0.99, hi * 1.2)) == "alert"


def test_snapshot_roundtrip_gives_identical_future():
    ev = stream(6000)
    a = Engine(small_cfg(), helper_for(1))
    cut = 3000
    run_stream(a, ev[:cut], 30.0)
    blob = a.snapshot()
    ra = run_stream(a, ev[cut:], 30.0, resume=True)
    b = Engine.restore(blob, helper_for(1))
    rb = run_stream(b, ev[cut:], 30.0, resume=True)
    assert [r["action"] for r in ra] == [r["action"] for r in rb]
    assert [round(r["p"], 12) for r in ra] == [round(r["p"], 12) for r in rb]


def test_same_seed_same_decisions():
    ev = stream(3000)
    a = run_stream(Engine(small_cfg(), helper_for(1)), ev, 30.0)
    b = run_stream(Engine(small_cfg(), helper_for(1)), ev, 30.0)
    assert [r["action"] for r in a] == [r["action"] for r in b]


def test_twin_decisions_agree_on_most_events_with_default_sketches():
    ev = stream(8000)
    a = Engine(dict(windows_kept=100000), helper_for(1))
    b = ExactEngine(dict(windows_kept=100000), helper_for(1))
    ra = run_stream(a, ev, 30.0)
    rb = run_stream(b, ev, 30.0)
    same = sum(1 for x, y in zip(ra, rb) if x["action"] == y["action"])
    assert same > 0.97 * len(ra)


def test_drift_alarm_restarts_step_size():
    a = Engine(small_cfg(drift=True, drift_warm_pos=5), helper_for(1))
    a.model.k = 90000
    fired = 0
    for i in range(400):
        a.pending[i] = ([1.0, 0.0, 0.0], i >= 100, 0.1)
        a.label(i, True)
        if a.stats()["drift_alarms"] > 0:
            fired = i
            break
    assert fired > 0
    assert a.model.k < 90000


def test_cost_accounting_adds_up():
    ev = stream(5000)
    a = Engine(small_cfg(), helper_for(1))
    rows = run_stream(a, ev, 30.0)
    from e6_harness import score_rows
    s = score_rows(rows, 0, len(rows), DEFAULTS)
    assert abs(s["cost"] - (100.0 * s["missed"] + 5.0 * s["raised"] + 1.0 * s["asked"])) < 1e-9
    assert s["correct"] == s["n"] - s["missed"] - s["raised"]
