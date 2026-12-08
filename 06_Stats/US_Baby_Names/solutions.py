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
import polars as pl

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/06_Stats/US_Baby_Names/US_Baby_Names_right.csv).
#
# (The same file is also in this folder: `US_Baby_Names_right.csv`.)

# %% [markdown]
# ### Step 3. Assign it to a variable called baby_names.

# %%
url = "https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/06_Stats/US_Baby_Names/US_Baby_Names_right.csv"
baby_names = pl.read_csv(url)
baby_names.glimpse()

# %% [markdown]
# ### Step 4. See the first 10 entries

# %%
q4 = baby_names.head(10)
q4

# %% [markdown]
# ### Step 5. Delete the unnamed first column and 'Id'
#
# The first column of the file has no name in its header: pandas calls it `Unnamed: 0`, polars
# keeps the empty name `""`. Overwrite `baby_names` with the result.

# %%
baby_names = baby_names.drop("", "Id")
q5 = baby_names
q5.head()

# %%
# or by position: everything except the first two columns
baby_names.select(baby_names.columns[2:])

# %% [markdown]
# ### Step 6. What year has the highest number of baby names in the dataset?
#
# The number of babies is in `Count`: sum it per year. Answer with the year (an integer).

# %%
q6 = (
    baby_names.group_by("Year")
    .agg(pl.col("Count").sum())
    .top_k(1, by="Count")
    .item(0, "Year")
)
q6

# %% [markdown]
# ### Step 7. Are there more male or female names in the dataset?
#
# Count the rows per `Gender`: a DataFrame with the columns `Gender` and `count`.

# %%
q7 = baby_names["Gender"].value_counts()
q7

# %% [markdown]
# ### Step 8. Group the dataset by name and assign to names
#
# Sum `Count` per `Name`: `names` has the columns `Name` and `Count`, one row per name.
# (The pandas version first deletes `Year` so it is not summed. In polars you simply
# aggregate only the column you need.)

# %%
names = baby_names.group_by("Name").agg(pl.col("Count").sum())
q8 = names
q8.sort("Count", descending=True).head()

# %% [markdown]
# ### Step 9. How many different names exist in the dataset?

# %%
q9 = names.height
q9

# %%
# or directly on the original data
baby_names["Name"].n_unique()

# %% [markdown]
# ### Step 10. What is the name with most occurrences?

# %%
q10 = names.top_k(1, by="Count").item(0, "Name")
q10

# %%
# or: the Name at the position of the maximal Count
names["Name"][names["Count"].arg_max()]

# %% [markdown]
# ### Step 11. How many different names have the least occurrences?

# %%
q11 = names.filter(pl.col("Count") == pl.col("Count").min()).height
q11

# %% [markdown]
# ### Step 12. What is the median name occurrence?

# %% [markdown]
# #### Step 12.a. What is the median of `Count` in `names`?

# %%
q12a = names["Count"].median()
q12a

# %% [markdown]
# #### Step 12.b. Which names occur exactly the median number of times?
#
# A DataFrame with the columns `Name` and `Count`.

# %%
q12b = names.filter(pl.col("Count") == pl.col("Count").median())
q12b

# %% [markdown]
# ### Step 13. What is the standard deviation of names?
#
# I.e. of the `Count` column of `names`.

# %%
q13 = names["Count"].std()
q13

# %% [markdown]
# ### Step 14. Get a summary with the mean, min, max, std and quartiles.
#
# Summarize only the `Count` column of `names`.

# %%
q14 = names["Count"].describe()
q14

# %%
# or as a DataFrame
names.select("Count").describe()
