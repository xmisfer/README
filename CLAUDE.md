# Project notes

## Ads work (Claude Ads pack)

The Claude Ads skill pack (v2.1.0, MIT, by AgriciDaniel) is installed in this repository.

- `/ads` is the entry point: `.claude/skills/ads/SKILL.md`, with its references, scripts and control-plane resources beside it.
- Focused skills live in `.claude/skills/ads-*/` (`ads-meta`, `ads-audit`, `ads-plan`, `ads-create`, `ads-launch`, ...).
- The pack's worker agents live in `.claude/agents/`.
- The complete upstream source, including tests, installers and the optional cockpit mod, is kept unmodified in `vendor/claude-ads/`. Refresh the installed copies from there when upgrading.
- The Python helpers under `.claude/skills/ads/scripts/` need the packages in `.claude/skills/ads/requirements.txt`; they are not preinstalled in a fresh session.

## Music work

Two plugins are enabled for this project in `.claude/settings.json`, each pinned to the release tag that was reviewed. Review the code again before moving a tag.

- `bitwize-music` (v0.108.0): Suno workflow skills (lyrics, style prompts, mixing, mastering, release) and an MCP server that needs its `requirements.txt` in `~/.bitwize-music/venv`.
- `music-skill` (v0.18.0): writes instrumental music as editable notes. Needs FluidSynth, FFmpeg and `scripts/bootstrap.py`; the configuration goes in `~/.music-skill/local-config.json`.

These Python packages and tools are not preinstalled in a fresh session.

## Video and research plugins

Also enabled in `.claude/settings.json`, pinned to the reviewed versions:

- `explainer-video` (commit 54f8e68, pinned through `.claude/marketplace/` because upstream has no tags): explainer videos drawn in code. Run `npm install --ignore-scripts` in its installed folder before the first render.
- `hyperframes` (v0.10.72): HTML rendered to video. Usage notes are off; never send `events`, `feedback` or `publish`, which can carry the owner's request text to a public channel.
- `last30days` (v5.1.2): recent-topic research. Browser cookies, automatic brief saving, the star prompt and the downloaded native binary are off through `env`; keep them off unless the owner asks.

## Standing rules from the owner

- Tell the owner before doing anything on an ad account or store, and never launch, activate, pause, edit, delete or spend without an explicit go-ahead for that exact action. Build campaigns paused and present them for review first.
- Accuracy comes first for audits and agents: every finding must rest on data read from the live account, store or a supplied export. Report `unknown` when evidence is missing instead of guessing, and say when a number is an estimate.
- The owner writes in Kuwaiti Arabic; reply in the same dialect, in plain language.

## Privacy

This repository is public. Never commit business or client data: sales figures, ad account or pixel IDs, exports, screenshots, audit runs or campaign plans. Claude Ads writes its runs and profiles under `.claude-ads/`, which is gitignored; keep it that way.
