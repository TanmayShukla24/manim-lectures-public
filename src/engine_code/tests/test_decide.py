import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from decide import alert_threshold, ask_band, expected_costs, Sweep, choose
from decide_exact import best_action_bruteforce, naive_single, naive_band


def test_threshold_formula_equals_bruteforce_choice_everywhere():
    rng = random.Random(1)
    for _ in range(300):
        c_miss = rng.uniform(5, 500)
        c_alarm = rng.uniform(0.5, 50)
        t = alert_threshold(c_miss, c_alarm)
        for k in range(1, 400):
            p = k / 400.0
            if abs(p - t) < 1e-9:
                continue
            want = "alert" if (1 - p) * c_alarm < p * c_miss else "ignore"
            got = "alert" if p >= t else "ignore"
            assert want == got


def test_threshold_is_where_two_expected_costs_are_equal():
    rng = random.Random(2)
    for _ in range(200):
        c_miss = rng.uniform(5, 500)
        c_alarm = rng.uniform(0.5, 50)
        t = alert_threshold(c_miss, c_alarm)
        assert abs(t * c_miss - (1 - t) * c_alarm) < 1e-9


def test_band_matches_bruteforce_best_action():
    rng = random.Random(3)
    checked = 0
    for _ in range(200):
        c_miss = rng.uniform(20, 500)
        c_alarm = rng.uniform(1, 30)
        c_call = rng.uniform(0.1, 10)
        r = rng.uniform(0.6, 0.999)
        band = ask_band(c_miss, c_alarm, c_call, r)
        for k in range(1, 500):
            p = k / 500.0
            want = best_action_bruteforce(p, c_miss, c_alarm, c_call, r)
            got = choose(p, band, alert_threshold(c_miss, c_alarm))
            ic, ac, qc = expected_costs(p, c_miss, c_alarm, c_call, r)
            if abs(ic - qc) < 1e-7 or abs(ac - qc) < 1e-7 or abs(ic - ac) < 1e-7:
                continue
            assert want == got
            checked += 1
    assert checked > 50000


def test_band_edges_are_where_costs_tie():
    rng = random.Random(4)
    for _ in range(200):
        c_miss = rng.uniform(20, 500)
        c_alarm = rng.uniform(1, 30)
        c_call = rng.uniform(0.1, 5)
        r = rng.uniform(0.8, 0.999)
        band = ask_band(c_miss, c_alarm, c_call, r)
        if band is None:
            continue
        lo, hi = band
        ic, ac, qc = expected_costs(lo, c_miss, c_alarm, c_call, r)
        assert abs(ic - qc) < 1e-9
        ic, ac, qc = expected_costs(hi, c_miss, c_alarm, c_call, r)
        assert abs(ac - qc) < 1e-9


def test_no_band_when_help_costs_more_than_it_can_save():
    assert ask_band(100.0, 5.0, 5.0, 0.95) is None
    assert ask_band(100.0, 5.0, 6.0, 0.99) is None
    assert ask_band(100.0, 5.0, 1.0, 0.95) is not None


def test_perfect_helper_band_is_call_cost_over_stakes():
    lo, hi = ask_band(100.0, 5.0, 1.0, 1.0)
    assert abs(lo - 1.0 / 100.0) < 1e-12
    assert abs(hi - (5.0 - 1.0) / 5.0) < 1e-12


def make_rows(n, seed):
    rng = random.Random(seed)
    ps = []
    ys = []
    us = []
    for _ in range(n):
        p = rng.random() ** 3
        ps.append(p)
        ys.append(rng.random() < p)
        us.append(rng.random())
    return ps, ys, us


def test_sweep_single_equals_naive_loop():
    ps, ys, us = make_rows(3000, 5)
    sw = Sweep(ps, ys, us)
    for t in [0.0, 0.01, 0.05, 0.2, 0.5, 0.9, 1.01]:
        a = sw.single(t, 100.0, 5.0)
        b = naive_single(ps, ys, t, 100.0, 5.0)
        assert a["caught"] == b["caught"] and a["raised"] == b["raised"] and a["missed"] == b["missed"]
        assert abs(a["cost"] - b["cost"]) < 1e-9


def test_sweep_band_equals_naive_loop():
    ps, ys, us = make_rows(3000, 6)
    sw = Sweep(ps, ys, us)
    for lo, hi in [(0.01, 0.4), (0.0, 0.2), (0.05, 0.05), (0.2, 1.01), (0.001, 0.9)]:
        for r in [0.8, 0.95, 1.0]:
            a = sw.band(lo, hi, 100.0, 5.0, 1.0, r)
            b = naive_band(ps, ys, us, lo, hi, 100.0, 5.0, 1.0, r)
            for k in ["caught", "raised", "missed", "asked"]:
                assert a[k] == b[k]
            assert abs(a["cost"] - b["cost"]) < 1e-9
