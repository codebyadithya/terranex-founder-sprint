import sqlite3


def create_database():

    connection = sqlite3.connect("terranex_audit.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS invoices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_number TEXT,
        company TEXT,
        electricity_usage REAL,
        total_amount REAL,
        carbon_emissions REAL,
        emission_factor REAL,
        source_document TEXT,
        reporting_period TEXT,
        facility_id TEXT,
        file_hash TEXT
    )
    """)

    connection.commit()
    connection.close()


def save_invoice(invoice):

    connection = sqlite3.connect("terranex_audit.db")
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO invoices (
        invoice_number,
        company,
        electricity_usage,
        total_amount,
        carbon_emissions,
        emission_factor,
        source_document,
        reporting_period,
        facility_id,
        file_hash
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        invoice["invoice_number"],
        invoice["company"],
        invoice["electricity_usage"],
        invoice["total_amount"],
        invoice["carbon_emissions"],
        invoice["emission_factor"],
        invoice["source_document"],
        invoice["reporting_period"],
        invoice["facility_id"],
        invoice["file_hash"]
    ))

    connection.commit()
    connection.close()