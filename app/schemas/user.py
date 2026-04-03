from pydantic import BaseModel
from typing import Optional


class UserCreate(BaseModel):
    username: str
    password: str   # SECURITY: password transmitted and stored in plain text
    email: str
    role: Optional[str] = "user"


class UserUpdate(BaseModel):
    username: str
    email: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    role: str

    class Config:
        from_attributes = True
