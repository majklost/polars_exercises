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
# # Getting Financial Data - Pandas Datareader

# %% [markdown]
# ### Introduction:
#
# This time you will get data from a website.
#
#
# ### Step 1. Import the necessary libraries

# %%
import numpy as np
import pandas as pd

# package to extract data from various Internet sources into a DataFrame
# make sure you have it installed
import pandas_datareader.data as web

# package for dates
import datetime as dt

# %% [markdown]
# ### Step 2. Create your time range (start and end variables). The start date should be 01/01/2015 and the end should today (whatever your today is).

# %%
start = dt.datetime(2015, 1, 1)
end = dt.datetime.today()

start

# %% [markdown]
# ### Step 3. Get an API key for one of the APIs that are supported by Pandas Datareader, preferably for AlphaVantage.
#
# If you do not have an API key for any of the supported APIs, it is easiest to get one for [AlphaVantage](https://www.alphavantage.co/support/#api-key). (Note that the API key is shown directly after the signup. You do *not* receive it via e-mail.)
#
# (For a full list of the APIs that are supported by Pandas Datareader, [see here](https://pydata.github.io/pandas-datareader/readers/index.html). As the APIs are provided by third parties, this list may change.)

# %% [markdown]
# ### Step 4. Use Pandas Datarader to read the daily time series for the Apple stock (ticker symbol AAPL) between 01/01/2015 and today, assign it to df_apple and print it.

# %%
df_apple = web.DataReader(name="AAPL",
                          data_source="av-daily",
                          start=start,
                          end=end,
                          api_key="your_alpha_vantage_api_key_goes_here")

df_apple

# %% [markdown]
# ### Step 5. Add a new column "stock" to the dataframe and add the ticker symbol

# %%
df_apple["stock"] = "AAPL"
df_apple

# %% [markdown]
# ### Step 6. Repeat the two previous steps for a few other stocks, always creating a new dataframe: Tesla, IBM and Microsoft. (Ticker symbols TSLA, IBM and MSFT.)

# %%
# Tesla
df_tesla = web.DataReader(name="TSLA",
                          data_source="av-daily",
                          start=start,
                          end=end,
                          api_key="your_alpha_vantage_api_key_goes_here")

df_tesla["stock"] = "TSLA"

# IBM
df_ibm = web.DataReader(name="IBM",
                        data_source="av-daily",
                        start=start,
                        end=end,
                        api_key="your_alpha_vantage_api_key_goes_here")

df_ibm["stock"] = "IBM"

# Microsoft
df_microsoft = web.DataReader(name="MSFT",
                              data_source="av-daily",
                              start=start,
                              end=end,
                              api_key="your_alpha_vantage_api_key_goes_here")

df_microsoft["stock"] = "MSFT"

# %% [markdown]
# ### Step 7. Combine the four separate dataFrames into one combined dataFrame df that holds the information for all four stocks

# %%
frames = [df_apple, df_tesla, df_ibm, df_microsoft]

df = pd.concat(frames)
df

# %% [markdown]
# ### Step 8. Shift the stock column into the index (making it a multi-level index consisting of the ticker symbol and the date).

# %%
df.set_index(keys="stock", append=True, inplace=True)
df

# %% [markdown]
# ### Step 7. Create a dataFrame called vol, with the volume values.

# %%
vol = df['volume']
vol = pd.DataFrame(vol)
vol

# %% [markdown]
# ### Step 8. Aggregate the data of volume to weekly.
# Hint: Be careful to not sum data from the same week of 2015 and other years.

# %%
date = vol.index.get_level_values(0)
date = pd.DatetimeIndex(date) # ensure that it's a datetimeindex, instead of a regular index

vol['week'] = date.isocalendar().week.values
# .values is necessary to obtain only the week *values*
# otherwise pandas interprets it as a part of an index; this would be a problem as the same week appears multiple times
# (same week number in different years, same week for different stocks)

vol['year'] = date.year

pd.pivot_table(vol, values='volume', index=['year', 'week'],
               columns=['stock'], aggfunc=np.sum)

# %% [markdown]
# ### Step 9. Find all the volume traded in the year of 2015

# %%
vol_2015 = vol[vol['year'] == 2015]

pd.pivot_table(vol_2015, values='volume', index=['year'],
               columns=['stock'], aggfunc=np.sum)
