import math


def weighted_loss(w, x, y, w_pos):
    z = 0.0
    for k in range(3):
        z += w[k] * x[k]
    p = 1.0 / (1.0 + math.exp(-z))
    if y:
        return -w_pos * math.log(p)
    return -math.log(1.0 - p)


class ExactScorer:
    def __init__(self, w_pos=10.0, lr=0.02, window=60.0):
        self.w_pos = w_pos
        self.lr = lr
        self.window = window
        self.w = [0.0, 0.0, 0.0]
        self.history = []

    def score(self, e):
        now = e["arrival_time"]
        count = 0
        for user, t in self.history:
            if user == e["user"] and t > now - self.window and t <= now:
                count += 1
        self.history.append((e["user"], now))
        x = [1.0, math.log(e["amount"]) - 3.0, math.log(1.0 + count)]
        z = sum(self.w[k] * x[k] for k in range(3))
        return 1.0 / (1.0 + math.exp(-z)), x

    def learn(self, x, y):
        z = sum(self.w[k] * x[k] for k in range(3))
        p = 1.0 / (1.0 + math.exp(-z))
        if y:
            g = -self.w_pos * (1.0 - p)
        else:
            g = p
        self.w = [self.w[k] - self.lr * g * x[k] for k in range(3)]
