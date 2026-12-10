def liters_100km_to_miles_gallon(liters):
    miles_per_100km = 100_000 / 1609.344
    gallons = liters / 3.785411784
    return miles_per_100km / gallons


def miles_gallon_to_liters_100km(miles):
    kilometers_per_gallon = miles * 1609.344 / 1000
    return 3.785411784 * 100 / kilometers_per_gallon


print(liters_100km_to_miles_gallon(3.9))
print(liters_100km_to_miles_gallon(7.5))
print(liters_100km_to_miles_gallon(10.0))
print(miles_gallon_to_liters_100km(60.3))
print(miles_gallon_to_liters_100km(31.4))
print(miles_gallon_to_liters_100km(23.5))