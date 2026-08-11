from fastapi import APIRouter, Depends, HTTPException, status

from app.logic.customer_logic import (
    CustomerLogic,
    CustomerNotFoundError,
    DuplicateCustomerError,
    get_customer_logic,
)
from app.models.customer import CustomerCreate, CustomerRead, CustomerUpdate


router = APIRouter(prefix="/customers", tags=["customers"])


@router.post(
    "",
    response_model=CustomerRead,
    status_code=status.HTTP_201_CREATED,
)
def create_customer(
    payload: CustomerCreate,
    logic: CustomerLogic = Depends(get_customer_logic),
):
    try:
        return logic.create_customer(payload)
    except DuplicateCustomerError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error


@router.get("", response_model=list[CustomerRead])
def list_customers(
    logic: CustomerLogic = Depends(get_customer_logic),
):
    return logic.list_customers()


@router.get("/{customer_id}", response_model=CustomerRead)
def get_customer(
    customer_id: str,
    logic: CustomerLogic = Depends(get_customer_logic),
):
    try:
        return logic.get_customer(customer_id)
    except CustomerNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error


@router.put("/{customer_id}", response_model=CustomerRead)
def update_customer(
    customer_id: str,
    payload: CustomerUpdate,
    logic: CustomerLogic = Depends(get_customer_logic),
):
    try:
        return logic.update_customer(customer_id, payload)
    except CustomerNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error
    except DuplicateCustomerError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error


@router.delete("/{customer_id}", response_model=CustomerRead)
def deactivate_customer(
    customer_id: str,
    logic: CustomerLogic = Depends(get_customer_logic),
):
    try:
        return logic.deactivate_customer(customer_id)
    except CustomerNotFoundError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error
