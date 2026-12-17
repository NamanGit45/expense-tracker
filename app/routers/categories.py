from fastapi import APIRouter , HTTPException, status
from app.core.memory_store import categories, expenses, next_id
from app.schemas.category import CategoryRead, CategoryCreate, CategoryUpdate

router = APIRouter(tags=["Categories"], prefix="/categories")


def _get_or_404(category_id: int) -> dict:
    """Get a category by id or raise 404."""
    category = categories.get(category_id)
    if not category:
        raise HTTPException(
            status_code=404,
            detail=f"Category not found."
        )
    return category


def _name_taken(name: str, ignore_id: int | None = None) -> bool:
    return any(
        c["name"].lower() == name.lower() and c["id"] != ignore_id
        for c in categories.values()
    )


# def _name_taken(name: str, ignore_id: int | None = None) -> bool:
#     for c in categories.values():
#         existing_name = c["name"].lower()
#         requested_name = name.lower()
#         if existing_name == requested_name and c["id"] != ignore_id:
#             return True
#     return False


@router.post("", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate):
    if _name_taken(payload.name):
        raise HTTPException(status_code=409, detail="Category name already exists")
    new_id = next_id("category")
    category = {"id": new_id, **payload.model_dump()}
    categories[new_id] = category
    return category


@router.post("", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate):
    if _name_taken(payload.name):
        raise HTTPException(status_code=409, detail="Category name already exists")
    new_id = next_id("category")
    category = {"id": new_id, **payload.model_dump()}
    categories[new_id] = category
    return category


@router.get("", response_model=list[CategoryRead])
def list_categories():
    return list(categories.values())


@router.get("/{category_id}", response_model=CategoryRead)
def get_category(category_id: int):
    return _get_or_404(category_id)


@router.patch("/{category_id}", response_model=CategoryRead)
def update_category(category_id: int, payload: CategoryUpdate):
    category = _get_or_404(category_id)
    changes = payload.model_dump(exclude_unset=True)
    if "name" in changes:
        if changes["name"] is None:
            raise HTTPException(status_code=422, detail="name cannot be null")
        if _name_taken(changes["name"], ignore_id=category_id):
            raise HTTPException(status_code=409, detail="Category name already exists")
    category.update(changes)
    return category


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: int):
    _get_or_404(category_id)
    if any(e["category_id"] == category_id for e in expenses.values()):
        raise HTTPException(status_code=409, detail="Category is used by expenses")
    del categories[category_id]
