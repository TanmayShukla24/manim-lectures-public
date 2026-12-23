import random


def make_events4(n, seed=7, bad_rate=0.01, users=5000, late_rate=0.05, max_delay=30.0, change_at=None, burst_len=30, burst_gap=0.05, label_delay=None):
    rng = random.Random(seed)
    events = []
    t = 0.0
    for i in range(n):
        t += rng.expovariate(10.0)
        user = int(users * rng.random() ** 2)
        bad = rng.random() < bad_rate
        draw = rng.lognormvariate(3.0, 0.6)
        delay = rng.uniform(0.0, max_delay) if rng.random() < late_rate else rng.uniform(0.0, 0.5)
        if change_at is not None and i >= change_at:
            events.append({"id": i, "event_time": t, "arrival_time": t + delay, "user": user, "amount": draw, "bad": False})
        else:
            events.append({"id": i, "event_time": t, "arrival_time": t + delay, "user": user, "amount": draw * (6.0 if bad else 1.0), "bad": bad})
    if change_at is not None:
        brng = random.Random(seed * 7919 + 1)
        next_id = n
        extra = []
        for e in events:
            if e["id"] < change_at:
                continue
            if brng.random() < bad_rate / burst_len:
                attacker = int(users * 0.6 + brng.random() * users * 0.4)
                tt = e["event_time"]
                for k in range(burst_len):
                    tt += brng.expovariate(1.0 / burst_gap)
                    d = brng.uniform(0.0, max_delay) if brng.random() < late_rate else brng.uniform(0.0, 0.5)
                    extra.append({"id": next_id, "event_time": tt, "arrival_time": tt + d, "user": attacker, "amount": brng.lognormvariate(3.0, 0.6), "bad": True})
                    next_id += 1
        events = events + extra
    events.sort(key=lambda e: e["arrival_time"])
    if label_delay is not None:
        for e in events:
            e["label_time"] = e["arrival_time"] + label_delay
    return events
