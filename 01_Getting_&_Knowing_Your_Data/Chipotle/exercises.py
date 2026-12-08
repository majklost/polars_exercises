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
# # Chipotle - Getting and Knowing your Data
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
# ### Step 4. See the first 10 entries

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
# ### Step 8. How is the dataset indexed?
#
# Polars has **no index**: rows are identified only by their position.
# If you need an explicit row number, add one as an ordinary column called `index`.

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. Which was the most-ordered item?
#
# Answer with the item name (a string).

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. For the most-ordered item, how many items were ordered?

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### Step 11. What was the most ordered item in the choice_description column?
#
# Answer with the description (a string).
# Careful: unlike pandas, `group_by` in polars keeps `null` as its own group.

# %%
q11 = ...
check("q11", q11)
q11

# %% [markdown]
# ### Step 12. How many items were ordered in total?

# %%
q12 = ...
check("q12", q12)
q12

# %% [markdown]
# ### Step 13. Turn the item price into a float

# %% [markdown]
# #### Step 13.a. Check the item price type

# %%
q13a = ...
check("q13a", q13a)
q13a

# %% [markdown]
# #### Step 13.b. Change the type of item price to `Float64`
#
# The pandas version uses a lambda with `apply`. In polars, try to stay with expressions:
# the `.str` namespace can strip the `$` sign and `.cast` changes the type.
# Overwrite `chipo` with the converted data.

# %%
q13b = ...
check("q13b", q13b)
q13b

# %% [markdown]
# #### Step 13.c. Check the item price type

# %%
q13c = ...
check("q13c", q13c)
q13c

# %% [markdown]
# ### Step 14. How much was the revenue for the period in the dataset?
#
# Revenue = quantity * item_price. Round it to 2 decimals.

# %%
q14 = ...
check("q14", q14)
q14

# %% [markdown]
# ### Step 15. How many orders were made in the period?

# %%
q15 = ...
check("q15", q15)
q15

# %% [markdown]
# ### Step 16. What is the average revenue amount per order?

# %%
q16 = ...
check("q16", q16)
q16

# %% [markdown]
# ### Step 17. How many different items are sold?

# %%
q17 = ...
check("q17", q17)
q17
