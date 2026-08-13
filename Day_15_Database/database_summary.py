import sqlite3

connection = sqlite3.connect("terranex.db")
cursor = connection.cursor()

cursor.execute("""
SELECT
    COUNT(*),
    SUM(electricity_usage),
    SUM(carbon_emissions)
FROM invoices
""")

result = cursor.fetchone()

invoice_count = result[0]
total_usage = result[1]
total_emissions = result[2]

print("========== Database Summary ==========")
print(f"Invoices: {invoice_count}")
print(f"Total Electricity Usage: {total_usage} kWh")
print(f"Total Carbon Emissions: {total_emissions} kg CO2e")

connection.close()