import math

from e6_seedhash import slot


def size_for(eps, delta):
    w = int(math.ceil(math.e / eps))
    d = int(math.ceil(math.log(1.0 / delta)))
    return w, d


class CountMin:
    def __init__(self, w, d, seed):
        self.w = w
        self.d = d
        self.seed = seed
        self.table = []
        for j in range(d):
            self.table.append([0] * w)
        self.total = 0

    def add(self, key, count=1):
        for j in range(self.d):
            c = slot(key, self.seed * 1000 + j, self.w)
            self.table[j][c] += count
        self.total += count

    def estimate(self, key):
        best = None
        for j in range(self.d):
            c = slot(key, self.seed * 1000 + j, self.w)
            v = self.table[j][c]
            if best is None or v < best:
                best = v
        return best

    def merge(self, other):
        if other.w != self.w or other.d != self.d or other.seed != self.seed:
            raise ValueError("shape or seed differs")
        for j in range(self.d):
            for c in range(self.w):
                self.table[j][c] += other.table[j][c]
        self.total += other.total

    def counters(self):
        return self.w * self.d
