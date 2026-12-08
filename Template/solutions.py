# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Template - <Topic>
#
# How to write a new exercise: copy this file to `<chapter>/<Dataset>/solutions.py`, fill it in, then run
#
#     uv run python tools/build.py "<chapter>/<Dataset>"
#
# which generates `exercises.py` / `exercises.ipynb` and executes `solutions.ipynb`.
#
# Conventions (see tools/build.py):
# * answer of step N goes to a top-level variable `qN` (sub-steps: `q13a`, `q13b`) in the cell right
#   under the step; it must be plain data (scalar, str, list, DataFrame, Series, dtype, schema);
# * extra code cells directly after an answer cell are alternative solutions (dropped from exercises);
# * a cell starting with `# exercise: keep` is copied to the exercises verbatim (given code);
# * any other code cell becomes an empty cell in the exercises;
# * state the expected answer form in the step text when it is not obvious.
#
# ### Step 1. Import the necessary libraries

# %%
import polars as pl

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv).

# %% [markdown]
# ### Step 3. Assign it to a variable called df

# %%
df = pl.read_csv(
    "https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv",
    separator="\t",
)

# %% [markdown]
# ### Step 4. How many rows are there?

# %%
q4 = df.height
q4

# %%
# alternative solution (not shown in the exercises)
len(df)
