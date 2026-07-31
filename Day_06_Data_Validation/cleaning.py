amount = "Rs. 24,500"
usage = "1,250 kWh"

# Clean amount
clean_amount = amount.replace("Rs.", "")
clean_amount = clean_amount.replace(",", "")
clean_amount = clean_amount.strip()

# Clean usage
clean_usage = usage.replace("kWh", "")
clean_usage = clean_usage.replace(",", "")
clean_usage = clean_usage.strip()

print("Clean Amount:", clean_amount)
print("Clean Usage:", clean_usage)

# Convert to numbers
amount_number = int(clean_amount)
usage_number = int(clean_usage)

print("Amount Number:", amount_number)
print("Usage Number:", usage_number)