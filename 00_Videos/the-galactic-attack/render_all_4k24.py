#!/usr/bin/env python3
"""Render all 64 THE GALACTIC ATTACK shots at 4K, 24 fps.

Usage:
    python render_all_4k24.py            # render all 64 (skips finished)
    python render_all_4k24.py 1 2 6      # render only shots 1, 2, 6
    python render_all_4k24.py --dry-run  # print the commands only
    python render_all_4k24.py --gpu      # use the OpenGL (GPU) renderer

Output: final_4k_renders/shot_0001.mp4 ... shot_0064.mp4 (3840x2160, 24 fps)
Requires: Manim Community 0.22.1 and the Silkscreen font installed.
"""
import shutil
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUT = BASE_DIR / "final_4k_renders"
MEDIA = BASE_DIR / "media"
MANIM_BIN = shutil.which("manim") or sys.executable

# shot number -> (file, scene class). This is the approved final v2 mapping.
SHOTS = {
    1: ("bespoke_opening.py", "Bespoke0001"),
    2: ("impress_samples.py", "Shot0002Motion"),
    3: ("impress_samples.py", "Shot0003Motion"),
    4: ("bespoke_fix_4_7.py", "Shot0004Bespoke"),
    5: ("bespoke_opening.py", "Bespoke0005"),  # extended, not the sample
    6: ("timeline_shots.py", "Shot0006"),
    7: ("bespoke_fix_4_7.py", "Shot0007Bespoke"),
    8: ("timeline_shots.py", "Shot0008"),
    10: ("timeline_shots.py", "Shot0010"),
    56: ("timeline_shots.py", "Shot0056"),
    57: ("timeline_shots.py", "Shot0057"),
}
for n in list(range(9, 17)) + list(range(17, 65)):
    if n in SHOTS:
        continue
    if n <= 16:
        f = "bespoke_9_16.py"
    elif n <= 24:
        f = "bespoke_17_24.py"
    elif n <= 32:
        f = "bespoke_25_32.py"
    elif n <= 40:
        f = "bespoke_33_40.py"
    elif n <= 48:
        f = "bespoke_41_48.py"
    else:
        f = "bespoke_49_64.py"
    SHOTS[n] = (f, f"Shot{n:04d}Bespoke")


def cleanup_partials():
    for partial_dir in MEDIA.rglob("partial_movie_files"):
        if partial_dir.is_dir():
            shutil.rmtree(partial_dir, ignore_errors=True)


def main():
    args = sys.argv[1:]
    dry = "--dry-run" in args
    gpu = "--gpu" in args
    shot_args = [a for a in args if not a.startswith("--")]
    wanted = sorted(int(a) for a in shot_args) if shot_args else list(range(1, 65))
    OUT.mkdir(exist_ok=True)
    MEDIA.mkdir(exist_ok=True)
    failed = []

    for n in wanted:
        src, scene = SHOTS[n]
        dest = OUT / f"shot_{n:04d}.mp4"
        if dest.exists() and dest.stat().st_size > 0:
            print(f"[{n:02d}/64] skip (already rendered) {dest.name}", flush=True)
            continue
        cmd = [
            MANIM_BIN, "render",
            "-qk",  # fourk quality = 3840x2160
            "--fps", "24",
            "--media_dir", str(MEDIA),
            "-o", f"shot_{n:04d}",
            src, scene,
        ]
        if gpu:
            cmd += ["--renderer=opengl"]
        print(f"[{n:02d}/64] {' '.join(cmd)}", flush=True)
        if dry:
            continue
        r = subprocess.run(cmd, cwd=BASE_DIR)
        found = sorted(MEDIA.rglob(f"shot_{n:04d}.mp4"),
                       key=lambda p: p.stat().st_mtime)
        cleanup_partials()
        if r.returncode != 0 or not found:
            print(f"[{n:02d}/64] FAILED", flush=True)
            failed.append(n)
            continue
        shutil.copy2(found[-1], dest)
        print(f"[{n:02d}/64] done -> {dest}", flush=True)

    if failed:
        print("Failed shots:", failed, file=sys.stderr)
        sys.exit(1)
    print("All requested shots rendered to", OUT)


if __name__ == "__main__":
    main()
