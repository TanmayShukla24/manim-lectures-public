import math

from e6_seedhash import slot


def best_k(m, n):
    k = int(round(m / n * math.log(2)))
    if k < 1:
        k = 1
    return k


def theory_fp(m, k, n):
    return (1.0 - math.exp(-k * n / m)) ** k


class Bloom:
    def __init__(self, m, k, seed):
        self.m = m
        self.k = k
        self.seed = seed
        self.bits = bytearray((m + 7) // 8)

    def positions(self, key):
        out = []
        for i in range(self.k):
            out.append(slot(key, self.seed * 1000 + i, self.m))
        return out

    def add(self, key):
        for p in self.positions(key):
            self.bits[p // 8] |= 1 << (p % 8)

    def contains(self, key):
        for p in self.positions(key):
            if not (self.bits[p // 8] >> (p % 8)) & 1:
                return False
        return True

    def clear_bit(self, p):
        self.bits[p // 8] &= ~(1 << (p % 8)) & 255

    def merge(self, other):
        if other.m != self.m or other.k != self.k or other.seed != self.seed:
            raise ValueError("shape or seed differs")
        for i in range(len(self.bits)):
            self.bits[i] |= other.bits[i]

    def ones(self):
        total = 0
        for b in self.bits:
            total += bin(b).count("1")
        return total
