import csv

with open("invoices.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)