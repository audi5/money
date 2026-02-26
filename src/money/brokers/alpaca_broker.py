"""Alpaca Markets API broker adapter."""

from decimal import Decimal
from typing import List, Optional

from money.brokers.base import BaseBroker
from money.config import ALPACA_API_KEY, ALPACA_BASE_URL, ALPACA_SECRET_KEY
from money.models import Bar, Order, OrderSide, OrderType, Position, Quote, TimeInForce


class AlpacaBroker(BaseBroker):
    """Broker implementation using Alpaca Trade API (paper and live)."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        secret_key: Optional[str] = None,
        base_url: Optional[str] = None,
    ):
        self._api_key = api_key or ALPACA_API_KEY
        self._secret_key = secret_key or ALPACA_SECRET_KEY
        self._base_url = base_url or ALPACA_BASE_URL
        self._api = None

    def _get_api(self):
        if self._api is None:
            try:
                import alpaca_trade_api as tradeapi
            except ImportError:
                raise ImportError("Install alpaca-trade-api: pip install alpaca-trade-api")
            if not self._api_key or not self._secret_key:
                raise ValueError("Set ALPACA_API_KEY and ALPACA_SECRET_KEY in .env")
            self._api = tradeapi.REST(
                self._api_key,
                self._secret_key,
                self._base_url,
                api_version="v2",
            )
        return self._api

    def get_account(self) -> dict:
        acc = self._get_api().get_account()
        return {
            "id": acc.id,
            "status": acc.status,
            "equity": Decimal(acc.equity),
            "cash": Decimal(acc.cash),
            "buying_power": Decimal(acc.buying_power),
        }

    def list_positions(self) -> List[Position]:
        raw = self._get_api().list_positions()
        return [
            Position(
                symbol=p.symbol,
                qty=Decimal(p.qty),
                avg_entry_price=Decimal(p.avg_entry_price),
                current_price=Decimal(p.current_price) if p.current_price else None,
                market_value=Decimal(p.market_value) if p.market_value else None,
                unrealized_pl=Decimal(p.unrealized_pl) if p.unrealized_pl else None,
            )
            for p in raw
        ]

    def place_order(self, order: Order) -> dict:
        api = self._get_api()
        kwargs = {
            "symbol": order.symbol,
            "qty": float(order.qty),
            "side": order.side.value,
            "type": order.order_type.value,
            "time_in_force": order.time_in_force.value,
        }
        if order.limit_price is not None:
            kwargs["limit_price"] = float(order.limit_price)
        if order.stop_price is not None:
            kwargs["stop_price"] = float(order.stop_price)
        if order.client_order_id:
            kwargs["client_order_id"] = order.client_order_id
        result = api.submit_order(**kwargs)
        return {"id": str(result.id), "symbol": result.symbol, "status": result.status}

    def cancel_order(self, order_id: str) -> dict:
        self._get_api().cancel_order(order_id)
        return {"id": order_id, "status": "canceled"}

    def get_quote(self, symbol: str) -> Optional[Quote]:
        try:
            q = self._get_api().get_latest_quote(symbol)
            if q is None:
                return None
            return Quote(
                symbol=symbol,
                bid_price=Decimal(str(q.bid_price)),
                ask_price=Decimal(str(q.ask_price)),
                bid_size=int(q.bid_size),
                ask_size=int(q.ask_size),
                timestamp=q.timestamp,
            )
        except Exception:
            return None

    def get_bars(
        self,
        symbol: str,
        timeframe: str,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[Bar]:
        api = self._get_api()
        df = api.get_bars(
            symbol,
            timeframe,
            start=start,
            end=end,
            limit=limit or 100,
        ).df
        if df is None or df.empty:
            return []
        df = df.tz_localize(None) if df.index.tz else df
        return [
            Bar(
                symbol=symbol,
                open=Decimal(str(row["open"])),
                high=Decimal(str(row["high"])),
                low=Decimal(str(row["low"])),
                close=Decimal(str(row["close"])),
                volume=int(row["volume"]),
                timestamp=str(ts),
            )
            for ts, row in df.iterrows()
        ]

    def close_position(self, symbol: str, qty: Optional[Decimal] = None) -> dict:
        api = self._get_api()
        if qty is not None:
            pos = next((p for p in api.list_positions() if p.symbol == symbol), None)
            if pos is None:
                return {"symbol": symbol, "status": "no_position"}
            side = "sell" if Decimal(pos.qty) > 0 else "buy"
            order = api.submit_order(
                symbol=symbol,
                qty=abs(float(qty)),
                side=side,
                type="market",
                time_in_force="day",
            )
            return {"id": str(order.id), "symbol": symbol, "status": order.status}
        result = api.close_position(symbol)
        return {"symbol": symbol, "status": getattr(result, "status", "closed")}
