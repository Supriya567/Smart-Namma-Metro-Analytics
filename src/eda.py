
import pandas as pd

# Load feature-engineered dataset
df = pd.read_csv("data/processed/metro_featured.csv")

# Display statistical summary
print("\n--- STATISTICAL ANALYSIS ---")
print(df.describe())

# Calculate average daily values
print("\n--- AVERAGE DAILY VALUES ---")
print(df.select_dtypes(include="number").mean())

# Find maximum daily values
print("\n--- MAXIMUM DAILY VALUES ---")
print(df.select_dtypes(include="number").max())

# Find minimum daily values
print("\n--- MINIMUM DAILY VALUES ---")
print(df.select_dtypes(include="number").min())

print("\nSTATISTICAL ANALYSIS COMPLETED!")


import matplotlib.pyplot as plt

# Convert Record Date into datetime
df["Record Date"] = pd.to_datetime(df["Record Date"])

# Sort records by date
df = df.sort_values("Record Date")

# Create line chart
plt.figure(figsize=(12, 6))

plt.plot(
    df["Record Date"],
    df["Total Smart Cards"],
    marker="o"
)

# Add chart details
plt.title("Daily Smart Card Usage Trend")
plt.xlabel("Date")
plt.ylabel("Total Smart Cards")
plt.xticks(rotation=45)

plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/charts/smart_card_trend.png")
# Display graph
plt.show()

ticket_columns = [
    "Stored Value Card",
    "One Day Pass",
    "Three Day Pass",
    "Five Day Pass",
    "Total Tokens",
    "Total NCMC",
    "Group Ticket",
    "QR NammaMetro",
    "QR WhatsApp",
    "QR Paytm"
]

ticket_totals = df[ticket_columns].sum()

plt.figure(figsize=(12, 6))
ticket_totals.sort_values(ascending=False).plot(kind="bar")

plt.title("Total Usage by Ticket Type")
plt.xlabel("Ticket Type")
plt.ylabel("Total Usage")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/charts/ticket_type_comparison.png")
plt.show()

# Outlier Detection using IQR

columns_to_check = [
    "Total Smart Cards",
    "Total Tokens",
    "Total NCMC",
    "Total QR"
]

for column in columns_to_check:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\nOutliers in {column}:")
    print(outliers[["Record Date", column]])
    print("Number of outliers:", len(outliers))