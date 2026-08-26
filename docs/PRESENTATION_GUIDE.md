# Presentation Guide

## 30-second explanation
"I studied how a cross-border FX transaction can move through validation, compliance, middleware, SWIFT communication, settlement and reconciliation. Because I did not have proprietary production data, I built a synthetic dataset of 12,000 transactions and used Python to test how these processing conditions affect STP, latency, exceptions, pricing assumptions and reconciliation."

## Explain the five figures
1. **Transaction outcomes**: most transactions are STP; the remainder require manual review or remain unresolved after a modelled network failure.
2. **STP by currency pair**: compares the fraction completed automatically for each pair. The small differences come from the random simulation and pair-specific assumptions.
3. **Latency**: mean = typical processing time; P95 = a high-end/tail value. P95 is higher because a smaller set of transactions experiences retries or manual review.
4. **Exceptions**: shows why transactions leave the automatic path: validation, compliance, unresolved network failure or threshold review.
5. **Reconciliation**: shows the percentage of simulated settlement records that match the corresponding internal record.

## Questions you should be ready for
- What is an FX currency pair?
- What is base and quote currency?
- What is an interbank rate?
- What are spread and markup?
- What is STP?
- Why can a transaction require manual review?
- What is a SWIFT interface?
- What is middleware?
- What is an intermediary bank?
- What is settlement?
- What is reconciliation?
- Why did you use synthetic data?
- What does a fixed random seed do?
- Why is P95 useful?
- What does the model NOT prove?

## Honest limitation statement
"This is a student-level computational model based on my internship learning. The transaction data and numerical assumptions are synthetic. I am not claiming that the results represent Notiva's production system or any bank's actual KPI."
