import math
import numpy as np


class OnlineLogReg:
    def __init__(self, n, eta, w_pos=1.0, w_neg=1.0):
        self.w = [0.0] * n
        self.b = 0.0
        self.eta = eta
        self.w_pos = w_pos
        self.w_neg = w_neg

    def score(self, x):
        z = self.b
        for i in range(len(self.w)):
            z += self.w[i] * x[i]
        return z

    def prob(self, x):
        z = self.score(x)
        if z > 35.0:
            z = 35.0
        if z < -35.0:
            z = -35.0
        return 1.0 / (1.0 + math.exp(-z))

    def update(self, x, y, eta=None):
        if eta is None:
            eta = self.eta
        p = self.prob(x)
        wt = self.w_pos if y == 1 else self.w_neg
        g = (p - y) * wt
        for i in range(len(self.w)):
            self.w[i] -= eta * g * x[i]
        self.b -= eta * g

    def reset(self):
        for i in range(len(self.w)):
            self.w[i] = 0.0
        self.b = 0.0


def batch_gd(X, y, wts, iters=3000, lr=1.0):
    n, d = X.shape
    w = np.zeros(d)
    b = 0.0
    tot = wts.sum()
    for _ in range(iters):
        z = np.clip(X @ w + b, -35.0, 35.0)
        p = 1.0 / (1.0 + np.exp(-z))
        r = wts * (p - y)
        w = w - lr * (X.T @ r) / tot
        b = b - lr * r.sum() / tot
    return w, b


def batch_probs(X, w, b):
    z = np.clip(X @ w + b, -35.0, 35.0)
    return 1.0 / (1.0 + np.exp(-z))


def run_prequential(X, y, t, model, D, hook=None):
    queue_x = []
    queue_y = []
    queue_t = []
    head = 0
    out = []
    for i in range(len(X)):
        while head < len(queue_t) and queue_t[head] <= t[i]:
            model.update(queue_x[head], queue_y[head])
            head += 1
        p = model.prob(X[i])
        out.append(p)
        queue_x.append(X[i])
        queue_y.append(y[i])
        queue_t.append(t[i] + D)
        if hook is not None:
            hook(i, p)
    return out


def confusion(p, y, thr, start, stop):
    c = {"caught": 0, "wrongly_raised": 0, "missed": 0, "tn": 0}
    for i in range(start, stop):
        flag = p[i] >= thr
        if flag and y[i] == 1:
            c["caught"] += 1
        elif flag:
            c["wrongly_raised"] += 1
        elif y[i] == 1:
            c["missed"] += 1
        else:
            c["tn"] += 1
    return c


class SettledLogReg(OnlineLogReg):
    def __init__(self, n, eta, w_pos=1.0, w_neg=1.0, T=5000.0, floor=0.0002):
        OnlineLogReg.__init__(self, n, eta, w_pos, w_neg)
        self.k = 0
        self.T = T
        self.floor = floor

    def step(self):
        e = self.eta / (1.0 + self.k / self.T)
        if e < self.floor:
            e = self.floor
        return e

    def update(self, x, y, eta=None):
        self.k += 1
        OnlineLogReg.update(self, x, y, self.step())

    def restart(self, wipe):
        self.k = 0
        if wipe:
            self.reset()
