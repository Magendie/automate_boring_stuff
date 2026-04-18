import pyperclip, re

# phone regex that finds phonenumbers in the text
phoneRegex = re.compile(r'''(
    (\d{3}|\(\d{3}\))?  # area code
    (\s|-|\.)?          # separator
    (\d{3})             # first 3 digits
    (\s|-|\.)           # separator
    (\d{4})             # last 4 digits
    (\s*(ext|x|ext.)\s*(\d{2,5}))?  # extention
)''',re.VERBOSE)


# email regex that find emails in the text
emailRegex = re.compile(r'''(
                        [a-zA-Z0-9%_+$-]+    # username
                        @                    # @ symbol
                        [a-zA-Z0-9.-]+       # domain name
                        (\.[a-zA-Z]{2,4})    # dot-something
                        
                )''',re.VERBOSE)

# finds matches in cpipboard text 
text = str(pyperclip.paste())
matches = []
for groups in phoneRegex.findall(text):
    phoneNum = '-'.join([groups[1], groups[3], groups[5]])
    if groups[8]:
        phoneNum += ' x' + groups[8]
    matches.append(phoneNum)

for groups in emailRegex.findall(text):
    matches.append(groups[0])


#join the matches for a string into clipboard
if len(matches) > 0:
    pyperclip.copy('\n'.join(matches))
    print("Copied to cpilboard")
    print("\n".join(matches))
else:
    print("no phonenumbers or emails found")