"""Abstract broker interface for multiple trading platforms."""

from abc import ABC, abstractmethod
from decimal import Decimal
from typing import List, Optional

from money.models import Bar, Order, Position, Quote


class BaseBroker(ABC):
    """Interface that all broker adapters must implement."""

    @abstractmethod
    def get_account(self) -> dict:
        """Return account info (buying power, equity, etc.)."""
        pass

    @abstractmethod
    def list_positions(self) -> List[Position]:
        """Return current open positions."""
        pass

    @abstractmethod
    def place_order(self, order: Order) -> dict:
        """Place an order. Returns broker response with order id."""
        pass

    @abstractmethod
    def cancel_order(self, order_id: str) -> dict:
        """Cancel an order by id."""
        pass

    @abstractmethod
    def get_quote(self, symbol: str) -> Optional[Quote]:
        """Get latest quote for a symbol."""
        pass

    @abstractmethod
    def get_bars(
        self,
        symbol: str,
        timeframe: str,
        start: Optional[str] = None,
        end: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> List[Bar]:
        """Get OHLCV bars for a symbol. timeframe e.g. '1Min', '1Hour', '1Day'."""
        pass

    @abstractmethod
    def close_position(self, symbol: str, qty: Optional[Decimal] = None) -> dict:
        """Close position (full or partial). If qty is None, close entire position."""
        pass
