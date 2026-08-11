from decimal import Decimal

from pydantic import BaseModel, Field


class AccountCreate(BaseModel):
    customer_id: str = Field(..., min_length=1)
    branch_id: str = Field(..., min_length=1)
    opening_balance: Decimal = Field(
        default=Decimal("0.00"),
        ge=0,
        decimal_places=2,
    )


class AccountRead(BaseModel):
    id: str
    customer_id: str
    branch_id: str
    balance: Decimal
    is_active: bool
