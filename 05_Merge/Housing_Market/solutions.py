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
# # Housing Market

# %% [markdown]
# ### Introduction:
#
# This time we will create our own dataset with fictional numbers to describe a house market. As we are going to create random data don't try to reason of the numbers.
#
# ### Step 1. Import the necessary libraries

# %%
import numpy as np
import polars as pl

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
rng = np.random.default_rng(42)
s1 = pl.Series(rng.integers(1, 5, size=100))
s2 = pl.Series(rng.integers(1, 4, size=100))
s3 = pl.Series(rng.integers(10_000, 30_001, size=100))
q2a = s1
q2b = s2
q2c = s3
q2c

# %% [markdown]
# ### Step 3. Let's create a DataFrame by joining the Series by column
#
# Polars note: the columns of a DataFrame need unique names, but all three Series have the same
# empty name `""`. Give them the names `"0"`, `"1"`, `"2"` (that is what pandas does) and
# concatenate them horizontally. Assign the result to `housemkt`.

# %%
housemkt = pl.concat(
    [s1.alias("0").to_frame(), s2.alias("1").to_frame(), s3.alias("2").to_frame()],
    how="horizontal",
)
q3 = housemkt
q3

# %%
# or directly
pl.DataFrame({"0": s1, "1": s2, "2": s3})

# %% [markdown]
# ### Step 4. Change the name of the columns to bedrs, bathrs, price_sqr_meter
#
# Overwrite `housemkt` and answer with it.

# %%
housemkt = housemkt.rename({"0": "bedrs", "1": "bathrs", "2": "price_sqr_meter"})
q4 = housemkt
q4

# %% [markdown]
# ### Step 5. Create a one column DataFrame with the values of the 3 Series and assign it to 'bigcolumn'
#
# The values of `s1` first, then `s2`, then `s3` (the order matters: check with `ordered=True`).

# %%
bigcolumn = pl.concat([s1, s2, s3]).to_frame()
q5 = bigcolumn
q5

# %%
# or by unpivoting housemkt: columns stacked one after another
housemkt.unpivot().select("value")

# %% [markdown]
# ### Step 6. Oops, it seems it is going only until index 99. Is it true?
#
# In pandas the stacked Series keep their own index, so it goes 0..99 three times.
# Polars has no index: how many rows does `bigcolumn` have?

# %%
q6 = bigcolumn.height
q6

# %% [markdown]
# ### Step 7. Reindex the DataFrame so it goes from 0 to 299
#
# In polars: add a row number column called `index` (0 to 299) as the first column.

# %%
q7 = bigcolumn.with_row_index()
q7
