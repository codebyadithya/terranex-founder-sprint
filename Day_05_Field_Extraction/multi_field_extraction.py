import re

# Read the invoice
with open("invoice.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Extract different fields
invoice = re.search(r"INV-\d+", text)
company = re.search(r"Company:\s*(.*)", text)
date = re.search(r"Invoice Date:\s*(.*)", text)
usage = re.search(r"Electricity Usage:\s*(\d+)", text)
amount = re.search(r"Total Amount:\s*Rs\.\s*([\d,]+)", text)

print("Invoice Number:", invoice.group())
print("Company:", company.group(1))
print("Invoice Date:", date.group(1))
print("Electricity Usage:", usage.group(1))
print("Total Amount:", amount.group(1))