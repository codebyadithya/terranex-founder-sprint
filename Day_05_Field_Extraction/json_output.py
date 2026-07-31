import re
import json

# Read invoice text
with open("invoice.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Extract fields
invoice = re.search(r"INV-\d+", text)
company = re.search(r"Company:\s*(.*)", text)
date = re.search(r"Invoice Date:\s*(.*)", text)
usage = re.search(r"Electricity Usage:\s*(\d+)", text)
amount = re.search(r"Total Amount:\s*Rs\.\s*([\d,]+)", text)

# Build a Python dictionary
invoice_data = {
    "invoice_number": invoice.group(),
    "company": company.group(1),
    "invoice_date": date.group(1),
    "electricity_usage": int(usage.group(1)),
    "total_amount": int(amount.group(1).replace(",", ""))
}

# Convert to JSON and display
print(json.dumps(invoice_data, indent=4))