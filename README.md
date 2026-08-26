# Notiva FX Transactions — Synthetic Research Project

## Purpose
This project converts the FX and cross-border transaction concepts learned during the Notiva Solutions internship into a transparent synthetic-data research project.
It is intentionally designed at the level of a third-year B.Tech student:
- No proprietary Notiva data is used.
- No Monte Carlo experiment is used.
- No future-year projection is used.
- No hidden or auto-generated `payche` folder is used.
- The term **currency pair** is used throughout the project.
- Only two Python scripts are required to run the project.
## Research Question
How do pricing assumptions, transaction routing, validation and compliance exceptions, processing latency, and reconciliation affect the operational quality of a simplified cross-border FX transaction workflow?
## Dataset
- 12,000 synthetic transactions
- 4 foreign-currency pairs
- 3,000 transactions per currency pair
- Fixed random seed: 2026
- Illustrative FX rates only; they are **not market observations**
## Currency Pairs
- EUR/USD
- GBP/USD
- USD/JPY
- EUR/GBP
## Run Order
Open the project folder in VS Code.
### 1. Install dependencies
- python -m pip install -r requirements.txt
- Generate the synthetic transaction data: python src/simulate_fx_transactions.py
- Generate the analysis results and figures: python src/analyze_fx_transactions.py
The second script creates the five figures in figures/ and the four summary CSV files in results/.
## Important Interpretation
The numerical results describe the behavior of this simulation model only.
They are not:
- Notiva performance figures
- Bank KPIs
- Real transaction records
- Real market measurements
- Predictions of future FX performance
The project is intended to demonstrate how FX transaction workflows can be represented, simulated, analyzed, and interpreted using Python and synthetic data.
## Main Files
## Data
- data/scenario_inputs.csv — assumptions used by the simulation.
- data/transaction_results.csv — one row per synthetic FX transaction.
## Results
- results/overall_summary.csv — overall transaction-processing metrics.
- results/by_currency_pair.csv — comparison of the four currency pairs.
- results/exception_summary.csv — counts and percentages of transaction exceptions.
- results/reconciliation_summary.csv — reconciliation results by currency pair.
## Figures
- figures/01_transaction_outcomes.png — overall transaction outcome split.
- figures/02_stp_by_currency_pair.png — STP comparison across currency pairs.
- figures/03_latency_by_currency_pair.png — mean and P95 processing latency.
- figures/04_exception_composition.png — composition of transaction exceptions.
- figures/05_reconciliation_by_currency_pair.png — reconciliation comparison across currency pairs.
## Research Paper
- paper/Research Paper.docx — editable research paper.
- paper/Research Paper.pdf — PDF version of the research paper.
## Documentation
- docs/PRESENTATION_GUIDE.md — guide for explaining the project during a presentation.
- docs/DATA_DICTIONARY.md — plain-English explanation of the CSV fields.
- docs/SOURCE_BASIS.md — basis and sources used for the project.
## Scientific Honesty
This is a synthetic computational study based on concepts learned during the Notiva Solutions internship.
The project should be presented as a student research model and not as a reconstruction of Notiva's internal systems or proprietary transaction data.
## Project Scope
The project focuses on a simplified FX transaction workflow and examines several operational factors:
- Transaction validation
- Compliance screening
- Intermediary routing
- Network failures and retries
- Manual-review requirements
- Straight-through processing (STP)
- Transaction latency
- Pricing assumptions
- Settlement
- Reconciliation
The purpose is to understand how these factors can interact within a simplified transaction-processing model.
## Reproducibility
The simulation uses a fixed random seed so that the synthetic dataset can be regenerated consistently from the same scenario inputs and Python code.
Changing the random seed will generate a different synthetic dataset and may change the numerical results.
## Limitations
The project is a simplified simulation and therefore does not represent the full complexity of real-world FX infrastructure.
The model does not attempt to reproduce:
- Real-time market prices
- Actual bank transaction volumes
- Proprietary SWIFT infrastructure
- Real bank risk models
- Real compliance decision systems
- Actual settlement performance
- Actual customer behavior
The results should therefore be interpreted as model-generated observations, not empirical findings about the FX market or Notiva Solutions.
## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- CSV-based synthetic data
- Git
- GitHub
## Author
Student research project developed during an internship at Notiva Solutions.