#!/usr/bin/env python3
"""Extract thumbnail candidate frames from a video.

Usage:
    python3 thumbnail_extract.py input.mp4 out_prefix [--count 6] [--width 1280]

Writes out_prefix_01.jpg ... out_prefix_NN.jpg, sampled evenly across the
video (skipping the first/last 5%). Pick the sharpest, most expressive frame
as the thumbnail base. Requires ffmpeg/ffprobe on PATH.
"""
import argparse
import subprocess
import sys


def probe_duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("out_prefix")
    ap.add_argument("--count", type=int, default=6)
    ap.add_argument("--width", type=int, default=1280)
    args = ap.parse_args()

    duration = probe_duration(args.input)
    start, end = duration * 0.05, duration * 0.95
    written = []
    for i in range(args.count):
        t = start if args.count == 1 else start + (end - start) * i / (args.count - 1)
        out = f"{args.out_prefix}_{i + 1:02d}.jpg"
        subprocess.run(
            ["ffmpeg", "-y", "-ss", f"{t:.3f}", "-i", args.input,
             "-frames:v", "1", "-vf", f"scale={args.width}:-2",
             "-q:v", "2", out],
            check=True, capture_output=True)
        written.append(out)
        print(f"{out}  @ {t:.2f}s")
    print(f"Wrote {len(written)} frame(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
