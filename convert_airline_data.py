#day-1
import pandas as pd
from pathlib import Path

# Locate project folders
base = Path(__file__).resolve().parent.parent
dataset_folder = base / "Dataset"

# Read Parquet file
file_path = dataset_folder / "airline_raw.parquet"

df = pd.read_parquet(file_path)

# Display dataset information
print("Dataset loaded successfully!")
print("Rows and columns:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst five records:")
print(df.head())

# Export CSV
df.to_csv(dataset_folder / "airline_raw.csv", index=False)

# Export Excel
df.to_excel(dataset_folder / "airline_raw.xlsx", index=False)

print("\nCSV and Excel files created successfully!")

#day-2
# Check Missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate records:")
print(df.duplicated().sum())

# Check data types and non-null values
print("\nDataset information:")
df.info()

# Statistical summary
print("\nDataset statistics:")
print(df.describe())

#day-3
# Investigate missing values

print("\nMissing value patterns:")
print(df.isnull().sum(axis=1).value_counts().sort_index())

print("\nRows with missing values:")
missing_rows = df[df.isnull().any(axis=1)]

print("Total rows with missing values:", len(missing_rows))

print("\nFirst 10 rows with missing values:")
print(missing_rows.head(10))

# Check records where delayed flight count is missing

print("\nMissing arr_del15 records:")
print(df[df["arr_del15"].isnull()][
    ["year", "month", "carrier", "airport", "arr_flights", "arr_del15"]
].head(10))

# Check negative values in numerical columns

numeric_df = df.select_dtypes(include="number")

print("\nNegative values:")
print((numeric_df < 0).sum())

# Check available years and months

print("\nYear range:")
print(df["year"].min(), "-", df["year"].max())

print("\nAvailable months:")
print(sorted(df["month"].unique()))

#day-4
# DAY 4: Investigate missing values

# Select only flight-statistics columns
numeric_columns = df.select_dtypes(
    include="number"
).columns.drop(["year", "month"])

# Find rows where all flight statistics are missing
all_numeric_missing = df[
    df[numeric_columns].isnull().all(axis=1)
]

print("\nRows with all flight statistics missing:")
print(len(all_numeric_missing))


# Find rows where only arr_del15 is missing
other_columns = numeric_columns.drop("arr_del15")

only_arr_del15_missing = df[
    df["arr_del15"].isnull() &
    df[other_columns].notnull().all(axis=1)
]

print("\nRows where only arr_del15 is missing:")
print(len(only_arr_del15_missing))

# DAY 5: Clean the dataset

# Remove rows where all flight statistics are missing
df_cleaned = df.dropna(
    subset=numeric_columns,
    how="all"
).copy()

# Check cleaned dataset
print("\nOriginal dataset shape:")
print(df.shape)

print("\nCleaned dataset shape:")
print(df_cleaned.shape)

# Check remaining missing values
print("\nRemaining missing values:")
print(df_cleaned.isnull().sum())

# Check duplicate records
print("\nDuplicate records:")
print(df_cleaned.duplicated().sum())

# Export cleaned dataset

df_cleaned.to_csv(
    dataset_folder / "airline_cleaned.csv",
    index=False
)

df_cleaned.to_excel(
    dataset_folder / "airline_cleaned.xlsx",
    index=False
)

print("\nCleaned CSV and Excel files created successfully!")

# DAY 6: Data validation

# Columns that should contain whole-number counts
count_columns = [
    "arr_flights",
    "arr_del15",
    "arr_cancelled",
    "arr_diverted"
]

print("\nChecking fractional flight counts:")

for col in count_columns:
    fractional_values = (
        df_cleaned[col].dropna() % 1 != 0
    ).sum()

    print(f"{col}: {fractional_values}")

# Check whether delayed flights exceed total arriving flights

invalid_delays = df_cleaned[
    df_cleaned["arr_del15"] > df_cleaned["arr_flights"]
]

print("\nDelayed flights exceeding total flights:")
print(len(invalid_delays))

# Sum all delay-cause counts

cause_columns = [
    "carrier_ct",
    "weather_ct",
    "nas_ct",
    "security_ct",
    "late_aircraft_ct"
]

df_cleaned["total_cause_count"] = (
    df_cleaned[cause_columns].sum(axis=1)
)

# Calculate difference
df_cleaned["cause_count_difference"] = (
    df_cleaned["arr_del15"] -
    df_cleaned["total_cause_count"]
)

print("\nDelay-cause count difference:")
print(
    df_cleaned["cause_count_difference"]
    .describe()
)

# Delay duration columns

delay_columns = [
    "carrier_delay",
    "weather_delay",
    "nas_delay",
    "security_delay",
    "late_aircraft_delay"
]

# Calculate combined delay minutes
df_cleaned["total_cause_delay"] = (
    df_cleaned[delay_columns].sum(axis=1)
)

# Calculate difference
df_cleaned["delay_difference"] = (
    df_cleaned["arr_delay"] -
    df_cleaned["total_cause_delay"]
)

print("\nDelay minutes difference:")
print(df_cleaned["delay_difference"].describe())

# Check valid year values
print("\nInvalid years:")
print(
    (~df_cleaned["year"].between(2013, 2023)).sum()
)

# Check valid month values
print("\nInvalid months:")
print(
    (~df_cleaned["month"].between(1, 12)).sum()
)

# DAY 7: Investigate unusual delay differences

# Find records where delay minutes do not match
unusual_delays = df_cleaned[
    df_cleaned["delay_difference"] != 0
]

print("\nNumber of records with delay differences:")
print(len(unusual_delays))

print("\nTop 10 records with the largest delay differences:")

print(
    unusual_delays[
        [
            "year",
            "month",
            "carrier",
            "airport",
            "arr_delay",
            "carrier_delay",
            "weather_delay",
            "nas_delay",
            "security_delay",
            "late_aircraft_delay",
            "delay_difference"
        ]
    ]
    .sort_values(
        by="delay_difference",
        ascending=False
    )
    .head(10)
)

df_cleaned = df_cleaned.drop(
    columns=[
        "total_cause_count",
        "cause_count_difference",
        "total_cause_delay",
        "delay_difference"
    ]
)

# FINAL STEP: Prepare dataset for Power BI

diagnostic_columns = [
    "total_cause_count",
    "cause_count_difference",
    "total_cause_delay",
    "delay_difference"
]

df_cleaned = df_cleaned.drop(
    columns=diagnostic_columns,
    errors="ignore"
)

# Export final cleaned dataset
final_file = dataset_folder / "airline_final.csv"

df_cleaned.to_csv(final_file, index=False)

print("\nFinal dataset created successfully!")
print("Final dataset shape:", df_cleaned.shape)
print("Final columns:", df_cleaned.columns.tolist())
print("Missing values:", df_cleaned.isnull().sum().sum())