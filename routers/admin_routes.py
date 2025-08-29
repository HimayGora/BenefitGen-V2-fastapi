from fastapi import APIRouter, Depends
from models import UserUpdate, User
from auth import get_admin_user
from datetime import datetime

router = APIRouter(prefix="/api/admin", tags=["admin"])

@router.get("/users")
async def get_all_users(admin: User = Depends(get_admin_user)):
    return {
        "users": [
            {"id": "user1", "email": "user1@example.com", "plan": "free"},
            {"id": "user2", "email": "user2@example.com", "plan": "pro"},
        ],
        "total": 2
    }

@router.put("/users/{user_id}")
async def update_user(user_id: str, update_data: UserUpdate, admin: User = Depends(get_admin_user)):
    return {
        "message": f"User {user_id} updated successfully",
        "updated_fields": update_data.dict(exclude_unset=True)
    }

@router.get("/stats")
async def get_stats(admin: User = Depends(get_admin_user)):
    return {
        "total_users": 100,
        "active_users": 75,
        "total_generations": 1500,
        "revenue": 2500.00,
        "timestamp": datetime.now().isoformat()
    }