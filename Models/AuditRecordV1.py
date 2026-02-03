from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field, ConfigDict

from Models.RiskDecisionV1 import RiskDecisionV1


class InputSummaryV1(BaseModel):
    model_config = ConfigDict(extra="forbid")

    transaction_hash: str = Field(min_length=16)
    step: int
    type: str
    amount: float
    nameOrig_hash: Optional[str] = None
    nameDest_hash: Optional[str] = None


class ModelInfoV1(BaseModel):
    model_config = ConfigDict(extra="forbid")

    provider: str
    model: str


class MetricsV1(BaseModel):
    model_config = ConfigDict(extra="forbid")

    latency_ms: int = Field(ge=0)
    token_estimate_total: Optional[int] = Field(default=None, ge=0)
    cost_estimate_usd: Optional[float] = Field(default=None, ge=0)


class AuditRecordV1(BaseModel):
    model_config = ConfigDict(extra="forbid")

    request_id: str = Field(min_length=8)
    timestamp_utc: datetime

    input_summary: InputSummaryV1
    model_info: ModelInfoV1
    prompt_version: str

    # empty until RAG is implemented
    retrieval_context: List[dict] = Field(default_factory=list)

    llm_raw_output: RiskDecisionV1
    rules_triggered: List[str] = Field(default_factory=list)

    final_output: RiskDecisionV1
    metrics: MetricsV1
