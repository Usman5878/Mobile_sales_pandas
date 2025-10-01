import pandas as pd
import numpy as np
df=pd.read_csv('mobiles.csv')
print(df.head())
# print(df.info())

# Check all null value
# print(df.isnull().sum())
 
 # fill all  value in speces column
df['specs_score'].fillna(df['specs_score'].mean(),inplace=True)
# print(df)
# print(df.isnull().sum())
# print(df['extra_storage'])
df['extra_storage'].fillna('Android v14',inplace=True)
# print(df.isnull().sum())

df=df.drop('os',axis=1)
print(df.head())
print(df.isnull().sum())
# Remove duplicate value 
df.drop_duplicates(inplace=True)
# Save data to csv
df.to_csv("cleaned_mobile.csv",index=False)
