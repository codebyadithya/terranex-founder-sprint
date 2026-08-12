from calculator import calculate_emissions
from validator import validate_invoice
from config import ELECTRICITY_EMISSION_FACTOR


def process_invoice(invoice):
    errors = validate_invoice(invoice)

    if errors:
        return None, errors

    invoice["carbon_emissions"] = calculate_emissions(
        invoice["electricity_usage"],
        ELECTRICITY_EMISSION_FACTOR
    )

    return invoice, []