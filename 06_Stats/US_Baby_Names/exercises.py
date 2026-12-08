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
# # US - Baby Names
#
# Check out [Baby Names Exercises Video Tutorial](https://youtu.be/Daf2QNAy-qA) to watch a data scientist go through the exercises (in pandas)

# %% [markdown]
# ### Introduction:
#
# We are going to use a subset of [US Baby Names](https://www.kaggle.com/kaggle/us-baby-names) from Kaggle.
# In the file it will be names from 2004 until 2014
#
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/06_Stats/US_Baby_Names/US_Baby_Names_right.csv).
#
# (The same file is also in this folder: `US_Baby_Names_right.csv`.)

# %% [markdown]
# ### Step 3. Assign it to a variable called baby_names.

# %%

# %% [markdown]
# ### Step 4. See the first 10 entries

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. Delete the unnamed first column and 'Id'
#
# The first column of the file has no name in its header: pandas calls it `Unnamed: 0`, polars
# keeps the empty name `""`. Overwrite `baby_names` with the result.

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# ### Step 6. What year has the highest number of baby names in the dataset?
#
# The number of babies is in `Count`: sum it per year. Answer with the year (an integer).

# %%
q6 = ...
check("q6", q6)
q6

# %% [markdown]
# ### Step 7. Are there more male or female names in the dataset?
#
# Count the rows per `Gender`: a DataFrame with the columns `Gender` and `count`.

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Group the dataset by name and assign to names
#
# Sum `Count` per `Name`: `names` has the columns `Name` and `Count`, one row per name.
# (The pandas version first deletes `Year` so it is not summed. In polars you simply
# aggregate only the column you need.)

# %%
q8 = ...
check("q8", q8)
q8

# %% [markdown]
# ### Step 9. How many different names exist in the dataset?

# %%
q9 = ...
check("q9", q9)
q9

# %% [markdown]
# ### Step 10. What is the name with most occurrences?

# %%
q10 = ...
check("q10", q10)
q10

# %% [markdown]
# ### Step 11. How many different names have the least occurrences?

# %%
q11 = ...
check("q11", q11)
q11

# %% [markdown]
# ### Step 12. What is the median name occurrence?

# %% [markdown]
# #### Step 12.a. What is the median of `Count` in `names`?

# %%
q12a = ...
check("q12a", q12a)
q12a

# %% [markdown]
# #### Step 12.b. Which names occur exactly the median number of times?
#
# A DataFrame with the columns `Name` and `Count`.

# %%
q12b = ...
check("q12b", q12b)
q12b

# %% [markdown]
# ### Step 13. What is the standard deviation of names?
#
# I.e. of the `Count` column of `names`.

# %%
q13 = ...
check("q13", q13)
q13

# %% [markdown]
# ### Step 14. Get a summary with the mean, min, max, std and quartiles.
#
# Summarize only the `Count` column of `names`.

# %%
q14 = ...
check("q14", q14)
q14
