import re

text = """
Invoice Number: INV-204
Company: GreenTech Pvt Ltd
Electricity Usage: 1,250 kWh
Total Amount: Rs. 24,500
"""

# ---------- Extraction ----------
invoice = re.search(r"Invoice Number:\s*(INV-\d+)", text).group(1)
company = re.search(r"Company:\s*(.*)", text).group(1)
usage = re.search(r"Electricity Usage:\s*([\d,]+)", text).group(1)
amount = re.search(r"Total Amount:\s*Rs\.\s*([\d,]+)", text).group(1)

# ---------- Cleaning ----------
usage = int(usage.replace(",", ""))
amount = int(amount.replace(",", ""))

# ---------- Structured Data ----------
invoice_data = {
    "invoice_number": invoice,
    "company": company,
    "electricity_usage": usage,
    "total_amount": amount
}

# ---------- Validation ----------
errors = []

if invoice_data["invoice_number"] == "":
    errors.append("Invoice Number is missing")

if invoice_data["electricity_usage"] <= 0:
    errors.append("Electricity Usage must be greater than zero")

if invoice_data["total_amount"] <= 0:
    errors.append("Total Amount must be greater than zero")

# ---------- Output ----------
if len(errors) == 0:
    print("✅ Invoice processed successfully!\n")
    print(invoice_data)
else:
    print("Validation Errors:")
    for error in errors:
        print("-", error)