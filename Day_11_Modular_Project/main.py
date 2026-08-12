from loader import load_invoices
from processor import process_invoice
from saver import save_invoices


def main():
    invoices = load_invoices("invoices")

    processed_invoices = []

    for invoice in invoices:

        processed_invoice, errors = process_invoice(invoice)

        if errors:
            print(f"❌ {invoice.get('invoice_number', 'Unknown')} failed:")
            for error in errors:
                print(f"   - {error}")
            continue

        processed_invoices.append(processed_invoice)

        print(
            f"✅ {processed_invoice['invoice_number']} processed."
        )

    save_invoices(
        processed_invoices,
        "processed_invoices.json"
    )

    print(
        f"\nProcessed {len(processed_invoices)} "
        f"of {len(invoices)} invoices."
    )


if __name__ == "__main__":
    main()