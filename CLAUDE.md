# Project notes

## Ads work (Claude Ads pack)

The Claude Ads skill pack (v2.1.0, MIT, by AgriciDaniel) is installed in this repository.

- `/ads` is the entry point: `.claude/skills/ads/SKILL.md`, with its references, scripts and control-plane resources beside it.
- Focused skills live in `.claude/skills/ads-*/` (`ads-meta`, `ads-audit`, `ads-plan`, `ads-create`, `ads-launch`, ...).
- The pack's worker agents live in `.claude/agents/`.
- The complete upstream source, including tests, installers and the optional cockpit mod, is kept unmodified in `vendor/claude-ads/`. Refresh the installed copies from there when upgrading.
- The Python helpers under `.claude/skills/ads/scripts/` need the packages in `.claude/skills/ads/requirements.txt`; they are not preinstalled in a fresh session.

## Brand work (Brand Building Skills)

The Brand Building Skills pack (v1.2.0, MIT, by Arnab Bag) is installed in this repository: 29 text-only skills in `.claude/skills/` (`brand-*`, `competitor-branding`, `target-audience`, `d2c-marketing`, `whatsapp-marketing`, ...). Its licence, README and version notes are in `vendor/brand-building-skills/`.

- For paid ads use the Claude Ads pack above, not this pack's `meta-ads` and `google-ads`: their guidance is dated 2024.
- Some of these skills say to infer missing client facts. The accuracy rule below wins: write `unknown` instead. Treat their benchmarks as unsourced.
- For STRiX garments and store work, the `strix-design` skill comes first.

## Film work (Lemo-Opuscar)

`/lemo-opuscar` (`.claude/skills/lemo-opuscar/`, by Lemomo (LemoLab), https://github.com/lemomo-ai/lemo-opuscar, unmodified) makes short films from code in 99 styles. Code is MIT, docs are CC BY-NC 4.0; see `LICENSE` beside it.

- The style library is not in this repository: `scripts/setup.sh` clones it to `~/lemo-opuscar`, so a fresh cloud session downloads it again. `setup.sh deps` installs the packages.
- The final mux needs ffmpeg 7+; the cloud container has 6.1. Workaround that was tested: download the `imageio-ffmpeg` wheel from PyPI, and put its bundled binary first on `PATH` as `ffmpeg` (`ffprobe` can stay the system one).
- Films and their project folders are not committed here: this repository is public.

## Standing rules from the owner

- Tell the owner before doing anything on an ad account or store, and never launch, activate, pause, edit, delete or spend without an explicit go-ahead for that exact action. Build campaigns paused and present them for review first.
- Accuracy comes first for audits and agents: every finding must rest on data read from the live account, store or a supplied export. Report `unknown` when evidence is missing instead of guessing, and say when a number is an estimate.
- The owner writes in Kuwaiti Arabic; reply in the same dialect, in plain language.

## Privacy

This repository is public. Never commit business or client data: sales figures, ad account or pixel IDs, exports, screenshots, audit runs or campaign plans. Claude Ads writes its runs and profiles under `.claude-ads/`, which is gitignored; keep it that way.
