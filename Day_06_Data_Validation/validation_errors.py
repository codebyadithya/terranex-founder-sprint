invoice_data = {
    "invoice_number": "",
    "company": "GreenTech Pvt Ltd",
    "electricity_usage": -1250,
    "total_amount": 0
}

errors = []

if invoice_data["invoice_number"] == "":
    errors.append("Invoice Number is missing")

if invoice_data["electricity_usage"] < 0:
    errors.append("Electricity Usage cannot be negative")

if invoice_data["total_amount"] <= 0:
    errors.append("Total Amount must be greater than zero")

if len(errors) == 0:
    print("✅ Invoice is valid")
else:
    print("Validation Errors:")

    for error in errors:
        print("-", error)