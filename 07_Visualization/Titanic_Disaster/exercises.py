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
# # Visualizing the Titanic Disaster
#
# Check out [Titanic Visualization Exercises Video Tutorial](https://youtu.be/CBT0buoF_Ns) to watch a data scientist go through the exercises
# (the video uses pandas).

# %% [markdown]
# ### Introduction:
#
# This exercise is based on the titanic Disaster dataset available at [Kaggle](https://www.kaggle.com/c/titanic).
# To know more about the variables check [here](https://www.kaggle.com/c/titanic/data)
#
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/07_Visualization/Titanic_Disaster/train.csv)
#
# (The link in the original pandas exercise is dead; this is the same file. A copy is also in this folder: `train.csv`.)

# %% [markdown]
# ### Step 3. Assign it to a variable titanic

# %%
q3 = ...
check("q3", q3)
q3

# %% [markdown]
# ### Step 4. Set PassengerId as the index
#
# Polars has no index, so `PassengerId` simply stays a regular column. A column can still act as a key,
# though, if its values are unique. Is `PassengerId` unique? (Answer `True` or `False`.)

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Step 5. Create a pie chart presenting the male/female proportion
#
# First prepare the data: a DataFrame with columns `Sex` and `count`, the number of passengers of each sex.
# (Sorted from the largest group, so that the colors below are assigned predictably.)

# %%
q5 = ...
check("q5", q5)
q5

# %% [markdown]
# Now draw the pie chart. Matplotlib accepts polars Series directly.

# %%

# %% [markdown]
# ### Seaborn and polars
#
# Seaborn 0.13 only accepts pandas DataFrames (or dicts of columns) as `data=`.
# Do all the data work in polars and convert the finished DataFrame only for plotting,
# with `.to_pandas()` (needs `pandas` and `pyarrow`, both installed as dependencies here).

# %%
titanic_pd = titanic.to_pandas()

# %% [markdown]
# ### Step 6. Create a scatterplot with the Fare paid and the Age, differ the plot color by gender

# %%

# %% [markdown]
# ### Step 7. How many people survived?

# %%
q7 = ...
check("q7", q7)
q7

# %% [markdown]
# ### Step 8. Create a histogram with the Fare paid
#
# Use bins of width 10 from 0 to 600 (hint: `np.arange`).

# %%

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
