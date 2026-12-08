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
# # Chipotle - Getting and Knowing your Data
#
# This time we are going to pull data directly from the internet.
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# ### Step 1. Import the necessary libraries

# %%
import polars as pl

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv).

# %% [markdown]
# ### Step 3. Assign it to a variable called chipo.
#
# Hint: the file is tab separated and missing values are written as the text `NULL`.

# %%
url = "https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv"

chipo = pl.read_csv(url, separator="\t", null_values="NULL")

# %% [markdown]
# ### Step 4. See the first 10 entries

# %%
q4 = chipo.head(10)
q4

# %% [markdown]
# ### Step 5. What is the number of observations in the dataset?

# %%
# Solution 1
q5 = chipo.height
q5

# %%
# Solution 2: shape is (rows, columns)
chipo.shape[0]

# %%
# Solution 3: glimpse prints the row count and a compact overview of every column
chipo.glimpse()

# %% [markdown]
# ### Step 6. What is the number of columns in the dataset?

# %%
q6 = chipo.width
q6

# %% [markdown]
# ### Step 7. Print the name of all the columns.

# %%
q7 = chipo.columns
q7

# %% [markdown]
# ### Step 8. How is the dataset indexed?
#
# Polars has **no index**: rows are identified only by their position.
# If you need an explicit row number, add one as an ordinary column called `index`.

# %%
q8 = chipo.with_row_index()
q8

# %% [markdown]
# ### Step 9. Which was the most-ordered item?
#
# Answer with the item name (a string).

# %%
items = (
    chipo.group_by("item_name")
    .agg(pl.col("quantity").sum())
    .sort("quantity", descending=True)
)
q9 = items["item_name"][0]
q9

# %% [markdown]
# ### Step 10. For the most-ordered item, how many items were ordered?

# %%
q10 = items["quantity"][0]
q10

# %% [markdown]
# ### Step 11. What was the most ordered item in the choice_description column?
#
# Answer with the description (a string).
# Careful: unlike pandas, `group_by` in polars keeps `null` as its own group.

# %%
q11 = (
    chipo.drop_nulls("choice_description")
    .group_by("choice_description")
    .agg(pl.col("quantity").sum())
    .top_k(1, by="quantity")
    .item(0, "choice_description")
)
q11

# %% [markdown]
# ### Step 12. How many items were ordered in total?

# %%
q12 = chipo["quantity"].sum()
q12

# %% [markdown]
# ### Step 13. Turn the item price into a float

# %% [markdown]
# #### Step 13.a. Check the item price type

# %%
q13a = chipo.schema["item_price"]
q13a

# %% [markdown]
# #### Step 13.b. Change the type of item price to `Float64`
#
# The pandas version uses a lambda with `apply`. In polars, try to stay with expressions:
# the `.str` namespace can strip the `$` sign and `.cast` changes the type.
# Overwrite `chipo` with the converted data.

# %%
chipo = chipo.with_columns(
    pl.col("item_price").str.strip_chars().str.strip_prefix("$").cast(pl.Float64)
)
q13b = chipo
q13b

# %% [markdown]
# #### Step 13.c. Check the item price type

# %%
q13c = chipo.schema["item_price"]
q13c

# %% [markdown]
# ### Step 14. How much was the revenue for the period in the dataset?
#
# Revenue = quantity * item_price. Round it to 2 decimals.

# %%
q14 = round((chipo["quantity"] * chipo["item_price"]).sum(), 2)
print(f"Revenue was: ${q14}")

# %% [markdown]
# ### Step 15. How many orders were made in the period?

# %%
q15 = chipo["order_id"].n_unique()
q15

# %% [markdown]
# ### Step 16. What is the average revenue amount per order?

# %%
# Solution 1: add a revenue column, sum per order, take the mean
q16 = (
    chipo.with_columns(revenue=pl.col("quantity") * pl.col("item_price"))
    .group_by("order_id")
    .agg(pl.col("revenue").sum())
    .select(pl.col("revenue").mean())
    .item()
)
q16

# %%
# Solution 2: total revenue divided by the number of orders
(chipo["quantity"] * chipo["item_price"]).sum() / chipo["order_id"].n_unique()

# %% [markdown]
# ### Step 17. How many different items are sold?

# %%
q17 = chipo["item_name"].n_unique()
q17
