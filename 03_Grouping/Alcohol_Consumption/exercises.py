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
# # Alcohol Consumption - GroupBy
#
# ### Introduction:
#
# GroupBy can be summarized as Split-Apply-Combine.
#
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# Check out this [Diagram](http://i.imgur.com/yjNkiwL.png)
#
# **Polars note:** `group_by` returns the groups in no particular order (pass `maintain_order=True`
# or `.sort()` the result if you want a stable order). The order of the rows does not matter
# for the checks in this exercise.
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/drinks.csv).

# %% [markdown]
# ### Step 3. Assign it to a variable called drinks.
#
# Watch the values of the column `continent`: `NA` means North America!
# Pandas reads the text `NA` as a missing value by default (the original exercise needs
# `keep_default_na=False`). Polars only treats empty fields as missing, unless you pass `null_values`,
# so `NA` stays a string.

# %%

# %% [markdown]
# #### Step 3.a. How many missing values are in the column `continent`?

# %%
q3a = ...
check("q3a", q3a)
q3a

# %% [markdown]
# ### Step 4. Which continent drinks more beer on average?
#
# Answer with the continent code (a string).

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. For each continent print the statistics for wine consumption.
#
# Polars has no `group_by(...).describe()`. Build the same table with `agg`: a DataFrame with the
# columns `continent`, `count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, `max`.
#
# Hint: pandas computes the quantiles with linear interpolation; polars' `quantile` uses
# `"nearest"` by default, so pass `interpolation="linear"`.

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. Print the mean alcohol consumption per continent for every column
#
# Every numeric column; a DataFrame with `continent` and the four numeric columns.
# Hint: `polars.selectors`.

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Print the median alcohol consumption per continent for every column

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Print the mean, min and max values for spirit consumption for each continent.
#
# Output a DataFrame with the columns `continent`, `mean`, `min`, `max`.

# %%
q8 = ...
check("q8", q8)
q8
