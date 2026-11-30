# Q09: Swap two variables using a temporary variable.

try:
    # Accept two numbers from the user
    first_num = int(input("Enter first number: "))
    second_num = int(input("Enter second number: "))

    print(f"Before swapping: first = {first_num}, second = {second_num}")

    # Swap using a temporary variable
    temp = first_num
    first_num = second_num
    second_num = temp

    print(f"After swapping: first = {first_num}, second = {second_num}")
except ValueError:
    print("Invalid input! Please enter valid integers.")

# Sample Input:
# 15
# 30
# Sample Output:
# Enter first number: Enter second number: Before swapping: first = 15, second = 30
# After swapping: first = 30, second = 15
