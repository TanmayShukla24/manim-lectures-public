"""One command after a render: mix the music, verify the result, print a report. Never overwrites.
usage: python kit\\finish.py VIDEO.mkv --plan "00:the_wallis_ballade,05c:serendipity,09b:resonance" [OUT.mkv] [--db -24.5]
The plan may use scene keys (like 05c) instead of seconds: they are looked up in VIDEO.scenes.json written by the render.
Seconds still work. OUT defaults to VIDEO_final.mkv next to the video. Extra options go straight to mix_bgm.py.
"""
import json
import os
import re
import subprocess
import sys

import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
HERE = os.path.dirname(os.path.abspath(__file__))


def level(path, ss, t):
    e = subprocess.run([FF, "-ss", str(ss), "-t", str(t), "-i", path, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"mean_volume: (\S+)", e)
    return m[1] if m else "?"


def dur(path):
    e = subprocess.run([FF, "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", e)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]), e


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    video = args[0]
    rest = args[1:]
    out = None
    plan = None
    extra = []
    i = 0
    while i < len(rest):
        if rest[i] == "--plan":
            plan = rest[i + 1]
            i += 2
        elif rest[i].startswith("--"):
            extra += rest[i:i + 2]
            i += 2
        else:
            out = rest[i]
            i += 1
    if not plan:
        sys.exit("give --plan")
    scenes_file = os.path.splitext(video)[0] + ".scenes.json"
    starts = {}
    if os.path.exists(scenes_file):
        starts = {k: t for k, t in json.load(open(scenes_file))}
    items = []
    for it in plan.split(","):
        s, name = it.split(":", 1)
        if s in starts:
            s = "%.2f" % starts[s]
        else:
            try:
                float(s)
            except ValueError:
                sys.exit("scene key %s not found in %s" % (s, scenes_file))
        items.append("%s:%s" % (s, name))
    if not out:
        ap = os.path.abspath(video)
        base = os.path.splitext(os.path.basename(ap))[0] + "_final.mkv"
        marker = os.sep + "video_raw" + os.sep
        if marker in ap:
            folder = os.path.join(ap.split(marker)[0], "video lects", os.path.basename(os.path.dirname(ap)))
            os.makedirs(folder, exist_ok=True)
            out = os.path.join(folder, base)
        else:
            out = os.path.splitext(video)[0] + "_final.mkv"
    cmd = [sys.executable, os.path.join(HERE, "mix_bgm.py"), video, out, "--plan", ",".join(items)] + extra
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode != 0:
        sys.exit(r.stderr.strip() or "mix failed")
    d0, _ = dur(video)
    d1, info = dur(out)
    ok = abs(d0 - d1) < 1.0 and "Subtitle" in info
    print("duration %.1f -> %.1f s | subtitles kept: %s | %s" % (d0, d1, "Subtitle" in info, "OK" if ok else "CHECK THIS"))
    print("levels (mean dB): intro %s | speech %s | outro %s" % (level(out, 1, 4), level(out, d1 * 0.4, 20), level(out, max(d1 - 9, 0), 8)))
    print("not listened to; this is measurement only. Output:", out)


if __name__ == "__main__":
    main()
