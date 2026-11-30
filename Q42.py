# Q42: Demonstrate the use of the id() function for different variables.

# id() returns the unique identity (memory address in CPython) of an object
a = 100
b = 200
c = a  # c references the same integer object as a

print("id(a):", id(a))
print("id(b):", id(b))
print("id(c):", id(c))
print("a and c share the same id:", id(a) == id(c))
print("a and b share the same id:", id(a) == id(b))

# Sample Input: None
# Sample Output:
# id(a): <integer_id>
# id(b): <integer_id>
# id(c): <integer_id>
# a and c share the same id: True
# a and b share the same id: False
