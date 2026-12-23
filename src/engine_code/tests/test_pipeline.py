import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pipeline import build, run_adaptive, new_settled, change_index, miss_stream, W_POS, W_NEG
from learner import SettledLogReg, OnlineLogReg, run_prequential, confusion


def test_settled_step_follows_formula_and_floor():
    m = SettledLogReg(3, 0.01, 1.0, 1.0, T=100.0, floor=0.001)
    m.k = 100
    assert abs(m.step() - 0.005) < 1e-12
    m.k = 10 ** 7
    assert m.step() == 0.001


def test_restart_resets_schedule_and_optionally_weights():
    m = SettledLogReg(3, 0.01)
    for _ in range(50):
        m.update([1.0, 0.5, -0.2], 1)
    assert m.k == 50 and abs(m.b) > 0
    m.restart(False)
    assert m.k == 0 and abs(m.b) > 0
    m.restart(True)
    assert m.b == 0.0 and all(v == 0.0 for v in m.w)


def test_build_is_repeatable_and_features_have_three_columns():
    a = build(3000, seed=4)
    b = build(3000, seed=4)
    assert a["X"] == b["X"] and a["y"] == b["y"]
    assert len(a["X"][0]) == 3


def test_adaptive_none_equals_plain_prequential():
    S = build(20000, seed=2)
    p1, al = run_adaptive(S, "none")
    p2 = run_prequential(S["X"], S["y"], S["t"], new_settled(), 0.0)
    assert al == []
    assert p1 == p2


def test_boost_fires_and_restarts_after_change_and_misses_less():
    S = build(120000, seed=1, change_at=60000)
    ev = S["events"]
    y = S["y"]
    ch = change_index(ev, 60000)
    pn, an = run_adaptive(S, "none", ch)
    pb, ab = run_adaptive(S, "boost", ch)
    assert an == []
    assert len(ab) >= 1
    assert all(a >= ch for a in ab)
    mn = confusion(pn, y, 0.5, ch, ch + 40000)["missed"]
    mb = confusion(pb, y, 0.5, ch, ch + 40000)["missed"]
    assert mb < mn


def test_miss_stream_marks_positives_only():
    y = [0, 1, 0, 1, 1]
    p = [0.9, 0.2, 0.9, 0.8, 0.4]
    pos, xs = miss_stream(y, p)
    assert pos == [1, 3, 4]
    assert xs == [1.0, 0.0, 1.0]
