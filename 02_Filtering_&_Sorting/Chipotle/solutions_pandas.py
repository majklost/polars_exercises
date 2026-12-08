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
# # Ex1 - Filtering and Sorting Data
#
# Check out [Chipotle Exercises Video Tutorial](https://youtu.be/ZZPiWZpdekA) to watch a data scientist go through the exercises

# %% [markdown]
# This time we are going to pull data directly from the internet.
# Special thanks to: https://github.com/justmarkham for sharing the dataset and materials.
#
# ### Step 1. Import the necessary libraries

# %%
import pandas as pd

# %% [markdown]
# ### Step 2. Import the dataset from this [address](https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv). 

# %% [markdown]
# ### Step 3. Assign it to a variable called chipo.

# %%
url = 'https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv'

chipo = pd.read_csv(url, sep = '\t')

# %% [markdown]
# ### Step 4. How many products cost more than $10.00?

# %%
# the item price column is actullay the price of the product multiplied by the quantity
chipo.loc[(chipo["choice_description"] == '[Diet Coke]') & (chipo["item_name"] == "Canned Soda")]

# %%
# adding a new column representing the price of each single product in float
chipo["item_price"] = chipo["item_price"].str.replace("$", "", regex=False).astype(float)
chipo["product_price"] = chipo["item_price"] / chipo["quantity"]
chipo

# %%
#checking everything is correct
chipo.loc[(chipo["choice_description"] == '[Diet Coke]') & (chipo["item_name"] == "Canned Soda")]

# %%
# removing duplicated products
filtered_chipo=chipo.drop_duplicates(['item_name','choice_description'])

# %%
# filtering products that costs more than $10
filtered_chipo = filtered_chipo.loc[ filtered_chipo["product_price"]>10.0 , ["item_name","choice_description","product_price"] ].reset_index(drop=True)

# %%
print(f"the number of products that cost more than $10.00 is {filtered_chipo.shape[0]}")

# %% [markdown]
# ### Step 5. What is the price of each item? 
# ###### print a data frame with only three columns item_name choice_description and product_price

# %%
filtered_chipo[["item_name","choice_description","product_price"]]

# %% [markdown]
# ### Step 6. Sort by the name of the item

# %%
chipo.item_name.sort_values()

# OR

chipo.sort_values(by = "item_name")

# %% [markdown]
# ### Step 7. What was the quantity of the most expensive item ordered?

# %%
chipo.loc[chipo["item_price"].idxmax()]["quantity"]

# %% [markdown]
# ### Step 8. How many times was a Veggie Salad Bowl ordered?

# %%
chipo[chipo["item_name"]=="Veggie Salad Bowl"]["quantity"].sum()

# %% [markdown]
# ### Step 9. How many times did someone order more than one Canned Soda?

# %%
chipo[ ( chipo["item_name"]=="Canned Soda" ) & ( chipo["quantity"]>1 )].shape[0]
