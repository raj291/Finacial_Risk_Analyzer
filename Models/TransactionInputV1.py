from enum import Enum
from pydantic import BaseModel, Field, ConfigDict


class TxType(str, Enum):
    PAYMENT = "PAYMENT"
    TRANSFER = "TRANSFER"
    CASH_OUT = "CASH_OUT"
    CASH_IN = "CASH_IN"
    DEBIT = "DEBIT"


class TransactionInputV1(BaseModel):
    model_config = ConfigDict(extra="forbid")

    step: int = Field(ge=1)
    type: TxType
    amount: float = Field(gt=0)

    nameOrig: str = Field(min_length=1)
    oldbalanceOrg: float = Field(ge=0)
    newbalanceOrig: float = Field(ge=0)

    nameDest: str = Field(min_length=1)
    oldbalanceDest: float = Field(ge=0)
    newbalanceDest: float = Field(ge=0)
