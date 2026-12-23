def counts(decisions, ys):
    caught = 0
    raised = 0
    missed = 0
    quiet = 0
    for d, y in zip(decisions, ys):
        if d and y:
            caught += 1
        elif d and not y:
            raised += 1
        elif (not d) and y:
            missed += 1
        else:
            quiet += 1
    return {"caught": caught, "raised": raised, "missed": missed, "quiet": quiet}


def precision(c):
    if c["caught"] + c["raised"] == 0:
        return 0.0
    return c["caught"] / (c["caught"] + c["raised"])


def recall(c):
    if c["caught"] + c["missed"] == 0:
        return 0.0
    return c["caught"] / (c["caught"] + c["missed"])


def do_nothing_share(ys):
    bad = 0
    for y in ys:
        if y:
            bad += 1
    return 1.0 - bad / len(ys)
