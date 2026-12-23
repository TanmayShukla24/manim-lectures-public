import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from drift import PageHinkley, TwoWindow, run_detector
from exact4 import ph_from_scratch, two_window_from_scratch


def bern(n, p, rng):
    return [1.0 if rng.random() < p else 0.0 for _ in range(n)]


def test_ph_equals_scratch_twin_on_random_sequences():
    rng = random.Random(1)
    for trial in range(6):
        xs = bern(300, 0.1, rng) + bern(300, 0.7, rng)
        for delta, lam in ((0.05, 3.0), (0.1, 5.0), (0.02, 8.0)):
            want = ph_from_scratch(xs, delta, lam)
            det = PageHinkley(delta, lam)
            got = None
            for k in range(len(xs)):
                if det.update(xs[k]):
                    got = k
                    break
            assert got == want


def test_ph_quiet_on_constant_input():
    det = PageHinkley(0.05, 5.0)
    for _ in range(5000):
        assert not det.update(0.1)


def test_ph_fires_soon_after_a_step():
    rng = random.Random(2)
    xs = bern(500, 0.05, rng) + bern(500, 0.9, rng)
    det = PageHinkley(0.05, 5.0)
    first = None
    for k in range(len(xs)):
        if det.update(xs[k]):
            first = k
            break
    assert first is not None
    assert 500 <= first < 560


def test_ph_direction_is_increase_only():
    rng = random.Random(3)
    xs = bern(400, 0.9, rng) + bern(400, 0.05, rng)
    det = PageHinkley(0.05, 5.0)
    for k in range(len(xs)):
        assert not det.update(xs[k])


def test_two_window_equals_scratch_twin():
    rng = random.Random(4)
    for trial in range(5):
        xs = bern(400, 0.1, rng) + bern(400, 0.6, rng)
        for n0, n1, delta in ((50, 50, 0.01), (80, 40, 0.05), (30, 30, 0.001)):
            want = two_window_from_scratch(xs, n0, n1, delta)
            det = TwoWindow(n0, n1, delta)
            got = None
            for k in range(len(xs)):
                if det.update(xs[k]):
                    got = k
                    break
            assert got == want


def test_two_window_epsilon_formula():
    det = TwoWindow(100, 50, 0.01)
    want = math.sqrt((1.0 / 100 + 1.0 / 50) / 2.0 * math.log(2.0 / 0.01))
    assert abs(det.eps - want) < 1e-12


def test_two_window_quiet_on_constant_input():
    det = TwoWindow(50, 50, 0.01)
    for _ in range(2000):
        assert not det.update(0.2)


def test_two_window_does_not_fire_before_windows_are_full():
    det = TwoWindow(40, 40, 0.01)
    for k in range(79):
        assert not det.update(1.0 if k > 40 else 0.0)


def test_run_detector_resets_after_alarm():
    rng = random.Random(5)
    xs = bern(1000, 0.05, rng) + bern(1000, 0.9, rng) + bern(1000, 0.05, rng)
    alarms = run_detector(xs, PageHinkley(0.05, 5.0))
    assert len(alarms) >= 1
    assert 1000 <= alarms[0] < 1100


def test_false_alarm_rate_falls_with_threshold():
    rng = random.Random(6)
    xs = bern(40000, 0.1, rng)
    counts = []
    for lam in (1.0, 3.0, 6.0):
        counts.append(len(run_detector(xs, PageHinkley(0.05, lam))))
    assert counts[0] >= counts[1] >= counts[2]
    assert counts[0] > counts[2]
