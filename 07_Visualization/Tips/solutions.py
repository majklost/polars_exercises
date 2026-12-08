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
import matplotlib.pyplot as plt
import polars as pl
import seaborn as sns

# set seaborn style to white
sns.set_style("white")

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/07_Visualization/Tips/tips.csv).
#
# (A copy of the file is also in this folder: `tips.csv`.)

# %% [markdown]
# ### Step 3. Assign it to a variable called tips

# %%
url = "https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/07_Visualization/Tips/tips.csv"
tips = pl.read_csv(url)

q3 = tips
q3.head()

# %% [markdown]
# ### Step 4. Delete the unnamed column
#
# The first column is the old pandas index saved to the file without a name; polars reads it as a column
# with an empty name `""`. Remove it and overwrite `tips`.

# %%
tips = tips.drop("")
q4 = tips
q4.head()

# %%
# or: drop the first column, whatever its name
tips.drop(tips.columns[0])

# %% [markdown]
# ### Seaborn and polars
#
# Seaborn 0.13 only accepts pandas DataFrames (or dicts of columns) as `data=`.
# Do all the data work in polars and convert the finished DataFrame only for plotting,
# with `.to_pandas()` (needs `pandas` and `pyarrow`, both installed as dependencies here).

# %%
# exercise: keep
tips_pd = tips.to_pandas()

# %% [markdown]
# ### Step 5. Plot the total_bill column histogram
#
# (The original used `sns.distplot`, which is deprecated in seaborn 0.13; use `sns.histplot`.)

# %%
# create histogram with a density curve
ttbill = sns.histplot(data=tips_pd, x="total_bill", kde=True)

# set labels and titles
ttbill.set(xlabel="Value", ylabel="Frequency", title="Total Bill")

# take out the right and upper borders
sns.despine()
plt.show()

# %% [markdown]
# ### Step 6. Create a scatter plot presenting the relationship between total_bill and tip

# %%
sns.jointplot(data=tips_pd, x="total_bill", y="tip")
plt.show()

# %% [markdown]
# ### Step 7. Create one image with the relationship of total_bill, tip and size.
# #### Hint: It is just one function.

# %%
sns.pairplot(tips_pd)
plt.show()

# %% [markdown]
# ### Step 8. Present the relationship between days and total_bill value

# %%
sns.stripplot(data=tips_pd, x="day", y="total_bill", jitter=True)
plt.show()

# %% [markdown]
# ### Step 9. Create a scatter plot with the day as the y-axis and tip as the x-axis, differ the dots by sex

# %%
sns.stripplot(data=tips_pd, x="tip", y="day", hue="sex", jitter=True)
plt.show()

# %% [markdown]
# ### Step 10. Create a box plot presenting the total_bill per day differentiating the time (Dinner or Lunch)

# %%
sns.boxplot(data=tips_pd, x="day", y="total_bill", hue="time")
plt.show()

# %% [markdown]
# ### Step 11. Create two histograms of the tip value based for Dinner and Lunch. They must be side by side.

# %%
# better seaborn style
sns.set_theme(style="ticks")

# creates FacetGrid
g = sns.FacetGrid(tips_pd, col="time")
g.map(plt.hist, "tip")
plt.show()

# %%
# or with the figure-level function displot
sns.displot(data=tips_pd, x="tip", col="time")
plt.show()

# %% [markdown]
# ### Step 12. Create two scatterplots graphs, one for Male and another for Female, presenting the total_bill value and tip relationship, differing by smoker or no smoker
# ### They must be side by side.

# %%
g = sns.FacetGrid(tips_pd, col="sex", hue="smoker")
g.map(plt.scatter, "total_bill", "tip", alpha=0.7)
g.add_legend()
plt.show()

# %%
# or with the figure-level function relplot
sns.relplot(data=tips_pd, x="total_bill", y="tip", col="sex", hue="smoker", alpha=0.7)
plt.show()

# %% [markdown]
# ### BONUS: Create your own question and answer it using a graph.

# %%
