from csv_adapter import load_csv_invoices


invoices = load_csv_invoices("invoices.csv")

for invoice in invoices:
    print(invoice)