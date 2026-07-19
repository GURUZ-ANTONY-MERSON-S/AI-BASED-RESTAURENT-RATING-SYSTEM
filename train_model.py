import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error, r2_score

# Load Dataset
df = pd.read_csv("Dataset.csv")

# Keep only required columns
df = df[
    [
        "Country Code",
        "City",
        "Cuisines",
        "Average Cost for two",
        "Has Table booking",
        "Has Online delivery",
        "Is delivering now",
        "Price range",
        "Votes",
        "Aggregate rating"
    ]
]

# Handle Missing Values
df["Cuisines"].fillna(df["Cuisines"].mode()[0], inplace=True)

# Dictionary to store encoders
encoders = {}

categorical_columns = [
    "City",
    "Cuisines",
    "Has Table booking",
    "Has Online delivery",
    "Is delivering now"
]

# Encode categorical columns
for col in categorical_columns:

    le = LabelEncoder()

    df[col] = le.fit_transform(df[col])

    encoders[col] = le

# Features
X = df.drop("Aggregate rating", axis=1)

# Target
y = df["Aggregate rating"]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train Model
model = DecisionTreeRegressor(random_state=42)

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

print("MSE :", mean_squared_error(y_test, y_pred))
print("R2 Score :", r2_score(y_test, y_pred))

# Save Model
with open("model.pkl", "wb") as file:
    pickle.dump(model, file)

# Save Encoders
with open("encoders.pkl", "wb") as file:
    pickle.dump(encoders, file)

print("Model Saved Successfully")
print("Encoders Saved Successfully")