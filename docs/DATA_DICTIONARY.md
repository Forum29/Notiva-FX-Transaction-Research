# Data Dictionary — Plain English

## `data/scenario_inputs.csv`
One row = one currency pair and the assumptions used to simulate it.

- `currency_pair`: pair of currencies being exchanged, e.g. EUR/USD.
- `base_currency`: first currency in the pair.
- `quote_currency`: second currency in the pair.
- `illustrative_interbank_rate`: example wholesale rate used only for the model.
- `spread_bps`: illustrative spread assumption in basis points.
- `markup_bps`: illustrative customer markup assumption in basis points.
- `expected_settlement_days`: simplified settlement assumption.
- `validation_failure_probability`: chance of an input/validation problem.
- `network_failure_probability`: chance of a network failure before completion.
- `retry_success_probability`: chance that an individual retry succeeds.

## `data/transaction_results.csv`
One row = one simulated FX transaction.

### Transaction information
- `transaction_id`: unique synthetic ID.
- `currency_pair`: FX pair.
- `base_currency`, `quote_currency`: currencies in the pair.
- `direction`: whether the customer is buying or selling the base currency.
- `notional_base`: transaction size in base currency.

### Pricing information
- `illustrative_interbank_rate`: model rate.
- `spread_bps`: model spread.
- `markup_bps`: model markup.
- `estimated_pricing_margin_quote`: illustrative margin/cost in quote currency. It is not a bank-reported fee.

### Processing information
- `intermediary_banks`: number of additional banks assumed in the route.
- `validation_failed`: 1 if validation failed.
- `compliance_hold`: 1 if the transaction was held for compliance review.
- `network_failure`: 1 if a network failure occurred.
- `retry_count`: number of retries.
- `recovered_after_retry`: 1 if a failed network attempt recovered through retry.
- `unresolved_network`: 1 if network failure remained unresolved.
- `threshold_review`: 1 if a large transaction triggered modelled manual review.
- `manual_review`: 1 if human intervention was required.
- `stp`: 1 if the transaction completed without manual review.
- `exception_category`: simple explanation of why STP was left.

### Latency
The project models latency as separate stages so the result is easier to understand:
- `capture_validation_seconds`
- `compliance_screening_seconds`
- `middleware_routing_seconds`
- `swift_network_seconds`
- `settlement_seconds`
- `reconciliation_seconds`
- `manual_review_seconds`
- `total_latency_seconds`

### Settlement/reconciliation
- `expected_settlement_days`: simplified T+1/T+2 assumption.
- `reconciliation_match`: 1 when the simulated records match.

## `results/`
These files are summaries, so they are much easier to read than the transaction-level CSV.

- `overall_summary.csv`: one-row project summary.
- `by_currency_pair.csv`: one row per currency pair.
- `exception_summary.csv`: one row per exception type.
- `reconciliation_summary.csv`: one row per currency pair.
