# Binance Futures Testnet Trading Bot

This is a simple Python CLI trading bot that places orders on Binance Futures Testnet.

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI input using argparse
- Logging of requests and responses
- Error handling

## Setup

1. Clone repository
2. Install dependencies

pip install -r requirements.txt

3. Create .env file

BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key

## Run examples

MARKET order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

LIMIT order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 70000