from calculator import calculate_emissions
from validator import validate_invoice
from config import (
    ELECTRICITY_EMISSION_FACTOR,
    REPORTING_PERIOD,
    FACILITY_ID
)


def process_invoice(invoice):

    errors = validate_invoice(invoice)

    if errors:

        return {
            "success": False,
            "errors": errors
        }

    invoice["carbon_emissions"] = calculate_emissions(
        invoice["electricity_usage"]
    )

    invoice["emission_factor"] = (
        ELECTRICITY_EMISSION_FACTOR
    )

    invoice["reporting_period"] = REPORTING_PERIOD

    invoice["facility_id"] = FACILITY_ID

    return {
        "success": True,
        "invoice": invoice
    }