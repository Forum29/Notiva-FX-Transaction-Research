from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"


def main():

    RESULTS.mkdir(exist_ok=True)
    FIGURES.mkdir(exist_ok=True)

    # ------------------------------------------------------------------
    # Load transaction dataset
    # ------------------------------------------------------------------

    df = pd.read_csv(ROOT / "data" / "transaction_results.csv")

    # A manual-review case is considered resolved when it required
    # manual review but was not an unresolved network case.
    df["manual_review_resolved"] = (
        (df["manual_review"] == 1)
        & (df["unresolved_network"] == 0)
    ).astype(int)

    # ------------------------------------------------------------------
    # Overall summary
    # ------------------------------------------------------------------

    total_transactions = len(df)
    currency_pairs = df["currency_pair"].nunique()

    stp_rate = 100 * df["stp"].mean()

    manual_review_resolved = (
        100 * df["manual_review_resolved"].mean()
    )

    unresolved_network = (
        100 * df["unresolved_network"].mean()
    )

    mean_latency = df["total_latency_seconds"].mean()

    p95_latency = (
        df["total_latency_seconds"].quantile(0.95)
    )

    mean_pricing_margin = (
        df["estimated_pricing_margin_quote"].mean()
    )

    reconciliation_rate = (
        100 * df["reconciliation_match"].mean()
    )

    network_failure_rate = (
        100 * df["network_failure"].mean()
    )

    mean_intermediary_banks = (
        df["intermediary_banks"].mean()
    )

    # ------------------------------------------------------------------
    # Save overall summary CSV
    # ------------------------------------------------------------------

    overall = pd.DataFrame([{
        "transactions": total_transactions,
        "currency_pairs": currency_pairs,
        "stp_rate_percent": stp_rate,
        "manual_review_resolved_percent": manual_review_resolved,
        "unresolved_network_percent": unresolved_network,
        "mean_latency_seconds": mean_latency,
        "p95_latency_seconds": p95_latency,
        "mean_pricing_margin_quote": mean_pricing_margin,
        "reconciliation_match_percent": reconciliation_rate,
        "network_failure_percent": network_failure_rate,
        "mean_intermediary_banks": mean_intermediary_banks,
    }])

    overall.to_csv(
        RESULTS / "overall_summary.csv",
        index=False
    )

    # ------------------------------------------------------------------
    # Currency-pair summary
    # ------------------------------------------------------------------

    by_pair = (
        df.groupby("currency_pair")
        .agg(
            transactions=("transaction_id", "count"),
            mean_notional_base=("notional_base", "mean"),
            mean_pricing_margin_quote=(
                "estimated_pricing_margin_quote",
                "mean",
            ),
            stp_rate_percent=("stp", "mean"),
            manual_review_resolved_percent=(
                "manual_review_resolved",
                "mean",
            ),
            unresolved_network_percent=(
                "unresolved_network",
                "mean",
            ),
            mean_latency_seconds=(
                "total_latency_seconds",
                "mean",
            ),
            p95_latency_seconds=(
                "total_latency_seconds",
                lambda x: x.quantile(0.95),
            ),
            reconciliation_match_percent=(
                "reconciliation_match",
                "mean",
            ),
        )
        .reset_index()
    )

    for column in [
        "stp_rate_percent",
        "manual_review_resolved_percent",
        "unresolved_network_percent",
        "reconciliation_match_percent",
    ]:
        by_pair[column] *= 100

    by_pair.to_csv(
        RESULTS / "by_currency_pair.csv",
        index=False
    )

    # ------------------------------------------------------------------
    # Exception summary
    # ------------------------------------------------------------------

    exceptions = (
        df["exception_category"]
        .value_counts()
        .rename_axis("exception_category")
        .reset_index(name="transactions")
    )

    exceptions["percent"] = (
        100 * exceptions["transactions"] / len(df)
    )

    exceptions.to_csv(
        RESULTS / "exception_summary.csv",
        index=False
    )

    # ------------------------------------------------------------------
    # Reconciliation summary
    # ------------------------------------------------------------------

    reconciliation = (
        df.groupby("currency_pair")
        .agg(
            transactions=("transaction_id", "count"),
            matches=("reconciliation_match", "sum"),
            match_rate_percent=(
                "reconciliation_match",
                "mean",
            ),
        )
        .reset_index()
    )

    reconciliation["match_rate_percent"] *= 100

    reconciliation.to_csv(
        RESULTS / "reconciliation_summary.csv",
        index=False
    )

    # ==================================================================
    # FIGURE 1 — TRANSACTION OUTCOMES
    # ==================================================================

    outcomes = pd.Series({
        "STP": df["stp"].sum(),
        "Manual review\n(resolved)": (
            df["manual_review_resolved"].sum()
        ),
        "Unresolved\nnetwork": (
            df["unresolved_network"].sum()
        ),
    })

    fig, ax = plt.subplots(figsize=(8.5, 5))

    values = 100 * outcomes.values / len(df)

    bars = ax.bar(
        outcomes.index,
        values
    )

    ax.set_ylabel("Transactions (%)")
    ax.set_title(
        "Overall simulated transaction outcomes"
    )
    ax.set_ylim(0, 100)
    ax.grid(
        axis="y",
        alpha=0.25
    )

    for bar, value in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 1,
            f"{value:.1f}%",
            ha="center"
        )

    fig.tight_layout()

    fig.savefig(
        FIGURES / "01_transaction_outcomes.png",
        dpi=220
    )

    plt.close(fig)

    # ==================================================================
    # FIGURE 2 — STP BY CURRENCY PAIR
    # ==================================================================

    fig, ax = plt.subplots(figsize=(8.5, 5))

    bars = ax.bar(
        by_pair["currency_pair"],
        by_pair["stp_rate_percent"]
    )

    ax.set_ylabel("STP rate (%)")
    ax.set_xlabel("Currency pair")
    ax.set_title(
        "Straight-through processing rate by currency pair"
    )
    ax.set_ylim(0, 100)
    ax.grid(
        axis="y",
        alpha=0.25
    )

    for bar, value in zip(
        bars,
        by_pair["stp_rate_percent"]
    ):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 0.5,
            f"{value:.1f}%",
            ha="center",
            fontsize=9
        )

    fig.tight_layout()

    fig.savefig(
        FIGURES / "02_stp_by_currency_pair.png",
        dpi=220
    )

    plt.close(fig)

    # ==================================================================
    # FIGURE 3 — MEAN VS P95 LATENCY
    # ==================================================================

    x = range(len(by_pair))
    width = 0.34

    fig, ax = plt.subplots(figsize=(8.5, 5))

    ax.bar(
        [i - width / 2 for i in x],
        by_pair["mean_latency_seconds"],
        width,
        label="Mean latency"
    )

    ax.bar(
        [i + width / 2 for i in x],
        by_pair["p95_latency_seconds"],
        width,
        label="P95 latency"
    )

    ax.set_xticks(
        list(x),
        by_pair["currency_pair"]
    )

    ax.set_ylabel("Latency (seconds)")
    ax.set_xlabel("Currency pair")
    ax.set_title(
        "Typical and tail processing latency"
    )

    ax.legend()

    ax.grid(
        axis="y",
        alpha=0.25
    )

    fig.tight_layout()

    fig.savefig(
        FIGURES / "03_latency_by_currency_pair.png",
        dpi=220
    )

    plt.close(fig)

    # ==================================================================
    # FIGURE 4 — EXCEPTION COMPOSITION
    # ==================================================================

    labels = {
        "validation": "Validation",
        "compliance_hold": "Compliance hold",
        "network_unresolved": "Unresolved network",
        "threshold_review": "Threshold review",
    }

    exception_plot = exceptions[
        exceptions["exception_category"] != "none"
    ].copy()

    fig, ax = plt.subplots(figsize=(8.5, 5))

    names = [
        labels.get(x, x)
        for x in exception_plot[
            "exception_category"
        ]
    ]

    bars = ax.bar(
        names,
        exception_plot["percent"]
    )

    ax.set_ylabel("All transactions (%)")
    ax.set_xlabel("Exception type")
    ax.set_title(
        "Simulated exception composition"
    )

    ax.grid(
        axis="y",
        alpha=0.25
    )

    for bar, value in zip(
        bars,
        exception_plot["percent"]
    ):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 0.05,
            f"{value:.2f}%",
            ha="center",
            fontsize=9
        )

    fig.tight_layout()

    fig.savefig(
        FIGURES / "04_exception_composition.png",
        dpi=220
    )

    plt.close(fig)

    # ==================================================================
    # FIGURE 5 — RECONCILIATION
    # ==================================================================

    fig, ax = plt.subplots(figsize=(8.5, 5))

    bars = ax.bar(
        reconciliation["currency_pair"],
        reconciliation["match_rate_percent"]
    )

    ax.set_ylabel(
        "Reconciliation match rate (%)"
    )

    ax.set_xlabel("Currency pair")

    ax.set_title(
        "Simulated reconciliation match rate"
    )

    ax.set_ylim(90, 100)

    ax.grid(
        axis="y",
        alpha=0.25
    )

    for bar, value in zip(
        bars,
        reconciliation["match_rate_percent"]
    ):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 0.1,
            f"{value:.2f}%",
            ha="center",
            fontsize=9
        )

    fig.tight_layout()

    fig.savefig(
        FIGURES / "05_reconciliation_by_currency_pair.png",
        dpi=220
    )

    plt.close(fig)

    # ==================================================================
    # CLEAN TERMINAL OUTPUT
    # ==================================================================

    print()
    print("=" * 72)
    print("NOTIVA FX TRANSACTION RESEARCH ANALYSIS")
    print("=" * 72)

    print()
    print("DATASET")
    print("-" * 72)

    print(
        f"{'Total transactions':<32}: "
        f"{total_transactions:,}"
    )

    print(
        f"{'Currency pairs':<32}: "
        f"{currency_pairs}"
    )

    print()
    print("TRANSACTION PROCESSING")
    print("-" * 72)

    print(
        f"{'STP rate':<32}: "
        f"{stp_rate:.3f}%"
    )

    print(
        f"{'Manual-review resolved':<32}: "
        f"{manual_review_resolved:.3f}%"
    )

    print(
        f"{'Unresolved network cases':<32}: "
        f"{unresolved_network:.3f}%"
    )

    print()
    print("LATENCY")
    print("-" * 72)

    print(
        f"{'Mean latency':<32}: "
        f"{mean_latency:.3f} s"
    )

    print(
        f"{'95th-percentile latency':<32}: "
        f"{p95_latency:.3f} s"
    )

    print()
    print("PRICING")
    print("-" * 72)

    print(
        f"{'Mean estimated pricing margin':<32}: "
        f"{mean_pricing_margin:.2f}"
    )

    print()
    print("SETTLEMENT & RECONCILIATION")
    print("-" * 72)

    print(
        f"{'Reconciliation match rate':<32}: "
        f"{reconciliation_rate:.3f}%"
    )

    print()
    print("NETWORK & ROUTING")
    print("-" * 72)

    print(
        f"{'Network failure rate':<32}: "
        f"{network_failure_rate:.3f}%"
    )

    print(
        f"{'Mean intermediary banks':<32}: "
        f"{mean_intermediary_banks:.3f}"
    )

    print()
    print("=" * 72)
    print("Analysis completed successfully.")
    print("=" * 72)
    print()


if __name__ == "__main__":
    main()