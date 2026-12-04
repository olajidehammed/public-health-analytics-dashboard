# Public Health Analytics Dashboard

Interactive analytics for a fictional community blood pressure screening programme. Built to demonstrate data engineering, descriptive epidemiology, Python, interactive visualization and reproducible software practices.

**Synthetic data only.** This is not a clinical decision tool, diagnostic algorithm, survey estimate or real population study.

## Demonstration

Open `docs/index.html` in a browser (no installation or network connection required). Filter by region, recorded sex, age group and month; inspect the screening volume, flagged share, subgroup denominators and download a filtered CSV. To host the demo, enable GitHub Pages from `main` → `/docs` in repository Settings. The separate Streamlit app offers multiple selections and continuous age-range filtering.

## Quick start

Python 3.11+ recommended. From the repository root:

```sh
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

## Reproduce and test

The analytics engine and data generator require only the Python standard library.

```sh
python generate_data.py
python build_demo.py
python -m unittest discover -s tests -v
```

The fixed-seed generator creates 1,200 fictional screening encounters. GitHub Actions is configured to run eight tests and check the generated files on Python 3.11, 3.12 and 3.13. Remote CI status is not established until the workflow runs. The Streamlit UI requires the listed dependencies.

## Example output (all records)

| Indicator | Result |
|---|---:|
| Screening records | 1,200 |
| Complete blood pressure pairs | 1,076 |
| Incomplete pairs | 124 |
| Flagged complete pairs | 259 |
| Flagged percentage | 24.07% |

A record is flagged when both measurements are available and systolic BP ≥140 or diastolic BP ≥90 mmHg. This rule is illustrative, not a diagnosis. The denominator is complete BP pairs, not all screening records. Missing measurements are not treated as normal. An empty denominator returns no estimate. The fictional generator includes an illustrative age pattern and missingness; it is not calibrated to actual epidemiological data. No survey weights, inference, causal claims, or adjusted associations are implemented.

## Data dictionary

| Field | Definition |
|---|---|
| `record_id` | Unique synthetic encounter identifier |
| `month` | Fictional screening month in 2025 |
| `region` | One of four fictional regions |
| `sex` | Simulated recorded sex (two categories for this demo only) |
| `age` | Simulated age in years, 18–85 |
| `sbp`, `dbp` | Simulated systolic/diastolic BP in mmHg; blank if missing |

## Architecture

```text
Fixed-seed generator → CSV → Python analytics → Streamlit app
                          ↘ browser demo build → static HTML
```

`analytics.py` contains the reusable aggregation and filtering logic; `generate_data.py` creates the dataset; `build_demo.py` embeds it in `docs/index.html`; `tests/` verifies thresholds, missingness, filters and subgroup reconciliation. The browser interface implements matching descriptive calculations in JavaScript. It intentionally never uploads data to a server.

## Scope and responsible use

Portfolio prototype. Do not use it to guide medical treatment or infer actual disease burden. Only synthetic records are included. A real deployment would need data governance, validated measurement procedures, security, auditability and independent domain review. AI coding assistance was used; the repository owner should review the implementation and be able to explain it. License: MIT, if included at repository creation.
