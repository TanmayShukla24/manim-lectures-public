import math
import numpy as np


def slot_of(user, bits):
    return ((user * 2654435761) & 0xFFFFFFFF) >> (32 - bits)


def ew_mean_m2_from_scratch(xs, alpha):
    k = len(xs)
    m1 = (1.0 - alpha) ** k * xs[0]
    m2 = (1.0 - alpha) ** k * (xs[0] * xs[0] + 1.0)
    for j in range(1, k + 1):
        w = alpha * (1.0 - alpha) ** (k - j)
        m1 += w * xs[j - 1]
        m2 += w * xs[j - 1] * xs[j - 1]
    return m1, m2


def rate_from_scratch(past_times, t, tau):
    total = 0.0
    for tj in past_times:
        total += math.exp(-(t - tj) / tau)
    return total


class NumpyOnline:
    def __init__(self, n, eta, w_pos=1.0, w_neg=1.0):
        self.w = np.zeros(n)
        self.b = 0.0
        self.eta = eta
        self.w_pos = w_pos
        self.w_neg = w_neg

    def prob(self, x):
        z = float(np.dot(self.w, np.array(x))) + self.b
        z = max(-35.0, min(35.0, z))
        return 1.0 / (1.0 + math.exp(-z))

    def update(self, x, y):
        p = self.prob(x)
        wt = self.w_pos if y == 1 else self.w_neg
        g = (p - y) * wt
        self.w = self.w - self.eta * g * np.array(x)
        self.b = self.b - self.eta * g


def loss_one(w, b, x, y, wt):
    z = b + sum(wi * xi for wi, xi in zip(w, x))
    p = 1.0 / (1.0 + math.exp(-z))
    return -wt * (y * math.log(p) + (1 - y) * math.log(1.0 - p))


def numeric_gradient(w, b, x, y, wt, h=1e-6):
    gw = []
    for i in range(len(w)):
        wp = list(w)
        wm = list(w)
        wp[i] += h
        wm[i] -= h
        gw.append((loss_one(wp, b, x, y, wt) - loss_one(wm, b, x, y, wt)) / (2 * h))
    gb = (loss_one(w, b + h, x, y, wt) - loss_one(w, b - h, x, y, wt)) / (2 * h)
    return gw, gb


def irls_fit(X, y, wts, iters=50, ridge=1e-9):
    n, d = X.shape
    A = np.hstack([X, np.ones((n, 1))])
    beta = np.zeros(d + 1)
    for _ in range(iters):
        z = A @ beta
        p = 1.0 / (1.0 + np.exp(-z))
        g = A.T @ (wts * (p - y)) / wts.sum()
        s = wts * p * (1 - p)
        H = (A.T * s) @ A / wts.sum() + ridge * np.eye(d + 1)
        step = np.linalg.solve(H, g)
        beta = beta - step
        if np.max(np.abs(step)) < 1e-12:
            break
    return beta[:d], beta[d]


def retrain_from_scratch(X, y, t, i, D, eta, w_pos, w_neg):
    m = NumpyOnline(len(X[0]), eta, w_pos, w_neg)
    for j in range(i):
        if t[j] + D <= t[i]:
            m.update(X[j], y[j])
    return m.prob(X[i])


def ph_from_scratch(xs, delta, lam):
    t = len(xs)
    for k in range(1, t + 1):
        hist = xs[:k]
        m_vals = []
        run = 0.0
        for s in range(1, k + 1):
            mean_s = sum(hist[:s]) / s
            run += hist[s - 1] - mean_s - delta
            m_vals.append(run)
        if m_vals[-1] - min(m_vals) > lam:
            return k - 1
    return None


def two_window_from_scratch(xs, n0, n1, delta):
    eps = math.sqrt((1.0 / n0 + 1.0 / n1) / 2.0 * math.log(2.0 / delta))
    W = n0 + n1
    for k in range(W, len(xs) + 1):
        win = xs[k - W:k]
        ref = sum(win[:n0]) / n0
        rec = sum(win[n0:]) / n1
        if abs(rec - ref) > eps:
            return k - 1
    return None
