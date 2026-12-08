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
# # Apple Stock
#
# Check out [Apple Stock Exercises Video Tutorial](https://youtu.be/wpXkR_IZcug) to watch a data scientist go through the exercises (in pandas).

# %% [markdown]
# ### Introduction:
#
# We are going to use Apple's stock price.
#
# **Polars note:** pandas time series revolve around the `DatetimeIndex` (`set_index`, `resample`, ...).
# Polars has no index: the date stays an ordinary column, and the time-series functions
# (`group_by_dynamic`, `rolling`, `upsample`) take that column as an argument and expect it to be **sorted**.
#
# ### Step 1. Import the necessary libraries

# %%
import polars as pl

# visualization
import matplotlib.pyplot as plt

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/09_Time_Series/Apple_Stock/appl_1980_2014.csv)
#
# (The same file is also in this folder: `appl_1980_2014.csv`.)

# %% [markdown]
# ### Step 3. Assign it to a variable apple

# %%
url = "https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/09_Time_Series/Apple_Stock/appl_1980_2014.csv"
apple = pl.read_csv(url)

apple.head()

# %% [markdown]
# ### Step 4. Check out the type of the columns

# %%
q4 = apple.schema
q4

# %% [markdown]
# ### Step 5. Transform the Date column to a date type
#
# The dates have no time part, so use `pl.Date` (not `pl.Datetime`). Overwrite `apple`
# and answer with the new data type of the `Date` column.

# %%
apple = apple.with_columns(pl.col("Date").str.to_date("%Y-%m-%d"))
q5 = apple.schema["Date"]
q5

# %%
# or let read_csv parse the dates right away
pl.read_csv(url, try_parse_dates=True).schema["Date"]

# %% [markdown]
# ### Step 6. Is the data sorted by date (in ascending order)?
#
# pandas would now `set_index("Date")`. Polars has no index, but the time-series functions
# need the date column sorted in ascending order. Is it? (Answer `True` or `False`.)

# %%
q6 = apple["Date"].is_sorted()
q6

# %% [markdown]
# ### Step 7. Are there any duplicate dates?
#
# Answer `True` if there are duplicates, `False` otherwise.

# %%
# NO! All are unique
q7 = apple["Date"].is_duplicated().any()
q7

# %%
# or compare the number of distinct dates with the number of rows
apple["Date"].n_unique() != apple.height

# %% [markdown]
# ### Step 8. Oops... it seems the data starts with the most recent date. Make the first entry the oldest date.
#
# Overwrite `apple` with the sorted data. Here the order *is* the point, so check with `ordered=True`.

# %%
apple = apple.sort("Date")
q8 = apple
q8.head()

# %%
# polars remembers that the column is sorted (it uses this to pick faster algorithms)
apple["Date"].flags

# %% [markdown]
# ### Step 9. Get the mean of every column per month, labelled by the last business day of the month
#
# This is pandas' `resample("BM").mean()`. Answer with a DataFrame: a `Date` column holding the
# **last business day (Mon–Fri) of each month** (holidays are ignored, as in pandas) and the mean of
# every other column, one row per month.
#
# Hint: `group_by_dynamic("Date", every="1mo")` (or a plain `group_by` on the month) does the grouping.
# Its label is the *start* of the window; `dt.month_end()` and `dt.add_business_days(0, roll="backward")`
# move it to the last business day.

# %%
apple_month = (
    apple.group_by_dynamic("Date", every="1mo")
    .agg(pl.exclude("Date").mean())
    .with_columns(pl.col("Date").dt.month_end().dt.add_business_days(0, roll="backward"))
)
q9 = apple_month
q9.head()

# %%
# or with a plain group_by on the computed label
(
    apple.group_by(pl.col("Date").dt.month_end().dt.add_business_days(0, roll="backward"))
    .agg(pl.exclude("Date").mean())
    .sort("Date")
    .head()
)

# %%
# Polars note: the last *trading* day is not always the last business day. When May 31 is
# Memorial Day (a Monday) the exchange is closed, so max("Date") of the month differs:
(
    apple.group_by_dynamic("Date", every="1mo")
    .agg(last_trading_day=pl.col("Date").max())
    .with_columns(
        last_business_day=pl.col("Date").dt.month_end().dt.add_business_days(0, roll="backward")
    )
    .filter(pl.col("last_trading_day") != pl.col("last_business_day"))
    .head()
)

# %% [markdown]
# ### Step 10. What is the difference in days between the first day and the oldest

# %%
q10 = (apple["Date"].max() - apple["Date"].min()).days
q10

# %%
# or inside an expression: subtracting dates gives a Duration
apple.select((pl.col("Date").max() - pl.col("Date").min()).dt.total_days()).item()

# %% [markdown]
# ### Step 11. How many months in the data we have?

# %%
q11 = apple_month.height
q11

# %%
# or count the distinct months directly
apple["Date"].dt.truncate("1mo").n_unique()

# %% [markdown]
# ### Step 12. Plot the 'Adj Close' value. Set the size of the figure to 13.5 x 9 inches

# %%
fig, ax = plt.subplots(figsize=(13.5, 9))
ax.plot(apple["Date"], apple["Adj Close"])
ax.set_title("Apple Stock")

# %%
# or with polars' built-in (Altair) plotting; Altair sizes are in pixels.
# Altair refuses more than 5000 rows by default, so lift that limit first.
import altair as alt

alt.data_transformers.disable_max_rows()
apple.plot.line(x="Date", y="Adj Close").properties(title="Apple Stock", width=1000, height=650)

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
