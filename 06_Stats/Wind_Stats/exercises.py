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
q3 = ...
check("q3", q3)
q3

# %% [markdown]
# ### Step 4. Year 2061? Do we really have data from this year? Fix it.
#
# The data are from 1961-1978, but `%y` maps the two-digit years 00-69 to 2000-2069.
# Overwrite `data` with the corrected dates. Hint: `pl.when(...)` and `.dt.offset_by("-100y")`.

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. Set the right dates as the index. Pay attention at the data type, it should be a date.
#
# Polars has no index: `Yr_Mo_Dy` simply stays the first column. Make sure the data is sorted by it
# (time based operations like `group_by_dynamic` need that) and answer with the dtype of `Yr_Mo_Dy`.

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. Compute how many values are missing for each location over the entire record.
# #### They should be ignored in all calculations below.
#
# Answer with a one-row DataFrame with one column per location.

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Compute how many non-missing values there are in total.
#
# A single number.

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Calculate the mean windspeeds of the windspeeds over all the locations and all the times.
# #### A single number for the entire dataset.
#
# Hint: `unpivot` turns the 12 location columns into a long table with one value per row.

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. Create a DataFrame called loc_stats and calculate the min, max and mean windspeeds and standard deviations of the windspeeds at each location over all the days
#
# #### A different set of numbers for each location.
#
# One row per location, columns `location`, `min`, `max`, `mean`, `std` (row order does not matter).

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. Create a DataFrame called day_stats and calculate the min, max and mean windspeed and standard deviations of the windspeeds across all the locations at each day.
#
# #### A different set of numbers for each day.
#
# Columns `Yr_Mo_Dy`, `min`, `max`, `mean`, `std`. Hint: horizontal expressions
# (`pl.min_horizontal`, ...) work across columns within a row. There is no `std_horizontal`,
# but you can collect the values of a row into a list with `pl.concat_list`.

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### Step 11. Find the average windspeed in January for each location.
# #### Treat January 1961 and January 1962 both as January.
#
# Answer with a one-row DataFrame with one column per location.

# %%
q11 = ...
check("q11", q11)
q11

# %% [markdown]
# ### Step 12. Downsample the record to a yearly frequency for each location.
#
# One row per year with the mean of every location. Identify the year by its first day
# (a `Date`, e.g. `1961-01-01`) in the column `Yr_Mo_Dy`.
# Hint: `group_by_dynamic` (or `group_by` on `.dt.truncate(...)`).

# %%
q12 = ...
check("q12", q12)
q12

# %% [markdown]
# ### Step 13. Downsample the record to a monthly frequency for each location.
#
# Again identify each month by its first day.

# %%
q13 = ...
check("q13", q13)
q13

# %% [markdown]
# ### Step 14. Downsample the record to a weekly frequency for each location.
#
# Weeks run from Monday to Sunday; identify each week by its Monday.
# (pandas labels a week by its last day, polars by its first one.)
# 1961-01-01 was a Sunday, so the first week contains only that day.

# %%
q14 = ...
check("q14", q14)
q14

# %% [markdown]
# ### Step 15. Calculate the min, max and mean windspeeds and standard deviations of the windspeeds across all locations for each week (assume that the first week starts on January 2 1961) for the first 52 weeks.
#
# In polars this is easiest in the long form: answer with a DataFrame with the columns
# `location`, `Yr_Mo_Dy` (the Monday the week starts on), `min`, `max`, `mean`, `std`:
# one row per location and week, 12 x 52 rows.
# Hint: `group_by_dynamic` accepts `group_by=` for extra grouping keys.

# %%
q15 = ...
check("q15", q15)
q15

# %% [markdown]
# ### Step 16. On which day was the wind strongest at each location?
#
# Columns `location`, `Yr_Mo_Dy`, `wind` (the maximal windspeed), one row per location.
# (There are no ties.) Careful if you sort: polars puts `null`s **first** by default
# (`nulls_last=True` changes that).

# %%
q16 = ...
check("q16", q16)
q16
