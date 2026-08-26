# Notiva FX Transactions — Final MITACS-Level Student Project

## Purpose
This project converts the FX and cross-border transaction concepts learned during the Notiva Solutions internship into a **transparent synthetic-data research project**.

It is intentionally designed for a third-year B.Tech student:
- no proprietary Notiva data is used;
- no Monte Carlo experiment is used;
- no future-year projection (such as 2050) is used;
- no hidden or auto-generated `payche` folder is used;
- the word **currency pair** is used instead of the confusing term "corridor";
- only two Python scripts are required.

## Research question
How do pricing assumptions, transaction routing, validation/compliance exceptions, processing latency and reconciliation affect the operational quality of a simplified cross-border FX transaction workflow?

## Dataset
- 12,000 synthetic transactions
- 4 foreign-currency pairs
- 3,000 transactions per pair
- fixed random seed: 2026
- illustrative FX rates only; they are **not market observations**

## Currency pairs
EUR/USD, GBP/USD, USD/JPY, EUR/GBP

## Run order
Open the project folder in VS Code.

1. Install dependencies:
   `python -m pip install -r requirements.txt`
2. Generate the synthetic transaction data:
   `python src/simulate_fx_transactions.py`
3. Generate all results and figures:
   `python src/analyze_fx_transactions.py`

The second script creates all five figures in `figures/` and all four summary CSVs in `results/`.

## Important interpretation
The numerical results describe this simulation model only. They are **not** Notiva performance figures, bank KPIs, or real market measurements.

## Main files
- `data/scenario_inputs.csv` — assumptions used by the simulation.
- `data/transaction_results.csv` — one row per synthetic FX transaction.
- `results/overall_summary.csv` — overall metrics.
- `results/by_currency_pair.csv` — comparison of the four currency pairs.
- `results/exception_summary.csv` — understandable exception counts.
- `results/reconciliation_summary.csv` — reconciliation results.
- `figures/01_transaction_outcomes.png` — overall outcome split.
- `figures/02_stp_by_currency_pair.png` — STP comparison.
- `figures/03_latency_by_currency_pair.png` — mean vs P95 latency.
- `figures/04_exception_composition.png` — why transactions leave STP.
- `figures/05_reconciliation_by_currency_pair.png` — reconciliation comparison.
- `paper/Notiva_FX_Transactions_Research_Paper.docx` — research paper.
- `paper/Notiva_FX_Transactions_Research_Paper.pdf` — PDF version.
- `docs/PRESENTATION_GUIDE.md` — what to say when presenting.
- `docs/DATA_DICTIONARY.md` — plain-English explanation of every CSV field.

## Scientific honesty
This is a **synthetic computational study** based on internship learning. It should be presented as a model and not as a reconstruction of Notiva's internal systems.
