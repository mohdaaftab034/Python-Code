letter = "Dear <|NAME|>,\nI am writing to you to inform you about the upcoming Python programming workshop. It will be held on <|DATE|> at <|LOCATION|>.\nWe hope to see you there!\nBest regards,\nPython Workshop Team"


letter = letter.replace("<|NAME|>", "Ansari").replace("<|DATE|>", "1st January 2024").replace("<|LOCATION|>", "New York")

print(letter)
# print(letter.replace("<|NAME|>", "Ansari").replace("<|DATE|>", "1st January 2024").replace("<|LOCATION|>", "New York"))

