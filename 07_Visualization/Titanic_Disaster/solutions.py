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
import matplotlib.pyplot as plt
import numpy as np
import polars as pl
import seaborn as sns

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/07_Visualization/Titanic_Disaster/train.csv)
#
# (The link in the original pandas exercise is dead; this is the same file. A copy is also in this folder: `train.csv`.)

# %% [markdown]
# ### Step 3. Assign it to a variable titanic

# %%
url = "https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/07_Visualization/Titanic_Disaster/train.csv"

titanic = pl.read_csv(url)

q3 = titanic
q3.head()

# %% [markdown]
# ### Step 4. Set PassengerId as the index
#
# Polars has no index, so `PassengerId` simply stays a regular column. A column can still act as a key,
# though, if its values are unique. Is `PassengerId` unique? (Answer `True` or `False`.)

# %%
q4 = titanic["PassengerId"].is_unique().all()
q4

# %%
# or: compare the number of distinct values with the number of rows
titanic["PassengerId"].n_unique() == titanic.height

# %% [markdown]
# ### Step 5. Create a pie chart presenting the male/female proportion
#
# First prepare the data: a DataFrame with columns `Sex` and `count`, the number of passengers of each sex.
# (Sorted from the largest group, so that the colors below are assigned predictably.)

# %%
q5 = titanic["Sex"].value_counts(sort=True)
q5

# %%
# or with group_by
titanic.group_by("Sex").len("count")

# %% [markdown]
# Now draw the pie chart. Matplotlib accepts polars Series directly.

# %%
plt.pie(
    # the counts
    q5["count"],
    # with the labels being the sexes
    labels=q5["Sex"],
    # with no shadows
    shadow=False,
    # with colors
    colors=["blue", "red"],
    # with one slice exploded out
    explode=(0.15, 0),
    # with the start angle at 90 degrees
    startangle=90,
    # with the percent listed as a fraction
    autopct="%1.1f%%",
)

# make the pie round
plt.axis("equal")

# Set labels
plt.title("Sex Proportion")

# View the plot
plt.tight_layout()
plt.show()

# %% [markdown]
# ### Seaborn and polars
#
# Seaborn 0.13 only accepts pandas DataFrames (or dicts of columns) as `data=`.
# Do all the data work in polars and convert the finished DataFrame only for plotting,
# with `.to_pandas()` (needs `pandas` and `pyarrow`, both installed as dependencies here).

# %%
# exercise: keep
titanic_pd = titanic.to_pandas()

# %% [markdown]
# ### Step 6. Create a scatterplot with the Fare paid and the Age, differ the plot color by gender

# %%
# creates the plot
lm = sns.lmplot(data=titanic_pd, x="Age", y="Fare", hue="Sex", fit_reg=False)

# set title
lm.set(title="Fare x Age")

# get the axes object and tweak it
axes = lm.axes
axes[0, 0].set_ylim(-5,)
axes[0, 0].set_xlim(-5, 85)
plt.show()

# %%
# or with the axes-level scatterplot
sns.scatterplot(data=titanic_pd, x="Age", y="Fare", hue="Sex").set(title="Fare x Age")
plt.show()

# %% [markdown]
# ### Step 7. How many people survived?

# %%
q7 = titanic["Survived"].sum()
q7

# %% [markdown]
# ### Step 8. Create a histogram with the Fare paid
#
# Use bins of width 10 from 0 to 600 (hint: `np.arange`).

# %%
# create bins interval using numpy
binsVal = np.arange(0, 600, 10)

# create the plot (a polars Series works as the input)
plt.hist(titanic["Fare"], bins=binsVal)

# Set the title and labels
plt.xlabel("Fare")
plt.ylabel("Frequency")
plt.title("Fare Paid Histogram")

# show the plot
plt.show()

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
