# Q45: Accept the length and breadth of a rectangle and display its area.

try:
    # Read rectangle dimensions
    length = float(input("Enter length of rectangle: "))
    breadth = float(input("Enter breadth of rectangle: "))

    if length <= 0 or breadth <= 0:
        print("Length and breadth must be positive numbers.")
    else:
        area = length * breadth
        print(f"Area of the rectangle: {area:.2f}")
except ValueError:
    print("Invalid input! Please enter numeric values.")

# Sample Input:
# 9
# 4
# Sample Output:
# Enter length of rectangle: Enter breadth of rectangle: Area of the rectangle: 36.00
