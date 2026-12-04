# backend/app/schemas/client.py
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime
import re


class ClientBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    phone: str = Field(..., min_length=10, max_length=20)
    email: Optional[str] = None
    passport: str = Field(..., min_length=10, max_length=20)

    @classmethod
    def validate_phone(cls, v):
        """Валидация телефона регулярным выражением (пункт 9)"""
        if not re.match(r'^\+?[0-9\s\-\(\)]+$', v):
            raise ValueError('Invalid phone format')
        return v


class ClientCreate(ClientBase):
    pass


class ClientResponse(ClientBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True