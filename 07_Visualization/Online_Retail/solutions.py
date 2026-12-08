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
# # Online Retails Purchase

# %% [markdown]
# ### Introduction:
#
# **Plotting in polars:** `df.plot` draws charts with [Altair](https://altair-viz.github.io/):
# `df.plot.bar(x=..., y=...)` is a shortcut for `alt.Chart(df).mark_bar().encode(x=..., y=...)`,
# likewise `df.plot.point` and `df.plot.line`. For more complex charts (facets, axis formats, ...)
# use `alt.Chart(df)` directly. Charts cannot be checked automatically, but the data you prepare for them can.
#
# ### Step 1. Import the necessary libraries

# %%
import altair as alt
import polars as pl

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/07_Visualization/Online_Retail/Online_Retail.csv).

# %% [markdown]
# ### Step 3. Assign it to a variable called online_rt
#
# The file (44 MB, 541909 rows) has two quirks:
# * it is not UTF-8: use `encoding="latin1"`,
# * its lines end with `\r` (old Mac style): use `eol_char="\r"`.
#
# Also, `InvoiceNo` looks numeric at the top of the file, but later contains values like `C536379`:
# let polars look at all rows before guessing the types (`infer_schema_length=None`).
#
# Finally, parse `InvoiceDate` (text like `12/1/10 8:26`, i.e. month/day/year hour:minute) into a `Datetime`.
#
# `q3` is the loaded and parsed `online_rt`.
#
# (A copy of the file is in this folder. Reading the local copy with `encoding="latin1"` works *without*
# `eol_char`, because polars then decodes the file in Python, which also translates the `\r` line endings.)

# %%
url = "https://raw.githubusercontent.com/guipsamora/pandas_exercises/master/07_Visualization/Online_Retail/Online_Retail.csv"

online_rt = pl.read_csv(
    url, encoding="latin1", eol_char="\r", infer_schema_length=None
).with_columns(pl.col("InvoiceDate").str.to_datetime("%m/%d/%y %H:%M"))

q3 = online_rt
q3.head()

# %% [markdown]
# ### Step 4. Create a histogram with the 10 countries that have the most 'Quantity' ordered except UK
#
# First prepare the data: a DataFrame with columns `Country` and `Quantity` (the total quantity),
# the 10 countries with the largest total, United Kingdom excluded.

# %%
q4 = (
    online_rt.filter(pl.col("Country") != "United Kingdom")
    .group_by("Country")
    .agg(pl.col("Quantity").sum())
    .top_k(10, by="Quantity")
)
q4

# %% [markdown]
# Now draw it as a bar chart, the countries sorted from the largest quantity.

# %%
q4.plot.bar(
    x=alt.X("Country", sort="-y", title="Countries"),
    y="Quantity",
).properties(title="10 Countries with most orders")

# %% [markdown]
# ### Step 5. Exclude negative Quantity entries
#
# Overwrite `online_rt`. How many rows are left?

# %%
online_rt = online_rt.filter(pl.col("Quantity") > 0)
q5 = online_rt.height
q5

# %% [markdown]
# ### Step 6. Create a scatterplot with the Quantity per UnitPrice by CustomerID for the top 3 Countries (except UK)
#
# First prepare the data:
# 1. group by `CustomerID` and `Country` and sum `Quantity` and `UnitPrice`,
# 2. keep only the groups with a positive `UnitPrice` sum (there is an outlier with a negative price),
# 3. keep only the top 3 countries except UK, which are `Netherlands`, `EIRE` and `Germany`.
#
# The answer is a DataFrame with columns `CustomerID`, `Country`, `Quantity`, `UnitPrice`.
#
# **Polars note:** pandas' `groupby` silently drops rows whose key is missing; polars' `group_by` keeps
# `null` as a group of its own. Rows without a `CustomerID` are not a customer: drop them first.

# %%
top_countries = ["Netherlands", "EIRE", "Germany"]

q6 = (
    online_rt.drop_nulls("CustomerID")
    .group_by("CustomerID", "Country")
    .agg(pl.col("Quantity", "UnitPrice").sum())
    .filter(pl.col("UnitPrice") > 0, pl.col("Country").is_in(top_countries))
    .sort("Country", "CustomerID")
)
q6

# %% [markdown]
# Now draw one scatterplot per country, side by side (Quantity on the x axis, UnitPrice on the y axis).
#
# Hint: `.facet(column="Country")` on an Altair chart.

# %%
alt.Chart(q6).mark_point().encode(x="Quantity", y="UnitPrice").properties(
    width=200, height=200
).facet(column="Country")

# %% [markdown]
# ### Step 7. Investigate why the previous results look so uninformative.
#
# This section might seem a bit tedious to go through. But I've thought of it as some kind of a simulation of problems one might encounter when dealing with data and other people. Besides there is a prize at the end (i.e. Section 8).
#
# (But feel free to jump right ahead into Section 8 if you want; it doesn't require that you finish this section.)
#
# #### Step 7.1 Look at the first line of code in Step 6. And try to figure out if it leads to any kind of problem.
# ##### Step 7.1.1 Display the first few rows of that DataFrame.
#
# Group `online_rt` by `CustomerID` and `Country`, sum `Quantity` and `UnitPrice` (rows without a `CustomerID` dropped)
# and show the first 5 rows ordered by `CustomerID`.
#
# **Polars note:** the order of the groups after `group_by` is not deterministic: sort the result
# (or pass `maintain_order=True`) when you want a stable "first rows".

# %%
q7_1_1 = (
    online_rt.drop_nulls("CustomerID")
    .group_by("CustomerID", "Country")
    .agg(pl.col("Quantity", "UnitPrice").sum())
    .sort("CustomerID", "Country")
    .head(5)
)
q7_1_1

# %% [markdown]
# ##### Step 7.1.2 Think about what that piece of code does and display the dtype of `UnitPrice`

# %%
q7_1_2 = q7_1_1.schema["UnitPrice"]
q7_1_2

# %% [markdown]
# So it's `Float64`. But why did we sum `UnitPrice`, to begin with?
#
# If `UnitPrice` wasn't something that we were interested in then it would be OK,
# since we wouldn't care whether `UnitPrice` was being summed or not.
# But we want our graphs to reflect `UnitPrice`!
#
# Note that summing up `UnitPrice` can be highly misleading. It doesn't tell us much as to what the customer is doing.
# Suppose a customer places one order of 1000 items that are worth $1 each.
# Another customer places a thousand orders of 1 item worth $1.
# There isn't much of a difference between what the former and the latter customers did.
# After all, they've spent the same amount of money.
# So we should be careful when we're summing columns. Sometimes we intend to sum just one column
# (`Quantity` in this case) and another column like `UnitPrice` gets into the mix.

# %% [markdown]
# ##### Step 7.1.3 Pull data from `online_rt` for `CustomerID`s 12346 and 12347.
#
# A DataFrame with all their rows (all columns of `online_rt`); sort it by `UnitPrice`, the most expensive first,
# if you like (the row order is not checked).

# %%
q7_1_3 = online_rt.filter(pl.col("CustomerID").is_in([12346, 12347])).sort(
    "UnitPrice", descending=True
)
q7_1_3

# %%
# a compact view: number of rows and total quantity per customer
q7_1_3.group_by("CustomerID").agg(
    rows=pl.len(), Quantity=pl.col("Quantity").sum()
).sort("CustomerID")

# %% [markdown]
# The result is exactly what we'd suspected. Customer 12346 placed
# one giant order, whereas 12347 placed a lot of smaller orders.
# So we've identified one potential reason why our plots looked so weird at section 6.
#
# At this stage we need to go back to the initial problem we've specified at section 6.
# And make it more precise.

# %% [markdown]
# #### Step 7.2 Reinterpreting the initial problem.
#
# To reiterate the question that we were dealing with:
# "Create a scatterplot with the Quantity per UnitPrice by CustomerID for the top 3 Countries"
#
# The question is open to a set of different interpretations.
# We need to disambiguate.
#
# We could do a single plot by looking at all the data from the top 3 countries.
# Or we could do one plot per country. To keep things consistent with the rest of the exercise,
# let's stick to the latter option. So that's settled.
#
# But "top 3 countries" with respect to what? Two answers suggest themselves:
# Total sales volume (i.e. total quantity sold) or total sales (i.e. revenue).
# This exercise goes for sales volume, so let's stick to that.
#
# ##### Step 7.2.1 Find out the top 3 countries in terms of sales volume.
#
# A list of the 3 country names (United Kingdom excluded), the largest first
# (use `check(..., ordered=True)` to check the order too).

# %%
sales_volume = (
    online_rt.group_by("Country")
    .agg(pl.col("Quantity").sum())
    .sort("Quantity", descending=True)
)

q7_2_1 = sales_volume["Country"][1:4].to_list()  # we are excluding UK
q7_2_1

# %%
# or exclude the UK explicitly
(
    online_rt.filter(pl.col("Country") != "United Kingdom")
    .group_by("Country")
    .agg(pl.col("Quantity").sum())
    .top_k(3, by="Quantity")["Country"]
    .to_list()
)

# %% [markdown]
# ##### Step 7.2.2
#
# Now that we have the top 3 countries, we can focus on the rest of the problem:
# "Quantity per UnitPrice by CustomerID".
# We need to unpack that.
#
# "by CustomerID" part is easy. That means we're going to be plotting one dot per CustomerID's on our plot. In other words, we're going to be grouping by CustomerID.
#
# "Quantity per UnitPrice" is trickier. Here's what we know:
# * One axis will represent a Quantity assigned to a given customer. This is easy; we can just plot the total Quantity for each customer.
# * The other axis will represent a UnitPrice assigned to a given customer. Remember a single customer can have any number of orders with different prices, so summing up prices isn't quite helpful. Besides it's not quite clear what we mean when we say "unit price per customer"; it sounds like price of the customer! A reasonable alternative is that we assign each customer the average amount each has paid per item. So let's settle that question in that manner.
#
# #### Step 7.3 Modify, select and plot data
# ##### Step 7.3.1 Add a column to online_rt called `Revenue` calculate the revenue (Quantity * UnitPrice) from each sale.
# We will use this later to figure out an average price per customer.
#
# Overwrite `online_rt` and show its first 5 rows.

# %%
online_rt = online_rt.with_columns(Revenue=pl.col("Quantity") * pl.col("UnitPrice"))
q7_3_1 = online_rt.head()
q7_3_1

# %% [markdown]
# ##### Step 7.3.2 Group by `CustomerID` and `Country` and find out the average price (`AvgPrice`) each customer spends per unit.
#
# Only for the top 3 countries from 7.2.1 and without rows that have no `CustomerID`.
# A DataFrame with columns `CustomerID`, `Country`, `Quantity` (sum), `Revenue` (sum)
# and `AvgPrice` = `Revenue` / `Quantity`.

# %%
plottable = (
    online_rt.filter(pl.col("Country").is_in(q7_2_1))
    .drop_nulls("CustomerID")
    .group_by("CustomerID", "Country")
    .agg(pl.col("Quantity", "Revenue").sum())
    .with_columns(AvgPrice=pl.col("Revenue") / pl.col("Quantity"))
    .sort("Country", "CustomerID")
)
q7_3_2 = plottable
q7_3_2

# %% [markdown]
# ##### Step 7.3.3 Plot
#
# Again one scatterplot per country, now with `AvgPrice` on the y axis.

# %%
alt.Chart(plottable).mark_point().encode(x="Quantity", y="AvgPrice").properties(
    width=200, height=200
).facet(column="Country")

# %% [markdown]
# #### Step 7.4 What to do now?
# We aren't much better-off than what we started with. The data are still extremely scattered around and don't seem quite informative.
#
# But we shouldn't despair!
# There are two things to realize:
# 1) The data seem to be skewed towards the axes (e.g. we don't have any values where Quantity = 50000 and AvgPrice = 5). So that might suggest a trend.
# 2) We have more data! We've only been looking at the data from 3 different countries and they are plotted on different graphs.
#
# So: we should plot the data regardless of `Country` and hopefully see a less scattered graph.
#
# ##### Step 7.4.1 Plot the data for each `CustomerID` on a single graph
#
# First prepare the data: group by `CustomerID` only (all countries, rows without a `CustomerID` dropped).
# A DataFrame with columns `CustomerID`, `Quantity` (sum), `Revenue` (sum) and `AvgPrice` = `Revenue` / `Quantity`.

# %%
plottable = (
    online_rt.drop_nulls("CustomerID")
    .group_by("CustomerID")
    .agg(pl.col("Quantity", "Revenue").sum())
    .with_columns(AvgPrice=pl.col("Revenue") / pl.col("Quantity"))
    .sort("CustomerID")
)
q7_4_1 = plottable
q7_4_1

# %% [markdown]
# Now draw the scatterplot (Quantity on the x axis, AvgPrice on the y axis).

# %%
plottable.plot.point(x="Quantity", y="AvgPrice")

# %% [markdown]
# Turns out the graph is still extremely skewed towards the axes like an exponential decay function.
#
# ##### Step 7.4.2 Zoom in so we can see that curve more clearly
#
# Show only Quantity from -40 to 2000 and AvgPrice from -1 to 80.
#
# Hint: `alt.X("Quantity", scale=alt.Scale(domain=[...]))` sets the axis range, `mark_point(clip=True)` hides the points outside.

# %%
alt.Chart(plottable).mark_point(clip=True).encode(
    x=alt.X("Quantity", scale=alt.Scale(domain=[-40, 2000])),
    y=alt.Y("AvgPrice", scale=alt.Scale(domain=[-1, 80])),
)

# %%
# or: filter the data instead of clipping the chart
plottable.filter(
    pl.col("Quantity").is_between(-40, 2000), pl.col("AvgPrice").is_between(-1, 80)
).plot.point(x="Quantity", y="AvgPrice")

# %% [markdown]
# And there is still that pattern, this time in close-up!

# %% [markdown]
# ### 8. Plot a line chart showing revenue (y) per UnitPrice (x).
#
# Did Step 7 give us any insights about the data? Sure! As average price increases, the quantity ordered decreases. But that's hardly surprising. It would be surprising if that wasn't the case!
#
# Nevertheless the rate of drop in quantity is so drastic, it makes me wonder how our revenue changes with respect to item price. It would not be that surprising if it didn't change that much. But it would be interesting to know whether most of our revenue comes from expensive or inexpensive items, and how that relation looks like.
#
# That is what we are going to do now.
#
# #### 8.1 Group `UnitPrice` by intervals of 1 for prices [0,50), and sum `Quantity` and `Revenue`.
#
# The intervals are [0, 1), [1, 2), ..., [49, 50). The answer is a DataFrame with columns `price`
# (the lower bound of the interval: 0, 1, ..., 49), `Quantity` and `Revenue`, sorted by `price`.
# Intervals without any sale simply do not appear.
#
# Hint: the lower bound of the interval is `UnitPrice` rounded down (`floor`). And you can group by an expression.

# %%
price_start = 0
price_end = 50
price_interval = 1

revenue_per_price = (
    online_rt.filter(pl.col("UnitPrice").is_between(price_start, price_end, closed="left"))
    .group_by(price=(pl.col("UnitPrice") // price_interval) * price_interval)
    .agg(pl.col("Quantity", "Revenue").sum())
    .sort("price")
)
q8_1 = revenue_per_price
q8_1

# %% [markdown]
# **Polars note:** `pl.col("UnitPrice").cut(breaks, left_closed=True)` also puts values into intervals,
# but it gives labels like `"[0, 1)"` (a categorical), not numbers; numbers are easier to plot on a line chart.
# (The pandas solution used `pd.cut(..., np.arange(0, 50, 1))`, whose intervals are right-closed, (0, 1], ..., (48, 49].)

# %% [markdown]
# #### 8.2 Plot.

# %%
revenue_per_price.plot.line(
    x=alt.X("price", title=f"Unit Price (in intervals of {price_interval})"),
    y=alt.Y("Revenue", title="Revenue"),
)

# %% [markdown]
# #### 8.3 Make it look nicer.
# x-axis needs values.
# y-axis isn't that easy to read; show in terms of millions.
#
# Hint: `alt.Axis(values=[...])` chooses the ticks, `alt.Axis(format="$.2s")` writes 1500000 as `$1.5M`.

# %%
alt.Chart(revenue_per_price).mark_line().encode(
    x=alt.X(
        "price",
        title=f"Unit Price (in buckets of {price_interval})",
        axis=alt.Axis(values=list(range(price_start, price_end, 3))),
    ),
    y=alt.Y("Revenue", title="Revenue", axis=alt.Axis(format="$.2s")),
)

# %% [markdown]
# Looks like a major chunk of our revenue comes from items worth $0-$3!

# %% [markdown]
# ### BONUS: Create your own question and answer it.

# %%
