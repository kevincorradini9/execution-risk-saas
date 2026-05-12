from pydantic import BaseModel

class OrderRequest(BaseModel):
    symbol: str
    size: float
    volatility: float
    exchange: str