# Q20: Calculate the quotient and remainder of two numbers.

try:
    # Read dividend and divisor as integers
    dividend = int(input("Enter dividend (integer): "))
    divisor = int(input("Enter divisor (integer): "))

    # Prevent division by zero
    if divisor == 0:
        print("Error: Division by zero is not allowed.")
    else:
        quotient = dividend // divisor
        remainder = dividend % divisor
        print("Quotient:", quotient)
        print("Remainder:", remainder)
except ValueError:
    print("Invalid input! Please enter valid integers.")

# Sample Input:
# 29
# 5
# Sample Output:
# Enter dividend (integer): Enter divisor (integer): Quotient: 5
# Remainder: 4
