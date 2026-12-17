import pandas as pd
# ==========================================
# 1. LOAD DATA
# ==========================================
# Load raw dataset
df = pd.read_csv("data/raw/NammaMetro_Ridership_Dataset.csv")

# ==========================================
# 2. CONVERT DATE
# ==========================================

df["Record Date"] = pd.to_datetime(
    df["Record Date"],
    format="%d-%m-%Y"
)

print("\n========== DATE RANGE ==========")
print("Start Date:", df["Record Date"].min())
print("End Date:", df["Record Date"].max())

# ==========================================
# 3. CHECK MISSING DATES
# ==========================================

date_range = pd.date_range(
    start=df["Record Date"].min(),
    end=df["Record Date"].max(),
    freq="D"
)

missing_dates = date_range.difference(
    df["Record Date"]
)

print("\n========== MISSING DATES ==========")
print("Number of missing dates:", len(missing_dates))
print(missing_dates)

# ==========================================
# 4. CHECK DUPLICATE DATES
# ==========================================

print("\n========== DUPLICATE DATES ==========")

duplicate_dates = df["Record Date"].duplicated().sum()

print("Duplicate dates:", duplicate_dates)


# ==========================================
# 5. VALIDATE TOTAL QR
# ==========================================

df["QR_Calculated"] = (
    df["QR NammaMetro"]
    + df["QR WhatsApp"]
    + df["QR Paytm"]
)

df["QR_Difference"] = (
    df["Total QR"]
    - df["QR_Calculated"]
)

print("\n========== QR VALIDATION ==========")
print(
    "Rows where Total QR does not match:",
    (df["QR_Difference"] != 0).sum()
)

print(
    df["QR_Difference"].describe()
)

# ==========================================
# 6. SMART CARD VALIDATION
# ==========================================

df["Smart_Card_Difference"] = (
    df["Total Smart Cards"]
    - df["Stored Value Card"]
)

print("\n========== SMART CARD ANALYSIS ==========")

print(
    df["Smart_Card_Difference"].describe()
)

# ==========================================
# 7. CHECK NEGATIVE VALUES
# ==========================================

numeric_columns = df.select_dtypes(
    include="number"
).columns

print("\n========== NEGATIVE VALUES ==========")

for column in numeric_columns:

    negative_count = (
        df[column] < 0
    ).sum()

    print(
        f"{column}: {negative_count}"
    )
# ==========================================
# 8. CHECK ZERO VALUES
# ==========================================
# Select all numerical columns
numeric_columns = df.select_dtypes(include="number").columns

print("\n========== ZERO VALUES ==========")

for column in numeric_columns:
    zero_count = (df[column] == 0).sum()
    print(f"{column}: {zero_count}")

# ==========================================
# 9. CREATE CLEAN DATASET
# ==========================================

# Remove temporary validation columns if they exist
df = df.drop(
    columns=[
        "QR_Calculated",
        "QR_Difference",
        "Smart_Card_Difference"
    ],
    errors="ignore"
)

# Save cleaned dataset
df.to_csv(
    "data/processed/metro_cleaned.csv",
    index=False
)

print("\n========== CLEAN DATASET SAVED ==========")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print("File: data/processed/metro_cleaned.csv")