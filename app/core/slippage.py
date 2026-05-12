import math

def slippage_model(size, volatility):
    return math.sqrt(size) * volatility