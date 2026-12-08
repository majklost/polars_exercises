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
# # Student Alcohol Consumption

# %% [markdown]
# ### Introduction:
#
# This time you will download a dataset from the UCI.
#
# The pandas version of this exercise uses `apply` / `applymap` with lambdas.
# In polars you usually do not apply a Python function to every value: you build
# **expressions** (`pl.col(...)`, the `.str` namespace, arithmetic, `pl.when(...)`) and
# polars runs them in fast native code. You can still write your own transformation
# functions, they just take and **return expressions** instead of single values.
#
# ### Step 1. Import the necessary libraries

# %%
import polars as pl
import polars.selectors as cs

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/04_Apply/Students_Alcohol_Consumption/student-mat.csv).

# %% [markdown]
# ### Step 3. Assign it to a variable called df.

# %%
csv_url = "https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/04_Apply/Students_Alcohol_Consumption/student-mat.csv"
df = pl.read_csv(csv_url)
df.head()

# %% [markdown]
# ### Step 4. For the purpose of this exercise slice the dataframe from 'school' until the 'guardian' column
#
# Assign the result to `stud_alcoh`.
# Hint: indexing with `df[:, "a":"b"]` takes a range of columns by name (both ends included);
# `polars.selectors.by_index` selects columns by position.

# %%
stud_alcoh = df[:, "school":"guardian"]
q4 = stud_alcoh
q4

# %%
# or by position with a selector
df.select(cs.by_index(range(12)))

# %% [markdown]
# ### Step 5. Create a function called `capitalizer` that capitalizes strings.
#
# Polars way: the function takes a column name and **returns an expression**, e.g.
# `capitalizer("Mjob")` should be an expression you can put into `select` / `with_columns`.
# Capitalize like Python's `str.capitalize`: first letter upper case, the rest lower case
# (`"at_home"` -> `"At_home"`). Careful: `.str.to_titlecase()` gives `"At_Home"`.
# Hint: `.str.head`, `.str.slice`, `.str.to_uppercase`, `.str.to_lowercase`; strings can be joined with `+`.

# %%
def capitalizer(name: str) -> pl.Expr:
    col = pl.col(name)
    return col.str.head(1).str.to_uppercase() + col.str.slice(1).str.to_lowercase()


# %% [markdown]
# ### Step 6. Capitalize both Mjob and Fjob
#
# Answer with a DataFrame that has just the two capitalized columns `Mjob` and `Fjob`
# (do not change `stud_alcoh` yet).

# %%
q6 = stud_alcoh.select(capitalizer("Mjob"), capitalizer("Fjob"))
q6

# %%
# slow alternative: map_elements calls a Python function for every single value
stud_alcoh.select(
    pl.col("Mjob", "Fjob").map_elements(str.capitalize, return_dtype=pl.String)
)

# %% [markdown]
# ### Step 7. Print the last elements of the data set.

# %%
q7 = stud_alcoh.tail()
q7

# %% [markdown]
# ### Step 8. Did you notice the original dataframe is still lowercase? Why is that? Fix it and capitalize Mjob and Fjob.
#
# Polars note: DataFrames are never changed in place. `select` / `with_columns` return a
# **new** DataFrame, so you have to assign the result back to `stud_alcoh`.
# Answer with the whole updated `stud_alcoh`.

# %%
stud_alcoh = stud_alcoh.with_columns(capitalizer("Mjob"), capitalizer("Fjob"))
q8 = stud_alcoh
q8

# %% [markdown]
# ### Step 9. Create a function called majority that returns a boolean value to a new column called legal_drinker (Consider majority as older than 17 years old)
#
# Add the column to `stud_alcoh` (assign it back) and answer with the whole DataFrame.
# Hint: `majority` can take an expression such as `pl.col("age")` and return a boolean expression;
# no `if` is needed (for real if/else logic in expressions use `pl.when(...).then(...).otherwise(...)`).

# %%
def majority(age: pl.Expr) -> pl.Expr:
    return age > 17


# %%
stud_alcoh = stud_alcoh.with_columns(legal_drinker=majority(pl.col("age")))
q9 = stud_alcoh
q9

# %%
# the same with when/then/otherwise
stud_alcoh.with_columns(
    legal_drinker=pl.when(pl.col("age") > 17).then(True).otherwise(False)
)

# %% [markdown]
# ### Step 10. Multiply every number of the dataset by 10.
# ##### I know this makes no sense, don't forget it is just an exercise
#
# Only the integer columns are numbers (`legal_drinker` is boolean and stays as it is).
# Answer with the resulting DataFrame (you do not need to assign it back to `stud_alcoh`).
# Hint: `polars.selectors` select all integer columns at once, and an expression on a
# selector is applied to every selected column.

# %%
q10 = stud_alcoh.with_columns(cs.integer() * 10)
q10.head(10)

# %%
# with your own function that returns an expression
def times10(expr: pl.Expr) -> pl.Expr:
    return expr * 10


stud_alcoh.with_columns(times10(cs.integer())).head(10)
