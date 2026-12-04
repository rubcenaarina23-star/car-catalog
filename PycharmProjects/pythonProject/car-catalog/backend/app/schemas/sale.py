# backend/app/schemas/sale.py
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class SaleBase(BaseModel):
    vehicle_id: int
    client_id: int
    discount_type: str = Field(..., pattern="^(cash|credit|trade_in)$")


class SaleCreate(SaleBase):
    pass


class SaleResponse(SaleBase):
    id: int
    sale_date: datetime
    final_price: float
    discount_amount: float

    class Config:
        from_attributes = True