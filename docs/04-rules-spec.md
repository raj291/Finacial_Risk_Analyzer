# Business Rules Spec (v1)

## Principle
The LLM provides analysis and explanation. Deterministic rules provide compliance-grade decisioning.
Final decision precedence order:
1) Hard BLOCK rules (always win)
2) Hard MANUAL_REVIEW rules (override approval)
3) LLM/RAG suggested risk_score and risk_level
4) Output contract formatting rules (e.g., limit reasons to 6)

## Rule format
Each rule has:
- id
- severity: BLOCK or MANUAL_REVIEW
- condition (based on transaction fields and/or derived signals)
- reason (human-readable string)
- override behavior (what fields must be set/raised)

## Initial rules list (starter set)
RULE_BLOCK_EXTREME_AMOUNT
- severity: BLOCK
- condition: amount >= BLOCK_AMOUNT_THRESHOLD
- effect: set recommended_action = BLOCK, risk_level = HIGH, risk_score >= 0.98
- reason: "Amount exceeds hard maximum threshold"

RULE_REVIEW_HIGH_AMOUNT_TRANSFER_CASHOUT
- severity: MANUAL_REVIEW
- condition: type in {TRANSFER, CASH_OUT} AND amount >= REVIEW_AMOUNT_TRANSFER_CASHOUT
- effect: recommended_action >= MANUAL_REVIEW, risk_score >= 0.75
- reason: "High amount for TRANSFER/CASH_OUT"

RULE_REVIEW_ORIGIN_INSUFFICIENT_FUNDS
- severity: MANUAL_REVIEW
- condition: oldbalanceOrg < amount
- effect: recommended_action >= MANUAL_REVIEW, risk_score >= 0.70
- reason: "Origin balance is lower than transaction amount"

RULE_REVIEW_BALANCE_MISMATCH
- severity: MANUAL_REVIEW
- condition: abs((oldbalanceOrg - newbalanceOrig) - amount) > BALANCE_MISMATCH_EPS
- effect: recommended_action >= MANUAL_REVIEW, risk_score >= 0.65
- reason: "Origin balance change inconsistent with transaction amount"

RULE_REVIEW_TRANSFER_DEST_BALANCE_UNCHANGED
- severity: MANUAL_REVIEW
- condition: type in {TRANSFER, CASH_OUT} AND oldbalanceDest == 0 AND newbalanceDest == 0
- effect: recommended_action >= MANUAL_REVIEW, risk_score >= 0.80
- reason: "Destination balance remains zero after transfer/cash-out"
