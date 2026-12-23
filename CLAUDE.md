# Project notes

## Ads work (Claude Ads pack)

The Claude Ads skill pack (v2.1.0, MIT, by AgriciDaniel) is installed in this repository.

- `/ads` is the entry point: `.claude/skills/ads/SKILL.md`, with its references, scripts and control-plane resources beside it.
- Focused skills live in `.claude/skills/ads-*/` (`ads-meta`, `ads-audit`, `ads-plan`, `ads-create`, `ads-launch`, ...).
- The pack's worker agents live in `.claude/agents/`.
- The complete upstream source, including tests, installers and the optional cockpit mod, is kept unmodified in `vendor/claude-ads/`. Refresh the installed copies from there when upgrading.
- The Python helpers under `.claude/skills/ads/scripts/` need the packages in `.claude/skills/ads/requirements.txt`; they are not preinstalled in a fresh session.

## Film work (Lemo-Opuscar)

The Lemo-Opuscar skill (by Lemomo / LemoLab) is installed in `.claude/skills/lemo-opuscar/`, unmodified apart from the added license files.

- Only the small skill is committed. The style library itself is downloaded to `~/lemo-opuscar` on first use in each fresh session by `scripts/setup.sh`.
- Adding sound to a film (`core/render/mux.sh`) needs ffmpeg 7 or newer; the cloud session had 6.1.
- Films made with it may be used commercially. The style guides are CC BY-NC 4.0: do not sell them or commit adapted copies to this public repository.
- Keep film projects and client material out of this public repository.

## Standing rules from the owner

- Tell the owner before doing anything on an ad account or store, and never launch, activate, pause, edit, delete or spend without an explicit go-ahead for that exact action. Build campaigns paused and present them for review first.
- Accuracy comes first for audits and agents: every finding must rest on data read from the live account, store or a supplied export. Report `unknown` when evidence is missing instead of guessing, and say when a number is an estimate.
- The owner writes in Kuwaiti Arabic; reply in the same dialect, in plain language.

## Privacy

This repository is public. Never commit business or client data: sales figures, ad account or pixel IDs, exports, screenshots, audit runs or campaign plans. Claude Ads writes its runs and profiles under `.claude-ads/`, which is gitignored; keep it that way.
