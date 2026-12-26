import pandas as pd

series = pd.Series([1,2,3,4,5])
print(series)
data = {'a':1,'b':2,'c':3}
series_dic = pd.Series(data)
print(series_dic)

data = [10,20,30]
index = ['a','b','c']

series_idx = pd.Series(data,index)
print(series_idx)

data = {
    'Name':['Akshay','Atul','Ankit'],
    'Age':[33,40,42],
    'Place':['Bangalore','Noida','Delhi']
}
df = pd.DataFrame(data)
print(df)
# convert to array

import numpy as np
print(np.array(df))

df = pd.read_csv('Pandas/data.csv')
print(df.head(5))
print('Accessing data from data frame')
print(df['Category'])
print('Row index')
print(df.loc[0]) # Row index
print('Column index')
print(df.iloc[0]) # Column index
print('Get first product in series')
print(df.iloc[0,3])

print(df.at[1,'Product'])

print('Data Manupulation')
print('======Describe a dataframe=========')
print(df.describe())