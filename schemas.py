from enum import Enum
from pydantic import BaseModel, Field, ConfigDict

class MenuStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    OUT_OF_STOCK = "OUT_OF_STOCK"

class MenuCreate(BaseModel):
    dish_code: str = Field(..., min_length=1)
    dish_name: str = Field(..., min_length=1)
    calorie_count: int = Field(..., gt=0)
    price: float = Field(..., gt=0)
    status: MenuStatus

class MenuUpdate(BaseModel):
    dish_code: str | None = Field(default=None, min_length=1)
    dish_name: str | None = Field(default=None, min_length=1)
    calorie_count: int | None = Field(default=None, gt=0)
    price: float | None = Field(default=None, gt=0)
    status: MenuStatus | None = None

class MenuResponse(BaseModel):
    id: int
    dish_code: str
    dish_name: str
    calorie_count: int
    price: float
    status: MenuStatus

    model_config = ConfigDict(from_attributes=True)