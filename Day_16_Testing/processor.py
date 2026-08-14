from calculator import calculate_emissions
from validator import validate_invoice


EMISSION_FACTOR = 0.82


def process_invoice(invoice):

    errors = validate_invoice(invoice)

    if errors:
        return {
            "success": False,
            "errors": errors
        }

    emissions = calculate_emissions(
        invoice["electricity_usage"],
        EMISSION_FACTOR
    )

    invoice["carbon_emissions"] = emissions

    return {
        "success": True,
        "invoice": invoice
    }