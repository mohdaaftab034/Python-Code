name = "ansari"

print(len(name))  # Output: 6
print(name.endswith("ri"))  # Output: True
print(name.startswith("an"))  # Output: True
print(name.capitalize()) # Output: Ansari
print(name.upper()) # Output: ANSARI
print(name.lower()) # Output: ansari
print(name.find("s")) # Output: 2
print(name.replace("a", "o")) # Output: onsori
print(name.replace("a", "o", 1)) # Output: onsari
print(name.replace("o", "a", 2)) # Output: onsori
print(name.count("a")) # Output: 2
