# ---
# jupyter:
#   jupytext:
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
# # Ex3 - Getting and Knowing your Data
#
# Check out [Occupation Exercises Video Tutorial](https://www.youtube.com/watch?v=W8AB5s-L3Rw&list=PLgJhDSE2ZLxaY_DigHeiIDC1cD09rXgJv&index=4) to watch a data scientist go through the exercises

# %% [markdown]
# This time we are going to pull data directly from the internet.
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# ### Step 1. Import the necessary libraries

# %%
import pandas as pd

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/u.user). 

# %% [markdown]
# ### Step 3. Assign it to a variable called users and use the 'user_id' as index

# %%
users = pd.read_csv('https://raw.githubusercontent.com/justmarkham/DAT8/master/data/u.user', 
                      sep='|', index_col='user_id')

# %% [markdown]
# ### Step 4. See the first 25 entries

# %%
users.head(25)

# %% [markdown]
# ### Step 5. See the last 10 entries

# %%
users.tail(10)

# %% [markdown]
# ### Step 6. What is the number of observations in the dataset?

# %%
users.shape[0]

# %% [markdown]
# ### Step 7. What is the number of columns in the dataset?

# %%
users.shape[1]

# %% [markdown]
# ### Step 8. Print the name of all the columns.

# %%
users.columns

# %% [markdown]
# ### Step 9. How is the dataset indexed?

# %%
# "the index" (aka "the labels")
users.index

# %% [markdown]
# ### Step 10. What is the data type of each column?

# %%
users.dtypes

# %% [markdown]
# ### Step 11. Print only the occupation column

# %%
users.occupation

#or

users['occupation']

# %% [markdown]
# ### Step 12. How many different occupations are in this dataset?

# %%
users.occupation.nunique()
#or by using value_counts() which returns the count of unique elements
#users.occupation.value_counts().count()

# %% [markdown]
# ### Step 13. What is the most frequent occupation?

# %%
#Because "most" is asked
users.occupation.value_counts().head(1).index[0]

#or
#to have the top 5

# users.occupation.value_counts().head()

# %% [markdown]
# ### Step 14. Summarize the DataFrame.

# %%
users.describe() #Notice: by default, only the numeric columns are returned. 

# %% [markdown]
# ### Step 15. Summarize all the columns

# %%
users.describe(include = "all") #Notice: By default, only the numeric columns are returned.

# %% [markdown]
# ### Step 16. Summarize only the occupation column

# %%
users.occupation.describe()

# %% [markdown]
# ### Step 17. What is the mean age of users?

# %%
round(users.age.mean())

# %% [markdown]
# ### Step 18. What is the age with least occurrence?

# %%
users.age.value_counts().tail() #7, 10, 11, 66 and 73 years -> only 1 occurrence
