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
# # Occupation - Getting and Knowing your Data
#
# This time we are going to pull data directly from the internet.
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/u.user).

# %% [markdown]
# ### Step 3. Assign it to a variable called users
#
# The file is separated by `|`. (The pandas version makes `user_id` the index.
# Polars has no index, so `user_id` simply stays a regular column.)

# %%

# %% [markdown]
# ### Step 4. See the first 25 entries

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. See the last 10 entries

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. What is the number of observations in the dataset?

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. What is the number of columns in the dataset?

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Print the name of all the columns.

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. How is the dataset indexed?
#
# There is no index in polars. A column can still act as a key, though, if its values are unique.
# Is `user_id` unique? (Answer `True` or `False`.)

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. What is the data type of each column?

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### Step 11. Print only the occupation column

# %%
q11 = ...
check("q11", q11)
q11

# %% [markdown]
# ### Step 12. How many different occupations are in this dataset?

# %%
q12 = ...
check("q12", q12)
q12

# %% [markdown]
# ### Step 13. What is the most frequent occupation?

# %%
q13 = ...
check("q13", q13)
q13

# %% [markdown]
# ### Step 14. Summarize the DataFrame.

# %%
q14 = ...
check("q14", q14)
q14

# %% [markdown]
# ### Step 15. Summarize only the numeric columns
#
# Hint: `polars.selectors`.

# %%
q15 = ...
check("q15", q15)
q15

# %% [markdown]
# ### Step 16. Summarize only the occupation column

# %%
q16 = ...
check("q16", q16)
q16

# %% [markdown]
# ### Step 17. What is the mean age of users? (rounded to a whole number)

# %%
q17 = ...
check("q17", q17)
q17

# %% [markdown]
# ### Step 18. What is the age with least occurrence?
#
# There is a tie: give a list of all such ages.

# %%
q18 = ...
check("q18", q18)
q18
