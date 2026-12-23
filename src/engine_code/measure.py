import json
import sys
import time
import tracemalloc

from events import make_events
from exact import ExactStore

sizes = [1000, 10000, 100000, 300000]
out = []
for n in sizes:
    tracemalloc.start()
    ev = make_events(n)
    s = ExactStore()
    for e in ev:
        s.add(e)
    del ev
    cur, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    ev = [None]
    t0 = time.perf_counter()
    s.window_sum(s.all[-1]["event_time"], 60.0)
    q_ms = (time.perf_counter() - t0) * 1000
    t0 = time.perf_counter()
    s.percentile(0.99)
    p_ms = (time.perf_counter() - t0) * 1000
    out.append({"events": n, "mb": round(cur / 1e6, 2), "window_query_ms": round(q_ms, 1), "p99_query_ms": round(p_ms, 1)})
    print(out[-1], flush=True)
json.dump(out, open("measured.json", "w"), indent=1)
