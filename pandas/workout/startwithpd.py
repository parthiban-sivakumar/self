import pandas as pd


def create_series():
    data = [10, 20, 30, 40, 50]
    series = pd.Series(data)
    print(f"series: {series}")
    return series

create_series()