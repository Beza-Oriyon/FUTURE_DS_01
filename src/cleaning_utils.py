# src/cleaning_utils.py
"""
Cleaning and feature engineering functions for the data
"""

import pandas as pd

def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()  
    
    # 1. Handle missing values
    df['Postal Code'] = df['Postal Code'].fillna(0).astype(int)
    
    # 2. Create powerful business columns
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['Month_Name'] = df['Order Date'].dt.month_name()
    df['Quarter'] = df['Order Date'].dt.quarter
    df['Weekday'] = df['Order Date'].dt.day_name()
    
    # 3. Key Business KPIs
    df['Profit_Margin_%'] = (df['Profit'] / df['Sales'] * 100).round(2)
    df['Discount_Amount'] = df['Sales'] * df['Discount']
    df['Net_Sales'] = df['Sales'] - df['Discount_Amount']
    
    # 4. Category & Region grouping for easy analysis
    df['Category_SubCategory'] = df['Category'] + " - " + df['Sub-Category']
    
    print(f"✅ Data cleaned! New shape: {df.shape}")
    print("New columns added:", [col for col in df.columns if col not in 
                                 ['Row ID', 'Order ID', 'Customer ID', 'Product ID']])
    
    return df