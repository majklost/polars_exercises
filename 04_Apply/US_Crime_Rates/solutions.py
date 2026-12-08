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
import polars as pl

# %% [markdown]
# The CSV file uses old Mac line endings (only `\r`, no `\n`), which the polars CSV reader
# does not understand (it would see one very long line). The helper below downloads the file
# and fixes the line endings; `pl.read_csv` accepts the returned bytes directly.

# %%
# exercise: keep
import urllib.request


def fetch(url: str) -> bytes:
    """Download a file and turn its `\\r` line endings into `\\n`."""
    return urllib.request.urlopen(url).read().replace(b"\r", b"\n")


# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/04_Apply/US_Crime_Rates/US_Crime_Rates_1960_2014.csv).

# %% [markdown]
# ### Step 3. Assign it to a variable called crime.

# %%
url = "https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/04_Apply/US_Crime_Rates/US_Crime_Rates_1960_2014.csv"
crime = pl.read_csv(fetch(url))
crime.head()

# %% [markdown]
# ### Step 4. What is the type of the columns?

# %%
q4 = crime.schema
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
crime = crime.with_columns(Year=pl.date(pl.col("Year"), 1, 1))
q5 = crime
q5

# %%
# or via a string (shown on a small Series, `crime` is already converted):
# crime.with_columns(pl.col("Year").cast(pl.String).str.to_date("%Y"))
pl.Series("Year", [1960, 1961]).cast(pl.String).str.to_date("%Y")

# %% [markdown]
# ### Step 6. Set the Year column as the index of the dataframe
#
# Polars note: there is no index, `Year` simply stays a normal column. What matters for time
# series operations (like `group_by_dynamic` in Step 8) is that the data is **sorted** by the
# time column. Is `crime` sorted by `Year`? (Answer `True` or `False`.)

# %%
q6 = crime["Year"].is_sorted()
q6

# %% [markdown]
# ### Step 7. Delete the Total column
#
# Overwrite `crime` and answer with the whole DataFrame.

# %%
crime = crime.drop("Total")
q7 = crime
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
crimes = crime.group_by_dynamic("Year", every="10y").agg(
    pl.col("Population").max(),
    pl.exclude("Year", "Population").sum(),
)
q8 = crimes
q8

# %%
# with an ordinary group_by (the order of the groups is arbitrary, so sort)
(
    crime.group_by(pl.col("Year").dt.truncate("10y"))
    .agg(pl.col("Population").max(), pl.exclude("Year", "Population").sum())
    .sort("Year")
)

# %% [markdown]
# ### Step 9. What is the most dangerous decade to live in the US?
#
# For every column of `crimes` (except `Year`) find the decade in which it was the largest.
# Answer with a one-row DataFrame with the same column names as `crimes` (without `Year`),
# each holding the start date of that decade.
# Hint: `pl.col("Year").get(pl.col("Violent").arg_max())` picks the `Year` of the row where
# `Violent` is the largest; you can build such an expression for every column in a list comprehension.

# %%
q9 = crimes.select(
    pl.col("Year").get(pl.col(c).arg_max()).alias(c) for c in crimes.columns if c != "Year"
)
q9  # apparently the 90s was a pretty dangerous time in the US

# %%
# or: sort by the column and take the first Year
crimes.select(
    pl.col("Year").sort_by(c, descending=True).first().alias(c)
    for c in crimes.columns
    if c != "Year"
)
