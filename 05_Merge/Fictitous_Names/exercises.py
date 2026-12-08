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
# # Fictitious Names
#
# Check out [Fictitious Names Exercises Video Tutorial](https://youtu.be/6DbgcHBiOqo) to watch a data scientist go through the exercises (in pandas).

# %% [markdown]
# ### Introduction:
#
# This time you will create the data again.
#
# Special thanks to [Chris Albon](http://chrisalbon.com/) for sharing the dataset and materials.
# All the credits to this exercise belongs to him.
#
# In order to understand about it go [here](https://blog.codinghorror.com/a-visual-explanation-of-sql-joins/).
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Create the 3 DataFrames based on the following raw data

# %%
raw_data_1 = {
    "subject_id": ["1", "2", "3", "4", "5"],
    "first_name": ["Alex", "Amy", "Allen", "Alice", "Ayoung"],
    "last_name": ["Anderson", "Ackerman", "Ali", "Aoni", "Atiches"],
}

raw_data_2 = {
    "subject_id": ["4", "5", "6", "7", "8"],
    "first_name": ["Billy", "Brian", "Bran", "Bryce", "Betty"],
    "last_name": ["Bonder", "Black", "Balwner", "Brice", "Btisan"],
}

raw_data_3 = {
    "subject_id": ["1", "2", "3", "4", "5", "7", "8", "9", "10", "11"],
    "test_id": [51, 15, 15, 61, 16, 14, 15, 1, 61, 16],
}

# %% [markdown]
# ### Step 3. Assign each to a variable called data1, data2, data3

# %%

# %% [markdown]
# ### Step 4. Join the two dataframes along rows and assign all_data
#
# (`data1` first, then `data2`.)

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. Join the two dataframes along columns and assign to all_data_col
#
# Polars note: column names must be unique, and both DataFrames have the columns
# `subject_id`, `first_name`, `last_name`. Rename the columns of `data2` first (for example
# with the suffix `_2`; the names do not matter for the check, the order does: `data1`'s
# columns first). Hint: `DataFrame.rename` also accepts a function, and `pl.all().name.suffix(...)`
# renames inside `select`.

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. Print data3

# %%

# %% [markdown]
# ### Step 7. Merge all_data and data3 along the subject_id value
#
# Keep only the subjects that are in both (an inner join, the default).

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Merge only the data that has the same 'subject_id' on both data1 and data2
#
# Polars adds the suffix `_right` to the duplicate column names of the right DataFrame
# (pandas uses `_x` / `_y`).

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. Merge all values in data1 and data2, with matching records from both sides where available.
#
# This is a full (outer) join. Polars note: by default a full join keeps the key of both sides
# (`subject_id` and `subject_id_right`). Like pandas, answer with a single `subject_id` column
# (hint: `coalesce=True`).

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. Which subjects of all_data have a test in data3?
#
# Answer with the rows of `all_data` (only its columns) whose `subject_id` appears in `data3`.
# Hint: a *semi* join filters the left DataFrame without adding any columns.

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### Step 11. Which tests in data3 belong to no subject of all_data?
#
# Answer with the rows of `data3` whose `subject_id` does not appear in `all_data`.
# Hint: the opposite of a semi join is an *anti* join.

# %%
q11 = ...
check("q11", q11)
q11

# %% [markdown]
# ### Step 12. Stack all_data and data3 along rows, although their columns differ
#
# `how="vertical"` needs the same columns in both. Find the `how=` option of `pl.concat` that
# takes the union of the columns and fills the missing values with `null`
# (`all_data` first, then `data3`).

# %%
q12 = ...
check("q12", q12)
q12
