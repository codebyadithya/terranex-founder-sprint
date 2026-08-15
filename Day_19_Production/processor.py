from calculator import calculate_electricity_emissions
from validator import validate_invoice
from config import (
    ELECTRICITY_EMISSION_FACTOR,
    DEFAULT_REPORTING_PERIOD,
    DEFAULT_FACILITY_ID
)


def process_invoice(invoice):

    errors = validate_invoice(invoice)

    if errors:
        return {
            "success": False,
            "errors": errors
        }

    emissions = calculate_electricity_emissions(
        invoice["electricity_usage"]
    )

    invoice["carbon_emissions"] = emissions
    invoice["emission_factor"] = ELECTRICITY_EMISSION_FACTOR
    invoice["reporting_period"] = DEFAULT_REPORTING_PERIOD
    invoice["facility_id"] = DEFAULT_FACILITY_ID

    return {
        "success": True,
        "invoice": invoice
    }