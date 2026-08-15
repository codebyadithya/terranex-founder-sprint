import sqlite3


connection = sqlite3.connect("terranex_audit.db")
cursor = connection.cursor()

cursor.execute("""
SELECT
    invoice_number,
    company,
    electricity_usage,
    carbon_emissions,
    emission_factor,
    source_document,
    reporting_period,
    facility_id,
    file_hash
FROM invoices
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()