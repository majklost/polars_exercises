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
# # Visualizing Chipotle's Data
#
# Check out [Chipotle's Visualization Exercises Video Tutorial](https://youtu.be/BLD2mAB3kaw) to watch a data scientist go through the exercises
# (the video uses pandas and matplotlib).
#
# **Plotting in polars:** `df.plot` draws charts with [Altair](https://altair-viz.github.io/):
# `df.plot.bar(x=..., y=...)` is a shortcut for `alt.Chart(df).mark_bar().encode(x=..., y=...)`,
# likewise `df.plot.point` and `df.plot.line`. The chart is shown when it is the last expression of a cell.
# Charts cannot be checked automatically, but the data you prepare for them can.

# %% [markdown]
# This time we are going to pull data directly from the internet.
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# ### Step 1. Import the necessary libraries

# %%
import altair as alt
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
# ### Step 5. Create a histogram of the top 5 items bought
#
# First prepare the data: count how many times each item was ordered (the number of rows
# per `item_name`, not the `quantity`). The answer is a DataFrame with columns `item_name`, `count`
# with the 5 most ordered items.

# %%
q5 = chipo["item_name"].value_counts(sort=True).head(5)
q5

# %%
# or with group_by and top_k
chipo.group_by("item_name").len("count").top_k(5, by="count")

# %% [markdown]
# Now draw it as a bar chart: items on the x axis (sorted from the most ordered), the count on the y axis,
# with axis titles and a chart title.

# %%
q5.plot.bar(
    x=alt.X("item_name", sort="-y", title="Items"),
    y=alt.Y("count", title="Number of Times Ordered"),
).properties(title="Most ordered Chipotle's Items")

# %% [markdown]
# ### Step 6. Create a scatterplot with the number of items ordered per order price
# #### Hint: Price should be in the X-axis and Items ordered in the Y-axis
#
# First prepare the data:
# 1. turn `item_price` into a `Float64` (it is text like `"$2.39 "`); overwrite `chipo`,
# 2. compute one row per order: a DataFrame with columns `order_id`, `item_price` (the order price, i.e. the sum
#    of `item_price`) and `quantity` (the number of items ordered, the sum of `quantity`).

# %%
chipo = chipo.with_columns(
    pl.col("item_price").str.strip_chars().str.strip_prefix("$").cast(pl.Float64)
)
q6 = (
    chipo.group_by("order_id")
    .agg(pl.col("item_price", "quantity").sum())
    .sort("order_id")
)
q6

# %% [markdown]
# Now draw the scatterplot: the order price on the x axis, the number of items on the y axis.

# %%
q6.plot.point(
    x=alt.X("item_price", title="Order Price"),
    y=alt.Y("quantity", title="Items ordered"),
    color=alt.value("green"),
).properties(title="Number of items ordered per order price")

# %% [markdown]
# ### BONUS: Create a question and a graph to answer your own question.

# %%
