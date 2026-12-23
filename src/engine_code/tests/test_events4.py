import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from events import make_events
from events4 import make_events4


def test_defaults_identical_to_original():
    a = make_events(5000)
    b = make_events4(5000)
    assert a == b


def test_defaults_identical_other_params():
    a = make_events(3000, seed=3, bad_rate=0.02, users=100)
    b = make_events4(3000, seed=3, bad_rate=0.02, users=100)
    assert a == b


def test_same_seed_repeatable():
    a = make_events4(4000, seed=5, change_at=2000)
    b = make_events4(4000, seed=5, change_at=2000)
    assert a == b


def test_drift_before_change_equals_default():
    a = make_events4(6000, seed=11)
    b = make_events4(6000, seed=11, change_at=3000)
    first = [e for e in b if e["id"] < 3000]
    ref = [e for e in a if e["id"] < 3000]
    assert first == ref


def test_after_change_bad_amounts_are_ordinary_and_users_are_attackers():
    ev = make_events4(60000, seed=2, users=50000, change_at=30000)
    bad_after = [e for e in ev if e["bad"] and e["id"] >= 30000]
    assert len(bad_after) > 200
    mean_amount = sum(e["amount"] for e in bad_after) / len(bad_after)
    normal = [e["amount"] for e in ev if not e["bad"]]
    mean_normal = sum(normal) / len(normal)
    assert abs(mean_amount - mean_normal) < 0.25 * mean_normal
    for e in bad_after:
        assert e["user"] >= 0.6 * 50000


def test_bad_rate_after_change_is_about_one_percent():
    ev = make_events4(200000, seed=4, users=50000, change_at=100000)
    after = [e for e in ev if e["id"] >= 100000 or e["id"] >= 200000]
    n_after = len(after)
    nbad = sum(1 for e in after if e["bad"])
    rate = nbad / n_after
    assert 0.006 < rate < 0.016


def test_label_delay_key_only_when_asked():
    a = make_events4(100)
    assert "label_time" not in a[0]
    b = make_events4(100, label_delay=60.0)
    for e in b:
        assert abs(e["label_time"] - e["arrival_time"] - 60.0) < 1e-9


def test_sorted_by_arrival():
    ev = make_events4(20000, seed=9, change_at=10000)
    for i in range(len(ev) - 1):
        assert ev[i]["arrival_time"] <= ev[i + 1]["arrival_time"]
