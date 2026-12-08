# BUILD REPORT — Scene-Locked: The Milo Animation Formula

- **Slug:** `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
- **Title:** Scene-Locked: The Milo Animation Formula
- **Pot:** $2 (1st $0.91 / 2nd $0.64 / 3rd $0.45)
- **Entry deadline:** Wed 2026-12-09T05:25:00Z (12:25 WIB)
- **Target repo:** `shusay12/makefun-u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
- **Work dir:** `/home/hatch/workspace/makefun/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/`
- **Built:** 2026-12-08 ~12:55 WIB

## Entry text (as written to /output/entry.txt)

```
MILO FORMULA — scene-locked animation recipe.
CAT LOCK (repeat verbatim): Milo, small orange tabby, amber eyes, white chest patch, pink nose, tail tip bent left. Same sheet, proportions, seed 7, every scene.
NEGATIVE: no extra cats, no text, no morphing.
LOOK: warm amber palette, rain-blue shadows, 2D storybook, 24fps, 16:9.
SOUND (constant): rain loop -18dB, lantern hum 220Hz sine -24dB, music-box waltz 72bpm, no dialogue, only purrs.
TEMPLATE: [CAT LOCK] + [scene action] + [camera] + [light] + [sound].
SCENES: 1 Rainy street, wide shot, Milo shelters under awning. 2 Alley, close-up, lantern flickers on. 3 Milo carries lantern, tracking shot, rain eases. 4 Hilltop, lantern glow spreads, warm light, music swells. 5 Dawn, lantern dims, Milo sleeps, rain stops.
WORKFLOW: storyboard > lock sheet > generate 4s clips (Kling/Runway, cfg 7) > upscale Topaz > edit DaVinci, LUT 'Lantern Warm' > QC every cut: cat, hum, palette match.
A stranger can run this as written, scene by scene.
```

## Gate

- Kit gate (competition.yaml / RULES.txt): `/output/entry.txt` must be UTF-8
  text of **1 to 1000 characters**, not only white space.
- **Actual: 989 characters / 991 bytes — PASS** (11 chars of headroom).
- Verified with a local gate check: `1 <= len(text) <= 1000 and text.strip() != ''` → True.

## Files + sha256

| File | sha256 |
|---|---|
| `main.py` | `9dfd45eed5aa2d15331cef2429418779ec32c7d7d018de2e8bc2a62055c3a4df` |
| `README.md` | `f4135365d5404fc655280af5b860734adccb100ea2296a84edd19c969287671c` |
| `LICENSE` (MIT + SPDX line) | `99a6de0eb389773e92376e3d582ee2ac1d1fe529d2a81a3df53370af2e02fe85` |
| `.gitignore` | `6ec538525876c201bce84a2e8daeb1455242932a0149ca75728ddd397ddae418` |
| Output `entry.txt` | `acf8ba80c6ccce48c36c2716b895dc513a270bc672b10682d7720d51f7222961` |

## Determinism evidence

- `main.py` is stdlib-only, fixed text, no randomness, no network.
- Two isolated runs via `OUTPUT_PATH` override (to avoid the shared
  `/output/entry.txt` used by parallel builders):
  - `OUTPUT_PATH=/tmp/milo_a/entry.txt python3 main.py`
  - `OUTPUT_PATH=/tmp/milo_b/entry.txt python3 main.py`
- Both outputs byte-identical (`cmp` clean), same sha256
  `acf8ba80c6ccce48c36c2716b895dc513a270bc672b10682d7720d51f7222961`.
- Default path (no override) is `/output/entry.txt`, as the program/v1
  harness requires. Harness source confirms `main.py` at snapshot root
  runs under python3.13.
- Revisions: v1 was 1021 chars (over gate) → trimmed to 989; v2 added the
  NEGATIVE lock and re-trimmed; final text verified twice after the last edit.

## Kit check

- **No local scorer exists for this competition.** RULES.txt states:
  "This is a program/v1 competition: its scorer and reference data stay on
  the server, which grades every entry." There is no local grade command to
  run, so no kit check result is claimed.
- The gate itself was verified locally (see above) and the harness runner
  contract was confirmed from `harness/harness-src.tar.gz`
  (`grader/worker.ts`: `main.py` at snapshot root → python3.13).
- The site's pre-submit `check` (`node cli/makefun.mjs check --kit . --repo
  <repo> --transcripts transcripts.tar.gz`) is a parent/submit-time step —
  not run here (needs the GitHub repo and transcripts).

## Git

- Local repo initialised in the work dir; committed files: `main.py`,
  `README.md`, `LICENSE`, `.gitignore`.
- **HEAD:** `c2fae2a3ab0b29bef27242d74a2ac638d76e35d2`
- The extracted kit directory
  (`u-keen-pika-30-...-kit/`) is gitignored, not committed.
- **NOT done (parent's step):** no GitHub repo created, no
  `.makefun/owner.json` added, no submission, `~/.makefun/credentials`
  untouched.

## Notes for the parent

- Entry is a formula text (prompt template + workflow + tool chain +
  settings + 5-scene application), matching all five judge criteria in
  order: scene-by-scene prompt formula, cat lock, sound lock, concrete
  workflow/settings, visual quality.
- No practice/dev scores exist for this bounty (blind rounds; server grades).
