# Q26: Accept a number as a string and convert it into an integer.

# input() always returns a string
num_str = input("Enter an integer number: ")
print("Before conversion -> Value:", num_str, "| Type:", type(num_str))

try:
    # Convert string to integer using int()
    num_int = int(num_str)
    print("After conversion  -> Value:", num_int, "| Type:", type(num_int))
except ValueError:
    print("Invalid input! The entered string cannot be converted to an integer.")

# Sample Input:
# 42
# Sample Output:
# Enter an integer number: Before conversion -> Value: 42 | Type: <class 'str'>
# After conversion  -> Value: 42 | Type: <class 'int'>
