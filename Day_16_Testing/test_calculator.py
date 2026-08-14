from calculator import calculate_emissions


def test_electricity_emissions():

    result = calculate_emissions(1000, 0.82)

    assert result == 820


test_electricity_emissions()

print("Test passed!")

def test_zero_usage():

    result = calculate_emissions(0, 0.82)

    assert result == 0

    test_electricity_emissions()
test_zero_usage()

print("All tests passed!")