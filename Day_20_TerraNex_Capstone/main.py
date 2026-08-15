import json
import os

from database import create_database, save_invoice
from processor import process_invoice


def load_invoice(file_path):

    with open(file_path, "r") as file:

        return json.load(file)


def main():

    create_database()

    folder = "data"

    processed = 0
    failed = 0

    for filename in os.listdir(folder):

        if not filename.endswith(".json"):
            continue

        file_path = os.path.join(
            folder,
            filename
        )

        invoice = load_invoice(file_path)

        result = process_invoice(invoice)

        if not result["success"]:

            print(
                f"❌ {invoice['invoice_number']} failed:"
            )

            for error in result["errors"]:

                print(f"- {error}")

            failed += 1

            continue

        save_invoice(result["invoice"])

        print(
            f"✅ {invoice['invoice_number']} processed"
        )

        processed += 1

    print()
    print("========== TerraNex Final Summary ==========")
    print(f"Processed: {processed}")
    print(f"Failed: {failed}")


if __name__ == "__main__":
    main()