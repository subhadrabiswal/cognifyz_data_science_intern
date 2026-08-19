# Cognifyz Data Science Internship
# Level 1 - Task 1 : Data Exploration and Preprocessing
# Submitted by: Subhadra Biswal

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("dataset.csv")

print(df.head())

print("Dataset shape:",df.shape)
print("Number of Rows:",df.shape[0])
print("Number of Columns:",df.shape[1])

print("/nDataset Information:")
df.info()

print("/nMissing Values:")
print(df.isnull().sum())

df["Cuisines"]=df["Cuisines"].fillna("Unknown")
print("/nMissing Values After Handling:")
print(df.isnull().sum())
print("/nData Types:")
print(df.dtypes)

#Aggregate rating analysis
print("\nAggregate Rating Statistics:")
print(df["Aggregate rating"].describe())
print("\nAggregate Rating Counts:")
print(df["Aggregate rating"].value_counts())