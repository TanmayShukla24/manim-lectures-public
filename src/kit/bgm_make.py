"""Generate an original, calm background track (soft pads plus sparse bell-piano notes). No samples, no licences.
usage: python bgm_make.py OUT.mp3 --minutes 12 --key D --seed 1
The track is normalised to about -20 dB RMS; mix_bgm.py lowers it under the voice."""
import argparse
import os
import subprocess

import numpy as np
from scipy.signal import fftconvolve, lfilter

SR = 32000
KEYS = {"D": 50, "F": 53, "G": 55, "A": 57, "C": 48}
MAJ = [0, 4, 7, 11, 14]
PROG = [(0, MAJ), (-3, [0, 3, 7, 10, 14]), (-5, MAJ), (-7, [0, 4, 7, 9, 14])]
PENT = [0, 2, 4, 7, 9]


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12.0)


def env_cos(n, fade):
    e = np.ones(n)
    f = min(fade, n // 2)
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, f))
    e[:f] = ramp
    e[-f:] = ramp[::-1]
    return e


def pad(freq, dur, rng):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for det in (-0.0015, 0.0, 0.0017):
        ph = rng.uniform(0, 2 * np.pi)
        f = freq * (1 + det)
        x += np.sin(2 * np.pi * f * t + ph) + 0.45 * np.sin(2 * np.pi * 2 * f * t + ph) + 0.08 * np.sin(2 * np.pi * 3 * f * t)
    trem = 1 + 0.12 * np.sin(2 * np.pi * rng.uniform(0.05, 0.12) * t + rng.uniform(0, 6))
    return x * trem * env_cos(n, int(5.5 * SR)) / 3.5


def pluck(freq, rng):
    n = int(4.5 * SR)
    t = np.arange(n) / SR
    x = np.exp(-t / 1.1) * (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t / 0.5) + 0.08 * np.sin(2 * np.pi * 3.01 * freq * t) * np.exp(-t / 0.25))
    x[: int(0.006 * SR)] *= np.linspace(0, 1, int(0.006 * SR))
    return x * rng.uniform(0.6, 1.0)


def reverb_ir(rng, seconds=3.2):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ir = rng.normal(0, 1, n) * np.exp(-t / 0.9)
    ir = lfilter([1 - 0.55], [1, -0.55], ir)
    return ir / np.sqrt(np.sum(ir ** 2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--minutes", type=float, default=12)
    ap.add_argument("--key", default="D", choices=list(KEYS))
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    root = KEYS[a.key]
    total = int(a.minutes * 60 * SR)
    dry = np.zeros(total + 12 * SR)
    chord_len = 16.0
    ci = 0
    pos = 0.0
    while pos < a.minutes * 60:
        shift, notes = PROG[ci % len(PROG)]
        for k in notes[:4]:
            m = root + shift + k + 12
            p = pad(midi(m), chord_len + 5, rng)
            i0 = int(pos * SR)
            dry[i0:i0 + len(p)] += p * 0.9
        ci += 1
        pos += chord_len
    pos = 4.0
    while pos < a.minutes * 60:
        shift = PROG[int(pos // chord_len) % len(PROG)][0]
        deg = PENT[rng.integers(0, len(PENT))] + 12 * rng.integers(0, 2)
        f = midi(root + shift + 12 + deg)
        p = pluck(f, rng)
        i0 = int(pos * SR)
        dry[i0:i0 + len(p)] += p * 0.22
        pos += rng.uniform(3.0, 7.5)
    dry = dry[:total]
    ir_l, ir_r = reverb_ir(rng), reverb_ir(rng)
    wet_l = fftconvolve(dry, ir_l)[:total]
    wet_r = fftconvolve(dry, ir_r)[:total]
    left = 0.55 * dry + 0.9 * wet_l
    right = 0.55 * dry + 0.9 * wet_r
    out = np.stack([left, right], 1)
    out = 0.5 * out + 0.5 * lfilter([0.6], [1, -0.4], out, axis=0)
    fade = int(6 * SR)
    out[:fade] *= np.linspace(0, 1, fade)[:, None]
    out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    rms = np.sqrt(np.mean(out ** 2))
    out = out * (10 ** (-20 / 20) / rms)
    out = np.clip(out, -0.95, 0.95)
    pcm = (out * 32767).astype("<i2")
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    p = subprocess.Popen([ff, "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libmp3lame", "-b:a", "128k", a.out], stdin=subprocess.PIPE)
    p.communicate(pcm.tobytes())
    print("wrote", a.out, round(os.path.getsize(a.out) / 1e6, 1), "MB", a.minutes, "min, key", a.key)


if __name__ == "__main__":
    main()
