from fastapi import APIRouter, status

from app.schemas.category import CategoryCreate, CategoryRead, CategoryUpdate
from app.services import category_service

router = APIRouter(prefix="/categories", tags=["categories"])


@router.post("", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoryCreate):
    return category_service.create_category(payload)


@router.get("", response_model=list[CategoryRead])
def list_categories():
    return category_service.list_categories()


@router.get("/{category_id}", response_model=CategoryRead)
def get_category(category_id: int):
    return category_service.get_category(category_id)


@router.patch("/{category_id}", response_model=CategoryRead)
def update_category(category_id: int, payload: CategoryUpdate):
    return category_service.update_category(category_id, payload)


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: int):
    category_service.delete_category(category_id)
