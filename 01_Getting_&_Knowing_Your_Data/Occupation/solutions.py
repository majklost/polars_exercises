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
# # Occupation - Getting and Knowing your Data
#
# This time we are going to pull data directly from the internet.
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# ### Step 1. Import the necessary libraries

# %%
import polars as pl
import polars.selectors as cs

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/u.user).

# %% [markdown]
# ### Step 3. Assign it to a variable called users
#
# The file is separated by `|`. (The pandas version makes `user_id` the index.
# Polars has no index, so `user_id` simply stays a regular column.)

# %%
users = pl.read_csv(
    "https://raw.githubusercontent.com/justmarkham/DAT8/master/data/u.user",
    separator="|",
)

# %% [markdown]
# ### Step 4. See the first 25 entries

# %%
q4 = users.head(25)
q4

# %% [markdown]
# ### Step 5. See the last 10 entries

# %%
q5 = users.tail(10)
q5

# %% [markdown]
# ### Step 6. What is the number of observations in the dataset?

# %%
q6 = users.height
q6

# %% [markdown]
# ### Step 7. What is the number of columns in the dataset?

# %%
q7 = users.width
q7

# %% [markdown]
# ### Step 8. Print the name of all the columns.

# %%
q8 = users.columns
q8

# %% [markdown]
# ### Step 9. How is the dataset indexed?
#
# There is no index in polars. A column can still act as a key, though, if its values are unique.
# Is `user_id` unique? (Answer `True` or `False`.)

# %%
q9 = users["user_id"].is_unique().all()
q9

# %%
# or: compare the number of distinct values with the number of rows
users["user_id"].n_unique() == users.height

# %% [markdown]
# ### Step 10. What is the data type of each column?

# %%
q10 = users.schema
q10

# %% [markdown]
# ### Step 11. Print only the occupation column

# %%
# as a Series
q11 = users["occupation"]
q11

# %%
# or as a one-column DataFrame
users.select("occupation")

# %% [markdown]
# ### Step 12. How many different occupations are in this dataset?

# %%
q12 = users["occupation"].n_unique()
q12

# %% [markdown]
# ### Step 13. What is the most frequent occupation?

# %%
q13 = users["occupation"].value_counts(sort=True).item(0, "occupation")
q13

# %%
# or with mode() (returns a Series, because there can be ties)
users["occupation"].mode()

# %% [markdown]
# ### Step 14. Summarize the DataFrame.

# %%
q14 = users.describe()
q14  # Notice: unlike pandas, describe() covers string columns too (count, nulls, min, max)

# %% [markdown]
# ### Step 15. Summarize only the numeric columns
#
# Hint: `polars.selectors`.

# %%
q15 = users.select(cs.numeric()).describe()
q15

# %% [markdown]
# ### Step 16. Summarize only the occupation column

# %%
q16 = users["occupation"].describe()
q16

# %% [markdown]
# ### Step 17. What is the mean age of users? (rounded to a whole number)

# %%
q17 = round(users["age"].mean())
q17

# %% [markdown]
# ### Step 18. What is the age with least occurrence?
#
# There is a tie: give a list of all such ages.

# %%
q18 = (
    users["age"]
    .value_counts()
    .filter(pl.col("count") == pl.col("count").min())
    .sort("age")["age"]
    .to_list()
)
q18
