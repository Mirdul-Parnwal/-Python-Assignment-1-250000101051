# Q19: Calculate the square and cube of a given number.

try:
    # Read a number from the user
    number = float(input("Enter a number: "))

    square = number ** 2
    cube = number ** 3
    print(f"Square of {number}: {square}")
    print(f"Cube of {number}: {cube}")
except ValueError:
    print("Invalid input! Please enter a numeric value.")

# Sample Input:
# 4
# Sample Output:
# Enter a number: Square of 4.0: 16.0
# Cube of 4.0: 64.0
