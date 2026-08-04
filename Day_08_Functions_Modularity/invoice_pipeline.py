def validate_invoice(invoice):
    if invoice["electricity_usage"] <= 0:
        return False
    return True


def calculate_emissions(invoice, emission_factor):
    usage = invoice["electricity_usage"]
    return usage * emission_factor


def process_invoice(invoice):

    emission_factor = 0.82

    if not validate_invoice(invoice):
        print("❌ Invalid invoice.")
        return

    emissions = calculate_emissions(invoice, emission_factor)

    print("Invoice:", invoice["invoice_number"])
    print("Company:", invoice["company"])
    print("Carbon Emissions:", emissions, "kg CO2e")


invoice_data = {
    "invoice_number": "INV-204",
    "company": "GreenTech Pvt Ltd",
    "electricity_usage": 1250
}

process_invoice(invoice_data)