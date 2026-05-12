from fastapi import FastAPI, Depends
from app.models.order import OrderRequest
from app.core.risk_engine import calculate_risk
from app.auth.api_keys import verify_key

app = FastAPI(title="Execution Risk SaaS")

@app.post("/execute")
def execute(order: OrderRequest, api_key: str = Depends(verify_key)):
    risk = calculate_risk(order)
    return {
        "symbol": order.symbol,
        "risk_score": risk,
        "status": "ok"
    }