#!/usr/bin/env python3
"""Write the character-lock video formula to /output/entry.txt (stdlib only)."""
import os

LINE = (
    "LOCK: Pip, round teal fox, cream muzzle/belly, navy scarf, amber eyes, "
    "3-head proportions, flat 2D storybook, thick outline. "
    "1 SHEET: front/side/back + 6 expressions + palette hex = ref.png; never regenerate Pip, only edit from ref. "
    "2 SHOT: 'Pip [anchors verbatim], [action], [setting], [wide/medium/close], flat 2D storybook, "
    "thick outline --seed 4217 --cref ref.png --cw 80' Negative: extra limbs, outfit/color change, 3D, text. "
    "3 CONTINUITY: same seed+cref every shot; LoRA from 15 sheet crops at 0.7 if supported; reuse scarf/prop/background "
    "plates; last frame of shot N is first-frame ref of N+1. "
    "4 VOICE: one voice ID, rate 0.95; record dialogue first, animate visemes to audio; room tone + "
    "soft piano at -18dB under dialogue. "
    "5 QC: upscale 2x, interpolate 24fps, deflicker; check first/mid/last frame vs sheet; export 1080x1920 H.264, -14 LUFS. "
    "FIX: face drifts, raise --cw; flicker, lower motion and lock background; lip-sync off, shift audio 80ms; colors shift, re-apply palette LUT."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except PermissionError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
