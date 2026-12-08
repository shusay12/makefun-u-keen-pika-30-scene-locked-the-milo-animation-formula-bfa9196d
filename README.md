# Scene-Locked: The Milo Animation Formula

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![competition](https://img.shields.io/badge/competition-u--keen--pika--30--scene--locked--the--milo--animation--formula--bfa9196d-orange)](https://make.fun/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![entry](https://img.shields.io/badge/entry-program%2Fv1-green)](https://make.fun)

Entry for **Scene-Locked: The Milo Animation Formula** — the formula a studio
could hand to a model so AI animation video of *Milo the Orange Cat and the
Rain Lantern* holds character, sound and visual quality scene after scene,
from the first rainy street to the lantern's glow.

## What it is

`main.py` (stdlib only, no network, deterministic) writes one text to
`/output/entry.txt` — 989 characters, inside the 1–1000 gate. The formula
covers:

- **CAT LOCK** — Milo's design repeated verbatim in every prompt (small
  orange tabby, amber eyes, white chest patch, pink nose, tail tip bent
  left), same reference sheet, same proportions, seed 7.
- **NEGATIVE** — no extra cats, no text, no morphing.
- **LOOK** — warm amber palette, rain-blue shadows, 2D storybook, 24fps,
  16:9.
- **SOUND** — rain loop −18 dB, lantern hum 220 Hz sine −24 dB, music-box
  waltz 72 bpm, no dialogue, only purrs — constant across scenes.
- **TEMPLATE** — `[CAT LOCK] + [scene action] + [camera] + [light] + [sound]`.
- **SCENES** — five scenes: rainy street → alley lantern flickers on →
  Milo carries the lantern → hilltop glow spreads → dawn, Milo sleeps.
- **WORKFLOW** — storyboard → lock sheet → 4 s clips (Kling/Runway,
  cfg 7) → Topaz upscale → DaVinci edit, LUT "Lantern Warm" → QC every cut
  on cat, hum and palette.

## Run

```sh
python3 main.py          # writes /output/entry.txt
OUTPUT_PATH=out.txt python3 main.py   # isolated run (local testing)
```

Two runs produce byte-identical output
(sha256 `acf8ba80c6ccce48c36c2716b895dc513a270bc672b10682d7720d51f7222961`).

## License

MIT — see [LICENSE](LICENSE).
