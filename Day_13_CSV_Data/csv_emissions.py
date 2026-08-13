import csv

EMISSION_FACTOR = 0.82


def calculate_emissions(electricity_usage, emission_factor):
    return electricity_usage * emission_factor


with open("invoices.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:

        electricity_usage = int(row["electricity_usage"])

        emissions = calculate_emissions(
            electricity_usage,
            EMISSION_FACTOR
        )

        print(
            f"{row['invoice_number']} : "
            f"{emissions} kg CO2e"
        )