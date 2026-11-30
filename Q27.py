# Q27: Demonstrate the use of int(), float() and str() functions.

# Sample source values
text_num = "50"
whole_num = 12
decimal_num = 7.85

# Type conversions using built-in functions
converted_int = int(text_num)
converted_float = float(whole_num)
converted_str = str(decimal_num)

print("int('50') ->", converted_int, type(converted_int))
print("float(12) ->", converted_float, type(converted_float))
print("str(7.85) ->", repr(converted_str), type(converted_str))

# Sample Input: None
# Sample Output:
# int('50') -> 50 <class 'int'>
# float(12) -> 12.0 <class 'float'>
# str(7.85) -> '7.85' <class 'str'>
