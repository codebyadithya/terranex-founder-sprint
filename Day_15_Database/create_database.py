import sqlite3

connection = sqlite3.connect("terranex.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS invoices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    invoice_number TEXT,
    company TEXT,
    electricity_usage REAL,
    total_amount REAL,
    carbon_emissions REAL
)
""")

connection.commit()
connection.close()

print("Database created successfully!")