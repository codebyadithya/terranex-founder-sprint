from config import ELECTRICITY_EMISSION_FACTOR


def calculate_electricity_emissions(electricity_usage):
    return electricity_usage * ELECTRICITY_EMISSION_FACTOR