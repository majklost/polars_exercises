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
# # World Food Facts - Getting and knowing your Data
#
# ### Step 1. Go to https://www.kaggle.com/openfoodfacts/world-food-facts/data

# %% [markdown]
# ### Step 2. Download the dataset and unzip it into this folder.
#
# You need the file `en.openfoodfacts.org.products.tsv` (about 1 GB, ignored by git).

# %%

# %% [markdown]
# ### Step 3. Use the tsv file and assign it to a dataframe called food
#
# Hints: the file is tab separated and the text fields contain stray `"` characters,
# so switch quoting off. Some columns only show non-numeric values far down the file:
# let polars look at all rows before deciding the column types.

# %%

# %% [markdown]
# ### Step 4. See the first 5 entries

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. What is the number of observations in the dataset?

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
# ### Step 7. Print the name of all the columns.

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. What is the name of 105th column?

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. What is the type of the observations of the 105th column?

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. What is the product name of the 19th observation?

# %%
q10 = ...
check("q10", q10)
q10
