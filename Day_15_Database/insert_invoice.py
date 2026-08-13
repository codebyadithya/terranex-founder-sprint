import sqlite3

connection = sqlite3.connect("terranex.db")
cursor = connection.cursor()

invoice = (
    "INV-301",
    "GreenTech Pvt Ltd",
    1000,
    20000,
    820.0
)

cursor.execute("""
INSERT INTO invoices (
    invoice_number,
    company,
    electricity_usage,
    total_amount,
    carbon_emissions
)
VALUES (?, ?, ?, ?, ?)
""", invoice)

connection.commit()
connection.close()

print("Invoice inserted successfully!")