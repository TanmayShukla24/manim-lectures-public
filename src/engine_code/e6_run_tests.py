import glob
import importlib
import os
import sys
import time

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
sys.path.insert(0, os.path.join(here, "tests"))
total = 0
failed = 0
for path in sorted(glob.glob(os.path.join(here, "tests", "test_*.py"))):
    mod = importlib.import_module(os.path.basename(path)[:-3])
    for name in sorted(dir(mod)):
        if name.startswith("test_"):
            total += 1
            t0 = time.time()
            try:
                getattr(mod, name)()
                print("PASS", mod.__name__, name, "%.1fs" % (time.time() - t0))
            except Exception as ex:
                failed += 1
                import traceback
                traceback.print_exc()
                print("FAIL", mod.__name__, name, repr(ex))
print(total, "tests,", failed, "failed")
