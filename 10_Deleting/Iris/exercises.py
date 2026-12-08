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
# # Iris
#
# Check out [Iris Exercises Video Tutorial](https://youtu.be/yAtzFLCWSZo) to watch a data scientist go through the exercises (in pandas)

# %% [markdown]
# ### Introduction:
#
# This exercise may seem a little bit strange, but keep doing it.
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data).

# %% [markdown]
# ### Step 3. Assign it to a variable called iris
#
# Hints:
# * The file has **no header row**: the first line is already a flower.
# * This server does not send a `Content-Length` header, which `pl.read_csv(url)` requires.
#   Open the URL yourself with `urllib.request.urlopen(url)` and pass the response to `pl.read_csv`.

# %%
q3 = ...
check("q3", q3)
q3

# %% [markdown]
# ### Step 4. Create columns for the dataset
#
# 1. sepal_length (in cm)
# 2. sepal_width (in cm)
# 3. petal_length (in cm)
# 4. petal_width (in cm)
# 5. class
#
# Overwrite `iris` and answer with the list of column names.

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. Is there any missing value in the dataframe?
#
# #### Step 5.a. Count the missing values in each column
#
# A one-row DataFrame with one column per data column.

# %%
q5a = ...
check("q5a", q5a)
q5a

# %% [markdown]
# #### Step 5.b. Remove the empty row
#
# Surprise? The file ends with an empty line. pandas skips blank lines, polars reads it
# as a row where every value is `null`. Remove that row (overwrite `iris`, 150 rows remain).

# %%
q5b = ...
check("q5b", q5b)
q5b

# %% [markdown]
# ### Step 6. Let's set the values of the rows 10 to 29 of the column 'petal_length' to null
#
# Rows are counted from 0, like `iloc[10:30]` in pandas: 20 rows.
#
# **Polars note:** polars' missing value is `null` (`None` in Python). `NaN` is a regular
# floating point value in polars: `is_null`, `null_count`, `fill_null` and `drop_nulls` ignore it
# (they have `is_nan`, `fill_nan` and `drop_nans` counterparts).
#
# Polars has no `iloc` assignment. Build the new column with an expression instead:
# the row position is `pl.int_range(pl.len())` and `pl.when(...).then(...).otherwise(...)` picks
# the values. Overwrite `iris`.

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Good, now let's substitute the null values with 1.0
#
# Overwrite `iris`.

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Now let's delete the column class
#
# Overwrite `iris`.

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. Set the first 3 rows as null
#
# All the values in the rows 0, 1 and 2. Overwrite `iris`.
# Hint: `pl.when(...).then(...)` without `.otherwise` gives `null` where the condition is false.

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. Delete the rows that have null
#
# Overwrite `iris`.

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### Step 11. Reset the index so it begins with 0 again
#
# Polars has no index: after a filter the rows are simply renumbered by their position,
# so there is nothing to reset. If you want an explicit row number, add it as a column
# called `index` (starting at 0).

# %%
q11 = ...
check("q11", q11)
q11

# %% [markdown]
# ### Step 12. (polars extra) null is not NaN
#
# The Series below contains one `null` and one `NaN`.

# %%
s = pl.Series("x", [1.0, None, float("nan"), 4.0])
s

# %% [markdown]
# #### Step 12.a. How many nulls does `s` contain?

# %%
q12a = ...
check("q12a", q12a)
q12a

# %% [markdown]
# #### Step 12.b. How many NaNs does `s` contain?

# %%
q12b = ...
check("q12b", q12b)
q12b

# %% [markdown]
# #### Step 12.c. Compute the mean of `s`, ignoring both the null and the NaN
#
# Try `s.mean()` first: nulls are skipped, but NaN spreads into the result.

# %%
q12c = ...
check("q12c", q12c)
q12c

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
