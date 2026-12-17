# THE GALACTIC ATTACK — Manim code (approved final v2)

This is the exact code behind the approved 64-shot v2 set
(22:11 total, every shot longer than its voiceover estimate).
Render it yourself at **4K, 24 fps** — nothing in the code needs
changing, resolution is a render flag.

## Setup

- Python 3.10+
- `pip install manim==0.22.1`
- Install the **Silkscreen** font on your system (Google Fonts),
  otherwise text falls back to a different font and layouts shift.
- ffmpeg on PATH (Manim needs it).

## Render all 64 at 4K 24 fps

From inside this folder:

```
python render_all_4k24.py
```

Output: `renders_4k24/shot_0001.mp4` … `shot_0064.mp4`
(3840x2160, 24 fps). Finished shots are skipped on re-run.

Render only some shots:

```
python render_all_4k24.py 1 2 6
```

## Render one shot manually

`-qk` is Manim's fourk quality (3840x2160):

```
manim render -qk --fps 24 bespoke_opening.py Bespoke0001
```

## Shot → file / scene mapping

| Shots | File | Scene class |
|---|---|---|
| 1 | bespoke_opening.py | Bespoke0001 |
| 2 | impress_samples.py | Shot0002Motion |
| 3 | impress_samples.py | Shot0003Motion |
| 4 | bespoke_fix_4_7.py | Shot0004Bespoke |
| 5 | bespoke_opening.py | Bespoke0005 (extended version) |
| 6 | timeline_shots.py | Shot0006 |
| 7 | bespoke_fix_4_7.py | Shot0007Bespoke |
| 8 | timeline_shots.py | Shot0008 |
| 9, 11–16 | bespoke_9_16.py | Shot0009Bespoke … Shot0016Bespoke |
| 10 | timeline_shots.py | Shot0010 |
| 17–24 | bespoke_17_24.py | Shot0017Bespoke … Shot0024Bespoke |
| 25–32 | bespoke_25_32.py | Shot0025Bespoke … Shot0032Bespoke |
| 33–40 | bespoke_33_40.py | Shot0033Bespoke … Shot0040Bespoke |
| 41–48 | bespoke_41_48.py | Shot0041Bespoke … Shot0048Bespoke |
| 49–55, 58–64 | bespoke_49_64.py | Shot0049Bespoke … Shot0064Bespoke |
| 56 | timeline_shots.py | Shot0056 |
| 57 | timeline_shots.py | Shot0057 |

Note: `bespoke_opening.py` imports from `impress_samples.py`,
so keep all files in one folder and run from that folder.
