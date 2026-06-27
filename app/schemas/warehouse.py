from typing import Optional
from pydantic import BaseModel, ConfigDict


class WarehouseCreate(BaseModel):
    location: str
    product_id: int
    stock_quantity: int = 0


class WarehouseUpdate(BaseModel):
    location: Optional[str] = None
    stock_quantity: Optional[int] = None


class WarehouseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    location: str
    product_id: int
    stock_quantity: int
