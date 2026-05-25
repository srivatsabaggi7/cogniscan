import duckdb
import os

# Ensure the data directory exists
os.makedirs('data', exist_ok=True)

# Connect to the database
conn = duckdb.connect('data/cogniscan.db')

# Create a sample table
conn.execute('''
    CREATE TABLE IF NOT EXISTS researchers (
        id INTEGER, 
        name VARCHAR, 
        specialization VARCHAR,
        last_updated TIMESTAMP
    )
''')

# Insert some sample data
conn.execute("INSERT INTO researchers VALUES (1, 'Alice', 'Quantum Computing', CURRENT_TIMESTAMP)")
conn.execute("INSERT INTO researchers VALUES (2, 'Bob', 'Biotechnology', CURRENT_TIMESTAMP)")
conn.execute("INSERT INTO researchers VALUES (3, 'Charlie', 'AI Ethics', CURRENT_TIMESTAMP)")

# Verify insertion
print("Database initialized successfully.")
print("Sample data:")
print(conn.execute("SELECT * FROM researchers").fetchall())

conn.close()
