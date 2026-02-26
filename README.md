# Money

Stock trading toolkit that leverages APIs from stock trading platforms. Built in Python with support for multiple brokers (starting with [Alpaca](https://alpaca.markets)).

## Features

- **Broker-agnostic interface**: Implement `BaseBroker` to add new platforms (Alpaca included).
- **Alpaca**: Paper and live trading via [Alpaca Trade API](https://alpaca.markets/docs/).
- **CLI**: Account info, positions, quotes, market buy/sell, and historical bars.
- **Trading helpers**: Market/limit orders and a simple momentum signal example.

## Setup

1. **Clone and enter the project**
   ```bash
   cd /Users/aur/money
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # or: pip install -e .
   ```

4. **Configure Alpaca (optional for live/paper)**
   - Sign up at [Alpaca](https://alpaca.markets/) and get API keys.
   - Copy `.env.example` to `.env` and set:
     - `ALPACA_API_KEY`
     - `ALPACA_SECRET_KEY`
     - `ALPACA_BASE_URL` — use `https://paper-api.alpaca.markets` for paper, `https://api.alpaca.markets` for live.

## Usage

```bash
# Account summary
money account

# List positions
money positions

# Quote for a symbol
money quote AAPL

# Historical bars
money bars AAPL --timeframe 1Day --limit 30

# Market buy/sell (requires valid API keys)
money buy AAPL 10
money sell AAPL 5
```

Use `money --help` and `money <command> --help` for more options.

## Project layout

```
money/
├── src/money/
│   ├── __init__.py
│   ├── config.py       # Env-based config
│   ├── models.py       # Order, Position, Quote, Bar
│   ├── trading.py      # Broker factory, order helpers, sample strategy
│   ├── cli.py          # CLI entrypoint
│   └── brokers/
│       ├── base.py     # Abstract broker interface
│       └── alpaca_broker.py
├── requirements.txt
├── pyproject.toml
├── setup.py
├── .env.example
└── README.md
```

## Adding another broker

Implement `money.brokers.base.BaseBroker` in a new file under `brokers/`, then register it in `trading.get_broker()`.

## Pushing to GitHub

The repo is initialized with one commit. To put it on GitHub:

1. **Create a new repository** on [GitHub](https://github.com/new) named `money` (or another name). Do **not** add a README, .gitignore, or license so the repo stays empty.

2. **Add the remote and push** (replace `YOUR_USERNAME` with your GitHub username):
   ```bash
   cd /Users/aur/money
   git remote add origin https://github.com/YOUR_USERNAME/money.git
   git branch -M main
   git push -u origin main
   ```
   If you use SSH: `git remote add origin git@github.com:YOUR_USERNAME/money.git`

Alternatively, install [GitHub CLI](https://cli.github.com/) and run:
```bash
cd /Users/aur/money
gh repo create money --private --source=. --push
```
(Use `--public` for a public repo.)

## License

MIT
