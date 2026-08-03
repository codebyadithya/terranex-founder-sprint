emission_factor = 0.82

invoices = [
    {
        "invoice_number": "INV-201",
        "company": "GreenTech Pvt Ltd",
        "electricity_usage": 1000
    },
    {
        "invoice_number": "INV-202",
        "company": "Eco Manufacturing",
        "electricity_usage": 1500
    },
    {
        "invoice_number": "INV-203",
        "company": "Future Industries",
        "electricity_usage": 900
    }
]

total_emissions = 0

for invoice in invoices:

    emissions = invoice["electricity_usage"] * emission_factor

    total_emissions += emissions

    print(f"{invoice['invoice_number']} : {emissions} kg CO2e")

print("\n----------------------------")
print("Total Emissions:", total_emissions, "kg CO2e")