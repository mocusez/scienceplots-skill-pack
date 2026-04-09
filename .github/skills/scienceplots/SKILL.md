---
name: scienceplots
description: 'Create publication-ready matplotlib figures with SciencePlots. Use for IEEE/Nature style requests, style composition, LaTeX or no-latex switching, PDF/EPS export, and troubleshooting latex/font/DPI issues in uv or pip-based Python projects.'
argument-hint: 'Goal, venue (IEEE/Nature), output format (pdf/eps/png), latex mode (latex/no-latex)'
user-invocable: true
---

# SciencePlots Skill

Use this skill when users ask for publication-grade plotting with SciencePlots, especially:
- IEEE/Nature style figures
- LaTeX rendering errors and no-latex fallback
- PDF/EPS vector output requirements
- Figure sizing, DPI, and black-and-white readability constraints

## Scope

In scope:
- Install and validate `scienceplots`
- Apply style stacks: `science` + journal/content/color styles
- Configure LaTeX vs `no-latex`
- Export stable outputs (`.pdf`, `.eps`, optional `.png`)
- Troubleshoot common failures from Latex/path/fonts/DPI

Out of scope:
- Data cleaning/modeling workflows
- General matplotlib tutorial from scratch
- Non-SciencePlots styling systems

## Core Rules

1. Always import `scienceplots` before `plt.style.use(...)` so styles are registered.
2. Prefer deterministic style stacks, e.g. `['science', 'ieee', 'no-latex']`.
3. For IEEE, ensure black-and-white readability: combine color with linestyle/marker differences.
4. Default to no-latex when environment reliability is unknown; switch to latex only when verified.
5. For publication delivery, export vector formats first: PDF and EPS.

## Workflow

1. Clarify target:
- Venue: IEEE / Nature / generic
- Rendering mode: latex or no-latex
- Output formats: pdf/eps/png

2. Configure styles:
- Baseline: `science`
- Journal: `ieee` or `nature`
- Rendering: add `no-latex` if TeX is unavailable or unstable
- Optional palettes: `bright`, `vibrant`, `muted`, `high-contrast`

3. Implement figure recipe:
- Use explicit figure size and labels
- Use line styles/markers for accessibility
- Save with `bbox_inches='tight'`

4. Verify by execution:
- Run with project command path (prefer `uv run` in uv projects)
- Confirm output files exist and are non-empty

5. If errors occur:
- Follow [troubleshooting guide](./references/troubleshooting.md)
- If latex path/package issues persist, switch to no-latex path and re-run

## UV-First Execution Standard

Use this default command sequence for uv-based Python projects:

1. Add dependency:
```bash
uv add SciencePlots
```
2. Run plotting script:
```bash
uv run main.py
```
3. Validate generated vector outputs:
```bash
ls -l ieee_style_plot.pdf ieee_style_plot.eps
```
4. Validate bundled recipe syntax in this skill repo:
```bash
uv run python -m py_compile skills/scienceplots/assets/ieee_recipe.py
```

If the repository is not using uv, equivalent pip flow is acceptable.

## Recommended Snippets

- IEEE production recipe: [ieee recipe](./assets/ieee_recipe.py)
- Troubleshooting matrix: [troubleshooting](./references/troubleshooting.md)
- Verification checklist: [verification](./references/verification.md)

## Trigger Phrases

Use this skill when user messages include phrases like:
- "SciencePlots"
- "IEEE style plot"
- "Nature style figure"
- "no-latex"
- "latex error"
- "export pdf/eps"
- "publication-ready figure"
- "matplotlib style for paper"

## Practical Defaults

- Preferred stack for reliability: `['science', 'ieee', 'no-latex']`
- Preferred outputs: `.pdf` and `.eps`
- IEEE interactive viewing workaround when figure looks huge:
`plt.rcParams.update({'figure.dpi': 100})`

## Command Patterns

- Install: `uv add SciencePlots`
- Run: `uv run main.py`
- Verify files: `ls -l figure.pdf figure.eps`

## Notes from This Repository's Usage

- TeX package mismatches can block latex mode even when `latex` command exists.
- `no-latex` is a robust fallback for reproducible local generation.
- EPS backend may warn that transparency is not supported; avoid alpha-dependent visual encoding for final EPS output.
