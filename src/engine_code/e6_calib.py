EDGES = [0.0, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.4, 0.7, 1.0000001]


def prior_correct(p, w):
    return p / (p + w * (1.0 - p))


def reliability(ps, ys, edges):
    nb = len(edges) - 1
    n = [0] * nb
    sp = [0.0] * nb
    sy = [0] * nb
    for p, y in zip(ps, ys):
        k = nb - 1
        for j in range(nb):
            if p < edges[j + 1]:
                k = j
                break
        n[k] += 1
        sp[k] += p
        if y:
            sy[k] += 1
    out = []
    for k in range(nb):
        if n[k] > 0:
            out.append({"lo": edges[k], "hi": edges[k + 1], "n": n[k], "mean_p": sp[k] / n[k], "rate": sy[k] / n[k]})
        else:
            out.append({"lo": edges[k], "hi": edges[k + 1], "n": 0, "mean_p": 0.0, "rate": 0.0})
    return out


def gap(bins):
    total = 0
    s = 0.0
    for b in bins:
        total += b["n"]
        s += b["n"] * abs(b["mean_p"] - b["rate"])
    return s / total
