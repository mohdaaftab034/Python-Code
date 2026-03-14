marks = {
    "Math": 90,
    "Science": 85,
    "English": 92
}

print(marks.items())  # Output: dict_items([('Math', 90), ('Science', 85), ('English', 92)])
print(marks.keys())  # Output: dict_keys(['Math', 'Science', 'English'])
print(marks.values())  # Output: dict_values([90, 85, 92
print(marks.get("Math"))  # Output: 90
print(marks.get("History", "Not Found"))  # Output: Not Found
print(marks.update({"History": 88}))  # Output: None
print(marks)  # Output: {'Math': 90, 'Science': 85
print(marks.pop("Science"))  # Output: 85
print(marks)  # Output: {'Math': 90, 'English': 92, 'History': 88}
marks.update({"Sceince": 95})  # Output: None
print(marks)  # Output: {'Math': 90, 'English': 92, 'History': 88, 'Sceince': 95}