# Econometrics Workbench

**A complete offline economics application: desktop GUI, command line, batch reports.**

Regression, causal inference, panels, cointegration and forecasting in one desktop application.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com> — MIT License.

## Why this is a full application

- **6 to 9 analytical engines in one program**, not separate scripts.
- **Desktop GUI**: choose a module, paste or load JSON, run, and save a styled HTML report.
- **Command line**: `list`, `run`, `batch`, `report` and `gui` subcommands.
- **Batch processing**: point it at a folder of JSON files and get per-file JSON plus HTML reports.
- **Self-contained reports**: inline CSS and SVG charts, no web server or external assets.
- **Offline and auditable**: every calculation lives in `src/econometrics_workbench/engines.py`.

## Modules

- `regression_desk` — Run an interpretable OLS regression with diagnostics and plain-language findings.
- `causal_impact` — Difference-in-differences and event-study estimates with placebo checks.
- `panel_data_analyzer` — Compare pooled, within and between estimates for panel data.
- `cointegration_lab` — Test whether a long-run equilibrium relationship anchors two series.
- `time_series_forecaster` — Exponential smoothing and seasonal naive forecasts with held-out error.

## Install and run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
econometrics-workbench gui
econometrics-workbench list
econometrics-workbench run regression_desk examples/regression_desk.json --report report.html
```

Windows standalone executable:

```powershell
.\dist\econometrics-workbench.exe
.\dist\econometrics-workbench.exe list
.\dist\econometrics-workbench.exe run regression_desk examples/regression_desk.json --json
```

Double-clicking the `.exe` opens the desktop application.

## Use case 1 — Analyst briefing
Open the GUI, load `examples/regression_desk.json`, pick the module, press **Run analysis**,
then **Save HTML report**. The report contains the numbers, an SVG chart and a
plain-language `AI analyst` interpretation suitable for a memo.

## Use case 2 — Scheduled batch reporting
Place files named `case.regression_desk.json` in a folder and run
`econometrics-workbench batch folder --outdir folder/reports`. Each input produces a result JSON
and an HTML report, so a weekly economic monitor can be automated with Task Scheduler.

## Use case 3 — Teaching and audit
Each engine is a short deterministic function with no hidden state. Change one input
value, rerun, and compare the report. Students and reviewers can trace every figure
back to the source formula, while the narrative line explains the economic meaning.

## Use case 4 — Research pipeline
Use `--json` on the CLI to emit structured results into a notebook or spreadsheet
builder. Combine several modules on the same dataset to cross-check an inference,
a forecast and a risk measure before writing conclusions.

## Files

- `src/econometrics_workbench/engines.py` — all analytical engines and insight generators
- `src/econometrics_workbench/analysis.py` — orchestration, batch processing, HTML/SVG reporting
- `src/econometrics_workbench/cli.py` — command line interface
- `src/econometrics_workbench/gui.py` — Tkinter desktop application
- `examples/*.json` — one runnable sample per module
- `docs/hero.png`, `docs/demo.mp4` — locally generated media
- `dist/econometrics-workbench.exe` — standalone Windows executable

## Licence

MIT. Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>.
