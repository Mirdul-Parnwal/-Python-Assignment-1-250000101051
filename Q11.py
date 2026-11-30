# Q11: Calculate the area and perimeter of a rectangle.

try:
    # Read dimensions as floating-point numbers
    length = float(input("Enter length of rectangle: "))
    breadth = float(input("Enter breadth of rectangle: "))

    if length <= 0 or breadth <= 0:
        print("Length and breadth must be positive numbers.")
    else:
        area = length * breadth
        perimeter = 2 * (length + breadth)
        print(f"Area of rectangle: {area:.2f}")
        print(f"Perimeter of rectangle: {perimeter:.2f}")
except ValueError:
    print("Invalid input! Please enter numeric values.")

# Sample Input:
# 8
# 5
# Sample Output:
# Enter length of rectangle: Enter breadth of rectangle: Area of rectangle: 40.00
# Perimeter of rectangle: 26.00
