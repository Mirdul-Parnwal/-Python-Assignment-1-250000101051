# Q47: Demonstrate the use of list(), tuple() and dict() constructors.

# Create collections using built-in constructors
chars_list = list("ABC")
nums_tuple = tuple([10, 20, 30])
pairs_dict = dict([("name", "Meera"), ("roll", 105)])

print("list('ABC'):", chars_list, "| Type:", type(chars_list))
print("tuple([10, 20, 30]):", nums_tuple, "| Type:", type(nums_tuple))
print("dict(pairs):", pairs_dict, "| Type:", type(pairs_dict))

# Sample Input: None
# Sample Output:
# list('ABC'): ['A', 'B', 'C'] | Type: <class 'list'>
# tuple([10, 20, 30]): (10, 20, 30) | Type: <class 'tuple'>
# dict(pairs): {'name': 'Meera', 'roll': 105} | Type: <class 'dict'>
