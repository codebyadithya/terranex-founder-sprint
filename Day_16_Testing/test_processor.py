from processor import process_invoice


def test_process_valid_invoice():

    invoice = {
        "invoice_number": "INV-403",
        "company": "Test Company",
        "electricity_usage": 1000,
        "total_amount": 20000
    }

    result = process_invoice(invoice)

    assert result["success"] is True
    assert result["invoice"]["carbon_emissions"] == 820


def test_process_invalid_invoice():

    invoice = {
        "invoice_number": "INV-404",
        "company": "Broken Company",
        "electricity_usage": -100,
        "total_amount": 20000
    }

    result = process_invoice(invoice)

    assert result["success"] is False
    assert len(result["errors"]) > 0


test_process_valid_invoice()
test_process_invalid_invoice()

print("All processor tests passed!")