# Q10: Swap two variables without using a temporary variable.

try:
    # Accept two numbers from the user
    first_num = int(input("Enter first number: "))
    second_num = int(input("Enter second number: "))

    print(f"Before swapping: first = {first_num}, second = {second_num}")

    # Swap directly using tuple unpacking
    first_num, second_num = second_num, first_num

    print(f"After swapping: first = {first_num}, second = {second_num}")
except ValueError:
    print("Invalid input! Please enter valid integers.")

# Sample Input:
# 10
# 25
# Sample Output:
# Enter first number: Enter second number: Before swapping: first = 10, second = 25
# After swapping: first = 25, second = 10
