import random


def sort_by_arrival(events):
    events.sort(key=lambda e: (e["arrival_time"], e["id"]))
    return events


def add_duplicates(events, share, seed, max_gap=5.0):
    rng = random.Random(seed)
    out = []
    for e in events:
        out.append(e)
        if rng.random() < share:
            d = dict(e)
            d["arrival_time"] = e["arrival_time"] + rng.uniform(0.05, max_gap)
            out.append(d)
    return sort_by_arrival(out)


def add_very_late(events, share, low, high, seed):
    rng = random.Random(seed)
    out = []
    for e in events:
        d = dict(e)
        if rng.random() < share:
            d["arrival_time"] = e["event_time"] + rng.uniform(low, high)
        out.append(d)
    return sort_by_arrival(out)


def squeeze(t, t0, t1, factor):
    if t < t0:
        return t
    if t < t1:
        return t0 + (t - t0) / factor
    return t - (t1 - t0) * (1.0 - 1.0 / factor)


def add_burst(events, t0, t1, factor):
    out = []
    for e in events:
        d = dict(e)
        delay = e["arrival_time"] - e["event_time"]
        d["event_time"] = squeeze(e["event_time"], t0, t1, factor)
        d["arrival_time"] = d["event_time"] + delay
        out.append(d)
    return sort_by_arrival(out)
