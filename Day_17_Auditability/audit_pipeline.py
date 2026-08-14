import hashlib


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


invoice = {
    "invoice_number": "INV-501",
    "company": "Terra Manufacturing",
    "electricity_usage": 1250,
    "total_amount": 25000
}


source_document = "invoice_501.txt"

file_hash = calculate_file_hash(source_document)

carbon_emissions = (
    invoice["electricity_usage"] * EMISSION_FACTOR
)


audit_record = {
    "invoice_number": invoice["invoice_number"],
    "company": invoice["company"],

    "electricity_usage": invoice["electricity_usage"],
    "emission_factor": EMISSION_FACTOR,
    "carbon_emissions": carbon_emissions,

    "source_document": source_document,
    "file_hash": file_hash,

    "activity_date": "2026-08-14",
    "reporting_period": "2026-Q3",
    "facility_id": "FAC-001"
}


print("========== Audit Record ==========")

for key, value in audit_record.items():
    print(f"{key}: {value}")