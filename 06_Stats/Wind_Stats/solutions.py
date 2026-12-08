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
# # Wind Statistics
#
# Check out [Wind Statistics Exercises Video Tutorial](https://youtu.be/2x3WsWiNV18) to watch a data scientist go through the exercises (in pandas)

# %% [markdown]
# ### Introduction:
#
# The data have been modified to contain some missing values, identified by NaN.
#
# You should be able to perform all of these operations without using
# a for loop or other looping construct.
#
# 1. The data in 'wind.data' has the following format:
#
# ```
# Yr Mo Dy   RPT   VAL   ROS   KIL   SHA   BIR   DUB   CLA   MUL   CLO   BEL   MAL
# 61  1  1 15.04 14.96 13.17  9.29   NaN  9.87 13.67 10.25 10.83 12.58 18.50 15.04
# 61  1  2 14.71   NaN 10.83  6.50 12.62  7.67 11.50 10.04  9.79  9.67 17.54 13.83
# 61  1  3 18.50 16.88 12.33 10.13 11.17  6.17 11.25   NaN  8.50  7.67 12.75 12.71
# ```
#
#    The first three columns are year, month and day. The
#    remaining 12 columns are average windspeeds in knots at 12
#    locations in Ireland on that day.
#
#    More information about the dataset go [here](wind.desc).

# %% [markdown]
# ### Step 1. Import the necessary libraries

# %%
import datetime as dt

import polars as pl
import polars.selectors as cs

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/06_Stats/Wind_Stats/wind.data)

# %% [markdown]
# ### Step 3. Assign it to a variable called data and replace the first 3 columns by a proper date column called `Yr_Mo_Dy`.
#
# The result has the columns `Yr_Mo_Dy` (dtype `pl.Date`) followed by the 12 locations (`Float64`).
#
# Hints:
# * The columns are separated by a varying number of spaces, which `pl.read_csv` cannot handle
#   (its separator is a single character). One way: read every line as a single string
#   (use a separator that never occurs in the file, e.g. `"\t"`; the header line becomes the column name),
#   split it with `.str.extract_all(r"\S+")` and turn the list into columns with
#   `.list.to_struct(fields=...)` + `unnest`.
# * Build the date like pandas does: join year, month and day into one string and parse it with
#   `.str.to_date("%y %m %d")` (`%y` = two-digit year).
# * **Polars note:** casting the text `"NaN"` to a float gives the floating point value NaN, which polars
#   does **not** treat as missing (`null`). Convert them with `.fill_nan(None)`, so that `null_count`,
#   `mean`, ... ignore them.

# %%
url = "https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/06_Stats/Wind_Stats/wind.data"

raw = pl.read_csv(url, separator="\t")  # one string column, named after the header line
names = raw.columns[0].split()  # ['Yr', 'Mo', 'Dy', 'RPT', ...]
locations = names[3:]

data = (
    raw.select(pl.first().str.extract_all(r"\S+").list.to_struct(fields=names))
    .unnest(pl.first())
    .select(
        pl.concat_str("Yr", "Mo", "Dy", separator=" ").str.to_date("%y %m %d").alias("Yr_Mo_Dy"),
        pl.col(locations).cast(pl.Float64).fill_nan(None),
    )
)
q3 = data
q3

# %%
# Alternative: the file is fixed width (Fortran format i2, 2i3, 12f6.2), so slicing works too
line = pl.col("line")
(
    pl.read_csv(url, separator="\t", new_columns=["line"])
    .select(
        pl.concat_str(line.str.slice(0, 2), line.str.slice(2, 3).str.strip_chars(),
                      line.str.slice(5, 3).str.strip_chars(), separator=" ")
        .str.to_date("%y %m %d").alias("Yr_Mo_Dy"),
        *[line.str.slice(8 + 6 * i, 6).str.strip_chars().cast(pl.Float64).fill_nan(None).alias(loc)
          for i, loc in enumerate(locations)],
    )
)

# %% [markdown]
# ### Step 4. Year 2061? Do we really have data from this year? Fix it.
#
# The data are from 1961-1978, but `%y` maps the two-digit years 00-69 to 2000-2069.
# Overwrite `data` with the corrected dates. Hint: `pl.when(...)` and `.dt.offset_by("-100y")`.

# %%
data = data.with_columns(
    pl.when(pl.col("Yr_Mo_Dy").dt.year() > 1989)
    .then(pl.col("Yr_Mo_Dy").dt.offset_by("-100y"))
    .otherwise(pl.col("Yr_Mo_Dy"))
)
q4 = data
q4

# %% [markdown]
# ### Step 5. Set the right dates as the index. Pay attention at the data type, it should be a date.
#
# Polars has no index: `Yr_Mo_Dy` simply stays the first column. Make sure the data is sorted by it
# (time based operations like `group_by_dynamic` need that) and answer with the dtype of `Yr_Mo_Dy`.

# %%
data = data.sort("Yr_Mo_Dy")
q5 = data.schema["Yr_Mo_Dy"]
q5

# %% [markdown]
# ### Step 6. Compute how many values are missing for each location over the entire record.
# #### They should be ignored in all calculations below.
#
# Answer with a one-row DataFrame with one column per location.

# %%
q6 = data.select(cs.float().null_count())
q6

# %% [markdown]
# ### Step 7. Compute how many non-missing values there are in total.
#
# A single number.

# %%
q7 = data.select(cs.float().count()).sum_horizontal().item()
q7

# %% [markdown]
# ### Step 8. Calculate the mean windspeeds of the windspeeds over all the locations and all the times.
# #### A single number for the entire dataset.
#
# Hint: `unpivot` turns the 12 location columns into a long table with one value per row.

# %%
long = data.unpivot(index="Yr_Mo_Dy", variable_name="location", value_name="wind")
q8 = long["wind"].mean()
q8

# %%
# or: total sum / number of non-missing values
data.select(cs.float().sum()).sum_horizontal().item() / q7

# %% [markdown]
# ### Step 9. Create a DataFrame called loc_stats and calculate the min, max and mean windspeeds and standard deviations of the windspeeds at each location over all the days
#
# #### A different set of numbers for each location.
#
# One row per location, columns `location`, `min`, `max`, `mean`, `std` (row order does not matter).

# %%
wind = pl.col("wind")
loc_stats = long.group_by("location").agg(
    min=wind.min(), max=wind.max(), mean=wind.mean(), std=wind.std()
)
q9 = loc_stats
q9

# %%
# describe() gives the same numbers in a wide form (one column per location)
data.select(cs.float()).describe()

# %% [markdown]
# ### Step 10. Create a DataFrame called day_stats and calculate the min, max and mean windspeed and standard deviations of the windspeeds across all the locations at each day.
#
# #### A different set of numbers for each day.
#
# Columns `Yr_Mo_Dy`, `min`, `max`, `mean`, `std`. Hint: horizontal expressions
# (`pl.min_horizontal`, ...) work across columns within a row. There is no `std_horizontal`,
# but you can collect the values of a row into a list with `pl.concat_list`.

# %%
day_stats = data.select(
    "Yr_Mo_Dy",
    min=pl.min_horizontal(cs.float()),
    max=pl.max_horizontal(cs.float()),
    mean=pl.mean_horizontal(cs.float()),
    std=pl.concat_list(cs.float()).list.std(),
)
q10 = day_stats
q10

# %%
# or via the long table: group by the day
long.group_by("Yr_Mo_Dy").agg(min=wind.min(), max=wind.max(), mean=wind.mean(), std=wind.std())

# %% [markdown]
# ### Step 11. Find the average windspeed in January for each location.
# #### Treat January 1961 and January 1962 both as January.
#
# Answer with a one-row DataFrame with one column per location.

# %%
q11 = data.filter(pl.col("Yr_Mo_Dy").dt.month() == 1).select(cs.float().mean())
q11

# %% [markdown]
# ### Step 12. Downsample the record to a yearly frequency for each location.
#
# One row per year with the mean of every location. Identify the year by its first day
# (a `Date`, e.g. `1961-01-01`) in the column `Yr_Mo_Dy`.
# Hint: `group_by_dynamic` (or `group_by` on `.dt.truncate(...)`).

# %%
q12 = data.group_by_dynamic("Yr_Mo_Dy", every="1y").agg(cs.float().mean())
q12

# %%
# or with a plain group_by on the truncated date (sort it, group_by does not keep the order)
data.group_by(pl.col("Yr_Mo_Dy").dt.truncate("1y")).agg(cs.float().mean()).sort("Yr_Mo_Dy")

# %% [markdown]
# ### Step 13. Downsample the record to a monthly frequency for each location.
#
# Again identify each month by its first day.

# %%
q13 = data.group_by_dynamic("Yr_Mo_Dy", every="1mo").agg(cs.float().mean())
q13

# %% [markdown]
# ### Step 14. Downsample the record to a weekly frequency for each location.
#
# Weeks run from Monday to Sunday; identify each week by its Monday.
# (pandas labels a week by its last day, polars by its first one.)
# 1961-01-01 was a Sunday, so the first week contains only that day.

# %%
q14 = data.group_by_dynamic("Yr_Mo_Dy", every="1w").agg(cs.float().mean())
q14

# %% [markdown]
# ### Step 15. Calculate the min, max and mean windspeeds and standard deviations of the windspeeds across all locations for each week (assume that the first week starts on January 2 1961) for the first 52 weeks.
#
# In polars this is easiest in the long form: answer with a DataFrame with the columns
# `location`, `Yr_Mo_Dy` (the Monday the week starts on), `min`, `max`, `mean`, `std`:
# one row per location and week, 12 x 52 rows.
# Hint: `group_by_dynamic` accepts `group_by=` for extra grouping keys.

# %%
start = dt.date(1961, 1, 2)
q15 = (
    long.filter(pl.col("Yr_Mo_Dy") >= start)
    .group_by_dynamic("Yr_Mo_Dy", every="1w", group_by="location")
    .agg(min=wind.min(), max=wind.max(), mean=wind.mean(), std=wind.std())
    .filter(pl.col("Yr_Mo_Dy") < start + dt.timedelta(weeks=52))
)
q15

# %% [markdown]
# ### Step 16. On which day was the wind strongest at each location?
#
# Columns `location`, `Yr_Mo_Dy`, `wind` (the maximal windspeed), one row per location.
# (There are no ties.) Careful if you sort: polars puts `null`s **first** by default
# (`nulls_last=True` changes that).

# %%
q16 = long.group_by("location").agg(
    pl.col("Yr_Mo_Dy").get(wind.arg_max()),
    wind.max(),
)
q16

# %%
# or: keep the rows where the value equals the maximum of its location (window function)
long.filter(wind == wind.max().over("location"))
