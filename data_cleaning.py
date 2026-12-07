
import pandas as pd

# Load dataset
df = pd.read_csv("Dataset/marketing-campaigns-1000.csv")

print("INITIAL DATASET SHAPE:", df.shape)

# 1. Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print("\nSTANDARDIZED COLUMNS:")
print(df.columns.tolist())

# 2. Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# 3. Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# 4. Check data types
print("\nDATA TYPES:")
print(df.dtypes)

# 5. Check numerical summary
print("\nNUMERICAL SUMMARY:")
print(df.describe())

# 6. Check negative values in numeric columns
print("\nNEGATIVE VALUES:")
numeric_df = df.select_dtypes(include="number")

for column in numeric_df.columns:
    print(column, ":", (numeric_df[column] < 0).sum())

# 7. Display final inspection shape
print("\nINSPECTION COMPLETED")
print("Dataset shape:", df.shape)
