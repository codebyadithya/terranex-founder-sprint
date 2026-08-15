import sqlite3

from config import DATABASE_NAME


connection = sqlite3.connect(DATABASE_NAME)

cursor = connection.cursor()

cursor.execute("""
SELECT
    invoice_number,
    company,
    electricity_usage,
    carbon_emissions,
    emission_factor,
    reporting_period,
    facility_id
FROM invoices
ORDER BY invoice_number
""")

rows = cursor.fetchall()

print("========== TerraNex Database ==========")

for row in rows:
    print(row)

connection.close()