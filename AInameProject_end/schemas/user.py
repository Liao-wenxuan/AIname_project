from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, Annotated

UsernameStr = str
PasswordStr = str

class UserBase(BaseModel):
    username: str
    email: EmailStr
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserCreateSchema(UserCreate):
    pass

class UserUpdate(UserBase):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None

class UserResponse(UserBase):
    id: int
    is_active: bool
    is_superuser: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class RegisterIn(BaseModel):
    username: str
    email: EmailStr
    password: str
    confirm_password: str
    code: str

class LoginIn(BaseModel):
    email: EmailStr
    password: PasswordStr

class UserSchema(BaseModel):
    id: Annotated[int, Field(...)]
    username: UsernameStr   
    email: EmailStr
    created_at: datetime


class LoginOut(BaseModel):
    user:UserSchema
    token:str
