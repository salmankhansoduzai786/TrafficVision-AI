import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Data Loading
BASE = Path(__file__).resolve().parent

df = pd.read_csv(
    BASE / "dataset/Metro_Interstate_Traffic_Volume.csv.gz"
)

# Data Analysis
print("Dataset Shape:", df.shape)
print("\nFirst Five Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

# Date and Time Analysis
df["date_time"] = pd.to_datetime(df["date_time"])
df["hour"] = df["date_time"].dt.hour

# Traffic Volume Distribution
plt.figure(figsize=(10, 5))
plt.hist(df["traffic_volume"], bins=30)
plt.title("Traffic Volume Distribution")
plt.xlabel("Traffic Volume")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# Hourly Traffic Analysis
plt.figure(figsize=(10, 5))
df.groupby("hour")["traffic_volume"].mean().plot()
plt.title("Average Traffic Volume by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Average Traffic Volume")
plt.grid(True)
plt.tight_layout()
plt.show()

print("Data Analysis Completed Successfully!")