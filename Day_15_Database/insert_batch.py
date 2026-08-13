import sqlite3

connection = sqlite3.connect("terranex.db")
cursor = connection.cursor()

invoices = [
    (
        "INV-302",
        "Eco Manufacturing",
        1500,
        30000,
        1230.0
    ),
    (
        "INV-303",
        "Future Industries",
        900,
        18000,
        738.0
    )
]

cursor.executemany("""
INSERT INTO invoices (
    invoice_number,
    company,
    electricity_usage,
    total_amount,
    carbon_emissions
)
VALUES (?, ?, ?, ?, ?)
""", invoices)

connection.commit()
connection.close()

print("Batch inserted successfully!")