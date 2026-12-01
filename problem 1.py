import re

filename = input("Enter file name: ")
letter = input("Enter starting letter: ")

with open(filename, "r") as file:
    text = file.read()

pattern = r'\b' + re.escape(letter) + r'\w*'
words = re.findall(pattern, text, re.IGNORECASE)

print("Words starting with", letter, "are:")
for word in words:
    print(word)