"""Command-line interface for Money."""

import argparse
from decimal import Decimal


def cmd_account(args, broker):
    acc = broker.get_account()
    print("Account:")
    for k, v in acc.items():
        print(f"  {k}: {v}")


def cmd_positions(args, broker):
    positions = broker.list_positions()
    if not positions:
        print("No open positions.")
        return
    print("Positions:")
    for p in positions:
        print(f"  {p.symbol}: qty={p.qty} avg_entry={p.avg_entry_price} current={p.current_price}")


def cmd_quote(args, broker):
    q = broker.get_quote(args.symbol)
    if not q:
        print(f"No quote for {args.symbol}")
        return
    print(f"{q.symbol}: bid={q.bid_price} ask={q.ask_price} bid_sz={q.bid_size} ask_sz={q.ask_size}")


def cmd_buy(args, broker):
    from money.trading import market_buy
    qty = Decimal(args.qty)
    result = market_buy(broker, args.symbol, qty)
    print("Order:", result)


def cmd_sell(args, broker):
    from money.trading import market_sell
    qty = Decimal(args.qty)
    result = market_sell(broker, args.symbol, qty)
    print("Order:", result)


def cmd_bars(args, broker):
    bars = broker.get_bars(args.symbol, args.timeframe, limit=args.limit)
    if not bars:
        print(f"No bars for {args.symbol}")
        return
    print(f"Last {len(bars)} bars ({args.timeframe}) for {args.symbol}:")
    for b in bars[-10:]:
        print(f"  {b.timestamp}: O={b.open} H={b.high} L={b.low} C={b.close} V={b.volume}")


def main():
    parser = argparse.ArgumentParser(description="Money — stock trading via broker APIs")
    parser.add_argument("--broker", default="alpaca", help="Broker to use (default: alpaca)")
    sub = parser.add_subparsers(dest="command", help="Commands")

    sub.add_parser("account", help="Show account info")
    p_pos = sub.add_parser("positions", help="List open positions")
    p_quote = sub.add_parser("quote", help="Get quote for symbol")
    p_quote.add_argument("symbol", help="Symbol e.g. AAPL")
    p_buy = sub.add_parser("buy", help="Market buy")
    p_buy.add_argument("symbol", help="Symbol")
    p_buy.add_argument("qty", help="Quantity")
    p_sell = sub.add_parser("sell", help="Market sell")
    p_sell.add_argument("symbol", help="Symbol")
    p_sell.add_argument("qty", help="Quantity")
    p_bars = sub.add_parser("bars", help="Get OHLCV bars")
    p_bars.add_argument("symbol", help="Symbol")
    p_bars.add_argument("--timeframe", default="1Day", help="e.g. 1Min, 1Hour, 1Day")
    p_bars.add_argument("--limit", type=int, default=30, help="Max bars")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return 0

    from money.trading import get_broker
    broker = get_broker(args.broker)

    handlers = {
        "account": cmd_account,
        "positions": cmd_positions,
        "quote": cmd_quote,
        "buy": cmd_buy,
        "sell": cmd_sell,
        "bars": cmd_bars,
    }
    handlers[args.command](args, broker)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
