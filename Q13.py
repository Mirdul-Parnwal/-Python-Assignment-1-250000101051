# Q13: Calculate the area of a triangle using its base and height.

try:
    # Read base and height from the user
    base = float(input("Enter base of the triangle: "))
    height = float(input("Enter height of the triangle: "))

    if base <= 0 or height <= 0:
        print("Base and height must be positive numbers.")
    else:
        area = 0.5 * base * height
        print(f"Area of triangle: {area:.2f}")
except ValueError:
    print("Invalid input! Please enter numeric values.")

# Sample Input:
# 10
# 6
# Sample Output:
# Enter base of the triangle: Enter height of the triangle: Area of triangle: 30.00
