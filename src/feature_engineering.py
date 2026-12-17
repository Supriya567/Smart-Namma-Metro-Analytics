
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/metro_cleaned.csv")

# Convert Record Date into datetime format
df["Record Date"] = pd.to_datetime(df["Record Date"])

# Extract year, month and day
df["Year"] = df["Record Date"].dt.year
df["Month"] = df["Record Date"].dt.month
df["Day"] = df["Record Date"].dt.day

# Extract day name
df["Day_Name"] = df["Record Date"].dt.day_name()

# Classify weekday and weekend
df["Day_Type"] = df["Record Date"].dt.dayofweek.apply(
    lambda x: "Weekend" if x >= 5 else "Weekday"
)

# Display updated dataset
print("\n--- FEATURE ENGINEERING COMPLETED ---")
print(df.head())

# Display new columns
print("\n--- NEW COLUMNS ---")
print(df[["Record Date", "Year", "Month", "Day",
          "Day_Name", "Day_Type"]].head())

# Save feature-engineered dataset
df.to_csv("data/processed/metro_featured.csv", index=False)

print("\nFeature-engineered dataset saved successfully!")
