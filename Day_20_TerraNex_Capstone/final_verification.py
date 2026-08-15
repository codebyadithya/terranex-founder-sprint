import sqlite3

from config import DATABASE_NAME

connection = sqlite3.connect(DATABASE_NAME)
cursor = connection.cursor()

cursor.execute("""
SELECT
COUNT(*),
SUM(electricity_usage),
SUM(carbon_emissions)
FROM invoices
""")

count, total_usage, total_emissions = cursor.fetchone()

print("========== TerraNex Final Verification ==========")
print(f"Valid Invoices: {count}")
print(f"Total Electricity Usage: {total_usage} kWh")
print(f"Total Carbon Emissions: {total_emissions} kg CO2e")

expected_usage = 2500
expected_emissions = 2050.0

assert total_usage == expected_usage
assert total_emissions == expected_emissions

print("✅ All final verification tests passed!")
print("🎉 TerraNex Capstone Complete!")
connection.close()
