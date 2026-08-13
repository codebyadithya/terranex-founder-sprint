import sqlite3

connection = sqlite3.connect("terranex.db")
cursor = connection.cursor()

cursor.execute("""
SELECT invoice_number, company, carbon_emissions
FROM invoices
WHERE carbon_emissions > 800
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()