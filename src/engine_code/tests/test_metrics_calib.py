import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from metrics import counts, precision, recall, do_nothing_share
from metrics_exact import counts_by_sets
from calib import reliability, prior_correct, EDGES
from calib_exact import reliability_slow


def test_counts_equal_set_version():
    rng = random.Random(1)
    for _ in range(50):
        n = rng.randint(1, 300)
        ys = [rng.random() < 0.2 for _ in range(n)]
        ds = [rng.random() < 0.3 for _ in range(n)]
        assert counts(ds, ys) == counts_by_sets(ds, ys)


def test_precision_recall_hand_example():
    ys = [True] * 10 + [False] * 90
    ds = [True] * 7 + [False] * 3 + [True] * 5 + [False] * 85
    c = counts(ds, ys)
    assert (c["caught"], c["raised"], c["missed"]) == (7, 5, 3)
    assert abs(precision(c) - 7 / 12) < 1e-12
    assert abs(recall(c) - 0.7) < 1e-12


def test_flagging_nothing_looks_right_but_catches_nothing():
    ys = [True] * 10 + [False] * 990
    ds = [False] * 1000
    c = counts(ds, ys)
    assert abs(do_nothing_share(ys) - 0.99) < 1e-12
    assert c["caught"] == 0 and recall(c) == 0.0


def test_reliability_equals_slow_version_and_conserves_counts():
    rng = random.Random(2)
    ps = [rng.random() ** 3 for _ in range(5000)]
    ys = [rng.random() < p for p in ps]
    a = reliability(ps, ys, EDGES)
    b = reliability_slow(ps, ys, EDGES)
    assert sum(x["n"] for x in a) == len(ps)
    for x, y in zip(a, b):
        assert x["n"] == y["n"]
        assert abs(x["mean_p"] - y["mean_p"]) < 1e-12
        assert abs(x["rate"] - y["rate"]) < 1e-12


def test_calibrated_scores_have_matching_rates():
    rng = random.Random(3)
    ps = [rng.random() ** 3 for _ in range(200000)]
    ys = [rng.random() < p for p in ps]
    for b in reliability(ps, ys, EDGES):
        if b["n"] > 5000:
            assert abs(b["rate"] - b["mean_p"]) < 0.15 * b["mean_p"] + 0.003


def test_prior_correction_divides_the_odds_by_the_weight():
    for p in [0.001, 0.05, 0.3, 0.9]:
        for w in [2.0, 10.0, 50.0]:
            q = prior_correct(p, w)
            assert abs(q / (1 - q) - (p / (1 - p)) / w) < 1e-12
