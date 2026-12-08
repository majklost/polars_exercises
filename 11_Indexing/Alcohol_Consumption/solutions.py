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
# # Alcohol Consumption - Indexing (in a world without an index)
#
# ### Introduction:
#
# In pandas every DataFrame has an **index**: row labels used by `.loc`, for aligning two Series
# in arithmetic, for `join`, for `resample`, ... Polars deliberately has **none**:
#
# | pandas | polars |
# |---|---|
# | `df.iloc[3]`, `df.iloc[10:15]` | `df[3]`, `df[10:15]`, `df.slice(10, 5)`, `df.row(3)` |
# | `df.loc["Spain"]` (after `set_index("country")`) | `df.filter(pl.col("country") == "Spain")` |
# | `df.loc[:, ["a", "b"]]`, `df.filter(regex=...)` | `df.select("a", "b")`, `pl.col("^regex$")`, `polars.selectors` |
# | `df.at["Spain", "beer"]` | `df.filter(...).item(0, "beer")` / `df.item(row, column)` |
# | `s1 + s2` aligned on the index | `join` on the key column, then add |
# | `df.reset_index()` / the default `RangeIndex` | `df.with_row_index()` |
# | `df.index.is_unique` | `df["key"].is_unique().all()` |
#
# The mindset change: a **position** is just a position (it changes when you sort or filter),
# and a **key** is just an ordinary column you filter or join on. Nothing is aligned behind your back.
#
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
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
# Polars note: the continent code `NA` (North America) stays the text `"NA"`;
# pandas would have turned it into a missing value.

# %%
drinks = pl.read_csv("https://raw.githubusercontent.com/justmarkham/DAT8/master/data/drinks.csv")
drinks.head()

# %% [markdown]
# ## Part 1: rows by position

# %% [markdown]
# ### Step 4. Select the row at position 3 (the fourth row) as a one-row DataFrame

# %%
q4 = drinks[3]
q4

# %%
# or
drinks.slice(3, 1)

# %% [markdown]
# ### Step 5. Get the same row as a dict (column name -> value)
#
# Hint: `DataFrame.row`.

# %%
q5 = drinks.row(3, named=True)
q5

# %%
# without named=True you get a plain tuple
drinks.row(3)

# %% [markdown]
# ### Step 6. Select the rows at positions 10 to 14 (both included)

# %%
q6 = drinks[10:15]
q6

# %%
# or slice(offset, length)
drinks.slice(10, 5)

# %% [markdown]
# ### Step 7. Select the last 5 rows

# %%
q7 = drinks.tail(5)
q7

# %%
# negative positions count from the end, as in Python lists
drinks[-5:]

# %% [markdown]
# ### Step 8. Select every 10th row, starting with the first one

# %%
q8 = drinks.gather_every(10)
q8

# %%
# or with a step in the slice
drinks[::10]

# %% [markdown]
# ### Step 9. Select the rows at positions 0, 50, 100 and 150

# %%
q9 = drinks[[0, 50, 100, 150]]
q9

# %%
# or inside an expression context
drinks.select(pl.all().gather([0, 50, 100, 150]))

# %% [markdown]
# ### Step 10. What is the `beer_servings` value in the row at position 3?

# %%
q10 = drinks.item(3, "beer_servings")
q10

# %%
# or take the column (a Series) and index it
drinks["beer_servings"][3]

# %% [markdown]
# ## Part 2: columns by name, pattern and type

# %% [markdown]
# ### Step 11. Select the columns `country` and `continent`

# %%
q11 = drinks.select("country", "continent")
q11

# %%
# or with a list of names
drinks[["country", "continent"]]

# %% [markdown]
# ### Step 12. Select all the columns whose name ends with `_servings`
#
# Try it twice: with a regular expression in `pl.col` (it must start with `^` and end with `$`)
# and with `polars.selectors`.

# %%
q12 = drinks.select(pl.col("^.*_servings$"))
q12

# %%
drinks.select(cs.ends_with("_servings"))

# %% [markdown]
# ### Step 13. Select all the numeric columns

# %%
q13 = drinks.select(cs.numeric())
q13

# %% [markdown]
# ### Step 14. Select all the columns except `country`

# %%
q14 = drinks.select(pl.exclude("country"))
q14

# %%
# or
drinks.drop("country")

# %% [markdown]
# ## Part 3: rows by key instead of `.loc`

# %% [markdown]
# ### Step 15. Can `country` serve as a key, i.e. are its values unique? (Answer `True` or `False`.)
#
# In pandas this would be `drinks.set_index("country").index.is_unique`.

# %%
q15 = drinks["country"].is_unique().all()
q15

# %%
# or
drinks["country"].n_unique() == drinks.height

# %% [markdown]
# ### Step 16. Get the row of the Czech Republic as a one-row DataFrame
#
# pandas: `drinks.set_index("country").loc[["Czech Republic"]]`.

# %%
q16 = drinks.filter(pl.col("country") == "Czech Republic")
q16

# %%
# or directly as a dict
drinks.row(by_predicate=pl.col("country") == "Czech Republic", named=True)

# %% [markdown]
# ### Step 17. Show the `wine_servings` of France, Italy and Spain
#
# A DataFrame with columns `country` and `wine_servings`, one row per country.
# Hint: `is_in`.

# %%
q17 = drinks.filter(pl.col("country").is_in(["France", "Italy", "Spain"])).select("country", "wine_servings")
q17

# %% [markdown]
# ### Step 18. How many litres of pure alcohol per person are drunk in Germany? (a single number)
#
# pandas: `drinks.set_index("country").at["Germany", "total_litres_of_pure_alcohol"]`.

# %%
q18 = drinks.filter(pl.col("country") == "Germany").item(0, "total_litres_of_pure_alcohol")
q18

# %%
# or turn the two columns into a Python dict once, when you need many lookups
dict(zip(drinks["country"], drinks["total_litres_of_pure_alcohol"]))["Germany"]

# %% [markdown]
# ### Step 19. At which position (row number, counting from 0) is Germany?

# %%
q19 = drinks["country"].index_of("Germany")
q19

# %%
# or with an explicit row number column
drinks.with_row_index().filter(pl.col("country") == "Germany").item(0, "index")

# %% [markdown]
# ### Step 20. Add a ranking column
#
# Sort the countries by `beer_servings` (highest first; countries with the same value alphabetically)
# and add a column `rank` with the row number **starting at 1**.
# Answer with the top 5 rows (all columns plus `rank`).
#
# Hint: `sort` accepts several columns and a list for `descending`; `with_row_index` has a `name` and an `offset`.

# %%
q20 = (
    drinks.sort(["beer_servings", "country"], descending=[True, False])
    .with_row_index("rank", offset=1)
    .head(5)
)
q20

# %%
# Polars note: rank() is the "proper" ranking: ties share a rank, the row number does not care.
drinks.with_columns(rank=pl.col("beer_servings").rank("min", descending=True)).sort("rank").head(5)

# %% [markdown]
# ## Part 4: no alignment, use joins

# %% [markdown]
# ### Step 21. Add beer and wine servings that come from two different tables
#
# The two tables below are in a different row order (run the cell).
# In pandas, `beer.set_index("country")["beer_servings"] + wine.set_index("country")["wine_servings"]`
# would match the countries via the index. Polars adds Series **by position**, which here would mix up countries.
#
# Compute the beer + wine servings per country correctly: a DataFrame with columns `country` and
# `beer_and_wine`, one row per country.

# %%
# exercise: keep
beer = drinks.select("country", "beer_servings").sort("beer_servings")
wine = drinks.select("country", "wine_servings").sort("country", descending=True)

# %%
q21 = beer.join(wine, on="country").select(
    "country", beer_and_wine=pl.col("beer_servings") + pl.col("wine_servings")
)
q21

# %%
# the wrong way: positions, not countries, are matched
beer.with_columns(wrong=pl.col("beer_servings") + wine["wine_servings"]).head(3)

# %% [markdown]
# ### Step 22. Which countries are in `beer` but not in a table of European countries?
#
# Create `europe` with only the EU (Europe) countries of `drinks`, then answer with the countries of
# `beer` that are not in it, as a DataFrame with the same columns as `beer`.
# Hint: an anti join (or `is_in`).

# %%
europe = drinks.filter(pl.col("continent") == "EU")
q22 = beer.join(europe, on="country", how="anti")
q22

# %%
# or with is_in
beer.filter(~pl.col("country").is_in(europe["country"].implode()))

# %% [markdown]
# ## Part 5: positions in sorted data

# %% [markdown]
# ### Step 23. Using binary search on the sorted column, how many countries drink less than 5 litres of pure alcohol per person?
#
# Sort `total_litres_of_pure_alcohol` and use `search_sorted`: the position where 5.0 would be inserted
# (to the left of any equal values) is the number of smaller values.

# %%
litres = drinks["total_litres_of_pure_alcohol"].sort()
q23 = litres.search_sorted(5.0, side="left")
q23

# %%
# check with a plain filter
(drinks["total_litres_of_pure_alcohol"] < 5).sum()

# %% [markdown]
# ### Step 24. What are the positions (row numbers) of the countries with more than 350 beer servings?
#
# Answer with a list of positions in the original `drinks` order.

# %%
q24 = (drinks["beer_servings"] > 350).arg_true().to_list()
q24

# %%
# or with an explicit row index
drinks.with_row_index().filter(pl.col("beer_servings") > 350)["index"].to_list()
