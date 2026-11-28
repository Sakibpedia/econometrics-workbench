# Econometrics Workbench — detailed use cases

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com> — MIT License.

This guide assumes the standalone executable at `dist/econometrics-workbench.exe`, but every
command also works from an installed Python package by replacing the executable
with `econometrics-workbench`.

## 1. First run and capability discovery
```powershell
.\dist\econometrics-workbench.exe --version
.\dist\econometrics-workbench.exe list
.\dist\econometrics-workbench.exe explain regression_desk
.\dist\econometrics-workbench.exe self-test
```
`self-test` runs every bundled engine against its own example and prints PASS or
FAIL per module. It is the fastest way to confirm an installation is healthy.

## 2. Analyse one dataset
```powershell
.\dist\econometrics-workbench.exe run regression_desk examples/regression_desk.json --json
```
The `--json` output contains `module`, `title`, `result` and `insight`. Save it
with `> result.json` for a reproducible audit trail.

## 3. Human-readable briefing
```powershell
.\dist\econometrics-workbench.exe run regression_desk examples/regression_desk.json
```
This prints the table of results followed by the plain-language `AI analyst`
interpretation, which can be pasted directly into a memo.

## 4. Publish an HTML report
```powershell
.\dist\econometrics-workbench.exe run regression_desk examples/regression_desk.json --report briefing.html
```
The report is a single self-contained HTML file with inline CSS, an SVG chart
of every numeric field, the result table and the insight. It opens in any browser.

## 5. Validate data before analysis
```powershell
.\dist\econometrics-workbench.exe validate regression_desk my-data.json
```
Validation reports exactly which required keys are missing and exits 2, so bad
input is caught before a result is produced.

## 6. CSV input from a spreadsheet
```powershell
.\dist\econometrics-workbench.exe run regression_desk export.csv --json
```
CSV columns are read as named lists of values. Export a tidy sheet with one
column per required key from the module's `explain` output.

## 7. Weekly batch reporting
Place files named `case.<module>.json` in a folder, then:
```powershell
.\dist\econometrics-workbench.exe batch reports\incoming --outdir reports\out
```
Every input produces a `<name>-result.json` and a `<name>-report.html`. Schedule
this with Windows Task Scheduler for unattended reporting.

## 8. Desktop GUI workflow
Double-click `dist/econometrics-workbench.exe`. Choose a module, load a JSON or CSV file with
**Load file**, press **Run analysis**, inspect the result, and press **Save HTML**
to export. **Run all** attempts every module on the same dataset and reports
which ones were compatible; **Batch folder** runs a directory; **Self-test**
diagnoses the installation.

## 9. Research cross-check
Run two or more modules on the same dataset, then compare their insights. The
deterministic engines share one input contract, so a conclusion that survives
several analytical lenses is more credible than one from a single statistic.

## 10. Teaching and audit
Open `src/econometrics_workbench/engines.py`, find the engine for a module, and change an input
value in an example. Rerun the command and compare the report. Every figure is
traceable to a short formula with no hidden state or network dependency.

## Module reference
- `regression_desk`
- `causal_impact`
- `panel_data_analyzer`
- `cointegration_lab`
- `time_series_forecaster`
- `src/econometrics_workbench/engines.py`
- `src/econometrics_workbench/analysis.py`
- `src/econometrics_workbench/cli.py`
- `src/econometrics_workbench/gui.py`
- `examples/*.json`
- `docs/hero.png`
- `dist/econometrics-workbench.exe`

## Troubleshooting
- `error: <module> requires ...` — add the missing keys shown by `explain`.
- `error: unknown module ...` — copy a name from `list`.
- `self-test` FAIL — reinstall or rebuild the executable; no data is altered by a self-test.
- GUI does not open — run `econometrics-workbench --version` in a terminal to confirm the binary starts.
