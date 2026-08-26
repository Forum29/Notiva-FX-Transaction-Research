from pathlib import Path
import numpy as np
import pandas as pd

SEED = 2026
TRANSACTIONS_PER_PAIR = 3000
ROOT = Path(__file__).resolve().parents[1]


def simulate_pair(row, rng, start_id):
    records = []

    for i in range(TRANSACTIONS_PER_PAIR):
        amount = float(rng.lognormal(mean=np.log(2500), sigma=0.75))
        direction = rng.choice(["buy_base", "sell_base"])
        intermediary_banks = int(rng.choice([0, 1, 2], p=[0.55, 0.35, 0.10]))

        validation_failed = rng.random() < row["validation_failure_probability"]
        compliance_hold = (
            not validation_failed and rng.random() < 0.018
        )
        network_failure = (
            not validation_failed
            and not compliance_hold
            and rng.random() < row["network_failure_probability"]
        )

        retry_count = 0
        if network_failure:
            while (
                retry_count < 2
                and rng.random() < row["retry_success_probability"]
            ):
                retry_count += 1

        recovered_after_retry = network_failure and retry_count > 0
        unresolved_network = network_failure and retry_count == 0

        threshold_review = (
            not validation_failed
            and not compliance_hold
            and not unresolved_network
            and amount > 15000
            and rng.random() < 0.20
        )

        manual_review = (
            validation_failed
            or compliance_hold
            or unresolved_network
            or threshold_review
        )

        if validation_failed:
            exception_category = "validation"
        elif compliance_hold:
            exception_category = "compliance_hold"
        elif unresolved_network:
            exception_category = "network_unresolved"
        elif threshold_review:
            exception_category = "threshold_review"
        else:
            exception_category = "none"

        stp = not manual_review

        total_bps = row["spread_bps"] + row["markup_bps"]
        estimated_pricing_margin_quote = (
            amount * row["illustrative_interbank_rate"] * total_bps / 10000
        )

        capture = rng.uniform(0.05, 0.18)
        compliance = rng.uniform(0.05, 0.20)
        if compliance_hold:
            compliance += 0.35

        middleware = rng.uniform(0.10, 0.30) + intermediary_banks * 0.20

        swift_network = rng.uniform(0.15, 0.45)
        if network_failure:
            swift_network += 0.25
        if retry_count:
            swift_network += retry_count * rng.uniform(0.25, 0.65)

        settlement = rng.uniform(0.20, 0.55)
        if row["expected_settlement_days"] == 2:
            settlement += 0.15

        reconciliation = rng.uniform(0.08, 0.25)
        if rng.random() < 0.025:
            reconciliation += 0.35

        manual_review_seconds = (
            rng.uniform(1.0, 2.5) if manual_review else 0.0
        )

        total_latency = (
            capture
            + compliance
            + middleware
            + swift_network
            + settlement
            + reconciliation
            + manual_review_seconds
        )

        reconciliation_match = int(rng.random() > 0.025)

        records.append({
            "transaction_id": f"FX{start_id + i:06d}",
            "currency_pair": row["currency_pair"],
            "base_currency": row["base_currency"],
            "quote_currency": row["quote_currency"],
            "direction": direction,
            "notional_base": round(amount, 2),
            "illustrative_interbank_rate": row["illustrative_interbank_rate"],
            "spread_bps": int(row["spread_bps"]),
            "markup_bps": int(row["markup_bps"]),
            "estimated_pricing_margin_quote": round(
                estimated_pricing_margin_quote, 2
            ),
            "intermediary_banks": intermediary_banks,
            "validation_failed": int(validation_failed),
            "compliance_hold": int(compliance_hold),
            "network_failure": int(network_failure),
            "retry_count": retry_count,
            "recovered_after_retry": int(recovered_after_retry),
            "unresolved_network": int(unresolved_network),
            "threshold_review": int(threshold_review),
            "manual_review": int(manual_review),
            "stp": int(stp),
            "exception_category": exception_category,
            "capture_validation_seconds": round(capture, 3),
            "compliance_screening_seconds": round(compliance, 3),
            "middleware_routing_seconds": round(middleware, 3),
            "swift_network_seconds": round(swift_network, 3),
            "settlement_seconds": round(settlement, 3),
            "reconciliation_seconds": round(reconciliation, 3),
            "manual_review_seconds": round(manual_review_seconds, 3),
            "total_latency_seconds": round(total_latency, 3),
            "expected_settlement_days": int(row["expected_settlement_days"]),
            "reconciliation_match": reconciliation_match,
        })

    return records


def main():
    scenarios = pd.read_csv(ROOT / "data" / "scenario_inputs.csv")
    rng = np.random.default_rng(SEED)

    records = []
    next_id = 1

    for _, row in scenarios.iterrows():
        pair_records = simulate_pair(row, rng, next_id)
        records.extend(pair_records)
        next_id += len(pair_records)

    df = pd.DataFrame(records)
    output = ROOT / "data" / "transaction_results.csv"
    df.to_csv(output, index=False)

    print("FX transaction simulation completed.")
    print(f"Transactions generated: {len(df):,}")
    print(f"Currency pairs: {df['currency_pair'].nunique()}")
    print(f"Transactions per pair: {TRANSACTIONS_PER_PAIR:,}")
    print(f"Random seed: {SEED}")
    print(f"Output: {output}")


if __name__ == "__main__":
    main()
