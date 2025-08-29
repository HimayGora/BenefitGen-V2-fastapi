from fastapi import APIRouter, HTTPException, Depends, Request
from models import CheckoutRequest, User
from auth import get_current_user
import logging

router = APIRouter(prefix="/api", tags=["billing"])

@router.post("/create-checkout-session")
async def create_checkout_session(request: CheckoutRequest, user: User = Depends(get_current_user)):
    try:
        return {
            "checkout_url": f"https://checkout.stripe.com/session/{request.priceId}",
            "session_id": "cs_test_123456789"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to create checkout session")

@router.post("/billing")
async def handle_billing_webhook(request: Request):
    try:
        body = await request.body()
        return {"status": "webhook received", "processed": True}
    except Exception as e:
        logging.error(f"Webhook error: {e}")
        raise HTTPException(status_code=400, detail="Webhook processing failed")