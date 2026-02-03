markdown

# Complete Learning Guide: Financial Risk Analyzer with Free AI Models

## 🎯 Project Goal
Build a **Financial Risk Analyzer** that uses AI to analyze transactions and identify potential fraud or risky behavior - all while learning Python, FastAPI, LLM integration, RAG, and more!

---

## 📚 Table of Contents

1. [Learning Path Overview](#learning-path-overview)
2. [Phase 1: Python Fundamentals & Project Setup](#phase-1-python-fundamentals--project-setup)
3. [Phase 2: Data Models with Pydantic](#phase-2-data-models-with-pydantic)
4. [Phase 3: Understanding Your Dataset](#phase-3-understanding-your-dataset)
5. [Phase 4: Introduction to Transformers & Hugging Face](#phase-4-introduction-to-transformers--hugging-face)
6. [Phase 5: Building the LLM Analysis Service](#phase-5-building-the-llm-analysis-service)
7. [Phase 6: RAG Implementation](#phase-6-rag-implementation)
8. [Phase 7: Business Rules Engine](#phase-7-business-rules-engine)
9. [Phase 8: FastAPI REST API](#phase-8-fastapi-rest-api)
10. [Phase 9: Testing & Validation](#phase-9-testing--validation)
11. [Phase 10: Batch Processing & Analysis](#phase-10-batch-processing--analysis)
12. [Phase 11: Advanced Topics & Next Steps](#phase-11-advanced-topics--next-steps)

---

## Learning Path Overview

### What You'll Learn and Why

```
┌─────────────────────────────────────────────────────────────┐
│                    YOUR LEARNING JOURNEY                     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Python Basics → Pydantic Models → Transformers/HuggingFace │
│       ↓              ↓                    ↓                  │
│  FastAPI → Business Rules → LLM Integration → RAG           │
│       ↓              ↓                    ↓                  │
│  Testing → Deployment → Advanced Features                   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Technology Stack (All Free!)

| Component | Technology | Why We Use It |
|-----------|------------|---------------|
| **Language** | Python 3.10+ | Industry standard for AI/ML, great libraries |
| **API Framework** | FastAPI | Modern, fast, automatic API documentation |
| **Data Validation** | Pydantic | Type safety, automatic validation |
| **LLM** | Hugging Face Models | Free, open-source, run locally |
| **Transformers** | Hugging Face Transformers | Access to thousands of pre-trained models |
| **RAG Framework** | LangChain | Simplifies RAG implementation |
| **Vector DB** | ChromaDB (free) | Store and search document embeddings |
| **Embeddings** | sentence-transformers | Convert text to vectors for similarity search |

---

## Phase 1: Python Fundamentals & Project Setup

### 1.1 Understanding the Project Structure

**WHY:** A well-organized project makes development easier and helps you find things quickly.

```
financial-risk-analyzer/
├── Models/                    # Data structures (Pydantic models)
│   ├── __init__.py
│   ├── TransactionInputV1.py
│   ├── RiskDecisionV1.py
│   └── AuditRecordV1.py
├── services/                  # Business logic
│   ├── __init__.py
│   ├── llm_service.py        # LLM interaction
│   ├── rules_engine.py       # Business rules
│   └── rag_service.py        # RAG implementation
├── api/                       # FastAPI endpoints
│   ├── __init__.py
│   └── main.py
├── schemas/                   # JSON schemas
│   ├── transaction_input.v1.json
│   ├── risk_decision_output.v1.json
│   └── audit_record.v1.json
├── rules/                     # Business rules configuration
│   ├── thresholds.v1.yaml
│   └── rules_catalog.v1.yaml
├── prompts/                   # LLM prompts
│   ├── system_V1.txt
│   ├── user_template_V1.txt
│   └── fallback_V1.json
├── docs/                      # Documentation
├── data/                      # Your dataset
│   └── transactions.csv
├── policies/                  # Policy documents for RAG
│   └── risk_policies.txt
├── tests/                     # Test files
├── requirements.txt           # Python dependencies
└── README.md
```

### 1.2 Setting Up Your Development Environment

**STEP 1: Install Python 3.10+**
```bash
# Check your Python version
python --version  # Should be 3.10 or higher

# If you need to install: visit python.org
```

**WHY Python 3.10+:** Modern features like better type hints, pattern matching, and improved performance.

**STEP 2: Create a Virtual Environment**
```bash
# Navigate to your project folder
cd /path/to/financial-risk-analyzer

# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

**WHY Virtual Environment:** 
- Keeps project dependencies isolated
- Prevents version conflicts between projects
- Makes your project reproducible

**STEP 3: Create requirements.txt**

Create a file called `requirements.txt` with these dependencies:

```txt
# Core Framework
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
pydantic-settings==2.1.0

# LLM & Transformers
transformers==4.35.0
torch==2.1.0
sentence-transformers==2.2.2
accelerate==0.24.0

# RAG Components
langchain==0.0.340
chromadb==0.4.18
tiktoken==0.5.1

# Data Processing
pandas==2.1.3
numpy==1.26.2

# Configuration
pyyaml==6.0.1
python-dotenv==1.0.0

# Testing
pytest==7.4.3
pytest-asyncio==0.21.1
httpx==0.25.2
```

**STEP 4: Install Dependencies**
```bash
pip install -r requirements.txt
```

**WHY Each Library:**
- **FastAPI:** Creates REST APIs with automatic documentation
- **Pydantic:** Validates data and enforces types
- **Transformers:** Access to Hugging Face models
- **LangChain:** Simplifies RAG and LLM workflows
- **ChromaDB:** Stores embeddings for similarity search
- **pandas:** Analyzes your transaction dataset

---

## Phase 2: Data Models with Pydantic

### 2.1 What is Pydantic and Why Use It?

**Pydantic** is a data validation library that:
1. **Defines data structures** using Python type hints
2. **Validates data automatically** when you create objects
3. **Converts data types** automatically (e.g., string "123" → int 123)
4. **Generates JSON schemas** for documentation

**Example Without Pydantic (Bad):**
```python
# Easy to make mistakes!
transaction = {
    "amount": "100",  # String instead of number - bug!
    "type": "PAYMEN",  # Typo - bug!
    "balance": -50     # Negative balance - should be caught!
}
# No validation = bugs in production
```

**Example With Pydantic (Good):**
```python
from pydantic import BaseModel, Field

class Transaction(BaseModel):
    amount: float = Field(gt=0)  # Must be > 0
    type: str
    balance: float = Field(ge=0)  # Must be >= 0

# This will raise a validation error:
transaction = Transaction(amount=-100, type="PAYMENT", balance=-50)
# ValidationError: amount must be greater than 0
```

### 2.2 Creating Your First Pydantic Model

**STEP 1: Create Models/TransactionInputV1.py**

```python
"""
TransactionInputV1.py

PURPOSE: Define the structure of a transaction input.
This model validates incoming transaction data and ensures all required fields
are present and have correct types.

LEARNING POINTS:
- Pydantic BaseModel for data validation
- Enums for restricting allowed values
- Field validators for custom validation logic
- Type hints for better code clarity
"""

from pydantic import BaseModel, Field, field_validator
from enum import Enum
from typing import Optional

# WHY ENUM: Restricts transaction types to only valid values
# Instead of accepting any string, we only allow these 5 types
class TxType(str, Enum):
    PAYMENT = "PAYMENT"
    TRANSFER = "TRANSFER"
    CASH_OUT = "CASH_OUT"
    CASH_IN = "CASH_IN"
    DEBIT = "DEBIT"


class TransactionInputV1(BaseModel):
    """
    Represents a single financial transaction.
    
    Fields explained:
    - step: Time step (1, 2, 3, ...) - helps track transaction sequence
    - type: What kind of transaction (PAYMENT, TRANSFER, etc.)
    - amount: Money being transferred
    - nameOrig: Original account ID (where money comes from)
    - oldbalanceOrg: Balance before transaction
    - newbalanceOrig: Balance after transaction
    - nameDest: Destination account ID (where money goes to)
    - oldbalanceDest: Destination balance before
    - newbalanceDest: Destination balance after
    """
    
    # WHY Field(..., ge=1): ge = "greater than or equal"
    # step must be at least 1 (can't have step 0 or negative)
    step: int = Field(..., ge=1, description="Time step of transaction")
    
    # WHY TxType: Only allows valid transaction types (no typos!)
    type: TxType = Field(..., description="Transaction type")
    
    # WHY gt=0: gt = "greater than" - amount must be positive
    amount: float = Field(..., gt=0, description="Transaction amount")
    
    # WHY min_length=1: Account IDs can't be empty strings
    nameOrig: str = Field(..., min_length=1, description="Origin account ID")
    oldbalanceOrg: float = Field(..., ge=0, description="Origin balance before")
    newbalanceOrig: float = Field(..., ge=0, description="Origin balance after")
    
    nameDest: str = Field(..., min_length=1, description="Destination account ID")
    oldbalanceDest: float = Field(..., ge=0, description="Destination balance before")
    newbalanceDest: float = Field(..., ge=0, description="Destination balance after")
    
    # Optional fields for fraud detection
    # WHY Optional: These might not be in your initial dataset
    isFraud: Optional[int] = Field(default=None, description="1 if fraud, 0 if not")
    isFlaggedFraud: Optional[int] = Field(default=None, description="1 if flagged, 0 if not")
    
    # WHY ConfigDict: Tells Pydantic how to behave
    class Config:
        # Don't allow extra fields not defined above
        extra = "forbid"
        
        # Show an example in documentation
        json_schema_extra = {
            "example": {
                "step": 1,
                "type": "PAYMENT",
                "amount": 9839.64,
                "nameOrig": "C1231006815",
                "oldbalanceOrg": 170136.0,
                "newbalanceOrig": 160296.36,
                "nameDest": "M1979787155",
                "oldbalanceDest": 0.0,
                "newbalanceDest": 0.0,
                "isFraud": 0,
                "isFlaggedFraud": 0
            }
        }
    
    @field_validator('amount')
    @classmethod
    def validate_amount(cls, v):
        """
        WHY CUSTOM VALIDATOR: Add business logic validation
        
        This checks that the amount isn't impossibly large.
        Field(..., gt=0) already ensures it's positive, but this
        adds an upper limit for sanity checking.
        """
        if v > 10_000_000:  # 10 million limit
            raise ValueError("Transaction amount exceeds maximum allowed")
        return v
    
    @field_validator('newbalanceOrig', 'newbalanceDest')
    @classmethod
    def validate_balances(cls, v):
        """
        WHY: Ensure balances don't exceed reasonable limits
        Catches data entry errors or corrupted data
        """
        if v > 100_000_000:  # 100 million limit
            raise ValueError("Balance exceeds reasonable limit")
        return v


# HOW TO USE THIS MODEL
if __name__ == "__main__":
    # Example 1: Valid transaction
    valid_transaction = TransactionInputV1(
        step=1,
        type=TxType.PAYMENT,
        amount=1000.0,
        nameOrig="C123456789",
        oldbalanceOrg=5000.0,
        newbalanceOrig=4000.0,
        nameDest="M987654321",
        oldbalanceDest=2000.0,
        newbalanceDest=3000.0
    )
    print("Valid transaction created:", valid_transaction.model_dump())
    
    # Example 2: Invalid transaction (will raise ValidationError)
    try:
        invalid_transaction = TransactionInputV1(
            step=0,  # ERROR: step must be >= 1
            type="INVALID_TYPE",  # ERROR: not a valid TxType
            amount=-100,  # ERROR: amount must be > 0
            nameOrig="",  # ERROR: can't be empty
            oldbalanceOrg=-50,  # ERROR: balance can't be negative
            newbalanceOrig=0,
            nameDest="M123",
            oldbalanceDest=0,
            newbalanceDest=0
        )
    except Exception as e:
        print("Validation errors caught:", e)
```

### 2.3 Creating the Risk Decision Model

**STEP 2: Create Models/RiskDecisionV1.py**

```python
"""
RiskDecisionV1.py

PURPOSE: Define the structure of the AI's risk analysis output.
This is what the LLM will produce after analyzing a transaction.

LEARNING POINTS:
- How to structure AI outputs
- Constraining values to valid ranges
- Creating nested enums
- Documentation best practices
"""

from pydantic import BaseModel, Field, field_validator
from enum import Enum
from typing import List, Optional

class RiskLevel(str, Enum):
    """
    WHY ENUM: Only three valid risk levels
    Prevents typos like "MEDUM" or "low" (wrong case)
    """
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class RecommendedAction(str, Enum):
    """
    WHY ENUM: Clear action recommendations
    - APPROVE: Transaction looks safe
    - MANUAL_REVIEW: Human should check this
    - BLOCK: Definitely suspicious, don't allow
    """
    APPROVE = "APPROVE"
    MANUAL_REVIEW = "MANUAL_REVIEW"
    BLOCK = "BLOCK"


class RiskDecisionV1(BaseModel):
    """
    The AI's decision about a transaction's risk.
    
    Think of this as a report card for a transaction:
    - risk_level: The grade (LOW/MEDIUM/HIGH)
    - risk_score: The numeric score (0.0 to 1.0)
    - reasons: Why we gave this grade
    - policy_references: Which rules we used
    - recommended_action: What should happen next
    """
    
    risk_level: RiskLevel = Field(
        ..., 
        description="Overall risk category"
    )
    
    # WHY ge=0, le=1: Score must be between 0.0 and 1.0
    # 0.0 = no risk at all
    # 1.0 = extremely suspicious
    risk_score: float = Field(
        ..., 
        ge=0.0, 
        le=1.0,
        description="Quantitative risk score (0.0 = safe, 1.0 = very risky)"
    )
    
    # WHY min_length=1, max_length=6: 
    # Need at least 1 reason, but don't want too many (keeps it focused)
    reasons: List[str] = Field(
        ..., 
        min_length=1, 
        max_length=6,
        description="Human-readable reasons for this risk assessment"
    )
    
    # WHY Optional: RAG might not be enabled yet
    policy_references: List[str] = Field(
        default_factory=list,
        description="References to policy documents (for RAG)"
    )
    
    recommended_action: RecommendedAction = Field(
        ...,
        description="What should happen with this transaction"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "risk_level": "MEDIUM",
                "risk_score": 0.55,
                "reasons": [
                    "Transaction amount is higher than usual for this account",
                    "Destination account has suspicious activity patterns"
                ],
                "policy_references": ["policy_001", "policy_003"],
                "recommended_action": "MANUAL_REVIEW"
            }
        }
    
    @field_validator('reasons')
    @classmethod
    def validate_reasons(cls, v):
        """
        WHY: Ensure each reason is meaningful
        - Can't be empty string
        - Can't be too long (keeps it concise)
        """
        for reason in v:
            if not reason.strip():
                raise ValueError("Reason cannot be empty")
            if len(reason) > 200:
                raise ValueError("Reason too long (max 200 characters)")
        return v
    
    @field_validator('risk_score')
    @classmethod
    def validate_risk_score_matches_level(cls, v, info):
        """
        WHY: Ensure consistency between risk_score and risk_level
        
        risk_level should match the score ranges:
        - LOW: 0.00 - 0.39
        - MEDIUM: 0.40 - 0.69
        - HIGH: 0.70 - 1.00
        
        This catches bugs where the AI says "HIGH risk" but gives a score of 0.1
        """
        # Note: info.data might not have risk_level yet during validation
        # This is a simplified version - in production, use root_validator
        return v


# HOW TO USE
if __name__ == "__main__":
    # Example: Creating a risk decision
    decision = RiskDecisionV1(
        risk_level=RiskLevel.HIGH,
        risk_score=0.85,
        reasons=[
            "Transaction amount 10x higher than average",
            "Destination account created yesterday",
            "Origin account showing velocity anomalies"
        ],
        policy_references=["POLICY-001", "POLICY-007"],
        recommended_action=RecommendedAction.BLOCK
    )
    
    print("Risk Decision:")
    print(decision.model_dump_json(indent=2))
```

### 2.4 Creating the Audit Record Model

**STEP 3: Create Models/AuditRecordV1.py**

```python
"""
AuditRecordV1.py

PURPOSE: Record everything about a risk analysis for compliance and debugging.
Every time we analyze a transaction, we save an audit record that shows:
- What went in (the transaction)
- What came out (the decision)
- What happened in between (LLM output, rules triggered)
- How long it took (performance metrics)

WHY: Regulatory compliance, debugging, and improving the system over time.
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
import hashlib

from Models.RiskDecisionV1 import RiskDecisionV1


def hash_identifier(identifier: str) -> str:
    """
    WHY: Privacy - don't store actual account IDs in logs
    
    Instead of storing "C1234567890", we store a hash like "a3f5b8c2..."
    This way:
    - We can still track if the same account appears multiple times
    - We don't expose sensitive account information
    - Meets privacy compliance requirements
    """
    return hashlib.sha256(identifier.encode()).hexdigest()[:16]


class InputSummaryV1(BaseModel):
    """
    Summary of the input transaction (privacy-safe).
    
    WHY separate model: Keeps audit record organized and reusable
    """
    step: int
    type: str
    amount: float
    
    # WHY hash: Privacy - don't store actual account IDs
    nameOrig_hash: Optional[str] = None
    nameDest_hash: Optional[str] = None
    
    oldbalanceOrg: float
    newbalanceOrig: float
    oldbalanceDest: float
    newbalanceDest: float


class ModelInfoV1(BaseModel):
    """
    Information about which AI model was used.
    
    WHY: Different models might give different results
    We need to know which model made which decision
    """
    provider: str = Field(..., description="e.g., 'huggingface', 'openai'")
    model_name: str = Field(..., description="e.g., 'mistral-7b-instruct'")
    model_version: Optional[str] = Field(None, description="Model version if available")


class MetricsV1(BaseModel):
    """
    Performance and cost metrics.
    
    WHY: Track system performance and costs
    - latency_ms: How long did it take?
    - tokens_used: How many tokens did the LLM use?
    - estimated_cost: How much did this cost? (if using paid APIs)
    """
    latency_ms: float = Field(..., description="How long the analysis took")
    tokens_used: Optional[int] = Field(None, description="Tokens used by LLM")
    estimated_cost_usd: Optional[float] = Field(None, description="Cost in USD")


class AuditRecordV1(BaseModel):
    """
    Complete audit trail of a risk analysis.
    
    WHY THIS EXISTS:
    - Regulatory compliance: "Show me why you blocked this transaction"
    - Debugging: "Why did the system approve this obvious fraud?"
    - Improvement: "What patterns lead to false positives?"
    """
    
    # WHY UUID: Unique identifier for this specific analysis
    request_id: str = Field(..., description="Unique ID for this request")
    
    # WHY ISO format: Standardized timestamp that works across timezones
    timestamp_utc: str = Field(
        default_factory=lambda: datetime.utcnow().isoformat(),
        description="When this analysis happened (ISO format UTC)"
    )
    
    # The input transaction (privacy-safe summary)
    input_summary: InputSummaryV1
    
    # Which model analyzed it
    model_info: ModelInfoV1
    
    # Which prompt version we used
    prompt_version: str = Field(..., description="e.g., 'v1', 'v2-experimental'")
    
    # RAG context (will be populated later when RAG is enabled)
    retrieval_context: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="Policy documents retrieved for this analysis"
    )
    
    # What the LLM said (before business rules)
    llm_raw_output: RiskDecisionV1 = Field(
        ..., 
        description="LLM's decision before rule overrides"
    )
    
    # Which business rules were triggered
    rules_triggered: List[str] = Field(
        default_factory=list,
        description="List of rule IDs that fired (e.g., ['RULE-001', 'RULE-007'])"
    )
    
    # Final decision (after business rules)
    final_output: RiskDecisionV1 = Field(
        ...,
        description="Final decision after rule overrides"
    )
    
    # Performance metrics
    metrics: MetricsV1
    
    class Config:
        json_schema_extra = {
            "example": {
                "request_id": "req_abc123",
                "timestamp_utc": "2025-02-02T10:30:00Z",
                "input_summary": {
                    "step": 1,
                    "type": "PAYMENT",
                    "amount": 5000.0,
                    "nameOrig_hash": "a3f5b8c2d1e4f6a7",
                    "nameDest_hash": "b8d3e9f1a4c7d2e6",
                    "oldbalanceOrg": 10000.0,
                    "newbalanceOrig": 5000.0,
                    "oldbalanceDest": 2000.0,
                    "newbalanceDest": 7000.0
                },
                "model_info": {
                    "provider": "huggingface",
                    "model_name": "mistralai/Mistral-7B-Instruct-v0.1",
                    "model_version": "v0.1"
                },
                "prompt_version": "v1",
                "retrieval_context": [],
                "llm_raw_output": {
                    "risk_level": "MEDIUM",
                    "risk_score": 0.45,
                    "reasons": ["Amount higher than average"],
                    "policy_references": [],
                    "recommended_action": "MANUAL_REVIEW"
                },
                "rules_triggered": [],
                "final_output": {
                    "risk_level": "MEDIUM",
                    "risk_score": 0.45,
                    "reasons": ["Amount higher than average"],
                    "policy_references": [],
                    "recommended_action": "MANUAL_REVIEW"
                },
                "metrics": {
                    "latency_ms": 245.5,
                    "tokens_used": 150,
                    "estimated_cost_usd": 0.0002
                }
            }
        }


# HOW TO USE
if __name__ == "__main__":
    from Models.TransactionInputV1 import TransactionInputV1, TxType
    
    # Example: Creating an audit record
    transaction = TransactionInputV1(
        step=1,
        type=TxType.PAYMENT,
        amount=5000.0,
        nameOrig="C1234567890",
        oldbalanceOrg=10000.0,
        newbalanceOrig=5000.0,
        nameDest="M0987654321",
        oldbalanceDest=2000.0,
        newbalanceDest=7000.0
    )
    
    audit_record = AuditRecordV1(
        request_id="req_abc123",
        input_summary=InputSummaryV1(
            step=transaction.step,
            type=transaction.type.value,
            amount=transaction.amount,
            nameOrig_hash=hash_identifier(transaction.nameOrig),
            nameDest_hash=hash_identifier(transaction.nameDest),
            oldbalanceOrg=transaction.oldbalanceOrg,
            newbalanceOrig=transaction.newbalanceOrig,
            oldbalanceDest=transaction.oldbalanceDest,
            newbalanceDest=transaction.newbalanceDest
        ),
        model_info=ModelInfoV1(
            provider="huggingface",
            model_name="mistralai/Mistral-7B-Instruct-v0.1"
        ),
        prompt_version="v1",
        llm_raw_output=RiskDecisionV1(
            risk_level="MEDIUM",
            risk_score=0.45,
            reasons=["Transaction amount higher than average"],
            recommended_action="MANUAL_REVIEW"
        ),
        final_output=RiskDecisionV1(
            risk_level="MEDIUM",
            risk_score=0.45,
            reasons=["Transaction amount higher than average"],
            recommended_action="MANUAL_REVIEW"
        ),
        metrics=MetricsV1(
            latency_ms=245.5,
            tokens_used=150
        )
    )
    
    print("Audit Record Created:")
    print(audit_record.model_dump_json(indent=2))
```

**STEP 4: Create Models/__init__.py**

```python
"""
__init__.py

WHY: Makes Models a proper Python package
Allows: from Models.RiskDecisionV1 import RiskDecisionV1
"""

from Models.TransactionInputV1 import TransactionInputV1, TxType
from Models.RiskDecisionV1 import RiskDecisionV1, RiskLevel, RecommendedAction
from Models.AuditRecordV1 import (
    AuditRecordV1, 
    InputSummaryV1, 
    ModelInfoV1, 
    MetricsV1,
    hash_identifier
)

__all__ = [
    "TransactionInputV1",
    "TxType",
    "RiskDecisionV1",
    "RiskLevel",
    "RecommendedAction",
    "AuditRecordV1",
    "InputSummaryV1",
    "ModelInfoV1",
    "MetricsV1",
    "hash_identifier"
]
```

---

## Phase 3: Understanding Your Dataset

### 3.1 Dataset Analysis

**WHY:** Before building AI models, you need to understand your data.

**STEP 1: Create data/analyze_dataset.py**

```python
"""
analyze_dataset.py

PURPOSE: Understand the dataset before building models
- What do transactions look like?
- Are there patterns in fraudulent transactions?
- What's the distribution of transaction types?
- Are there data quality issues?

LEARNING POINTS:
- pandas for data analysis
- Statistical analysis
- Data visualization concepts
"""

import pandas as pd
import numpy as np
from pathlib import Path

def load_dataset(filepath: str) -> pd.DataFrame:
    """
    WHY: Centralized data loading with error handling
    """
    try:
        df = pd.read_csv(filepath)
        print(f"✅ Loaded {len(df)} transactions")
        return df
    except FileNotFoundError:
        print(f"❌ File not found: {filepath}")
        return None
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return None


def analyze_basic_stats(df: pd.DataFrame):
    """
    WHY: Understand the scale and distribution of data
    """
    print("\n" + "="*60)
    print("BASIC STATISTICS")
    print("="*60)
    
    print(f"\nTotal Transactions: {len(df):,}")
    print(f"Columns: {list(df.columns)}")
    print(f"\nData Types:")
    print(df.dtypes)
    
    print(f"\nMissing Values:")
    missing = df.isnull().sum()
    if missing.sum() == 0:
        print("  ✅ No missing values!")
    else:
        print(missing[missing > 0])
    
    print(f"\nNumeric Columns Summary:")
    print(df.describe())


def analyze_transaction_types(df: pd.DataFrame):
    """
    WHY: Different transaction types might have different risk profiles
    """
    print("\n" + "="*60)
    print("TRANSACTION TYPE DISTRIBUTION")
    print("="*60)
    
    if 'type' in df.columns:
        type_counts = df['type'].value_counts()
        print(f"\nTransaction Types:")
        for tx_type, count in type_counts.items():
            percentage = (count / len(df)) * 100
            print(f"  {tx_type}: {count:,} ({percentage:.2f}%)")
    
    print(f"\nAmount Statistics by Type:")
    if 'type' in df.columns and 'amount' in df.columns:
        amount_by_type = df.groupby('type')['amount'].agg(['mean', 'median', 'std', 'min', 'max'])
        print(amount_by_type)


def analyze_fraud_patterns(df: pd.DataFrame):
    """
    WHY: Understanding fraud patterns helps us know what to look for
    
    IMPORTANT: isFraud and isFlaggedFraud columns help us understand:
    - How common is fraud?
    - Which transaction types are most susceptible?
    - What amounts are typical for fraud?
    
    BUT: We won't use these directly for LLM training (that's not how LLMs work)
    We'll use them to:
    1. Validate our AI's predictions
    2. Understand what "risky" looks like
    3. Create test cases
    """
    print("\n" + "="*60)
    print("FRAUD ANALYSIS")
    print("="*60)
    
    if 'isFraud' not in df.columns:
        print("  ⚠️  No fraud labels in dataset")
        return
    
    fraud_count = df['isFraud'].sum()
    fraud_percentage = (fraud_count / len(df)) * 100
    
    print(f"\nFraud Statistics:")
    print(f"  Total Fraudulent: {fraud_count:,} ({fraud_percentage:.2f}%)")
    print(f"  Total Legitimate: {len(df) - fraud_count:,} ({100-fraud_percentage:.2f}%)")
    
    if 'isFlaggedFraud' in df.columns:
        flagged_count = df['isFlaggedFraud'].sum()
        print(f"  Flagged Fraud: {flagged_count:,}")
    
    # Fraud by transaction type
    if 'type' in df.columns:
        print(f"\nFraud by Transaction Type:")
        fraud_by_type = df.groupby('type')['isFraud'].agg(['sum', 'mean'])
        fraud_by_type.columns = ['Fraud Count', 'Fraud Rate']
        fraud_by_type['Fraud Rate'] = fraud_by_type['Fraud Rate'] * 100
        print(fraud_by_type)
    
    # Amount analysis for fraud
    if 'amount' in df.columns:
        print(f"\nAmount Analysis:")
        print(f"  Fraudulent transactions:")
        fraud_df = df[df['isFraud'] == 1]
        print(f"    Mean: ${fraud_df['amount'].mean():,.2f}")
        print(f"    Median: ${fraud_df['amount'].median():,.2f}")
        print(f"    Max: ${fraud_df['amount'].max():,.2f}")
        
        print(f"  Legitimate transactions:")
        legit_df = df[df['isFraud'] == 0]
        print(f"    Mean: ${legit_df['amount'].mean():,.2f}")
        print(f"    Median: ${legit_df['amount'].median():,.2f}")
        print(f"    Max: ${legit_df['amount'].max():,.2f}")


def analyze_balance_patterns(df: pd.DataFrame):
    """
    WHY: Balance mismatches could indicate fraud or data quality issues
    """
    print("\n" + "="*60)
    print("BALANCE PATTERN ANALYSIS")
    print("="*60)
    
    required_cols = ['oldbalanceOrg', 'newbalanceOrig', 'amount', 'type']
    if not all(col in df.columns for col in required_cols):
        print("  ⚠️  Missing required columns for balance analysis")
        return
    
    # Calculate expected new balance
    # For outgoing transactions: newBalance should = oldBalance - amount
    # For incoming transactions: different logic
    
    outgoing_types = ['PAYMENT', 'TRANSFER', 'CASH_OUT', 'DEBIT']
    outgoing_df = df[df['type'].isin(outgoing_types)].copy()
    
    if len(outgoing_df) > 0:
        outgoing_df['expected_new_balance'] = outgoing_df['oldbalanceOrg'] - outgoing_df['amount']
        outgoing_df['balance_mismatch'] = abs(
            outgoing_df['newbalanceOrig'] - outgoing_df['expected_new_balance']
        )
        
        # Find transactions with significant mismatches
        threshold = 0.01  # 1 cent tolerance
        mismatches = outgoing_df[outgoing_df['balance_mismatch'] > threshold]
        
        print(f"\nBalance Mismatch Analysis (Outgoing Transactions):")
        print(f"  Total Outgoing: {len(outgoing_df):,}")
        print(f"  Mismatches: {len(mismatches):,} ({len(mismatches)/len(outgoing_df)*100:.2f}%)")
        
        if len(mismatches) > 0:
            print(f"  Average Mismatch: ${mismatches['balance_mismatch'].mean():.2f}")
            print(f"  Max Mismatch: ${mismatches['balance_mismatch'].max():.2f}")


def main():
    """
    Main analysis function
    
    HOW TO USE:
    1. Put your transaction CSV in data/transactions.csv
    2. Run: python data/analyze_dataset.py
    3. Review the output to understand your data
    """
    print("🔍 Financial Transaction Dataset Analysis")
    print("="*60)
    
    # Load dataset
    df = load_dataset("data/transactions.csv")
    if df is None:
        return
    
    # Run analyses
    analyze_basic_stats(df)
    analyze_transaction_types(df)
    analyze_fraud_patterns(df)
    analyze_balance_patterns(df)
    
    print("\n" + "="*60)
    print("✅ Analysis Complete!")
    print("="*60)
    
    # Save summary
    summary_path = "data/dataset_summary.txt"
    with open(summary_path, 'w') as f:
        f.write("Dataset Analysis Summary\n")
        f.write("="*60 + "\n")
        f.write(f"Total Transactions: {len(df):,}\n")
        f.write(f"Columns: {list(df.columns)}\n")
        if 'isFraud' in df.columns:
            fraud_count = df['isFraud'].sum()
            f.write(f"Fraudulent Transactions: {fraud_count:,}\n")
    
    print(f"\n📄 Summary saved to: {summary_path}")


if __name__ == "__main__":
    main()
```

**KEY LEARNING:** Understanding your data is the first step in any AI project. This analysis helps you:
1. Know what you're working with
2. Identify data quality issues
3. Understand fraud patterns
4. Design better prompts for the LLM

---

## Phase 4: Introduction to Transformers & Hugging Face

### 4.1 What are Transformers?

**EXPLANATION:**

Transformers are a type of neural network architecture that's really good at understanding and generating text. Think of them as very smart pattern recognition systems that have "read" millions of documents and learned:
- Grammar and language structure
- Facts about the world
- How to reason about information
- How to generate coherent text

**Key Concepts:**

1. **Tokens:** Text is broken into pieces called tokens
   - "The cat sat" → ["The", " cat", " sat"]
   - Each token gets converted to numbers the model can process

2. **Context Window:** How much text the model can "see" at once
   - GPT-3: ~4,000 tokens (~3,000 words)
   - Mistral-7B: ~8,000 tokens (~6,000 words)
   - Longer context = can consider more information

3. **Parameters:** The "brain size" of the model
   - 7B = 7 billion parameters
   - More parameters = smarter but slower and needs more memory

### 4.2 Why Hugging Face?

**Hugging Face** is like GitHub for AI models. It provides:
- 🤖 **Thousands of pre-trained models** (many free)
- 📚 **Easy-to-use library** (transformers)
- 🔧 **Model management** (download, cache, use)
- 📖 **Great documentation**

**For this project, we'll use:**
- **Mistral-7B-Instruct:** A 7 billion parameter model that's great at following instructions
- **sentence-transformers:** For creating embeddings (needed for RAG)

### 4.3 Your First Hugging Face Model

**STEP 1: Create services/llm_service.py**

```python
"""
llm_service.py

PURPOSE: Interface with Hugging Face models to analyze transactions

LEARNING POINTS:
- How to load and use transformers models
- How to create prompts for LLMs
- How to parse structured outputs from LLMs
- Error handling and fallbacks

WHY THIS SERVICE:
- Separates LLM logic from business logic
- Makes it easy to swap models
- Handles errors gracefully
- Provides consistent interface
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from typing import Optional, Dict, Any
import json
import time
from pathlib import Path

from Models.TransactionInputV1 import TransactionInputV1
from Models.RiskDecisionV1 import RiskDecisionV1, RiskLevel, RecommendedAction


class LLMService:
    """
    Service for interacting with Hugging Face LLMs
    
    WHY CLASS: Encapsulates all LLM logic in one place
    - Load model once, use many times (efficient)
    - Easy to test and mock
    - Clear interface for the rest of the app
    """
    
    def __init__(
        self, 
        model_name: str = "mistralai/Mistral-7B-Instruct-v0.1",
        device: str = "auto"
    ):
        """
        Initialize the LLM service
        
        Args:
            model_name: Which Hugging Face model to use
            device: "auto", "cuda" (GPU), or "cpu"
        
        WHY model_name parameter: Easy to switch models for testing
        WHY device parameter: Can use GPU if available, fall back to CPU
        """
        print(f"🤖 Loading LLM: {model_name}")
        
        self.model_name = model_name
        self.device = device
        
        # WHY AutoTokenizer: Automatically gets the right tokenizer for the model
        # Tokenizer converts text → tokens → numbers
        self.tokenizer = AutoTokenizer.from_pretrained(
            model_name,
            trust_remote_code=True  # Some models need custom code
        )
        
        # WHY AutoModelForCausalLM: "Causal LM" = text generation model
        # Loads the actual neural network
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float16,  # Use half precision (faster, less memory)
            device_map=device,  # Where to load the model (GPU/CPU)
            trust_remote_code=True
        )
        
        # WHY pipeline: Simplifies common tasks (text generation)
        # Handles tokenization, generation, and decoding automatically
        self.generator = pipeline(
            "text-generation",
            model=self.model,
            tokenizer=self.tokenizer,
            device_map=device
        )
        
        print("✅ LLM loaded successfully")
        
        # Load prompts
        self._load_prompts()
    
    def _load_prompts(self):
        """
        WHY: Keep prompts in separate files for easy editing
        Prompts are crucial to LLM performance - make them easy to iterate on
        """
        prompts_dir = Path("prompts")
        
        # System prompt: Defines the LLM's role and behavior
        system_path = prompts_dir / "system_V1.txt"
        if system_path.exists():
            self.system_prompt = system_path.read_text()
        else:
            # Fallback system prompt
            self.system_prompt = """You are a financial transaction risk analyzer. 
Analyze transactions and provide structured risk assessments."""
        
        # User template: How we format each transaction for analysis
        template_path = prompts_dir / "user_template_V1.txt"
        if template_path.exists():
            self.user_template = template_path.read_text()
        else:
            self.user_template = "Analyze this transaction:\n{transaction_json}"
    
    def analyze_transaction(
        self, 
        transaction: TransactionInputV1
    ) -> RiskDecisionV1:
        """
        Analyze a transaction and return a risk decision
        
        WHY: This is the main entry point - takes a transaction, returns a decision
        
        PROCESS:
        1. Format transaction as JSON
        2. Create prompt using template
        3. Send to LLM
        4. Parse LLM's response
        5. Convert to RiskDecisionV1
        6. Return result
        
        Args:
            transaction: The transaction to analyze
            
        Returns:
            RiskDecisionV1: The risk assessment
        """
        start_time = time.time()
        
        try:
            # STEP 1: Format transaction
            # WHY model_dump: Converts Pydantic model to dictionary
            # WHY exclude_none: Don't include optional fields that are None
            transaction_dict = transaction.model_dump(exclude_none=True)
            transaction_json = json.dumps(transaction_dict, indent=2)
            
            # STEP 2: Create full prompt
            user_prompt = self.user_template.format(
                transaction_json=transaction_json
            )
            
            # WHY full_prompt: Some models need specific formatting
            # Mistral uses this format for system + user prompts
            full_prompt = f"[INST] {self.system_prompt}\n\n{user_prompt} [/INST]"
            
            # STEP 3: Generate response
            print("🤔 Analyzing transaction with LLM...")
            
            # WHY these parameters:
            # - max_new_tokens: Don't generate too much (saves time)
            # - temperature: How creative (0.1 = focused, 1.0 = creative)
            # - do_sample: Use sampling vs greedy decoding
            # - return_full_text: Only return new tokens, not input
            response = self.generator(
                full_prompt,
                max_new_tokens=500,
                temperature=0.1,  # Low temperature for consistent, factual output
                do_sample=True,
                return_full_text=False
            )
            
            # STEP 4: Extract generated text
            # WHY [0]: pipeline returns a list, we want first result
            # WHY ['generated_text']: The actual text is in this key
            generated_text = response[0]['generated_text']
            
            print(f"📝 LLM Response:\n{generated_text}\n")
            
            # STEP 5: Parse JSON response
            risk_decision = self._parse_llm_response(generated_text)
            
            # STEP 6: Calculate metrics
            elapsed_ms = (time.time() - start_time) * 1000
            print(f"✅ Analysis complete in {elapsed_ms:.2f}ms")
            
            return risk_decision
            
        except Exception as e:
            print(f"❌ Error analyzing transaction: {e}")
            # Return fallback decision
            return self._get_fallback_decision()
    
    def _parse_llm_response(self, response_text: str) -> RiskDecisionV1:
        """
        Parse the LLM's text response into a structured RiskDecisionV1
        
        WHY: LLMs generate text, but we need structured data
        
        CHALLENGE: LLMs sometimes generate:
        - Extra explanation before/after JSON
        - Invalid JSON
        - Missing fields
        
        SOLUTION: Robust parsing with fallbacks
        """
        try:
            # STEP 1: Try to find JSON in the response
            # WHY: LLM might say "Here's my analysis: {json...} I hope this helps!"
            # We need to extract just the JSON part
            
            # Look for JSON object
            start = response_text.find('{')
            end = response_text.rfind('}') + 1
            
            if start == -1 or end == 0:
                raise ValueError("No JSON found in response")
            
            json_str = response_text[start:end]
            
            # STEP 2: Parse JSON
            data = json.loads(json_str)
            
            # STEP 3: Convert to RiskDecisionV1
            # WHY model_validate: Pydantic method that validates and converts
            # This ensures the LLM's output matches our schema
            risk_decision = RiskDecisionV1.model_validate(data)
            
            return risk_decision
            
        except Exception as e:
            print(f"⚠️  Error parsing LLM response: {e}")
            print(f"Response was: {response_text[:200]}...")
            
            # Try to extract information manually
            return self._extract_fallback_decision(response_text)
    
    def _extract_fallback_decision(self, response_text: str) -> RiskDecisionV1:
        """
        WHY: Sometimes JSON parsing fails
        Try to extract key information from the text
        
        EXAMPLE: If LLM says "This is HIGH risk because..."
        We can extract risk_level=HIGH even if JSON is malformed
        """
        # Default values
        risk_level = RiskLevel.MEDIUM
        risk_score = 0.5
        reasons = ["LLM response could not be parsed completely"]
        recommended_action = RecommendedAction.MANUAL_REVIEW
        
        # Try to extract risk level
        text_upper = response_text.upper()
        if "HIGH RISK" in text_upper or "RISK_LEVEL\": \"HIGH" in text_upper:
            risk_level = RiskLevel.HIGH
            risk_score = 0.75
        elif "LOW RISK" in text_upper or "RISK_LEVEL\": \"LOW" in text_upper:
            risk_level = RiskLevel.LOW
            risk_score = 0.25
        
        return RiskDecisionV1(
            risk_level=risk_level,
            risk_score=risk_score,
            reasons=reasons,
            policy_references=[],
            recommended_action=recommended_action
        )
    
    def _get_fallback_decision(self) -> RiskDecisionV1:
        """
        WHY: If everything fails, return a safe default
        
        PRINCIPLE: When in doubt, ask a human (MANUAL_REVIEW)
        Never automatically approve if we're uncertain
        """
        return RiskDecisionV1(
            risk_level=RiskLevel.MEDIUM,
            risk_score=0.5,
            reasons=["Analysis failed - defaulting to manual review"],
            policy_references=[],
            recommended_action=RecommendedAction.MANUAL_REVIEW
        )


# HOW TO TEST THIS SERVICE
if __name__ == "__main__":
    from Models.TransactionInputV1 import TxType
    
    # Create a test transaction
    test_transaction = TransactionInputV1(
        step=1,
        type=TxType.PAYMENT,
        amount=5000.0,
        nameOrig="C1234567890",
        oldbalanceOrg=10000.0,
        newbalanceOrig=5000.0,
        nameDest="M0987654321",
        oldbalanceDest=2000.0,
        newbalanceDest=7000.0
    )
    
    # Initialize service
    # NOTE: First run will download the model (~15GB for Mistral-7B)
    llm_service = LLMService()
    
    # Analyze transaction
    result = llm_service.analyze_transaction(test_transaction)
    
    print("\n" + "="*60)
    print("RISK ANALYSIS RESULT")
    print("="*60)
    print(result.model_dump_json(indent=2))
```

### 4.4 Understanding Model Selection

**FREE MODELS TO CONSIDER:**

| Model | Size | Context | Best For | GPU Needed |
|-------|------|---------|----------|------------|
| **Mistral-7B-Instruct** | 7B | 8K | General tasks | 16GB+ |
| **Phi-2** | 2.7B | 2K | Small/fast tasks | 8GB+ |
| **TinyLlama** | 1.1B | 2K | Testing/CPU | 4GB+ |
| **Llama-2-7B** | 7B | 4K | General tasks | 16GB+ |

**RECOMMENDATION FOR LEARNING:**
1. Start with **TinyLlama** (fastest, runs on CPU)
2. Move to **Phi-2** once you understand the pipeline
3. Use **Mistral-7B** for production-quality results

**WHY START SMALL:**
- Faster iteration (less waiting)
- Works on modest hardware
- Same code works for larger models later
- Can test full pipeline quickly

---

## Phase 5: Building the LLM Analysis Service

### 5.1 Creating Better Prompts

Prompts are like instructions to the LLM. Good prompts = better results.

**STEP 1: Create prompts/system_V1.txt**

```text
You are a financial transaction risk analyzer. Your job is to analyze transactions and identify potential fraud or risky behavior.

RISK ASSESSMENT RUBRIC:

Risk Score Scale (0.0 to 1.0):
- 0.00 - 0.39: LOW RISK
- 0.40 - 0.69: MEDIUM RISK  
- 0.70 - 1.00: HIGH RISK

Consider these factors:
1. Transaction amount relative to account balance
2. Unusual patterns (e.g., balance doesn't match expected result)
3. Transaction type risk profile:
   - PAYMENT: Generally low risk
   - TRANSFER: Medium risk (monitor large amounts)
   - CASH_OUT: High risk (common in fraud)
   - CASH_IN: Low-medium risk
   - DEBIT: Medium risk

4. Balance consistency:
   - Does newBalance = oldBalance +/- amount?
   - Large discrepancies indicate possible fraud

5. Account behavior:
   - Is this amount unusual for this account?
   - Are balances suspiciously round numbers?

RESPONSE FORMAT:
You must respond with ONLY a JSON object (no extra text before or after) in this exact format:

{
  "risk_level": "LOW" | "MEDIUM" | "HIGH",
  "risk_score": 0.0 to 1.0,
  "reasons": [
    "Specific reason 1",
    "Specific reason 2"
  ],
  "policy_references": [],
  "recommended_action": "APPROVE" | "MANUAL_REVIEW" | "BLOCK"
}

ACTION MAPPING:
- LOW risk (0.00-0.39) → APPROVE
- MEDIUM risk (0.40-0.69) → MANUAL_REVIEW
- HIGH risk (0.70-1.00) → MANUAL_REVIEW

Be specific in your reasons. Reference actual numbers from the transaction.
```

**WHY THIS PROMPT:**
- Clear instructions (LLMs follow instructions well)
- Specific format (JSON only)
- Risk rubric (gives LLM a framework)
- Action mapping (consistent decisions)
- Examples (helps LLM understand)

**STEP 2: Create prompts/user_template_V1.txt**

```text
Analyze this financial transaction for fraud risk:

{transaction_json}

Remember:
1. Provide your analysis in JSON format only
2. Be specific in your reasons
3. Consider all the risk factors mentioned in the rubric
4. Calculate risk_score based on the severity of issues found
5. Map risk_level to recommended_action according to the rules

Provide your risk assessment now:
```

---

## Phase 6: RAG Implementation

### 6.1 What is RAG (Retrieval-Augmented Generation)?

**SIMPLE EXPLANATION:**

Imagine you're taking an open-book exam:
- **Without RAG:** You only use what you remember (LLM's training data)
- **With RAG:** You can look up relevant information in textbooks first

**RAG = Retrieval + Augmented + Generation:**
1. **Retrieval:** Find relevant documents from a database
2. **Augmented:** Add those documents to the LLM's prompt
3. **Generation:** LLM generates answer using both its knowledge AND the retrieved docs

**FOR THIS PROJECT:**
- We have **policy documents** (rules about what's risky)
- We **retrieve relevant policies** based on the transaction
- We give those policies to the LLM
- LLM makes decision **grounded in our policies**

### 6.2 How RAG Works (Step by Step)

```
1. SETUP PHASE (do once):
   ┌─────────────────────┐
   │ Policy Documents    │
   │ - fraud_rules.txt   │
   │ - limits_policy.txt │
   └──────────┬──────────┘
              │
              ▼
   ┌─────────────────────┐
   │ Split into chunks   │
   │ (paragraph-sized)   │
   └──────────┬──────────┘
              │
              ▼
   ┌─────────────────────┐
   │ Create embeddings   │ ← Convert text to vectors
   │ (using sentence-    │
   │  transformers)      │
   └──────────┬──────────┘
              │
              ▼
   ┌─────────────────────┐
   │ Store in ChromaDB   │ ← Vector database
   └─────────────────────┘

2. QUERY PHASE (do for each transaction):
   ┌─────────────────────┐
   │ Transaction arrives │
   └──────────┬──────────┘
              │
              ▼
   ┌─────────────────────┐
   │ Create query        │ ← "High value CASH_OUT transaction"
   └──────────┬──────────┘
              │
              ▼
   ┌─────────────────────┐
   │ Search ChromaDB     │ ← Find similar policy chunks
   │ (similarity search) │
   └──────────┬──────────┘
              │
              ▼
   ┌─────────────────────┐
   │ Get top 3-5 chunks  │ ← Most relevant policies
   └──────────┬──────────┘
              │
              ▼
   ┌─────────────────────┐
   │ Add to LLM prompt   │ ← Context-enhanced prompt
   └──────────┬──────────┘
              │
              ▼
   ┌─────────────────────┐
   │ LLM generates       │ ← Decision based on policies
   │ risk assessment     │
   └─────────────────────┘
```

### 6.3 Creating Policy Documents

**STEP 1: Create policies/fraud_policies.txt**

```text
# Financial Transaction Risk Policies

## Policy 001: Cash-Out Transaction Limits

CASH_OUT transactions over $200,000 must be flagged for manual review.
CASH_OUT transactions over $500,000 must be blocked immediately.

Reasoning: Cash-out transactions are frequently used in money laundering
and fraud schemes. Large amounts exiting the system require scrutiny.

## Policy 002: Balance Verification

All transactions must maintain balance consistency:
- For outgoing transactions: newBalance should equal oldBalance minus amount
- For incoming transactions: newBalance should equal oldBalance plus amount
- Tolerance: $0.01 for rounding errors

Violations indicate:
- Data corruption
- Manual balance manipulation
- Fraudulent activity

## Policy 003: Payment Transaction Limits

PAYMENT transactions are generally low risk, but:
- Amounts over $50,000 should trigger manual review
- Amounts over $100,000 are unusual and require verification

## Policy 004: Transfer Risk Assessment

TRANSFER transactions require enhanced monitoring:
- Transfers to new accounts (< 30 days old) are high risk
- Transfers over $75,000 require manual review
- Multiple transfers to the same destination in short time frame indicate possible fraud

## Policy 005: Debit Transaction Monitoring

DEBIT transactions over $50,000 should be reviewed.
DEBIT transactions over $100,000 must be blocked pending verification.

## Policy 006: Account Balance Patterns

Suspicious balance patterns:
- Balances that are exact round numbers (e.g., $1,000,000.00) may indicate synthetic accounts
- Negative balances should not occur in this system
- Balances significantly higher than transaction amounts may indicate dormant account activation

## Policy 007: Velocity Checks (Future Implementation)

Monitor transaction velocity:
- More than 5 transactions from the same origin account in 1 hour
- Total outgoing amount exceeding $100,000 in 24 hours
- Rapid succession of CASH_OUT transactions

These patterns suggest automated fraud or account compromise.
```

**WHY CREATE POLICIES:**
- Gives LLM specific rules to follow
- Makes decisions auditable ("Which policy was violated?")
- Easy to update (just edit the text file)
- Grounds AI decisions in business rules

### 6.4 Implementing RAG Service

**STEP 2: Create services/rag_service.py**

```python
"""
rag_service.py

PURPOSE: Implement Retrieval-Augmented Generation for policy-grounded decisions

LEARNING POINTS:
- Vector embeddings and similarity search
- ChromaDB for vector storage
- Combining retrieved context with LLM prompts
- Document chunking strategies

WHY RAG:
- LLMs can't know your specific policies
- RAG lets you "teach" the LLM your rules
- Keeps policies separate from code
- Makes AI decisions traceable to specific policies
"""

from typing import List, Dict, Any
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from pathlib import Path
import re

from Models.TransactionInputV1 import TransactionInputV1


class RAGService:
    """
    Service for retrieving relevant policy documents
    
    WORKFLOW:
    1. Load policy documents
    2. Split into chunks
    3. Create embeddings
    4. Store in vector database
    5. For each transaction, retrieve relevant policies
    """
    
    def __init__(
        self,
        policies_dir: str = "policies",
        collection_name: str = "financial_policies",
        embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    ):
        """
        Initialize RAG service
        
        Args:
            policies_dir: Where policy documents are stored
            collection_name: Name for the ChromaDB collection
            embedding_model: Which sentence-transformer model to use
        
        WHY sentence-transformers:
        - Creates embeddings (vector representations of text)
        - all-MiniLM-L6-v2: Fast, small, good quality
        - Converts text to 384-dimensional vectors
        """
        print("📚 Initializing RAG service...")
        
        self.policies_dir = Path(policies_dir)
        
        # WHY SentenceTransformer: Converts text to vectors
        # Vectors allow us to measure semantic similarity
        # "CASH_OUT transaction" is similar to "cash withdrawal" in vector space
        print(f"Loading embedding model: {embedding_model}")
        self.embedding_model = SentenceTransformer(embedding_model)
        
        # WHY ChromaDB: Lightweight vector database
        # - Stores vectors and metadata
        # - Fast similarity search
        # - Runs locally (no cloud needed)
        self.chroma_client = chromadb.Client(Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=".chromadb"  # Save to disk
        ))
        
        # WHY collection: Like a table in a database
        # Each collection stores related documents
        self.collection = self.chroma_client.get_or_create_collection(
            name=collection_name,
            metadata={"description": "Financial transaction policies"}
        )
        
        # Load and index policies
        self._load_policies()
        
        print("✅ RAG service initialized")
    
    def _load_policies(self):
        """
        Load policy documents and index them
        
        PROCESS:
        1. Read policy files
        2. Split into chunks
        3. Create embeddings
        4. Store in ChromaDB
        """
        print("📄 Loading policy documents...")
        
        # Check if already loaded
        if self.collection.count() > 0:
            print(f"  ✅ Found {self.collection.count()} existing policy chunks")
            return
        
        # Find all .txt files in policies directory
        policy_files = list(self.policies_dir.glob("*.txt"))
        
        if not policy_files:
            print("  ⚠️  No policy files found - RAG will not be used")
            return
        
        all_chunks = []
        all_ids = []
        all_metadatas = []
        
        for policy_file in policy_files:
            print(f"  Processing: {policy_file.name}")
            
            # Read file
            content = policy_file.read_text()
            
            # Split into chunks
            chunks = self._chunk_document(content, policy_file.name)
            
            # Add to collection
            for i, chunk in enumerate(chunks):
                chunk_id = f"{policy_file.stem}_chunk_{i}"
                all_chunks.append(chunk)
                all_ids.append(chunk_id)
                all_metadatas.append({
                    "source": policy_file.name,
                    "chunk_index": i
                })
        
        if all_chunks:
            # WHY batch add: More efficient than adding one at a time
            self.collection.add(
                documents=all_chunks,
                ids=all_ids,
                metadatas=all_metadatas
            )
            
            print(f"  ✅ Indexed {len(all_chunks)} policy chunks")
    
    def _chunk_document(self, content: str, filename: str) -> List[str]:
        """
        Split a document into chunks
        
        WHY CHUNK:
        - LLMs have limited context windows
        - Smaller chunks = more precise retrieval
        - Each chunk should be a complete idea
        
        STRATEGY: Split on policy sections (## headers)
        Fall back to paragraph splitting if no headers
        """
        # Try to split on policy headers (## Policy XXX:)
        policy_pattern = r'##\s+Policy\s+\d+:.*?(?=##\s+Policy\s+\d+:|$)'
        policy_chunks = re.findall(policy_pattern, content, re.DOTALL)
        
        if policy_chunks:
            # Clean up chunks
            cleaned = [chunk.strip() for chunk in policy_chunks if chunk.strip()]
            print(f"    Split into {len(cleaned)} policy sections")
            return cleaned
        
        # Fall back to paragraph splitting
        paragraphs = content.split('\n\n')
        chunks = [p.strip() for p in paragraphs if p.strip() and len(p) > 50]
        print(f"    Split into {len(chunks)} paragraphs")
        return chunks
    
    def retrieve_relevant_policies(
        self,
        transaction: TransactionInputV1,
        top_k: int = 3
    ) -> List[Dict[str, Any]]:
        """
        Retrieve policies relevant to a transaction
        
        WHY: Don't send ALL policies to LLM (too much context)
        Only send the most relevant ones
        
        PROCESS:
        1. Create a query describing the transaction
        2. Search for similar policy chunks
        3. Return top K most relevant
        
        Args:
            transaction: The transaction to analyze
            top_k: How many policy chunks to retrieve
            
        Returns:
            List of relevant policy chunks with metadata
        """
        # STEP 1: Create search query
        # WHY good query: Better retrieval
        query = self._create_query(transaction)
        
        print(f"🔍 Searching policies for: {query}")
        
        # STEP 2: Search ChromaDB
        # WHY n_results=top_k: Get most similar chunks
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k
        )
        
        # STEP 3: Format results
        if not results or not results['documents']:
            print("  ⚠️  No relevant policies found")
            return []
        
        # WHY [0]: query_texts is a list, we queried with one item
        documents = results['documents'][0]
        metadatas = results['metadatas'][0]
        distances = results['distances'][0]
        
        # Format for return
        retrieved = []
        for doc, meta, dist in zip(documents, metadatas, distances):
            retrieved.append({
                'content': doc,
                'metadata': meta,
                'similarity_score': 1 - dist  # Convert distance to similarity
            })
            
            print(f"  ✅ Retrieved from {meta['source']} "
                  f"(similarity: {retrieved[-1]['similarity_score']:.3f})")
        
        return retrieved
    
    def _create_query(self, transaction: TransactionInputV1) -> str:
        """
        Create a search query from a transaction
        
        WHY: The query determines what policies we retrieve
        Good query = good retrieval = better LLM decisions
        
        STRATEGY: Describe the transaction in natural language
        Emphasize key risk factors
        """
        query_parts = []
        
        # Transaction type
        query_parts.append(f"{transaction.type.value} transaction")
        
        # Amount (categorize)
        if transaction.amount > 100000:
            query_parts.append("very large amount")
        elif transaction.amount > 50000:
            query_parts.append("large amount")
        elif transaction.amount > 10000:
            query_parts.append("moderate amount")
        
        # Add amount specifically
        query_parts.append(f"${transaction.amount:,.2f}")
        
        # Balance considerations
        if transaction.oldbalanceOrg > 0:
            ratio = transaction.amount / transaction.oldbalanceOrg
            if ratio > 0.5:
                query_parts.append("significant portion of balance")
        
        # Balance consistency check
        expected_new = transaction.oldbalanceOrg - transaction.amount
        if abs(transaction.newbalanceOrig - expected_new) > 0.01:
            query_parts.append("balance mismatch")
        
        query = " ".join(query_parts)
        return query
    
    def format_context_for_llm(
        self,
        retrieved_policies: List[Dict[str, Any]]
    ) -> str:
        """
        Format retrieved policies for inclusion in LLM prompt
        
        WHY: LLM needs context in a clear, structured format
        """
        if not retrieved_policies:
            return ""
        
        context_parts = ["RELEVANT POLICIES:\n"]
        
        for i, policy in enumerate(retrieved_policies, 1):
            context_parts.append(f"\n[Policy {i}]")
            context_parts.append(policy['content'])
            context_parts.append("")  # Blank line
        
        context_parts.append(
            "\nConsider these policies in your risk assessment. "
            "Reference specific policy numbers in your 'policy_references' field."
        )
        
        return "\n".join(context_parts)


# HOW TO USE RAG SERVICE
if __name__ == "__main__":
    from Models.TransactionInputV1 import TxType
    
    # Initialize RAG service
    # NOTE: First run will download the embedding model
    rag_service = RAGService()
    
    # Test transaction
    transaction = TransactionInputV1(
        step=1,
        type=TxType.CASH_OUT,
        amount=250000.0,  # Large amount
        nameOrig="C1234567890",
        oldbalanceOrg=500000.0,
        newbalanceOrig=250000.0,
        nameDest="M0987654321",
        oldbalanceDest=0.0,
        newbalanceDest=250000.0
    )
    
    # Retrieve relevant policies
    policies = rag_service.retrieve_relevant_policies(transaction, top_k=3)
    
    print("\n" + "="*60)
    print("RETRIEVED POLICIES")
    print("="*60)
    
    for i, policy in enumerate(policies, 1):
        print(f"\nPolicy {i}:")
        print(f"Source: {policy['metadata']['source']}")
        print(f"Similarity: {policy['similarity_score']:.3f}")
        print(f"Content:\n{policy['content'][:200]}...")
    
    # Format for LLM
    context = rag_service.format_context_for_llm(policies)
    print("\n" + "="*60)
    print("FORMATTED CONTEXT FOR LLM")
    print("="*60)
    print(context[:500] + "...")
```

---

## Phase 7: Business Rules Engine

### 7.1 Why Business Rules?

**THE PROBLEM:**
- LLMs are probabilistic (not 100% reliable)
- Regulations require deterministic decisions for certain cases
- "Block all transactions over $500K" must ALWAYS happen

**THE SOLUTION:**
- Business rules have final authority
- LLM provides analysis
- Rules override LLM when necessary

**ANALOGY:**
- LLM = Expert advisor
- Rules = Company policy
- If advisor says "approve" but policy says "block", policy wins

### 7.2 Implementing the Rules Engine

**STEP 1: Update rules/rules_catalog.v1.yaml**

Make sure this file has your business rules:

```yaml
# rules_catalog.v1.yaml
rules:
  - id: RULE-001
    severity: BLOCK
    name: "Extreme Cash-Out Block"
    description: "Block CASH_OUT transactions over 500,000"
    condition:
      field: "type"
      operator: "eq"
      value: "CASH_OUT"
      and:
        field: "amount"
        operator: "gt"
        value: 500000
    reason: "CASH_OUT transactions over $500,000 are blocked per policy"
    
  - id: RULE-002
    severity: MANUAL_REVIEW
    name: "Large Cash-Out Review"
    description: "Flag CASH_OUT transactions over 200,000 for review"
    condition:
      field: "type"
      operator: "eq"
      value: "CASH_OUT"
      and:
        field: "amount"
        operator: "gt"
        value: 200000
    reason: "CASH_OUT transactions over $200,000 require manual review"
    
  # ... more rules
```

**STEP 2: Create services/rules_engine.py**

```python
"""
rules_engine.py

PURPOSE: Apply deterministic business rules that override LLM decisions

LEARNING POINTS:
- Rule-based systems vs ML systems
- Configuration-driven logic
- Precedence and override patterns
- YAML configuration loading

WHY RULES ENGINE:
- Compliance requires deterministic decisions
- Some patterns MUST trigger specific actions
- Rules provide accountability ("Why was this blocked? Rule XYZ")
- Separate business logic from AI logic
"""

import yaml
from pathlib import Path
from typing import List, Dict, Any, Optional

from Models.TransactionInputV1 import TransactionInputV1
from Models.RiskDecisionV1 import RiskDecisionV1, RiskLevel, RecommendedAction


class RulesEngine:
    """
    Applies business rules to transactions
    
    PRECEDENCE ORDER:
    1. BLOCK rules (highest priority)
    2. MANUAL_REVIEW rules
    3. LLM decision (lowest priority)
    
    WHY THIS ORDER: Safety first
    - If ANY rule says BLOCK, we block
    - If any rule says MANUAL_REVIEW (and none say BLOCK), we review
    - Only if no rules trigger do we trust LLM's decision
    """
    
    def __init__(
        self,
        rules_file: str = "rules/rules_catalog.v1.yaml",
        thresholds_file: str = "rules/thresholds.v1.yaml"
    ):
        """
        Initialize rules engine
        
        WHY YAML: Easy for non-programmers to edit
        Business users can modify rules without touching code
        """
        print("⚙️  Loading business rules...")
        
        self.rules_file = Path(rules_file)
        self.thresholds_file = Path(thresholds_file)
        
        # Load rules
        self.rules = self._load_rules()
        self.thresholds = self._load_thresholds()
        
        print(f"  ✅ Loaded {len(self.rules)} rules")
    
    def _load_rules(self) -> List[Dict[str, Any]]:
        """
        Load rules from YAML
        
        WHY: Separates business logic from code
        Rules can be updated without deploying new code
        """
        if not self.rules_file.exists():
            print(f"  ⚠️  Rules file not found: {self.rules_file}")
            return []
        
        with open(self.rules_file, 'r') as f:
            data = yaml.safe_load(f)
        
        return data.get('rules', [])
    
    def _load_thresholds(self) -> Dict[str, Any]:
        """
        Load threshold values
        
        WHY: Magic numbers (like 500000) should be configurable
        Makes it easy to adjust thresholds based on business needs
        """
        if not self.thresholds_file.exists():
            print(f"  ⚠️  Thresholds file not found: {self.thresholds_file}")
            return {}
        
        with open(self.thresholds_file, 'r') as f:
            return yaml.safe_load(f)
    
    def apply_rules(
        self,
        transaction: TransactionInputV1,
        llm_decision: RiskDecisionV1
    ) -> tuple[RiskDecisionV1, List[str]]:
        """
        Apply business rules and override LLM decision if necessary
        
        PROCESS:
        1. Check all rules against transaction
        2. Collect triggered rules
        3. Apply highest-priority override
        4. Return modified decision + triggered rule IDs
        
        Args:
            transaction: The transaction being analyzed
            llm_decision: The LLM's initial decision
            
        Returns:
            (final_decision, triggered_rule_ids)
        """
        triggered_rules = []
        highest_severity = None
        override_decision = None
        
        # STEP 1: Check each rule
        for rule in self.rules:
            if self._evaluate_rule(rule, transaction):
                triggered_rules.append(rule['id'])
                
                # STEP 2: Track highest severity
                severity = rule.get('severity', 'MANUAL_REVIEW')
                
                if severity == 'BLOCK':
                    highest_severity = 'BLOCK'
                    override_decision = self._create_override_decision(
                        rule, RiskLevel.HIGH, RecommendedAction.BLOCK
                    )
                    # WHY break: BLOCK is highest priority, no need to check more
                    break
                    
                elif severity == 'MANUAL_REVIEW' and highest_severity != 'BLOCK':
                    highest_severity = 'MANUAL_REVIEW'
                    override_decision = self._create_override_decision(
                        rule, RiskLevel.MEDIUM, RecommendedAction.MANUAL_REVIEW
                    )
        
        # STEP 3: Return decision
        if override_decision:
            print(f"  🚨 Rules override: {highest_severity}")
            print(f"  📋 Triggered rules: {triggered_rules}")
            return override_decision, triggered_rules
        else:
            # No rules triggered, use LLM decision
            return llm_decision, triggered_rules
    
    def _evaluate_rule(
        self,
        rule: Dict[str, Any],
        transaction: TransactionInputV1
    ) -> bool:
        """
        Check if a rule's condition matches the transaction
        
        WHY: Each rule has conditions that must be met
        Only trigger the rule if ALL conditions are true
        
        EXAMPLE:
        Rule: "CASH_OUT over 200,000"
        Conditions: type == "CASH_OUT" AND amount > 200000
        """
        condition = rule.get('condition', {})
        
        # Simple condition evaluation
        # WHY getattr: Dynamically access transaction fields
        # transaction.type vs transaction.amount vs transaction.step
        field = condition.get('field')
        operator = condition.get('operator')
        value = condition.get('value')
        
        if not all([field, operator, value]):
            return False
        
        # Get transaction field value
        trans_value = getattr(transaction, field, None)
        
        # WHY .value: Enums need .value to get string representation
        if hasattr(trans_value, 'value'):
            trans_value = trans_value.value
        
        # Evaluate operator
        result = self._evaluate_operator(trans_value, operator, value)
        
        # Check AND condition if present
        if result and 'and' in condition:
            and_cond = condition['and']
            and_field = and_cond.get('field')
            and_op = and_cond.get('operator')
            and_value = and_cond.get('value')
            
            and_trans_value = getattr(transaction, and_field, None)
            result = result and self._evaluate_operator(
                and_trans_value, and_op, and_value
            )
        
        return result
    
    def _evaluate_operator(self, left: Any, operator: str, right: Any) -> bool:
        """
        Evaluate a comparison
        
        WHY: Need to support different operators
        - eq: equal (==)
        - gt: greater than (>)
        - lt: less than (=)
        - lte: less than or equal (<=)
        """
        if operator == 'eq':
            return left == right
        elif operator == 'gt':
            return left > right
        elif operator == 'lt':
            return left < right
        elif operator == 'gte':
            return left >= right
        elif operator == 'lte':
            return left <= right
        else:
            return False
    
    def _create_override_decision(
        self,
        rule: Dict[str, Any],
        risk_level: RiskLevel,
        action: RecommendedAction
    ) -> RiskDecisionV1:
        """
        Create a decision based on a triggered rule
        
        WHY: When a rule fires, we create a new decision that explains
        the rule that was triggered
        """
        # Map risk level to score
        score_map = {
            RiskLevel.LOW: 0.25,
            RiskLevel.MEDIUM: 0.55,
            RiskLevel.HIGH: 0.85
        }
        
        return RiskDecisionV1(
            risk_level=risk_level,
            risk_score=score_map[risk_level],
            reasons=[
                rule.get('reason', 'Business rule triggered'),
                f"Rule {rule['id']} ({rule.get('name', 'Unnamed')})"
            ],
            policy_references=[rule['id']],
            recommended_action=action
        )


# HOW TO TEST
if __name__ == "__main__":
    from Models.TransactionInputV1 import TxType
    
    # Initialize engine
    engine = RulesEngine()
    
    # Test transaction that should trigger BLOCK rule
    high_risk_transaction = TransactionInputV1(
        step=1,
        type=TxType.CASH_OUT,
        amount=600000.0,  # Over 500K limit
        nameOrig="C1234567890",
        oldbalanceOrg=800000.0,
        newbalanceOrig=200000.0,
        nameDest="M0987654321",
        oldbalanceDest=0.0,
        newbalanceDest=600000.0
    )
    
    # Simulated LLM decision (says APPROVE)
    llm_decision = RiskDecisionV1(
        risk_level=RiskLevel.LOW,
        risk_score=0.3,
        reasons=["Transaction appears normal"],
        recommended_action=RecommendedAction.APPROVE
    )
    
    # Apply rules
    final_decision, triggered = engine.apply_rules(
        high_risk_transaction,
        llm_decision
    )
    
    print("\n" + "="*60)
    print("RULES ENGINE TEST")
    print("="*60)
    print(f"\nLLM said: {llm_decision.recommended_action}")
    print(f"Rules said: {final_decision.recommended_action}")
    print(f"Triggered rules: {triggered}")
    print(f"\nFinal decision:\n{final_decision.model_dump_json(indent=2)}")
```

---

## Phase 8: FastAPI REST API

### 8.1 What is FastAPI and Why Use It?

**FastAPI** is a modern Python framework for building APIs. Think of it as the interface between your AI system and the outside world.

**WHY FASTAPI:**
1. **Automatic documentation:** Creates interactive API docs automatically
2. **Type safety:** Uses Pydantic (which you already know!)
3. **Fast:** One of the fastest Python frameworks
4. **Easy to learn:** Clean, intuitive syntax
5. **Async support:** Handle multiple requests concurrently

**WHAT IS AN API:**
```
CLIENT (Web App, Mobile App, etc.)
    ↓
  REQUEST: POST /analyze-transaction
  BODY: {"step": 1, "type": "PAYMENT", ...}
    ↓
YOUR API (FastAPI)
    ↓
  PROCESSING: LLM → RAG → Rules → Decision
    ↓
  RESPONSE: {"risk_level": "LOW", "risk_score": 0.25, ...}
    ↓
CLIENT uses the response
```

### 8.2 Understanding APIs and REST

**What is an API?**
An API (Application Programming Interface) is like a restaurant menu:

- Menu = API documentation (what you can order)
- Order = HTTP request (what you want)
- Food = Response (what you get back)

**What is REST?**
REST is a style of API that uses standard HTTP methods:

- GET = Retrieve data (like reading a menu)
- POST = Send data (like placing an order)
- PUT = Update data
- DELETE = Remove data

**Why FastAPI?**

- Automatic documentation - Creates interactive docs at /docs
- Type safety - Uses Pydantic (you already know this!)
- Modern - Async support, great performance
- Easy to learn - Clean, intuitive code

### 8.3 API Architecture

**CLIENT (Web/Mobile App, Python script, curl, etc.)**
    ↓
    HTTP POST /analyze-transaction
    Content-Type: application/json
    Body: {
        "step": 1,
        "type": "PAYMENT",
        "amount": 5000.0,
        ...
    }
    ↓
**FastAPI SERVER (Your Code)**
    ↓
    1. Validate input (Pydantic automatic)
    2. Retrieve policies (RAG Service)
    3. Analyze with LLM (LLM Service)
    4. Apply rules (Rules Engine)
    5. Create audit record
    6. Return decision
    ↓
    HTTP 200 OK
    Content-Type: application/json
    Body: {
        "risk_level": "MEDIUM",
        "risk_score": 0.55,
        "reasons": [...],
        "recommended_action": "MANUAL_REVIEW"
    }
    ↓
**CLIENT (Receives and uses the decision)**

### 8.4 Creating the API

**STEP 1: Create api/main.py**

```python
"""
main.py

PURPOSE: REST API endpoint for transaction risk analysis

LEARNING POINTS:
- FastAPI basics
- Async programming
- Request/response handling
- Error handling in APIs
- Logging and monitoring

WHY API:
- Makes the system accessible to other applications
- Provides a clean interface
- Enables integration with existing systems
- Supports multiple clients (web, mobile, etc.)
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uuid
import time
from datetime import datetime
from typing import Optional
import logging

from Models.TransactionInputV1 import TransactionInputV1
from Models.RiskDecisionV1 import RiskDecisionV1
from Models.AuditRecordV1 import (
    AuditRecordV1,
    InputSummaryV1,
    ModelInfoV1,
    MetricsV1,
    hash_identifier
)
from services.llm_service import LLMService
from services.rag_service import RAGService
from services.rules_engine import RulesEngine

# WHY logging: Track what's happening, debug issues
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# WHY FastAPI instance: This is your application
app = FastAPI(
    title="Financial Risk Analyzer API",
    description="AI-powered transaction risk analysis with RAG and business rules",
    version="1.0.0"
)

# WHY CORS: Allow web browsers to call your API
# Without this, JavaScript from other domains can't access your API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global service instances
# WHY global: Load models once, reuse for all requests (efficient)
llm_service: Optional[LLMService] = None
rag_service: Optional[RAGService] = None
rules_engine: Optional[RulesEngine] = None


@app.on_event("startup")
async def startup_event():
    """
    Initialize services when API starts
    
    WHY startup event: Load heavy models once at startup
    Don't load for every request (too slow)
    """
    global llm_service, rag_service, rules_engine
    
    logger.info("🚀 Starting Financial Risk Analyzer API...")
    
    try:
        # Initialize services
        # NOTE: This might take a minute on first run (downloading models)
        logger.info("Loading LLM service...")
        llm_service = LLMService()
        
        logger.info("Loading RAG service...")
        rag_service = RAGService()
        
        logger.info("Loading rules engine...")
        rules_engine = RulesEngine()
        
        logger.info("✅ All services loaded successfully")
        
    except Exception as e:
        logger.error(f"❌ Error loading services: {e}")
        raise


@app.get("/")
async def root():
    """
    Health check endpoint
    
    WHY: Clients can check if API is running
    Load balancers use this to monitor health
    """
    return {
        "service": "Financial Risk Analyzer",
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    """
    Detailed health check
    
    WHY: Monitor service status
    Check if all components are loaded
    """
    return {
        "status": "healthy",
        "llm_loaded": llm_service is not None,
        "rag_loaded": rag_service is not None,
        "rules_loaded": rules_engine is not None,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post(
    "/analyze-transaction",
    response_model=RiskDecisionV1,
    responses={
        200: {"description": "Risk analysis completed successfully"},
        400: {"description": "Invalid transaction data"},
        500: {"description": "Internal server error"}
    }
)
async def analyze_transaction(
    transaction: TransactionInputV1,
    request: Request
) -> RiskDecisionV1:
    """
    Analyze a financial transaction for fraud risk
    
    PROCESS:
    1. Validate input (automatic via Pydantic)
    2. Retrieve relevant policies (RAG)
    3. Analyze with LLM
    4. Apply business rules
    5. Create audit record
    6. Return decision
    
    WHY async: Can handle multiple requests concurrently
    While waiting for LLM, can process other requests
    
    Args:
        transaction: The transaction to analyze
        request: FastAPI request object (for metadata)
        
    Returns:
        RiskDecisionV1: The risk assessment
        
    Raises:
        HTTPException: If validation fails or analysis errors occur
    """
    # Generate unique request ID
    request_id = f"req_{uuid.uuid4().hex[:12]}"
    start_time = time.time()
    
    logger.info(f"📥 [{request_id}] Analyzing transaction")
    logger.info(f"    Type: {transaction.type}, Amount: ${transaction.amount:,.2f}")
    
    try:
        # STEP 1: RAG - Retrieve relevant policies
        logger.info(f"📚 [{request_id}] Retrieving policies...")
        retrieved_policies = rag_service.retrieve_relevant_policies(
            transaction,
            top_k=3
        )
        
        # Format policies for LLM
        policy_context = rag_service.format_context_for_llm(retrieved_policies)
        
        # STEP 2: LLM - Analyze transaction
        logger.info(f"🤖 [{request_id}] Analyzing with LLM...")
        llm_decision = llm_service.analyze_transaction(transaction)
        
        logger.info(f"    LLM Decision: {llm_decision.risk_level} "
                   f"({llm_decision.risk_score:.2f})")
        
        # STEP 3: Rules - Apply business rules
        logger.info(f"⚙️  [{request_id}] Applying business rules...")
        final_decision, triggered_rules = rules_engine.apply_rules(
            transaction,
            llm_decision
        )
        
        if triggered_rules:
            logger.info(f"    Rules triggered: {triggered_rules}")
            logger.info(f"    Final Decision: {final_decision.recommended_action.value}")
        
        # STEP 4: Create audit record
        elapsed_ms = (time.time() - start_time) * 1000
        
        audit_record = AuditRecordV1(
            request_id=request_id,
            input_summary=InputSummaryV1(
                step=transaction.step,
                type=transaction.type.value,
                amount=transaction.amount,
                nameOrig_hash=hash_identifier(transaction.nameOrig),
                nameDest_hash=hash_identifier(transaction.nameDest),
                oldbalanceOrg=transaction.oldbalanceOrg,
                newbalanceOrig=transaction.newbalanceOrig,
                oldbalanceDest=transaction.oldbalanceDest,
                newbalanceDest=transaction.newbalanceDest
            ),
            model_info=ModelInfoV1(
                provider="huggingface",
                model_name=llm_service.model_name if llm_service else "unknown"
            ),
            prompt_version="v1",
            retrieval_context=[
                {
                    "content": p['content'][:200] + "...",
                    "similarity_score": p['similarity_score'],
                    "source": p['metadata'].get('source', 'unknown')
                }
                for p in retrieved_policies
            ],
            llm_raw_output=llm_decision,
            rules_triggered=triggered_rules,
            final_output=final_decision,
            metrics=MetricsV1(
                latency_ms=elapsed_ms,
                tokens_used=None,
                estimated_cost_usd=0.0
            )
        )
        
        logger.info(f"✅ [{request_id}] Analysis complete in {elapsed_ms:.0f}ms")
        
        return final_decision
        
    except Exception as e:
        logger.error(f"❌ [{request_id}] Error during analysis: {e}")
        raise HTTPException(
            status_code=500,
            detail={
                "error": "Analysis failed",
                "message": str(e),
                "request_id": request_id
            }
        )
```

**STEP 2: Start the API server**
```bash
# From your project root directory
python api/main.py

# Or using uvicorn directly:
uvicorn api.main:app --reload
```

**STEP 3: Test the API**

Create `tests/test_api_manual.py` for manual testing (see Phase 9 for details).

### 8.5 Using the Interactive API Documentation

FastAPI automatically generates interactive documentation!
Access it at: http://localhost:8000/docs

**What you can do:**
- See all endpoints
- View request/response schemas
- Try out endpoints directly in browser
- See example requests/responses

**Try it:**
1. Open http://localhost:8000/docs
2. Click on /analyze-transaction
3. Click "Try it out"
4. Modify the example JSON
5. Click "Execute"
6. See the response!

---

## Phase 9: Testing & Validation

### 9.1 Why Testing Matters
The Testing Pyramid:
        /\
       /  \      Few: End-to-End Tests
      /    \     (Full system integration)
     /------\
    /        \   More: Integration Tests
   /          \  (Components working together)
  /------------\
 /              \ Many: Unit Tests
/________________\ (Individual functions)
Why Test:

Catch bugs early - Before they reach users
Confidence - Know your changes don't break things
Documentation - Tests show how code should work
Refactoring - Change code safely
Learning - Writing tests helps you understand your code

### 9.2 Unit Testing with Pytest

**STEP 1: Create tests/test_models.py**

```python
"""
Unit Tests for Pydantic Models

PURPOSE: Test that validation works correctly
WHY: Ensures data integrity at the API boundary

LEARNING: Unit tests test ONE thing at a time
"""

import pytest
from pydantic import ValidationError

from Models.TransactionInputV1 import TransactionInputV1, TxType
from Models.RiskDecisionV1 import RiskDecisionV1, RiskLevel, RecommendedAction


class TestTransactionInputV1:
    """Test suite for TransactionInputV1 model"""
    
    def test_valid_transaction(self):
        """Test creating a valid transaction"""
        # ARRANGE: Set up test data
        transaction = TransactionInputV1(
            step=1,
            type=TxType.PAYMENT,
            amount=1000.0,
            nameOrig="C123456789",
            oldbalanceOrg=5000.0,
            newbalanceOrig=4000.0,
            nameDest="M987654321",
            oldbalanceDest=2000.0,
            newbalanceDest=3000.0
        )
        
        # ASSERT: Check results
        assert transaction.amount == 1000.0
        assert transaction.type == TxType.PAYMENT
        assert transaction.step == 1
    
    def test_negative_amount_fails(self):
        """Test that negative amounts are rejected"""
        # WHY: Negative amounts don't make sense for transactions
        with pytest.raises(ValidationError) as exc_info:
            TransactionInputV1(
                step=1,
                type=TxType.PAYMENT,
                amount=-100.0,  # Invalid!
                nameOrig="C123",
                oldbalanceOrg=5000.0,
                newbalanceOrig=4000.0,
                nameDest="M456",
                oldbalanceDest=2000.0,
                newbalanceDest=3000.0
            )
        
        # Check that error message mentions amount
        assert "amount" in str(exc_info.value).lower()
    
    def test_zero_step_fails(self):
        """Test that step must be >= 1"""
        with pytest.raises(ValidationError):
            TransactionInputV1(
                step=0,  # Invalid!
                type=TxType.PAYMENT,
                amount=100.0,
                nameOrig="C123",
                oldbalanceOrg=5000.0,
                newbalanceOrig=4900.0,
                nameDest="M456",
                oldbalanceDest=0.0,
                newbalanceDest=100.0
            )
    
    def test_negative_balance_fails(self):
        """Test that balances can't be negative"""
        with pytest.raises(ValidationError):
            TransactionInputV1(
                step=1,
                type=TxType.PAYMENT,
                amount=100.0,
                nameOrig="C123",
                oldbalanceOrg=-100.0,  # Invalid!
                newbalanceOrig=0.0,
                nameDest="M456",
                oldbalanceDest=0.0,
                newbalanceDest=100.0
            )
    
    def test_empty_name_fails(self):
        """Test that account names can't be empty"""
        with pytest.raises(ValidationError):
            TransactionInputV1(
                step=1,
                type=TxType.PAYMENT,
                amount=100.0,
                nameOrig="",  # Invalid!
                oldbalanceOrg=1000.0,
                newbalanceOrig=900.0,
                nameDest="M456",
                oldbalanceDest=0.0,
                newbalanceDest=100.0
            )
    
    def test_invalid_transaction_type_fails(self):
        """Test that only valid transaction types are accepted"""
        with pytest.raises(ValidationError):
            TransactionInputV1(
                step=1,
                type="INVALID_TYPE",  # Invalid!
                amount=100.0,
                nameOrig="C123",
                oldbalanceOrg=1000.0,
                newbalanceOrig=900.0,
                nameDest="M456",
                oldbalanceDest=0.0,
                newbalanceDest=100.0
            )


class TestRiskDecisionV1:
    """Test suite for RiskDecisionV1 model"""
    
    def test_valid_risk_decision(self):
        """Test creating a valid risk decision"""
        decision = RiskDecisionV1(
            risk_level=RiskLevel.MEDIUM,
            risk_score=0.55,
            reasons=["Transaction amount higher than average"],
            policy_references=["POLICY-001"],
            recommended_action=RecommendedAction.MANUAL_REVIEW
        )
        
        assert decision.risk_level == RiskLevel.MEDIUM
        assert decision.risk_score == 0.55
        assert len(decision.reasons) == 1
    
    def test_risk_score_out_of_range_fails(self):
        """Test that risk_score must be 0.0 to 1.0"""
        # Test score > 1.0
        with pytest.raises(ValidationError):
            RiskDecisionV1(
                risk_level=RiskLevel.HIGH,
                risk_score=1.5,  # Invalid!
                reasons=["Test"],
                recommended_action=RecommendedAction.BLOCK
            )
        
        # Test score < 0.0
        with pytest.raises(ValidationError):
            RiskDecisionV1(
                risk_level=RiskLevel.LOW,
                risk_score=-0.1,  # Invalid!
                reasons=["Test"],
                recommended_action=RecommendedAction.APPROVE
            )
    
    def test_empty_reasons_fails(self):
        """Test that at least one reason is required"""
        with pytest.raises(ValidationError):
            RiskDecisionV1(
                risk_level=RiskLevel.LOW,
                risk_score=0.2,
                reasons=[],  # Invalid! Must have at least 1
                recommended_action=RecommendedAction.APPROVE
            )
    
    def test_too_many_reasons_fails(self):
        """Test that maximum 6 reasons are allowed"""
        with pytest.raises(ValidationError):
            RiskDecisionV1(
                risk_level=RiskLevel.HIGH,
                risk_score=0.9,
                reasons=[f"Reason {i}" for i in range(10)],  # Invalid! Max 6
                recommended_action=RecommendedAction.BLOCK
            )
    
    def test_policy_references_optional(self):
        """Test that policy_references is optional"""
        decision = RiskDecisionV1(
            risk_level=RiskLevel.LOW,
            risk_score=0.2,
            reasons=["Normal transaction"],
            # policy_references not provided
            recommended_action=RecommendedAction.APPROVE
        )
        
        assert decision.policy_references == []  # Should default to empty list


# How to run these tests:
# pytest tests/test_models.py -v
```

**STEP 2: Create tests/test_rules_engine.py**

```python
"""
Unit Tests for Rules Engine

PURPOSE: Test business rules logic
WHY: Rules must be 100% reliable (compliance!)
"""

import pytest
from Models.TransactionInputV1 import TransactionInputV1, TxType
from Models.RiskDecisionV1 import RiskDecisionV1, RiskLevel, RecommendedAction
from services.rules_engine import RulesEngine


class TestRulesEngine:
    """Test suite for business rules"""
    
    @pytest.fixture
    def engine(self):
        """Create rules engine for each test"""
        return RulesEngine()
    
    @pytest.fixture
    def llm_decision_approve(self):
        """Mock LLM decision (approve)"""
        return RiskDecisionV1(
            risk_level=RiskLevel.LOW,
            risk_score=0.2,
            reasons=["Transaction appears normal"],
            recommended_action=RecommendedAction.APPROVE
        )
    
    def test_extreme_cash_out_blocked(self, engine, llm_decision_approve):
        """Test that CASH_OUT over 500K is blocked"""
        # Create transaction over limit
        transaction = TransactionInputV1(
            step=1,
            type=TxType.CASH_OUT,
            amount=600000.0,  # Over 500K limit
            nameOrig="C123",
            oldbalanceOrg=800000.0,
            newbalanceOrig=200000.0,
            nameDest="M456",
            oldbalanceDest=0.0,
            newbalanceDest=600000.0
        )
        
        # Apply rules
        final_decision, triggered = engine.apply_rules(transaction, llm_decision_approve)
        
        # Should be blocked
        assert final_decision.recommended_action == RecommendedAction.BLOCK
        assert len(triggered) > 0
        assert final_decision.risk_level == RiskLevel.HIGH
    
    def test_large_cash_out_review(self, engine, llm_decision_approve):
        """Test that CASH_OUT over 200K triggers review"""
        transaction = TransactionInputV1(
            step=1,
            type=TxType.CASH_OUT,
            amount=250000.0,  # Over 200K, under 500K
            nameOrig="C123",
            oldbalanceOrg=500000.0,
            newbalanceOrig=250000.0,
            nameDest="M456",
            oldbalanceDest=0.0,
            newbalanceDest=250000.0
        )
        
        final_decision, triggered = engine.apply_rules(transaction, llm_decision_approve)
        
        # Should be manual review
        assert final_decision.recommended_action == RecommendedAction.MANUAL_REVIEW
        assert len(triggered) > 0
    
    def test_normal_payment_no_rules(self, engine, llm_decision_approve):
        """Test that normal payments don't trigger rules"""
        transaction = TransactionInputV1(
            step=1,
            type=TxType.PAYMENT,
            amount=500.0,  # Normal amount
            nameOrig="C123",
            oldbalanceOrg=10000.0,
            newbalanceOrig=9500.0,
            nameDest="M456",
            oldbalanceDest=5000.0,
            newbalanceDest=5500.0
        )
        
        final_decision, triggered = engine.apply_rules(transaction, llm_decision_approve)
        
        # No rules should trigger
        assert len(triggered) == 0
        # Should keep LLM decision
        assert final_decision.recommended_action == llm_decision_approve.recommended_action


# Run with: pytest tests/test_rules_engine.py -v
```

### 9.3 Integration Testing

**STEP 3: Create tests/test_integration.py**

```python
"""
Integration Tests

PURPOSE: Test multiple components working together
WHY: Ensure the full pipeline works end-to-end

NOTE: These tests take longer (loading models)
Run with: pytest tests/test_integration.py -v -s
"""

import pytest
from Models.TransactionInputV1 import TransactionInputV1, TxType
from services.llm_service import LLMService
from services.rag_service import RAGService
from services.rules_engine import RulesEngine


@pytest.fixture(scope="module")
def services():
    """
    Initialize services once for all tests
    
    WHY scope="module": Load models once, reuse for all tests
    Much faster than loading for each test
    """
    print("\n🔧 Initializing services for integration tests...")
    
    llm = LLMService(model_name="TinyLlama/TinyLlama-1.1B-Chat-v1.0")
    rag = RAGService()
    rules = RulesEngine()
    
    print("✅ Services initialized")
    
    return llm, rag, rules


class TestFullPipeline:
    """Test the complete analysis pipeline"""
    
    def test_low_risk_transaction(self, services):
        """Test end-to-end for a normal transaction"""
        llm, rag, rules = services
        
        # Create low-risk transaction
        transaction = TransactionInputV1(
            step=1,
            type=TxType.PAYMENT,
            amount=500.0,
            nameOrig="C123",
            oldbalanceOrg=10000.0,
            newbalanceOrig=9500.0,
            nameDest="M456",
            oldbalanceDest=5000.0,
            newbalanceDest=5500.0
        )
        
        # Full pipeline
        print(f"\n🔍 Analyzing: {transaction.type} ${transaction.amount}")
        
        # 1. RAG
        policies = rag.retrieve_relevant_policies(transaction)
        print(f"📚 Retrieved {len(policies)} policies")
        
        # 2. LLM
        llm_decision = llm.analyze_transaction(transaction)
        print(f"🤖 LLM: {llm_decision.risk_level} ({llm_decision.risk_score:.2f})")
        
        # 3. Rules
        final_decision, triggered = rules.apply_rules(transaction, llm_decision)
        print(f"⚙️  Rules triggered: {len(triggered)}")
        print(f"✅ Final: {final_decision.recommended_action}")
        
        # Assertions
        assert final_decision.risk_level in [RiskLevel.LOW, RiskLevel.MEDIUM]
        assert len(triggered) == 0  # No rules should trigger
    
    def test_high_risk_transaction(self, services):
        """Test end-to-end for a high-risk transaction"""
        llm, rag, rules = services
        
        # Create high-risk transaction
        transaction = TransactionInputV1(
            step=1,
            type=TxType.CASH_OUT,
            amount=600000.0,  # Should trigger BLOCK rule
            nameOrig="C123",
            oldbalanceOrg=800000.0,
            newbalanceOrig=200000.0,
            nameDest="M456",
            oldbalanceDest=0.0,
            newbalanceDest=600000.0
        )
        
        print(f"\n🔍 Analyzing: {transaction.type} ${transaction.amount:,.0f}")
        
        # Full pipeline
        policies = rag.retrieve_relevant_policies(transaction)
        print(f"📚 Retrieved {len(policies)} policies")
        
        llm_decision = llm.analyze_transaction(transaction)
        print(f"🤖 LLM: {llm_decision.risk_level} ({llm_decision.risk_score:.2f})")
        
        final_decision, triggered = rules.apply_rules(transaction, llm_decision)
        print(f"⚙️  Rules triggered: {triggered}")
        print(f"✅ Final: {final_decision.recommended_action}")
        
        # Assertions
        assert len(triggered) > 0  # Rules should trigger
        assert final_decision.recommended_action in [
            RecommendedAction.BLOCK,
            RecommendedAction.MANUAL_REVIEW
        ]
    
    def test_rag_retrieves_relevant_policies(self, services):
        """Test that RAG retrieves appropriate policies"""
        llm, rag, rules = services
        
        # CASH_OUT transaction should retrieve cash-out policies
        transaction = TransactionInputV1(
            step=1,
            type=TxType.CASH_OUT,
            amount=300000.0,
            nameOrig="C123",
            oldbalanceOrg=500000.0,
            newbalanceOrig=200000.0,
            nameDest="M456",
            oldbalanceDest=0.0,
            newbalanceDest=300000.0
        )
        
        policies = rag.retrieve_relevant_policies(transaction, top_k=3)
        
        # Should retrieve something
        assert len(policies) > 0
        assert len(policies) <= 3
        
        # Should have similarity scores
        for policy in policies:
            assert 'similarity_score' in policy
            assert 0 <= policy['similarity_score'] <= 1
            
            # Print for inspection
            print(f"\n📄 Policy (similarity: {policy['similarity_score']:.3f}):")
            print(f"   {policy['content'][:150]}...")


# Run with: pytest tests/test_integration.py -v -s
# -v = verbose
# -s = show print statements
### 9.4 Running All Tests

**Create tests/run_all_tests.sh:**

```bash
#!/bin/bash
# Run all test suites

echo "================================="
echo "🧪 Running All Tests"
echo "================================="

echo ""
echo "📋 Test 1: Model Validation"
echo "================================="
pytest tests/test_models.py -v

echo ""
echo "⚙️  Test 2: Rules Engine"
echo "================================="
pytest tests/test_rules_engine.py -v

echo ""
echo "🔗 Test 3: Integration Tests"
echo "================================="
pytest tests/test_integration.py -v -s

echo ""
echo "================================="
echo "✅ All Tests Complete!"
echo "================================="
Make it executable and run:
bashchmod +x tests/run_all_tests.sh
./tests/run_all_tests.sh

## Phase 10: Batch Processing & Analysis

### 10.1 Why Batch Processing?
Use Cases:

Analyze historical data - Run your model on past transactions
Performance testing - See how fast your system is
Model evaluation - Compare predictions vs actual fraud labels
Report generation - Create summary reports

### ### 10.2 Create Batch Processor

**STEP 1: Create utils/batch_processor.py**

```python
"""
Batch Transaction Processor

PURPOSE: Analyze multiple transactions efficiently
WHY: Testing, evaluation, historical analysis

FEATURES:
- Process CSV files
- Progress tracking
- Error handling
- Results export
- Performance metrics
"""

import pandas as pd
from typing import Optional
from tqdm import tqdm
import time
from pathlib import Path

from Models.TransactionInputV1 import TransactionInputV1, TxType
from Models.RiskDecisionV1 import RiskDecisionV1
from services.llm_service import LLMService
from services.rag_service import RAGService
from services.rules_engine import RulesEngine


class BatchProcessor:
    """Process multiple transactions from CSV"""
    
    def __init__(self):
        """Initialize services"""
        print("🔧 Initializing services...")
        
        self.llm = LLMService(
            # Use TinyLlama for speed
            model_name="TinyLlama/TinyLlama-1.1B-Chat-v1.0"
        )
        self.rag = RAGService()
        self.rules = RulesEngine()
        
        print("✅ Services ready")
    
    def process_csv(
        self,
        input_path: str,
        output_path: str,
        limit: Optional[int] = None
    ) -> pd.DataFrame:
        """
        Process transactions from CSV file
        
        Args:
            input_path: Path to input CSV
            output_path: Where to save results
            limit: Max transactions to process (None = all)
            
        Returns:
            DataFrame with results
        """
        print(f"\n📁 Loading data from: {input_path}")
        
        # Load data
        df = pd.read_csv(input_path)
        
        if limit:
            print(f"🔢 Processing first {limit} transactions (limit applied)")
            df = df.head(limit)
        
        print(f"📊 Total transactions to process: {len(df)}")
        
        results = []
        errors = []
        start_time = time.time()
        
        # Process each transaction
        for idx, row in tqdm(df.iterrows(), total=len(df), desc="Processing"):
            try:
                # Create transaction object
                transaction = self._row_to_transaction(row)
                
                # Analyze
                llm_decision = self.llm.analyze_transaction(transaction)
                final_decision, triggered = self.rules.apply_rules(
                    transaction,
                    llm_decision
                )
                
                # Store result
                result = {
                    'index': idx,
                    'step': transaction.step,
                    'type': transaction.type.value,
                    'amount': transaction.amount,
                    'risk_level': final_decision.risk_level.value,
                    'risk_score': final_decision.risk_score,
                    'recommended_action': final_decision.recommended_action.value,
                    'reasons': ' | '.join(final_decision.reasons),
                    'rules_triggered': ' | '.join(triggered) if triggered else 'None',
                    'num_rules_triggered': len(triggered)
                }
                
                # Add fraud labels if available
                if 'isFraud' in row:
                    result['actual_fraud'] = int(row['isFraud'])
                
                results.append(result)
                
            except Exception as e:
                errors.append({'index': idx, 'error': str(e)})
                print(f"\n❌ Error at index {idx}: {e}")
                continue
        
        # Calculate metrics
        elapsed = time.time() - start_time
        avg_time = elapsed / len(results) if results else 0
        
        print(f"\n{'='*60}")
        print("📈 BATCH PROCESSING SUMMARY")
        print(f"{'='*60}")
        print(f"✅ Successful: {len(results)}")
        print(f"❌ Errors: {len(errors)}")
        print(f"⏱️  Total Time: {elapsed:.2f}s")
        print(f"⚡ Avg Time/Transaction: {avg_time:.2f}s")
        
        # Convert to DataFrame
        results_df = pd.DataFrame(results)
        
        # Save results
        results_df.to_csv(output_path, index=False)
        print(f"\n💾 Results saved to: {output_path}")
        
        # Print distribution
        self._print_summary(results_df)
        
        # Save errors if any
        if errors:
            error_path = output_path.replace('.csv', '_errors.csv')
            pd.DataFrame(errors).to_csv(error_path, index=False)
            print(f"⚠️  Errors saved to: {error_path}")
        
        return results_df
    
    def _row_to_transaction(self, row) -> TransactionInputV1:
        """Convert DataFrame row to TransactionInputV1"""
        return TransactionInputV1(
            step=int(row['step']),
            type=TxType(row['type']),
            amount=float(row['amount']),
            nameOrig=str(row['nameOrig']),
            oldbalanceOrg=float(row['oldbalanceOrg']),
            newbalanceOrig=float(row['newbalanceOrig']),
            nameDest=str(row['nameDest']),
            oldbalanceDest=float(row['oldbalanceDest']),
            newbalanceDest=float(row['newbalanceDest']),
            isFraud=int(row['isFraud']) if 'isFraud' in row else None,
            isFlaggedFraud=int(row['isFlaggedFraud']) if 'isFlaggedFraud' in row else None
        )
    
    def _print_summary(self, df: pd.DataFrame):
        """Print analysis summary"""
        print(f"\n{'='*60}")
        print("📊 RISK LEVEL DISTRIBUTION")
        print(f"{'='*60}")
        print(df['risk_level'].value_counts())
        
        print(f"\n{'='*60}")
        print("🎯 RECOMMENDED ACTIONS")
        print(f"{'='*60}")
        print(df['recommended_action'].value_counts())
        
        print(f"\n{'='*60}")
        print("⚙️  RULES TRIGGERED")
        print(f"{'='*60}")
        print(f"Transactions with rules: {(df['num_rules_triggered'] > 0).sum()}")
        print(f"Transactions without rules: {(df['num_rules_triggered'] == 0).sum()}")
        
        # If we have fraud labels, show accuracy
        if 'actual_fraud' in df.columns:
            self._print_evaluation(df)
    
    def _print_evaluation(self, df: pd.DataFrame):
        """Print evaluation metrics if fraud labels available"""
        print(f"\n{'='*60}")
        print("🎯 EVALUATION (vs Actual Fraud Labels)")
        print(f"{'='*60}")
        
        # Simple evaluation
        # Consider BLOCK or HIGH risk as predicting fraud
        df['predicted_fraud'] = (
            (df['recommended_action'] == 'BLOCK') |
            (df['risk_level'] == 'HIGH')
        ).astype(int)
        
        # Confusion matrix
        from sklearn.metrics import confusion_matrix, classification_report
        
        cm = confusion_matrix(df['actual_fraud'], df['predicted_fraud'])
        print("\nConfusion Matrix:")
        print(f"                  Predicted")
        print(f"                  0      1")
        print(f"Actual  0      {cm[0][0]:6} {cm[0][1]:6}")
        print(f"        1      {cm[1][0]:6} {cm[1][1]:6}")
        
        print("\nClassification Report:")
        print(classification_report(
            df['actual_fraud'],
            df['predicted_fraud'],
            target_names=['Legitimate', 'Fraud']
        ))


def main():
    """
    Main function for batch processing
    
    HOW TO USE:
    1. Put your CSV in data/transactions.csv
    2. Run: python utils/batch_processor.py
    3. Results saved to data/batch_results.csv
    """
    processor = BatchProcessor()
    
    # Process transactions
    results = processor.process_csv(
        input_path="data/transactions.csv",
        output_path="data/batch_results.csv",
        limit=100  # Start with 100 for testing
    )
    
    print(f"\n✅ Batch processing complete!")
    print(f"📊 Processed {len(results)} transactions")


if __name__ == "__main__":
    main()
```

**Run batch processing:**
```bash
python utils/batch_processor.py
```

### 10.3 Model Comparison Tool

**STEP 2: Create utils/compare_models.py**

```python
"""
Model Comparison Tool

PURPOSE: Compare different LLM models
WHY: Find the best model for your use case

COMPARES:
- Speed (inference time)
- Quality (risk assessment consistency)
- Resource usage (memory)
"""

import time
from Models.TransactionInputV1 import TransactionInputV1, TxType
from services.llm_service import LLMService


def compare_models():
    """Compare different models on same transactions"""
    
    # Test transactions
    test_cases = [
        # Low risk
        {
            "name": "Normal Payment",
            "transaction": TransactionInputV1(
                step=1,
                type=TxType.PAYMENT,
                amount=500.0,
                nameOrig="C123",
                oldbalanceOrg=10000.0,
                newbalanceOrig=9500.0,
                nameDest="M456",
                oldbalanceDest=5000.0,
                newbalanceDest=5500.0
            )
        },
        # High risk
        {
            "name": "Large Cash-Out",
            "transaction": TransactionInputV1(
                step=1,
                type=TxType.CASH_OUT,
                amount=300000.0,
                nameOrig="C999",
                oldbalanceOrg=500000.0,
                newbalanceOrig=200000.0,
                nameDest="M111",
                oldbalanceDest=0.0,
                newbalanceDest=300000.0
            )
        }
    ]
    
    # Models to test
    models = [
        "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        # Add more as you test:
        # "microsoft/phi-2",
        # "mistralai/Mistral-7B-Instruct-v0.1"
    ]
    
    results = []
    
    for model_name in models:
        print(f"\n{'='*60}")
        print(f"🤖 Testing: {model_name}")
        print(f"{'='*60}")
        
        try:
            # Load model
            print("Loading model...")
            load_start = time.time()
            llm = LLMService(model_name=model_name)
            load_time = time.time() - load_start
            
            print(f"✅ Loaded in {load_time:.2f}s")
            
            # Test on each case
            for test_case in test_cases:
                print(f"\n📝 Test: {test_case['name']}")
                
                start = time.time()
                decision = llm.analyze_transaction(test_case['transaction'])
                elapsed = time.time() - start
                
                print(f"⏱️  Time: {elapsed:.2f}s")
                print(f"🎯 Result: {decision.risk_level} ({decision.risk_score:.2f})")
                print(f"💡 Action: {decision.recommended_action}")
                
                results.append({
                    'model': model_name,
                    'test_case': test_case['name'],
                    'load_time': load_time,
                    'inference_time': elapsed,
                    'risk_level': decision.risk_level.value,
                    'risk_score': decision.risk_score,
                    'action': decision.recommended_action.value
                })
        
        except Exception as e:
            print(f"❌ Error: {e}")
    
    # Summary
    print(f"\n{'='*60}")
    print("📊 COMPARISON SUMMARY")
    print(f"{'='*60}")
    
    import pandas as pd
    df = pd.DataFrame(results)
    print(df.to_string())


if __name__ == "__main__":
    compare_models()
```

---

## Phase 11: Advanced Topics & Next Steps

### 11.1 Performance Optimization
Techniques to Try:

Model Quantization - Reduce model size

```python
# In llm_service.py
self.model = AutoModelForCausalLM.from_pretrained(
    model_name,
    torch_dtype=torch.float16,  # Half precision
    load_in_8bit=True,  # 8-bit quantization
    device_map="auto"
)
```

**Caching** - Cache frequent queries

```python
from functools import lru_cache

@lru_cache(maxsize=1000)
def cached_retrieve(query: str):
    return rag_service.retrieve(query)
```

Batch Inference - Process multiple at once
GPU Usage - Use CUDA if available

### 11.2 Deployment Options

**Option 1: Docker Container**

```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```
Option 2: Cloud Deployment

AWS Lambda (for small models)
Google Cloud Run
Azure Container Instances

### 11.3 Monitoring & Logging

Add structured logging:

```python
import json
import logging

# Structured JSON logs
logger.info(json.dumps({
    "event": "transaction_analyzed",
    "request_id": request_id,
    "risk_level": decision.risk_level,
    "latency_ms": elapsed_ms
}))
```
Metrics to track:

Request rate
Average latency
Error rate
Risk level distribution
Rule trigger frequency

### 11.4 Security Considerations
Important for Production:

API Authentication

```python
from fastapi.security import APIKeyHeader

API_KEY = os.getenv("API_KEY")
api_key_header = APIKeyHeader(name="X-API-Key")

@app.post("/analyze-transaction")
async def analyze(transaction: Transaction, api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(401, "Invalid API key")
    # ... rest of code
```

Rate Limiting
Input Sanitization
HTTPS Only
Audit Logging

### 11.5 Further Learning Resources
Courses:

FastAPI Official Tutorial: https://fastapi.tiangolo.com/tutorial/
Hugging Face NLP Course: https://huggingface.co/learn/nlp-course/
LangChain Documentation: https://python.langchain.com/docs/

Books:

"Designing Data-Intensive Applications" by Martin Kleppmann
"Building Machine Learning Powered Applications" by Emmanuel Ameisen

Projects to Try:

Add a web UI (React/Streamlit)
Implement A/B testing between models
Add real-time monitoring dashboard
Build a feedback loop for model improvement
Create a mobile app that uses your API


🎓 Key Takeaways
What You've Built:
✅ Complete AI-powered risk analysis system
✅ REST API with FastAPI
✅ RAG system with ChromaDB
✅ Business rules engine
✅ Comprehensive testing
✅ Batch processing capability
What You've Learned:
✅ Python programming
✅ API development
✅ LLM integration
✅ RAG architecture
✅ Software testing
✅ Data processing
✅ System design
Next Steps:

Deploy to production
Add monitoring
Implement feedback loop
Try different models
Build a UI
Scale the system


📈 Success Checklist

 All services initialize without errors
 API responds to requests
 LLM generates reasonable risk assessments
 RAG retrieves relevant policies
 Rules override when appropriate
 Tests pass
 Can process batch data
 Documentation is clear


🎉 Congratulations!
You've completed a comprehensive AI engineering project! You now have:

Technical Skills: Python, FastAPI, LLMs, RAG, Testing
Real Project: Working code you can show employers
Deep Understanding: Not just using AI APIs, but building AI systems
Foundation: Ready to tackle more complex AI projects

Keep Learning:

Experiment with different models
Try new features
Contribute to open source
Build more projects
Share your learnings

You're not just a coder - you're an AI engineer! 🚀

Remember: The best way to learn is by doing. Keep building, keep breaking things, keep learning!