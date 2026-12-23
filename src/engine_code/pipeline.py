import math
import numpy as np
from events4 import make_events4
from features import Featurizer
from learner import OnlineLogReg, run_prequential, confusion, batch_gd, batch_probs

USERS = 50000
TAU = 30.0
ALPHA = 0.002
PI = 0.01
W_POS = 1.0 / (2.0 * PI)
W_NEG = 1.0 / (2.0 * (1.0 - PI))


def build(n, seed=7, change_at=None, bits=14, exact=False, users=USERS):
    ev = make_events4(n, seed=seed, users=users, change_at=change_at)
    fz = Featurizer(bits, TAU, ALPHA, exact)
    X = []
    y = []
    t = []
    amt = []
    for e in ev:
        X.append(fz.make(e))
        y.append(1 if e["bad"] else 0)
        t.append(e["arrival_time"])
        amt.append(e["amount"])
    return {"events": ev, "X": X, "y": y, "t": t, "amount": amt}


def prf(c):
    caught = c["caught"]
    raised = c["wrongly_raised"]
    missed = c["missed"]
    prec = caught / (caught + raised) if caught + raised else 0.0
    rec = caught / (caught + missed) if caught + missed else 0.0
    return prec, rec


from learner import SettledLogReg
from drift import PageHinkley


def change_index(events, change_at):
    for i in range(len(events)):
        if events[i]["id"] >= change_at:
            return i
    return None


def new_settled():
    return SettledLogReg(3, 0.01, W_POS, W_NEG)


def run_adaptive(S, strategy, ch=None, lam=4.0, delta=0.05, thr=0.5, warm=30000, model=None):
    X = S["X"]
    y = S["y"]
    t = S["t"]
    m = model if model is not None else new_settled()
    det = PageHinkley(delta, lam)
    alarms = []

    def hook(i, p):
        if strategy == "oracle" and i == ch:
            m.restart(False)
        if strategy in ("boost", "reset") and y[i] == 1 and i >= warm:
            if det.update(1.0 if p < thr else 0.0):
                alarms.append(i)
                det.reset()
                m.restart(strategy == "reset")

    p = run_prequential(X, y, t, m, 0.0, hook)
    return p, alarms


def miss_stream(y, p, thr=0.5):
    pos = []
    xs = []
    for i in range(len(y)):
        if y[i] == 1:
            pos.append(i)
            xs.append(1.0 if p[i] < thr else 0.0)
    return pos, xs
