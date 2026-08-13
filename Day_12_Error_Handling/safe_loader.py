import json


def load_invoice(filepath):

    try:
        with open(filepath, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print(f"File not found: {filepath}")
        return None

    except json.JSONDecodeError:
        print(f"Invalid JSON: {filepath}")
        return None


invoice = load_invoice("corrupted.json")

print("Result:", invoice)