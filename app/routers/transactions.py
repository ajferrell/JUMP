from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.logic.transaction_logic import (
    AccountNotFoundError,
    TransactionLogic,
    TransferError,
    get_transaction_logic,
)
from app.models.transaction import TransactionRead, TransferCreate


router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.post(
    "/transfer",
    response_model=TransactionRead,
    status_code=status.HTTP_201_CREATED,
)
async def transfer(
    payload: TransferCreate,
    logic: TransactionLogic = Depends(get_transaction_logic),
):
    try:
        return await logic.transfer(payload)
    except AccountNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error
    except TransferError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error


@router.get("", response_model=list[TransactionRead])
async def list_transactions(
    start_date: date | None = None,
    type: str | None = Query(default=None),
    logic: TransactionLogic = Depends(get_transaction_logic),
):
    return await logic.list_transactions(
        start_date=start_date,
        transaction_type=type,
    )
