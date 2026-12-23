import glob
import importlib.util
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
res = {}
for f in sorted(glob.glob(os.path.join(here, "tests", "test_*.py"))):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    passed = 0
    total = 0
    for name in sorted(dir(mod)):
        if name.startswith("test_"):
            total += 1
            try:
                getattr(mod, name)()
                passed += 1
            except Exception as ex:
                print("FAIL", f, name, repr(ex))
    res[os.path.basename(f)[:-3]] = {"passed": passed, "total": total}
p = os.path.join(here, "measured_v4.json")
m = json.load(open(p))
m["tests"] = res
json.dump(m, open(p, "w"), indent=1)
print(res)
