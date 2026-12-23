import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from events import make_events
from scorer import OnlineScorer, sigmoid
from scorer_exact import ExactScorer, weighted_loss


def stripped(e):
    return {"id": e["id"], "event_time": e["event_time"], "arrival_time": e["arrival_time"], "user": e["user"], "amount": e["amount"]}


def test_sigmoid_is_stable_and_correct():
    assert abs(sigmoid(0.0) - 0.5) < 1e-15
    assert sigmoid(-800.0) == 0.0 or sigmoid(-800.0) < 1e-300
    assert abs(sigmoid(800.0) - 1.0) < 1e-15
    for z in [-5.0, -1.0, 0.3, 2.0]:
        assert abs(sigmoid(z) - 1.0 / (1.0 + math.exp(-z))) < 1e-14


def test_update_follows_the_numeric_gradient_of_the_weighted_loss():
    rng = random.Random(1)
    for _ in range(50):
        w = [rng.uniform(-1, 1) for _ in range(3)]
        x = [1.0, rng.uniform(-2, 2), rng.uniform(0, 2)]
        y = rng.random() < 0.5
        wp = rng.uniform(1, 20)
        h = 1e-6
        grad = []
        for k in range(3):
            a = list(w)
            b = list(w)
            a[k] += h
            b[k] -= h
            grad.append((weighted_loss(a, x, y, wp) - weighted_loss(b, x, y, wp)) / (2 * h))
        s = OnlineScorer(w_pos=wp, lr=0.5)
        s.w = list(w)
        s.learn(x, y)
        for k in range(3):
            assert abs((w[k] - s.w[k]) - 0.5 * grad[k]) < 1e-6


def test_online_scorer_equals_slow_twin():
    ev = make_events(4000, seed=3)
    a = OnlineScorer(w_pos=10.0, lr=0.02)
    b = ExactScorer(w_pos=10.0, lr=0.02)
    rng = random.Random(9)
    pend = []
    for e in ev:
        s = stripped(e)
        pa, xa = a.score(s)
        pb, xb = b.score(s)
        assert abs(pa - pb) < 1e-12
        for k in range(3):
            assert abs(xa[k] - xb[k]) < 1e-12
        pend.append((xa, xb, e["bad"]))
        if len(pend) > 5:
            xa0, xb0, y0 = pend.pop(0)
            a.learn(xa0, y0)
            b.learn(xb0, y0)
    for k in range(3):
        assert abs(a.w[k] - b.w[k]) < 1e-9


def test_class_weight_raises_probabilities_and_scores_separate_classes():
    ev = make_events(30000, seed=4)
    s = OnlineScorer(w_pos=10.0, lr=0.02)
    good = []
    bad = []
    for e in ev:
        p, x = s.score(stripped(e))
        s.learn(x, e["bad"])
        if e["id"] > 10000:
            (bad if e["bad"] else good).append(p)
    assert sum(bad) / len(bad) > 5 * sum(good) / len(good)
