from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    role: str | None = None

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str
    created_at: datetime

    @field_validator('role', mode='before')
    @classmethod
    def extract_role_name(cls, v):
        if isinstance(v, str):
            return v
        return v.name if hasattr(v, 'name') else str(v)

    class Config:
        from_attributes = True

class RegisterResponse(BaseModel):
    message: str = "User registered successfully"
    user: UserResponse

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str