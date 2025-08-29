from fastapi import APIRouter, HTTPException, Depends
from models import RegisterRequest, LoginRequest, User
from auth import get_current_user, set_current_user, clear_current_user, current_user

router = APIRouter(prefix="/api", tags=["authentication"])

@router.post("/register")
async def register(request: RegisterRequest):
    try:
        return {"message": "User registered successfully", "email": request.email}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login")
async def login(request: LoginRequest):
    try:
        user = User(id="user123", email=request.email, plan="free", is_admin=False)
        set_current_user(user)
        return {"message": "Login successful", "email": request.email, "token": "dummy_token"}
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@router.post("/logout")
async def logout(user: User = Depends(get_current_user)):
    clear_current_user()
    return {"message": "Logged out successfully"}

@router.get("/status")
async def get_status():
    if current_user:
        return {
            "authenticated": True,
            "email": current_user.email,
            "plan": current_user.plan
        }
    return {"authenticated": False}