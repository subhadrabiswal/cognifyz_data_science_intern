# Cognifyz Data Science Internship
# Level 3 - Task 1 : Predictive Modeling
# Submitted by: Subhadra Biswal


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Reading the restaurant dataset
restaurant_data = pd.read_csv("dataset.csv")

# Removing rows where cuisine is missing
restaurant_data["Cuisines"] = restaurant_data["Cuisines"].fillna("Unknown")


# Converting text columns into numbers
# Machine learning models understand numbers only

restaurant_data["Has Table booking"] = restaurant_data["Has Table booking"].map({"Yes":1,"No":0})
restaurant_data["Has Online delivery"] = restaurant_data["Has Online delivery"].map({"Yes":1,"No":0})
restaurant_data["Is delivering now"] = restaurant_data["Is delivering now"].map({"Yes":1,"No":0})
restaurant_data["Switch to order menu"] = restaurant_data["Switch to order menu"].map({"Yes":1,"No":0})

features = restaurant_data[[
    "Average Cost for two",
    "Votes",
    "Price range",
    "Has Table booking",
    "Has Online delivery",
    "Is delivering now",
    "Country Code"
]]

target = restaurant_data["Aggregate rating"]


X_train, X_test, y_train, y_test = train_test_split(
    features,
    target,
    test_size=0.2,
    random_state=42
)


# Model 1 : Linear Regression
print("\n========== Linear Regression ==========")

linear_model = LinearRegression()
linear_model.fit(X_train, y_train)

linear_prediction = linear_model.predict(X_test)

print("MAE :", mean_absolute_error(y_test, linear_prediction))
print("MSE :", mean_squared_error(y_test, linear_prediction))
print("R2 Score :", r2_score(y_test, linear_prediction))

print("\nObservation:")
print("Linear Regression works as a simple baseline model.")
print("Its performance is acceptable but it may not capture complex relationships in the data.")


# Model 2 : Decision Tree
print("\n========== Decision Tree ==========")

tree_model = DecisionTreeRegressor(random_state=42)
tree_model.fit(X_train, y_train)

tree_prediction = tree_model.predict(X_test)

print("MAE :", mean_absolute_error(y_test, tree_prediction))
print("MSE :", mean_squared_error(y_test, tree_prediction))
print("R2 Score :", r2_score(y_test, tree_prediction))

print("\nObservation:")
print("Decision Tree captures non-linear patterns better than Linear Regression.")
print("It usually gives better prediction accuracy for this dataset.")


# Model 3 : Random Forest
print("\n========== Random Forest ==========")

forest_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

forest_model.fit(X_train, y_train)

forest_prediction = forest_model.predict(X_test)

print("MAE :", mean_absolute_error(y_test, forest_prediction))
print("MSE :", mean_squared_error(y_test, forest_prediction))
print("R2 Score :", r2_score(y_test, forest_prediction))

print("\nObservation:")
print("Random Forest generally performs the best among the three models.")
print("It provides more stable predictions because it combines multiple decision trees.")


# Final Comparison
print("\n===================================")
print("Model Comparison Completed")
print("===================================")

print("The three regression models were trained and evaluated successfully.")
print("Compare the R2 Score, MAE and MSE values.")
print("The model with the highest R2 Score and lowest MAE/MSE is the best performer.")

# End of Task
# Submitted by: Subhadra Biswal