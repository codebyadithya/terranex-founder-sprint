def calculate_emissions(electricity_usage, emission_factor):

    emissions = electricity_usage * emission_factor

    return emissions


usage = 1250
factor = 0.82

result = calculate_emissions(usage, factor)

print("Electricity Usage:", usage, "kWh")
print("Emission Factor:", factor)
print("Carbon Emissions:", result, "kg CO2e")