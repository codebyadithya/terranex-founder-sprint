from csv_adapter import load_csv_invoices


EMISSION_FACTOR = 0.82


def validate_invoice(invoice):
    errors = []

    if not invoice.get("invoice_number"):
        errors.append("Invoice Number is missing")

    if invoice.get("electricity_usage", 0) <= 0:
        errors.append("Electricity Usage must be greater than zero")

    if invoice.get("total_amount", 0) <= 0:
        errors.append("Total Amount must be greater than zero")

    return errors


def calculate_emissions(electricity_usage, emission_factor):
    return electricity_usage * emission_factor


invoices = load_csv_invoices("invoices.csv")

processed = 0
failed = 0
total_emissions = 0


for invoice in invoices:

    errors = validate_invoice(invoice)

    if errors:
        print(f"❌ {invoice['invoice_number']} failed validation")

        for error in errors:
            print(f"- {error}")

        failed += 1
        continue

    emissions = calculate_emissions(
        invoice["electricity_usage"],
        EMISSION_FACTOR
    )

    invoice["carbon_emissions"] = emissions

    print(
        f"✅ {invoice['invoice_number']} processed: "
        f"{emissions} kg CO2e"
    )

    processed += 1
    total_emissions += emissions


print("\n========== CSV Batch Summary ==========")
print(f"Processed: {processed}")
print(f"Failed: {failed}")
print(f"Total Carbon Emissions: {total_emissions} kg CO2e")