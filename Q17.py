# Q17: Convert distance from kilometres to metres and centimetres.

try:
    # Read distance in kilometres
    kilometres = float(input("Enter distance in kilometres: "))

    if kilometres < 0:
        print("Distance cannot be negative.")
    else:
        metres = kilometres * 1000
        centimetres = kilometres * 100000
        print(f"Metres: {metres:.2f} m")
        print(f"Centimetres: {centimetres:.2f} cm")
except ValueError:
    print("Invalid input! Please enter a numeric value.")

# Sample Input:
# 2.5
# Sample Output:
# Enter distance in kilometres: Metres: 2500.00 m
# Centimetres: 250000.00 cm
