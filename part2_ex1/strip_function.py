import re

initial_string = input("prompt> ")
chars_remover = input("chars to strip(0 if none)> ")

def strip_function(text,chars=None):
    if chars is None:
        return re.sub(r'^\s+|\s+$','',text)
    else: 
        escaped = re.escape(chars)
        pattern = rf'^[{escaped}]+|[{escaped}]+$'
        return re.sub(pattern, '', text) 

if chars_remover == "0":
   print(strip_function(initial_string))
else:    
    print(strip_function(initial_string,chars_remover))