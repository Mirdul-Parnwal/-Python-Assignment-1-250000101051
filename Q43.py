# Q43: Demonstrate the use of input() to accept a student's name and display a welcome message.

# Read the student's name and remove leading/trailing whitespace
student_name = input("Enter student's name: ").strip()

if not student_name:
    print("No name entered. Welcome, Student!")
else:
    print(f"Welcome, {student_name}! Wishing you success in Python.")

# Sample Input:
# Aarav
# Sample Output:
# Enter student's name: Welcome, Aarav! Wishing you success in Python.
