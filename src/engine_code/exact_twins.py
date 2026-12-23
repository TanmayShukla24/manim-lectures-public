def exact_counts(events):
    out = {}
    for e in events:
        if e["user"] in out:
            out[e["user"]] += 1
        else:
            out[e["user"]] = 1
    return out


def exact_set(events):
    out = set()
    for e in events:
        out.add(e["user"])
    return out


def exact_quantile(vals, q):
    s = sorted(vals)
    return s[int(q * (len(s) - 1))]


def exact_quantile_sorted(s, q):
    return s[int(q * (len(s) - 1))]


def exact_window_events(events, bucket, kmin, kmax):
    out = []
    for e in events:
        k = int(e["event_time"] // bucket)
        if kmin <= k <= kmax:
            out.append(e)
    return out
