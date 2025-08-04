# ---------------------------------------
# Internship Task-1: API Integration and Data Visualization
# Organization: CODTECH
# Task: Use OpenWeatherMap API to fetch weather data and visualize it
# Author: Your Name (replace with your name)
# ---------------------------------------

# 🧰 Importing required libraries
import requests      # To make API calls
import matplotlib.pyplot as plt   # For plotting charts
import seaborn as sns             # For prettier visualizations
import datetime                   # To format time
import pandas as pd               # To organize data in a table


API_KEY = "caf7119e1321e53a6b1ad0a732e6c918"  
CITY = "Chennai"
URL = f"http://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(URL)
data = response.json()

weather_data = []

for item in data["list"]:
    dt = datetime.datetime.fromtimestamp(item["dt"])  
    temp = item["main"]["temp"]
    humidity = item["main"]["humidity"]
    weather = item["weather"][0]["main"]

    weather_data.append({
        "DateTime": dt,
        "Temperature (°C)": temp,
        "Humidity (%)": humidity,
        "Weather": weather
    })

# Convert to DataFrame for easy analysis
df = pd.DataFrame(weather_data)

# Set the style for Seaborn
sns.set(style="whitegrid")

# 📊 Plot 1: Temperature vs Time
plt.figure(figsize=(12, 6))
plt.plot(df["DateTime"], df["Temperature (°C)"], color='tomato', marker='o')
plt.title(f"Temperature Forecast for {CITY}")
plt.xlabel("Date & Time")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.grid(True)
plt.show()

# 📊 Plot 2: Humidity vs Time
plt.figure(figsize=(12, 6))
sns.lineplot(x="DateTime", y="Humidity (%)", data=df, marker='o', color='dodgerblue')
plt.title(f"Humidity Forecast for {CITY}")
plt.xlabel("Date & Time")
plt.ylabel("Humidity (%)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.grid(True)
plt.show()

# 📊 Plot 3: Weather Type Count
plt.figure(figsize=(8, 5))
sns.countplot(x="Weather", data=df, palette="Set2")
plt.title(f"Weather Conditions Count in Forecast for {CITY}")
plt.xlabel("Weather Type")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

print("\n✅ Weather data fetched and visualizations generated successfully!")