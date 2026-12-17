from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, Query, status

from app.core.memory_store import categories, expenses, next_id
from app.schemas.expense import ExpenseCreate, ExpenseRead, ExpenseUpdate

router = APIRouter(prefix="/expenses", tags=["expenses"])


def _get_or_404(expense_id: int) -> dict:
    expense = expenses.get(expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense


def _ensure_category_exists(category_id: int | None) -> None:
    if category_id is not None and category_id not in categories:
        raise HTTPException(status_code=404, detail="Category not found")


@router.post("", response_model=ExpenseRead, status_code=status.HTTP_201_CREATED)
def create_expense(payload: ExpenseCreate):
    _ensure_category_exists(payload.category_id)
    new_id = next_id("expense")
    expense = {
        "id": new_id,
        **payload.model_dump(),
        "created_at": datetime.now(timezone.utc),
    }
    expenses[new_id] = expense
    return expense


@router.get("", response_model=list[ExpenseRead])
def list_expenses(
    category_id: int | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    items = list(expenses.values())
    if category_id is not None:
        items = [e for e in items if e["category_id"] == category_id]
    return items[offset : offset + limit]


@router.get("/{expense_id}", response_model=ExpenseRead)
def get_expense(expense_id: int):
    return _get_or_404(expense_id)


@router.patch("/{expense_id}", response_model=ExpenseRead)
def update_expense(expense_id: int, payload: ExpenseUpdate):
    expense = _get_or_404(expense_id)
    changes = payload.model_dump(exclude_unset=True)
    _ensure_category_exists(changes.get("category_id"))
    expense.update(changes)
    return expense


@router.delete("/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id: int):
    _get_or_404(expense_id)
    del expenses[expense_id]
