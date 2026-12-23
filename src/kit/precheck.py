"""Fast checks before the real render. Finds layout, pacing and picture problems in minutes, with no voice.
usage (run inside the project folder):
  python kit\\precheck.py SCRIPT.py CLASS [--scenes 01,03] [--jobs 2]
Steps: (1) pacing check of every source file next to the script, (2) for each scene, in parallel, a silent low quality render
with the layout checker on (each scene gets its own media folder), (3) a contact sheet of frames per scene in precheck\\.
Exit status 1 if any LAYOUT or PACING note or render failure exists. Look at the sheets before the real render.
"""
import argparse
import concurrent.futures as cf
import glob
import os
import re
import subprocess
import sys

import imageio_ffmpeg
from PIL import Image

FF = imageio_ffmpeg.get_ffmpeg_exe()
HERE = os.path.dirname(os.path.abspath(__file__))


def scene_keys(script):
    main = open(script, encoding="utf8").read()
    mods = set(re.findall(r"^from (\w+) import", main, re.M)) | {script[:-3]}
    keys = []
    for m in mods:
        p = m + ".py"
        if os.path.exists(p):
            keys += re.findall(r"^\s+def sc(\w+?)_", open(p, encoding="utf8").read(), re.M)
    return sorted(set(keys))


def one(script, cls, k):
    media = os.path.join("precheck", "media_" + k)
    env = dict(os.environ, NOTTS="1", LAYOUT="1", SCENES=k)
    out = "pre_%s.mp4" % k
    r = subprocess.run([sys.executable, "-m", "manim", "-ql", "--disable_caching", "--media_dir", media, "-o", out, script, cls],
                       env=env, capture_output=True, text=True)
    notes = [l for l in r.stdout.splitlines() if l.startswith("LAYOUT")]
    if r.returncode != 0:
        return k, ["RENDER FAILED: " + (r.stderr or r.stdout)[-600:].replace("\n", " | ")], None
    files = glob.glob(os.path.join(media, "videos", "**", out), recursive=True)
    sheet = None
    if files:
        err = subprocess.run([FF, "-hide_banner", "-i", files[0]], capture_output=True, text=True).stderr
        m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
        dur = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
        n = min(12, max(4, int(dur // 8)))
        ims = []
        for i in range(n):
            p = os.path.join("precheck", "f_%s_%d.png" % (k, i))
            subprocess.run([FF, "-loglevel", "error", "-y", "-ss", str(dur * (i + 0.6) / n), "-i", files[0], "-frames:v", "1", "-vf", "scale=640:-1", p])
            ims.append(Image.open(p))
        w, h = ims[0].size
        cols = 3
        rows = (len(ims) + cols - 1) // cols
        M = Image.new("RGB", (w * cols, h * rows))
        for i, im in enumerate(ims):
            M.paste(im, ((i % cols) * w, (i // cols) * h))
        sheet = os.path.join("precheck", "sheet_%s.png" % k)
        M.save(sheet)
        for i in range(n):
            os.remove(os.path.join("precheck", "f_%s_%d.png" % (k, i)))
    return k, notes, sheet


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("cls")
    ap.add_argument("--scenes", default="")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    os.makedirs("precheck", exist_ok=True)
    bad = 0
    sys.path.insert(0, HERE)
    import pacing_check
    for f in sorted(glob.glob("*.py")):
        for fn, line, msg in pacing_check.audit_file(f):
            print("PACING %s:%d %s %s" % (f, line, fn, msg))
            bad += 1
    keys = [k for k in scene_keys(a.script) if not a.scenes or k in a.scenes.split(",")]
    print("checking scenes:", ",".join(keys), "| jobs", a.jobs)
    with cf.ThreadPoolExecutor(max_workers=max(1, min(a.jobs, 4))) as ex:
        for k, notes, sheet in ex.map(lambda k: one(a.script, a.cls, k), keys):
            for n in notes:
                print("scene %s: %s" % (k, n))
                bad += 1
            print("scene %s: %s" % (k, sheet or "no sheet"))
    print("notes:", bad, "| contact sheets in precheck\\ (open and look at them)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
