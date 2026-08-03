invoice_data = {
    "invoice_number": "INV-204",
    "company": "GreenTech Pvt Ltd",
    "electricity_usage": 1250,
    "total_amount": 24500
}

emission_factor = 0.82

carbon_emissions = invoice_data["electricity_usage"] * emission_factor

print("Invoice:", invoice_data["invoice_number"])
print("Company:", invoice_data["company"])
print("Electricity Usage:", invoice_data["electricity_usage"], "kWh")
print("Carbon Emissions:", carbon_emissions, "kg CO2e")