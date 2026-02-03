# API Contract (v1)

## Endpoint
POST /analyze-transaction

## Request: TransactionInput v1
A single transaction object. Labels such as isFraud/isFlaggedFraud are NOT part of production input.

### Required fields
- step (integer, >= 1)
- type (enum): PAYMENT | TRANSFER | CASH_OUT | CASH_IN | DEBIT
- amount (number, > 0)
- nameOrig (string)
- oldbalanceOrg (number, >= 0)
- newbalanceOrig (number, >= 0)
- nameDest (string)
- oldbalanceDest (number, >= 0)
- newbalanceDest (number, >= 0)

### Notes
- nameOrig / nameDest are identifiers; they may be masked/hashed in audit logs.
- Unknown extra fields should be rejected (strict schema).

## Response: RiskDecision v1 (strict JSON)
### Required fields
- risk_level (enum): LOW | MEDIUM | HIGH
- risk_score (number): 0.0 to 1.0
- reasons (array of strings): 1 to 6 items
- policy_references (array of strings): 0+ items
- recommended_action (enum): APPROVE | MANUAL_REVIEW | BLOCK

### Response invariants
- reasons must be short, human-readable, and auditable.
- policy_references must reference retrieved policy sections (once RAG is enabled).
- BLOCK is reserved for deterministic business rules (compliance constraints).

## Example request
{
  "step": 1,
  "type": "TRANSFER",
  "amount": 181,
  "nameOrig": "C1305486145",
  "oldbalanceOrg": 181,
  "newbalanceOrig": 0,
  "nameDest": "C553264065",
  "oldbalanceDest": 0,
  "newbalanceDest": 0
}

## Example response
{
  "risk_level": "HIGH",
  "risk_score": 0.86,
  "reasons": [
    "Balance change is inconsistent with amount transferred",
    "Destination balance remains zero after transfer"
  ],
  "policy_references": [
    "Fraud Transfer Anomalies Policy §2.1"
  ],
  "recommended_action": "MANUAL_REVIEW"
}
