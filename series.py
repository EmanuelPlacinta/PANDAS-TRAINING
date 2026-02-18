import pandas as pd

calories = {"DAY 1": 1750, "DAY 2": 2100, "DAY 3": 1700}

series = pd.Series(calories)

series.loc["DAY 3"] += 500

print(series.loc["DAY 3"])