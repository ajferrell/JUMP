from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class TransferCreate(BaseModel):
    from_account_id: str = Field(..., min_length=1)
    to_account_id: str = Field(..., min_length=1)
    amount: Decimal = Field(..., gt=0, decimal_places=2)


class TransactionRead(BaseModel):
    id: str
    type: str
    from_account_id: str
    to_account_id: str
    amount: Decimal
    created_at: datetime
