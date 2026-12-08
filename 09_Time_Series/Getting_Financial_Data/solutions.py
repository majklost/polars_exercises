# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.8
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Getting Financial Data

# %% [markdown]
# ### Introduction:
#
# This time you will work with daily stock prices of several companies.
#
# The original (pandas) exercise downloaded them with `pandas_datareader` and an AlphaVantage API key.
# That no longer works reliably, and free stock-price sources keep changing or blocking scripts.
# So this exercise ships a **snapshot** in the `data/` folder: one CSV per ticker
# (`AAPL.csv`, `AMZN.csv`, `IBM.csv`, `MSFT.csv`), daily `open/high/low/close/volume`
# from July 2014 to June 2017, newest day first, just like the API returned it.
# (Source: the "S&P 500 stock data" Kaggle dataset by Cam Nugent, originally from Yahoo Finance.
# Prices are not adjusted for later splits.)
#
# If you want fresh data, a package such as `yfinance` can download it into pandas;
# `pl.from_pandas(...)` then turns it into a polars DataFrame.
#
# ### Step 1. Import the necessary libraries

# %%
import polars as pl

# package for dates
import datetime as dt

# %% [markdown]
# ### Step 2. Create your time range (start and end variables). The start date should be 2015-01-01 and the end 2016-12-31.
#
# Use `datetime.date` values: the data has no time part.

# %%
start = dt.date(2015, 1, 1)
end = dt.date(2016, 12, 31)

start

# %% [markdown]
# ### Step 3. Have a look at the data files
#
# The files are in `data/<TICKER>.csv`. Read `data/AAPL.csv` and look at the first rows:
# which way is it ordered, and what type does the `date` column get?
# (Hint: `try_parse_dates=True` makes `read_csv` parse ISO dates.)

# %%
pl.read_csv("data/AAPL.csv", try_parse_dates=True).head()

# %% [markdown]
# ### Step 4. Read the daily time series for the Apple stock (ticker symbol AAPL) between start and end, assign it to df_apple and print it.
#
# Keep only the rows from `start` to `end` (both included), with `date` as a `pl.Date` column.
# Keep the file's order (newest first) for now.

# %%
df_apple = pl.read_csv("data/AAPL.csv", try_parse_dates=True).filter(
    pl.col("date").is_between(start, end)
)
q4 = df_apple
df_apple

# %%
# or lazily: scan_csv + filter only reads what is needed
pl.scan_csv("data/AAPL.csv", try_parse_dates=True).filter(pl.col("date").is_between(start, end)).collect()

# %% [markdown]
# ### Step 5. Add a new column "stock" to the dataframe and add the ticker symbol

# %%
df_apple = df_apple.with_columns(stock=pl.lit("AAPL"))
q5 = df_apple
df_apple

# %% [markdown]
# ### Step 6. Repeat the two previous steps for a few other stocks, always creating a new dataframe: Amazon, IBM and Microsoft. (Ticker symbols AMZN, IBM and MSFT.)
#
# (The original used Tesla; Tesla is not in the snapshot.) Name them `df_amazon`, `df_ibm`, `df_microsoft`.
#
# Writing the same code three times is a hint that a small function would help.

# %%
def read_stock(ticker: str) -> pl.DataFrame:
    return (
        pl.read_csv(f"data/{ticker}.csv", try_parse_dates=True)
        .filter(pl.col("date").is_between(start, end))
        .with_columns(stock=pl.lit(ticker))
    )


df_amazon = read_stock("AMZN")
df_ibm = read_stock("IBM")
df_microsoft = read_stock("MSFT")

# %% [markdown]
# ### Step 7. Combine the four separate DataFrames into one combined DataFrame df that holds the information for all four stocks

# %%
df = pl.concat([df_apple, df_amazon, df_ibm, df_microsoft])
q7 = df
df

# %% [markdown]
# ### Step 8. Make `stock` and `date` the key of the data
#
# pandas moves `stock` into a (multi-level) index together with the date. Polars has no index:
# the key simply consists of ordinary columns.

# %% [markdown]
# #### Step 8.a. Put `stock` and `date` as the first two columns and sort the rows by stock, then by date (oldest first). Overwrite `df`.
#
# The order is the point here, so check with `ordered=True`.

# %%
df = df.select("stock", "date", pl.exclude("stock", "date")).sort("stock", "date")
q8a = df
df

# %% [markdown]
# #### Step 8.b. Is the pair (`stock`, `date`) unique, i.e. a valid key? (Answer `True` or `False`.)

# %%
q8b = not df.select("stock", "date").is_duplicated().any()
q8b

# %%
# or: the number of unique pairs equals the number of rows
df.select("stock", "date").n_unique() == df.height

# %% [markdown]
# ### Step 9. Create a DataFrame called vol, with the volume values.
#
# Keep the key columns: `vol` has the columns `stock`, `date` and `volume`.

# %%
vol = df.select("stock", "date", "volume")
q9 = vol
vol

# %% [markdown]
# ### Step 10. Aggregate the data of volume to weekly.
#
# Weeks start on Monday. Answer in "long" format: a DataFrame with columns `stock`, `week`
# (the date of the Monday that starts the week) and `volume` (the total), one row per stock and week.
#
# Hint: be careful not to sum data from the same week number of different years. The pandas solution
# builds `(year, week number)` pairs; `group_by_dynamic(..., every="1w", group_by="stock")` or `dt.truncate("1w")`
# labels every week with its own date instead, so this problem cannot happen.

# %%
weekly = (
    vol.group_by_dynamic("date", every="1w", group_by="stock")
    .agg(pl.col("volume").sum())
    .rename({"date": "week"})
)
q10 = weekly
weekly

# %%
# or with a plain group_by on the truncated date
vol.group_by("stock", week=pl.col("date").dt.truncate("1w")).agg(pl.col("volume").sum()).sort("stock", "week")

# %%
# the "wide" table of the pandas solution: one column per stock
weekly.pivot(on="stock", index="week", values="volume").sort("week")

# %%
# Why year + week number is risky: ISO week numbers belong to the ISO year, not the calendar year.
# 2016-01-01 is a Friday in ISO week 53 of 2015, so (year, week) = (2016, 53) is a week that does not exist.
vol.filter(pl.col("date") == dt.date(2016, 1, 1)).select(
    "date", year=pl.col("date").dt.year(), iso_year=pl.col("date").dt.iso_year(), week=pl.col("date").dt.week()
).unique()

# %% [markdown]
# ### Step 11. Find all the volume traded in the year of 2015
#
# Answer with a DataFrame with columns `stock` and `volume`, one row per stock.

# %%
q11 = vol.filter(pl.col("date").dt.year() == 2015).group_by("stock").agg(pl.col("volume").sum())
q11

# %%
# or with group_by_dynamic per year, then keep 2015
(
    vol.group_by_dynamic("date", every="1y", group_by="stock")
    .agg(pl.col("volume").sum())
    .filter(pl.col("date") == dt.date(2015, 1, 1))
)
