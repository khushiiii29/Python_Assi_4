# Name: Khushi  , Roll no : 2501060059 , Class :BCA-Secton b
print("welcome to WEATHER DATA ANALYSIS")
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

if not os.path.exists("weather_data.csv"):
    sample_data = {
        "date": pd.date_range(start="2023-01-01", periods=365, freq="D"),
        "temperature": np.random.uniform(15, 40, 365),
        "rainfall": np.random.uniform(0, 20, 365),
        "humidity": np.random.uniform(30, 95, 365)
    }
    pd.DataFrame(sample_data).to_csv("weather_data.csv", index=False)
    print("Sample weather_data.csv created!")


# TASK 1: DATA ACQUISITION & LOADING

df = pd.read_csv("weather_data.csv")

print("\n--- HEAD ---")
print(df.head())

print("\n--- INFO ---")
df.info()

print("\n--- DESCRIBE ---")
print(df.describe())

# TASK 2: DATA CLEANING

df["date"] = pd.to_datetime(df["date"])
df = df.dropna()
df = df[["date", "temperature", "rainfall", "humidity"]].copy()

df["month"] = df["date"].dt.month
df["year"] = df["date"].dt.year

# TASK 3: STATISTICS USING NUMPY

temps = df["temperature"].values

daily_mean = np.mean(temps)
daily_min = np.min(temps)
daily_max = np.max(temps)
daily_std = np.std(temps)

print("\n--- DAILY TEMPERATURE STATISTICS ---")
print("Mean:", daily_mean)
print("Min:", daily_min)
print("Max:", daily_max)
print("Std Dev:", daily_std)

monthly_stats = df.groupby("month")["temperature"].agg(["mean", "min", "max", "std"])
print("\n--- MONTHLY TEMPERATURE STATISTICS ---")
print(monthly_stats)

yearly_stats = df.groupby("year")["temperature"].agg(["mean", "min", "max", "std"])
print("\n--- YEARLY TEMPERATURE STATISTICS ---")
print(yearly_stats)

# TASK 4: VISUALIZATION WITH MATPLOTLIB


plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["temperature"])
plt.title("Daily Temperature Trend")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.savefig("daily_temperature.png")
plt.close()

monthly_rainfall = df.groupby("month")["rainfall"].sum()

plt.figure(figsize=(8, 5))
plt.bar(monthly_rainfall.index, monthly_rainfall.values)
plt.title("Monthly Rainfall Total")
plt.xlabel("Month")
plt.ylabel("Rainfall (mm)")
plt.tight_layout()
plt.savefig("monthly_rainfall.png")
plt.close()

plt.figure(figsize=(7, 5))
plt.scatter(df["temperature"], df["humidity"])
plt.title("Humidity vs Temperature")
plt.xlabel("Temperature (°C)")
plt.ylabel("Humidity (%)")
plt.tight_layout()
plt.savefig("humidity_vs_temperature.png")
plt.close()

plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["temperature"], label="Temperature")
plt.plot(df["date"], df["humidity"], label="Humidity")
plt.title("Temperature & Humidity Trend")
plt.xlabel("Date")
plt.ylabel("Value")
plt.legend()
plt.tight_layout()
plt.savefig("combined_plot.png")
plt.close()

# TASK 5: GROUPING & AGGREGATION

season_map = {
    12: "Winter", 1: "Winter", 2: "Winter",
    3: "Spring", 4: "Spring", 5: "Spring",
    6: "Summer", 7: "Summer", 8: "Summer",
    9: "Autumn", 10: "Autumn", 11: "Autumn"
}

df["season"] = df["month"].map(season_map)

seasonal_stats = df.groupby("season")["temperature"].agg(["mean", "min", "max"])
print("\n--- SEASONAL TEMPERATURE STATS ---")
print(seasonal_stats)


# TASK 6: EXPORT CLEANED DATA + REPORT

df.to_csv("cleaned_weather_data.csv", index=False)

with open("report.md", "w") as f:
    f.write("# Weather Data Analysis Report\n")
    f.write("## Summary\n")
    f.write(f"- Daily Mean Temperature: {daily_mean:.2f}°C\n")
    f.write(f"- Daily Min Temperature: {daily_min:.2f}°C\n")
    f.write(f"- Daily Max Temperature: {daily_max:.2f}°C\n")
    f.write(f"- Std Dev: {daily_std:.2f}\n\n")
    f.write("\n\n## Generated Plots:\n")
    f.write("- daily_temperature.png\n")
    f.write("- monthly_rainfall.png\n")
    f.write("- humidity_vs_temperature.png\n")
    f.write("- combined_plot.png\n")

print("\nAll tasks completed! Cleaned CSV, plots, and report.md saved successfully.")
