from app.core.slippage import slippage_model
from app.core.routing import routing_penalty

def calculate_risk(order):
    slippage = slippage_model(order.size, order.volatility)
    routing = routing_penalty(order.exchange)

    return round(slippage + routing, 6)