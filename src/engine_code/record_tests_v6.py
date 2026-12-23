import glob
import importlib
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
sys.path.insert(0, os.path.join(here, "tests"))
out = {}
for path in sorted(glob.glob(os.path.join(here, "tests", "test_*.py"))):
    mod = importlib.import_module(os.path.basename(path)[:-3])
    passed = 0
    total = 0
    failed = []
    for name in sorted(dir(mod)):
        if name.startswith("test_"):
            total += 1
            try:
                getattr(mod, name)()
                passed += 1
            except Exception as ex:
                failed.append(name)
    out[mod.__name__] = {"passed": passed, "total": total, "failed": failed}
    print(mod.__name__, passed, total, failed, flush=True)
f = os.path.join(here, "measured_v6.json")
d = json.load(open(f))
d["tests"] = out
d["tests_total"] = sum(v["total"] for v in out.values())
d["tests_passed"] = sum(v["passed"] for v in out.values())
json.dump(d, open(f, "w"), indent=1)
