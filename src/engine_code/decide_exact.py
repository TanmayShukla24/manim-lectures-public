def best_action_bruteforce(p, c_miss, c_alarm, c_call, r):
    outcomes_ignore = [(p, c_miss), (1.0 - p, 0.0)]
    outcomes_alert = [(p, 0.0), (1.0 - p, c_alarm)]
    outcomes_ask = [(p * r, c_call), (p * (1.0 - r), c_call + c_miss), ((1.0 - p) * r, c_call), ((1.0 - p) * (1.0 - r), c_call + c_alarm)]
    best = None
    for name, outs in [("ignore", outcomes_ignore), ("alert", outcomes_alert), ("ask", outcomes_ask)]:
        total = 0.0
        for prob, cost in outs:
            total += prob * cost
        if best is None or total < best[0]:
            best = (total, name)
    return best[1]


def naive_single(ps, ys, t, c_miss, c_alarm):
    caught = 0
    raised = 0
    missed = 0
    for p, y in zip(ps, ys):
        if p >= t:
            if y:
                caught += 1
            else:
                raised += 1
        elif y:
            missed += 1
    return {"caught": caught, "raised": raised, "missed": missed, "cost": c_miss * missed + c_alarm * raised}


def naive_band(ps, ys, us, lo, hi, c_miss, c_alarm, c_call, r):
    caught = 0
    raised = 0
    missed = 0
    asked = 0
    for p, y, u in zip(ps, ys, us):
        if p < lo:
            flag = False
        elif p < hi:
            asked += 1
            right = u < r
            flag = y if right else (not y)
        else:
            flag = True
        if flag and y:
            caught += 1
        elif flag and not y:
            raised += 1
        elif y:
            missed += 1
    return {"caught": caught, "raised": raised, "missed": missed, "asked": asked, "cost": c_miss * missed + c_alarm * raised + c_call * asked}
