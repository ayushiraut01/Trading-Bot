# 🤖 Trading Bot

> **A CLI-based trading bot** that places `MARKET` and `LIMIT` orders on **Binance Futures Testnet (USDT-M)** using signed REST API calls — built clean, structured, and production-ready.

---

## ✨ Features

| Feature | Details |
|--------|---------|
| 🐍 **Python 3.x CLI** | Fully command-line driven, no GUI needed |
| 📈 **Order Types** | Supports `MARKET` and `LIMIT` orders |
| 🔄 **Side Support** | Both `BUY` and `SELL` directions |
| ✅ **Input Validation** | Validates all user inputs before any API call |
| 📋 **Logging** | Logs API requests, responses, and errors to file |
| 🛡️ **Error Handling** | Gracefully handles validation, API, and network failures |

---

## 🧩 Clean Architecture

```
bot/
├── client.py          →  API client layer (signs & sends requests)
├── orders.py          →  Order service layer (business logic)
├── validators.py      →  Input validation rules
└── logging_config.py  →  Logging setup & configuration
cli.py                 →  CLI entry point
```

---

## 📂 Project Structure

```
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

---

## ⚙️ Setup

### 1️⃣ Create & Activate a Virtual Environment *(recommended)*

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Export Binance Testnet Credentials

```bash
export BINANCE_API_KEY="your_testnet_api_key"
export BINANCE_API_SECRET="your_testnet_api_secret"
```

> 🌐 **Base URL:** `https://testnet.binancefuture.com`

---

## ▶️ Run Examples

### 📈 MARKET BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 📉 LIMIT SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 75000
```

### 📁 Custom Log File

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001 --log-file logs/my_run.log
```

---

## 🖥️ CLI Output

Each run prints a clean summary to the terminal:

```
 Order Request
  Symbol    : BTCUSDT
  Side      : BUY
  Type      : MARKET
  Quantity  : 0.001

 Order Response
  Order ID      : 3428597231
  Status        : FILLED
  Executed Qty  : 0.001
  Avg Price     : 67842.50

✅ Order placed successfully.
```

---

## 📋 Assumptions

- Only **USDT-M symbols** are accepted in input validation.
- `LIMIT` orders are submitted with `timeInForce=GTC` *(Good Till Cancelled)*.
- If Binance does not return `avgPrice`, output displays `N/A`.

---

## 📁 Sample Log Files

Pre-recorded logs are included in `logs/` to demonstrate expected behavior:

| File | Description |
|------|-------------|
| 📄 `logs/sample_market_order.log` | Successful MARKET order request & response |
| 📄 `logs/sample_limit_order.log` | Successful LIMIT order request & response |

---

## 🛡️ Error Handling

The bot handles all major failure modes gracefully:

- ❌ **Validation Errors** — bad symbol, missing price for LIMIT, invalid quantity
- ⚠️ **API Errors** — Binance error codes with descriptive messages
- 🌐 **Network Failures** — timeouts and connection errors caught and logged

---

## 🔮 Future Improvements

- [ ] 📊 Support for `STOP_MARKET` and `TAKE_PROFIT` order types
- [ ] 🔁 Auto-retry on transient network failures
- [ ] 📈 Live P&L tracking per session
- [ ] 🖥️ Interactive TUI mode (using `rich` or `textual`)
- [ ] ☁️ Deploy as a background service / Docker container

---

## 📜 License

This project is licensed under the **MIT License**.

---

<div align="center">

*Built with ❤️ · Python · Binance Futures Testnet API*

**⭐ Star this repo if it helped you! ⭐**

</div>
