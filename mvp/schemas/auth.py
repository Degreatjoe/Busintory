from pydantic import BaseModel, EmailStr
from typing import Optional

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class OAuthLogin(BaseModel):
    provider: str
    provider_user_id: str
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    profile_picture: Optional[str] = None
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
