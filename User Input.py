# Temperature Converter Program
# Your Name: ________________
# Date: ________________

# Print a welcome message
print("=== Temperature Converter ===")
print("Convert Celsius to Fahrenheit")
print()

# TODO: Get temperature in Celsius from user
# Hint: Use input() with a prompt
c = input("Enter temperture inCelsius: ")

# TODO: Convert the input string to a number
# Hint: Should you use int() or float()?
celsius = float(celsius_str)

# TODO: Calculate Fahrenheit
# Formula: F = C × 9/5 + 32
fahrenheit = celsius * 9 / 5 + 32

# TODO: Display the result
# Show both the Celsius and Fahrenheit values
print(f"The temperature in Fahrenheit is: {fahrenheit}")

print()
print("Thank you for using the Temperature Converter!")