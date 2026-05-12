from fastapi import Header, HTTPException

VALID_KEYS = {"demo-key"}

def verify_key(x_api_key: str = Header(None)):
    if x_api_key not in VALID_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return x_api_key