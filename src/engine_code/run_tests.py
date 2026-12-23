import glob
import importlib.util
import os
import sys
import time

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
files = sorted(glob.glob(os.path.join(here, "tests", "test_*.py")))
only = sys.argv[1:]
bad = 0
for f in files:
    if only and not any(o in f for o in only):
        continue
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for name in sorted(dir(mod)):
        if name.startswith("test_"):
            t0 = time.time()
            try:
                getattr(mod, name)()
                print("PASS", os.path.basename(f), name, "%.1fs" % (time.time() - t0))
            except Exception as ex:
                bad += 1
                print("FAIL", os.path.basename(f), name, repr(ex))
print("failures:", bad)
