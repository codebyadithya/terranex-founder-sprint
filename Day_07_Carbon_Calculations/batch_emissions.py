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

for invoice in invoices:

    emissions = invoice["electricity_usage"] * emission_factor

    print("-----------------------------")
    print("Invoice:", invoice["invoice_number"])
    print("Company:", invoice["company"])
    print("Usage:", invoice["electricity_usage"], "kWh")
    print("Carbon Emissions:", emissions, "kg CO2e")