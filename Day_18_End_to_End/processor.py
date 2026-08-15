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

import hashlib

from calculator import calculate_emissions
from validator import validate_invoice


EMISSION_FACTOR = 0.82


def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while True:

            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()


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
    invoice["emission_factor"] = EMISSION_FACTOR

    invoice["source_document"] = (
        invoice.get("source_document", "manual_entry")
    )

    invoice["reporting_period"] = (
        invoice.get("reporting_period", "2026-Q3")
    )

    invoice["facility_id"] = (
        invoice.get("facility_id", "FAC-001")
    )

    source_document = invoice["source_document"]

    if source_document != "manual_entry":
        invoice["file_hash"] = calculate_file_hash(
            source_document
        )
    else:
        invoice["file_hash"] = None

    return {
        "success": True,
        "invoice": invoice
    }