from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.logic.account_logic import AccountLogic, get_account_logic
from app.models.account import AccountCreate, AccountRead


router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.post(
    "",
    response_model=AccountRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_account(
    payload: AccountCreate,
    logic: AccountLogic = Depends(get_account_logic),
):
    try:
        return await logic.create_account(payload)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error


@router.get("", response_model=list[AccountRead])
async def list_accounts(
    branch_id: str | None = None,
    min_balance: Decimal | None = Query(default=None, ge=0, decimal_places=2),
    logic: AccountLogic = Depends(get_account_logic),
):
    return await logic.list_accounts(branch_id=branch_id, min_balance=min_balance)
