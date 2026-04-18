# let's find some common typos like double whitespase etc, repeated word words and !!

import re

text = input("Enter text> ")

pattern = re.compile(r'(\s)\1+|\b(\w+)\s+\2\b|(!){2,}')

def clean_up(match):
    a, b, c = match.groups()
    if a:
        return ' '
    elif b:
        return b 
    elif c:
        return  '!'

     
substitution = re.sub(pattern,clean_up,text)

print(substitution)