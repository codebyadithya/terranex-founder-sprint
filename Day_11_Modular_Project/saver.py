import json


def save_invoices(invoices, filename):
    with open(filename, "w") as file:
        json.dump(invoices, file, indent=4)