def validate_invoice(invoice):

    errors = []

    if not invoice.get("invoice_number"):
        errors.append("Invoice Number is missing")

    if not invoice.get("company"):
        errors.append("Company is missing")

    if invoice.get("electricity_usage", 0) <= 0:
        errors.append(
            "Electricity Usage must be greater than zero"
        )

    if invoice.get("total_amount", 0) <= 0:
        errors.append(
            "Total Amount must be greater than zero"
        )

    return errors