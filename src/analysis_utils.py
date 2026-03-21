# src/analysis_utils.py
"""
Analysis functions for Business Sales Performance
Future Interns - Task 1
"""

import pandas as pd
import plotly.express as px

def analyze_revenue_trends(df: pd.DataFrame):
    """Monthly & Yearly revenue trends"""
    monthly = df.groupby(['Year', 'Month_Name'])['Sales'].sum().reset_index()
    monthly['Date'] = pd.to_datetime(monthly['Year'].astype(str) + '-' + monthly['Month_Name'], format='%Y-%B')
    
    fig = px.line(monthly, x='Date', y='Sales', title='Monthly Revenue Trend (2014-2017)',
                  markers=True, template='plotly_white')
    fig.update_layout(xaxis_title='Date', yaxis_title='Total Sales (USD)')
    return fig, monthly

def top_products(df: pd.DataFrame, n=10):
    """Top products by sales and profit"""
    top_sales = df.groupby('Product Name')['Sales'].sum().nlargest(n).reset_index()
    top_profit = df.groupby('Product Name')['Profit'].sum().nlargest(n).reset_index()
    return top_sales, top_profit

def regional_performance(df: pd.DataFrame):
    """Sales & Profit by Region"""
    region = df.groupby('Region')[['Sales', 'Profit']].sum().reset_index()
    region['Profit_Margin_%'] = (region['Profit'] / region['Sales'] * 100).round(2)
    return region

def category_analysis(df: pd.DataFrame):
    """Category & Sub-Category performance"""
    cat = df.groupby(['Category', 'Sub-Category'])[['Sales', 'Profit']].sum().reset_index()
    cat['Profit_Margin_%'] = (cat['Profit'] / cat['Sales'] * 100).round(2)
    return cat# src/analysis_utils.py
"""
Analysis functions for Business Sales Performance
Future Interns - Task 1
"""

import pandas as pd
import plotly.express as px

def analyze_revenue_trends(df: pd.DataFrame):
    """Monthly & Yearly revenue trends"""
    monthly = df.groupby(['Year', 'Month_Name'])['Sales'].sum().reset_index()
    monthly['Date'] = pd.to_datetime(monthly['Year'].astype(str) + '-' + monthly['Month_Name'], format='%Y-%B')
    
    fig = px.line(monthly, x='Date', y='Sales', title='Monthly Revenue Trend (2014-2017)',
                  markers=True, template='plotly_white')
    fig.update_layout(xaxis_title='Date', yaxis_title='Total Sales (USD)')
    return fig, monthly

def top_products(df: pd.DataFrame, n=10):
    """Top products by sales and profit"""
    top_sales = df.groupby('Product Name')['Sales'].sum().nlargest(n).reset_index()
    top_profit = df.groupby('Product Name')['Profit'].sum().nlargest(n).reset_index()
    return top_sales, top_profit

def regional_performance(df: pd.DataFrame):
    """Sales & Profit by Region"""
    region = df.groupby('Region')[['Sales', 'Profit']].sum().reset_index()
    region['Profit_Margin_%'] = (region['Profit'] / region['Sales'] * 100).round(2)
    return region

def category_analysis(df: pd.DataFrame):
    """Category & Sub-Category performance"""
    cat = df.groupby(['Category', 'Sub-Category'])[['Sales', 'Profit']].sum().reset_index()
    cat['Profit_Margin_%'] = (cat['Profit'] / cat['Sales'] * 100).round(2)
    return cat