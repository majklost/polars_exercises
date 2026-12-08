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
# # Tips
#
# Check out [Tips Visualization Exercises Video Tutorial](https://youtu.be/oiuKFigW4YM) to watch a data scientist go through the exercises
# (the video uses pandas).

# %% [markdown]
# ### Introduction:
#
# This exercise was created based on the tutorial and documentation from [Seaborn](https://seaborn.pydata.org/)
# The dataset being used is tips from Seaborn.
#
# ### Step 1. Import the necessary libraries:

# %%

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/07_Visualization/Tips/tips.csv).
#
# (A copy of the file is also in this folder: `tips.csv`.)

# %% [markdown]
# ### Step 3. Assign it to a variable called tips

# %%
q3 = ...
check("q3", q3)
q3

# %% [markdown]
# ### Step 4. Delete the unnamed column
#
# The first column is the old pandas index saved to the file without a name; polars reads it as a column
# with an empty name `""`. Remove it and overwrite `tips`.

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# ### Seaborn and polars
#
# Seaborn 0.13 only accepts pandas DataFrames (or dicts of columns) as `data=`.
# Do all the data work in polars and convert the finished DataFrame only for plotting,
# with `.to_pandas()` (needs `pandas` and `pyarrow`, both installed as dependencies here).

# %%
tips_pd = tips.to_pandas()

# %% [markdown]
# ### Step 5. Plot the total_bill column histogram
#
# (The original used `sns.distplot`, which is deprecated in seaborn 0.13; use `sns.histplot`.)

# %%

# %% [markdown]
# ### Step 6. Create a scatter plot presenting the relationship between total_bill and tip

# %%

# %% [markdown]
# ### Step 7. Create one image with the relationship of total_bill, tip and size.
# #### Hint: It is just one function.

# %%

# %% [markdown]
# ### Step 8. Present the relationship between days and total_bill value

# %%

# %% [markdown]
# ### Step 9. Create a scatter plot with the day as the y-axis and tip as the x-axis, differ the dots by sex

# %%

# %% [markdown]
# ### Step 10. Create a box plot presenting the total_bill per day differentiating the time (Dinner or Lunch)

# %%

# %% [markdown]
# ### Step 11. Create two histograms of the tip value based for Dinner and Lunch. They must be side by side.

# %%

# %% [markdown]
# ### Step 12. Create two scatterplots graphs, one for Male and another for Female, presenting the total_bill value and tip relationship, differing by smoker or no smoker
# ### They must be side by side.

# %%

# %% [markdown]
# ### BONUS: Create your own question and answer it using a graph.

# %%
