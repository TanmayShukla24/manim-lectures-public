import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from learner import OnlineLogReg, batch_gd, run_prequential, confusion
from exact4 import NumpyOnline, numeric_gradient, irls_fit, retrain_from_scratch


def toy(n, seed, shift=1.5):
    rng = random.Random(seed)
    X = []
    y = []
    for _ in range(n):
        lab = 1 if rng.random() < 0.3 else 0
        x = [rng.gauss(shift * lab, 1.0), rng.gauss(0.5 * lab, 1.0), rng.gauss(0.0, 1.0)]
        X.append(x)
        y.append(lab)
    return X, y


def test_probability_range_and_symmetry():
    m = OnlineLogReg(3, 0.1)
    assert abs(m.prob([1.0, 2.0, 3.0]) - 0.5) < 1e-12
    m.w = [50.0, 0.0, 0.0]
    assert m.prob([100.0, 0, 0]) <= 1.0
    assert m.prob([-100.0, 0, 0]) >= 0.0
    m.w = [1.0, -2.0, 0.5]
    m.b = 0.3
    a = m.prob([0.4, 0.1, -0.2])
    m.w = [-1.0, 2.0, -0.5]
    m.b = -0.3
    b = m.prob([0.4, 0.1, -0.2])
    assert abs(a + b - 1.0) < 1e-12


def test_update_equals_negative_numeric_gradient_step():
    rng = random.Random(4)
    for _ in range(20):
        w = [rng.gauss(0, 1) for _ in range(3)]
        b = rng.gauss(0, 1)
        x = [rng.gauss(0, 1) for _ in range(3)]
        y = rng.randrange(2)
        wt = 7.0 if y == 1 else 0.5
        m = OnlineLogReg(3, 0.01, 7.0, 0.5)
        m.w = list(w)
        m.b = b
        m.update(x, y)
        gw, gb = numeric_gradient(w, b, x, y, wt)
        for i in range(3):
            assert abs((w[i] - m.w[i]) - 0.01 * gw[i]) < 1e-7
        assert abs((b - m.b) - 0.01 * gb) < 1e-7


def test_online_equals_numpy_twin_over_a_sequence():
    X, y = toy(3000, 1)
    a = OnlineLogReg(3, 0.02, 5.0, 0.6)
    b = NumpyOnline(3, 0.02, 5.0, 0.6)
    for i in range(len(X)):
        assert abs(a.prob(X[i]) - b.prob(X[i])) < 1e-9
        a.update(X[i], y[i])
        b.update(X[i], y[i])
    for i in range(3):
        assert abs(a.w[i] - b.w[i]) < 1e-9
    assert abs(a.b - b.b) < 1e-9


def test_gd_batch_matches_irls_reference():
    X, y = toy(4000, 2)
    Xn = np.array(X)
    yn = np.array(y, dtype=float)
    wts = np.where(yn == 1, 2.0, 1.0)
    w1, b1 = batch_gd(Xn, yn, wts, iters=6000, lr=1.0)
    w2, b2 = irls_fit(Xn, yn, wts)
    for i in range(3):
        assert abs(w1[i] - w2[i]) < 2e-3
    assert abs(b1 - b2) < 2e-3


def test_batch_gradient_is_near_zero_at_solution():
    X, y = toy(3000, 3)
    Xn = np.array(X)
    yn = np.array(y, dtype=float)
    wts = np.ones(len(y))
    w, b = batch_gd(Xn, yn, wts, iters=8000, lr=1.0)
    p = 1.0 / (1.0 + np.exp(-(Xn @ w + b)))
    g = Xn.T @ (p - yn) / len(y)
    assert np.max(np.abs(g)) < 1e-3


def test_online_learns_toy_problem_near_batch_solution():
    X, y = toy(60000, 5)
    m = OnlineLogReg(3, 0.01)
    for i in range(len(X)):
        m.update(X[i], y[i])
    w2, b2 = irls_fit(np.array(X), np.array(y, dtype=float), np.ones(len(y)))
    for i in range(3):
        assert abs(m.w[i] - w2[i]) < 0.25
    assert abs(m.b - b2) < 0.3


def test_class_weights_raise_scores_of_the_rare_class():
    rng = random.Random(6)
    X = []
    y = []
    for _ in range(30000):
        lab = 1 if rng.random() < 0.02 else 0
        X.append([rng.gauss(1.5 * lab, 1.0)])
        y.append(lab)
    a = OnlineLogReg(1, 0.01)
    b = OnlineLogReg(1, 0.01, 25.0, 0.5)
    for i in range(len(X)):
        a.update(X[i], y[i])
        b.update(X[i], y[i])
    assert b.prob([1.5]) > a.prob([1.5])


def test_delayed_label_zero_equals_plain_online():
    X, y = toy(2000, 7)
    t = [i * 0.1 for i in range(len(X))]
    p0 = run_prequential(X, y, t, OnlineLogReg(3, 0.02), 0.0)
    m = OnlineLogReg(3, 0.02)
    p1 = []
    for i in range(len(X)):
        p1.append(m.prob(X[i]))
        m.update(X[i], y[i])
    for i in range(len(X)):
        assert abs(p0[i] - p1[i]) < 1e-12


def test_delayed_labels_equal_retrain_from_scratch_twin():
    X, y = toy(500, 8)
    t = [i * 0.1 for i in range(len(X))]
    for D in (0.0, 5.0, 20.0):
        got = run_prequential(X, y, t, OnlineLogReg(3, 0.02, 3.0, 0.7), D)
        for i in (0, 1, 10, 100, 250, 499):
            want = retrain_from_scratch(X, y, t, i, D, 0.02, 3.0, 0.7)
            assert abs(got[i] - want) < 1e-9


def test_delay_makes_updates_arrive_later():
    X, y = toy(3000, 9)
    t = [i * 0.1 for i in range(len(X))]
    m = OnlineLogReg(3, 0.02)
    run_prequential(X, y, t, m, 1e9)
    assert all(abs(v) < 1e-12 for v in m.w)
    assert abs(m.b) < 1e-12


def test_confusion_counts():
    p = [0.9, 0.2, 0.8, 0.1, 0.6]
    y = [1, 0, 0, 1, 1]
    c = confusion(p, y, 0.5, 0, 5)
    assert c == {"caught": 2, "wrongly_raised": 1, "missed": 1, "tn": 1}
    c2 = confusion(p, y, 0.5, 2, 5)
    assert c2 == {"caught": 1, "wrongly_raised": 1, "missed": 1, "tn": 0}
