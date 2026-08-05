import json

with open("invoice.json", "r") as file:
    invoice_data = json.load(file)

print(invoice_data)