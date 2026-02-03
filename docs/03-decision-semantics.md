# Decision Semantics (v1)

## Purpose
Define what risk_level, risk_score, and recommended_action mean so the LLM + RAG + rules layer stay consistent.

## risk_score definition
risk_score is a probability-like score in [0.0, 1.0] indicating the likelihood that the transaction is risky/suspicious.

- 0.0 = no risk signals detected
- 1.0 = extremely suspicious / likely fraud

## risk_level bands (default)
- LOW:    0.00 – 0.39
- MEDIUM: 0.40 – 0.69
- HIGH:   0.70 – 1.00

## recommended_action mapping
Default mapping before business rules:
- LOW -> APPROVE
- MEDIUM -> MANUAL_REVIEW
- HIGH -> MANUAL_REVIEW

## BLOCK policy
BLOCK is reserved for deterministic business rules (compliance hard stops).
The LLM may recommend BLOCK in its raw analysis, but final BLOCK requires a deterministic rule.

## Ties / uncertainty
If evidence is insufficient (e.g., missing relevant policies in RAG, conflicting signals):
- prefer MANUAL_REVIEW
- include a reason such as: "Insufficient policy grounding; escalating for manual review"
