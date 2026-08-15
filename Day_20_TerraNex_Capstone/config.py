import os

from dotenv import load_dotenv


load_dotenv()


DATABASE_NAME = os.getenv(
    "DATABASE_NAME",
    "terranex_final.db"
)

ELECTRICITY_EMISSION_FACTOR = float(
    os.getenv(
        "ELECTRICITY_EMISSION_FACTOR",
        "0.82"
    )
)

REPORTING_PERIOD = os.getenv(
    "REPORTING_PERIOD",
    "2026-Q3"
)

FACILITY_ID = os.getenv(
    "FACILITY_ID",
    "FAC-001"
)