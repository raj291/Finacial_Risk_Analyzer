from enum import Enum
from typing import List
from pydantic import BaseModel, Field, ConfigDict


class RiskLevel(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class RecommendedAction(str, Enum):
    APPROVE = "APPROVE"
    MANUAL_REVIEW = "MANUAL_REVIEW"
    BLOCK = "BLOCK"


class RiskDecisionV1(BaseModel):
    model_config = ConfigDict(extra="forbid")

    risk_level: RiskLevel
    risk_score: float = Field(ge=0.0, le=1.0)
    reasons: List[str] = Field(min_length=1, max_length=6)
    policy_references: List[str] = Field(default_factory=list)
    recommended_action: RecommendedAction
