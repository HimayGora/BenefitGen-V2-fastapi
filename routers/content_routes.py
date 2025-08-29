from fastapi import APIRouter, HTTPException, Depends
from models import GenerateRequest, User
from auth import get_current_user

router = APIRouter(prefix="/api", tags=["content"])

@router.post("/generate/{prompt_name}")
async def generate_content(prompt_name: str, request: GenerateRequest, user: User = Depends(get_current_user)):
    try:
        return {
            "prompt_name": prompt_name,
            "contents": request.contents,
            "generated_content": f"AI generated content for {prompt_name} based on: {request.contents[:100]}..."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail="Content generation failed")