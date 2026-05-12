def routing_penalty(exchange):
    table = {
        "binance": 0.01,
        "coinbase": 0.02,
        "dex": 0.05
    }
    return table.get(exchange.lower(), 0.1)