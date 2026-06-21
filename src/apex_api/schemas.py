from __future__ import annotations

from pydantic import BaseModel, EmailStr, Field


class CustomerCreate(BaseModel):
    customer_id: str = Field(min_length=1)
    email: EmailStr
    full_name: str = Field(min_length=1)


class CustomerRead(BaseModel):
    customer_id: str
    email: EmailStr
    full_name: str


class HealthRead(BaseModel):
    service: str
    environment: str
    status: str
    repository_available: bool

