import json


def get_emission_factor():

    response = {
        "region": "India",
        "electricity_factor": 0.82,
        "unit": "kg CO2e/kWh"
    }

    return response


data = get_emission_factor()

print(data)
print("Emission Factor:", data["electricity_factor"])