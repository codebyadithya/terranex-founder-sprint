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


# Load invoice from JSON
with open("invoice.json", "r") as file:
    invoice_data = json.load(file)

processed = process_invoice(invoice_data)

print(processed)