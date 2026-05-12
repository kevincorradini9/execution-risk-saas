from fastapi import Request

async def stripe_webhook(request: Request):
    payload = await request.body()
    return {"received": True}