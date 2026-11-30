# Q46: Accept five subject marks from the user and display their total.

try:
    total = 0.0
    # Loop five times to read marks for five subjects
    for i in range(1, 6):
        mark = float(input(f"Enter marks for subject {i}: "))
        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100.")
        total += mark

    print(f"Total marks of five subjects: {total:.2f}")
except ValueError as err:
    print(f"Invalid input! {err}")

# Sample Input:
# 80
# 75
# 90
# 85
# 70
# Sample Output:
# Enter marks for subject 1: Enter marks for subject 2: Enter marks for subject 3: Enter marks for subject 4: Enter marks for subject 5: Total marks of five subjects: 400.00
