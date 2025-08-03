import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect('mydatabase.db')

print("=== Database Verification ===\n")

# Show table information
cursor = conn.cursor()

# Get table names
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

for table in tables:
    table_name = table[0]
    print(f"Table: {table_name}")
    
    # Get row count
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    row_count = cursor.fetchone()[0]
    print(f"  Rows: {row_count}")
    
    # Get column information
    cursor.execute(f"PRAGMA table_info({table_name});")
    columns = cursor.fetchall()
    print(f"  Columns: {len(columns)}")
    
    # Show first few columns
    print("  Sample columns:")
    for col in columns[:5]:
        print(f"    {col[1]} ({col[2]})")
    
    # Show sample data
    cursor.execute(f"SELECT * FROM {table_name} LIMIT 3")
    sample_data = cursor.fetchall()
    print("  Sample data (first 3 rows):")
    for i, row in enumerate(sample_data):
        print(f"    Row {i+1}: {row[:3]}...")  # Show first 3 columns
    
    print()

# Example queries
print("=== Example Queries ===\n")

# Query 1: Count records by product name in collection1
print("1. Product distribution in collection1:")
query1 = """
SELECT metadata_productName, COUNT(*) as count 
FROM collection1 
GROUP BY metadata_productName 
ORDER BY count DESC 
LIMIT 5
"""
df1 = pd.read_sql_query(query1, conn)
print(df1)
print()

# Query 2: Count records by field in collection2
print("2. Field distribution in collection2:")
query2 = """
SELECT field, COUNT(*) as count 
FROM collection2 
GROUP BY field 
ORDER BY count DESC 
LIMIT 5
"""
df2 = pd.read_sql_query(query2, conn)
print(df2)
print()

# Query 3: Sample data from both tables
print("3. Sample data from collection1:")
query3 = "SELECT * FROM collection1 LIMIT 2"
df3 = pd.read_sql_query(query3, conn)
print(df3)
print()

print("4. Sample data from collection2:")
query4 = "SELECT * FROM collection2 LIMIT 2"
df4 = pd.read_sql_query(query4, conn)
print(df4)

conn.close()
print("\nDatabase verification complete!") 