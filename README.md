# Polars Exercises

A [polars](https://pola.rs) port of [guipsamora/pandas_exercises](https://github.com/guipsamora/pandas_exercises)
(chapters 01-11 are converted; the original pandas README follows below).

Questions that only make sense with a pandas index (`set_index`, `.loc`, `resample` on a
DatetimeIndex, ...) are rewritten into their polars counterparts, and `11_Indexing` is a new
exercise about selecting rows and columns without an index. A few datasets needed changes:
`Getting_Financial_Data` uses a local snapshot in `data/` (pandas_datareader no longer works),
`Investor_Flow_of_Funds_US` is pinned to the 2015 version of its dataset, and
`World_Food_Facts` needs a manual download from Kaggle.

## Setup

```bash
uv sync                      # creates .venv with polars, jupytext, the answer checker, ...
```

Select the `.venv` interpreter as the kernel in VS Code / Jupyter.

## Files in every exercise folder

| file | what it is |
|---|---|
| `exercises.ipynb` / `exercises.py` | the questions, a paired notebook: work in either one (`.py` cells run in VS Code too) |
| `solutions.ipynb` / `solutions.py` | polars solutions; the notebook shows the expected outputs |
| `solutions_pandas.py` | the original pandas solution, for comparison |

`exercises.py` and `exercises.ipynb` are paired with [jupytext](https://jupytext.readthedocs.io):
after editing one of them run `uv run jupytext --sync exercises.ipynb` to update the other.

## Checking your answers

Every checkable step has an answer variable and a check:

```python
q5 = chipo.height
check("q5", q5)        # ✅ q5: correct
```

The reference is the polars `solutions.py` next to the exercise (pandas is not used).
The check ignores differences that do not change the result (integer vs float width,
column names/order, row order, a 1x1 DataFrame instead of a scalar, ...) and prints a note when it did.
Steps where the order matters already come with `check("q5", q5, ordered=True)`, which also
requires the column order to match. Use `reveal=True` to see the reference answer.

## Maintainer tools

* `tools/convert_pandas.py <folder>`: original notebooks -> `solutions_pandas.py`
* `tools/build.py <folder>`: generates `exercises.py/.ipynb` from `solutions.py` (never overwrites
  existing exercises unless `--force-exercises`) and executes `solutions.ipynb`
  (`--exercises-only` leaves `solutions.ipynb` alone).
* `tools/selftest.py [folder ...]`: runs every `solutions.py`, checks each reference answer against
  itself and that `exercises.py` asks for exactly the same answers.
* `Template/solutions.py`: starting point for a new exercise.

---

# Pandas Exercises

Fed up with a ton of tutorials but no easy way to find exercises I decided to create a repo just with exercises to practice pandas.
Don't get me wrong, tutorials are great resources, but to learn is to do. So unless you practice you won't learn.

There will be three different types of files:  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1. Exercise instructions  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;2. Solutions without code  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;3. Solutions with code and comments

My suggestion is that you learn a topic in a tutorial, video or documentation and then do the first exercises.
Learn one more topic and do more exercises. If you are stuck, don't go directly to the solution with code files. Check the solutions only and try to get the correct answer.

Suggestions and collaborations are more than welcome.🙂 Please open an issue or make a PR indicating the exercise and your problem/solution.

# Lessons

|				                                  |				                                   |                   |
|:-----------------------------------------------:|:----------------------------------------------:|:-----------------:|
|[Getting and knowing](#getting-and-knowing)      | [Merge](#merge)                                |[Time Series](#time-series)|
|[Filtering and Sorting](#filtering-and-sorting)  | [Stats](#stats)                                |[Deleting](#deleting)       |
|[Grouping](#grouping)							  | [Visualization](#visualization)                |Indexing           |
|[Apply](#apply)							      | [Creating Series and DataFrames](#creating-series-and-dataframes) 		            |Exporting|

### [Getting and knowing](https://github.com/guipsamora/pandas_exercises/tree/master/01_Getting_%26_Knowing_Your_Data)  
- [ ] [Chipotle](https://github.com/guipsamora/pandas_exercises/tree/master/01_Getting_%26_Knowing_Your_Data/Chipotle)
- [ ] [Occupation](https://github.com/guipsamora/pandas_exercises/tree/master/01_Getting_%26_Knowing_Your_Data/Occupation)
- [ ] [World Food Facts](https://github.com/guipsamora/pandas_exercises/tree/master/01_Getting_%26_Knowing_Your_Data/World%20Food%20Facts)


### [Filtering and Sorting](https://github.com/guipsamora/pandas_exercises/tree/master/02_Filtering_%26_Sorting)
- [ ] [Chipotle](https://github.com/guipsamora/pandas_exercises/tree/master/02_Filtering_%26_Sorting/Chipotle)
- [ ] [Euro12](https://github.com/guipsamora/pandas_exercises/tree/master/02_Filtering_%26_Sorting/Euro12)  
- [ ] [Fictional Army](https://github.com/guipsamora/pandas_exercises/tree/master/02_Filtering_%26_Sorting/Fictional%20Army)

### [Grouping](https://github.com/guipsamora/pandas_exercises/tree/master/03_Grouping)
- [ ] [Alcohol Consumption](https://github.com/guipsamora/pandas_exercises/tree/master/03_Grouping/Alcohol_Consumption)  
- [ ] [Occupation](https://github.com/guipsamora/pandas_exercises/tree/master/03_Grouping/Occupation)  
- [ ] [Regiment](https://github.com/guipsamora/pandas_exercises/tree/master/03_Grouping/Regiment)

### [Apply](https://github.com/guipsamora/pandas_exercises/tree/master/04_Apply)
- [ ] [Students Alcohol Consumption](https://github.com/guipsamora/pandas_exercises/tree/master/04_Apply/Students_Alcohol_Consumption)  
- [ ] [US_Crime_Rates](https://github.com/guipsamora/pandas_exercises/tree/master/04_Apply/US_Crime_Rates)     

### [Merge](https://github.com/guipsamora/pandas_exercises/tree/master/05_Merge)
- [ ] [Auto_MPG](https://github.com/guipsamora/pandas_exercises/tree/master/05_Merge/Auto_MPG)  
- [ ] [Fictitious Names](https://github.com/guipsamora/pandas_exercises/tree/master/05_Merge/Fictitous%20Names)  
- [ ] [House Market](https://github.com/guipsamora/pandas_exercises/tree/master/05_Merge/Housing%20Market)  

### [Stats](https://github.com/guipsamora/pandas_exercises/tree/master/06_Stats)
- [ ] [US_Baby_Names](https://github.com/guipsamora/pandas_exercises/tree/master/06_Stats/US_Baby_Names)  
- [ ] [Wind_Stats](https://github.com/guipsamora/pandas_exercises/tree/master/06_Stats/Wind_Stats)

### [Visualization](https://github.com/guipsamora/pandas_exercises/tree/master/07_Visualization)
- [ ] [Chipotle](https://github.com/guipsamora/pandas_exercises/tree/master/07_Visualization/Chipotle)  
- [ ] [Titanic Disaster](https://github.com/guipsamora/pandas_exercises/tree/master/07_Visualization/Titanic_Desaster)  
- [ ] [Scores](https://github.com/guipsamora/pandas_exercises/tree/master/07_Visualization/Scores)  
- [ ] [Online Retail](https://github.com/guipsamora/pandas_exercises/tree/master/07_Visualization/Online_Retail)  
- [ ] [Tips](https://github.com/guipsamora/pandas_exercises/tree/master/07_Visualization/Tips)  

### [Creating Series and DataFrames](https://github.com/guipsamora/pandas_exercises/tree/master/08_Creating_Series_and_DataFrames)  
- [ ] [Pokemon](https://github.com/guipsamora/pandas_exercises/tree/master/08_Creating_Series_and_DataFrames/Pokemon)  

### [Time Series](https://github.com/guipsamora/pandas_exercises/tree/master/09_Time_Series)  
- [ ] [Apple_Stock](https://github.com/guipsamora/pandas_exercises/tree/master/09_Time_Series/Apple_Stock)  
- [ ] [Getting_Financial_Data](https://github.com/guipsamora/pandas_exercises/tree/master/09_Time_Series/Getting_Financial_Data)  
- [ ] [Investor_Flow_of_Funds_US](https://github.com/guipsamora/pandas_exercises/tree/master/09_Time_Series/Getting_Financial_Data)  

### [Deleting](https://github.com/guipsamora/pandas_exercises/tree/master/10_Deleting)  
- [ ] [Iris](https://github.com/guipsamora/pandas_exercises/tree/master/10_Deleting/Iris)  
- [ ] [Wine](https://github.com/guipsamora/pandas_exercises/tree/master/10_Deleting/Wine)  

# Video Solutions

Video tutorials of data scientists working through the above exercises:

[Data Talks - Pandas Learning By Doing](https://www.youtube.com/watch?v=pu3IpU937xs&list=PLgJhDSE2ZLxaY_DigHeiIDC1cD09rXgJv)
