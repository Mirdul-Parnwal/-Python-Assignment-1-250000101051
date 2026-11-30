# Q44: Accept two numbers from the user and display their sum.

try:
    # Read two numbers from the user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    total = num1 + num2
    print(f"Sum of {num1} and {num2} is: {total}")
except ValueError:
    print("Invalid input! Please enter numeric values.")

# Sample Input:
# 12.5
# 7.5
# Sample Output:
# Enter first number: Enter second number: Sum of 12.5 and 7.5 is: 20.0
