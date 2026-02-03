# AI-Powered Transaction Risk Analyzer (GenAI + RAG + Business Rules)

## Goal
Build a financial transaction risk analysis service using a pre-trained LLM (OpenAI) that evaluates transactions, explains risk based on policy documents, and returns a structured, auditable decision suitable for financial operations.

## What the system does
Given a single financial transaction (CSV row or JSON input), the system:
1) Retrieves relevant risk and fraud policies using RAG
2) Uses a pre-trained LLM to:
   - Analyze the transaction
   - Determine risk level and score
   - Generate human-readable reasons
   - Provide policy references grounded in retrieved policy text
3) Applies deterministic business rules for final decisioning (overrides if needed)
4) Returns a strict JSON response for downstream systems

## High-level flow
Transaction Input
  -> (optional) Light Feature Summary
  -> Policy Retrieval (RAG)
  -> LLM Risk Analysis (strict JSON)
  -> Business Rules Engine (override if needed)
  -> Final Risk Decision (API response)

## Non-negotiables
- LLM does not solely approve or block transactions.
- Deterministic business rules have final authority.
- Outputs must conform to a strict JSON contract.
- Each decision must be auditable (trace policy context + rule overrides).
