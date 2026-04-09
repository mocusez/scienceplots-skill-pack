# scienceplots-skill

Standalone and cross-agent Skill repository for SciencePlots.

## Contents

- Canonical source: `skills/scienceplots/`
- Codex-compatible path: `.github/skills/scienceplots/`
- Agent/Codex-compatible path: `.agents/skills/scienceplots/`
- Claude-compatible path: `.claude/skills/scienceplots/`
- Install metadata for future tooling: `skillset.json`

## Usage

This repository is designed for reusable skill distribution and iteration across different agent ecosystems.

## Compatibility Goals

- Codex and VS Code ecosystems can load skills from `.github/skills/<name>/`.
- Claude ecosystems can load skills from `.claude/skills/<name>/`.
- Agent toolchains that prefer `.agents/skills/<name>/` are supported.

The canonical source lives in `skills/scienceplots/`. Compatibility copies are synchronized from canonical.

## Keep All Skill Paths In Sync

```bash
npm run sync:skills
```

This updates:

- `.github/skills/scienceplots/`
- `.agents/skills/scienceplots/`
- `.claude/skills/scienceplots/`

## UV Quick Start

For uv-based projects, use the following flow end-to-end:

```bash
uv add SciencePlots
uv run main.py
ls -l ieee_style_plot.pdf ieee_style_plot.eps
```

To validate the bundled canonical recipe in this repository:

```bash
uv run python -m py_compile skills/scienceplots/assets/ieee_recipe.py
```

## npx Installation Readiness

The repository includes `package.json` and `skillset.json` so future `npx`-based installers can consume a canonical path and install to target ecosystems.

Current convention in this repo:

- Canonical skill path: `skills/scienceplots`
- Install target candidates: `.github/skills/scienceplots`, `.agents/skills/scienceplots`, `.claude/skills/scienceplots`

## Local Validation

```bash
npm run check:skill
```

## Suggested Next Steps

1. Edit `skills/scienceplots/` first (canonical).
2. Run `npm run sync:skills`.
3. Commit and push to GitHub.

```bash
git remote add origin <your-github-repo-url>
git add .
git commit -m "feat: add cross-agent scienceplots skill pack"
git push -u origin main
```
