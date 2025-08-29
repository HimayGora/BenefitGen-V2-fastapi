from pydantic import BaseModel, EmailStr
from typing import Optional

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class GenerateRequest(BaseModel):
    contents: str

class CheckoutRequest(BaseModel):
    priceId: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    plan: Optional[str] = None

class User(BaseModel):
    id: str
    email: str
    plan: str = "free"
    is_admin: bool = False