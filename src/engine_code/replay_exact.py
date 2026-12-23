from replay import SEEN_KEYS


def replay_exact(events, make_scorer, delay):
    scorer = make_scorer()
    n = len(events)
    xs = [None] * n
    learned = [False] * n
    rows = []
    log = []
    for j in range(n):
        now = events[j]["arrival_time"]
        due = []
        for i in range(j):
            if not learned[i] and events[i]["arrival_time"] + delay <= now:
                due.append((events[i]["arrival_time"] + delay, i))
        due.sort()
        for release, i in due:
            scorer.learn(xs[i], events[i]["bad"])
            learned[i] = True
            log.append((now, release, events[i]["id"]))
        shown = dict((k, events[j][k]) for k in SEEN_KEYS)
        p, x = scorer.score(shown)
        xs[j] = x
        rows.append({"id": events[j]["id"], "p": p, "bad": events[j]["bad"]})
    return rows, log
