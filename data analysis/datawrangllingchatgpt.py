import pandas as pd
import numpy as np
import requests
import matplotlib.pyplot as plt

# Download data
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/autos/imports-85.data"

try:
    response = requests.get(url)
    response.raise_for_status()  # Raise an error for bad responses (4xx, 5xx)
    print("Data downloaded successfully")

    with open('auto2.csv', 'wb') as file:
        file.write(response.content)
        print("Data written successfully")

except requests.exceptions.RequestException as e:
    print(f"Error downloading data: {e}")

# Define column headers
headers = ["symboling", "normalized-losses", "make", "fuel-type", "aspiration", "num-of-doors", "body-style",
           "drive-wheels", "engine-location", "wheel-base", "length", "width", "height", "curb-weight", "engine-type",
           "num-of-cylinders", "engine-size", "fuel-system", "bore", "stroke", "compression-ratio", "horsepower",
           "peak-rpm", "city-mpg", "highway-mpg", "price"]

# Load the dataset
df = pd.read_csv('auto2.csv', names=headers, na_values='?')  # Replace '?' with NaN directly while loading
print("Data loaded successfully\n", df.head())

# Handle missing values
df["normalized-losses"].fillna(df["normalized-losses"].astype(float).mean(), inplace=True)
df["bore"].fillna(df["bore"].astype(float).mean(), inplace=True)
df["stroke"].fillna(df["stroke"].astype(float).mean(), inplace=True)
df["horsepower"].fillna(df["horsepower"].astype(float).mean(), inplace=True)
df["peak-rpm"].fillna(df["peak-rpm"].astype(float).mean(), inplace=True)
df["price"].fillna(df["price"].astype(float).mean(), inplace=True)

# Convert data types
df[["bore", "stroke", "price", "horsepower", "peak-rpm"]] = df[["bore", "stroke", "price", "horsepower", "peak-rpm"]].astype(float)
df["normalized-losses"] = df["normalized-losses"].astype(int)

# Standardization: Convert city-mpg to L/100km
df["city-L/100km"] = 235 / df["city-mpg"]

# Normalize numerical features
df["length"] = df["length"] / df["length"].max()
df["width"] = df["width"] / df["width"].max()
df["height"] = df["height"] / df["height"].max()

# Binning Horsepower
df["horsepower"] = df["horsepower"].astype(int)  # Ensure integer values
bins = [0, 100, 150, df["horsepower"].max()]  # Define bin edges
labels = ["Low", "Medium", "High"]
df["horsepower-binned"] = pd.cut(df["horsepower"], bins=bins, labels=labels, include_lowest=True)

# Plot histogram of horsepower bins
plt.hist(df["horsepower"], bins=3, edgecolor="black")
plt.xlabel("Horsepower")
plt.ylabel("Count")
plt.title("Horsepower Bins")
plt.show()

print("Data preprocessing completed successfully.")
print(df.head())
