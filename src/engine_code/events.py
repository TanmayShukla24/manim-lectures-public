import random


def make_events(n, seed=7, bad_rate=0.01, users=5000, late_rate=0.05, max_delay=30.0):
    rng = random.Random(seed)
    events = []
    t = 0.0
    for i in range(n):
        t += rng.expovariate(10.0)
        user = int(users * rng.random() ** 2)
        bad = rng.random() < bad_rate
        amount = rng.lognormvariate(3.0, 0.6) * (6.0 if bad else 1.0)
        delay = rng.uniform(0.0, max_delay) if rng.random() < late_rate else rng.uniform(0.0, 0.5)
        events.append({"id": i, "event_time": t, "arrival_time": t + delay, "user": user, "amount": amount, "bad": bad})
    events.sort(key=lambda e: e["arrival_time"])
    return events
