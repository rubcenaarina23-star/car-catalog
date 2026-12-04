# backend/app/schemas/vehicle.py
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime
import re


class VehicleBase(BaseModel):
    vin: str = Field(..., min_length=17, max_length=17)
    brand: str = Field(..., min_length=1, max_length=50)
    model: str = Field(..., min_length=1, max_length=50)
    year: int = Field(..., ge=1900, le=2030)
    price: float = Field(..., gt=0)
    color: str = Field(..., min_length=1, max_length=30)
    type: str = Field(..., pattern="^(vehicle|sedan|suv|truck)$")

    @field_validator('vin')
    @classmethod
    def validate_vin_format(cls, v: str) -> str:
        """Валидация VIN регулярным выражением (пункт 9)"""
        if not re.match(r'^[A-HJ-NPR-Z0-9]{17}$', v):
            raise ValueError('Invalid VIN format. Must be 17 chars, no I, O, Q.')
        return v


class VehicleCreate(VehicleBase):
    pass


class VehicleUpdate(BaseModel):
    price: Optional[float] = None
    color: Optional[str] = None
    is_available: Optional[bool] = None


class VehicleResponse(VehicleBase):
    id: int
    is_available: bool
    created_at: datetime
    updated_at: datetime

    # Дополнительные поля для наследников (опциональные)
    doors: Optional[int] = None
    trunk_volume: Optional[float] = None
    four_wheel_drive: Optional[bool] = None
    clearance: Optional[float] = None
    load_capacity: Optional[float] = None

    class Config:
        from_attributes = True