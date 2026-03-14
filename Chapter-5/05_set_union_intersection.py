s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 6, 7, 8}

print(s1.union(s2))  # Output: {1, 2, 3, 4, 5, 6, 7, 8}
print(s1.intersection(s2))  # Output: {4, 5}
print(s1.difference(s2))  # Output: {1, 2, 3}   
print(s2.difference(s1))  # Output: {8, 6, 7}
print(s1.symmetric_difference(s2))  # Output: {1, 2, 3, 6, 7, 8}
print(s1.isdisjoint(s2))  # Output: False (because they have common elements)
print(s1.issubset(s2))  # Output: False (because s1 is not a subset of s2)
print(s1.issuperset(s2))  # Output: False (because s1 is not a superset of s2)
print(s1.union(s2) == s2.union(s1))  # Output: True (union is commutative)
print(s1.intersection(s2) == s2.intersection(s1))  # Output