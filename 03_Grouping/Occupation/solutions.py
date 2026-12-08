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
# # Occupation - GroupBy
#
# ### Introduction:
#
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# **Polars note:** `group_by` returns the groups in no particular order (pass `maintain_order=True`
# or `.sort()` the result if you want a stable order). Unless a step asks for an order,
# the order of the rows does not matter for the checks.
#
# ### Step 1. Import the necessary libraries

# %%
import polars as pl

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/u.user).

# %% [markdown]
# ### Step 3. Assign it to a variable called users.
#
# The file is separated by `|`. (The pandas version makes `user_id` the index;
# in polars it is an ordinary column.)

# %%
users = pl.read_csv(
    "https://raw.githubusercontent.com/justmarkham/DAT8/master/data/u.user",
    separator="|",
)
users.head()

# %% [markdown]
# ### Step 4. Discover what is the mean age per occupation
#
# A DataFrame with the columns `occupation` and `age` (the mean age).

# %%
q4 = users.group_by("occupation").agg(pl.col("age").mean()).sort("occupation")
q4

# %% [markdown]
# ### Step 5. Discover the male ratio per occupation and sort it from the most to the least
#
# The male ratio is the percentage (0 to 100) of users with gender `M`.
# Answer with a DataFrame with the columns `occupation` and `male_ratio`, sorted by `male_ratio`
# descending. The order matters here: check it with `check("q5", q5, ordered=True)`.
#
# Hint: no `apply` needed. The mean of a boolean expression is the share of `True` values.

# %%
q5 = (
    users.group_by("occupation")
    .agg(male_ratio=(pl.col("gender") == "M").mean() * 100)
    .sort("male_ratio", descending=True)
)
q5

# %%
# or: count the men and divide by the size of the group
(
    users.group_by("occupation")
    .agg(male_ratio=(pl.col("gender") == "M").sum() / pl.len() * 100)
    .sort("male_ratio", descending=True)
)

# %% [markdown]
# ### Step 6. For each occupation, calculate the minimum and maximum ages
#
# A DataFrame with the columns `occupation`, `min`, `max`.

# %%
q6 = (
    users.group_by("occupation")
    .agg(min=pl.col("age").min(), max=pl.col("age").max())
    .sort("occupation")
)
q6

# %% [markdown]
# ### Step 7. For each combination of occupation and gender, calculate the mean age
#
# A DataFrame with the columns `occupation`, `gender` and `age` (the mean age).

# %%
q7 = (
    users.group_by("occupation", "gender")
    .agg(pl.col("age").mean())
    .sort("occupation", "gender")
)
q7

# %% [markdown]
# ### Step 8. For each occupation present the percentage of women and men
#
# A DataFrame with the columns `occupation`, `gender` and `percentage` (0 to 100),
# one row per combination that occurs in the data.
#
# Hint: count the users per occupation and gender, then divide by the total of the occupation
# with a window expression: `.over("occupation")`.

# %%
q8 = (
    users.group_by("occupation", "gender")
    .agg(pl.len())
    .with_columns(percentage=pl.col("len") / pl.col("len").sum().over("occupation") * 100)
    .drop("len")
    .sort("occupation", "gender")
)
q8

# %%
# or in the wide form: one row per occupation, one column per gender
# (occupations without women get a null)
q8.pivot("gender", index="occupation", values="percentage")
