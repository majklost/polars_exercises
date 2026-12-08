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
import polars as pl
import polars.selectors as cs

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
drinks = pl.read_csv("https://raw.githubusercontent.com/justmarkham/DAT8/master/data/drinks.csv")
drinks.head()

# %% [markdown]
# #### Step 3.a. How many missing values are in the column `continent`?

# %%
q3a = drinks["continent"].null_count()
q3a

# %%
# all continents with the number of countries: NA is there
drinks["continent"].value_counts()

# %% [markdown]
# ### Step 4. Which continent drinks more beer on average?
#
# Answer with the continent code (a string).

# %%
beer = (
    drinks.group_by("continent")
    .agg(pl.col("beer_servings").mean())
    .sort("beer_servings", descending=True)
)
q4 = beer.item(0, "continent")
q4

# %%
# the mean beer servings of all continents
beer

# %%
# or: top_k picks the row(s) with the largest value
drinks.group_by("continent").agg(pl.col("beer_servings").mean()).top_k(1, by="beer_servings")

# %% [markdown]
# ### Step 5. For each continent print the statistics for wine consumption.
#
# Polars has no `group_by(...).describe()`. Build the same table with `agg`: a DataFrame with the
# columns `continent`, `count`, `mean`, `std`, `min`, `25%`, `50%`, `75%`, `max`.
#
# Hint: pandas computes the quantiles with linear interpolation; polars' `quantile` uses
# `"nearest"` by default, so pass `interpolation="linear"`.

# %%
wine = pl.col("wine_servings")
q5 = drinks.group_by("continent").agg(
    count=wine.count(),
    mean=wine.mean(),
    std=wine.std(),
    min=wine.min(),
    **{
        "25%": wine.quantile(0.25, interpolation="linear"),
        "50%": wine.median(),
        "75%": wine.quantile(0.75, interpolation="linear"),
    },
    max=wine.max(),
).sort("continent")
q5

# %%
# or: describe() every continent separately (partition_by splits the frame per group)
for part in drinks.partition_by("continent", maintain_order=True):
    print(part["continent"][0])
    print(part["wine_servings"].describe(interpolation="linear"))

# %% [markdown]
# ### Step 6. Print the mean alcohol consumption per continent for every column
#
# Every numeric column; a DataFrame with `continent` and the four numeric columns.
# Hint: `polars.selectors`.

# %%
q6 = drinks.group_by("continent").agg(cs.numeric().mean()).sort("continent")
q6

# %% [markdown]
# ### Step 7. Print the median alcohol consumption per continent for every column

# %%
q7 = drinks.group_by("continent").agg(cs.numeric().median()).sort("continent")
q7

# %% [markdown]
# ### Step 8. Print the mean, min and max values for spirit consumption for each continent.
#
# Output a DataFrame with the columns `continent`, `mean`, `min`, `max`.

# %%
spirit = pl.col("spirit_servings")
q8 = (
    drinks.group_by("continent")
    .agg(mean=spirit.mean(), min=spirit.min(), max=spirit.max())
    .sort("continent")
)
q8

# %%
# or with .alias()
drinks.group_by("continent").agg(
    spirit.mean().alias("mean"), spirit.min().alias("min"), spirit.max().alias("max")
)
