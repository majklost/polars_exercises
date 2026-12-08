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
# # Euro12 - Filtering and Sorting Data
#
# This time we are going to pull data directly from the internet.
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/02_Filtering_%26_Sorting/Euro12/Euro_2012_stats_TEAM.csv).
#
# (The same file is also in this folder: `Euro_2012_stats_TEAM.csv`.)

# %% [markdown]
# ### Step 3. Assign it to a variable called euro12.

# %%

# %% [markdown]
# ### Step 4. Select only the Goals column.

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. How many teams participated in the Euro2012?

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. What is the number of columns in the dataset?

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. View only the columns Team, Yellow Cards and Red Cards and assign them to a DataFrame called discipline

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Sort the teams by Red Cards, then by Yellow Cards
#
# Both descending (most cards first). Several teams have the same number of red and yellow cards,
# so break the remaining ties by `Team` name (alphabetically) to get a unique order.
# The order matters here: check it with `check("q8", q8, ordered=True)`.

# %%
q8 = ...
check("q8", q8, ordered=True)
q8

# %% [markdown]
# ### Step 9. Calculate the mean Yellow Cards given per Team
#
# Answer with the mean as a float (do not round it to a whole number).

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. Filter teams that scored more than 6 goals

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### Step 11. Select the teams that start with G

# %%
q11 = ...
check("q11", q11)
q11

# %% [markdown]
# ### Step 12. Select the first 7 columns
#
# Polars has no `.iloc`, but a DataFrame can be sliced by position with `df[rows, columns]`,
# and columns can be picked by position with `polars.selectors`.

# %%
q12 = ...
check("q12", q12)
q12

# %% [markdown]
# ### Step 13. Select all columns except the last 3.

# %%
q13 = ...
check("q13", q13)
q13

# %% [markdown]
# ### Step 14. Present only the Shooting Accuracy from England, Italy and Russia
#
# Return a DataFrame with the columns `Team` and `Shooting Accuracy`.

# %%
q14 = ...
check("q14", q14)
q14
