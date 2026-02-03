# Audit Spec (v1)

## Purpose
Every decision must be auditable and reproducible for financial operations.

## What must be recorded per decision
Required:
- request_id (unique)
- timestamp_utc
- input_summary:
  - transaction fields OR a hashed form (see privacy section)
- model_info:
  - provider (OpenAI)
  - model name/version string
- prompt_version (string, e.g., "risk_prompt.v1")
- retrieval_context (RAG):
  - list of retrieved chunk IDs + metadata + similarity score
  - empty in Phase A (before RAG is enabled)
- llm_raw_output:
  - the model’s proposed RiskDecision
- rules:
  - list of triggered rule IDs
  - a short description per rule (optional)
- final_output:
  - the final RiskDecision after business rule overrides
- metrics:
  - latency_ms
  - token_estimate (input/output/total)
  - cost_estimate_usd (optional initially)

## Privacy & logging
- Do not log secrets or API keys.
- Consider masking/hashing identifiers:
  - nameOrig: store hash(nameOrig) rather than raw value
  - nameDest: store hash(nameDest) rather than raw value
- Store enough transaction numeric fields to support audits and investigations, but avoid storing unnecessary identifiers.

## Retention (placeholder)
- Define retention period and access controls when deploying beyond local development.
