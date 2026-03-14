tup = (1, 2, False, "Hello", 3.14)

print(tup.count(1))  # Output: 1
print(tup.count(2))  # Output: 1
print(tup.count(3))  # Output: 0
print(tup.index(1))  # Output: 0
print(tup.index(2))  # Output: 1
# print(tup.index(3))  # This will raise a ValueError because 3 is not in the tuple


# Methods in tuples
tup2 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(tup2.count(1))  # Output: 1
print(tup2.count(11))  # Output: 0
print(tup2.index(1))  # Output: 0
# print(tup2.index(11))  # This will raise a ValueError because 11 is not in the tuple
