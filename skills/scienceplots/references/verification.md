# SciencePlots Verification Checklist

## Environment

- [ ] `scienceplots` is installed in the active environment.
- [ ] Script imports `scienceplots` before style usage.
- [ ] Rendering mode chosen explicitly (`latex` or `no-latex`).

## Style and Layout

- [ ] Style stack is explicit (example: `['science', 'ieee', 'no-latex']`).
- [ ] Figure size set intentionally (IEEE single column commonly around `3.5 x 2.5` inches).
- [ ] Axes labels, title, and legend are present where appropriate.
- [ ] Black-and-white readability is preserved with linestyle/marker differences.

## Export

- [ ] Saves include PDF and EPS when publication requires vector output.
- [ ] `bbox_inches='tight'` is used.
- [ ] Generated files exist and are non-empty.

## Command Validation

- [ ] Dependency install succeeds: `uv add SciencePlots`.
- [ ] Run command succeeds: `uv run main.py`.
- [ ] File check succeeds: `ls -l ieee_style_plot.pdf ieee_style_plot.eps`.
- [ ] Canonical recipe compiles: `uv run python -m py_compile skills/scienceplots/assets/ieee_recipe.py`.

## Failure Handling

- [ ] If latex fails, workflow falls back to `no-latex` and still exports outputs.
- [ ] EPS transparency warnings are either removed (no alpha) or accepted deliberately.
