# Binance Futures Testnet Trading Bot (Python)

A small CLI-based trading bot that places **MARKET** and **LIMIT** orders on **Binance Futures Testnet (USDT-M)** using signed REST API calls.

## Features

- Python 3.x CLI tool
- Places `MARKET` and `LIMIT` orders
- Supports `BUY` and `SELL`
- Validates user inputs before API call
- Clean structure:
  - API client layer
  - Order service layer
  - CLI layer
  - Validators + logging config
- Logs API requests, responses, and errors to file
- Handles validation errors, API errors, and network failures

## Project Structure

```text
.
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
├── cli.py
├── logs/
│   ├── sample_limit_order.log
│   └── sample_market_order.log
├── README.md
└── requirements.txt
```

## Setup

1. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Export Binance Futures Testnet credentials:

```bash
export BINANCE_API_KEY="your_testnet_api_key"
export BINANCE_API_SECRET="your_testnet_api_secret"
```

> Base URL used by the app: `https://testnet.binancefuture.com`

## Run Examples

### MARKET BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 75000
```

### Custom log file

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-file logs/my_run.log
```

## Output

The CLI prints:

- order request summary
- key response values (`orderId`, `status`, `executedQty`, `avgPrice`)
- success/failure message

## Assumptions

- Only **USDT-M** symbols are considered in input validation.
- `LIMIT` orders are submitted with `timeInForce=GTC`.
- If Binance does not return `avgPrice`, output shows `N/A`.

## Log Files Included

Sample run logs are provided in `logs/`:

- `logs/sample_market_order.log`
- `logs/sample_limit_order.log`

These demonstrate the expected request/response logging format for successful MARKET and LIMIT orders.
