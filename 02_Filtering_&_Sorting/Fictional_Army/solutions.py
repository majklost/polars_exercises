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
# # Fictional Army - Filtering and Sorting
#
# ### Introduction:
#
# This exercise was inspired by this [page](http://chrisalbon.com/python/)
#
# Special thanks to: https://github.com/chrisalbon for sharing the dataset and materials.
#
# ### Step 1. Import the necessary libraries

# %%
import polars as pl
import polars.selectors as cs

# %% [markdown]
# ### Step 2. This is the data given as a dictionary

# %%
# exercise: keep
# Create an example dataframe about a fictional army
raw_data = {
    "regiment": ["Nighthawks", "Nighthawks", "Nighthawks", "Nighthawks", "Dragoons", "Dragoons", "Dragoons", "Dragoons", "Scouts", "Scouts", "Scouts", "Scouts"],
    "company": ["1st", "1st", "2nd", "2nd", "1st", "1st", "2nd", "2nd", "1st", "1st", "2nd", "2nd"],
    "deaths": [523, 52, 25, 616, 43, 234, 523, 62, 62, 73, 37, 35],
    "battles": [5, 42, 2, 2, 4, 7, 8, 3, 4, 7, 8, 9],
    "size": [1045, 957, 1099, 1400, 1592, 1006, 987, 849, 973, 1005, 1099, 1523],
    "veterans": [1, 5, 62, 26, 73, 37, 949, 48, 48, 435, 63, 345],
    "readiness": [1, 2, 3, 3, 2, 1, 2, 3, 2, 1, 2, 3],
    "armored": [1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 1],
    "deserters": [4, 24, 31, 2, 3, 4, 24, 31, 2, 3, 2, 3],
    "origin": ["Arizona", "California", "Texas", "Florida", "Maine", "Iowa", "Alaska", "Washington", "Oregon", "Wyoming", "Louisana", "Georgia"],
}

# %% [markdown]
# ### Step 3. Create a DataFrame and assign it to a variable called army.
#
# Polars keeps the columns in the order of the dictionary ('regiment', 'company', 'deaths', ...).

# %%
army = pl.DataFrame(raw_data)
army

# %% [markdown]
# ### Step 4. Can the 'origin' column identify the rows?
#
# The pandas version makes `origin` the index. Polars has no index: `origin` stays an ordinary
# column (the last one) and we select rows "by label" by filtering on it.
# That only works if every origin appears once. Is `origin` unique? (Answer `True` or `False`.)

# %%
q4 = army["origin"].is_unique().all()
q4

# %%
# or: compare the number of distinct values with the number of rows
army["origin"].n_unique() == army.height

# %% [markdown]
# ### Step 5. Print only the column veterans

# %%
q5 = army["veterans"]
q5

# %% [markdown]
# ### Step 6. Print the columns 'veterans' and 'deaths'

# %%
q6 = army.select("veterans", "deaths")
q6

# %% [markdown]
# ### Step 7. Print the name of all the columns.
#
# (Unlike in pandas, `origin` is one of them.)

# %%
q7 = army.columns
q7

# %% [markdown]
# ### Step 8. Select the 'deaths', 'size' and 'deserters' columns from Maine and Alaska
#
# Keep `origin` too, so you can see which row is which:
# a DataFrame with the columns `origin`, `deaths`, `size`, `deserters`.

# %%
q8 = army.filter(pl.col("origin").is_in(["Maine", "Alaska"])).select(
    "origin", "deaths", "size", "deserters"
)
q8

# %% [markdown]
# ### Step 9. Select the rows 3 to 7 and the columns 3 to 6
#
# Count from 1 and include both ends: rows 3, 4, 5, 6, 7 and columns 3, 4, 5, 6.
# Polars has no `.iloc`, but `df[rows, columns]` slices by position (from 0, end excluded) like a list.

# %%
q9 = army[2:7, 2:6]
q9

# %%
# or with slice() for the rows and a selector for the columns
army.slice(2, 5).select(cs.by_index(range(2, 6)))

# %% [markdown]
# ### Step 10. Select every row after the fourth row and all columns

# %%
q10 = army[4:]
q10

# %%
# or
army.slice(4)

# %% [markdown]
# ### Step 11. Select every row up to the 4th row and all columns

# %%
q11 = army.head(4)
q11

# %%
# or
army[:4]

# %% [markdown]
# ### Step 12. Select the 3rd column up to the 7th column
#
# All rows; columns 3 to 7, both included.

# %%
q12 = army[:, 2:7]
q12

# %%
# or
army.select(cs.by_index(range(2, 7)))

# %% [markdown]
# ### Step 13. Select rows where deaths is greater than 50

# %%
q13 = army.filter(pl.col("deaths") > 50)
q13

# %% [markdown]
# ### Step 14. Select rows where deaths is greater than 500 or less than 50

# %%
q14 = army.filter((pl.col("deaths") > 500) | (pl.col("deaths") < 50))
q14

# %%
# or: the complement of a closed range
army.filter(~pl.col("deaths").is_between(50, 500))

# %% [markdown]
# ### Step 15. Select all the regiments not named "Dragoons"
#
# Return all the rows (all columns) whose regiment is not "Dragoons".

# %%
q15 = army.filter(pl.col("regiment") != "Dragoons")
q15

# %% [markdown]
# ### Step 16. Select the rows of Texas and Arizona
#
# In pandas these are the rows *labelled* Texas and Arizona; here, filter on `origin`.

# %%
q16 = army.filter(pl.col("origin").is_in(["Texas", "Arizona"]))
q16

# %% [markdown]
# ### Step 17. Select the third cell in the row of Arizona
#
# The cell in the third column of the row whose `origin` is Arizona. Answer with the value.

# %%
q17 = army.filter(pl.col("origin") == "Arizona").item(0, 2)
q17

# %%
# or by column name
army.filter(pl.col("origin") == "Arizona").item(0, "deaths")

# %% [markdown]
# ### Step 18. Select the third cell down in the column named deaths
#
# Answer with the value.

# %%
q18 = army["deaths"][2]
q18

# %%
# or
army.item(2, "deaths")
