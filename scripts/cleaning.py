import pandas as pd
import numpy as np

# Define the file name
file_name = 'data/Amazon Sale Report.csv'

# --- 0. Data Loading and Initial Inspection (Missing Step from previous attempt) ---
try:
    # Load the dataset. Using 'cp1252' encoding as it is common for non-UTF8 CSVs.
    df = pd.read_csv(file_name, encoding='cp1252')
except UnicodeDecodeError:
    # Try 'latin1' if 'cp1252' fails
    df = pd.read_csv(file_name, encoding='latin1')
    
# --- 1. Handling Missing Values ---

# Identify columns with missing values and print a summary
print("\n--- 1.1 Missing Value Summary (Before Cleaning) ---")
print(df.isnull().sum().to_string())

original_rows = df.shape[0]

# 1.1: Drop columns that are entirely null (New and PendingS)
df.drop(columns=['New', 'PendingS'], inplace=True)

# Strategy 1: Drop Rows for Crucial Numerical/Location Columns
# 'Amount' is crucial. 'ship-state' and 'ship-city' are crucial for Objective 5.
df.dropna(subset=['Amount', 'ship-state', 'ship-city'], inplace=True)

# Strategy 2: Impute for Other Categorical Columns
# Impute 'fulfilled-by' with 'Unknown' as it has many missing values
if 'fulfilled-by' in df.columns:
    df['fulfilled-by'].fillna('Unknown', inplace=True)

# 'currency' has missing values, impute with the most common currency (mode)
if 'currency' in df.columns:
    df['currency'].fillna(df['currency'].mode()[0], inplace=True)

    
# Check the shape and missing values again after cleaning
print("\n--- 1.2 Dataset Shape (After Cleaning Crucial Columns) ---")
print(f"Original Number of Rows: {original_rows}")
print(f"New Number of Rows: {df.shape[0]}")
print("\n--- 1.3 Missing Value Summary (After Cleaning) ---")
print(df.isnull().sum().to_string())


# --- 2. Correcting Data Types ---

# 2.1 Convert 'Date' to datetime format (REVISED STRATEGY for tricky date formats)
try:
    # Use errors='coerce' to turn unparseable dates into NaT
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce') 
    # Drop rows where date conversion failed (resulting in NaT)
    df.dropna(subset=['Date'], inplace=True)
except KeyError:
    print("Warning: 'Date' column not found. Skipping date conversion.")
    
# 2.2 Convert 'Amount' and 'Qty' to numeric format
df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
df['Qty'] = df['Qty'].astype(int)

print("\n--- 2.3 Data Types After Conversion ---")
print(df[['Date', 'Amount', 'Qty']].dtypes.to_string())


# --- 3. Standardizing Text Data ---

# List of categorical columns to standardize (using actual column names)
categorical_cols = ['Category', 'Fulfilment', 'Sales Channel', 'Courier Status', 'ship-state', 'ship-city', 'fulfilled-by', 'currency']

for col in categorical_cols:
    if col in df.columns:
        # Convert to string, then lowercase, and remove leading/trailing whitespace
        df[col] = df[col].astype(str).str.lower().str.strip()

print("\n--- 3.1 Sample Standardized Data ---")
if 'Category' in df.columns:
    print("Standardized Categories:")
    print(df['Category'].unique()[:5])
else:
    print("Category column not found.")


# --- 4. Feature Engineering: Creating New Time Features ---

if 'Date' in df.columns and pd.api.types.is_datetime64_any_dtype(df['Date']):
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['MonthName'] = df['Date'].dt.strftime('%b') 
    df['DayOfWeek'] = df['Date'].dt.day_name()
    df['Day'] = df['Date'].dt.day
    
    print("\n--- 4.1 New Time Features Created ---")
    print(df[['Date', 'Year', 'MonthName', 'DayOfWeek', 'Day']].head().to_string())
else:
    print("\n--- 4.1 Feature Engineering Skipped ---")
    print("Could not find or convert 'Date' column to datetime.")

print("\n--- Data Cleaning and Preprocessing Complete ---")

# --- Final Step: Save the cleaned DataFrame for next steps ---
df.to_csv('Amazon_Sale_Report_Cleaned.csv', index=False)
print("\nCleaned data saved to 'Amazon_Sale_Report_Cleaned.csv'")