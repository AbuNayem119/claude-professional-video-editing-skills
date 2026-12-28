#!/usr/bin/env python3
"""Reframe a video to vertical 9:16 (1080x1920) for Reels/TikTok/Shorts.

Usage:
    python3 vertical_reframe.py input.mp4 output.mp4 [--mode crop|blur] [--x 0.5]

crop: center-crop (use --x 0..1 to shift the crop window horizontally).
blur: full frame scaled to width over a blurred, zoomed background.
Requires ffmpeg on PATH.
"""
import argparse
import subprocess
import sys


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--mode", choices=["crop", "blur"], default="crop")
    ap.add_argument("--x", type=float, default=0.5,
                    help="crop window center as fraction of width 0..1 (crop mode)")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1920)
    args = ap.parse_args()
    w, h = args.width, args.height

    if args.mode == "crop":
        # scale so height matches, then crop width around --x position
        vf = (f"scale=-2:{h},"
              f"crop={w}:{h}:x='max(0,min(iw-{w},(iw*{args.x})-{w}/2))':y=0,"
              f"setsar=1")
        cmd = ["ffmpeg", "-y", "-i", args.input, "-vf", vf,
               "-c:v", "libx264", "-preset", "medium", "-crf", "18",
               "-c:a", "aac", "-b:a", "192k", args.output]
    else:
        fc = (f"[0:v]split[a][b];"
              f"[a]scale={w}:{h}:force_original_aspect_ratio=increase,"
              f"crop={w}:{h},gblur=sigma=40,eq=brightness=-0.08[bg];"
              f"[b]scale={w}:-2[fg];"
              f"[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1[v]")
        cmd = ["ffmpeg", "-y", "-i", args.input, "-filter_complex", fc,
               "-map", "[v]", "-map", "0:a?",
               "-c:v", "libx264", "-preset", "medium", "-crf", "18",
               "-c:a", "aac", "-b:a", "192k", args.output]
    subprocess.run(cmd, check=True)
    print(f"Wrote {args.output} ({w}x{h}, mode={args.mode})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
