import pandas as pd

df = pd.read_csv('Pandas/data.csv')
print(df.head(5))
## Null check for row
print(df.isnull().any())
# Fill missing value with 0
print(df.fillna(0))
df['sales_fillNa'] = df['Sales'].fillna(df['Sales'].mean())
print(df)
print(df.dtypes)
# Rename column
df =df.rename(columns={'Date':'Sales_Date'})
print(df)
# Change DataType
df['value_new'] = df['Value'].fillna(df['Value'].mean()).astype(int)
df['value_new'] = df['Value'].apply(lambda x:x*2)
print(df)
# Aggregation and grouping

df['grp_sum'] = df.groupby('Category')['value_new'].transform('sum')
print(df)
