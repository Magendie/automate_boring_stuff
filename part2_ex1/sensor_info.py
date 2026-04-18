import re

# this program removes names and replaces them with CENSORED 

text = input("Enter text here> ")

pattern = re.compile(r'\b[A-Z][a-z]+\s[A-Z][a-z]+\b')

substitution = re.sub(pattern, 'CENSORED', text)

print(substitution)