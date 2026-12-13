import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error
import math

# Load real traffic dataset
df = pd.read_csv(
    "dataset/Metro_Interstate_Traffic_Volume.csv.gz"
)

print("Dataset loaded:", df.shape)

# Data preprocessing
df["date_time"] = pd.to_datetime(df["date_time"])
df = df.sort_values("date_time")
df = df.drop_duplicates(subset="date_time")

# Feature engineering
df["hour"] = df["date_time"].dt.hour
df["day"] = df["date_time"].dt.dayofweek
df["month"] = df["date_time"].dt.month
df["weekend"] = (df["day"] >= 5).astype(int)

features = [
    "hour", "day", "month", "weekend",
    "temp", "rain_1h", "snow_1h", "clouds_all"
]

df = df.dropna(subset=features + ["traffic_volume"])

X = df[features]
y = df["traffic_volume"]

# Chronological train-test split
split = int(len(df) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]
y_train = y.iloc[:split]
y_test = y.iloc[split:]

# Random Forest model
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=15,
    random_state=42,
    n_jobs=2
)

print("Training AI model...")
model.fit(X_train, y_train)

# Model evaluation
predictions = model.predict(X_test)

r2 = r2_score(y_test, predictions)
mae = mean_absolute_error(y_test, predictions)
rmse = math.sqrt(mean_squared_error(y_test, predictions))

print("Training completed!")
print("R2 Score:", round(r2, 4))
print("Mean Absolute Error:", round(mae, 2))
print("Root Mean Squared Error:", round(rmse, 2))

# Save trained model
Path("models").mkdir(exist_ok=True)

joblib.dump(model, "models/traffic_model.pkl")

joblib.dump({
    "r2": r2,
    "mae": mae,
    "rmse": rmse,
    "features": features
}, "models/metrics.pkl")

print("TrafficVision AI model saved successfully!")