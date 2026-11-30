# Q16: Convert temperature from Celsius to Fahrenheit.

try:
    # Read temperature in Celsius
    celsius = float(input("Enter temperature in Celsius: "))

    # Apply conversion formula: F = (C * 9/5) + 32
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius:.2f} C = {fahrenheit:.2f} F")
except ValueError:
    print("Invalid input! Please enter a numeric temperature.")

# Sample Input:
# 37
# Sample Output:
# Enter temperature in Celsius: 37.00 C = 98.60 F
