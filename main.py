import numpy as np
import pandas as pd

df = pd.read_csv('./netflix_titles.csv')

df['country'] = df['country'].fillna(df['country'].mode()[0])

df['cast'].replace(np.nan, 'No Data', inplace=True)
df['director'].replace(np.nan, 'No Data', inplace=True)

df.dropna(inplace=True)
df.drop_duplicates(inplace=True)


df["date_added"] = pd.to_datetime(df['date_added'], format='mixed')

df['month_added'] = df['date_added'].dt.month
df['month_name_added'] = df['date_added'].dt.month_name()
df['year_added'] = df['date_added'].dt.year



