# Cognifyz Data Science Internship
# Level 2 - Task 2 : Price Range Analysis
# Submitted by: Subhadra Biswal

import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("dataset.csv")

print("="*60)
print("LEVEL 2 - TASK 2 : PRICE RANGE ANALYSIS")
print("="*60)

# 1. Most Common Price Range
price_range_count = df["Price range"].value_counts()

print("\nMost Common Price Range:")
print(price_range_count)

most_common = price_range_count.idxmax()
print("\nMost Common Price Range is:", most_common)

# Bar Chart
plt.figure(figsize=(6,4))
price_range_count.sort_index().plot(kind="bar")
plt.title("Restaurant Count by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 2. Average Rating for Each Price Range
avg_rating = df.groupby("Price range")["Aggregate rating"].mean()

print("\nAverage Aggregate Rating for Each Price Range:")
print(avg_rating)

plt.figure(figsize=(6,4))
avg_rating.plot(kind="bar")
plt.title("Average Rating by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Average Rating")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 3. Rating Color with Highest Average Rating
rating_color = df.groupby("Rating color")["Aggregate rating"].mean().sort_values(ascending=False)

print("\nAverage Rating by Rating Color:")
print(rating_color)

highest_color = rating_color.idxmax()

print("\nRating Color with Highest Average Rating:", highest_color)

plt.figure(figsize=(8,4))
rating_color.plot(kind="bar")
plt.title("Average Rating by Rating Color")
plt.xlabel("Rating Color")
plt.ylabel("Average Rating")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("\nLevel 2 - Task 2 Completed Successfully!")