import csv


def load_csv_invoices(filepath):

    invoices = []

    with open(filepath, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            invoice = {
                "invoice_number": row["invoice_number"],
                "company": row["company"],
                "electricity_usage": int(row["electricity_usage"]),
                "total_amount": int(row["total_amount"])
            }

            invoices.append(invoice)

    return invoices