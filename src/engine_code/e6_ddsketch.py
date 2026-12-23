import math


class DDSketch:
    def __init__(self, alpha):
        self.alpha = alpha
        self.gamma = (1.0 + alpha) / (1.0 - alpha)
        self.lg = math.log(self.gamma)
        self.counts = {}
        self.n = 0

    def index(self, x):
        return int(math.ceil(math.log(x) / self.lg))

    def value(self, i):
        return 2.0 * self.gamma ** i / (self.gamma + 1.0)

    def add(self, x):
        if not x > 0.0:
            raise ValueError("positive values only")
        i = self.index(x)
        self.counts[i] = self.counts.get(i, 0) + 1
        self.n += 1

    def quantile(self, q):
        rank = int(q * (self.n - 1))
        run = 0
        for i in sorted(self.counts):
            run += self.counts[i]
            if run > rank:
                return self.value(i)
        return None

    def merge(self, other):
        if other.alpha != self.alpha:
            raise ValueError("alpha differs")
        for i in other.counts:
            self.counts[i] = self.counts.get(i, 0) + other.counts[i]
        self.n += other.n
