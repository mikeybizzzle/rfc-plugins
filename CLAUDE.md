# RfC plugins

A plugin marketplace for Claude and ChatGPT. Alliance leaders add this repo in Claude and get changes from `main` automatically, so `main` is live for everyone.

- Skill: `plugins/canyon-clash/skills/canyon-clash-weekly`
- Instructions: `SKILL.md`. Player names: `references/names.md`. Mail, image text and design: `scripts/make.py`. Painted header scenes: `assets/scenes/`, placed by `HEADER_ART` in `make.py`, which looks them up by header title.
- Leader guide page: https://rfc-hero-creator.vercel.app/canyon-clash. The opening menu in `SKILL.md` and the README link to it. If the page moves, update both.
- Claude reads `.claude-plugin/marketplace.json` and `plugins/canyon-clash/.claude-plugin/plugin.json`. ChatGPT and Codex use `.agents/plugins/marketplace.json` and `plugins/canyon-clash/plugin.json`, with `.codex-plugin/plugin.json` for compatibility. Both use the same skill folder, so never make a second copy of the skill.

## Every change

1. Make the change. Slot roles are written in `SKILL.md` and in `mail()`, `assignments()`, `how_we_win()`, `squad_setup()` and `player_guide()` in `make.py`. Change all that apply.
2. If roles or guide designs changed, run `python3 scripts/make.py --setup OUT` from the skill folder and replace the two images in `assets/`.
3. Make a test plan from a `teams.json` with all 20 slots, then check the mail and open every image.
4. Run `python3 tools/release.py X.Y.Z` with a higher version and commit all three manifests together. Edit shared metadata in `plugins/canyon-clash/plugin.json` first. Without this, leaders may not get the update.
5. Run `claude plugin validate .` and `claude plugin validate plugins/canyon-clash`.
6. Show the owner what changed before pushing to `main`.

Never rename the repo, the marketplace, the plugin or the skill. Leaders' installs depend on those names. This repo is public, so keep private information out of it.
