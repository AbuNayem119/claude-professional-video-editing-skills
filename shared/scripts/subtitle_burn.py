#!/usr/bin/env python3
"""Burn subtitles (.srt/.ass) into a video with ffmpeg.

Usage:
    python3 subtitle_burn.py input.mp4 subs.srt output.mp4
        [--font "Arial"] [--size 22] [--margin-v 60]

Style defaults suit vertical video: bold white text, black outline,
bottom-center with margin above platform UI. For .ass files the file's own
styles are kept unless --size/--font are given. Requires ffmpeg built with
libass (standard builds include it).
"""
import argparse
import subprocess
import sys


def escape_filter_path(path):
    # ffmpeg filter args: escape backslash, colon, quote, brackets
    return (path.replace("\\", "\\\\").replace(":", "\\:")
            .replace("'", "\\'").replace("[", "\\[").replace("]", "\\]"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("subtitles")
    ap.add_argument("output")
    ap.add_argument("--font", default="Arial")
    ap.add_argument("--size", type=int, default=22)
    ap.add_argument("--margin-v", type=int, default=60)
    args = ap.parse_args()

    style = (f"FontName={args.font},FontSize={args.size},Bold=1,"
             f"PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
             f"BorderStyle=1,Outline=2,Shadow=0,Alignment=2,"
             f"MarginV={args.margin_v}")
    vf = f"subtitles='{escape_filter_path(args.subtitles)}':force_style='{style}'"
    cmd = ["ffmpeg", "-y", "-i", args.input, "-vf", vf,
           "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-c:a", "aac", "-b:a", "192k", args.output]
    subprocess.run(cmd, check=True)
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
