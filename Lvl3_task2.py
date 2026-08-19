# Cognifyz Data Science Internship
# Level 3 - Task 2 : Customer Preference Analysis
# Submitted by: Subhadra Biswal

import pandas as pd
import matplotlib.pyplot as plt

# Reading the dataset
restaurant_data = pd.read_csv("dataset.csv")

# Filling missing cuisine values
restaurant_data["Cuisines"] = restaurant_data["Cuisines"].fillna("Unknown")

print("="*60)
print("LEVEL 3 - TASK 2 : CUSTOMER PREFERENCE ANALYSIS")
print("="*60)


# Task 1
# Average rating for each cuisine
average_rating = restaurant_data.groupby("Cuisines")["Aggregate rating"].mean().sort_values(ascending=False)

print("\nTop 10 Cuisines Based on Average Rating:\n")
print(average_rating.head(10))

plt.figure(figsize=(12,6))
average_rating.head(10).plot(kind="bar")
plt.title("Top 10 Cuisines by Average Rating")
plt.xlabel("Cuisine")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

print("\nObservation:")
print("Some cuisines receive higher average ratings than others.")
print("Customer satisfaction appears to vary depending on the cuisine offered.")


# Task 2
# Most popular cuisines based on number of votes
popular_cuisines = restaurant_data.groupby("Cuisines")["Votes"].sum().sort_values(ascending=False)

print("\nTop 10 Most Popular Cuisines (Based on Votes):\n")
print(popular_cuisines.head(10))

plt.figure(figsize=(12,6))
popular_cuisines.head(10).plot(kind="bar")
plt.title("Top 10 Most Popular Cuisines")
plt.xlabel("Cuisine")
plt.ylabel("Total Votes")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

print("\nObservation:")
print("The cuisines with the highest number of votes are the most popular among customers.")
print("Higher votes generally indicate greater customer engagement.")


# Task 3
# Cuisines having rating greater than or equal to 4.0
high_rated = restaurant_data.groupby("Cuisines")["Aggregate rating"].mean()

high_rated = high_rated[high_rated >= 4.0].sort_values(ascending=False)

print("\nCuisines with Average Rating >= 4.0:\n")
print(high_rated)

plt.figure(figsize=(12,6))
high_rated.head(10).plot(kind="bar")
plt.title("Highly Rated Cuisines")
plt.xlabel("Cuisine")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

print("\nObservation:")
print("These cuisines consistently receive ratings of 4.0 or above.")
print("They are likely to be the most preferred choices among customers.")

print("\n======================================")
print("Level 3 - Task 2 Completed Successfully")
print("Submitted by: Subhadra Biswal")