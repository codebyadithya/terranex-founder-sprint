import json
import logging
import os

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)


def load_invoice(filepath):
    try:
        with open(filepath, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        logging.error(f"File not found: {filepath}")
        return None

    except json.JSONDecodeError:
        logging.error(f"Invalid JSON: {filepath}")
        return None


def validate_invoice(invoice):
    errors = []

    if not invoice.get("invoice_number"):
        errors.append("Invoice Number is missing")

    if invoice.get("electricity_usage", 0) <= 0:
        errors.append("Electricity Usage must be greater than zero")

    if invoice.get("total_amount", 0) <= 0:
        errors.append("Total Amount must be greater than zero")

    return errors


def process_batch(folder):
    processed = 0
    failed = 0

    for filename in os.listdir(folder):

        if not filename.endswith(".json"):
            continue

        filepath = os.path.join(folder, filename)

        invoice = load_invoice(filepath)

        if invoice is None:
            failed += 1
            continue

        errors = validate_invoice(invoice)

        if errors:
            logging.error(
                f"{invoice.get('invoice_number', filename)} failed validation"
            )

            for error in errors:
                logging.error(error)

            failed += 1
            continue

        logging.info(
            f"{invoice['invoice_number']} passed validation"
        )

        processed += 1

    print("\n========== Batch Summary ==========")
    print(f"Processed: {processed}")
    print(f"Failed: {failed}")


process_batch("invoices")