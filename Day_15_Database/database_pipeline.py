import sqlite3


EMISSION_FACTOR = 0.82


def validate_invoice(invoice):
    errors = []

    if not invoice.get("invoice_number"):
        errors.append("Invoice Number is missing")

    if invoice.get("electricity_usage", 0) <= 0:
        errors.append("Electricity Usage must be greater than zero")

    return errors


def calculate_emissions(electricity_usage, emission_factor):
    return electricity_usage * emission_factor


invoices = [
    {
        "invoice_number": "INV-304",
        "company": "Solar Manufacturing",
        "electricity_usage": 1200,
        "total_amount": 25000
    },
    {
        "invoice_number": "INV-305",
        "company": "Green Industries",
        "electricity_usage": 800,
        "total_amount": 16000
    }
]


connection = sqlite3.connect("terranex.db")
cursor = connection.cursor()


for invoice in invoices:

    errors = validate_invoice(invoice)

    if errors:
        print(f"❌ {invoice['invoice_number']} failed validation")
        continue

    emissions = calculate_emissions(
        invoice["electricity_usage"],
        EMISSION_FACTOR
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
    """, (
        invoice["invoice_number"],
        invoice["company"],
        invoice["electricity_usage"],
        invoice["total_amount"],
        emissions
    ))

    print(f"✅ {invoice['invoice_number']} saved to database")


connection.commit()
connection.close()

print("Database pipeline completed!")