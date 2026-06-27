from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class OrderCreate(BaseModel):
    product_id: int
    quantity: int


class OrderUpdate(BaseModel):
    status: Optional[str] = None


class OrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    product_id: int
    quantity: int
    total_price: float
    status: str
    created_at: datetime
