import uuid
from pydantic import BaseModel, Field, ConfigDict, field_validator, model_validator
from datetime import date , datetime
from decimal import Decimal
from typing import Optional

def _check_not_future(value: date | None) -> date | None:
    """Shared rule used by both Create and Update."""
    if value is not None and value > date.today():
        raise ValueError("Date cannot be in the future")
    return value

class ExpenseCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(min_length=3, max_length=100)
    amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    spent_on: date
    category_id: int | None = None
    # category_id: Optional[int] = None
    notes: str | None = Field(default=None, max_length=500)
    # notes: Optional[str] = None
    
    @field_validator("spent_on")
    @classmethod
    def check_not_future(cls, v: date) -> date:
        return _check_not_future(v)


class ExpenseUpdate(BaseModel):
    """For PATCH: every field optional. Only sent fields get changed."""
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str | None = Field(default=None, min_length=3, max_length=100)
    amount: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    spent_on: date | None = None
    category_id: int | None = None
    notes: str | None = Field(default=None, max_length=500)

    @field_validator("spent_on")
    @classmethod
    def check_not_future(cls, v: date | None) -> date | None:
        return _check_not_future(v)

    @model_validator(mode="after")
    def required_fields_cannot_be_null(self):
        # "omitted" is fine for PATCH, but explicit null on a required field is not.
        for name in ("title", "amount", "spent_on"):
            if name in self.model_fields_set and getattr(self, name) is None:
                raise ValueError(f"{name} cannot be null")
        return self

class ExpenseRead(BaseModel):
    id: int
    title: str
    amount: Decimal
    spent_on: date
    category_id: int | None = None
    notes: str | None = None
    created_at: datetime
