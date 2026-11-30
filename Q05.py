# Q05: Demonstrate the use of valid and invalid Python identifiers.

import keyword

# Valid Python identifiers (letters, digits, underscores; cannot start with a digit)
student_name = "Aarav"
_roll_no = 101
marks1 = 88
TotalScore = 95

print("Valid identifier values:", student_name, _roll_no, marks1, TotalScore)

# Examples of invalid identifiers (kept in comments to avoid SyntaxError):
# 123name = "Invalid"     # Starts with a digit
# my-var = 10             # Contains a hyphen
# total marks = 50        # Contains a space
# class = "CSE"           # Uses a reserved keyword

# Check identifier validity using str.isidentifier() and keyword.iskeyword()
candidates = ["student_name", "_roll_no", "123name", "my-var", "total marks", "class"]
for item in candidates:
    is_valid = item.isidentifier() and not keyword.iskeyword(item)
    print(f"'{item}' -> Valid identifier? {is_valid}")

# Sample Input: None
# Sample Output:
# Valid identifier values: Aarav 101 88 95
# 'student_name' -> Valid identifier? True
# '_roll_no' -> Valid identifier? True
# '123name' -> Valid identifier? False
# 'my-var' -> Valid identifier? False
# 'total marks' -> Valid identifier? False
# 'class' -> Valid identifier? False
