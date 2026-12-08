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
# # World Food Facts - Getting and knowing your Data
#
# ### Step 1. Go to https://www.kaggle.com/openfoodfacts/world-food-facts/data

# %% [markdown]
# ### Step 2. Download the dataset and unzip it into this folder.
#
# You need the file `en.openfoodfacts.org.products.tsv` (about 1 GB, ignored by git).

# %%
import polars as pl

# %% [markdown]
# ### Step 3. Use the tsv file and assign it to a dataframe called food
#
# Hints: the file is tab separated and the text fields contain stray `"` characters,
# so switch quoting off. Some columns only show non-numeric values far down the file:
# let polars look at all rows before deciding the column types.

# %%
food = pl.read_csv(
    "en.openfoodfacts.org.products.tsv",
    separator="\t",
    quote_char=None,
    infer_schema_length=None,
)

# %% [markdown]
# ### Step 4. See the first 5 entries

# %%
q4 = food.head()
q4

# %% [markdown]
# ### Step 5. What is the number of observations in the dataset?

# %%
q5 = food.height
q5

# %% [markdown]
# ### Step 6. What is the number of columns in the dataset?

# %%
q6 = food.width
q6

# %% [markdown]
# ### Step 7. Print the name of all the columns.

# %%
q7 = food.columns
q7

# %% [markdown]
# ### Step 8. What is the name of 105th column?

# %%
q8 = food.columns[104]
q8

# %% [markdown]
# ### Step 9. What is the type of the observations of the 105th column?

# %%
q9 = food.schema[q8]
q9

# %%
# or by position
food.dtypes[104]

# %% [markdown]
# ### Step 10. What is the product name of the 19th observation?

# %%
q10 = food["product_name"][18]
q10

# %%
# or with row/column addressing
food.item(18, "product_name")
