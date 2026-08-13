import sqlite3

connection = sqlite3.connect("terranex.db")
cursor = connection.cursor()

cursor.execute("""
SELECT
    invoice_number,
    company,
    electricity_usage,
    carbon_emissions
FROM invoices
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()