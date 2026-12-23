import math


class TumblingWindows:
    def __init__(self, width, lateness):
        self.W = width
        self.L = lateness
        self.open = {}
        self.emitted = {}
        self.max_t = float("-inf")
        self.late = 0
        self.max_open = 0

    def add(self, t, x):
        if t > self.max_t:
            self.max_t = t
        j = int(t // self.W)
        if j in self.emitted:
            self.late += 1
        else:
            self.open[j] = self.open.get(j, 0.0) + x
        wm = self.max_t - self.L
        for k in sorted(self.open):
            if (k + 1) * self.W <= wm:
                self.emitted[k] = self.open.pop(k)
            else:
                break
        self.max_open = max(self.max_open, len(self.open))

    def finish(self):
        for k in sorted(self.open):
            self.emitted[k] = self.open.pop(k)


class SlidingBuckets:
    def __init__(self, width, bucket):
        self.W = width
        self.b = bucket
        self.n = int(math.ceil(width / bucket)) + 1
        self.sum = [0.0] * self.n
        self.key = [None] * self.n
        self.max_t = float("-inf")
        self.too_old = 0

    def add(self, t, x):
        if t > self.max_t:
            self.max_t = t
        k = int(t // self.b)
        kmax = int(self.max_t // self.b)
        if k <= kmax - self.n:
            self.too_old += 1
            return
        s = k % self.n
        if self.key[s] != k:
            self.key[s] = k
            self.sum[s] = 0.0
        self.sum[s] += x

    def query(self):
        kmax = int(self.max_t // self.b)
        kmin = kmax - int(math.ceil(self.W / self.b)) + 1
        total = 0.0
        for s in range(self.n):
            if self.key[s] is not None and kmin <= self.key[s] <= kmax:
                total += self.sum[s]
        return total
