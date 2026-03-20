# src/data_utils.py
"""
Utility functions for data loading and basic cleaning.
Used in FUTURE_DS_01 - Business Sales Performance Analytics
"""

import pandas as pd

def load_sales_data(file_path: str) -> pd.DataFrame:
    
    try:
        df = pd.read_csv(
            file_path,
            encoding='latin1',          # Superstore uses latin1 encoding
            parse_dates=['Order Date', 'Ship Date'],  # Auto-convert dates
            dayfirst=False              # US date format (MM/DD/YYYY)
        )
        print(f"✅ Loaded {len(df)} rows and {df.shape[1]} columns from {file_path}")
        return df
    except FileNotFoundError:
        print(f"❌ File not found: {file_path}. Check if it's in the 'data/' folder.")
        return None
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        return None


def basic_data_info(df: pd.DataFrame):
   
    print("\n=== Dataset Overview ===")
    print(f"Shape: {df.shape} (rows, columns)")
    print("\nColumns and Data Types:")
    print(df.dtypes)
    
    print("\nMissing Values (count):")
    print(df.isnull().sum())
    
    print("\nBasic Statistics (numeric columns):")
    print(df.describe().T)
    
    print("\nSample 5 rows:")
    print(df.head())