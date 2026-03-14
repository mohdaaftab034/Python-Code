str = "HelloWorld"

print(str[-5:])  # Output: World
print(str[-5:-1])  # Output: Worl
print(str[-5:-2])  # Output: Wor
print(str[-5:-3])  # Output: Worl
print(str[-5:-4])  # Output: W 

# Possitive slicing
print(str[5:])  # Output: World
print(str[5:9])  # Output: World
print(str[5:8])  # Output: Worl
print(str[5:7])  # Output: Wo
print(str[5:6])  # Output: W
