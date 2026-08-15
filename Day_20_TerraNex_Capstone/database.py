import sqlite3

from config import DATABASE_NAME


def create_database():

    connection = sqlite3.connect(DATABASE_NAME)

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

        reporting_period TEXT,

        facility_id TEXT
    )
    """)

    connection.commit()

    connection.close()


def save_invoice(invoice):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO invoices (

        invoice_number,
        company,
        electricity_usage,
        total_amount,
        carbon_emissions,
        emission_factor,
        reporting_period,
        facility_id

    )

    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        invoice["invoice_number"],
        invoice["company"],
        invoice["electricity_usage"],
        invoice["total_amount"],
        invoice["carbon_emissions"],
        invoice["emission_factor"],
        invoice["reporting_period"],
        invoice["facility_id"]
    ))

    connection.commit()

    connection.close()