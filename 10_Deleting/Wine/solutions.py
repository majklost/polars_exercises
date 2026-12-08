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
# # Wine

# %% [markdown]
# ### Introduction:
#
# This exercise is an adaptation from the UCI Wine dataset.
# The only purpose is to practice deleting data with polars.
#
# ### Step 1. Import the necessary libraries

# %%
from urllib.request import urlopen

import polars as pl
import polars.selectors as cs

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://archive.ics.uci.edu/ml/machine-learning-databases/wine/wine.data).

# %% [markdown]
# ### Step 3. Assign it to a variable called wine
#
# Hints:
# * The file has **no header row**: the first line is already a wine.
# * This server does not send a `Content-Length` header, which `pl.read_csv(url)` requires.
#   Open the URL yourself with `urllib.request.urlopen(url)` and pass the response to `pl.read_csv`.

# %%
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine/wine.data"
wine = pl.read_csv(urlopen(url), has_header=False)
q3 = wine
q3.head()

# %% [markdown]
# ### Step 4. Delete the first, fourth, seventh, ninth, eleventh, thirteenth and fourteenth columns
#
# Overwrite `wine`. Hint: `polars.selectors.by_index` selects columns by position, and selectors
# can be negated with `~`.
#
# (The original pandas solution deleted the twelfth column instead of the eleventh;
# the names in the next step only fit when the eleventh one is deleted.)

# %%
wine = wine.select(~cs.by_index(0, 3, 6, 8, 10, 12, 13))
q4 = wine
q4.head()

# %%
# or drop the columns by their names
wine_raw = pl.read_csv(urlopen(url), has_header=False)
wine_raw.drop([wine_raw.columns[i] for i in (0, 3, 6, 8, 10, 12, 13)])

# %% [markdown]
# ### Step 5. Assign the columns as below:
#
# The attributes are (donated by Riccardo Leardi, riclea '@' anchem.unige.it):
# 1) alcohol
# 2) malic_acid
# 3) alcalinity_of_ash
# 4) magnesium
# 5) flavanoids
# 6) proanthocyanins
# 7) hue
#
# Overwrite `wine` and answer with the list of column names.

# %%
names = ["alcohol", "malic_acid", "alcalinity_of_ash", "magnesium", "flavanoids", "proanthocyanins", "hue"]
wine = wine.rename(dict(zip(wine.columns, names)))
q5 = wine.columns
q5

# %%
# or assign them (this changes the DataFrame in place, unlike most polars operations)
wine.columns = names

# %% [markdown]
# ### Step 6. Set the values of the first 3 rows from alcohol as null
#
# **Polars note:** polars' missing value is `null` (`None` in Python). `NaN` is a regular
# floating point value in polars: `is_null`, `null_count`, `fill_null` and `drop_nulls` ignore it.
# So use `None` where pandas uses `np.nan`.
#
# Polars has no `iloc` assignment: build the new column with `pl.when(...).then(...).otherwise(...)`,
# using the row position `pl.int_range(pl.len())`. Overwrite `wine`.

# %%
row = pl.int_range(pl.len())
wine = wine.with_columns(
    pl.when(row < 3).then(None).otherwise(pl.col("alcohol")).alias("alcohol")
)
q6 = wine
q6.head()

# %% [markdown]
# ### Step 7. Now set the value of the rows 3 and 4 of magnesium as null
#
# I.e. the third and fourth row (positions 2 and 3). Overwrite `wine`.

# %%
wine = wine.with_columns(
    pl.when(row.is_in([2, 3])).then(None).otherwise(pl.col("magnesium")).alias("magnesium")
)
q7 = wine
q7.head()

# %% [markdown]
# ### Step 8. Fill the null values with the number 10 in alcohol and 100 in magnesium
#
# Overwrite `wine`.

# %%
wine = wine.with_columns(
    pl.col("alcohol").fill_null(10),
    pl.col("magnesium").fill_null(100),
)
q8 = wine
q8.head()

# %% [markdown]
# ### Step 9. Count the number of missing values
#
# A one-row DataFrame with one column per data column.

# %%
q9 = wine.null_count()
q9

# %% [markdown]
# ### Step 10. Create a Series called `random` with 10 random integers from 0 to 9
#
# To get the same numbers as the reference, sample them with replacement from
# `pl.int_range(10, eager=True)` using `seed=42`. (A different generator, e.g. numpy's,
# gives different numbers, which is fine, but then the next steps will not match the check.)
# The order of the numbers matters, so check with `check("q10", q10, ordered=True)`.

# %%
random = pl.int_range(10, eager=True).sample(10, with_replacement=True, seed=42)
q10 = random
q10

# %% [markdown]
# ### Step 11. Use the random numbers you generated as row positions and set alcohol to null in each of these rows.
#
# Overwrite `wine`.

# %%
wine = wine.with_columns(
    pl.when(row.is_in(random)).then(None).otherwise(pl.col("alcohol")).alias("alcohol")
)
q11 = wine
q11.head(10)

# %% [markdown]
# ### Step 12. How many missing values do we have?
#
# Again a one-row DataFrame with one column per data column.

# %%
q12 = wine.null_count()
q12

# %% [markdown]
# ### Step 13. Delete the rows that contain missing values
#
# Overwrite `wine`.

# %%
wine = wine.drop_nulls()
q13 = wine
q13.head()

# %% [markdown]
# ### Step 14. Print only the non-null values in alcohol
#
# Use a boolean mask. Answer with the alcohol values (a Series).

# %%
mask = wine["alcohol"].is_not_null()
q14 = wine["alcohol"].filter(mask)
q14

# %%
# or
wine["alcohol"].drop_nulls()

# %% [markdown]
# ### Step 15. Reset the index, so it starts with 0 again
#
# Polars has no index: after a filter the rows are simply renumbered by their position,
# so there is nothing to reset. If you want an explicit row number, add it as a column
# called `index` (starting at 0).

# %%
q15 = wine.with_row_index()
q15.head()

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
