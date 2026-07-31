invoice_data = {
    "invoice_number": "INV-204",
    "company": "GreenTech Pvt Ltd",
    "electricity_usage": 1250,
    "total_amount": 24500
}

# Validation

if invoice_data["invoice_number"] == "":
    print("❌ Invoice Number is missing")
else:
    print("✅ Invoice Number is valid")

if invoice_data["electricity_usage"] < 0:
    print("❌ Invalid Electricity Usage")
else:
    print("✅ Electricity Usage is valid")

if invoice_data["total_amount"] <= 0:
    print("❌ Invalid Amount")
else:
    print("✅ Amount is valid")