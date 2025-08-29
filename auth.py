from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from models import User
from typing import Optional

security = HTTPBearer()
current_user: Optional[User] = None

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> User:
    if not current_user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return current_user

def get_admin_user(user: User = Depends(get_current_user)) -> User:
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admin access required")
    return user

def set_current_user(user: User):
    global current_user
    current_user = user

def clear_current_user():
    global current_user
    current_user = None