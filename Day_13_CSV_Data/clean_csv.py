import csv

with open("invoices.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:

        row["electricity_usage"] = int(row["electricity_usage"])
        row["total_amount"] = int(row["total_amount"])

        print(row)