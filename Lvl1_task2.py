# Cognifyz Data Science Internship
# Level 1 - Task 2 : Descriptive Analysis
# Submitted by: Subhadra Biswal

import pandas as pd
import numpy as np

# Load Dataset
df = pd.read_csv("dataset.csv")

# Handle missing values
df["Cuisines"] = df["Cuisines"].fillna("Unknown")

print("="*60)
print("TASK 2 - DESCRIPTIVE ANALYSIS")
print("="*60)


# 1. Statistical Measures
print("\nStatistical Summary of Numerical Columns:\n")
print(df.describe())

# Mean
print("\nMean of Numerical Columns:\n")
print(df.mean(numeric_only=True))

# Median
print("\nMedian of Numerical Columns:\n")
print(df.median(numeric_only=True))

# Standard Deviation
print("\nStandard Deviation:\n")
print(df.std(numeric_only=True))

# Minimum
print("\nMinimum Values:\n")
print(df.min(numeric_only=True))

# Maximum
print("\nMaximum Values:\n")
print(df.max(numeric_only=True))

# 2. Distribution of Country Code
print("\nCountry Code Distribution:\n")
print(df["Country Code"].value_counts())

# 3. Distribution of City
print("\nCity Distribution:\n")
print(df["City"].value_counts())

# 4. Distribution of Cuisines
print("\nCuisine Distribution:\n")
print(df["Cuisines"].value_counts())

# 5. Top 10 Cities
print("\nTop 10 Cities with Highest Number of Restaurants:\n")
print(df["City"].value_counts().head(10))

# 6. Top 10 Cuisines
print("\nTop 10 Most Popular Cuisines:\n")
print(df["Cuisines"].value_counts().head(10))

print("\nTask 2 Completed Successfully.")