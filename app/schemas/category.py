from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import Optional

class CategoryCreate(BaseModel):
    # strip leading/trailing spaces: "  Food " becomes "Food"
    model_config = ConfigDict(strip_whitespace=True)
    
    name: str = Field( min_length=1, max_length=50)

class CategoryUpdate(BaseModel):
    model_config = ConfigDict(strip_whitespace=True)

    name: str|None = Field(default=None, min_length=1, max_length=50)

    @model_validator(mode="after")
    def name_cannot_be_null(self):
        if "name" in self.model_fields_set and self.name is None:
            raise ValueError("name cannot be null")
        return self

class CategoryRead(BaseModel):
    id: int
    name: str
