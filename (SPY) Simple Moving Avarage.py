import matplotlib.pyplot as plt
import mplfinance as mpf
import numpy as np
import pandas as pd
import yfinance as yf

raw_data = yf.download("SPY", start="2016-01-01", auto_adjust=True)


if isinstance(raw_data.columns, pd.MultiIndex):
    raw_data.columns = raw_data.columns.get_level_values(0)

# Use 'Close' (already split/dividend-adjusted when auto_adjust=True)
price_col = "Close"

# Simple moving average lengths
small = 14
long = 50

raw_data[f"sma_{small}"] = raw_data[price_col].rolling(small).mean()
raw_data[f"sma_{long}"] = raw_data[price_col].rolling(long).mean()

print(f"Raw rows: {len(raw_data)}")
print(f"Rows after SMA dropna: {len(raw_data.dropna())}")
print(f"Rows dropped for SMAs: {len(raw_data) - len(raw_data.dropna())}")

# Drop initial rows without a full 50-period SMA
data = raw_data.dropna().copy()

conditions = [
    data[f"sma_{small}"] >= data[f"sma_{long}"],
    data[f"sma_{small}"] < data[f"sma_{long}"],
]
results = [1, 0]

# Long (1) when fast SMA >= slow SMA, else flat/cash (0)
data["Trading Signals"] = np.select(conditions, results)
print(data["Trading Signals"].value_counts())

data["log_returns"] = np.log(data[price_col] / data[price_col].shift(1))

# Shift signals by 1 bar so a signal formed at close t-1 applies to return t
data["strat_log_returns"] = data["Trading Signals"].shift(1) * data["log_returns"]

# Drop the first row where log_returns / strat_log_returns is NaN
data = data.dropna().copy()
print(data.head(3))

data["cum_bh_returns"] = np.exp(data["log_returns"].cumsum())
data["cum_strat_returns"] = np.exp(data["strat_log_returns"].cumsum())

plt.figure(figsize=(12, 6))
plt.plot(data.index, data["cum_bh_returns"], label="Buy and Hold")
plt.plot(data.index, data["cum_strat_returns"], label="Strategy")
plt.legend()
plt.title("Cumulative Returns")
plt.show()

sma_plots = [
    mpf.make_addplot(data[f"sma_{small}"], color="b"),
    mpf.make_addplot(data[f"sma_{long}"], color="r"),
]

mpf.plot(data, type="line", volume=False, addplot=sma_plots, figsize=(12, 8))
