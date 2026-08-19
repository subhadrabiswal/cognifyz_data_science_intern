# Cognifyz Data Science Internship
# Level 1 - Task 3 : Geospatial Analysis
# Submitted by: Subhadra Biswal

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("dataset.csv")

# Fill missing values
df["Cuisines"] = df["Cuisines"].fillna("Unknown")

print("="*60)
print("TASK 3 - GEOSPATIAL ANALYSIS")
print("="*60)

# 1. Scatter Plot of Restaurant Locations
plt.figure(figsize=(10,6))
plt.scatter(df["Longitude"], df["Latitude"], alpha=0.5)
plt.title("Restaurant Locations")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.show()

# 2. Top 10 Cities with Most Restaurants
top_cities = df["City"].value_counts().head(10)

print("\nTop 10 Cities:")
print(top_cities)

plt.figure(figsize=(10,6))
top_cities.plot(kind="bar")
plt.title("Top 10 Cities by Number of Restaurants")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Top 10 Countries
top_countries = df["Country Code"].value_counts()

print("\nCountry Distribution:")
print(top_countries)

plt.figure(figsize=(8,5))
top_countries.plot(kind="bar")
plt.title("Restaurant Distribution by Country Code")
plt.xlabel("Country Code")
plt.ylabel("Number of Restaurants")
plt.tight_layout()
plt.show()

# 4. Relationship Between Location and Rating
plt.figure(figsize=(10,6))
plt.scatter(df["Longitude"], df["Aggregate rating"], alpha=0.5)
plt.title("Longitude vs Aggregate Rating")
plt.xlabel("Longitude")
plt.ylabel("Aggregate Rating")
plt.show()

plt.figure(figsize=(10,6))
plt.scatter(df["Latitude"], df["Aggregate rating"], alpha=0.5)
plt.title("Latitude vs Aggregate Rating")
plt.xlabel("Latitude")
plt.ylabel("Aggregate Rating")
plt.show()

print("\nCorrelation Matrix:")
print(df[["Latitude","Longitude","Aggregate rating"]].corr())

print("\nTask 3 Completed Successfully!")