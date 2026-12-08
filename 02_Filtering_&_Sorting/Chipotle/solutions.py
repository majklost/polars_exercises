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
# # Chipotle - Filtering and Sorting Data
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
# ### Step 4. How many products cost more than $10.00?
#
# Careful: `item_price` is the price of the whole order line, i.e. the price of one
# product multiplied by `quantity`. Look at the Canned Soda lines with `[Diet Coke]`
# to see it.

# %%
chipo.filter(
    (pl.col("item_name") == "Canned Soda") & (pl.col("choice_description") == "[Diet Coke]")
)

# %% [markdown]
# #### Step 4.a. Turn `item_price` into a `Float64` and add a column `product_price` with the price of a single product
#
# Overwrite `chipo` with the result (it is used in the following steps).

# %%
chipo = chipo.with_columns(
    pl.col("item_price").str.strip_chars().str.strip_prefix("$").cast(pl.Float64)
).with_columns(product_price=pl.col("item_price") / pl.col("quantity"))
q4a = chipo
q4a

# %% [markdown]
# #### Step 4.b. Count the products that cost more than $10.00
#
# A product is a distinct combination of `item_name` and `choice_description`.

# %%
q4b = (
    chipo.filter(pl.col("product_price") > 10)
    .unique(["item_name", "choice_description"])
    .height
)
print(f"the number of products that cost more than $10.00 is {q4b}")

# %%
# or: drop the duplicated products first, then filter
chipo.unique(["item_name", "choice_description"]).filter(pl.col("product_price") > 10).height

# %% [markdown]
# ### Step 5. What is the price of each item?
#
# Return a DataFrame with only three columns `item_name`, `choice_description` and `product_price`,
# one row per product that costs more than $10.00 (the products of Step 4.b).

# %%
q5 = (
    chipo.filter(pl.col("product_price") > 10)
    .unique(["item_name", "choice_description"])
    .select("item_name", "choice_description", "product_price")
)
q5

# %% [markdown]
# ### Step 6. Sort by the name of the item
#
# Answer with the `item_name` column sorted alphabetically (a Series).
# The order matters here: check it with `check("q6", q6, ordered=True)`.

# %%
q6 = chipo["item_name"].sort()
q6

# %%
# or sort the whole DataFrame by the item name
chipo.sort("item_name")

# %% [markdown]
# ### Step 7. What was the quantity of the most expensive item ordered?
#
# "Most expensive" means the order line with the highest `item_price`.

# %%
q7 = chipo.filter(pl.col("item_price") == pl.col("item_price").max()).item(0, "quantity")
q7

# %%
# or: sort and take the first row
chipo.sort("item_price", descending=True).item(0, "quantity")

# %%
# or: arg_max gives the row position of the maximum
chipo["quantity"][chipo["item_price"].arg_max()]

# %% [markdown]
# ### Step 8. How many times was a Veggie Salad Bowl ordered?
#
# Count the ordered bowls (sum of `quantity`).

# %%
q8 = chipo.filter(pl.col("item_name") == "Veggie Salad Bowl")["quantity"].sum()
q8

# %% [markdown]
# ### Step 9. How many times did someone order more than one Canned Soda?
#
# Count the order lines with `Canned Soda` and a quantity greater than 1.

# %%
q9 = chipo.filter((pl.col("item_name") == "Canned Soda") & (pl.col("quantity") > 1)).height
q9
