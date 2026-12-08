#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the production formula to /output/entry.txt (or $OUTPUT_PATH).
Deterministic: fixed text, no randomness, no network, stdlib only.
"""

import os

ENTRY = (
    "MILO FORMULA — scene-locked animation recipe.\n"
    "CAT LOCK (repeat verbatim): Milo, small orange tabby, amber eyes, "
    "white chest patch, pink nose, tail tip bent left. Same sheet, "
    "proportions, seed 7, every scene.\n"
    "NEGATIVE: no extra cats, no text, no morphing.\n"
    "LOOK: warm amber palette, rain-blue shadows, 2D storybook, 24fps, "
    "16:9.\n"
    "SOUND (constant): rain loop -18dB, lantern hum 220Hz sine -24dB, "
    "music-box waltz 72bpm, no dialogue, only purrs.\n"
    "TEMPLATE: [CAT LOCK] + [scene action] + [camera] + [light] + [sound].\n"
    "SCENES: 1 Rainy street, wide shot, Milo shelters under awning. "
    "2 Alley, close-up, lantern flickers on. 3 Milo carries lantern, "
    "tracking shot, rain eases. 4 Hilltop, lantern glow spreads, warm "
    "light, music swells. 5 Dawn, lantern dims, Milo sleeps, rain stops.\n"
    "WORKFLOW: storyboard > lock sheet > generate 4s clips (Kling/Runway, "
    "cfg 7) > upscale Topaz > edit DaVinci, LUT 'Lantern Warm' > QC every "
    "cut: cat, hum, palette match.\n"
    "A stranger can run this as written, scene by scene."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
