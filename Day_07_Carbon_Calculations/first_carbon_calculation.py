electricity_usage = 1250  # kWh

emission_factor = 0.82  # kg CO2e per kWh (sample value)

carbon_emissions = electricity_usage * emission_factor

print("Electricity Usage:", electricity_usage, "kWh")
print("Emission Factor:", emission_factor, "kg CO2e/kWh")
print("Carbon Emissions:", carbon_emissions, "kg CO2e")