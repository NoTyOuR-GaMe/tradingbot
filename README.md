# Binance Futures Trading Bot (Testnet)

## Overview
This is a simple Python-based trading bot that places MARKET and LIMIT orders on Binance Futures Testnet.

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input
- Input validation
- Logging of orders and errors

## Setup Instructions

### 1. Clone Repository
git clone <your-repo-link>

### 2. Install Dependencies
pip install -r requirements.txt

### 3. Add API Keys
Create a `.env` file:

API_KEY=your_api_key  
API_SECRET=your_secret_key  

### 4. Run the Bot

#### MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

#### LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 75000

## Project Structure
tradingbot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── .env
├── requirements.txt
├── bot.log

## Logs
All API requests, responses, and errors are logged in:
bot.log

## Assumptions
- Binance Futures Testnet is used
- User provides correct symbol and quantity
- Price rules are followed for LIMIT orders
