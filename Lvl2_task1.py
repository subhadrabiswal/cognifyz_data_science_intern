# Cognifyz Data Science Internship
# Level 2 - Task 1 : Table booking and online delivery
# Submitted by: Subhadra Biswal

import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("dataset.csv")

print("="*60)
print("LEVEL 2 - TASK 1")
print("="*60)

# 1. Percentage of Restaurants with Table Booking

table_booking = df["Has Table booking"].value_counts(normalize=True) * 100

print("\nPercentage of Restaurants Offering Table Booking:")
print(table_booking)

plt.figure(figsize=(6,4))
table_booking.plot(kind="bar")
plt.title("Percentage of Restaurants with Table Booking")
plt.xlabel("Table Booking")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 2. Percentage of Restaurants with Online Delivery
online_delivery = df["Has Online delivery"].value_counts(normalize=True) * 100

print("\nPercentage of Restaurants Offering Online Delivery:")
print(online_delivery)

plt.figure(figsize=(6,4))
online_delivery.plot(kind="bar")
plt.title("Percentage of Restaurants with Online Delivery")
plt.xlabel("Online Delivery")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 3. Average Rating with and without Table Booking
avg_rating = df.groupby("Has Table booking")["Aggregate rating"].mean()

print("\nAverage Rating by Table Booking:")
print(avg_rating)

plt.figure(figsize=(6,4))
avg_rating.plot(kind="bar")
plt.title("Average Rating by Table Booking")
plt.xlabel("Table Booking")
plt.ylabel("Average Rating")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 4. Online Delivery by Price Range
delivery_price = pd.crosstab(
    df["Price range"],
    df["Has Online delivery"],
    normalize="index"
) * 100

print("\nOnline Delivery Percentage by Price Range:")
print(delivery_price)

delivery_price.plot(kind="bar", figsize=(8,5))
plt.title("Online Delivery Availability by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Percentage")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

print("\nLevel 2 - Task 1 Completed Successfully!")