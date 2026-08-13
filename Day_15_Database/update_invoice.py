import sqlite3

connection = sqlite3.connect("terranex.db")
cursor = connection.cursor()

cursor.execute("""
UPDATE invoices
SET total_amount = ?
WHERE invoice_number = ?
""", (21000, "INV-301"))

connection.commit()

connection.close()

print("Invoice updated successfully!")