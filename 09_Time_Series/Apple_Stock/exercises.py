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

# %%
# Answer checker: check("q5", q5) compares your answer with the reference solution.
from checker import check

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

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/09_Time_Series/Apple_Stock/appl_1980_2014.csv)
#
# (The same file is also in this folder: `appl_1980_2014.csv`.)

# %% [markdown]
# ### Step 3. Assign it to a variable apple

# %%

# %% [markdown]
# ### Step 4. Check out the type of the columns

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. Transform the Date column to a date type
#
# The dates have no time part, so use `pl.Date` (not `pl.Datetime`). Overwrite `apple`
# and answer with the new data type of the `Date` column.

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. Is the data sorted by date (in ascending order)?
#
# pandas would now `set_index("Date")`. Polars has no index, but the time-series functions
# need the date column sorted in ascending order. Is it? (Answer `True` or `False`.)

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Are there any duplicate dates?
#
# Answer `True` if there are duplicates, `False` otherwise.

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Oops... it seems the data starts with the most recent date. Make the first entry the oldest date.
#
# Overwrite `apple` with the sorted data. Here the order *is* the point, so check with `ordered=True`.

# %%
q8 = ...
check("q8", q8, ordered=True)
q8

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
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. What is the difference in days between the first day and the oldest

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### Step 11. How many months in the data we have?

# %%
q11 = ...
check("q11", q11)
q11

# %% [markdown]
# ### Step 12. Plot the 'Adj Close' value. Set the size of the figure to 13.5 x 9 inches

# %%

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
