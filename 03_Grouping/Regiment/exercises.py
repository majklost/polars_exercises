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
# # Regiment - GroupBy
#
# ### Introduction:
#
# Special thanks to: http://chrisalbon.com/ for sharing the dataset and materials.
#
# **Polars note:** `group_by` returns the groups in no particular order (pass `maintain_order=True`
# or `.sort()` the result if you want a stable order). The order of the rows does not matter
# for the checks in this exercise. The group keys are ordinary columns of the result:
# there is no (hierarchical) index.
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Create the DataFrame with the following values:

# %%
raw_data = {
    "regiment": ["Nighthawks", "Nighthawks", "Nighthawks", "Nighthawks", "Dragoons", "Dragoons", "Dragoons", "Dragoons", "Scouts", "Scouts", "Scouts", "Scouts"],
    "company": ["1st", "1st", "2nd", "2nd", "1st", "1st", "2nd", "2nd", "1st", "1st", "2nd", "2nd"],
    "name": ["Miller", "Jacobson", "Ali", "Milner", "Cooze", "Jacon", "Ryaner", "Sone", "Sloan", "Piger", "Riani", "Ali"],
    "preTestScore": [4, 24, 31, 2, 3, 4, 24, 31, 2, 3, 2, 3],
    "postTestScore": [25, 94, 57, 62, 70, 25, 94, 57, 62, 70, 62, 70],
}

# %% [markdown]
# ### Step 3. Assign it to a variable called regiment.

# %%

# %% [markdown]
# ### Step 4. What is the mean preTestScore from the regiment Nighthawks?
#
# Answer with the number.

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. Present general statistics by company
#
# Polars has no `group_by(...).describe()`. Build a summary with `agg` instead:
# one row per company with the columns `company`, `count` (number of rows) and the
# `mean`, `std`, `min` and `max` of both test scores, named like `preTestScore_mean`,
# `postTestScore_max`, ...
#
# Hint: an expression can work on several columns at once (`pl.col("a", "b")` or a selector),
# and `.name.suffix("_mean")` renames the outputs.

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. What is the mean of each company's preTestScore?
#
# A DataFrame with the columns `company` and `preTestScore`.

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Present the mean preTestScores grouped by regiment and company
#
# A DataFrame with the columns `regiment`, `company` and `preTestScore` (one row per combination).

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Present the mean preTestScores grouped by regiment and company, with the companies as columns
#
# The pandas version uses `unstack()` to turn the companies into columns. In polars that is a `pivot`:
# one row per regiment and one column per company (`1st`, `2nd`).

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. Group the entire DataFrame by regiment and company
#
# Compute the mean of every numeric column for each combination of regiment and company.

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. What is the number of observations in each regiment and company?
#
# A DataFrame with the columns `company`, `regiment` and the number of rows.

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### Step 11. Iterate over a group and print the name and the whole data from the regiment
#
# Iterating over a polars `group_by` gives `(key, DataFrame)` pairs, where the key is a **tuple**
# (one value per grouping column), even when you group by a single column.

# %%
