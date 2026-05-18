from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Annotated, Literal

class BookBase(BaseModel):
    title: str
    author: str
    isbn: str
    price: float
    description: Optional[str] = None

class BookCreate(BookBase):
    pass

class BookUpdate(BookBase):
    title: Optional[str] = None
    author: Optional[str] = None
    isbn: Optional[str] = None
    price: Optional[float] = None

class BookResponse(BookBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class EmailCodeBase(BaseModel):
    email: str
    code: str

class EmailCodeCreate(EmailCodeBase):
    pass

class EmailCodeResponse(EmailCodeBase):
    id: int
    created_at: datetime
    expires_at: datetime

    class Config:
        from_attributes = True

class ResponseOut(BaseModel):
    result: Annotated[Literal["success", "failure"], Field("success", description="操作的结果")]

from .user import UserBase, UserCreate, UserUpdate, UserResponse
