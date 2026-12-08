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
# # Wine

# %% [markdown]
# ### Introduction:
#
# This exercise is an adaptation from the UCI Wine dataset.
# The only purpose is to practice deleting data with polars.
#
# ### Step 1. Import the necessary libraries

# %%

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
q3 = ...
check("q3", q3)
q3

# %% [markdown]
# ### Step 4. Delete the first, fourth, seventh, ninth, eleventh, thirteenth and fourteenth columns
#
# Overwrite `wine`. Hint: `polars.selectors.by_index` selects columns by position, and selectors
# can be negated with `~`.
#
# (The original pandas solution deleted the twelfth column instead of the eleventh;
# the names in the next step only fit when the eleventh one is deleted.)

# %%
q4 = ...
check("q4", q4)
q4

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
q5 = ...
check("q5", q5)
q5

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
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Now set the value of the rows 3 and 4 of magnesium as null
#
# I.e. the third and fourth row (positions 2 and 3). Overwrite `wine`.

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Fill the null values with the number 10 in alcohol and 100 in magnesium
#
# Overwrite `wine`.

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. Count the number of missing values
#
# A one-row DataFrame with one column per data column.

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. Create a Series called `random` with 10 random integers from 0 to 9
#
# To get the same numbers as the reference, sample them with replacement from
# `pl.int_range(10, eager=True)` using `seed=42`. (A different generator, e.g. numpy's,
# gives different numbers, which is fine, but then the next steps will not match the check.)
# The order of the numbers matters, so check with `check("q10", q10, ordered=True)`.

# %%
q10 = ...
check("q10", q10, ordered=True)
q10

# %% [markdown]
# ### Step 11. Use the random numbers you generated as row positions and set alcohol to null in each of these rows.
#
# Overwrite `wine`.

# %%
q11 = ...
check("q11", q11)
q11

# %% [markdown]
# ### Step 12. How many missing values do we have?
#
# Again a one-row DataFrame with one column per data column.

# %%
q12 = ...
check("q12", q12)
q12

# %% [markdown]
# ### Step 13. Delete the rows that contain missing values
#
# Overwrite `wine`.

# %%
q13 = ...
check("q13", q13)
q13

# %% [markdown]
# ### Step 14. Print only the non-null values in alcohol
#
# Use a boolean mask. Answer with the alcohol values (a Series).

# %%
q14 = ...
check("q14", q14)
q14

# %% [markdown]
# ### Step 15. Reset the index, so it starts with 0 again
#
# Polars has no index: after a filter the rows are simply renumbered by their position,
# so there is nothing to reset. If you want an explicit row number, add it as a column
# called `index` (starting at 0).

# %%
q15 = ...
check("q15", q15)
q15

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
