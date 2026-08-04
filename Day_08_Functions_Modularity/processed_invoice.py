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


invoice_data = {
    "invoice_number": "INV-204",
    "company": "GreenTech Pvt Ltd",
    "electricity_usage": 1250
}

processed = process_invoice(invoice_data)

if processed:
    print(processed)
else:
    print("Invalid invoice.")