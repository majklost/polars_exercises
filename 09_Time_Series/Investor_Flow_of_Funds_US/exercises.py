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
# # Investor - Flow of Funds - US
#
# Check out [Investor Flow of Funds Exercises Video Tutorial](https://youtu.be/QG6WbOgC9QE) to watch a data scientist go through the exercises (in pandas).

# %% [markdown]
# ### Introduction:
#
# Special thanks to: https://github.com/rgrp for sharing the dataset.
#
# **Polars note:** pandas time series revolve around the `DatetimeIndex` (`set_index`, `resample`, ...).
# Polars has no index: the date stays an ordinary column, and the time-series functions
# (`group_by_dynamic`, `rolling`, `upsample`) take that column as an argument and expect it to be sorted.
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/datasets/investor-flow-of-funds-us/f9258c2703085a686c330f2d0a0b41c818a9b112/data/weekly.csv).
#
# The dataset is still being updated, so the link points to the April 2015 version
# that the original exercise used. That keeps the answers reproducible.

# %% [markdown]
# ### Step 3. Assign it to a variable called df

# %%

# %% [markdown]
# ### Step 4. What is the frequency of the dataset?
#
# Answer with the most common difference between two consecutive dates (a `timedelta`).
# The dates are read as text, so convert them first (`str.to_date`) without changing `df` yet.

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. Can the Date column serve as the time key?
#
# pandas would now `set_index("Date")`. Polars has no index; the date column just has to be usable as a key:
# are its values unique **and** sorted in ascending order? (Answer `True` or `False`.)
#
# (The dates are ISO strings like `2012-12-05`, so even as text they sort in date order.)

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. What is the type of the Date column?

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Convert the Date column to a date type
#
# Use `pl.Date` (the values have no time part). Overwrite `df` with the converted data
# and answer with its schema.

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Change the frequency to monthly, sum the values and assign it to monthly.
#
# Answer with a DataFrame: one row per month that has data, the `Date` column labelled with the
# **last day of the month** (as pandas' `resample("M")` does) and the sum of every other column.
#
# Hint: `group_by_dynamic` labels each window with its start; `dt.month_end()` moves it.

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. Where are the missing months?
#
# In pandas, `resample` created a row for *every* month in the range and filled the months without data
# with NaN, which then had to be dropped. Polars' `group_by_dynamic` only returns windows that contain data,
# so `monthly` has no such rows. To *see* the gaps, put the data on a regular monthly grid.

# %% [markdown]
# #### Step 9.a. Upsample monthly to one row for every month between the first and the last month
#
# Months without data get `null` values. Answer with the upsampled DataFrame (dates still month ends).

# %%
q9a = ...
check("q9a", q9a)
q9a

# %% [markdown]
# #### Step 9.b. How many months have no data?

# %%
q9b = ...
check("q9b", q9b)
q9b

# %% [markdown]
# ### Step 10. Good, now we have the monthly data. Now change the frequency to year.
#
# Sum `monthly` per year; label each year by its first day (`2012-01-01`, ...), like pandas' `resample("AS-JAN")`.

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
