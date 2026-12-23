from e6_events4 import make_events4
from e6_streams import add_duplicates, add_very_late, add_burst
from e6_harness import shown


def base(n=3000):
    return make_events4(n, seed=3, users=3000)


def test_duplicates_share_ids_and_arrive_later():
    ev = base()
    out = add_duplicates(ev, 0.05, seed=2)
    ids = {}
    for e in out:
        ids.setdefault(e["id"], []).append(e)
    dup = [v for v in ids.values() if len(v) == 2]
    assert 0.03 * len(ev) < len(dup) < 0.07 * len(ev)
    for v in dup:
        assert v[0]["event_time"] == v[1]["event_time"]
        assert v[0]["arrival_time"] != v[1]["arrival_time"]


def test_output_is_sorted_by_arrival():
    ev = add_very_late(add_duplicates(base(), 0.02, seed=1), 0.02, 100.0, 150.0, seed=1)
    for i in range(len(ev) - 1):
        assert ev[i]["arrival_time"] <= ev[i + 1]["arrival_time"]


def test_very_late_adds_delay_to_a_share():
    ev = base()
    out = add_very_late(ev, 0.05, 120.0, 200.0, seed=1)
    n = sum(1 for e in out if e["arrival_time"] - e["event_time"] >= 120.0)
    assert 0.03 * len(ev) < n < 0.07 * len(ev)
    assert len(out) == len(ev)


def test_burst_compresses_a_stretch_and_keeps_count():
    ev = base(5000)
    t0 = ev[1000]["event_time"]
    t1 = t0 + 100.0
    out = add_burst(ev, t0, t1, 10.0)
    assert len(out) == len(ev)
    span_old = max(e["event_time"] for e in ev) - min(e["event_time"] for e in ev)
    span_new = max(e["event_time"] for e in out) - min(e["event_time"] for e in out)
    assert abs((span_old - span_new) - 90.0) < 1e-6
    n_old = sum(1 for e in ev if t0 <= e["event_time"] < t1)
    n_new = sum(1 for e in out if t0 <= e["event_time"] < t0 + 10.0)
    assert abs(n_new - n_old) <= 1


def test_transforms_do_not_touch_truth_fields():
    ev = base()
    out = add_burst(ev, 100.0, 200.0, 5.0)
    a = sorted((e["id"], e["bad"], e["amount"], e["user"]) for e in ev)
    b = sorted((e["id"], e["bad"], e["amount"], e["user"]) for e in out)
    assert a == b
