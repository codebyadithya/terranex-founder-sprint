def calculate_emissions(invoice, emission_factor):

    usage = invoice["electricity_usage"]

    emissions = usage * emission_factor

    return emissions


invoice_data = {
    "invoice_number": "INV-204",
    "company": "GreenTech Pvt Ltd",
    "electricity_usage": 1250
}

factor = 0.82

result = calculate_emissions(invoice_data, factor)

print("Invoice:", invoice_data["invoice_number"])
print("Company:", invoice_data["company"])
print("Carbon Emissions:", result, "kg CO2e")