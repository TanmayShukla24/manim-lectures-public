import math


class PageHinkley:
    def __init__(self, delta, lam):
        self.delta = delta
        self.lam = lam
        self.reset()

    def reset(self):
        self.n = 0
        self.mean = 0.0
        self.m = 0.0
        self.low = 0.0

    def update(self, x):
        self.n += 1
        self.mean += (x - self.mean) / self.n
        self.m += x - self.mean - self.delta
        if self.m < self.low:
            self.low = self.m
        return self.m - self.low > self.lam


class TwoWindow:
    def __init__(self, n0, n1, delta):
        self.n0 = n0
        self.n1 = n1
        self.delta = delta
        self.eps = math.sqrt((1.0 / n0 + 1.0 / n1) / 2.0 * math.log(2.0 / delta))
        self.reset()

    def reset(self):
        self.size = self.n0 + self.n1
        self.buf = [0.0] * self.size
        self.head = 0
        self.count = 0
        self.sum_ref = 0.0
        self.sum_rec = 0.0

    def update(self, x):
        W = self.size
        if self.count < W:
            self.buf[(self.head + self.count) % W] = x
            self.count += 1
            if self.count == W:
                self.sum_ref = 0.0
                self.sum_rec = 0.0
                for k in range(self.n0):
                    self.sum_ref += self.buf[(self.head + k) % W]
                for k in range(self.n0, W):
                    self.sum_rec += self.buf[(self.head + k) % W]
            else:
                return False
        else:
            oldest = self.buf[self.head]
            moving = self.buf[(self.head + self.n0) % W]
            self.sum_ref += moving - oldest
            self.sum_rec += x - moving
            self.buf[self.head] = x
            self.head = (self.head + 1) % W
        diff = self.sum_rec / self.n1 - self.sum_ref / self.n0
        return abs(diff) > self.eps


def run_detector(xs, det):
    alarms = []
    for k in range(len(xs)):
        if det.update(xs[k]):
            alarms.append(k)
            det.reset()
    return alarms
