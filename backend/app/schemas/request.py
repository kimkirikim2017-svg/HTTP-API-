from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class RequestBase(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100, description="ФИО")
    email: EmailStr = Field(..., description="Почта")
    phone: str = Field(
        ...,
        min_length=7,
        max_length=32,
        pattern=r"^[+0-9 ()-]+$",
        description="Телефон",
    )
    company: str | None = Field(None, max_length=150, description="Компания")
    comment: str | None = Field(None, max_length=1000, description="Комментарий")


class RequestCreate(RequestBase):
    pass


class RequestResponse(RequestBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime

