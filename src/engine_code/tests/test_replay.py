import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from events import make_events
from scorer import OnlineScorer
from replay import replay, SEEN_KEYS
from replay_exact import replay_exact


def mk():
    return OnlineScorer(w_pos=10.0, lr=0.02)


def test_engine_sees_only_allowed_fields():
    ev = make_events(300, seed=2)
    seen = []

    class Spy:
        def score(self, e):
            seen.append(set(e.keys()))
            return 0.5, [1.0, 0.0, 0.0]

        def learn(self, x, y):
            pass

    replay(ev, Spy, 10.0)
    assert len(seen) == 300
    for ks in seen:
        assert ks == set(SEEN_KEYS)
        assert "bad" not in ks


def test_label_released_only_after_delay():
    ev = make_events(4000, seed=2)
    arr = {e["id"]: e["arrival_time"] for e in ev}
    for D in [0.0, 5.0, 120.0]:
        rows, log = replay(ev, mk, D)
        assert len(rows) == len(ev)
        for now, release, i in log:
            assert abs(release - (arr[i] + D)) < 1e-9
            assert release <= now + 1e-12
        learned = set(i for _, _, i in log)
        assert len(learned) == len(log)


def test_replay_equals_slow_twin():
    ev = make_events(3000, seed=5)
    for D in [0.0, 7.0, 200.0]:
        rows, log = replay(ev, mk, D)
        rows2, log2 = replay_exact(ev, mk, D)
        assert [r["id"] for r in rows] == [r["id"] for r in rows2]
        for a, b in zip(rows, rows2):
            assert a["p"] == b["p"]
        assert [i for _, _, i in log] == [i for _, _, i in log2]


def test_no_leak_changing_future_labels_changes_no_earlier_score():
    ev = make_events(6000, seed=6)
    for D in [0.0, 30.0, 100.0]:
        rows, _ = replay(ev, mk, D)
        cut = 3000
        ev2 = [dict(e) for e in ev]
        rng = random.Random(1)
        for k in range(cut, len(ev2)):
            ev2[k]["bad"] = rng.random() < 0.5
        rows2, _ = replay(ev2, mk, D)
        for k in range(cut):
            assert rows[k]["p"] == rows2[k]["p"]
        assert any(rows[k]["p"] != rows2[k]["p"] for k in range(cut, len(ev)))


def test_no_leak_labels_not_yet_released_cannot_change_a_decision():
    ev = make_events(6000, seed=7)
    D = 300.0
    rows, _ = replay(ev, mk, D)
    T = ev[3500]["arrival_time"]
    ev2 = [dict(e) for e in ev]
    flipped = 0
    for e in ev2:
        if e["arrival_time"] + D > T:
            e["bad"] = not e["bad"]
            flipped += 1
    assert flipped > 500
    rows2, _ = replay(ev2, mk, D)
    for k in range(len(ev)):
        if ev[k]["arrival_time"] <= T:
            assert rows[k]["p"] == rows2[k]["p"]


def test_zero_delay_still_does_not_learn_the_event_being_scored():
    ev = make_events(2000, seed=8)
    rows, _ = replay(ev, mk, 0.0)
    ev2 = [dict(e) for e in ev]
    for k in range(1000, 1001):
        ev2[k]["bad"] = not ev2[k]["bad"]
    rows2, _ = replay(ev2, mk, 0.0)
    for k in range(0, 1001):
        assert rows[k]["p"] == rows2[k]["p"]


def test_prior_correction_brings_average_score_near_true_rate():
    from calib import prior_correct
    ev = make_events(80000, seed=11)
    rows, _ = replay(ev, mk, 0.0)
    late = rows[20000:]
    rate = sum(1 for r in late if r["bad"]) / len(late)
    raw = sum(r["p"] for r in late) / len(late)
    fixed = sum(prior_correct(r["p"], 10.0) for r in late) / len(late)
    assert raw > 2.0 * rate
    assert abs(fixed - rate) < 0.3 * rate
