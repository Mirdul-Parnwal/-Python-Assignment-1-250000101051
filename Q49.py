# Q49: Demonstrate the difference between integer and floating-point values.

# Integer has no fractional part; float has a decimal point
integer_val = 7
float_val = 7.0

print("Integer value:", integer_val, "| Type:", type(integer_val))
print("Float value:", float_val, "| Type:", type(float_val))

# Floor division (//) gives integer result; true division (/) gives float result
print("7 // 2 (integer division):", 7 // 2, "| Type:", type(7 // 2))
print("7 / 2 (float division):", 7 / 2, "| Type:", type(7 / 2))

# Sample Input: None
# Sample Output:
# Integer value: 7 | Type: <class 'int'>
# Float value: 7.0 | Type: <class 'float'>
# 7 // 2 (integer division): 3 | Type: <class 'int'>
# 7 / 2 (float division): 3.5 | Type: <class 'float'>
