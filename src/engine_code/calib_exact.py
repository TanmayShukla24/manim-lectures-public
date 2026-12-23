def reliability_slow(ps, ys, edges):
    out = []
    nb = len(edges) - 1
    for k in range(nb):
        idx = [i for i in range(len(ps)) if ps[i] >= edges[k] and (ps[i] < edges[k + 1] or (k == nb - 1))]
        if k == nb - 1:
            idx = [i for i in range(len(ps)) if ps[i] >= edges[k]]
        if idx:
            out.append({"n": len(idx), "mean_p": sum(ps[i] for i in idx) / len(idx), "rate": sum(1 for i in idx if ys[i]) / len(idx)})
        else:
            out.append({"n": 0, "mean_p": 0.0, "rate": 0.0})
    return out
