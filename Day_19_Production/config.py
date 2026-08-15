import os

from dotenv import load_dotenv


load_dotenv()


DATABASE_NAME = os.getenv(
    "DATABASE_NAME",
    "terranex.db"
)

ELECTRICITY_EMISSION_FACTOR = float(
    os.getenv(
        "ELECTRICITY_EMISSION_FACTOR",
        "0.82"
    )
)

DEFAULT_REPORTING_PERIOD = os.getenv(
    "REPORTING_PERIOD",
    "2026-Q3"
)

DEFAULT_FACILITY_ID = os.getenv(
    "FACILITY_ID",
    "FAC-001"
)