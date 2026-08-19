# Cognifyz Data Science Internship
# Level 3 - Task 3 : Data Visualization
# Submitted by: Subhadra Biswal

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Reading the dataset
restaurant_data = pd.read_csv("dataset.csv")

# Filling missing cuisine values
restaurant_data["Cuisines"] = restaurant_data["Cuisines"].fillna("Unknown")

print("=" * 60)
print("LEVEL 3 - TASK 3 : DATA VISUALIZATION")
print("=" * 60)


# Task 1
# Distribution of Aggregate Ratings
plt.figure(figsize=(8,5))
sns.histplot(restaurant_data["Aggregate rating"], bins=10, kde=True)

plt.title("Distribution of Aggregate Ratings")
plt.xlabel("Aggregate Rating")
plt.ylabel("Number of Restaurants")

plt.show()

print("\nObservation:")
print("Most restaurants have ratings between 3.0 and 4.5.")
print("Very few restaurants have extremely low or extremely high ratings.")


# Task 2
# Top 10 Cities by Average Rating
city_rating = restaurant_data.groupby("City")["Aggregate rating"].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
city_rating.plot(kind="bar")

plt.title("Top 10 Cities by Average Rating")
plt.xlabel("City")
plt.ylabel("Average Rating")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

print("\nObservation:")
print("Some cities have noticeably higher average restaurant ratings.")
print("Restaurant quality appears to vary from city to city.")


# Task 3
# Top 10 Cuisines by Average Rating
cuisine_rating = restaurant_data.groupby("Cuisines")["Aggregate rating"].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,5))
cuisine_rating.plot(kind="bar")

plt.title("Top 10 Cuisines by Average Rating")
plt.xlabel("Cuisine")
plt.ylabel("Average Rating")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.show()

print("\nObservation:")
print("Some cuisines consistently receive better ratings than others.")
print("Customers seem to prefer these cuisines based on ratings.")


# Task 4
# Relationship between Votes and Aggregate Rating
plt.figure(figsize=(8,5))

sns.scatterplot(
    x="Votes",
    y="Aggregate rating",
    data=restaurant_data
)

plt.title("Votes vs Aggregate Rating")
plt.xlabel("Votes")
plt.ylabel("Aggregate Rating")

plt.show()

print("\nObservation:")
print("Restaurants with more votes often have higher ratings.")
print("However, the relationship is not perfectly linear.")


# Task 5
# Correlation Heatmap
numeric_columns = restaurant_data.select_dtypes(include=["int64","float64"])

plt.figure(figsize=(8,6))

sns.heatmap(
    numeric_columns.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Between Numerical Features")

plt.show()

print("\nObservation:")
print("Some numerical features show positive correlation.")
print("Aggregate Rating has only a moderate relationship with most numerical variables.")

print("\n==========================================")
print("Level 3 - Task 3 Completed Successfully")
print("Submitted by: Subhadra Biswal")