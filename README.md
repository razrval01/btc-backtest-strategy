# BTC Backtest Strategy

Simple moving average (SMA3) backtest strategy for BTC/USDT using backtrader and ccxt.

## What it does

- Fetches 100 days of BTC/USDT daily candles from Binance via ccxt
- Simulates trading with $10,000 starting capital
- Strategy: buy when price is above SMA3, sell when below
- Risk management: 10% of capital per trade

## Results

SMA3 is too short — generates many false signals. Use SMA20 or SMA50 for better results. This is a learning project demonstrating backtest mechanics.

## Setup
```
pip install backtrader ccxt pandas
```

## Run
```
python strategy.py
```

## Stack

- Python
- backtrader — strategy simulation
- ccxt — historical data from Binance
- pandas — data manipulation
