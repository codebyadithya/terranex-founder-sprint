import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)


def load_invoice(filepath):

    try:
        with open(filepath, "r") as file:
            invoice = json.load(file)

        logging.info(f"Invoice loaded successfully: {filepath}")
        return invoice

    except FileNotFoundError:
        logging.error(f"File not found: {filepath}")
        return None

    except json.JSONDecodeError:
        logging.error(f"Invalid JSON: {filepath}")
        return None


invoice = load_invoice("corrupted.json")

print("Result:", invoice)