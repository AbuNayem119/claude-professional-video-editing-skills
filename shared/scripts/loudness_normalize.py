#!/usr/bin/env python3
"""Normalize audio loudness to a target LUFS with ffmpeg loudnorm (two-pass).

Usage:
    python3 loudness_normalize.py input.mp4 output.mp4 [--lufs -14] [--tp -1] [--lra 11]

Defaults target -14 LUFS / -1 dBTP (YouTube, Reels, TikTok, Shorts).
Use --lufs -16 for podcasts, -23 for broadcast (EBU R128).
Video stream is copied when possible. Requires ffmpeg/ffprobe on PATH.
"""
import argparse
import json
import re
import subprocess
import sys


def measure(path, lufs, tp, lra):
    proc = subprocess.run(
        ["ffmpeg", "-i", path, "-vn", "-af",
         f"loudnorm=I={lufs}:TP={tp}:LRA={lra}:print_format=json",
         "-f", "null", "-"],
        capture_output=True, text=True)
    match = re.search(r"\{\s*\"input_i\".*?\}", proc.stderr, re.S)
    if not match:
        raise RuntimeError("loudnorm measurement failed:\n" + proc.stderr[-2000:])
    return json.loads(match.group(0))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--lufs", type=float, default=-14)
    ap.add_argument("--tp", type=float, default=-1)
    ap.add_argument("--lra", type=float, default=11)
    args = ap.parse_args()

    m = measure(args.input, args.lufs, args.tp, args.lra)
    print(f"Measured: {m['input_i']} LUFS, TP {m['input_tp']} dBTP, "
          f"LRA {m['input_lra']} LU")
    loudnorm = (
        f"loudnorm=I={args.lufs}:TP={args.tp}:LRA={args.lra}"
        f":measured_I={m['input_i']}:measured_TP={m['input_tp']}"
        f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
        f":offset={m['target_offset']}:linear=true")
    cmd = ["ffmpeg", "-y", "-i", args.input,
           "-map", "0:v?", "-map", "0:a:0",
           "-c:v", "copy", "-af", loudnorm,
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", args.output]
    subprocess.run(cmd, check=True)
    print(f"Wrote {args.output} at {args.lufs} LUFS target")
    return 0


if __name__ == "__main__":
    sys.exit(main())
