# Q14: Calculate simple interest using principal, rate and time.

try:
    # Read principal amount, annual rate (%), and time (years)
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter annual interest rate (%): "))
    time = float(input("Enter time (in years): "))

    if principal < 0 or rate < 0 or time < 0:
        print("Principal, rate, and time cannot be negative.")
    else:
        simple_interest = (principal * rate * time) / 100
        print(f"Simple Interest: {simple_interest:.2f}")
except ValueError:
    print("Invalid input! Please enter numeric values.")

# Sample Input:
# 5000
# 5
# 2
# Sample Output:
# Enter principal amount: Enter annual interest rate (%): Enter time (in years): Simple Interest: 500.00
