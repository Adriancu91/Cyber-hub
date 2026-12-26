#!/usr/bin/env python3
"""The proof of the VP8 decoder (key frames): makes films of key frames only with libvpx (through ffmpeg), decodes
them with our decoder (`examples/vp8_dec`) and with ffmpeg's, and compares every frame byte by byte.

Usage: python3 tools/proba_vp8_dec.py <work folder> [our films (.ivf) ...]
Needs ffmpeg with libvpx. Nothing of this goes into the hub: the films are made again each time.
"""
import collections
import os
import subprocess
import sys

work = sys.argv[1]
ours = sys.argv[2:]
os.makedirs(work, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
dec = os.path.join(here, "..", "target", "release", "examples", "vp8_dec")

SOURCES = {
    "test": "testsrc=size={s}:rate=10",
    "mandel": "mandelbrot=size={s}:rate=10",
    "bars": "smptebars=size={s}:rate=10",
    "noise": "nullsrc=size={s}:rate=10,geq=lum='random(1)*255':cb='random(2)*255':cr='random(3)*255'",
    "life": "life=size={s}:rate=10:mold=10:ratio=0.1",
    "rgb": "rgbtestsrc=size={s}:rate=10",
}
# (name, source, size, frames, libvpx options)
CASES = []
for size in ["1x1", "2x2", "15x9", "16x16", "17x33", "33x17", "64x48", "176x144", "352x288"]:
    CASES.append(("test", size, 4, ["-b:v", "400k"]))
for src in ["mandel", "bars", "noise", "life", "rgb"]:
    CASES.append((src, "176x144", 4, ["-b:v", "300k"]))
for q in [0, 4, 20, 40, 63]:
    CASES.append(("mandel", "160x120", 3, ["-qmin", str(q), "-qmax", str(q), "-crf", str(q), "-b:v", "0"]))
for parts in [2, 4, 8]:
    CASES.append(("test", "320x240", 3, ["-b:v", "500k", "-slices", str(parts)]))
for sharp in [0, 3, 7]:
    CASES.append(("noise", "96x64", 3, ["-b:v", "200k", "-sharpness", str(sharp)]))
for profile in [1, 2, 3]:
    CASES.append(("test", "176x144", 3, ["-b:v", "300k", "-profile:v", str(profile)]))
CASES.append(("noise", "176x144", 3, ["-b:v", "50k"]))
CASES.append(("noise", "176x144", 3, ["-b:v", "20M", "-qmin", "0", "-qmax", "0", "-crf", "0"]))
CASES.append(("test", "176x144", 3, ["-b:v", "300k", "-deadline", "realtime", "-cpu-used", "8"]))
CASES.append(("bars", "176x144", 3, ["-b:v", "300k", "-error-resilient", "partitions", "-slices", "4"]))
CASES.append(("mandel", "176x144", 3, ["-b:v", "300k", "-static-thresh", "1000"]))
CASES.append(("life", "176x144", 3, ["-crf", "10", "-b:v", "1M"]))

films = []
for i, (src, size, frames, opts) in enumerate(CASES):
    name = os.path.join(work, "k%02d-%s-%s.ivf" % (i, src, size))
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i", SOURCES[src].format(s=size),
                    "-frames:v", str(frames), "-c:v", "libvpx", "-g", "1", "-keyint_min", "1", "-auto-alt-ref", "0"] + opts + [name], check=True)
    films.append(name)
films += ours

same = frames_total = 0
seen = collections.Counter()
bad = []
for f in films:
    mine, ref = f + ".ours.yuv", f + ".ref.yuv"
    out = subprocess.run([dec, f, mine], capture_output=True, text=True).stdout.splitlines()
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", f, "-f", "rawvideo", "-pix_fmt", "yuv420p", ref], check=True)
    keys = [l for l in out if "filter" in l]
    for l in keys:
        w = l.split()
        seen["filter " + w[3] + (" level>0" if w[4] != "0" else " level 0")] += 1
        seen["sharpness " + w[5]] += 1
        seen["partitions " + w[7]] += 1
        seen["segments " + w[9]] += 1
    frames_total += len(out)
    a, b = open(mine, "rb").read(), open(ref, "rb").read()
    if a == b and len(keys) == len(out):
        same += 1
    else:
        bad.append((f, len(a), len(b), [l for l in out if "filter" not in l][:3]))
print("films identical: %d / %d (frames: %d)" % (same, len(films), frames_total))
for k in sorted(seen):
    print("  %-24s %d" % (k, seen[k]))
for b in bad:
    print("DIFFERENT", b)
