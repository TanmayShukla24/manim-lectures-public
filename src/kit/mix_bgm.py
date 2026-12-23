"""Mix background music under the narration of a finished video. Audio only: the picture is copied untouched.

usage:
  python mix_bgm.py VIDEO.mkv OUT.mkv --plan "0:serendipity,150:resonance" [--ducks NAME.ducks.json] [--db -24.5]
  python mix_bgm.py VIDEO.mkv OUT.mkv --bgm the_wallis_ballade            (one track for the whole video)

--plan is a list of START_SECONDS:TRACK. Each track plays from its start until the next start, with a 3 s crossfade
at every change (like switching mood between sections of a 3Blue1Brown video). A track may be a file path or a bare
name found in bgm\\ or bgm\\3b1b\\. Every track is first levelled to the same loudness, then placed --db under that.
A track must be at least as long as its segment plus 3 s (the script stops and says so; pick a longer track).
- the music sits --db dB (default -24.5) below the levelled track, about 19 dB under the speaking level; fades in 3 s, out 5 s
- it dips a little more under every voice line automatically (sidechain)
- the ducks file (written by nar(..., quiet=True)) makes it drop further under a few important lines; the script warns
  above 1 per 3 minutes of video. Keep these rare.

3Blue1Brown method (measured on a reference video, 23 Dec 2026), done automatically here:
- the music is loud on its own while the video opens (before the narration starts), then sinks to a very faint bed
  over ~4 s as the narration begins; so the video needs a few seconds of title card before the first word
- while the narration runs the bed stays about constant (no dips for emphasis; --ducks only if Tanmay asks)
- when the narration ends the music rises again over ~3 s and plays out, then fades away; leave a few seconds of end card
- --intro-db / --outro-db set those loud levels relative to the levelled track (defaults -8 and -10); --no-swell turns it off
Voice: the narration is first run through the calm EQ (kit/voice_calm.json, Tanmay's choice H); --voice none skips it.
Never overwrites an existing file.
"""
import argparse
import json
import os
import re
import subprocess
import sys

import imageio_ffmpeg
import numpy as np

FF = imageio_ffmpeg.get_ffmpeg_exe()
HERE = os.path.dirname(os.path.abspath(__file__))
BGM_DIR = os.path.join(os.path.dirname(HERE), "bgm")
TARGET_DB = -20.0
DUCK_GAIN = 0.28
RAMP = 0.8
XFADE = 3.0


def duration(path):
    err = subprocess.run([FF, "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])


def mean_db(path):
    err = subprocess.run([FF, "-hide_banner", "-i", path, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"mean_volume: (-?[\d.]+) dB", err)
    return float(m[1]) if m else TARGET_DB


def resolve(name):
    if os.path.exists(name):
        return name
    for folder in (BGM_DIR, os.path.join(BGM_DIR, "3b1b")):
        for ext in ("", ".mp3"):
            p = os.path.join(folder, name + ext)
            if os.path.exists(p):
                return p
    sys.exit("cannot find track: " + name)


def voice_chain():
    cfg = json.load(open(os.path.join(HERE, "voice_calm.json")))
    return ",".join("equalizer=f=%d:t=o:w=%.1f:g=%.1f" % (c, cfg["bandwidth_octaves"], g * cfg["scale"])
                    for c, g in zip(cfg["bands"], cfg["gain_full_match_db"]) if c != 500)


def voice_bounds(path):
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-map", "0:a", "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype="<i2").astype(float) / 32768
    hop = 320
    en = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
    db = 20 * np.log10(en + 1e-7)
    thr = np.percentile(db, 95) - 25
    idx = np.where(db > thr)[0]
    return idx[0] * hop / 16000.0, idx[-1] * hop / 16000.0


def swell_expr(ts, te, total, fi, fo, d1=4.0, d2=3.0):
    return ("if(lt(t,%.2f),%.4f,if(lt(t,%.2f),%.4f+(1-%.4f)*(t-%.2f)/%.1f,if(lt(t,%.2f),1,if(lt(t,%.2f),1+(%.4f-1)*(t-%.2f)/%.1f,%.4f))))"
            % (ts, fi, ts + d1, fi, fi, ts, d1, te, te + d2, fo, te, d2, fo))


def duck_expr(ducks):
    terms = ["clip(min((t-%.3f)/%.2f,(%.3f-t)/%.2f),0,1)" % (a, RAMP, b, RAMP) for a, b in ducks]
    if not terms:
        return "1"
    return "1-%.2f*(%s)" % (1 - DUCK_GAIN, "+".join(terms))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("out")
    ap.add_argument("--plan", default=None)
    ap.add_argument("--bgm", default=None)
    ap.add_argument("--ducks", default=None)
    ap.add_argument("--db", type=float, default=-24.5)
    ap.add_argument("--intro-db", type=float, default=-8.0)
    ap.add_argument("--outro-db", type=float, default=-10.0)
    ap.add_argument("--no-swell", action="store_true")
    ap.add_argument("--voice", choices=["calm", "none"], default="calm")
    a = ap.parse_args()
    if os.path.abspath(a.video) == os.path.abspath(a.out):
        sys.exit("refusing to overwrite the input; give a new output name")
    if os.path.exists(a.out):
        sys.exit("output exists, refusing to overwrite: " + a.out)
    if a.plan:
        plan = []
        for item in a.plan.split(","):
            s, name = item.split(":", 1)
            plan.append((float(s), resolve(name.strip())))
    else:
        plan = [(0.0, resolve(a.bgm or "calm_d_12min"))]
    plan.sort()
    total = duration(a.video)
    ducks = []
    if a.ducks and os.path.exists(a.ducks):
        ducks = [(float(x), float(y)) for x, y in json.load(open(a.ducks))]
    if len(ducks) / max(total / 180.0, 1.0) > 1.0:
        print("WARNING: %d ducks in %.0f s is a lot; use them only for the most important lines" % (len(ducks), total))
    inputs = [a.video]
    chains = []
    labels = []
    for i, (start, path) in enumerate(plan):
        end = plan[i + 1][0] if i + 1 < len(plan) else total
        seg = end - start + (XFADE if i + 1 < len(plan) else 0)
        have = duration(path)
        if have < seg:
            sys.exit("track %s is %.0f s but its segment needs %.0f s; choose a longer track or add a change point" % (os.path.basename(path), have, seg))
        gain = TARGET_DB - mean_db(path)
        d0 = max(start - XFADE / 2, 0) if i > 0 else 0.0
        seg_len = seg + (start - d0)
        fo = 5.0 if i + 1 == len(plan) else XFADE
        fi = 1.0 if (i == 0 and not a.no_swell) else 3.0
        inputs.append(path)
        chains.append("[%d:a]atrim=0:%.2f,asetpts=PTS-STARTPTS,volume=%.1fdB,afade=t=in:st=0:d=%.1f,afade=t=out:st=%.2f:d=%.1f,adelay=%d|%d[s%d]"
                      % (i + 1, seg_len, gain, fi, max(seg_len - fo, 0), fo, int(d0 * 1000), int(d0 * 1000), i))
        labels.append("[s%d]" % i)
    if len(labels) == 1:
        mixbg = labels[0] + "anull[bgm]"
    else:
        mixbg = "".join(labels) + "amix=inputs=%d:duration=longest:normalize=0[bgm]" % len(labels)
    vf = "anull"
    if a.voice == "calm":
        chain = voice_chain()
        before = mean_db(a.video)
        err = subprocess.run([FF, "-hide_banner", "-i", a.video, "-af", chain + ",volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr
        m = re.search(r"mean_volume: (-?[\d.]+) dB", err)
        after = float(m[1]) if m else before
        vf = "%s,volume=%.2fdB" % (chain, before - after)
        print("voice EQ level compensation %.2f dB" % (before - after))
    sw = "1"
    if not a.no_swell:
        ts, te = voice_bounds(a.video)
        fi = 10 ** ((a.intro_db - a.db) / 20.0) if ts >= 1.5 else 1.0
        fo = 10 ** ((a.outro_db - a.db) / 20.0) if te <= total - 3.0 else 1.0
        sw = swell_expr(ts, te, total, fi, fo)
        print("narration %.1f to %.1f s of %.1f; intro x%.2f outro x%.2f" % (ts, te, total, fi, fo))
    g = (";".join(chains) + ";" + mixbg + ";"
         "[bgm]atrim=0:%.2f,volume=%.1fdB,volume='%s':eval=frame,volume='%s':eval=frame[bg];"
         "[0:a]%s,apad=whole_dur=%.2f,asplit=2[v][vs];"
         "[bg][vs]sidechaincompress=threshold=0.08:ratio=2:attack=60:release=700[bgd];"
         "[v][bgd]amix=inputs=2:duration=first:normalize=0[mix]") % (total, a.db, duck_expr(ducks), sw, vf, total)
    cmd = [FF, "-y", "-v", "error"]
    for p in inputs:
        cmd += ["-i", p]
    cmd += ["-filter_complex", g, "-map", "0:v", "-map", "[mix]", "-map", "0:s?", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
            "-c:s", "copy", "-t", "%.2f" % total, a.out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("ffmpeg failed: " + r.stderr[-800:])
    print("wrote", a.out, "| tracks:", ", ".join("%d s %s" % (s, os.path.basename(p)) for s, p in plan), "| ducks:", len(ducks))


if __name__ == "__main__":
    main()
