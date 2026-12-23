class ExactStore:
    def __init__(self):
        self.all = []
        self.per_user = {}

    def add(self, e):
        self.all.append(e)
        self.per_user[e["user"]] = self.per_user.get(e["user"], 0) + 1

    def count_user(self, user):
        return self.per_user.get(user, 0)

    def distinct_users(self):
        return len(self.per_user)

    def percentile(self, q):
        vals = sorted(e["amount"] for e in self.all)
        return vals[int(q * (len(vals) - 1))]

    def window_sum(self, t_end, width):
        total = 0.0
        for e in self.all:
            if t_end - width < e["event_time"] <= t_end:
                total += e["amount"]
        return total
