from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, description="User name is required")
    email: EmailStr = Field(..., description="Valid email is required")
    password: str = Field(..., min_length=6, description="Password must be at least 6 characters long")

class Login(BaseModel):
    email: EmailStr = Field(..., description="Valid email is required")
    password: str = Field(..., description="Password is required")

class Token(BaseModel):
    access_token: str = Field(..., description="Access token")
    refresh_token: str = Field(..., description="Refresh token")
    token_type: str = Field(..., description="Token type, e.g., bearer")