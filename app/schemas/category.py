from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class CategoryCreate(BaseModel):
    # strip leading/trailing spaces: "  Food " becomes "Food"
    model_config = ConfigDict(strip_whitespace=True)
    
    name: str = Field( min_length=1, max_length=50)
    
class CategoryUpdate(BaseModel):
    model_config = ConfigDict(strip_whitespace=True)
    
    name: str|None = Field(default=None, min_length=1, max_length=50)

class CategoryRead(BaseModel):
    id: int
    name: str
