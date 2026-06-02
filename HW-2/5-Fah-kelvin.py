# Converts Fahrenheit to Kelvin

fahrenheit = float(input("Enter a temperature in Fahrenheit: "))

kelvin = (fahrenheit - 32) * (5 / 9) + 273.15

print("Temperature in Kelvin:", kelvin)