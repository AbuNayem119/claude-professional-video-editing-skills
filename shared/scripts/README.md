# Shared helper scripts

Small Python utilities wrapping [ffmpeg](https://ffmpeg.org/) (must be on
PATH; Python 3.8+, no extra packages). Skills reference these so Claude can
run real edits, not only give advice.

| Script | What it does | Example |
|---|---|---|
| `silence_cut.py` | Removes long silences (jump-cut tightening) | `python3 silence_cut.py in.mp4 out.mp4 --min-silence 0.6` |
| `loudness_normalize.py` | Two-pass loudnorm to target LUFS | `python3 loudness_normalize.py in.mp4 out.mp4 --lufs -14` |
| `vertical_reframe.py` | 9:16 reframe, center-crop or blurred background | `python3 vertical_reframe.py in.mp4 out.mp4 --mode blur` |
| `thumbnail_extract.py` | Evenly sampled thumbnail candidate frames | `python3 thumbnail_extract.py in.mp4 thumb --count 6` |
| `subtitle_burn.py` | Burns .srt/.ass subtitles into the video | `python3 subtitle_burn.py in.mp4 subs.srt out.mp4` |

Run any script with `--help` for options. Always keep the original file;
scripts write a new output file and never modify the input.

Skill-specific helpers live in each skill's own `scripts/` folder; only
cross-skill utilities belong here. See
[docs/adding-a-skill.md](../../docs/adding-a-skill.md) for the folder
convention.
