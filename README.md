# scienceplots-skill-pack

SciencePlots skill source for the open agent skills ecosystem.

This repository is intended to be installed with the official `npx skills` CLI (same flow as `vercel-labs/skills`).

## Install a Skill

```bash
npx skills add mocusez/scienceplots-skill-pack
```

### Source Formats

```bash
# GitHub shorthand
npx skills add mocusez/scienceplots-skill-pack

# Full GitHub URL
npx skills add https://github.com/mocusez/scienceplots-skill-pack

# Local path
npx skills add ./scienceplots-skill-repo
```

### Examples

```bash
# List available skills in this repo
npx skills add mocusez/scienceplots-skill-pack --list

# Install only the scienceplots skill
npx skills add mocusez/scienceplots-skill-pack --skill scienceplots

# Install to specific agents
npx skills add mocusez/scienceplots-skill-pack --skill scienceplots -a codex -a claude-code

# Non-interactive installation
npx skills add mocusez/scienceplots-skill-pack --skill scienceplots -a codex -y
```

## Available Skill

- `scienceplots`: Publication-ready matplotlib figures with SciencePlots, including IEEE/Nature style composition, LaTeX/no-latex handling, and PDF/EPS export workflows.

## Repository Layout

- Canonical source: `skills/scienceplots/`
- Compatibility mirrors:
- `.github/skills/scienceplots/`
- `.agents/skills/scienceplots/`
- `.claude/skills/scienceplots/`

Canonical is the source of truth. Mirrors are synchronized for cross-agent compatibility.

## Maintainer Workflow

```bash
# Sync canonical -> mirrors
npm run sync:skills

# Validate recipe syntax (uv)
npm run check:skill
```

## UV Validation Notes

Inside a uv project using this skill's plotting recipe:

```bash
uv add SciencePlots
uv run main.py
ls -l ieee_style_plot.pdf ieee_style_plot.eps
```

## License

MIT
