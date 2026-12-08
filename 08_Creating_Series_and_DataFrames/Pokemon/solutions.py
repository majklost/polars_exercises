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
# # Pokemon

# %% [markdown]
# ### Introduction:
#
# This time you will create the data.
#
#
#
# ### Step 1. Import the necessary libraries

# %%
import polars as pl

# %% [markdown]
# ### Step 2. Create a data dictionary

# %%
# exercise: keep
raw_data = {
    "name": ["Bulbasaur", "Charmander", "Squirtle", "Caterpie"],
    "evolution": ["Ivysaur", "Charmeleon", "Wartortle", "Metapod"],
    "type": ["grass", "fire", "water", "bug"],
    "hp": [45, 39, 44, 45],
    "pokedex": ["yes", "no", "yes", "no"],
}

# %% [markdown]
# ### Step 3. Assign it to a variable called pokemon
#
# Each key of the dictionary becomes a column.

# %%
pokemon = pl.DataFrame(raw_data)
q3 = pokemon
q3

# %% [markdown]
# ### Step 4. Reorder the columns as name, type, hp, evolution, pokedex
#
# (In old pandas versions the columns of a DataFrame created from a dict came out in alphabetical
# order. Polars keeps the order of the dictionary.)
#
# Overwrite `pokemon` and answer with the list of its column names. The order is the point here,
# so check it with `check("q4", q4, ordered=True)`.

# %%
pokemon = pokemon.select("name", "type", "hp", "evolution", "pokedex")
q4 = pokemon.columns
q4

# %% [markdown]
# ### Step 5. Add another column called place, with the values park, street, lake and forest.
#
# Overwrite `pokemon`.

# %%
pokemon = pokemon.with_columns(place=pl.Series(["park", "street", "lake", "forest"]))
q5 = pokemon
q5

# %%
# or: a literal list is not an expression, but a Series is; hstack appends Series as columns
pokemon.drop("place").hstack([pl.Series("place", ["park", "street", "lake", "forest"])])

# %% [markdown]
# ### Step 6. Present the type of each column

# %%
q6 = pokemon.schema
q6

# %% [markdown]
# ### Step 7. Create a Series called `attack` with the values 49, 52, 48, 30 and the dtype `UInt8`
#
# A polars Series is just a named column of values of a single dtype (there is no index).

# %%
attack = pl.Series("attack", [49, 52, 48, 30], dtype=pl.UInt8)
q7 = attack
q7

# %% [markdown]
# ### Step 8. Add the Series `attack` as a new column to `pokemon`
#
# Overwrite `pokemon`.

# %%
pokemon = pokemon.with_columns(attack)
q8 = pokemon
q8

# %% [markdown]
# ### Step 9. Create a DataFrame called `starters` from a list of rows
#
# The column names are `name`, `type` and `hp`.
# Hint: `pl.DataFrame(..., schema=..., orient="row")`.

# %%
# exercise: keep
rows = [
    ("Pikachu", "electric", 35),
    ("Eevee", "normal", 55),
    ("Jigglypuff", "normal", 115),
]

# %%
starters = pl.DataFrame(rows, schema=["name", "type", "hp"], orient="row")
q9 = starters
q9

# %% [markdown]
# ### Step 10. Create a DataFrame called `others` from a list of dictionaries (one per row)
#
# Note that the last record has no `type`: what does polars put there?

# %%
# exercise: keep
records = [
    {"name": "Psyduck", "type": "water", "hp": 50},
    {"name": "Snorlax", "type": "normal", "hp": 160},
    {"name": "Mew", "hp": 100},
]

# %%
others = pl.DataFrame(records)  # the missing key becomes null
q10 = others
q10

# %% [markdown]
# ### Step 11. Create the `pokemon` DataFrame from `raw_data` again, but with `hp` as `UInt8`
#
# Set the dtype while creating the DataFrame (no cast afterwards) and answer with its schema.

# %%
q11 = pl.DataFrame(raw_data, schema_overrides={"hp": pl.UInt8}).schema
q11

# %%
# or give the whole schema (names and dtypes, in this order)
pl.DataFrame(
    raw_data,
    schema={"name": pl.String, "evolution": pl.String, "type": pl.String, "hp": pl.UInt8, "pokedex": pl.String},
).schema

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
