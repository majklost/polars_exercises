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
# # Scores

# %% [markdown]
# ### Introduction:
#
# This time you will create the data.
#
# ***Exercise based on [Chris Albon](http://chrisalbon.com/) work, the credits belong to him.***
#
# **Plotting in polars:** `df.plot` draws charts with [Altair](https://altair-viz.github.io/):
# `df.plot.point(x=..., y=..., size=..., color=...)` is a shortcut for
# `alt.Chart(df).mark_point().encode(x=..., y=..., size=..., color=...)`.
# Matplotlib works too: it accepts polars Series directly (`plt.scatter(df["a"], df["b"])`).
#
# ### Step 1. Import the necessary libraries

# %%

# %% [markdown]
# ### Step 2. Create the DataFrame
#
# Here is the data. Build a DataFrame `df` from it with the column order
# `first_name`, `last_name`, `age`, `female`, `preTestScore`, `postTestScore`.

# %%
raw_data = {
    "first_name": ["Jason", "Molly", "Tina", "Jake", "Amy"],
    "last_name": ["Miller", "Jacobson", "Ali", "Milner", "Cooze"],
    "female": [0, 1, 1, 0, 1],
    "age": [42, 52, 36, 24, 73],
    "preTestScore": [4, 24, 31, 2, 3],
    "postTestScore": [25, 94, 57, 62, 70],
}

# %%
q2 = ...
check("q2", q2)
q2

# %% [markdown]
# ### Step 3. Create a Scatterplot of preTestScore and postTestScore, with the size of each point determined by age
# #### Hint: Don't forget to place the labels

# %%

# %% [markdown]
# ### Step 4. Create a Scatterplot of preTestScore and postTestScore.
# ### This time the size should be 4.5 times the postTestScore and the color determined by sex
#
# First prepare the data: add two columns to `df` (keep the original ones):
# `size` = 4.5 * `postTestScore` and `sex` = `"female"` or `"male"` (derived from the 0/1 column `female`).
#
# Hint: `pl.when(...).then(...).otherwise(...)`.

# %%
q4 = ...
check("q4", q4)
q4

# %% [markdown]
# Now draw the chart. In Altair the `size` channel is scaled to a range of sizes by default;
# `scale=None` uses the values as the marker area directly (like matplotlib's `s=`).

# %%

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
