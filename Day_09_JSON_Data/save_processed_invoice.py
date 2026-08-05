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


# Read JSON
with open("invoice.json", "r") as file:
    invoice_data = json.load(file)

processed_invoice = process_invoice(invoice_data)

# Save processed JSON
with open("processed_invoice.json", "w") as file:
    json.dump(processed_invoice, file, indent=4)

print("Processed invoice saved successfully!")