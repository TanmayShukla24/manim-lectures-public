import math

WINDOW = 60.0


def sigmoid(z):
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    e = math.exp(z)
    return e / (1.0 + e)


class OnlineScorer:
    def __init__(self, w_pos=10.0, lr=0.02, window=WINDOW):
        self.w_pos = w_pos
        self.lr = lr
        self.window = window
        self.w = [0.0, 0.0, 0.0]
        self.recent = {}

    def features(self, e):
        now = e["arrival_time"]
        times = self.recent.get(e["user"])
        if times is None:
            times = []
            self.recent[e["user"]] = times
        keep = []
        for t in times:
            if t > now - self.window:
                keep.append(t)
        self.recent[e["user"]] = keep
        count = len(keep)
        keep.append(now)
        return [1.0, math.log(e["amount"]) - 3.0, math.log1p(count)]

    def score(self, e):
        x = self.features(e)
        z = self.w[0] * x[0] + self.w[1] * x[1] + self.w[2] * x[2]
        return sigmoid(z), x

    def learn(self, x, y):
        z = self.w[0] * x[0] + self.w[1] * x[1] + self.w[2] * x[2]
        p = sigmoid(z)
        target = 1.0 if y else 0.0
        weight = self.w_pos if y else 1.0
        for k in range(3):
            self.w[k] -= self.lr * weight * (p - target) * x[k]
