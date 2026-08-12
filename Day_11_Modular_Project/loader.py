import json
import os


def load_invoices(folder):
    invoices = []

    files = os.listdir(folder)

    for filename in files:

        if not filename.endswith(".json"):
            continue

        filepath = os.path.join(folder, filename)

        with open(filepath, "r") as file:
            invoice = json.load(file)

        invoices.append(invoice)

    return invoices