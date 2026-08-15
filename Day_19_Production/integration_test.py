from processor import process_invoice


invoice = {
    "invoice_number": "INV-701",
    "company": "Terra Manufacturing",
    "electricity_usage": 1250,
    "total_amount": 25000
}


result = process_invoice(invoice)


if result["success"]:

    processed_invoice = result["invoice"]

    print("========== Processed Invoice ==========")
    print(
        "Invoice:",
        processed_invoice["invoice_number"]
    )
    print(
        "Electricity:",
        processed_invoice["electricity_usage"],
        "kWh"
    )
    print(
        "Emission Factor:",
        processed_invoice["emission_factor"]
    )
    print(
        "Carbon Emissions:",
        processed_invoice["carbon_emissions"],
        "kg CO2e"
    )
    print(
        "Reporting Period:",
        processed_invoice["reporting_period"]
    )
    print(
        "Facility:",
        processed_invoice["facility_id"]
    )

else:

    print("Invoice failed:")
    
    for error in result["errors"]:
        print("-", error)