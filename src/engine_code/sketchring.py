import math


class SketchRing:
    def __init__(self, width, bucket, make):
        self.W = width
        self.b = bucket
        self.make = make
        self.n = int(math.ceil(width / bucket)) + 1
        self.slots = [make() for _ in range(self.n)]
        self.key = [None] * self.n
        self.max_t = float("-inf")
        self.too_old = 0

    def slot_for(self, t):
        if t > self.max_t:
            self.max_t = t
        k = int(t // self.b)
        kmax = int(self.max_t // self.b)
        if k <= kmax - self.n:
            self.too_old += 1
            return None
        s = k % self.n
        if self.key[s] != k:
            self.key[s] = k
            self.slots[s] = self.make()
        return self.slots[s]

    def key_range(self):
        kmax = int(self.max_t // self.b)
        kmin = kmax - int(math.ceil(self.W / self.b)) + 1
        return kmin, kmax

    def query(self):
        kmin, kmax = self.key_range()
        out = self.make()
        for s in range(self.n):
            if self.key[s] is not None and kmin <= self.key[s] <= kmax:
                out.merge(self.slots[s])
        return out
