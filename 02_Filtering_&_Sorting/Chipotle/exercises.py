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
# # Chipotle - Filtering and Sorting Data
#
# This time we are going to pull data directly from the internet.
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv).

# %% [markdown]
# ### Step 3. Assign it to a variable called chipo.
#
# Hint: the file is tab separated and missing values are written as the text `NULL`.

# %%

# %% [markdown]
# ### Step 4. How many products cost more than $10.00?
#
# Careful: `item_price` is the price of the whole order line, i.e. the price of one
# product multiplied by `quantity`. Look at the Canned Soda lines with `[Diet Coke]`
# to see it.

# %%

# %% [markdown]
# #### Step 4.a. Turn `item_price` into a `Float64` and add a column `product_price` with the price of a single product
#
# Overwrite `chipo` with the result (it is used in the following steps).

# %%
q4a = ...
check("q4a", q4a)
q4a

# %% [markdown]
# #### Step 4.b. Count the products that cost more than $10.00
#
# A product is a distinct combination of `item_name` and `choice_description`.

# %%
q4b = ...
check("q4b", q4b)
q4b

# %% [markdown]
# ### Step 5. What is the price of each item?
#
# Return a DataFrame with only three columns `item_name`, `choice_description` and `product_price`,
# one row per product that costs more than $10.00 (the products of Step 4.b).

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. Sort by the name of the item
#
# Answer with the `item_name` column sorted alphabetically (a Series).
# The order matters here: check it with `check("q6", q6, ordered=True)`.

# %%
q6 = ...
check("q6", q6, ordered=True)
q6

# %% [markdown]
# ### Step 7. What was the quantity of the most expensive item ordered?
#
# "Most expensive" means the order line with the highest `item_price`.

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. How many times was a Veggie Salad Bowl ordered?
#
# Count the ordered bowls (sum of `quantity`).

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. How many times did someone order more than one Canned Soda?
#
# Count the order lines with `Canned Soda` and a quantity greater than 1.

# %%
q9 = ...
check("q9", q9)
q9
