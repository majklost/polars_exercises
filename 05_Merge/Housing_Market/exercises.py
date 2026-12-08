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
# # Housing Market

# %% [markdown]
# ### Introduction:
#
# This time we will create our own dataset with fictional numbers to describe a house market. As we are going to create random data don't try to reason of the numbers.
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Create 3 different Series, each of length 100, as follows:
# 1. The first a random number from 1 to 4
# 2. The second a random number from 1 to 3
# 3. The third a random number from 10,000 to 30,000
#
# Call them `s1`, `s2`, `s3` (the answers `q2a`, `q2b`, `q2c`) and leave them unnamed (`pl.Series(values)`).
# So that your random numbers match the checker, use NumPy's generator with the seed 42,
# `rng = np.random.default_rng(42)`, and draw the three Series in this order, each with one
# call of `rng.integers(low, high, size=100)` (careful: `high` is exclusive).

# %%
q2a = ...
q2b = ...
q2c = ...
check("q2a", q2a)
check("q2b", q2b)
check("q2c", q2c)
q2c

# %% [markdown]
# ### Step 3. Let's create a DataFrame by joining the Series by column
#
# Polars note: the columns of a DataFrame need unique names, but all three Series have the same
# empty name `""`. Give them the names `"0"`, `"1"`, `"2"` (that is what pandas does) and
# concatenate them horizontally. Assign the result to `housemkt`.

# %%
q3 = ...
check("q3", q3)
q3

# %% [markdown]
# ### Step 4. Change the name of the columns to bedrs, bathrs, price_sqr_meter
#
# Overwrite `housemkt` and answer with it.

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. Create a one column DataFrame with the values of the 3 Series and assign it to 'bigcolumn'
#
# The values of `s1` first, then `s2`, then `s3` (the order matters: check with `ordered=True`).

# %%
q5 = ...
check("q5", q5, ordered=True)
q5

# %% [markdown]
# ### Step 6. Oops, it seems it is going only until index 99. Is it true?
#
# In pandas the stacked Series keep their own index, so it goes 0..99 three times.
# Polars has no index: how many rows does `bigcolumn` have?

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Reindex the DataFrame so it goes from 0 to 299
#
# In polars: add a row number column called `index` (0 to 299) as the first column.

# %%
q7 = ...
check("q7", q7)
q7
