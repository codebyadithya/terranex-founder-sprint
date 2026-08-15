from processor import process_invoice
from database import create_database, save_invoice


def main():

    create_database()

    invoices = [
        {
            "invoice_number": "INV-601",
            "company": "Green Manufacturing",
            "electricity_usage": 1000,
            "total_amount": 20000,
            "source_document": "invoice_601.txt",
            "reporting_period": "2026-Q3",
            "facility_id": "FAC-001"
        },
        {
            "invoice_number": "INV-602",
            "company": "Eco Industries",
            "electricity_usage": 1500,
            "total_amount": 30000,
            "source_document": "invoice_602.txt",
            "reporting_period": "2026-Q3",
            "facility_id": "FAC-002"
        },
        {
            "invoice_number": "INV-603",
            "company": "Future Industries",
            "electricity_usage": -500,
            "total_amount": 18000,
            "source_document": "invoice_603.txt",
            "reporting_period": "2026-Q3",
            "facility_id": "FAC-003"
        }
    ]

    processed = 0
    failed = 0

    for invoice in invoices:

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
            f"✅ {invoice['invoice_number']} saved with audit data"
        )

        processed += 1

    print()
    print("========== Final Summary ==========")
    print(f"Processed: {processed}")
    print(f"Failed: {failed}")


if __name__ == "__main__":
    main()