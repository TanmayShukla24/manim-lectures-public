import math


class EWStats:
    def __init__(self, alpha, x0):
        self.alpha = alpha
        self.m1 = x0
        self.m2 = x0 * x0 + 1.0

    def var(self):
        v = self.m2 - self.m1 * self.m1
        if v < 1e-4:
            v = 1e-4
        return v

    def z(self, x):
        return (x - self.m1) / math.sqrt(self.var())

    def update(self, x):
        self.m1 += self.alpha * (x - self.m1)
        self.m2 += self.alpha * (x * x - self.m2)


class HashedRates:
    def __init__(self, bits, tau):
        self.bits = bits
        self.tau = tau
        self.vals = [0.0] * (2 ** bits)
        self.last = [0.0] * (2 ** bits)

    def slot(self, user):
        return ((user * 2654435761) & 0xFFFFFFFF) >> (32 - self.bits)

    def read_then_add(self, user, t):
        s = self.slot(user)
        v = self.vals[s] * math.exp(-(t - self.last[s]) / self.tau)
        self.vals[s] = v + 1.0
        self.last[s] = t
        return v


class ExactRates:
    def __init__(self, tau):
        self.tau = tau
        self.vals = {}
        self.last = {}

    def read_then_add(self, user, t):
        if user in self.vals:
            v = self.vals[user] * math.exp(-(t - self.last[user]) / self.tau)
        else:
            v = 0.0
        self.vals[user] = v + 1.0
        self.last[user] = t
        return v


class Featurizer:
    def __init__(self, bits=14, tau=30.0, alpha=0.002, exact=False):
        self.rates = ExactRates(tau) if exact else HashedRates(bits, tau)
        self.alpha = alpha
        self.stats = None

    def make(self, e):
        la = math.log(e["amount"])
        if self.stats is None:
            self.stats = EWStats(self.alpha, la)
        z = self.stats.z(la)
        self.stats.update(la)
        r = self.rates.read_then_add(e["user"], e["arrival_time"])
        return [la / 5.0, z, math.log1p(r)]
