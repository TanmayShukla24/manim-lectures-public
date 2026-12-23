import math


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
