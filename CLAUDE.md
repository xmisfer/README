# Project notes

## Ads work (Claude Ads pack)

The Claude Ads skill pack (v2.1.0, MIT, by AgriciDaniel) is installed in this repository.

- `/ads` is the entry point: `.claude/skills/ads/SKILL.md`, with its references, scripts and control-plane resources beside it.
- Focused skills live in `.claude/skills/ads-*/` (`ads-meta`, `ads-audit`, `ads-plan`, `ads-create`, `ads-launch`, ...).
- The pack's worker agents live in `.claude/agents/`.
- The complete upstream source, including tests, installers and the optional cockpit mod, is kept unmodified in `vendor/claude-ads/`. Refresh the installed copies from there when upgrading.
- The Python helpers under `.claude/skills/ads/scripts/` need the packages in `.claude/skills/ads/requirements.txt`; they are not preinstalled in a fresh session.

## CawCut skills

The official CawCut skills (v0.12.0, MIT, from `cawcut/skill`) are installed in `.claude/skills/cawcut-*/`, unmodified; `skills-lock.json` records the upstream commit. Refresh with `npx -y skills add cawcut/skill -y --skill '*' -a claude-code --copy`.

- Use the MCP route only. The CawCut MCP server (`https://mcp.cawcut.com/mcp`, OAuth) is added as a claude.ai connector, not in this repository. Do not install or upgrade the `cawcut` CLI.
- `cawcut-generate` and `cawcut-vn` drive the CLI only, so they are not usable on the MCP route; on MCP, generation goes through `cawcut-workflow` and VN import through the `vn.import` capability.
- Generation spends credits: show the estimate and get the owner's yes before every paid run.

## Standing rules from the owner

- Tell the owner before doing anything on an ad account or store, and never launch, activate, pause, edit, delete or spend without an explicit go-ahead for that exact action. Build campaigns paused and present them for review first.
- Accuracy comes first for audits and agents: every finding must rest on data read from the live account, store or a supplied export. Report `unknown` when evidence is missing instead of guessing, and say when a number is an estimate.
- The owner writes in Kuwaiti Arabic; reply in the same dialect, in plain language.

## Privacy

This repository is public. Never commit business or client data: sales figures, ad account or pixel IDs, exports, screenshots, audit runs or campaign plans. Claude Ads writes its runs and profiles under `.claude-ads/`, which is gitignored; keep it that way.
