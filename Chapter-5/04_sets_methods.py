s = {1, 2, 3, 4, 5, "Hello", (1, 2), 3.14, True}

print(s)  # Output: {1, 2, 3, 4, 5, 'Hello', (1, 2), 3.14, True}
print(type(s))  # Output: <class 'set'>

s.add(6)  # Output: None
print(s)  # Output: {1, 2, 3, 4, 5, 6, 'Hello', (1, 2), 3.14, True}
s.remove(3)  # Output: None 
print(s)  # Output: {1, 2, 4, 5, 6, 'Hello', (1, 2), 3.14, True}
s.discard(10)  # Output: None (no error even if 10 is not in the set)
print(s)  # Output: {1, 2, 4, 5, 6, 'Hello', (1, 2), 3.14, True}
s.discard(4)  # Output: None
print(s)  # Output: {1, 2, 5, 6, 'Hello', (1, 2), 3.14, True}
s.pop()  # Output: 1 (removes and returns an arbitrary element)
print(s)  # Output: {2, 5, 6, 'Hello', (1, 2), 3.14, True}
s.clear()  # Output: None
print(s)  # Output: set()
