# SciencePlots Troubleshooting

## 1) RuntimeError from latex

Symptoms:
- `RuntimeError: latex was not able to process ...`
- Missing package messages like `type1cm.sty not found`

Actions:
1. Confirm latex is available: `which latex`
2. If missing/incomplete and fast delivery is needed, switch style to no-latex:
`plt.style.use(['science', 'ieee', 'no-latex'])`
3. Re-run with `uv run ...` and confirm outputs.

Notes:
- In mixed TeX installations, `tlmgr` can fail due to cross-release repository mismatch.
- If you cannot stabilize TeX quickly, keep no-latex as production path.

## 2) IEEE style appears huge in plt.show()

Cause:
- IEEE style targets print settings (including high DPI defaults).

Fix:
```python
plt.rcParams.update({'figure.dpi': 100})
```

## 3) EPS warning about transparency

Symptom:
- `The PostScript backend does not support transparency ... rendered opaque.`

Fix:
- Avoid alpha-based visual distinctions for EPS deliverables.
- Prefer solid lines, markers, and hatch patterns.

## 4) Font mismatch or unreadable output

Fixes:
1. Set explicit font family/size via rcParams.
2. Keep labels short and clear for column-width figures.
3. Export PDF and EPS and compare in target viewer.

## 5) Style not found

Symptoms:
- Matplotlib cannot find `science`/`ieee` styles.

Fix:
1. Ensure package installed in active environment.
2. Ensure script imports `scienceplots` before `plt.style.use(...)`.
