import sqlite3
import pandas as pd
import json

# Load exported JSON or CSV
contracts = pd.read_json('dev.contracts.json')
products = pd.read_json('dev.products.json')

# Function to convert nested objects to JSON strings
def convert_nested_to_json(df):
    df_copy = df.copy()
    for col in df_copy.columns:
        # Check if any value in the column is a dict or list
        if df_copy[col].apply(lambda x: isinstance(x, (dict, list))).any():
            # Convert dict/list values to JSON strings
            df_copy[col] = df_copy[col].apply(lambda x: json.dumps(x) if isinstance(x, (dict, list)) else x)
    return df_copy

# Convert nested objects to JSON strings
contracts_processed = convert_nested_to_json(contracts)
products_processed = convert_nested_to_json(products)

# Create SQLite DB
conn = sqlite3.connect('playground2.db')

# Write processed DataFrames into tables
contracts_processed.to_sql('contracts', conn, if_exists='replace', index=False)
products_processed.to_sql('products', conn, if_exists='replace', index=False)

conn.close()