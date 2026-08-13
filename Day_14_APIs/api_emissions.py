def calculate_emissions(activity_data, emission_factor):
    return activity_data * emission_factor


emission_data = {
    "region": "India",
    "electricity_factor": 0.82,
    "unit": "kg CO2e/kWh"
}

electricity_usage = 1250

emission_factor = emission_data["electricity_factor"]

emissions = calculate_emissions(
    electricity_usage,
    emission_factor
)

print(f"Electricity Usage: {electricity_usage} kWh")
print(f"Emission Factor: {emission_factor} kg CO2e/kWh")
print(f"Carbon Emissions: {emissions} kg CO2e")