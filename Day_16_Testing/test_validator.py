from validator import validate_invoice


def test_valid_invoice():

    invoice = {
        "invoice_number": "INV-401",
        "electricity_usage": 1000,
        "total_amount": 20000
    }

    errors = validate_invoice(invoice)

    assert errors == []


def test_negative_electricity():

    invoice = {
        "invoice_number": "INV-402",
        "electricity_usage": -500,
        "total_amount": 20000
    }

    errors = validate_invoice(invoice)

    assert "Electricity Usage must be greater than zero" in errors


def test_missing_invoice_number():

    invoice = {
        "electricity_usage": 1000,
        "total_amount": 20000
    }

    errors = validate_invoice(invoice)

    assert "Invoice Number is missing" in errors


test_valid_invoice()
test_negative_electricity()
test_missing_invoice_number()


print("All validation tests passed!")

def test_zero_electricity():

    invoice = {
        "invoice_number": "INV-405",
        "electricity_usage": 0,
        "total_amount": 20000
    }

    errors = validate_invoice(invoice)

    assert "Electricity Usage must be greater than zero" in errors


def test_zero_total_amount():

    invoice = {
        "invoice_number": "INV-406",
        "electricity_usage": 1000,
        "total_amount": 0
    }

    errors = validate_invoice(invoice)

    assert "Total Amount must be greater than zero" in errors


test_zero_electricity()
test_zero_total_amount()