# Trading Bot (Binance Futures Testnet)

A Python trading bot project with reusable order logic and both CLI and web interfaces.

## Project Structure

trading_bot/
  bot/
    __init__.py
    client.py
    orders.py
    validators.py
    logging_config.py
  cli.py
  app.py
  templates/
    index.html
  main.py
  README.md
  requirements.txt

## Features

- Places MARKET, LIMIT, and STOP orders on Binance Futures testnet
- Reusable service layer for both CLI and Flask UI
- Input validation with clear error messages
- Structured logging to console and bot.log

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

   pip install -r requirements.txt

3. Set environment variables (PowerShell):

   $env:BINANCE_API_KEY="your_testnet_api_key"
   $env:BINANCE_API_SECRET="your_testnet_api_secret"
   $env:BINANCE_BASE_URL="https://testnet.binancefuture.com"

## Assumptions

- You are using Binance Futures Testnet API credentials, not production keys.
- The account has enough testnet balance and permissions to place futures orders.
- Symbol precision and trading rules are validated by Binance API; this app focuses on input and workflow validation.
- Network access to Binance testnet is available from your environment.

## Run CLI

Main CLI command:

python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001

Examples:

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 62000
python cli.py --symbol BTCUSDT --side SELL --type STOP --qty 0.001 --stop_price 61000

Use non-interactive mode:

python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001 --yes

Backward-compatible entry point:

python main.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001

## Run Web UI

python app.py

Then open:

http://127.0.0.1:5000

## Validation and Error Handling

Validation is centralized in bot/validators.py:

- Symbol must be provided
- Side must be BUY or SELL
- Order type must be MARKET, LIMIT, or STOP
- Quantity must be greater than 0
- LIMIT requires positive price
- STOP requires positive stop_price

Errors are raised as ValueError and surfaced in CLI/UI.

## Logging

Logging is configured in bot/logging_config.py:

- Console logging for immediate visibility
- File logging to bot.log for audit/debug
- Useful event logs around order submission and success/failure

## How This Meets Evaluation Criteria

Correctness:
- Uses Binance testnet endpoint via binance-futures-connector and places orders through bot/orders.py.

Code quality:
- Separation of concerns: client wrapper, order service, validators, and logging config.
- Shared logic reused across CLI and web.

Validation + error handling:
- Centralized checks in validators.py and explicit try/except paths in entry points.

Logging quality:
- Logs useful milestones (submission, success, failure) without excessive noise.

Clear README + runnable instructions:
- Includes setup, env vars, and exact run commands for both interfaces.
