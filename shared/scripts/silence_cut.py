#!/usr/bin/env python3
"""Remove long silences from a video (jump-cut style) using ffmpeg silencedetect.

Usage:
    python3 silence_cut.py input.mp4 output.mp4 [--noise -35dB] [--min-silence 0.6] [--keep 0.15]

Detects silent spans, keeps the non-silent parts (with a small padding kept
around speech), and concatenates them. Re-encodes video (libx264) and audio
(aac). Requires ffmpeg/ffprobe on PATH.
"""
import argparse
import re
import subprocess
import sys


def probe_duration(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def detect_silences(path, noise, min_silence):
    proc = subprocess.run(
        ["ffmpeg", "-i", path, "-af",
         f"silencedetect=noise={noise}:d={min_silence}", "-f", "null", "-"],
        capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", proc.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", proc.stderr)]
    silences = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else None
        silences.append((s, e))
    return silences


def keep_segments(duration, silences, keep):
    segments = []
    cursor = 0.0
    for start, end in silences:
        seg_end = min(duration, start + keep)
        if seg_end > cursor:
            segments.append((cursor, seg_end))
        if end is None:
            cursor = duration
        else:
            cursor = max(cursor, end - keep)
    if cursor < duration:
        segments.append((cursor, duration))
    # merge overlaps / drop tiny fragments
    merged = []
    for s, e in segments:
        if e - s < 0.05:
            continue
        if merged and s <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    return merged


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--noise", default="-35dB", help="silence threshold (default -35dB)")
    ap.add_argument("--min-silence", type=float, default=0.6,
                    help="minimum silence length in seconds to cut (default 0.6)")
    ap.add_argument("--keep", type=float, default=0.15,
                    help="padding kept around speech in seconds (default 0.15)")
    args = ap.parse_args()

    duration = probe_duration(args.input)
    silences = detect_silences(args.input, args.noise, args.min_silence)
    segments = keep_segments(duration, silences, args.keep)
    if not segments:
        print("No non-silent segments found; nothing written.", file=sys.stderr)
        return 1
    print(f"{len(segments)} segment(s) kept, "
          f"{sum(e - s for s, e in segments):.2f}s of {duration:.2f}s")

    parts = []
    for i, (s, e) in enumerate(segments):
        parts.append(f"[0:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS[v{i}]")
        parts.append(f"[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS[a{i}]")
    concat_in = "".join(f"[v{i}][a{i}]" for i in range(len(segments)))
    parts.append(f"{concat_in}concat=n={len(segments)}:v=1:a=1[v][a]")

    cmd = ["ffmpeg", "-y", "-i", args.input,
           "-filter_complex", ";".join(parts),
           "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-c:a", "aac", "-b:a", "192k", args.output]
    subprocess.run(cmd, check=True)
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
