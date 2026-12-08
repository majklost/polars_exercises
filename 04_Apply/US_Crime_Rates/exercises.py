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
# # United States - Crime Rates - 1960 - 2014
#
# Check out [Crime Rates Exercises Video Tutorial](https://youtu.be/46lmk1JvcWA) to watch a data scientist go through the exercises (in pandas).

# %% [markdown]
# ### Introduction:
#
# This time you will work with yearly crime statistics of the United States.
#
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# The CSV file uses old Mac line endings (only `\r`, no `\n`), which the polars CSV reader
# does not understand (it would see one very long line). The helper below downloads the file
# and fixes the line endings; `pl.read_csv` accepts the returned bytes directly.

# %%
import urllib.request


def fetch(url: str) -> bytes:
    """Download a file and turn its `\\r` line endings into `\\n`."""
    return urllib.request.urlopen(url).read().replace(b"\r", b"\n")


# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/04_Apply/US_Crime_Rates/US_Crime_Rates_1960_2014.csv).

# %% [markdown]
# ### Step 3. Assign it to a variable called crime.

# %%

# %% [markdown]
# ### Step 4. What is the type of the columns?

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ##### Have you noticed that the type of Year is Int64? Polars has special types to work with dates and time series. Let's use one.
#
# ### Step 5. Convert the type of the column Year to `pl.Date`
#
# Every year becomes January 1st of that year (`1960` -> `1960-01-01`). Overwrite `crime`
# and answer with the whole DataFrame.
# Hint: `pl.date(year, month, day)` builds a date from expressions; or go through a string
# and `.str.to_date` with the format `"%Y"`. Careful: `pl.date(...)` names its result `date`,
# so give it the name `Year` (`.alias("Year")` or `with_columns(Year=...)`).

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. Set the Year column as the index of the dataframe
#
# Polars note: there is no index, `Year` simply stays a normal column. What matters for time
# series operations (like `group_by_dynamic` in Step 8) is that the data is **sorted** by the
# time column. Is `crime` sorted by `Year`? (Answer `True` or `False`.)

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Delete the Total column
#
# Overwrite `crime` and answer with the whole DataFrame.

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Group the year by decades and sum the values
#
# #### Pay attention to the Population column number, summing this column is a mistake
#
# Take the maximum `Population` of each decade instead, and sum all the other columns.
# Assign the result to `crimes`: one row per decade, the decade in a `Year` column as a date
# (the start of the decade: `1960-01-01`, `1970-01-01`, ...), then the other columns with their
# original names.
#
# Hint: `crime.group_by_dynamic("Year", every="10y")` is the polars counterpart of pandas'
# `resample`. Alternatively `group_by` a decade expression such as `pl.col("Year").dt.truncate("10y")`.
# `pl.exclude(...)` selects all columns except the given ones.

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. What is the most dangerous decade to live in the US?
#
# For every column of `crimes` (except `Year`) find the decade in which it was the largest.
# Answer with a one-row DataFrame with the same column names as `crimes` (without `Year`),
# each holding the start date of that decade.
# Hint: `pl.col("Year").get(pl.col("Violent").arg_max())` picks the `Year` of the row where
# `Violent` is the largest; you can build such an expression for every column in a list comprehension.

# %%
q9 = ...
check("q9", q9)
q9
