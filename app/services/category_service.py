from app.core.exceptions import ConflictError, NotFoundError
from app.core.memory_store import categories, expenses, next_id
from app.schemas.category import CategoryCreate, CategoryUpdate


def _get_or_raise(category_id: int) -> dict:
    category = categories.get(category_id)
    if category is None:
        raise NotFoundError("Category not found")
    return category


def _name_taken(name: str, ignore_id: int | None = None) -> bool:
    return any(
        c["name"].lower() == name.lower() and c["id"] != ignore_id
        for c in categories.values()
    )


def create_category(payload: CategoryCreate) -> dict:
    if _name_taken(payload.name):
        raise ConflictError("Category name already exists")
    new_id = next_id("category")
    category = {"id": new_id, **payload.model_dump()}
    categories[new_id] = category
    return category


def list_categories() -> list[dict]:
    return list(categories.values())


def get_category(category_id: int) -> dict:
    return _get_or_raise(category_id)


def update_category(category_id: int, payload: CategoryUpdate) -> dict:
    category = _get_or_raise(category_id)
    changes = payload.model_dump(exclude_unset=True)
    if "name" in changes and _name_taken(changes["name"], ignore_id=category_id):
        raise ConflictError("Category name already exists")
    category.update(changes)
    return category


def delete_category(category_id: int) -> None:
    _get_or_raise(category_id)
    if any(e["category_id"] == category_id for e in expenses.values()):
        raise ConflictError("Category is used by expenses")
    del categories[category_id]
