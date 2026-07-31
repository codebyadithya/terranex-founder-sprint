import re

# Read the invoice text
with open("invoice.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Search for the invoice number
match = re.search(r"INV-\d+", text)

if match:
    print("Invoice Number Found:")
    print(match.group())
else:
    print("Invoice Number not found.")