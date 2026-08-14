invoice = {
    "invoice_number": "INV-501",
    "company": "Terra Manufacturing",
    "electricity_usage": 1250,
    "total_amount": 25000
}

emission_factor = 0.82

carbon_emissions = (
    invoice["electricity_usage"] * emission_factor
)

audit_record = {
    "invoice_number": invoice["invoice_number"],
    "company": invoice["company"],
    "electricity_usage": invoice["electricity_usage"],
    "carbon_emissions": carbon_emissions,

    "source_document": "invoice_501.pdf",
    "activity_date": "2026-08-14",
    "reporting_period": "2026-Q3",
    "facility_id": "FAC-001",

    "emission_factor": emission_factor,
    "emission_factor_unit": "kg CO2e/kWh"
}

print(audit_record)