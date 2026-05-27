# payment.py — M-Pesa STK Push via IntaSend/Chapa + webhook handler
# TODO Month 2: fill in live API credentials and test in sandbox

import os
import httpx

INTASEND_API_KEY = os.getenv("INTASEND_API_KEY")
CHAPA_SECRET_KEY = os.getenv("CHAPA_SECRET_KEY")

AMOUNT_KES = 300


async def trigger_stk_push(phone: str, tracking_id: str) -> dict:
    """
    Initiates an M-Pesa STK Push for KES 300.
    Phone format expected: 2547XXXXXXXX
    Returns the gateway response payload.
    """
    # TODO: implement IntaSend or Chapa STK push call
    # Example endpoint: https://sandbox.intasend.com/api/v1/payment/mpesa-stk-push/
    raise NotImplementedError("STK Push integration — implement in Month 2")


async def verify_webhook_signature(payload: dict, signature: str) -> bool:
    """
    Validates that the incoming webhook callback genuinely originates
    from the payment gateway and has not been tampered with.
    """
    # TODO: implement HMAC signature verification using gateway secret
    raise NotImplementedError("Webhook verification — implement in Month 2")
