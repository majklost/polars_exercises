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
# # MPG Cars
#
# Check out [Cars Exercises Video Tutorial](https://www.youtube.com/watch?v=avzLRBxoguU&list=PLgJhDSE2ZLxaY_DigHeiIDC1cD09rXgJv&index=3) to watch a data scientist go through the exercises (in pandas).

# %% [markdown]
# ### Introduction:
#
# The following exercise utilizes data from [UC Irvine Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/Auto+MPG)
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# Both CSV files use old Mac line endings (only `\r`, no `\n`), which the polars CSV reader
# does not understand (it would see one very long line). The helper below downloads a file
# and fixes the line endings; `pl.read_csv` accepts the returned bytes directly.

# %%
import urllib.request


def fetch(url: str) -> bytes:
    """Download a file and turn its `\\r` line endings into `\\n`."""
    return urllib.request.urlopen(url).read().replace(b"\r", b"\n")


# %% [markdown]
# ### Step 2. Import the first dataset [cars1](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/05_Merge/Auto_MPG/cars1.csv) and [cars2](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/05_Merge/Auto_MPG/cars2.csv).

# %% [markdown]
# ### Step 3. Assign each to a variable called cars1 and cars2
#
# Hint: a few unknown `horsepower` values are written as `?`. Tell `pl.read_csv` that `?` means
# a missing value (`null_values`), otherwise it fails to read `horsepower` as a number.

# %%

# %% [markdown]
# ### Step 4. Oops, it seems our first dataset has some unnamed blank columns, fix cars1
#
# Keep only the columns from `mpg` to `car`, overwrite `cars1` and answer with it.

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. What is the number of observations in each dataset?
#
# Answer with a tuple `(rows of cars1, rows of cars2)`.

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. Join cars1 and cars2 into a single DataFrame called cars
#
# Stack the rows of `cars2` under the rows of `cars1`.

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Oops, there is a column missing, called owners. Create a random number Series from 15,000 to 73,000.
#
# Call the Series `nr_owners`; it needs one value per row of `cars`.
# So that your random numbers match the checker, use NumPy's generator with the seed 42:
# `rng = np.random.default_rng(42)` and draw all the numbers with one call of `rng.integers`
# (careful: its upper bound is exclusive, and 73,000 should be possible).

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Add the column owners to cars
#
# Overwrite `cars` and answer with it.

# %%
q8 = ...
check("q8", q8)
q8
