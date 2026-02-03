
import os
import pandas as pd
import numpy as np
from sqlalchemy import create_engine
import logging
import time
import urllib.parse
from ingestion_db import ingest_db  #  ingestion function

# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/get_vendor_summary.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

# Funtions

def create_vendor_summary(con):
    """Merge tables and create overall vendor summary"""
    start_time = time.time()
    query = '''
    WITH freight_summary AS (
        SELECT VendorNumber, SUM(Freight) AS FreightCost
        FROM vendor_invoice
        GROUP BY VendorNumber
    ),
    PurchaseSummary AS (
        SELECT 
            p.VendorNumber,
            p.VendorName,
            p.Brand,
            p.Description,
            p.PurchasePrice,
            pp.Price AS ActualPrice,
            pp.Volume,
            SUM(p.Quantity) AS totalpurchasequantity,
            SUM(p.Dollars) AS totalpurchasedollars
        FROM purchases AS p 
        JOIN purchase_prices AS pp ON p.Brand = pp.Brand
        WHERE p.PurchasePrice > 0
        GROUP BY p.VendorNumber, p.VendorName, p.Brand, p.Description, p.PurchasePrice, pp.Price, pp.Volume
    ),
    SalesSummary AS (
        SELECT VendorNo, Brand,
               SUM(SalesQuantity) AS TotalSalesQuantity,
               SUM(SalesDollars) AS TotalSalesDollars,
               SUM(SalesPrice)  AS TotalSalesPrice, 
               SUM(ExciseTax)   AS TotalExciseTax
        FROM sales
        GROUP BY VendorNo, Brand
    )
    SELECT 
        ps.VendorNumber,
        ps.VendorName,
        ps.Brand,
        ps.Description,
        ps.PurchasePrice,
        ps.ActualPrice,
        ps.Volume,
        ps.totalpurchasequantity,
        ps.totalpurchasedollars,
        ss.TotalSalesQuantity,
        ss.TotalSalesPrice,
        ss.TotalSalesDollars,
        ss.TotalExciseTax,
        fs.FreightCost
    FROM PurchaseSummary AS ps 
    LEFT JOIN SalesSummary AS ss ON ps.VendorNumber = ss.VendorNo AND ps.Brand = ss.Brand
    LEFT JOIN freight_summary AS fs ON ps.VendorNumber = fs.VendorNumber 
    ORDER BY ps.totalpurchasedollars DESC;
    '''
    df = pd.read_sql(query, con=con)
    logging.info(f"Vendor summary created in {time.time() - start_time:.2f} seconds")
    return df

def clean_data(df):
    """Clean the DataFrame: handle NaN, inf, strip strings, create analysis columns"""
    start_time = time.time()
    
    # Replace infinite values with None
    df.replace([float('inf'), -float('inf')], None, inplace=True)
    
    # Fill NaN for numeric and string columns
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    df[numeric_cols] = df[numeric_cols].fillna(0)
    
    string_cols = df.select_dtypes(include=['object']).columns
    df[string_cols] = df[string_cols].fillna('')
    
    # Convert Volume to float
    df['Volume'] = df['Volume'].astype('float64')
    
    # Strip spaces from string columns
    df['VendorName'] = df['VendorName'].str.strip()
    df['Description'] = df['Description'].str.strip()
    
    # Create new analysis columns
    df['Gross_Profit'] = df['TotalSalesDollars'] - df['totalpurchasedollars']
    df['Profit_Margin'] = (df['Gross_Profit'] / df['TotalSalesDollars'])*100
    df['Stock_Turnover'] = df['TotalSalesQuantity'] / df['totalpurchasequantity']
    df['Sales_Purchase_Ratio'] = df['TotalSalesDollars'] / df['totalpurchasedollars']
    
    logging.info(f"Data cleaned in {time.time() - start_time:.2f} seconds")
    return df

# ----------------- MAIN SCRIPT -----------------

if __name__ == '__main__':
    start_total = time.time()
    
    # MySQL connection
    password = "arvin@rana1234"
    encoded_password = urllib.parse.quote_plus(password)
    engine = create_engine(f"mysql+pymysql://root:{encoded_password}@127.0.0.1/vendor_performance")
    
    logging.info('Creating Vendor Summary Table...')
    summary_df = create_vendor_summary(con=engine)
    logging.info(summary_df.head().to_string())
    
    logging.info('Cleaning data...')
    clean_df = clean_data(summary_df)
    logging.info(clean_df.head().to_string())
    
    logging.info('Ingesting data into MySQL...')
    start_ingest = time.time()
    ingest_db(clean_df, 'vendor_sales_summary', engine)  # pass engine as positional argument
    logging.info(f"Data ingested in {time.time() - start_ingest:.2f} seconds")
    
    logging.info(f"Total execution time: {time.time() - start_total:.2f} seconds")
    logging.info('Completed ')