letter = '''Dear <|NAME|>,
            I am writing to you to inform you about the upcoming Python programming workshop. It will be held on <|DATE|> at <|LOCATION|>.
            We hope to see you there!
            Best regards,
            Python Workshop Team
        '''

print(letter.replace("<|NAME|>", "Ansari").replace("<|DATE|>", "1st January 2024").replace("<|LOCATION|>", "New York"))