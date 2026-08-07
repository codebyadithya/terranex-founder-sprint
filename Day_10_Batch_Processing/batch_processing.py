import os
import json


def validate_invoice(invoice):
    return invoice["electricity_usage"] > 0


def calculate_emissions(invoice, emission_factor):
    return invoice["electricity_usage"] * emission_factor


def process_invoice(invoice):
    emission_factor = 0.82

    if not validate_invoice(invoice):
        return None

    invoice["carbon_emissions"] = calculate_emissions(invoice, emission_factor)
    return invoice


files = os.listdir("invoices")

processed_invoices = []

processed_count = 0
failed_count = 0

total_usage = 0
total_emissions = 0

for filename in files:

    filepath = os.path.join("invoices", filename)

    with open(filepath, "r") as file:
        invoice = json.load(file)

    processed_invoice = process_invoice(invoice)

    if processed_invoice is None:
        failed_count += 1
        print(f"❌ {invoice['invoice_number']} failed validation.")
        continue

    processed_count += 1

    total_usage += processed_invoice["electricity_usage"]
    total_emissions += processed_invoice["carbon_emissions"]

    processed_invoices.append(processed_invoice)

    print(f"✅ {processed_invoice['invoice_number']} processed.")

with open("processed_invoices.json", "w") as file:
    json.dump(processed_invoices, file, indent=4)

print("\n========== Batch Summary ==========")
print("Processed:", processed_count)
print("Failed:", failed_count)
print("Total Usage:", total_usage, "kWh")
print("Total Emissions:", total_emissions, "kg CO2e")

print("\nProcessed invoices saved to processed_invoices.json")