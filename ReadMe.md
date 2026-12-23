# SMA Crossover Backtest (SPY)

A  Python backtest implementing a Simple Moving Average (SMA) Crossover strategy on SPY.

## Strategy Overview

This strategy uses a short-term SMA ("14" days) and a long-term SMA ("50" days) to switch between holding the asset and holding cash:

- Long / Hold ("1"): Short-term SMA is greater than or equal to long-term SMA ("sma_14 >= sma_50").
- Cash / Flat ("0"): Short-term SMA is less than long-term SMA ("sma_14 < sma_50").

> Note:  This baseline strategy can underperform simple buy and hold in strong bull markets, though holding cash during downtrends may reduce drawdown or volatility.

## How It Works

1. Fetch Market Data: Downloads historical "SPY" price data starting from "2016-01-01" using "yfinance".
2. Compute Indicators: Calculates rolling "14"-day and "50"-day moving averages and drops initial "NaN" rows (the first "49" rows needed to warm up the "50"-day window).
3. Generate Signals: Assigns "1" (long) when "sma_14 >= sma_50" and "0" (cash) otherwise.
4. Calculate Log Returns: Computes daily logarithmic returns ("log(P_t / P_{t-1})"), applies the trading signal to get strategy log returns, and converts cumulative log returns back to growth multiples via "exp(cumsum)".
5. Visualize: Plots cumulative returns (Strategy vs. Buy & Hold) and price with SMA overlays using "matplotlib" and "mplfinance".

## Installation

CMD
pip install pandas numpy yfinance matplotlib seaborn mplfinance
