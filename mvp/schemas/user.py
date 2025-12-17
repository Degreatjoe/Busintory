from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str]

class UserOut(BaseModel):
    id: int
    email: EmailStr
    full_name: Optional[str]
    profile_picture: Optional[str]

    class Config:
        orm_mode = True
