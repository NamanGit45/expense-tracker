from fastapi import APIRouter, Query, status

from app.schemas.expense import ExpenseCreate, ExpenseRead, ExpenseUpdate
from app.services import expense_service

router = APIRouter(prefix="/expenses", tags=["expenses"])


@router.post("", response_model=ExpenseRead, status_code=status.HTTP_201_CREATED)
def create_expense(payload: ExpenseCreate):
    return expense_service.create_expense(payload)


@router.get("", response_model=list[ExpenseRead])
def list_expenses(
    category_id: int | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    return expense_service.list_expenses(category_id, limit, offset)


@router.get("/{expense_id}", response_model=ExpenseRead)
def get_expense(expense_id: int):
    return expense_service.get_expense(expense_id)


@router.patch("/{expense_id}", response_model=ExpenseRead)
def update_expense(expense_id: int, payload: ExpenseUpdate):
    return expense_service.update_expense(expense_id, payload)


@router.delete("/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id: int):
    expense_service.delete_expense(expense_id)
