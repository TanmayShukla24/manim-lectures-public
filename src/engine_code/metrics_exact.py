def counts_by_sets(decisions, ys):
    n = len(ys)
    flagged = set(i for i in range(n) if decisions[i])
    bad = set(i for i in range(n) if ys[i])
    return {"caught": len(flagged & bad), "raised": len(flagged - bad), "missed": len(bad - flagged), "quiet": n - len(flagged | bad)}
