from datetime import datetime, timezone

from app.core.exceptions import NotFoundError
from app.core.memory_store import categories, expenses, next_id
from app.schemas.expense import ExpenseCreate, ExpenseUpdate


def _get_or_raise(expense_id: int) -> dict:
    expense = expenses.get(expense_id)
    if expense is None:
        raise NotFoundError("Expense not found")
    return expense


def _ensure_category_exists(category_id: int | None) -> None:
    if category_id is not None and category_id not in categories:
        raise NotFoundError("Category not found")


def create_expense(payload: ExpenseCreate) -> dict:
    _ensure_category_exists(payload.category_id)
    new_id = next_id("expense")
    expense = {
        "id": new_id,
        **payload.model_dump(),
        "created_at": datetime.now(timezone.utc),
    }
    expenses[new_id] = expense
    return expense


def list_expenses(category_id: int | None, limit: int, offset: int) -> list[dict]:
    items = list(expenses.values())
    if category_id is not None:
        items = [e for e in items if e["category_id"] == category_id]
    return items[offset : offset + limit]


def get_expense(expense_id: int) -> dict:
    return _get_or_raise(expense_id)


def update_expense(expense_id: int, payload: ExpenseUpdate) -> dict:
    expense = _get_or_raise(expense_id)
    changes = payload.model_dump(exclude_unset=True)
    _ensure_category_exists(changes.get("category_id"))
    expense.update(changes)
    return expense


def delete_expense(expense_id: int) -> None:
    _get_or_raise(expense_id)
    del expenses[expense_id]
