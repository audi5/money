"""Trading logic and strategies (placeholder for your strategies)."""

from decimal import Decimal
from typing import List, Optional

from money.brokers.base import BaseBroker
from money.models import Bar, Order, OrderSide, OrderType, Position


def get_broker(name: str = "alpaca") -> BaseBroker:
    """Factory for broker instances."""
    if name.lower() == "alpaca":
        from money.brokers.alpaca_broker import AlpacaBroker
        return AlpacaBroker()
    raise ValueError(f"Unknown broker: {name}")


def market_buy(broker: BaseBroker, symbol: str, qty: Decimal) -> dict:
    """Place a market buy order."""
    order = Order(symbol=symbol.upper(), side=OrderSide.BUY, qty=qty, order_type=OrderType.MARKET)
    return broker.place_order(order)


def market_sell(broker: BaseBroker, symbol: str, qty: Decimal) -> dict:
    """Place a market sell order."""
    order = Order(symbol=symbol.upper(), side=OrderSide.SELL, qty=qty, order_type=OrderType.MARKET)
    return broker.place_order(order)


def limit_buy(
    broker: BaseBroker,
    symbol: str,
    qty: Decimal,
    limit_price: Decimal,
) -> dict:
    """Place a limit buy order."""
    order = Order(
        symbol=symbol.upper(),
        side=OrderSide.BUY,
        qty=qty,
        order_type=OrderType.LIMIT,
        limit_price=limit_price,
    )
    return broker.place_order(order)


def limit_sell(
    broker: BaseBroker,
    symbol: str,
    qty: Decimal,
    limit_price: Decimal,
) -> dict:
    """Place a limit sell order."""
    order = Order(
        symbol=symbol.upper(),
        side=OrderSide.SELL,
        qty=qty,
        order_type=OrderType.LIMIT,
        limit_price=limit_price,
    )
    return broker.place_order(order)


def simple_momentum_signal(bars: List[Bar], short_period: int = 5, long_period: int = 20) -> Optional[str]:
    """
    Simple momentum: buy when short MA crosses above long MA, sell when below.
    Returns 'buy', 'sell', or None.
    """
    if len(bars) < long_period:
        return None
    closes = [float(b.close) for b in bars]
    short_ma = sum(closes[-short_period:]) / short_period
    long_ma = sum(closes[-long_period:]) / long_period
    prev_short = sum(closes[-short_period - 1 : -1]) / short_period
    prev_long = sum(closes[-long_period - 1 : -1]) / long_period
    if prev_short <= prev_long and short_ma > long_ma:
        return "buy"
    if prev_short >= prev_long and short_ma < long_ma:
        return "sell"
    return None
