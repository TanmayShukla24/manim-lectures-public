import heapq

SEEN_KEYS = ("id", "event_time", "arrival_time", "user", "amount")


def replay(events, make_scorer, delay):
    scorer = make_scorer()
    labels = {}
    for e in events:
        labels[e["id"]] = e["bad"]
    pending = []
    rows = []
    log = []
    for idx, e in enumerate(events):
        now = e["arrival_time"]
        while pending and pending[0][0] <= now:
            release, order, i, x = heapq.heappop(pending)
            scorer.learn(x, labels[i])
            log.append((now, release, i))
        shown = {}
        for k in SEEN_KEYS:
            shown[k] = e[k]
        p, x = scorer.score(shown)
        heapq.heappush(pending, (now + delay, idx, e["id"], x))
        rows.append({"id": e["id"], "p": p, "bad": e["bad"], "user": e["user"], "amount": e["amount"], "arrival": now, "event_time": e["event_time"]})
    return rows, log
