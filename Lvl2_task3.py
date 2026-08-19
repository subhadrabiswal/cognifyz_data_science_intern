# Cognifyz Data Science Internship
# Level 2 - Task 3 : Feature Engineering
# Submitted by: Subhadra Biswal

import pandas as pd

# Load Dataset
df = pd.read_csv("dataset.csv")

print("=" * 60)
print("LEVEL 2 - TASK 3 : FEATURE ENGINEERING")
print("=" * 60)

# 1. Length of Restaurant Name
df["Restaurant Name Length"] = df["Restaurant Name"].str.len()

print("\nRestaurant Name Length:")
print(df[["Restaurant Name", "Restaurant Name Length"]].head())


# 2. Length of Address
df["Address Length"] = df["Address"].str.len()

print("\nAddress Length:")
print(df[["Address", "Address Length"]].head())

# 3. Encode 'Has Table booking'
df["Has Table Booking Encoded"] = df["Has Table booking"].map({
    "Yes": 1,
    "No": 0
})

print("\nEncoded Table Booking:")
print(df[["Has Table booking", "Has Table Booking Encoded"]].head())

# 4. Encode 'Has Online delivery'
df["Has Online Delivery Encoded"] = df["Has Online delivery"].map({
    "Yes": 1,
    "No": 0
})

print("\nEncoded Online Delivery:")
print(df[["Has Online delivery", "Has Online Delivery Encoded"]].head())

# 5. Display New Columns

print("\nNew Feature Columns:")
print(df[[
    "Restaurant Name",
    "Restaurant Name Length",
    "Address",
    "Address Length",
    "Has Table booking",
    "Has Table Booking Encoded",
    "Has Online delivery",
    "Has Online Delivery Encoded"
]].head())

# 6. Save Updated Dataset
df.to_csv("feature_engineered_dataset.csv", index=False)

print("\nFeature engineered dataset saved successfully!")
print("\nLevel 2 - Task 3 Completed Successfully!")